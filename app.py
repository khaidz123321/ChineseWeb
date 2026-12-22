import csv
import io
import json
import os
import random
import re
import secrets
from datetime import datetime, timedelta
from socketserver import ThreadingMixIn
from wsgiref.simple_server import WSGIRequestHandler, WSGIServer, make_server

import bottle
from bottle import Bottle, request, response, static_file

from db import (
    compute_sm2,
    ensure_default_user,
    get_conn,
    hash_password,
    touch_streak,
    verify_password,
)
from hsk4_ingest import HSK4_UNITS, XUE_JSON, _clean_vi, _is_noisy_vi, ingest_hsk4_curriculum
from scoring_engine import DetailedSpeakingScorer, DetailedWritingScorer
from seed_data import PLACEMENT_QUESTIONS, seed_all

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")

app = Bottle()

# ---- Fast 119k-entry Offline Chinese-Vietnamese Dictionary & Segmenter ----
_FULL_DICT_CACHE = None
_CHAR_HV_CACHE = None


def _load_full_dict():
    global _FULL_DICT_CACHE, _CHAR_HV_CACHE
    if _FULL_DICT_CACHE is not None:
        return _FULL_DICT_CACHE, _CHAR_HV_CACHE

    d_map = {}
    hv_map = {}
    # 1. Load 119,210 entries from xue-dict.json (CVDICT + Unihan kVietnamese)
    if os.path.exists(XUE_JSON):
        with open(XUE_JSON, encoding="utf-8") as f:
            entries = json.load(f)
        for x in entries:
            s = x.get("s")
            if not s:
                continue
            vi_raw = _clean_vi(x.get("vi") or "")
            if len(s) == 1 and x.get("sv") and s not in hv_map:
                hv0 = re.split(r"[,;/]", str(x["sv"]))[0].strip()
                if hv0:
                    hv_map[s] = hv0.upper()
            if s not in d_map or (_is_noisy_vi(d_map[s]["vi"]) and not _is_noisy_vi(vi_raw)):
                d_map[s] = {
                    "hanzi": s,
                    "pinyin": (x.get("p") or "").replace("\u200b", " ").strip(),
                    "sv": (x.get("sv") or "").upper(),
                    "vi": vi_raw or "; ".join((x.get("en") or [])[:2]),
                }

    # 2. Overlay our curated HSK 1-4 SQLite table (highest quality Vietnamese & Hán Việt)
    conn = get_conn()
    try:
        for r in conn.execute("SELECT hanzi, pinyin, han_viet, meaning_vi, pos, hsk2_level, hsk3_level FROM hsk_vocab").fetchall():
            d_map[r["hanzi"]] = {
                "hanzi": r["hanzi"],
                "pinyin": r["pinyin"],
                "sv": r["han_viet"],
                "vi": r["meaning_vi"],
                "pos": r["pos"],
                "hsk": r["hsk2_level"] or r["hsk3_level"],
            }
            if len(r["hanzi"]) == 1 and r["han_viet"]:
                hv_map[r["hanzi"]] = r["han_viet"].upper()
    finally:
        conn.close()

    _FULL_DICT_CACHE = d_map
    _CHAR_HV_CACHE = hv_map
    return _FULL_DICT_CACHE, _CHAR_HV_CACHE


def translate_chinese_selection(text: str) -> dict:
    clean = re.sub(r"\s+", "", (text or "").strip())
    if not clean:
        return {"query": "", "exact": None, "segments": [], "phrase_pinyin": "", "phrase_han_viet": "", "phrase_vi": ""}

    d_map, hv_map = _load_full_dict()

    def compose_hv(w: str, fallback: str = "") -> str:
        chars = [c for c in w if "\u4e00" <= c <= "\u9fff"]
        if len(chars) > 1 and all(c in hv_map for c in chars):
            return " ".join(hv_map[c] for c in chars)
        return fallback or " ".join(hv_map.get(c, "") for c in chars).strip()

    def short_vi(raw: str) -> str:
        if not raw or raw == "—":
            return ""
        part = re.split(r"[;；/]", str(raw))[0].strip()
        if part.startswith("(") and ")" in part:
            return ""
        part = re.sub(r"\([^)]*\)", "", part).strip()
        return part

    # Exact match check (strip trailing punctuation)
    stripped = re.sub(r"^[，。！？、：；“”\"'（）()《》【】★\-\s]+|[，。！？、：；“”\"'（）()《》【】★\-\s]+$", "", clean)
    if stripped in d_map:
        hit = dict(d_map[stripped])
        hit["hanzi"] = stripped
        hit["han_viet"] = compose_hv(stripped, hit.get("sv", ""))
        return {
            "query": stripped,
            "exact": hit,
            "segments": [hit],
            "phrase_pinyin": hit.get("pinyin", ""),
            "phrase_han_viet": hit.get("han_viet", ""),
            "phrase_vi": hit.get("vi", ""),
        }

    # Maximum Forward Matching (Longest-Match) segmentation across up to 6-char tokens
    segments = []
    i = 0
    n = len(stripped)
    while i < n and len(segments) < 32:
        ch = stripped[i]
        if not ("\u4e00" <= ch <= "\u9fff"):
            i += 1
            continue
        matched = None
        for length in range(min(6, n - i), 0, -1):
            sub = stripped[i : i + length]
            if sub in d_map:
                hit = dict(d_map[sub])
                hit["hanzi"] = sub
                hit["han_viet"] = compose_hv(sub, hit.get("sv", ""))
                matched = hit
                i += length
                break
        if matched:
            segments.append(matched)
        else:
            segments.append({"hanzi": ch, "pinyin": "", "han_viet": hv_map.get(ch, ""), "vi": "—"})
            i += 1

    phrase_py = " ".join(s.get("pinyin", "").strip() for s in segments if s.get("pinyin"))
    phrase_hv = " ".join(s.get("han_viet", "").strip() for s in segments if s.get("han_viet"))
    phrase_vi = " ".join(short_vi(s.get("vi", "")) for s in segments if short_vi(s.get("vi", "")))
    return {
        "query": stripped,
        "exact": None,
        "segments": segments,
        "phrase_pinyin": phrase_py,
        "phrase_han_viet": phrase_hv,
        "phrase_vi": phrase_vi,
    }


def _lookup_char_pinyin(ch: str) -> str:
    d_map, _ = _load_full_dict()
    hit = d_map.get(ch)
    return (hit.get("pinyin") or "") if hit else ""


# ---- Speech & Writing Scoring Interfaces (pluggable for Azure/Cloud later) ----

class SpeechScoringProvider:
    def score(
        self,
        target_hanzi: str,
        target_pinyin: str,
        recognized_text: str,
        pitch_score: int | None = None,
        duration_ms: int | None = None,
        mode: str = "repeat",
        keywords: list[str] | None = None,
    ) -> dict:
        raise NotImplementedError


class LightweightLocalSpeechProvider(SpeechScoringProvider):
    """
    Detailed fair local scorer combining sequence alignment, homophone & near-pinyin
    tolerance (Vietnamese-learner aware), HSKK open Q&A evaluation, pitch contour,
    and speaking pace.
    """

    def __init__(self):
        self._engine = DetailedSpeakingScorer(char_pinyin_lookup=_lookup_char_pinyin)

    def score(
        self,
        target_hanzi: str,
        target_pinyin: str,
        recognized_text: str,
        pitch_score: int | None = None,
        duration_ms: int | None = None,
        mode: str = "repeat",
        keywords: list[str] | None = None,
    ) -> dict:
        return self._engine.score(
            target_hanzi=target_hanzi,
            target_pinyin=target_pinyin,
            recognized_text=recognized_text,
            pitch_score=pitch_score,
            duration_ms=duration_ms,
            mode=mode,
            keywords=keywords,
        )


speech_provider: SpeechScoringProvider = LightweightLocalSpeechProvider()
writing_scorer = DetailedWritingScorer(segmenter=translate_chinese_selection)


# ---- Helper utilities ----

def json_body() -> dict:
    try:
        return request.json or {}
    except Exception:
        return {}


def current_user(conn):
    token = request.get_cookie("hanxuoi_token")
    auth_header = request.get_header("Authorization") or ""
    if auth_header.startswith("Bearer "):
        token = auth_header.split(" ", 1)[1].strip()

    if token:
        row = conn.execute(
            """
            SELECT u.* FROM sessions s
            JOIN users u ON u.id = s.user_id
            WHERE s.token = ?
            """,
            (token,),
        ).fetchone()
        if row:
            return dict(row)

    # Lightweight default demo user so learners can start immediately with zero friction
    uid = ensure_default_user()
    row = conn.execute("SELECT * FROM users WHERE id = ?", (uid,)).fetchone()
    return dict(row)


def safe_user(u: dict) -> dict:
    return {
        "id": u["id"],
        "email": u["email"],
        "name": u["name"],
        "is_demo": u["email"] == "demo@hanxuoi.vn",
        "daily_goal_minutes": u["daily_goal_minutes"],
        "recommended_level": u["recommended_level"],
        "voice_consent": bool(u["voice_consent"]),
        "save_recordings": bool(u["save_recordings"]),
        "sound_effects": bool(u["sound_effects"]),
        "high_contrast": bool(u["high_contrast"]),
        "streak_days": u["streak_days"],
        "last_study_date": u["last_study_date"],
    }


def enrich_word(conn, w_row) -> dict:
    w = dict(w_row)
    mnemonics = [
        dict(m)
        for m in conn.execute(
            "SELECT id, kind, content FROM mnemonics WHERE word_id = ? AND approved = 1 ORDER BY id",
            (w["id"],),
        ).fetchall()
    ]
    w["han_viet_guessable"] = bool(w["han_viet_guessable"])
    w["examples"] = json.loads(w.pop("examples_json") or "[]")
    w["mnemonics"] = mnemonics
    return w


# ---- Static frontend routes ----

@app.route("/")
def index():
    return static_file("index.html", root=STATIC_DIR)


@app.route("/static/<filepath:path>")
def serve_static(filepath):
    return static_file(filepath, root=STATIC_DIR)


# ---- Auth & Account APIs ----

@app.get("/api/me")
def api_me():
    conn = get_conn()
    try:
        u = current_user(conn)
        return {"user": safe_user(u)}
    finally:
        conn.close()


@app.post("/api/auth/register")
def api_register():
    data = json_body()
    email = (data.get("email") or "").strip().lower()
    name = (data.get("name") or "Bạn học").strip() or "Bạn học"
    password = data.get("password") or ""
    if not email or "@" not in email or len(password) < 6:
        response.status = 400
        return {"error": "Vui lòng nhập email hợp lệ và mật khẩu tối thiểu 6 ký tự."}

    conn = get_conn()
    try:
        exists = conn.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
        if exists:
            response.status = 409
            return {"error": "Email này đã được đăng ký. Hãy đăng nhập nhé!"}
        now = datetime.utcnow().isoformat(timespec="seconds")
        today = datetime.utcnow().date().isoformat()
        cur = conn.execute(
            """
            INSERT INTO users (email, name, password_hash, daily_goal_minutes, recommended_level, streak_days, last_study_date, created_at)
            VALUES (?, ?, ?, 15, 0, 1, ?, ?)
            """,
            (email, name, hash_password(password), today, now),
        )
        uid = cur.lastrowid
        token = secrets.token_urlsafe(32)
        conn.execute("INSERT INTO sessions (token, user_id, created_at) VALUES (?, ?, ?)", (token, uid, now))
        conn.commit()
        user = dict(conn.execute("SELECT * FROM users WHERE id = ?", (uid,)).fetchone())
        response.set_cookie("hanxuoi_token", token, path="/", httponly=True, max_age=86400 * 30)
        return {"user": safe_user(user), "token": token}
    finally:
        conn.close()


@app.post("/api/auth/login")
def api_login():
    data = json_body()
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""
    conn = get_conn()
    try:
        row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        if not row or not verify_password(password, row["password_hash"]):
            response.status = 401
            return {"error": "Email hoặc mật khẩu chưa đúng."}
        token = secrets.token_urlsafe(32)
        now = datetime.utcnow().isoformat(timespec="seconds")
        conn.execute("INSERT INTO sessions (token, user_id, created_at) VALUES (?, ?, ?)", (token, row["id"], now))
        conn.commit()
        response.set_cookie("hanxuoi_token", token, path="/", httponly=True, max_age=86400 * 30)
        return {"user": safe_user(dict(row)), "token": token}
    finally:
        conn.close()


@app.post("/api/auth/logout")
def api_logout():
    token = request.get_cookie("hanxuoi_token")
    if token:
        conn = get_conn()
        try:
            conn.execute("DELETE FROM sessions WHERE token = ?", (token,))
            conn.commit()
        finally:
            conn.close()
    response.delete_cookie("hanxuoi_token", path="/")
    return {"ok": True}


@app.put("/api/me/settings")
def api_update_settings():
    data = json_body()
    conn = get_conn()
    try:
        u = current_user(conn)
        fields = {}
        if "name" in data and str(data["name"]).strip():
            fields["name"] = str(data["name"]).strip()
        if "daily_goal_minutes" in data and int(data["daily_goal_minutes"]) in (5, 15, 30):
            fields["daily_goal_minutes"] = int(data["daily_goal_minutes"])
        if "recommended_level" in data:
            fields["recommended_level"] = max(0, min(3, int(data["recommended_level"])))
        for bfield in ("voice_consent", "save_recordings", "sound_effects", "high_contrast"):
            if bfield in data:
                fields[bfield] = 1 if data[bfield] else 0

        if fields:
            sets = ", ".join(f"{k} = ?" for k in fields)
            conn.execute(f"UPDATE users SET {sets} WHERE id = ?", (*fields.values(), u["id"]))
            conn.commit()
        updated = dict(conn.execute("SELECT * FROM users WHERE id = ?", (u["id"],)).fetchone())
        return {"user": safe_user(updated)}
    finally:
        conn.close()


@app.get("/api/me/export")
def api_export_data():
    conn = get_conn()
    try:
        u = current_user(conn)
        progress = [dict(r) for r in conn.execute("SELECT * FROM user_progress WHERE user_id = ?", (u["id"],)).fetchall()]
        reviews = [dict(r) for r in conn.execute("SELECT * FROM review_cards WHERE user_id = ?", (u["id"],)).fetchall()]
        speeches = [dict(r) for r in conn.execute("SELECT * FROM speech_attempts WHERE user_id = ?", (u["id"],)).fetchall()]
        return {
            "exported_at": datetime.utcnow().isoformat(timespec="seconds"),
            "user": safe_user(u),
            "progress": progress,
            "review_cards": reviews,
            "speech_attempts": speeches,
        }
    finally:
        conn.close()


@app.delete("/api/me/speech-records")
def api_delete_speech_records():
    conn = get_conn()
    try:
        u = current_user(conn)
        cur = conn.execute("DELETE FROM speech_attempts WHERE user_id = ?", (u["id"],))
        conn.commit()
        return {"deleted": cur.rowcount}
    finally:
        conn.close()


# ---- Course, Dashboard & Lessons ----

def build_course_structure(conn, user_id: int, recommended_level: int):
    levels = [dict(r) for r in conn.execute("SELECT * FROM levels ORDER BY sort_order").fetchall()]
    topics = [dict(r) for r in conn.execute("SELECT * FROM topics ORDER BY sort_order").fetchall()]
    lessons = [
        dict(r)
        for r in conn.execute("SELECT * FROM lessons WHERE status = 'published' ORDER BY topic_id, sort_order").fetchall()
    ]
    prog_rows = conn.execute("SELECT * FROM user_progress WHERE user_id = ?", (user_id,)).fetchall()
    prog_map = {r["lesson_id"]: dict(r) for r in prog_rows}

    # Determine unlock status sequentially across lessons; also unlock up to recommended_level's first lesson
    topics_by_id = {t["id"]: t for t in topics}
    levels_by_id = {l["id"]: l for l in levels}

    prev_passed = True
    ordered_lessons = []
    for lv in levels:
        lv["topics"] = []
        lv_topics = [t for t in topics if t["level_id"] == lv["id"]]
        for tp in lv_topics:
            tp["lessons"] = []
            tp_lessons = [ls for ls in lessons if ls["topic_id"] == tp["id"]]
            for idx, ls in enumerate(tp_lessons):
                pr = prog_map.get(ls["id"])
                passed = bool(pr and pr["passed"])
                # First lesson of Level 0 and Level 1 (or <= recommended_level) are open immediately for smooth onboarding
                unlocked = (
                    prev_passed
                    or (lv["code"] <= max(1, recommended_level) and idx == 0)
                    or passed
                )
                ls["progress"] = pr
                ls["passed"] = passed
                ls["unlocked"] = unlocked
                ls["level_code"] = lv["code"]
                ls["topic_name"] = tp["name"]
                tp["lessons"].append(ls)
                ordered_lessons.append(ls)
                prev_passed = passed
            lv["topics"].append(tp)

    return levels, ordered_lessons


@app.get("/api/dashboard")
def api_dashboard():
    conn = get_conn()
    try:
        u = current_user(conn)
        levels, ordered_lessons = build_course_structure(conn, u["id"], u["recommended_level"])
        now_iso = datetime.utcnow().isoformat(timespec="seconds")
        due_count = conn.execute(
            "SELECT COUNT(*) AS c FROM review_cards WHERE user_id = ? AND due_at <= ?",
            (u["id"], now_iso),
        ).fetchone()["c"]

        next_lesson = next((ls for ls in ordered_lessons if ls["unlocked"] and not ls["passed"]), None)
        if not next_lesson and ordered_lessons:
            next_lesson = ordered_lessons[0]

        # Today's study estimate (completed lessons + reviews today)
        today_prefix = datetime.utcnow().date().isoformat()
        today_reviews = conn.execute(
            "SELECT COUNT(*) AS c FROM review_cards WHERE user_id = ? AND last_reviewed_at LIKE ?",
            (u["id"], f"{today_prefix}%"),
        ).fetchone()["c"]
        today_lessons = conn.execute(
            "SELECT COUNT(*) AS c FROM user_progress WHERE user_id = ? AND completed_at LIKE ?",
            (u["id"], f"{today_prefix}%"),
        ).fetchone()["c"]
        today_minutes = min(u["daily_goal_minutes"], today_lessons * 12 + today_reviews * 1 + 2)

        # Daily featured word ("Góc nhỏ")
        words_count = conn.execute("SELECT COUNT(*) AS c FROM words").fetchone()["c"]
        featured_words = []
        if words_count:
            rows = conn.execute("SELECT * FROM words ORDER BY id LIMIT 2").fetchall()
            featured_words = [enrich_word(conn, r) for r in rows]

        return {
            "user": safe_user(u),
            "due_reviews": due_count,
            "next_lesson": next_lesson,
            "today_minutes": today_minutes,
            "levels": levels,
            "featured_words": featured_words,
        }
    finally:
        conn.close()


@app.get("/api/lessons/<lesson_id:int>")
def api_get_lesson(lesson_id: int):
    conn = get_conn()
    try:
        u = current_user(conn)
        ls = conn.execute("SELECT * FROM lessons WHERE id = ?", (lesson_id,)).fetchone()
        if not ls:
            response.status = 404
            return {"error": "Không tìm thấy bài học."}
        lesson = dict(ls)
        words = [
            enrich_word(conn, r)
            for r in conn.execute("SELECT * FROM words WHERE lesson_id = ? ORDER BY id", (lesson_id,)).fetchall()
        ]
        sentences = []
        for s in conn.execute("SELECT * FROM sentences WHERE lesson_id = ? ORDER BY sort_order", (lesson_id,)).fetchall():
            sd = dict(s)
            sd["chunks"] = json.loads(sd.pop("chunks_json") or "[]")
            sentences.append(sd)

        exercises = []
        for e in conn.execute("SELECT * FROM exercises WHERE lesson_id = ? ORDER BY sort_order", (lesson_id,)).fetchall():
            ed = dict(e)
            ed["data"] = json.loads(ed.pop("data_json") or "{}")
            exercises.append(ed)

        particle = None
        if lesson.get("focus_particle_hanzi"):
            pr = conn.execute("SELECT * FROM particles WHERE hanzi = ?", (lesson["focus_particle_hanzi"],)).fetchone()
            if pr:
                particle = dict(pr)
                particle["pairs"] = json.loads(particle.pop("pairs_json") or "[]")

        return {
            "lesson": lesson,
            "words": words,
            "sentences": sentences,
            "particle": particle,
            "exercises": exercises,
            "user": safe_user(u),
        }
    finally:
        conn.close()


@app.post("/api/lessons/<lesson_id:int>/complete")
def api_complete_lesson(lesson_id: int):
    data = json_body()
    score = max(0, min(100, int(data.get("score", 80))))
    avg_reflex_ms = max(0, int(data.get("avg_reflex_ms", 0)))
    passed = 1 if score >= 70 else 0

    conn = get_conn()
    try:
        u = current_user(conn)
        now = datetime.utcnow().isoformat(timespec="seconds")
        existing = conn.execute(
            "SELECT * FROM user_progress WHERE user_id = ? AND lesson_id = ?",
            (u["id"], lesson_id),
        ).fetchone()
        if existing:
            best_score = max(existing["score"], score)
            best_passed = 1 if (existing["passed"] or passed) else 0
            conn.execute(
                "UPDATE user_progress SET score = ?, avg_reflex_ms = ?, passed = ?, completed_at = ? WHERE id = ?",
                (best_score, avg_reflex_ms or existing["avg_reflex_ms"], best_passed, now, existing["id"]),
            )
        else:
            conn.execute(
                """
                INSERT INTO user_progress (user_id, lesson_id, score, avg_reflex_ms, passed, completed_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (u["id"], lesson_id, score, avg_reflex_ms, passed, now),
            )

        # Add lesson's words into user's SRS queue
        lesson_words = conn.execute("SELECT id FROM words WHERE lesson_id = ?", (lesson_id,)).fetchall()
        added_srs = 0
        due_soon = (datetime.utcnow() + timedelta(hours=12)).isoformat(timespec="seconds")
        for w in lesson_words:
            cur = conn.execute(
                """
                INSERT OR IGNORE INTO review_cards (user_id, item_type, item_id, due_at, interval_days, ease_factor, repetitions, lapses)
                VALUES (?, 'word', ?, ?, 1, 2.5, 0, 0)
                """,
                (u["id"], w["id"], due_soon),
            )
            if cur.rowcount > 0:
                added_srs += 1

        streak = touch_streak(conn, u["id"])
        conn.commit()
        return {
            "score": score,
            "passed": bool(passed),
            "added_srs": added_srs,
            "streak_days": streak,
        }
    finally:
        conn.close()


@app.post("/api/lessons/<lesson_id:int>/skip")
def api_skip_lesson(lesson_id: int):
    """BR-10: Học vượt — mark lesson passed so next lesson unlocks."""
    conn = get_conn()
    try:
        u = current_user(conn)
        now = datetime.utcnow().isoformat(timespec="seconds")
        conn.execute(
            """
            INSERT INTO user_progress (user_id, lesson_id, score, avg_reflex_ms, passed, completed_at)
            VALUES (?, ?, 80, 0, 1, ?)
            ON CONFLICT(user_id, lesson_id) DO UPDATE SET passed = 1, score = MAX(score, 80), completed_at = excluded.completed_at
            """,
            (u["id"], lesson_id, now),
        )
        conn.commit()
        return {"ok": True, "lesson_id": lesson_id}
    finally:
        conn.close()


# ---- Instant Dictionary & Particles ----

@app.get("/api/translate")
def api_translate_selection():
    q = (request.query.getunicode("q") or "").strip()[:160]
    if not q:
        return {"query": "", "exact": None, "segments": [], "phrase_pinyin": "", "phrase_han_viet": "", "phrase_vi": ""}
    return translate_chinese_selection(q)


@app.get("/api/dict")
def api_dict_lookup():
    q = (request.query.getunicode("q") or "").strip()
    if not q:
        return {"matches": []}
    conn = get_conn()
    try:
        # Exact match first, then substring match, then individual chars
        rows = conn.execute(
            "SELECT * FROM words WHERE hanzi = ? OR traditional = ? LIMIT 5",
            (q, q),
        ).fetchall()
        matches = [enrich_word(conn, r) for r in rows]
        seen = {m["id"] for m in matches}

        if not matches:
            like_rows = conn.execute(
                "SELECT * FROM words WHERE hanzi LIKE ? OR pinyin LIKE ? OR meaning_vi LIKE ? LIMIT 6",
                (f"%{q}%", f"%{q}%", f"%{q}%"),
            ).fetchall()
            for r in like_rows:
                if r["id"] not in seen:
                    matches.append(enrich_word(conn, r))
                    seen.add(r["id"])

        # Also search the full 3,317-word official HSK 1-4 database
        if len(matches) < 4:
            hsk_rows = conn.execute(
                """
                SELECT * FROM hsk_vocab
                WHERE hanzi = ? OR traditional = ? OR hanzi LIKE ?
                ORDER BY CASE WHEN hanzi = ? THEN 0 ELSE 1 END, frequency ASC
                LIMIT 5
                """,
                (q, q, f"%{q}%", q),
            ).fetchall()
            seen_hz = {m["hanzi"] for m in matches}
            for r in hsk_rows:
                if r["hanzi"] not in seen_hz:
                    matches.append({
                        "id": r["id"],
                        "hanzi": r["hanzi"],
                        "traditional": r["traditional"],
                        "pinyin": r["pinyin"],
                        "tone_numbers": r["tone_numbers"],
                        "han_viet": r["han_viet"],
                        "han_viet_guessable": bool(r["han_viet"]),
                        "meaning_vi": r["meaning_vi"],
                        "pos": r["pos"],
                        "unit_no": int(r["unit_no"] or 0),
                        "hsk_level": r["hsk2_level"] or r["hsk3_level"],
                        "examples": [],
                        "mnemonics": [{"kind": f"HSK {r['hsk2_level'] or r['hsk3_level']}", "content": f"Bộ thủ: {r['radical']} · {r['unit_title']}"}] if r["radical"] else [],
                    })
                    seen_hz.add(r["hanzi"])

        # Also check individual Chinese characters in the query
        if not matches:
            seen_hz = set()
            for ch in q:
                if "\u4e00" <= ch <= "\u9fff":
                    c_rows = conn.execute("SELECT * FROM hsk_vocab WHERE hanzi = ? LIMIT 1", (ch,)).fetchall()
                    for r in c_rows:
                        if r["hanzi"] not in seen_hz:
                            matches.append({
                                "id": r["id"],
                                "hanzi": r["hanzi"],
                                "traditional": r["traditional"],
                                "pinyin": r["pinyin"],
                                "tone_numbers": r["tone_numbers"],
                                "han_viet": r["han_viet"],
                                "han_viet_guessable": bool(r["han_viet"]),
                                "meaning_vi": r["meaning_vi"],
                                "pos": r["pos"],
                                "hsk_level": r["hsk2_level"] or r["hsk3_level"],
                                "examples": [],
                                "mnemonics": [],
                            })
                            seen_hz.add(r["hanzi"])

        # Also return particle match if any
        p_row = conn.execute("SELECT * FROM particles WHERE hanzi = ?", (q,)).fetchone()
        particle = None
        if p_row:
            particle = dict(p_row)
            particle["pairs"] = json.loads(particle.pop("pairs_json") or "[]")

        return {"query": q, "matches": matches[:5], "particle": particle}
    finally:
        conn.close()


@app.get("/api/particles")
def api_particles():
    conn = get_conn()
    try:
        rows = conn.execute("SELECT * FROM particles ORDER BY hsk_level, id").fetchall()
        items = []
        for r in rows:
            d = dict(r)
            d["pairs"] = json.loads(d.pop("pairs_json") or "[]")
            items.append(d)
        return {"particles": items}
    finally:
        conn.close()


# ---- Placement Test (BR-02) ----

@app.get("/api/placement")
def api_placement():
    return {"questions": PLACEMENT_QUESTIONS}


@app.post("/api/placement/submit")
def api_placement_submit():
    data = json_body()
    answers = data.get("answers") or {}
    correct = 0
    for q in PLACEMENT_QUESTIONS:
        ans = answers.get(str(q["id"]))
        if ans is not None and int(ans) == q["correct_idx"]:
            correct += 1

    if correct <= 2:
        rec_level = 0
        summary = "Bạn nên bắt đầu từ Cấp 0 – Khởi động để nắm chắc 4 thanh điệu và bộ thủ kể chuyện!"
    elif correct <= 4:
        rec_level = 1
        summary = "Nền tảng thanh điệu của bạn rất ổn! Gợi ý bắt đầu từ Cấp 1 – Sơ cấp 1 để luyện khung câu hiểu xuôi."
    else:
        rec_level = 2
        summary = "Tuyệt vời! Bạn đã quen khung câu cơ bản, gợi ý vào thẳng Cấp 2 – Sơ cấp 2 (So sánh & Bổ ngữ)."

    conn = get_conn()
    try:
        u = current_user(conn)
        conn.execute("UPDATE users SET recommended_level = ? WHERE id = ?", (rec_level, u["id"]))
        conn.commit()
        return {
            "correct": correct,
            "total": len(PLACEMENT_QUESTIONS),
            "recommended_level": rec_level,
            "summary": summary,
        }
    finally:
        conn.close()


# ---- Reflex Analytics & Speech Scoring ----

@app.post("/api/reflex")
def api_log_reflex():
    data = json_body()
    conn = get_conn()
    try:
        u = current_user(conn)
        now = datetime.utcnow().isoformat(timespec="seconds")
        conn.execute(
            """
            INSERT INTO reflex_logs (user_id, lesson_id, exercise_kind, response_ms, is_correct, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                u["id"],
                data.get("lesson_id"),
                data.get("exercise_kind", "listen_pic"),
                max(100, min(30000, int(data.get("response_ms", 2500)))),
                1 if data.get("is_correct") else 0,
                now,
            ),
        )
        conn.commit()
        return {"ok": True}
    finally:
        conn.close()


@app.post("/api/speech/score")
def api_speech_score():
    data = json_body()
    target_hanzi = data.get("target_hanzi") or ""
    target_pinyin = data.get("target_pinyin") or ""
    recognized_text = data.get("recognized_text") or ""
    pitch_score = data.get("pitch_score")
    duration_ms = data.get("duration_ms")
    mode = (data.get("mode") or "repeat").strip()
    keywords = data.get("keywords") or []
    sentence_id = data.get("sentence_id")

    result = speech_provider.score(
        target_hanzi=target_hanzi,
        target_pinyin=target_pinyin,
        recognized_text=recognized_text,
        pitch_score=pitch_score,
        duration_ms=duration_ms,
        mode=mode,
        keywords=keywords,
    )

    conn = get_conn()
    try:
        u = current_user(conn)
        now = datetime.utcnow().isoformat(timespec="seconds")
        saved_note = "Đã lưu điểm (âm thanh không lưu theo cài đặt riêng tư)" if not u["save_recordings"] else "Đã bật lưu tiến bộ"
        conn.execute(
            """
            INSERT INTO speech_attempts (
                user_id, sentence_id, target_hanzi, recognized_text, total_score,
                fluency_score, completeness_score, char_scores_json, advice_vi, saved_audio_note, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                u["id"],
                sentence_id,
                target_hanzi,
                recognized_text,
                result["total_score"],
                result["fluency_score"],
                result["completeness_score"],
                json.dumps(result["char_scores"], ensure_ascii=False),
                result["advice_vi"],
                saved_note,
                now,
            ),
        )
        conn.commit()
        result["privacy_note"] = saved_note
        return result
    finally:
        conn.close()


@app.post("/api/writing/score")
def api_writing_score():
    data = json_body()
    kind = (data.get("kind") or "sentence").strip()
    item_id = data.get("item_id")

    if kind == "stroke_order":
        result = writing_scorer.score_stroke_order(
            hanzi=(data.get("hanzi") or "").strip(),
            total_strokes=int(data.get("total_strokes") or 1),
            completed_strokes=int(data.get("completed_strokes") or 0),
            order_errors=int(data.get("order_errors") or 0),
            direction_errors=int(data.get("direction_errors") or 0),
            shape_accuracy=float(data.get("shape_accuracy") if data.get("shape_accuracy") is not None else 0.75),
            hint_uses=int(data.get("hint_uses") or 0),
            extra_strokes=int(data.get("extra_strokes") or 0),
            short_strokes=int(data.get("short_strokes") or 0),
        )
    elif kind == "handwriting":
        result = writing_scorer.score_handwriting(
            hanzi=(data.get("hanzi") or "").strip(),
            coverage_ratio=float(data.get("coverage_ratio") or 0.0),
            precision_ratio=float(data.get("precision_ratio") or 0.0),
            center_offset_ratio=float(data.get("center_offset_ratio") or 0.5),
            size_ratio=float(data.get("size_ratio") or 1.0),
            stroke_count=int(data.get("stroke_count") or 0),
            user_ink_pixels=int(data.get("user_ink_pixels") or 0),
            quadrant_hits=data.get("quadrant_hits"),
        )
    else:
        result = writing_scorer.score_sentence(
            text=data.get("text") or "",
            keyword=data.get("keyword") or "",
            samples=data.get("samples") or [],
        )

    if data.get("log_attempt", True) and result["total_score"] > 0:
        conn = get_conn()
        try:
            u = current_user(conn)
            now = datetime.utcnow().isoformat(timespec="seconds")
            conn.execute(
                """
                INSERT INTO skill_attempts (user_id, skill, item_id, score, is_correct, created_at)
                VALUES (?, 'writing', ?, ?, ?, ?)
                """,
                (u["id"], item_id, result["total_score"], 1 if result["passed"] else 0, now),
            )
            touch_streak(conn, u["id"])
            conn.commit()
        finally:
            conn.close()

    return result


# ---- SRS Review & Mistake Notebook (BR-40, BR-41) ----

@app.get("/api/reviews/due")
def api_reviews_due():
    only_mistakes = request.query.get("mistakes") == "1"
    unit_param = (request.query.getunicode("unit") or "").strip()
    conn = get_conn()
    try:
        u = current_user(conn)
        now_iso = datetime.utcnow().isoformat(timespec="seconds")
        # Auto-classify legacy saved notes whose hanzi matches an official HSK 4 core word
        unassigned_notes = conn.execute(
            "SELECT id, hanzi FROM user_notes WHERE user_id = ? AND (unit_no IS NULL OR unit_no = 0)",
            (u["id"],),
        ).fetchall()
        fixed_any = False
        for ur in unassigned_notes:
            det = _resolve_unit_no_for_hanzi(conn, ur["hanzi"])
            if det > 0:
                conn.execute("UPDATE user_notes SET unit_no = ? WHERE id = ?", (det, ur["id"]))
                fixed_any = True
        if fixed_any:
            conn.commit()

        cards = []
        if only_mistakes:
            rows = conn.execute(
                """
                SELECT rc.*, w.hanzi, w.traditional, w.pinyin, w.tone_numbers, w.han_viet,
                       w.han_viet_guessable, w.meaning_vi, w.pos, w.illustration_key, w.examples_json
                FROM review_cards rc
                JOIN words w ON w.id = rc.item_id
                WHERE rc.user_id = ? AND rc.item_type = 'word' AND rc.lapses > 0
                ORDER BY rc.lapses DESC, rc.due_at ASC
                LIMIT 200
                """,
                (u["id"],),
            ).fetchall()
        else:
            rows = conn.execute(
                """
                SELECT rc.*, w.hanzi, w.traditional, w.pinyin, w.tone_numbers, w.han_viet,
                       w.han_viet_guessable, w.meaning_vi, w.pos, w.illustration_key, w.examples_json
                FROM review_cards rc
                JOIN words w ON w.id = rc.item_id
                WHERE rc.user_id = ? AND rc.item_type = 'word' AND rc.due_at <= ?
                ORDER BY rc.due_at ASC
                LIMIT 200
                """,
                (u["id"], now_iso),
            ).fetchall()

        for r in rows:
            c = dict(r)
            c["han_viet_guessable"] = bool(c["han_viet_guessable"])
            c["examples"] = json.loads(c.pop("examples_json") or "[]")
            c["unit_no"] = _resolve_unit_no_for_hanzi(conn, c.get("hanzi") or "")
            c["source_tag"] = "Nền tảng"
            c["mnemonics"] = [
                dict(m)
                for m in conn.execute(
                    "SELECT kind, content FROM mnemonics WHERE word_id = ? AND approved = 1",
                    (c["item_id"],),
                ).fetchall()
            ]
            cards.append(c)

        # Also pull saved HSK 4 vocabulary SRS cards (item_type = 'hsk_vocab')
        if only_mistakes:
            hv_rows = conn.execute(
                """
                SELECT rc.*, v.hanzi, v.traditional, v.pinyin, v.tone_numbers, v.han_viet,
                       v.meaning_vi, v.pos, v.radical, v.unit_no, v.unit_title,
                       v.radicals, v.mnemonic_vi, v.mnemonic_zh
                FROM review_cards rc
                JOIN hsk_vocab v ON v.id = rc.item_id
                WHERE rc.user_id = ? AND rc.item_type = 'hsk_vocab' AND rc.lapses > 0
                ORDER BY rc.lapses DESC, rc.due_at ASC
                LIMIT 200
                """,
                (u["id"],),
            ).fetchall()
        else:
            hv_rows = conn.execute(
                """
                SELECT rc.*, v.hanzi, v.traditional, v.pinyin, v.tone_numbers, v.han_viet,
                       v.meaning_vi, v.pos, v.radical, v.unit_no, v.unit_title,
                       v.radicals, v.mnemonic_vi, v.mnemonic_zh
                FROM review_cards rc
                JOIN hsk_vocab v ON v.id = rc.item_id
                WHERE rc.user_id = ? AND rc.item_type = 'hsk_vocab' AND rc.due_at <= ?
                ORDER BY rc.due_at ASC
                LIMIT 200
                """,
                (u["id"], now_iso),
            ).fetchall()
        for r in hv_rows:
            c = dict(r)
            c["han_viet_guessable"] = bool(c["han_viet"])
            c["examples"] = []
            c["unit_no"] = int(c.get("unit_no") or 0)
            c["source_tag"] = "Từ vựng"
            m_content = c.get("mnemonic_vi") or f"Bộ thủ {c.get('radical') or '—'} · {c.get('unit_title') or 'HSK 4'}"
            c["mnemonics"] = [{"kind": "Giáo trình HSK 4", "content": m_content}]
            cards.append(c)

        # Also pull personal notebook / highlighted SRS cards (item_type = 'note')
        if only_mistakes:
            n_rows = conn.execute(
                """
                SELECT rc.*, n.hanzi, n.pinyin, n.han_viet, n.meaning_vi, n.note_text, n.tag, n.unit_no
                FROM review_cards rc
                JOIN user_notes n ON n.id = rc.item_id
                WHERE rc.user_id = ? AND rc.item_type = 'note' AND rc.lapses > 0
                ORDER BY rc.lapses DESC, rc.due_at ASC
                LIMIT 200
                """,
                (u["id"],),
            ).fetchall()
        else:
            n_rows = conn.execute(
                """
                SELECT rc.*, n.hanzi, n.pinyin, n.han_viet, n.meaning_vi, n.note_text, n.tag, n.unit_no
                FROM review_cards rc
                JOIN user_notes n ON n.id = rc.item_id
                WHERE rc.user_id = ? AND rc.item_type = 'note' AND rc.due_at <= ?
                ORDER BY rc.due_at ASC
                LIMIT 200
                """,
                (u["id"], now_iso),
            ).fetchall()
        for r in n_rows:
            c = dict(r)
            c["traditional"] = c["hanzi"]
            c["tone_numbers"] = ""
            c["han_viet_guessable"] = bool(c["han_viet"])
            c["examples"] = []
            c["unit_no"] = int(c.get("unit_no") or 0)
            c["source_tag"] = c.get("tag") or "Ghi chú"
            c["mnemonics"] = [{"kind": f"Ghi chú ({c.get('tag') or 'Cần nhớ'})", "content": c.get("note_text") or "Từ bạn tự ghi chú"}]
            cards.append(c)

        unit_counts = {}
        for c in cards:
            uk = str(int(c.get("unit_no") or 0))
            unit_counts[uk] = unit_counts.get(uk, 0) + 1
        total_cards_mode = len(cards)

        if unit_param != "" and unit_param != "all" and unit_param != "-1":
            try:
                uv = max(0, min(10, int(unit_param)))
                cards = [c for c in cards if int(c.get("unit_no") or 0) == uv]
            except ValueError:
                pass

        mistakes_count = conn.execute(
            "SELECT COUNT(*) AS c FROM review_cards WHERE user_id = ? AND lapses > 0",
            (u["id"],),
        ).fetchone()["c"]
        units = [
            dict(r)
            for r in conn.execute("SELECT unit_no, title_zh, title_vi FROM book_units ORDER BY unit_no").fetchall()
        ]

        return {
            "cards": cards,
            "mistakes_count": mistakes_count,
            "total_cards": total_cards_mode,
            "units": units,
            "unit_counts": unit_counts,
        }
    finally:
        conn.close()


@app.put("/api/reviews/cards/<card_id:int>")
def api_update_review_card_unit(card_id: int):
    data = json_body()
    try:
        new_u = max(0, min(10, int(data.get("unit_no") or 0)))
    except (TypeError, ValueError):
        new_u = 0
    conn = get_conn()
    try:
        u = current_user(conn)
        rc = conn.execute(
            "SELECT * FROM review_cards WHERE id = ? AND user_id = ?",
            (card_id, u["id"]),
        ).fetchone()
        if not rc:
            response.status = 404
            return {"error": "Không tìm thấy thẻ ôn tập."}
        now = datetime.utcnow().isoformat(timespec="seconds")
        if rc["item_type"] == "note":
            conn.execute(
                "UPDATE user_notes SET unit_no = ?, updated_at = ? WHERE id = ? AND user_id = ?",
                (new_u, now, rc["item_id"], u["id"]),
            )
            conn.commit()
        return {"ok": True, "card_id": card_id, "unit_no": new_u}
    finally:
        conn.close()


@app.delete("/api/reviews/cards/<card_id:int>")
def api_delete_review_card(card_id: int):
    conn = get_conn()
    try:
        u = current_user(conn)
        cur = conn.execute(
            "DELETE FROM review_cards WHERE id = ? AND user_id = ?",
            (card_id, u["id"]),
        )
        conn.commit()
        return {"deleted": cur.rowcount}
    finally:
        conn.close()


@app.post("/api/reviews/answer")
def api_review_answer():
    data = json_body()
    card_id = int(data.get("card_id", 0))
    quality = int(data.get("quality", 3))  # 1..4
    conn = get_conn()
    try:
        u = current_user(conn)
        card = conn.execute(
            "SELECT * FROM review_cards WHERE id = ? AND user_id = ?",
            (card_id, u["id"]),
        ).fetchone()
        if not card:
            response.status = 404
            return {"error": "Không tìm thấy thẻ ôn tập."}

        updated = compute_sm2(
            quality=quality,
            repetitions=card["repetitions"],
            interval_days=card["interval_days"],
            ease_factor=card["ease_factor"],
            lapses=card["lapses"],
        )
        now = datetime.utcnow().isoformat(timespec="seconds")
        conn.execute(
            """
            UPDATE review_cards
            SET repetitions = ?, interval_days = ?, ease_factor = ?, lapses = ?, due_at = ?, last_reviewed_at = ?
            WHERE id = ?
            """,
            (
                updated["repetitions"],
                updated["interval_days"],
                updated["ease_factor"],
                updated["lapses"],
                updated["due_at"],
                now,
                card_id,
            ),
        )
        touch_streak(conn, u["id"])
        conn.commit()
        return {"ok": True, "requeue_in_session": quality == 1, **updated}
    finally:
        conn.close()


# ---- Progress Dashboard (BR-42: Max 4 KPIs) ----

@app.get("/api/progress")
def api_progress():
    conn = get_conn()
    try:
        u = current_user(conn)
        mastered_words = conn.execute(
            "SELECT COUNT(*) AS c FROM review_cards WHERE user_id = ? AND repetitions >= 1",
            (u["id"],),
        ).fetchone()["c"]
        avg_speech_row = conn.execute(
            "SELECT AVG(total_score) AS a, COUNT(*) AS c FROM speech_attempts WHERE user_id = ?",
            (u["id"],),
        ).fetchone()
        avg_speech = int(round(avg_speech_row["a"])) if avg_speech_row["a"] is not None else 0

        avg_reflex_row = conn.execute(
            "SELECT AVG(response_ms) AS a FROM reflex_logs WHERE user_id = ? AND is_correct = 1",
            (u["id"],),
        ).fetchone()
        avg_reflex_ms = int(round(avg_reflex_row["a"])) if avg_reflex_row["a"] is not None else 0

        # Weekly reflex trend (last 8 data points grouped by date)
        reflex_series = [
            dict(r)
            for r in conn.execute(
                """
                SELECT substr(created_at, 1, 10) AS day, ROUND(AVG(response_ms)) AS avg_ms, COUNT(*) AS count
                FROM reflex_logs
                WHERE user_id = ? AND is_correct = 1
                GROUP BY day
                ORDER BY day DESC
                LIMIT 8
                """,
                (u["id"],),
            ).fetchall()
        ]
        reflex_series.reverse()

        recent_lessons = [
            dict(r)
            for r in conn.execute(
                """
                SELECT up.score, up.avg_reflex_ms, up.passed, up.completed_at, l.code, l.title
                FROM user_progress up
                JOIN lessons l ON l.id = up.lesson_id
                WHERE up.user_id = ?
                ORDER BY up.completed_at DESC
                LIMIT 6
                """,
                (u["id"],),
            ).fetchall()
        ]

        return {
            "kpis": {
                "streak_days": u["streak_days"],
                "mastered_words": mastered_words,
                "avg_speech_score": avg_speech,
                "avg_reflex_ms": avg_reflex_ms,
            },
            "reflex_series": reflex_series,
            "recent_lessons": recent_lessons,
        }
    finally:
        conn.close()


# ---- HSK 4 Curriculum Library & 4-Skill Training Hub ----

def _skill_stats_for_user(conn, user_id: int, unit_no: int = 0) -> dict:
    skills = ("listening", "speaking", "reading", "writing")
    out = {}
    for sk in skills:
        if unit_no > 0:
            total_items = conn.execute(
                "SELECT COUNT(*) AS c FROM skill_items WHERE skill = ? AND unit_no = ?",
                (sk, unit_no),
            ).fetchone()["c"]
            done_items = conn.execute(
                """
                SELECT COUNT(DISTINCT sa.item_id) AS c
                FROM skill_attempts sa
                JOIN skill_items si ON si.id = sa.item_id
                WHERE sa.user_id = ? AND sa.skill = ? AND sa.is_correct = 1 AND si.unit_no = ?
                """,
                (user_id, sk, unit_no),
            ).fetchone()["c"]
            avg_row = conn.execute(
                """
                SELECT AVG(sa.score) AS a, COUNT(*) AS n
                FROM skill_attempts sa
                JOIN skill_items si ON si.id = sa.item_id
                WHERE sa.user_id = ? AND sa.skill = ? AND si.unit_no = ?
                """,
                (user_id, sk, unit_no),
            ).fetchone()
        else:
            total_items = conn.execute(
                "SELECT COUNT(*) AS c FROM skill_items WHERE skill = ?",
                (sk,),
            ).fetchone()["c"]
            done_items = conn.execute(
                "SELECT COUNT(DISTINCT item_id) AS c FROM skill_attempts WHERE user_id = ? AND skill = ? AND is_correct = 1 AND item_id IS NOT NULL",
                (user_id, sk),
            ).fetchone()["c"]
            avg_row = conn.execute(
                "SELECT AVG(score) AS a, COUNT(*) AS n FROM skill_attempts WHERE user_id = ? AND skill = ?",
                (user_id, sk),
            ).fetchone()
        out[sk] = {
            "total_items": total_items,
            "completed_items": done_items,
            "attempts": avg_row["n"] or 0,
            "avg_score": int(round(avg_row["a"])) if avg_row["a"] is not None else 0,
            "pct": int(round((done_items / max(1, total_items)) * 100)),
        }
    return out


def _build_dynamic_listening(conn, unit_no: int = 0) -> list[dict]:
    if unit_no > 0:
        pool = [
            dict(r)
            for r in conn.execute(
                "SELECT id, hanzi, pinyin, tone_numbers, han_viet, meaning_vi FROM hsk_vocab WHERE unit_no = ? AND length(hanzi) >= 2 ORDER BY RANDOM() LIMIT 24",
                (unit_no,),
            ).fetchall()
        ]
    else:
        pool = []
    if len(pool) < 8:
        pool = [
            dict(r)
            for r in conn.execute(
                "SELECT id, hanzi, pinyin, tone_numbers, han_viet, meaning_vi FROM hsk_vocab WHERE hsk2_level = 4 AND length(hanzi) >= 2 ORDER BY RANDOM() LIMIT 24"
            ).fetchall()
        ]
    drills = []
    for i in range(0, min(20, len(pool) - 3), 4):
        group = pool[i : i + 4]
        target = group[0]
        opts = list(group)
        random.shuffle(opts)
        correct_idx = next(idx for idx, o in enumerate(opts) if o["id"] == target["id"])
        drills.append({
            "target_zh": target["hanzi"],
            "target_py": target["pinyin"],
            "target_tones": target["tone_numbers"],
            "target_hv": target["han_viet"],
            "correct_idx": correct_idx,
            "options": [{"hanzi": o["hanzi"], "meaning_vi": o["meaning_vi"], "hv": o["han_viet"]} for o in opts],
        })
    return drills


def _build_stroke_chars(conn, unit_no: int = 0) -> list[dict]:
    """Return unique characters strictly from the official unit's core 生词 (TEXTBOOK_CORE_VOCAB), in textbook order."""
    from hsk4_grammar_full import TEXTBOOK_CORE_VOCAB
    chars = []
    seen = set()
    unit_list = [unit_no] if unit_no in TEXTBOOK_CORE_VOCAB else list(range(1, 11))
    for u_no in unit_list:
        for w_hz in TEXTBOOK_CORE_VOCAB.get(u_no, []):
            cw = conn.execute(
                "SELECT hanzi, pinyin, han_viet, meaning_vi, radicals, mnemonic_vi, mnemonic_zh FROM hsk_vocab WHERE hanzi = ? LIMIT 1",
                (w_hz,),
            ).fetchone()
            cw_d = dict(cw) if cw else {"hanzi": w_hz, "pinyin": "", "han_viet": "", "meaning_vi": "", "radicals": "", "mnemonic_vi": "", "mnemonic_zh": ""}
            for ch in w_hz:
                if "\u4e00" <= ch <= "\u9fff" and ch not in seen:
                    seen.add(ch)
                    row = conn.execute(
                        "SELECT hanzi, pinyin, tone_numbers, han_viet, meaning_vi, radical, radicals, mnemonic_vi, mnemonic_zh FROM hsk_vocab WHERE hanzi = ? LIMIT 1",
                        (ch,),
                    ).fetchone()
                    if row:
                        item = dict(row)
                        item["unit_no"] = u_no
                        item["source_word"] = w_hz
                        item["source_meaning"] = cw_d["meaning_vi"]
                        if not item.get("radicals"):
                            item["radicals"] = cw_d["radicals"]
                        if not item.get("mnemonic_vi"):
                            item["mnemonic_vi"] = cw_d["mnemonic_vi"]
                        if not item.get("mnemonic_zh"):
                            item["mnemonic_zh"] = cw_d["mnemonic_zh"]
                        chars.append(item)
                    else:
                        chars.append({
                            "hanzi": ch,
                            "unit_no": u_no,
                            "pinyin": cw_d["pinyin"],
                            "tone_numbers": "",
                            "han_viet": cw_d["han_viet"],
                            "meaning_vi": cw_d["meaning_vi"],
                            "radical": "",
                            "radicals": cw_d["radicals"],
                            "mnemonic_vi": cw_d["mnemonic_vi"],
                            "mnemonic_zh": cw_d["mnemonic_zh"],
                            "source_word": w_hz,
                            "source_meaning": cw_d["meaning_vi"],
                        })
        if unit_no > 0:
            break
    return chars


@app.get("/api/hsk4/overview")
def api_hsk4_overview():
    conn = get_conn()
    try:
        u = current_user(conn)
        hsk4_v2 = conn.execute("SELECT COUNT(*) AS c FROM hsk_vocab WHERE hsk2_level = 4").fetchone()["c"]
        hsk4_v3 = conn.execute("SELECT COUNT(*) AS c FROM hsk_vocab WHERE hsk3_level = 4").fetchone()["c"]
        total_vocab = conn.execute("SELECT COUNT(*) AS c FROM hsk_vocab").fetchone()["c"]
        grammar_count = conn.execute("SELECT COUNT(*) AS c FROM hsk_grammar").fetchone()["c"]
        saved_hsk_srs = conn.execute(
            "SELECT COUNT(*) AS c FROM review_cards WHERE user_id = ? AND item_type = 'hsk_vocab'",
            (u["id"],),
        ).fetchone()["c"]

        unit_counts = {
            r["unit_no"]: r["c"]
            for r in conn.execute("SELECT unit_no, COUNT(*) AS c FROM hsk_vocab WHERE unit_no > 0 GROUP BY unit_no").fetchall()
        }
        core_unit_counts = {
            r["unit_no"]: r["c"]
            for r in conn.execute("SELECT unit_no, COUNT(*) AS c FROM hsk_vocab WHERE unit_no > 0 AND is_core = 1 GROUP BY unit_no").fetchall()
        }
        # Compute per-unit, per-skill totals and completions in 2 fast queries
        unit_skill_totals = {}
        for r in conn.execute("SELECT unit_no, skill, COUNT(*) AS c FROM skill_items GROUP BY unit_no, skill").fetchall():
            unit_skill_totals.setdefault(r["unit_no"], {})[r["skill"]] = r["c"]

        unit_skill_done = {}
        for r in conn.execute(
            """
            SELECT si.unit_no, si.skill, COUNT(DISTINCT sa.item_id) AS c
            FROM skill_attempts sa
            JOIN skill_items si ON si.id = sa.item_id
            WHERE sa.user_id = ? AND sa.is_correct = 1
            GROUP BY si.unit_no, si.skill
            """,
            (u["id"],),
        ).fetchall():
            unit_skill_done.setdefault(r["unit_no"], {})[r["skill"]] = r["c"]

        book_rows = conn.execute("SELECT * FROM book_units ORDER BY unit_no").fetchall()
        units = []
        for br in book_rows:
            ud = dict(br)
            ud.pop("practice_json", None)
            tx = json.loads(ud.pop("texts_json", None) or "{}")
            uno = ud["unit_no"]
            ud["word_count"] = unit_counts.get(uno, 0)
            ud["core_word_count"] = core_unit_counts.get(uno, 0)
            ud["title"] = ud["title_vi"]
            ud["texts_count"] = len(tx.get("dialogues") or []) + len(tx.get("passages") or [])
            sk_prog = {}
            done_sum = 0
            tot_sum = 0
            for sk in ("listening", "speaking", "reading", "writing"):
                t_c = unit_skill_totals.get(uno, {}).get(sk, 0)
                d_c = unit_skill_done.get(uno, {}).get(sk, 0)
                sk_prog[sk] = {"done": d_c, "total": t_c}
                done_sum += d_c
                tot_sum += t_c
            ud["skill_progress"] = sk_prog
            ud["completed_items"] = done_sum
            ud["total_items"] = tot_sum
            units.append(ud)
        if not units:
            units = [{"unit_no": no, "title": title, "title_vi": title, "title_zh": title, "word_count": unit_counts.get(no, 0)} for no, title in HSK4_UNITS]

        notes_count = conn.execute("SELECT COUNT(*) AS c FROM user_notes WHERE user_id = ?", (u["id"],)).fetchone()["c"]

        return {
            "stats": {
                "hsk4_v2": hsk4_v2,
                "hsk4_v3": hsk4_v3,
                "total_vocab": total_vocab,
                "grammar_count": grammar_count,
                "saved_srs": saved_hsk_srs,
                "notes_count": notes_count,
            },
            "units": units,
            "skills": _skill_stats_for_user(conn, u["id"]),
        }
    finally:
        conn.close()


@app.get("/api/hsk4/vocab")
def api_hsk4_vocab():
    q = (request.query.getunicode("q") or "").strip()
    std = (request.query.get("std") or "hsk2").strip()
    level = int(request.query.get("level") or 4)
    unit_no = int(request.query.get("unit") or 0)
    page = max(1, int(request.query.get("page") or 1))
    limit = min(60, max(12, int(request.query.get("limit") or 24)))
    offset = (page - 1) * limit

    conn = get_conn()
    try:
        u = current_user(conn)
        where = []
        params = []

        if q:
            where.append("(hanzi LIKE ? OR pinyin LIKE ? OR han_viet LIKE ? OR meaning_vi LIKE ?)")
            like = f"%{q}%"
            params.extend([like, like, like, like])
        else:
            if unit_no > 0:
                where.append("unit_no = ?")
                params.append(unit_no)
            elif level in (1, 2, 3, 4):
                col = "hsk3_level" if std == "hsk3" else "hsk2_level"
                where.append(f"{col} = ?")
                params.append(level)

        clause = ("WHERE " + " AND ".join(where)) if where else ""
        total = conn.execute(f"SELECT COUNT(*) AS c FROM hsk_vocab {clause}", params).fetchone()["c"]
        rows = conn.execute(
            f"SELECT * FROM hsk_vocab {clause} ORDER BY is_core DESC, frequency ASC LIMIT ? OFFSET ?",
            (*params, limit, offset),
        ).fetchall()

        srs_ids = {
            r["item_id"]
            for r in conn.execute(
                "SELECT item_id FROM review_cards WHERE user_id = ? AND item_type = 'hsk_vocab'",
                (u["id"],),
            ).fetchall()
        }

        items = []
        for r in rows:
            d = dict(r)
            d["in_srs"] = d["id"] in srs_ids
            items.append(d)

        return {"items": items, "total": total, "page": page, "limit": limit}
    finally:
        conn.close()


@app.post("/api/hsk4/vocab/<vocab_id:int>/srs")
def api_hsk4_add_srs(vocab_id: int):
    conn = get_conn()
    try:
        u = current_user(conn)
        v = conn.execute("SELECT id, hanzi FROM hsk_vocab WHERE id = ?", (vocab_id,)).fetchone()
        if not v:
            response.status = 404
            return {"error": "Không tìm thấy từ vựng."}
        now_iso = datetime.utcnow().isoformat(timespec="seconds")
        conn.execute(
            """
            INSERT OR IGNORE INTO review_cards (user_id, item_type, item_id, due_at, interval_days, ease_factor, repetitions, lapses)
            VALUES (?, 'hsk_vocab', ?, ?, 0, 2.5, 0, 0)
            """,
            (u["id"], vocab_id, now_iso),
        )
        conn.commit()
        return {"ok": True, "vocab_id": vocab_id, "hanzi": v["hanzi"]}
    finally:
        conn.close()


@app.get("/api/hsk4/grammar")
def api_hsk4_grammar():
    unit_no = int(request.query.get("unit") or 0)
    conn = get_conn()
    try:
        if unit_no > 0:
            rows = conn.execute("SELECT * FROM hsk_grammar WHERE unit_no = ? ORDER BY id", (unit_no,)).fetchall()
        else:
            rows = conn.execute("SELECT * FROM hsk_grammar ORDER BY unit_no, id").fetchall()
        items = []
        for r in rows:
            d = dict(r)
            d["chunks"] = json.loads(d.pop("chunks_json") or "[]")
            d["quiz"] = json.loads(d.pop("quiz_json", None) or "{}")
            items.append(d)
        return {"grammar": items}
    finally:
        conn.close()


@app.get("/api/skills/<skill>")
def api_get_skill(skill: str):
    if skill not in ("listening", "speaking", "reading", "writing"):
        response.status = 404
        return {"error": "Kỹ năng không hợp lệ."}
    unit_no = int(request.query.get("unit") or 0)
    conn = get_conn()
    try:
        u = current_user(conn)
        if unit_no > 0:
            rows = conn.execute(
                "SELECT * FROM skill_items WHERE skill = ? AND unit_no = ? ORDER BY id",
                (skill, unit_no),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT * FROM skill_items WHERE skill = ? ORDER BY unit_no, id",
                (skill,),
            ).fetchall()
        done_ids = {
            r["item_id"]
            for r in conn.execute(
                "SELECT item_id FROM skill_attempts WHERE user_id = ? AND skill = ? AND is_correct = 1",
                (u["id"], skill),
            ).fetchall()
        }
        units = [
            dict(r)
            for r in conn.execute(
                "SELECT unit_no, title_zh, title_vi, pinyin, illustration_key FROM book_units ORDER BY unit_no"
            ).fetchall()
        ]
        unit_lookup = {un["unit_no"]: un for un in units}
        items = []
        for r in rows:
            d = dict(r)
            d["data"] = json.loads(d.pop("data_json") or "{}")
            d["completed"] = d["id"] in done_ids
            u_meta = unit_lookup.get(d["unit_no"])
            if u_meta:
                d["unit_title_zh"] = u_meta["title_zh"]
                d["unit_title_vi"] = u_meta["title_vi"]
            items.append(d)

        dynamic_drills = []
        workbook_audio = []
        workbook_reading = []
        workbook_writing = []
        if skill == "listening":
            dynamic_drills = []
            q_units = conn.execute(
                "SELECT unit_no, title_zh, title_vi, texts_json FROM book_units"
                + (" WHERE unit_no = ?" if unit_no > 0 else " ORDER BY unit_no"),
                (unit_no,) if unit_no > 0 else (),
            ).fetchall()
            for bu in q_units:
                tx = json.loads(bu["texts_json"] or "{}")
                for tr in tx.get("workbook_audio") or []:
                    workbook_audio.append({"unit_no": bu["unit_no"], "unit_title_zh": bu["title_zh"], "unit_title_vi": bu["title_vi"], **tr})
        elif skill == "reading":
            q_units = conn.execute(
                "SELECT unit_no, title_zh, title_vi, texts_json FROM book_units"
                + (" WHERE unit_no = ?" if unit_no > 0 else " ORDER BY unit_no"),
                (unit_no,) if unit_no > 0 else (),
            ).fetchall()
            for bu in q_units:
                tx = json.loads(bu["texts_json"] or "{}")
                if tx.get("workbook_reading"):
                    workbook_reading.append({"unit_no": bu["unit_no"], "unit_title_zh": bu["title_zh"], "unit_title_vi": bu["title_vi"], **tx["workbook_reading"]})
        elif skill == "writing":
            dynamic_drills = _build_stroke_chars(conn, unit_no)
            q_units = conn.execute(
                "SELECT unit_no, title_zh, title_vi, texts_json FROM book_units"
                + (" WHERE unit_no = ?" if unit_no > 0 else " ORDER BY unit_no"),
                (unit_no,) if unit_no > 0 else (),
            ).fetchall()
            for bu in q_units:
                tx = json.loads(bu["texts_json"] or "{}")
                if tx.get("workbook_writing"):
                    workbook_writing.append({"unit_no": bu["unit_no"], "unit_title_zh": bu["title_zh"], "unit_title_vi": bu["title_vi"], **tx["workbook_writing"]})
        elif skill == "speaking":
            # Pull textbook dialogues & passages (with real studio MP3 audio_url!) for reading aloud / roleplay
            q_units = conn.execute(
                "SELECT unit_no, title_zh, title_vi, texts_json FROM book_units"
                + (" WHERE unit_no = ?" if unit_no > 0 else " ORDER BY unit_no"),
                (unit_no,) if unit_no > 0 else (),
            ).fetchall()
            for bu in q_units:
                tx = json.loads(bu["texts_json"] or "{}")
                for dlg in tx.get("dialogues") or []:
                    dynamic_drills.append({"kind": "dialogue", "unit_no": bu["unit_no"], "unit_title_zh": bu["title_zh"], "unit_title_vi": bu["title_vi"], **dlg})
                for psg in tx.get("passages") or []:
                    dynamic_drills.append({"kind": "passage", "unit_no": bu["unit_no"], "unit_title_zh": bu["title_zh"], "unit_title_vi": bu["title_vi"], **psg})

        return {
            "skill": skill,
            "unit_no": unit_no,
            "units": units,
            "items": items,
            "dynamic_drills": dynamic_drills,
            "workbook_audio": workbook_audio,
            "workbook_reading": workbook_reading,
            "workbook_writing": workbook_writing,
            "stats": (
                {"total_items": len(workbook_reading) * 21, "completed_items": 0, "pct": 0}
                if skill == "reading" and workbook_reading
                else {"total_items": len(workbook_writing) * 7, "completed_items": 0, "pct": 0}
                if skill == "writing" and workbook_writing
                else _skill_stats_for_user(conn, u["id"], unit_no=unit_no)[skill]
            ),
        }
    finally:
        conn.close()


@app.post("/api/skills/attempt")
def api_skill_attempt():
    data = json_body()
    skill = data.get("skill") or "listening"
    if skill not in ("listening", "speaking", "reading", "writing"):
        response.status = 400
        return {"error": "Kỹ năng không hợp lệ."}
    conn = get_conn()
    try:
        u = current_user(conn)
        now = datetime.utcnow().isoformat(timespec="seconds")
        conn.execute(
            """
            INSERT INTO skill_attempts (user_id, skill, item_id, score, is_correct, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                u["id"],
                skill,
                data.get("item_id"),
                max(0, min(100, int(data.get("score", 100)))),
                1 if data.get("is_correct", True) else 0,
                now,
            ),
        )
        touch_streak(conn, u["id"])
        conn.commit()
        return {"ok": True, "stats": _skill_stats_for_user(conn, u["id"])[skill]}
    finally:
        conn.close()


# ---- Textbook Units (Giáo trình chuẩn HSK 4 Tập 1) & Personal Notes ----

@app.get("/api/book/units/<unit_no:int>")
def api_book_unit_detail(unit_no: int):
    conn = get_conn()
    try:
        u = current_user(conn)
        row = conn.execute("SELECT * FROM book_units WHERE unit_no = ?", (unit_no,)).fetchone()
        if not row:
            response.status = 404
            return {"error": "Không tìm thấy bài học trong giáo trình."}
        unit = dict(row)
        unit["practice"] = json.loads(unit.pop("practice_json") or "{}")
        unit["texts"] = json.loads(unit.pop("texts_json", None) or "{}")

        from hsk4_grammar_full import TEXTBOOK_CORE_VOCAB
        order_map = {hz: idx for idx, hz in enumerate(TEXTBOOK_CORE_VOCAB.get(unit_no, []))}
        vocab_rows = conn.execute(
            "SELECT * FROM hsk_vocab WHERE unit_no = ? AND is_core = 1",
            (unit_no,),
        ).fetchall()
        vocab_rows = sorted(vocab_rows, key=lambda r: order_map.get(r["hanzi"], 999))
        srs_ids = {
            r["item_id"]
            for r in conn.execute(
                "SELECT item_id FROM review_cards WHERE user_id = ? AND item_type = 'hsk_vocab'",
                (u["id"],),
            ).fetchall()
        }
        vocab = []
        for vr in vocab_rows:
            vd = dict(vr)
            vd["in_srs"] = vd["id"] in srs_ids
            vocab.append(vd)

        grammar_rows = conn.execute(
            "SELECT * FROM hsk_grammar WHERE unit_no = ? ORDER BY id",
            (unit_no,),
        ).fetchall()
        grammar = []
        for gr in grammar_rows:
            gd = dict(gr)
            gd["chunks"] = json.loads(gd.pop("chunks_json") or "[]")
            gd["quiz"] = json.loads(gd.pop("quiz_json", None) or "{}")
            grammar.append(gd)

        notes = [
            dict(r)
            for r in conn.execute(
                "SELECT * FROM user_notes WHERE user_id = ? AND unit_no = ? ORDER BY updated_at DESC",
                (u["id"], unit_no),
            ).fetchall()
        ]

        # Pull all unified 4-skill exercises for this textbook chapter (3 Listening, 3 Speaking, 3 Reading, 3 Writing)
        done_ids = {
            r["item_id"]
            for r in conn.execute(
                "SELECT item_id FROM skill_attempts WHERE user_id = ? AND is_correct = 1 AND item_id IS NOT NULL",
                (u["id"],),
            ).fetchall()
        }
        skills_items = {"listening": [], "speaking": [], "reading": [], "writing": []}
        for sr in conn.execute(
            "SELECT * FROM skill_items WHERE unit_no = ? ORDER BY id",
            (unit_no,),
        ).fetchall():
            sd = dict(sr)
            sd["data"] = json.loads(sd.pop("data_json") or "{}")
            sd["completed"] = sd["id"] in done_ids
            sd["unit_title_zh"] = unit["title_zh"]
            sd["unit_title_vi"] = unit["title_vi"]
            if sd["skill"] in skills_items:
                skills_items[sd["skill"]].append(sd)

        skill_stats = _skill_stats_for_user(conn, u["id"], unit_no=unit_no)
        dynamic_listening = _build_dynamic_listening(conn, unit_no=unit_no)
        stroke_chars = _build_stroke_chars(conn, unit_no=unit_no)

        return {
            "unit": unit,
            "texts": unit["texts"],
            "vocab": vocab,
            "grammar": grammar,
            "notes": notes,
            "skills_items": skills_items,
            "skill_stats": skill_stats,
            "dynamic_listening": dynamic_listening,
            "stroke_chars": stroke_chars,
        }
    finally:
        conn.close()


def _resolve_unit_no_for_hanzi(conn, hanzi: str) -> int:
    hz = (hanzi or "").strip()
    if not hz:
        return 0
    row = conn.execute(
        "SELECT unit_no FROM hsk_vocab WHERE hanzi = ? AND is_core = 1 AND unit_no BETWEEN 1 AND 10 LIMIT 1",
        (hz,),
    ).fetchone()
    return int(row["unit_no"]) if row else 0


@app.get("/api/notes")
def api_list_notes():
    q = (request.query.getunicode("q") or "").strip()
    tag = (request.query.getunicode("tag") or "").strip()
    unit_param = (request.query.getunicode("unit") or "").strip()
    conn = get_conn()
    try:
        u = current_user(conn)
        # Auto-classify legacy saved notes whose hanzi matches an official HSK 4 core word
        unassigned = conn.execute(
            "SELECT id, hanzi FROM user_notes WHERE user_id = ? AND (unit_no IS NULL OR unit_no = 0)",
            (u["id"],),
        ).fetchall()
        updated_any = False
        for ur in unassigned:
            detected = _resolve_unit_no_for_hanzi(conn, ur["hanzi"])
            if detected > 0:
                conn.execute("UPDATE user_notes SET unit_no = ? WHERE id = ?", (detected, ur["id"]))
                updated_any = True
        if updated_any:
            conn.commit()

        where = ["user_id = ?"]
        params = [u["id"]]
        if q:
            where.append("(hanzi LIKE ? OR pinyin LIKE ? OR meaning_vi LIKE ? OR note_text LIKE ?)")
            like = f"%{q}%"
            params.extend([like, like, like, like])
        if tag:
            where.append("tag = ?")
            params.append(tag)
        if unit_param != "" and unit_param != "all" and unit_param != "-1":
            try:
                u_val = int(unit_param)
                where.append("unit_no = ?")
                params.append(max(0, min(10, u_val)))
            except ValueError:
                pass
        rows = conn.execute(
            f"SELECT * FROM user_notes WHERE {' AND '.join(where)} ORDER BY updated_at DESC",
            params,
        ).fetchall()
        srs_note_ids = {
            r["item_id"]
            for r in conn.execute(
                "SELECT item_id FROM review_cards WHERE user_id = ? AND item_type = 'note'",
                (u["id"],),
            ).fetchall()
        }
        notes = []
        for r in rows:
            d = dict(r)
            d["unit_no"] = int(d.get("unit_no") or 0)
            d["in_srs"] = d["id"] in srs_note_ids
            notes.append(d)
        tags = [
            r["tag"]
            for r in conn.execute(
                "SELECT DISTINCT tag FROM user_notes WHERE user_id = ? AND tag != '' ORDER BY tag",
                (u["id"],),
            ).fetchall()
        ]
        units = [
            dict(r)
            for r in conn.execute(
                "SELECT unit_no, title_zh, title_vi FROM book_units ORDER BY unit_no"
            ).fetchall()
        ]
        unit_counts = {
            str(r["unit_no"] or 0): r["c"]
            for r in conn.execute(
                "SELECT unit_no, COUNT(*) AS c FROM user_notes WHERE user_id = ? GROUP BY unit_no",
                (u["id"],),
            ).fetchall()
        }
        return {"notes": notes, "tags": tags, "units": units, "unit_counts": unit_counts}
    finally:
        conn.close()


@app.post("/api/notes")
def api_create_note():
    data = json_body()
    hanzi = (data.get("hanzi") or "").strip()
    if not hanzi:
        response.status = 400
        return {"error": "Vui lòng nhập từ hoặc câu tiếng Trung cần nhớ."}

    conn = get_conn()
    try:
        u = current_user(conn)
        pinyin = (data.get("pinyin") or "").strip()
        han_viet = (data.get("han_viet") or "").strip()
        meaning_vi = (data.get("meaning_vi") or "").strip()
        raw_unit = int(data.get("unit_no") or 0)
        if raw_unit < 0 or raw_unit > 10:
            raw_unit = 0
        unit_no = raw_unit if raw_unit > 0 else _resolve_unit_no_for_hanzi(conn, hanzi)

        # Smart auto-fill from the 3,330-word HSK SQLite dictionary or phrase segmenter if fields left blank
        if not (pinyin and meaning_vi):
            hit = conn.execute(
                "SELECT pinyin, han_viet, meaning_vi, unit_no FROM hsk_vocab WHERE hanzi = ? ORDER BY is_core DESC LIMIT 1",
                (hanzi,),
            ).fetchone()
            if hit:
                pinyin = pinyin or hit["pinyin"]
                han_viet = han_viet or hit["han_viet"]
                meaning_vi = meaning_vi or hit["meaning_vi"]
                if unit_no == 0 and hit["unit_no"]:
                    unit_no = int(hit["unit_no"])
            else:
                tr = translate_chinese_selection(hanzi)
                pinyin = pinyin or tr.get("phrase_pinyin", "")
                han_viet = han_viet or tr.get("phrase_han_viet", "")
                meaning_vi = meaning_vi or tr.get("phrase_vi", "")

        now = datetime.utcnow().isoformat(timespec="seconds")
        existing = conn.execute(
            "SELECT * FROM user_notes WHERE user_id = ? AND hanzi = ? LIMIT 1",
            (u["id"], hanzi),
        ).fetchone()
        already_in_srs = False
        if existing:
            note_id = existing["id"]
            new_u = int(existing["unit_no"] or 0)
            if new_u == 0 and unit_no > 0:
                new_u = unit_no
            new_note_text = (data.get("note_text") or "").strip() or existing["note_text"]
            new_py = pinyin or existing["pinyin"]
            new_hv = (han_viet or existing["han_viet"]).upper()
            new_vi = meaning_vi or existing["meaning_vi"]
            conn.execute(
                """
                UPDATE user_notes
                SET unit_no = ?, note_text = ?, pinyin = ?, han_viet = ?, meaning_vi = ?, updated_at = ?
                WHERE id = ?
                """,
                (new_u, new_note_text, new_py, new_hv, new_vi, now, note_id),
            )
            chk = conn.execute(
                "SELECT id FROM review_cards WHERE user_id = ? AND item_type = 'note' AND item_id = ? LIMIT 1",
                (u["id"], note_id),
            ).fetchone()
            already_in_srs = bool(chk)
            if data.get("add_to_srs") and not chk:
                conn.execute(
                    """
                    INSERT OR IGNORE INTO review_cards (user_id, item_type, item_id, due_at, interval_days, ease_factor, repetitions, lapses)
                    VALUES (?, 'note', ?, ?, 0, 2.5, 0, 0)
                    """,
                    (u["id"], note_id, now),
                )
            conn.commit()
            refreshed = conn.execute("SELECT * FROM user_notes WHERE id = ?", (note_id,)).fetchone()
            out = dict(refreshed)
            out["in_srs"] = bool(chk) or bool(data.get("add_to_srs"))
            return {"note": out, "already_in_srs": already_in_srs, "already_exists": True}

        cur = conn.execute(
            """
            INSERT INTO user_notes (user_id, hanzi, pinyin, han_viet, meaning_vi, note_text, tag, unit_no, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                u["id"], hanzi, pinyin, han_viet.upper(), meaning_vi,
                (data.get("note_text") or "").strip(),
                (data.get("tag") or "Cần nhớ").strip() or "Cần nhớ",
                unit_no,
                now, now,
            ),
        )
        note_id = cur.lastrowid
        if data.get("add_to_srs"):
            conn.execute(
                """
                INSERT OR IGNORE INTO review_cards (user_id, item_type, item_id, due_at, interval_days, ease_factor, repetitions, lapses)
                VALUES (?, 'note', ?, ?, 0, 2.5, 0, 0)
                """,
                (u["id"], note_id, now),
            )
        conn.commit()
        row = conn.execute("SELECT * FROM user_notes WHERE id = ?", (note_id,)).fetchone()
        out = dict(row)
        out["in_srs"] = bool(data.get("add_to_srs"))
        return {"note": out, "already_in_srs": already_in_srs}
    finally:
        conn.close()


@app.put("/api/notes/<note_id:int>")
def api_update_note(note_id: int):
    data = json_body()
    conn = get_conn()
    try:
        u = current_user(conn)
        existing = conn.execute("SELECT * FROM user_notes WHERE id = ? AND user_id = ?", (note_id, u["id"])).fetchone()
        if not existing:
            response.status = 404
            return {"error": "Không tìm thấy ghi chú."}
        now = datetime.utcnow().isoformat(timespec="seconds")
        new_unit_no = int(existing["unit_no"] or 0)
        if "unit_no" in data:
            try:
                v = int(data.get("unit_no") or 0)
                new_unit_no = v if 0 <= v <= 10 else 0
            except (TypeError, ValueError):
                pass
        conn.execute(
            """
            UPDATE user_notes
            SET hanzi = ?, pinyin = ?, han_viet = ?, meaning_vi = ?, note_text = ?, tag = ?, unit_no = ?, updated_at = ?
            WHERE id = ? AND user_id = ?
            """,
            (
                (data.get("hanzi") or existing["hanzi"]).strip(),
                (data.get("pinyin") if "pinyin" in data else existing["pinyin"]).strip(),
                (data.get("han_viet") if "han_viet" in data else existing["han_viet"]).strip().upper(),
                (data.get("meaning_vi") if "meaning_vi" in data else existing["meaning_vi"]).strip(),
                (data.get("note_text") if "note_text" in data else existing["note_text"]).strip(),
                (data.get("tag") if "tag" in data else existing["tag"]).strip() or "Cần nhớ",
                new_unit_no,
                now, note_id, u["id"],
            ),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM user_notes WHERE id = ?", (note_id,)).fetchone()
        return {"note": dict(row)}
    finally:
        conn.close()


@app.delete("/api/notes/<note_id:int>")
def api_delete_note(note_id: int):
    conn = get_conn()
    try:
        u = current_user(conn)
        conn.execute("DELETE FROM review_cards WHERE user_id = ? AND item_type = 'note' AND item_id = ?", (u["id"], note_id))
        cur = conn.execute("DELETE FROM user_notes WHERE id = ? AND user_id = ?", (note_id, u["id"]))
        conn.commit()
        return {"deleted": cur.rowcount}
    finally:
        conn.close()


@app.post("/api/notes/<note_id:int>/srs")
def api_note_add_srs(note_id: int):
    conn = get_conn()
    try:
        u = current_user(conn)
        row = conn.execute("SELECT id, hanzi FROM user_notes WHERE id = ? AND user_id = ?", (note_id, u["id"])).fetchone()
        if not row:
            response.status = 404
            return {"error": "Không tìm thấy ghi chú."}
        now = datetime.utcnow().isoformat(timespec="seconds")
        conn.execute(
            """
            INSERT OR IGNORE INTO review_cards (user_id, item_type, item_id, due_at, interval_days, ease_factor, repetitions, lapses)
            VALUES (?, 'note', ?, ?, 0, 2.5, 0, 0)
            """,
            (u["id"], note_id, now),
        )
        conn.commit()
        return {"ok": True, "note_id": note_id, "hanzi": row["hanzi"]}
    finally:
        conn.close()


# ---- Content Admin & Sources (BR-50..53) ----

@app.get("/api/sources")
def api_sources():
    conn = get_conn()
    try:
        rows = [dict(r) for r in conn.execute("SELECT * FROM sources ORDER BY id").fetchall()]
        return {"sources": rows}
    finally:
        conn.close()


@app.get("/api/admin/words")
def api_admin_list_words():
    conn = get_conn()
    try:
        rows = conn.execute("SELECT * FROM words ORDER BY id DESC LIMIT 60").fetchall()
        return {"words": [enrich_word(conn, r) for r in rows]}
    finally:
        conn.close()


@app.post("/api/admin/words")
def api_admin_add_word():
    data = json_body()
    required = ("hanzi", "pinyin", "han_viet", "meaning_vi", "mnemonic")
    missing = [k for k in required if not str(data.get(k) or "").strip()]
    if missing:
        response.status = 400
        return {"error": f"Thiếu trường bắt buộc (BR-11): {', '.join(missing)}"}

    conn = get_conn()
    try:
        cur = conn.execute(
            """
            INSERT INTO words (
                hanzi, traditional, pinyin, tone_numbers, han_viet, han_viet_guessable,
                meaning_vi, pos, hsk_level, illustration_key, lesson_id, examples_json
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["hanzi"].strip(),
                (data.get("traditional") or data["hanzi"]).strip(),
                data["pinyin"].strip(),
                (data.get("tone_numbers") or "1").strip(),
                data["han_viet"].strip().upper(),
                1 if data.get("han_viet_guessable") else 0,
                data["meaning_vi"].strip(),
                (data.get("pos") or "danh từ").strip(),
                int(data.get("hsk_level") or 1),
                data.get("illustration_key") or "spark",
                data.get("lesson_id") or None,
                json.dumps(data.get("examples") or [], ensure_ascii=False),
            ),
        )
        word_id = cur.lastrowid
        conn.execute(
            "INSERT INTO mnemonics (word_id, kind, content, approved) VALUES (?, ?, ?, 1)",
            (word_id, data.get("mnemonic_kind") or "bộ thủ", data["mnemonic"].strip()),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM words WHERE id = ?", (word_id,)).fetchone()
        return {"word": enrich_word(conn, row)}
    except Exception as exc:
        response.status = 400
        return {"error": f"Không thể thêm từ: {exc}"}
    finally:
        conn.close()


@app.post("/api/admin/words/csv")
def api_admin_import_csv():
    """BR-52: Bulk CSV import with line-by-line error reporting."""
    data = json_body()
    csv_text = (data.get("csv_text") or "").strip()
    if not csv_text:
        response.status = 400
        return {"error": "Vui lòng dán nội dung CSV (hanzi,pinyin,han_viet,meaning_vi,mnemonic)."}

    reader = csv.DictReader(io.StringIO(csv_text))
    added = 0
    errors = []
    conn = get_conn()
    try:
        for line_no, row in enumerate(reader, start=2):
            hanzi = (row.get("hanzi") or "").strip()
            pinyin = (row.get("pinyin") or "").strip()
            han_viet = (row.get("han_viet") or "").strip()
            meaning = (row.get("meaning_vi") or "").strip()
            mnemonic = (row.get("mnemonic") or "").strip()
            if not (hanzi and pinyin and han_viet and meaning and mnemonic):
                errors.append(f"Dòng {line_no}: thiếu trường bắt buộc (hanzi, pinyin, han_viet, meaning_vi, mnemonic).")
                continue
            try:
                cur = conn.execute(
                    """
                    INSERT INTO words (hanzi, traditional, pinyin, tone_numbers, han_viet, han_viet_guessable, meaning_vi, pos, hsk_level, illustration_key, examples_json)
                    VALUES (?, ?, ?, '1', ?, 0, ?, 'danh từ', 1, 'spark', '[]')
                    """,
                    (hanzi, hanzi, pinyin, han_viet.upper(), meaning),
                )
                conn.execute(
                    "INSERT INTO mnemonics (word_id, kind, content, approved) VALUES (?, 'móc nhớ', ?, 1)",
                    (cur.lastrowid, mnemonic),
                )
                added += 1
            except Exception as exc:
                errors.append(f"Dòng {line_no} ({hanzi}): {exc}")
        conn.commit()
        return {"added": added, "errors": errors}
    finally:
        conn.close()


# ---- Multi-threaded WSGI server runner ----

class ThreadedWSGIServer(ThreadingMixIn, WSGIServer):
    daemon_threads = True


class QuietHandler(WSGIRequestHandler):
    def log_message(self, format, *args):
        print(f"[{self.log_date_time_string()}] {format % args}")


def run_server(host: str = "127.0.0.1", port: int = 8000):
    seed_all()
    ingest_hsk4_curriculum()
    httpd = make_server(host, port, app, server_class=ThreadedWSGIServer, handler_class=QuietHandler)
    print(f"HánXuôi (Lightweight SQLite Web) đang chạy tại: http://{host}:{port}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng máy chủ.")


if __name__ == "__main__":
    run_server(
        host=os.environ.get("HOST", "127.0.0.1"),
        port=int(os.environ.get("PORT", "8000")),
    )
