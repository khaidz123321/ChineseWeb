"""
Detailed, Fair, and Encouraging Scoring Engine for HánXuôi (HSK 4)
Covers:
  1. Speaking Rubric (Repeat / Shadowing & HSKK Part 3 Open Q&A)
     - Sequence alignment with homophone & near-pinyin forgiveness (Vietnamese-learner aware)
     - 4 transparent dimensions: Pronunciation, Tones, Completeness/Content, Fluency/Pace
  2. Writing Rubric
     - Sentence Making (看词造句): Keyword (+ separable verb 离合词 recognition),
       Grammar & HSK 4 pattern detection, Vocabulary richness (119k dict), Presentation/Punctuation
     - Handwriting / 田字格 Stroke Canvas: Coverage, Shape Precision (anti-scribble),
       Grid Balance/Centering, Stroke Discipline + quadrant-specific bilingual tips
"""
from __future__ import annotations

import difflib
import re
import unicodedata
from typing import Callable


# ---- Pinyin normalization & near-pronunciation helpers ----

_TONE_MARKS = {
    "ā": ("a", 1), "á": ("a", 2), "ǎ": ("a", 3), "à": ("a", 4),
    "ē": ("e", 1), "é": ("e", 2), "ě": ("e", 3), "è": ("e", 4),
    "ī": ("i", 1), "í": ("i", 2), "ǐ": ("i", 3), "ì": ("i", 4),
    "ō": ("o", 1), "ó": ("o", 2), "ǒ": ("o", 3), "ò": ("o", 4),
    "ū": ("u", 1), "ú": ("u", 2), "ǔ": ("u", 3), "ù": ("u", 4),
    "ǖ": ("v", 1), "ǘ": ("v", 2), "ǚ": ("v", 3), "ǜ": ("v", 4),
    "ü": ("v", 5),
}

# Common Vietnamese-learner confusable Mandarin sound pairs (for gentle partial credit + targeted advice)
_NEAR_INITIALS = {
    frozenset({"zh", "z"}), frozenset({"ch", "c"}), frozenset({"sh", "s"}),
    frozenset({"j", "zh"}), frozenset({"q", "ch"}), frozenset({"x", "sh"}),
    frozenset({"n", "l"}), frozenset({"r", "l"}), frozenset({"f", "h"}),
    frozenset({"b", "p"}), frozenset({"d", "t"}), frozenset({"g", "k"}),
}
_NEAR_FINALS = {
    frozenset({"in", "ing"}), frozenset({"en", "eng"}), frozenset({"an", "ang"}),
    frozenset({"ian", "iang"}), frozenset({"uan", "uang"}), frozenset({"u", "v"}),
    frozenset({"ui", "ei"}), frozenset({"iu", "ou"}),
}

_INITIALS_LIST = ("zh", "ch", "sh", "b", "p", "m", "f", "d", "t", "n", "l", "g", "k", "h", "j", "q", "x", "r", "z", "c", "s", "y", "w")


def parse_pinyin_syllable(raw: str) -> tuple[str, int]:
    """Return (base_syllable_without_tone, tone_1_to_5)."""
    s = (raw or "").strip().lower()
    if not s:
        return "", 5
    # Numeric pinyin like "hao3"
    m = re.match(r"^([a-zvü:]+)([1-5])$", s)
    if m:
        base = m.group(1).replace("u:", "v").replace("ü", "v")
        return base, int(m.group(2))
    out = []
    tone = 5
    for ch in s:
        if ch in _TONE_MARKS:
            c_base, c_tone = _TONE_MARKS[ch]
            out.append(c_base)
            if c_tone != 5:
                tone = c_tone
        elif "a" <= ch <= "z":
            out.append(ch)
    return "".join(out), tone


def _split_initial_final(base: str) -> tuple[str, str]:
    for ini in _INITIALS_LIST:
        if base.startswith(ini):
            return ini, base[len(ini):]
    return "", base


def pinyin_similarity(py_a: str, py_b: str) -> str:
    """
    Classify pronunciation closeness between two Mandarin syllables:
      'exact'     -> identical syllable + tone (homophone!)
      'tone_only' -> identical base syllable, different tone
      'near'      -> confusable initial/final (zh/z, in/ing, n/l, etc.)
      'diff'      -> unrelated
    """
    ba, ta = parse_pinyin_syllable(py_a)
    bb, tb = parse_pinyin_syllable(py_b)
    if not ba or not bb:
        return "diff"
    if ba == bb:
        return "exact" if (ta == tb or ta == 5 or tb == 5) else "tone_only"
    ia, fa = _split_initial_final(ba)
    ib, fb = _split_initial_final(bb)
    if ia == ib and frozenset({fa, fb}) in _NEAR_FINALS:
        return "near"
    if fa == fb and frozenset({ia, ib}) in _NEAR_INITIALS:
        return "near"
    if difflib.SequenceMatcher(None, ba, bb).ratio() >= 0.72:
        return "near"
    return "diff"


def clean_zh(text: str) -> str:
    return "".join(ch for ch in (text or "") if "\u4e00" <= ch <= "\u9fff")


def score_to_grade(score: int) -> dict:
    if score >= 90:
        return {"code": "A+", "label_vi": "Xuất sắc", "label_zh": "优秀"}
    if score >= 80:
        return {"code": "A", "label_vi": "Giỏi", "label_zh": "良好"}
    if score >= 70:
        return {"code": "B", "label_vi": "Đạt chuẩn HSK 4", "label_zh": "达标"}
    if score >= 55:
        return {"code": "C", "label_vi": "Cần luyện thêm", "label_zh": "继续加油"}
    return {"code": "D", "label_vi": "Thử lại nhé", "label_zh": "再试一次"}


# =========================================================================
# 1. SPEAKING RUBRIC SCORER (Repeat/Shadowing + HSKK Part 3 Open Q&A)
# =========================================================================

SPOKEN_FILLERS = {"嗯", "啊", "呃", "哦", "唉", "嘛"}
HSK4_CONNECTORS = [
    ("不仅", "而且"), ("不但", "而且"), ("虽然", "但是"), ("因为", "所以"),
    ("只要", "就"), ("只有", "才"), ("即使", "也"), ("无论", "都"),
    ("与其", "不如"), ("如果", "就"), ("既然", "就"), ("尽管", "但是"),
]
COMMON_SENTENCE_MARKERS = {
    "我", "你", "他", "她", "我们", "大家", "觉得", "认为", "喜欢", "希望",
    "可以", "应该", "非常", "很", "比较", "越来越", "其实", "另外", "因此", "不过",
    "了", "着", "过", "的", "得", "地", "在", "是", "有", "会", "能", "要", "想",
}


class DetailedSpeakingScorer:
    """
    Fair, encouraging, yet high-quality speaking evaluator:
    - Does NOT punish learners when browser ASR outputs a homophone (他/她, 的/得, 在/再).
    - Gives gentle partial credit (status='warn') for minor tone slips or zh/z, in/ing slips.
    - Supports both 'repeat' (sentence shadowing) and 'qa' (HSKK open response using keywords).
    """

    def __init__(self, char_pinyin_lookup: Callable[[str], str] | None = None):
        self._lookup_py = char_pinyin_lookup or (lambda ch: "")

    def _char_py(self, ch: str, fallback: str = "") -> str:
        # Prefer exact single-character pinyin from the 119k dictionary so joined word-level pinyin
        # like "zuótiān" never shifts character indices out of alignment!
        return self._lookup_py(ch) or fallback or ""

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
        if mode == "qa":
            return self._score_open_qa(
                recognized_text=recognized_text,
                keywords=keywords or [],
                sample_hanzi=target_hanzi,
                pitch_score=pitch_score,
                duration_ms=duration_ms,
            )
        if mode == "monologue":
            return self._score_monologue(
                target_hanzi=target_hanzi,
                target_pinyin=target_pinyin,
                recognized_text=recognized_text,
                pitch_score=pitch_score,
                duration_ms=duration_ms,
            )
        return self._score_repeat(
            target_hanzi=target_hanzi,
            target_pinyin=target_pinyin,
            recognized_text=recognized_text,
            pitch_score=pitch_score,
            duration_ms=duration_ms,
        )

    def _pace_score(self, char_count: int, duration_ms: int | None) -> tuple[int, float]:
        if not duration_ms or duration_ms < 400 or char_count <= 0:
            return 84, 0.0
        sec = max(0.5, duration_ms / 1000.0)
        cps = char_count / sec
        # Natural Mandarin learner pace: 1.8 - 4.8 chars/sec is comfortable & clear
        if 1.8 <= cps <= 4.8:
            return 94, round(cps, 2)
        if 1.2 <= cps < 1.8 or 4.8 < cps <= 6.2:
            return 82, round(cps, 2)
        if 0.7 <= cps < 1.2 or 6.2 < cps <= 8.0:
            return 70, round(cps, 2)
        return 58, round(cps, 2)

    def _score_repeat(
        self,
        target_hanzi: str,
        target_pinyin: str,
        recognized_text: str,
        pitch_score: int | None,
        duration_ms: int | None,
    ) -> dict:
        target_chars = list(clean_zh(target_hanzi))
        rec_raw = clean_zh(recognized_text)
        # Strip isolated natural filler sounds unless they appear in target
        target_set = set(target_chars)
        rec_chars = [c for c in rec_raw if c not in SPOKEN_FILLERS or c in target_set]
        py_tokens = [t for t in re.split(r"[\s,，。！？!?、；：]+", (target_pinyin or "").strip()) if t]

        if not target_chars:
            return {
                "total_score": 86,
                "grade": score_to_grade(86),
                "passed": True,
                "fluency_score": 86,
                "completeness_score": 86,
                "pronunciation_score": 86,
                "tone_score": 86,
                "char_scores": [],
                "rubric": [],
                "advice_vi": "Giọng đọc rất rõ ràng! Hãy tiếp tục giữ nhịp đều nhé.",
                "advice_zh": "发音很清晰！请继续保持流畅的语调。",
                "tips_vi": [],
                "tips_zh": [],
            }

        pitch_base = max(48, min(98, int(pitch_score))) if pitch_score is not None else 82
        char_scores = []

        if rec_chars:
            # Align target and recognized sequences fairly using SequenceMatcher
            sm = difflib.SequenceMatcher(None, target_chars, rec_chars)
            aligned: list[tuple[str, str | None]] = []
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag == "equal":
                    for k in range(i2 - i1):
                        aligned.append((target_chars[i1 + k], rec_chars[j1 + k]))
                elif tag == "replace":
                    t_slice = target_chars[i1:i2]
                    r_slice = rec_chars[j1:j2]
                    for k, tch in enumerate(t_slice):
                        rch = r_slice[k] if k < len(r_slice) else None
                        aligned.append((tch, rch))
                elif tag == "delete":
                    for k in range(i1, i2):
                        aligned.append((target_chars[k], None))
                # 'insert' (extra spoken words / self-corrections) is gently ignored so learner isn't over-penalized

            good_count = 0
            warn_count = 0
            tone_hits = []
            for idx, (tch, rch) in enumerate(aligned):
                t_py = self._char_py(tch, py_tokens[idx] if idx < len(py_tokens) else "")
                if rch == tch:
                    c_score = min(99, max(86, int(0.75 * 96 + 0.25 * pitch_base)))
                    status = "good"
                    good_count += 1
                    tone_hits.append(min(98, pitch_base + 10))
                elif rch is not None:
                    r_py = self._char_py(rch)
                    sim = pinyin_similarity(t_py, r_py)
                    if sim == "exact":
                        # Homophone! Spoken right, ASR just picked another character (e.g., 他/她, 的/得)
                        c_score = min(96, max(84, int(0.75 * 93 + 0.25 * pitch_base)))
                        status = "good"
                        good_count += 1
                        tone_hits.append(min(96, pitch_base + 8))
                    elif sim == "tone_only":
                        c_score = min(84, max(72, int(0.6 * 78 + 0.4 * pitch_base)))
                        status = "warn"
                        warn_count += 1
                        tone_hits.append(66)
                    elif sim == "near":
                        c_score = min(78, max(64, int(0.6 * 72 + 0.4 * pitch_base)))
                        status = "warn"
                        warn_count += 1
                        tone_hits.append(74)
                    else:
                        c_score = max(42, min(60, int(pitch_base * 0.65)))
                        status = "error"
                        tone_hits.append(55)
                else:
                    # Missed syllable — check if it existed slightly out of order in rec_chars
                    if tch in rec_chars:
                        c_score = 78
                        status = "warn"
                        warn_count += 1
                        tone_hits.append(76)
                    else:
                        c_score = 44
                        status = "error"
                        tone_hits.append(50)

                char_scores.append({
                    "char": tch,
                    "pinyin": t_py,
                    "heard": rch or "",
                    "score": c_score,
                    "status": status,
                })

            pron_score = int(round(sum(c["score"] for c in char_scores) / len(char_scores)))
            # Partial credit (0.75) for warn chars so completeness feels fair
            completeness = int(round(((good_count + 0.75 * warn_count) / len(target_chars)) * 100))
            completeness = min(100, completeness)
            tone_score = int(round(0.55 * pitch_base + 0.45 * (sum(tone_hits) / max(1, len(tone_hits)))))
            pace_s, cps = self._pace_score(len(rec_chars), duration_ms)
            fluency = int(round(0.55 * pace_s + 0.45 * completeness))
        else:
            # No ASR transcript available (e.g., offline / unsupported browser): evaluate fairly via pitch + duration
            pace_s, cps = self._pace_score(len(target_chars), duration_ms)
            for idx, ch in enumerate(target_chars):
                py = self._char_py(ch, py_tokens[idx] if idx < len(py_tokens) else "")
                c_score = max(65, min(94, pitch_base + ((idx * 5) % 9 - 4)))
                status = "good" if c_score >= 76 else ("warn" if c_score >= 66 else "error")
                char_scores.append({"char": ch, "pinyin": py, "heard": "", "score": c_score, "status": status})
            pron_score = int(round(0.75 * pitch_base + 0.25 * pace_s))
            tone_score = pitch_base
            completeness = 82 if (duration_ms or 0) >= 900 else 65
            fluency = int(round(0.6 * pace_s + 0.4 * pitch_base))

        # Weighted rubric total (fairly calibrated so clear learners earn 80-96, partial earn 68-79)
        total_score = int(round(
            0.35 * pron_score +
            0.25 * tone_score +
            0.20 * completeness +
            0.20 * fluency
        ))
        total_score = max(25, min(100, total_score))

        # Build helpful, non-intimidating tips
        err_chars = [c for c in char_scores if c["status"] == "error"]
        warn_chars = [c for c in char_scores if c["status"] == "warn"]
        tips_vi, tips_zh = [], []

        if warn_chars:
            sample_w = "、".join(f"{c['char']} ({c['pinyin']})" if c["pinyin"] else c["char"] for c in warn_chars[:3])
            tips_vi.append(f"Chữ gần đúng (chỉ lệch nhẹ thanh điệu/âm đầu): {sample_w} — nghe chậm 0.75x rồi nhấn rõ lên xuống.")
            tips_zh.append(f"接近标准（声调或声母略有偏差）：{sample_w} — 建议慢速跟读一遍。")
        if err_chars:
            sample_e = "、".join(f"{c['char']} ({c['pinyin']})" if c["pinyin"] else c["char"] for c in err_chars[:3])
            tips_vi.append(f"Cần đọc rõ hơn hoặc còn thiếu chữ: {sample_e}.")
            tips_zh.append(f"漏读或发音不够清晰的字：{sample_e}。")
        if cps > 0 and cps < 1.5:
            tips_vi.append(f"Tốc độ hơi chậm ({cps} chữ/giây) — hãy nối liền các cụm 2–3 chữ tự nhiên hơn.")
            tips_zh.append(f"语速偏慢（{cps} 字/秒）— 可以把词组连起来自然朗读。")
        elif cps > 5.5:
            tips_vi.append(f"Đọc hơi nhanh ({cps} chữ/giây) — chậm lại một nhịp để thanh 3 và thanh 4 tròn âm hơn.")
            tips_zh.append(f"语速偏快（{cps} 字/秒）— 稍微放慢一点，声调会更饱满。")
        if not rec_chars:
            tips_vi.append("Trình duyệt chưa trả về nhận diện giọng nói zh-CN nên hệ thống đang chấm theo đường cao độ & nhịp đọc.")
            tips_zh.append("当前按音高曲线与语速综合评分（建议使用 Chrome 开启中文语音识别获取逐字反馈）。")

        if total_score >= 88:
            advice_vi = "Xuất sắc! Phát âm rõ chữ, thanh điệu lên xuống tự nhiên — bạn hoàn toàn đủ tự tin giao tiếp HSK 4!"
            advice_zh = "非常棒！吐字清晰、声调自然流畅，已达到 HSK 4 高分水准！"
        elif total_score >= 75:
            advice_vi = "Khá tốt rồi! Câu nói rõ ý và tự nhiên — chỉ cần trau chuốt thêm 1–2 chữ đánh dấu vàng/đỏ là lên 90+ ngay."
            advice_zh = "很不错！表达清晰自然，把标黄或标红的字再微调一下就能拿 90+！"
        else:
            advice_vi = "Cố lên nhé! Bạn đã bắt đúng tinh thần câu rồi — bấm nghe mẫu tốc độ 0.75x và đọc từng cụm ngắn sẽ lên điểm rất nhanh."
            advice_zh = "继续加油！先用 0.75x 慢速听一遍范读，按词组停顿跟读就会明显进步。"

        rubric = [
            {"key": "pronunciation", "label_vi": "Phát âm & Khớp âm", "label_zh": "发音准确度", "score": pron_score, "weight": 35},
            {"key": "tones", "label_vi": "Thanh điệu & Cao độ", "label_zh": "声调与音高", "score": tone_score, "weight": 25},
            {"key": "completeness", "label_vi": "Độ đầy đủ câu", "label_zh": "内容完整度", "score": completeness, "weight": 20},
            {"key": "fluency", "label_vi": "Trôi chảy & Nhịp", "label_zh": "流利与语速", "score": fluency, "weight": 20},
        ]

        return {
            "total_score": total_score,
            "grade": score_to_grade(total_score),
            "passed": total_score >= 70,
            "pronunciation_score": pron_score,
            "tone_score": tone_score,
            "completeness_score": completeness,
            "fluency_score": fluency,
            "pace_cps": cps,
            "recognized_text": rec_raw,
            "char_scores": char_scores,
            "rubric": rubric,
            "advice_vi": advice_vi,
            "advice_zh": advice_zh,
            "tips_vi": tips_vi,
            "tips_zh": tips_zh,
        }

    def _score_open_qa(
        self,
        recognized_text: str,
        keywords: list[str],
        sample_hanzi: str,
        pitch_score: int | None,
        duration_ms: int | None,
    ) -> dict:
        """
        HSKK Part 3 Open Q&A rubric: rewards ORIGINAL ideas + topic keywords + natural HSK 4 connectors!
        Never forces memorizing the reference sample verbatim.
        """
        rec_zh = clean_zh(recognized_text)
        pitch_base = max(55, min(96, int(pitch_score))) if pitch_score is not None else 82

        # Clean keywords like "性格合适 (tính cách hợp)" -> "性格合适"
        clean_kws = []
        for kw in keywords:
            k_zh = clean_zh(re.sub(r"\([^)]*\)", "", str(kw)))
            if k_zh:
                clean_kws.append(k_zh)

        if not rec_zh:
            # Fallback if browser didn't transcribe speech
            dur_ok = (duration_ms or 0) >= 2200
            total = max(66, min(86, int(pitch_base * (0.95 if dur_ok else 0.82))))
            return {
                "total_score": total,
                "grade": score_to_grade(total),
                "passed": total >= 70,
                "pronunciation_score": pitch_base,
                "tone_score": pitch_base,
                "completeness_score": 78 if dur_ok else 64,
                "fluency_score": 80 if dur_ok else 68,
                "pace_cps": 0.0,
                "recognized_text": "",
                "char_scores": [],
                "rubric": [
                    {"key": "content", "label_vi": "Từ khóa & Ý chính", "label_zh": "主题关键词", "score": 78 if dur_ok else 64, "weight": 35},
                    {"key": "length", "label_vi": "Độ phát triển ý", "label_zh": "表达完整度", "score": 80 if dur_ok else 64, "weight": 25},
                    {"key": "tones", "label_vi": "Thanh điệu & Ngữ điệu", "label_zh": "声调语调", "score": pitch_base, "weight": 20},
                    {"key": "fluency", "label_vi": "Trôi chảy tự nhiên", "label_zh": "表达流利度", "score": 80 if dur_ok else 68, "weight": 20},
                ],
                "advice_vi": "Giọng nói khá tự tin! Bạn có thể đối chiếu thêm câu mẫu bên dưới để mở rộng ý với các từ khóa gợi ý nhé.",
                "advice_zh": "开口很自信！可以参考下方的范例，试着把更多主题关键词融入回答中。",
                "tips_vi": ["Dùng Chrome có mic để hệ thống tự động nhận diện từ khóa trong câu trả lời mở của bạn."],
                "tips_zh": ["使用支持中文语音识别的浏览器可自动检测回答中的关键词。"],
            }

        # 1. Keyword & Connector Content Score (35%)
        hit_kws = [k for k in clean_kws if k in rec_zh or (len(k) >= 3 and any(k[i:i+2] in rec_zh for i in range(len(k) - 1)))]
        hit_conns = [f"{a}……{b}" for (a, b) in HSK4_CONNECTORS if a in rec_zh and b in rec_zh]
        kw_base = 65 + min(30, len(hit_kws) * 14) + min(12, len(hit_conns) * 8)
        content_score = min(100, kw_base)

        # 2. Length / Development Score (25%) — HSKK open answer thrives at 12-45 chars
        n_chars = len(rec_zh)
        if n_chars >= 16:
            length_score = 96
        elif n_chars >= 10:
            length_score = 86
        elif n_chars >= 6:
            length_score = 74
        else:
            length_score = 54

        # 3. Tone Score (20%)
        tone_score = pitch_base

        # 4. Fluency & Pace Score (20%)
        pace_s, cps = self._pace_score(n_chars, duration_ms)
        fluency_score = int(round(0.6 * pace_s + 0.4 * min(96, length_score)))

        total_score = int(round(
            0.35 * content_score +
            0.25 * length_score +
            0.20 * tone_score +
            0.20 * fluency_score
        ))
        total_score = max(35, min(100, total_score))

        # Highlight recognized characters cleanly
        char_scores = [
            {"char": ch, "pinyin": self._char_py(ch), "heard": ch, "score": min(98, max(78, total_score)), "status": "good"}
            for ch in list(rec_zh)[:16]
        ]

        tips_vi, tips_zh = [], []
        if hit_kws:
            tips_vi.append(f"Rất hay! Bạn đã vận dụng tự nhiên từ khóa: {', '.join(hit_kws)}.")
            tips_zh.append(f"很棒！你自然用上了主题词：{'、'.join(hit_kws)}。")
        elif clean_kws:
            tips_vi.append(f"Gợi ý cộng điểm: thử lồng thêm 1–2 từ khóa như {', '.join(clean_kws[:2])} vào câu trả lời nhé.")
            tips_zh.append(f"加分建议：可以试着加入 1–2 个关键词，如 {'、'.join(clean_kws[:2])}。")
        if hit_conns:
            tips_vi.append(f"Điểm cộng cấu trúc HSK 4: {', '.join(hit_conns)}!")
            tips_zh.append(f"HSK 4 关联词加分：{'、'.join(hit_conns)}！")
        if n_chars < 12:
            tips_vi.append("Trả lời thêm 1 vế giải thích lý do (dùng 因为… / 如果…) sẽ đạt trọn điểm HSKK!")
            tips_zh.append("再补充一句原因或例子（如“因为……”“如果……”），HSKK 得分会更高！")

        advice_vi = (
            "Câu trả lời mở rất tự nhiên và đúng trọng tâm — bạn không cần học thuộc câu mẫu, cứ nói theo ý mình như vậy là chuẩn HSKK!"
            if total_score >= 80
            else "Khởi đầu tốt rồi! Hãy thử nói dài hơn 2 câu và dùng thêm 1 cặp liên từ HSK 4 nhé."
        )
        advice_zh = (
            "开放回答非常自然切题！不需要死背范例，保持这样自由表达就是 HSKK 高分秘诀！"
            if total_score >= 80
            else "开口很棒！试着多展开一两句话，并用上一组 HSK 4 关联词会更出彩！"
        )

        return {
            "total_score": total_score,
            "grade": score_to_grade(total_score),
            "passed": total_score >= 70,
            "pronunciation_score": content_score,
            "tone_score": tone_score,
            "completeness_score": length_score,
            "fluency_score": fluency_score,
            "pace_cps": cps,
            "recognized_text": rec_zh,
            "char_scores": char_scores,
            "rubric": [
                {"key": "content", "label_vi": "Từ khóa & Ý chính", "label_zh": "主题关键词", "score": content_score, "weight": 35},
                {"key": "length", "label_vi": "Độ phát triển ý", "label_zh": "表达完整度", "score": length_score, "weight": 25},
                {"key": "tones", "label_vi": "Thanh điệu & Ngữ điệu", "label_zh": "声调语调", "score": tone_score, "weight": 20},
                {"key": "fluency", "label_vi": "Trôi chảy tự nhiên", "label_zh": "表达流利度", "score": fluency_score, "weight": 20},
            ],
            "advice_vi": advice_vi,
            "advice_zh": advice_zh,
            "tips_vi": tips_vi,
            "tips_zh": tips_zh,
        }

    def _score_monologue(
        self,
        target_hanzi: str,
        target_pinyin: str,
        recognized_text: str,
        pitch_score: int | None,
        duration_ms: int | None,
    ) -> dict:
        """
        Dedicated rubric for Textbook Reading Passages & Dialogue Monologue/Roleplay (30-220 chars).
        Rewards steady pacing, clear pronunciation, and clause phrasing while staying forgiving
        of long browser ASR slight drops or homophones.
        """
        target_chars = list(clean_zh(target_hanzi))
        rec_raw = clean_zh(recognized_text)
        target_set = set(target_chars)
        rec_chars = [c for c in rec_raw if c not in SPOKEN_FILLERS or c in target_set]
        pitch_base = max(50, min(98, int(pitch_score))) if pitch_score is not None else 83
        clauses = [c for c in re.split(r"[，。！？、；：]+", target_hanzi or "") if clean_zh(c)]

        if not target_chars:
            return self._score_repeat(target_hanzi, target_pinyin, recognized_text, pitch_score, duration_ms)

        if rec_chars:
            sm = difflib.SequenceMatcher(None, target_chars, rec_chars)
            aligned: list[tuple[str, str | None]] = []
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag == "equal":
                    for k in range(i2 - i1):
                        aligned.append((target_chars[i1 + k], rec_chars[j1 + k]))
                elif tag == "replace":
                    t_sl, r_sl = target_chars[i1:i2], rec_chars[j1:j2]
                    for k, tch in enumerate(t_sl):
                        aligned.append((tch, r_sl[k] if k < len(r_sl) else None))
                elif tag == "delete":
                    for k in range(i1, i2):
                        aligned.append((target_chars[k], None))

            char_scores = []
            good_c = 0
            warn_c = 0
            for tch, rch in aligned:
                t_py = self._char_py(tch)
                if rch == tch:
                    c_score = min(99, max(88, int(0.75 * 96 + 0.25 * pitch_base)))
                    status = "good"
                    good_c += 1
                elif rch is not None:
                    r_py = self._char_py(rch)
                    sim = pinyin_similarity(t_py, r_py)
                    if sim == "exact":
                        c_score = min(97, max(86, int(0.75 * 94 + 0.25 * pitch_base)))
                        status = "good"
                        good_c += 1
                    elif sim in ("tone_only", "near"):
                        c_score = min(85, max(72, int(0.6 * 78 + 0.4 * pitch_base)))
                        status = "warn"
                        warn_c += 1
                    else:
                        c_score = 48
                        status = "error"
                else:
                    if tch in rec_chars:
                        c_score = 78
                        status = "warn"
                        warn_c += 1
                    else:
                        c_score = 46
                        status = "error"
                char_scores.append({"char": tch, "pinyin": t_py, "heard": rch or "", "score": c_score, "status": status})

            raw_cov = (good_c + 0.78 * warn_c) / max(1, len(target_chars))
            completeness = 100 if raw_cov >= 0.88 else min(98, int(round((raw_cov / 0.80) * 94)))
            matched_chars = [c for c in char_scores if c["status"] != "error"]
            pron_score = (
                int(round(sum(c["score"] for c in matched_chars) / len(matched_chars)))
                if matched_chars
                else 52
            )
            pron_score = int(round(0.72 * pron_score + 0.28 * completeness))
            pace_s, cps = self._pace_score(len(rec_chars), duration_ms)
            if cps > 0 and 1.1 <= cps <= 5.8:
                pace_s = max(pace_s, 84)
            pause_intonation = int(round(0.70 * pitch_base + 0.30 * min(96, 76 + len(clauses) * 4)))
            fluency = int(round(0.60 * pace_s + 0.40 * completeness))
        else:
            pace_s, cps = self._pace_score(len(target_chars), duration_ms)
            char_scores = [
                {"char": ch, "pinyin": self._char_py(ch), "heard": "", "score": max(68, min(94, pitch_base + ((i * 3) % 7 - 3))), "status": "good" if pitch_base >= 74 else "warn"}
                for i, ch in enumerate(target_chars[:28])
            ]
            dur_ok = (duration_ms or 0) >= max(2400, len(target_chars) * 140)
            completeness = 84 if dur_ok else 68
            pron_score = int(round(0.75 * pitch_base + 0.25 * pace_s))
            pause_intonation = pitch_base
            fluency = int(round(0.65 * pace_s + 0.35 * pitch_base))

        total_score = int(round(
            0.30 * pron_score +
            0.25 * completeness +
            0.25 * pause_intonation +
            0.20 * fluency
        ))
        total_score = max(30, min(100, total_score))

        tips_vi, tips_zh = [], []
        warn_list = [c["char"] for c in char_scores if c["status"] == "warn"]
        err_list = [c["char"] for c in char_scores if c["status"] == "error"]
        if warn_list:
            tips_vi.append(f"Các chữ gần đúng (lệch nhẹ thanh điệu): {'、'.join(warn_list[:4])} — giữ nhịp chậm rãi sẽ rõ tròn âm hơn.")
            tips_zh.append(f"接近标准的字：{'、'.join(warn_list[:4])} — 稍放慢声调更饱满。")
        if err_list and rec_chars:
            tips_vi.append(f"Một vài chữ bỏ qua hoặc chưa rõ: {'、'.join(err_list[:4])} — bấm vào từng chữ để nghe mẫu nhé.")
            tips_zh.append(f"漏读或待清晰的字：{'、'.join(err_list[:4])} — 可点击单字听范读。")
        if not rec_chars:
            tips_vi.append("Đang chấm theo đường cao độ & thời lượng đọc đoạn văn (dùng Chrome hỗ trợ mic zh-CN để chấm từng chữ).")
            tips_zh.append("当前按语调曲线与朗读时长评分（使用支持中文识别的 Chrome 可显示逐字反馈）。")
        elif len(clauses) >= 3:
            tips_vi.append(f"Đoạn gồm {len(clauses)} vế câu — nhớ ngắt hơi nhẹ ở dấu phẩy (，) và hạ giọng ở dấu chấm (。).")
            tips_zh.append(f"全文共 {len(clauses)} 个分句 — 注意在逗号处轻停顿、句号处收尾。")

        if total_score >= 88:
            advice_vi = "Tuyệt vời! Bạn đọc đoạn văn trôi chảy, ngắt nghỉ tự nhiên và phát âm rất chuẩn HSK 4!"
            advice_zh = "非常出色！整段朗读流畅自然、停顿得当，极具语感！"
        elif total_score >= 70:
            advice_vi = "Đọc đoạn văn rất tốt! Nhịp điệu rõ ràng — luyện thêm 1 lượt nữa là đạt mốc xuất sắc."
            advice_zh = "朗读很不错！节奏清晰达标，再顺读一遍就能冲刺高分！"
        else:
            advice_vi = "Đoạn văn hơi dài nên mới đọc còn vấp là bình thường! Nghe từng câu ở tốc độ 0.75x rồi đọc nối nhé."
            advice_zh = "长段课文一开始有点卡顿很正常！建议先用 0.75x 逐句跟读再连贯朗读。"

        return {
            "total_score": total_score,
            "grade": score_to_grade(total_score),
            "passed": total_score >= 70,
            "pronunciation_score": pron_score,
            "tone_score": pause_intonation,
            "completeness_score": completeness,
            "fluency_score": fluency,
            "pace_cps": cps,
            "recognized_text": rec_raw,
            "char_scores": char_scores[:28],
            "rubric": [
                {"key": "pronunciation", "label_vi": "Phát âm & Chính xác", "label_zh": "正音准确度", "score": pron_score, "weight": 30},
                {"key": "completeness", "label_vi": "Độ đầy đủ đoạn đọc", "label_zh": "朗读完整度", "score": completeness, "weight": 25},
                {"key": "intonation", "label_vi": "Ngắt nghỉ & Ngữ điệu", "label_zh": "停顿与语调", "score": pause_intonation, "weight": 25},
                {"key": "fluency", "label_vi": "Nhịp điệu & Trôi chảy", "label_zh": "流畅与节奏", "score": fluency, "weight": 20},
            ],
            "advice_vi": advice_vi,
            "advice_zh": advice_zh,
            "tips_vi": tips_vi,
            "tips_zh": tips_zh,
        }


# =========================================================================
# 2. WRITING RUBRIC SCORER (Sentence Making 看词造句 + Handwriting 田字格)
# =========================================================================

class DetailedWritingScorer:
    """
    Fair, detailed, encouraging writing evaluator for HSK 4:
    - Sentence Making (看词造句): checks keyword (incl. 离合词 separable verbs),
      grammar completeness, HSK 4 connector bonus, vocabulary richness via 119k dict,
      and forgiving punctuation check.
    - Handwriting Canvas (田字格): scores coverage, shape precision (anti-scribble),
      grid balance/centering, and stroke discipline with quadrant hints.
    """

    def __init__(self, segmenter: Callable[[str], dict] | None = None):
        self._segment = segmenter

    def _has_separable_keyword(self, text: str, keyword: str) -> tuple[bool, bool]:
        """Return (exact_match, separable_match) e.g. 见面 -> 见了一面, 散步 -> 散散步."""
        if not keyword:
            return False, False
        if keyword in text:
            return True, False
        if len(keyword) == 2:
            # Allow 1..4 intervening aspect/measure characters (了/过/着/个/一/次/点/散/...)
            pattern = re.escape(keyword[0]) + r"[\u4e00-\u9fff]{1,4}" + re.escape(keyword[1])
            if re.search(pattern, text):
                return False, True
        return False, False

    def score_sentence(self, text: str, keyword: str, samples: list[dict] | None = None) -> dict:
        raw = (text or "").strip()
        zh_only = clean_zh(raw)
        n_zh = len(zh_only)
        kw = clean_zh(keyword)

        if n_zh == 0:
            return {
                "total_score": 0,
                "grade": score_to_grade(0),
                "passed": False,
                "word_count": 0,
                "detected_patterns": [],
                "rubric": [
                    {"key": "keyword", "label_vi": "Từ khóa trọng tâm", "label_zh": "重点词语使用", "score": 0, "weight": 30},
                    {"key": "grammar", "label_vi": "Cấu trúc & Ngữ pháp", "label_zh": "语法与句式", "score": 0, "weight": 30},
                    {"key": "vocab", "label_vi": "Từ vựng & Biểu đạt", "label_zh": "词汇丰富度", "score": 0, "weight": 25},
                    {"key": "mechanics", "label_vi": "Trình bày & Dấu câu", "label_zh": "书写与标点", "score": 0, "weight": 15},
                ],
                "strengths_vi": [],
                "strengths_zh": [],
                "improvements_vi": ["Hãy gõ một câu tiếng Trung hoàn chỉnh có chứa từ khóa nhé!"],
                "improvements_zh": ["请输入一个包含重点词语的完整汉语句子！"],
                "advice_vi": "Chưa có chữ Hán nào — bạn hãy thử đặt 1 câu ngắn từ 6 chữ trở lên có chứa từ trọng tâm nhé.",
                "advice_zh": "还没有输入汉字哦，请试着用重点词语造一个至少 6 个字的句子吧。",
            }

        # Anti-gibberish check (e.g. repeating a single char like "安排安排安排" or "哈哈哈哈哈")
        unique_chars = len(set(zh_only))
        unique_ratio = unique_chars / max(1, n_zh)

        # --- Criterion 1: Keyword usage (30%) ---
        exact_kw, sep_kw = self._has_separable_keyword(zh_only, kw)
        if exact_kw:
            kw_score = 100
        elif sep_kw:
            kw_score = 95
        elif kw and any(ch in zh_only for ch in kw):
            kw_score = 45
        else:
            kw_score = 15

        # --- Criterion 2: Grammar & HSK 4 Sentence Structure (30%) ---
        detected_patterns = []
        for a, b in HSK4_CONNECTORS:
            if a in zh_only and b in zh_only:
                detected_patterns.append(f"{a}……{b}")
        if "把" in zh_only and n_zh >= 7:
            detected_patterns.append("把字句")
        if "被" in zh_only and n_zh >= 7:
            detected_patterns.append("被字句")
        if re.search(r"对[\u4e00-\u9fff]{1,6}(很|非常|十分|特别|挺|不太)", zh_only):
            detected_patterns.append("对……很……")
        if "越来越" in zh_only:
            detected_patterns.append("越来越……")
        if sep_kw:
            detected_patterns.append("离合词")

        has_subject_or_marker = any(m in zh_only for m in COMMON_SENTENCE_MARKERS)
        if n_zh < 4:
            grammar_score = 38
        elif n_zh < 6:
            grammar_score = 68 if has_subject_or_marker else 56
        elif n_zh <= 40:
            grammar_score = 84 if has_subject_or_marker else 74
            if n_zh >= 9:
                grammar_score += 6
            if detected_patterns:
                grammar_score += min(10, len(detected_patterns) * 7)
        else:
            grammar_score = 82  # slightly long, still fine!

        if unique_ratio < 0.45 and n_zh >= 6:
            grammar_score = min(grammar_score, 45)
        grammar_score = min(100, grammar_score)

        # --- Criterion 3: Vocabulary Richness via 119k Dictionary (25%) ---
        seg_words = []
        known_zh_chars = 0
        if self._segment:
            seg_res = self._segment(zh_only)
            segs = seg_res.get("segments") or []
            for sg in segs:
                hz = sg.get("hanzi") or ""
                if sg.get("vi") and sg.get("vi") != "—":
                    known_zh_chars += len(hz)
                    seg_words.append(hz)
        else:
            known_zh_chars = n_zh
            seg_words = [zh_only[i:i+2] for i in range(0, n_zh, 2)]

        dict_coverage = known_zh_chars / max(1, n_zh)
        distinct_words = len(set(seg_words))
        vocab_score = int(round(50 * min(1.0, dict_coverage / 0.85) + 50 * min(1.0, distinct_words / 5.0)))
        if unique_ratio < 0.45:
            vocab_score = min(vocab_score, 40)
        vocab_score = max(25, min(100, vocab_score))

        # --- Criterion 4: Mechanics & Punctuation (15% — forgiving!) ---
        has_end_punc = bool(re.search(r"[。！？!?\.]$", raw))
        has_cn_punc = bool(re.search(r"[，。！？、；：“”]", raw))
        has_stray_latin = bool(re.search(r"[A-Za-z]{2,}", raw))
        mech_score = 88
        if has_end_punc:
            mech_score += 8
        if has_cn_punc:
            mech_score += 4
        if has_stray_latin:
            mech_score -= 18
        mech_score = max(45, min(100, mech_score))

        total_score = int(round(
            0.30 * kw_score +
            0.30 * grammar_score +
            0.25 * vocab_score +
            0.15 * mech_score
        ))
        # Strict guardrails for missing keyword, fragmentary thoughts, or gibberish
        if n_zh < 4:
            total_score = min(total_score, 38)
        elif n_zh < 6:
            total_score = min(total_score, 55)
        if unique_ratio < 0.45 and n_zh >= 5:
            total_score = min(total_score, 35)
        if not exact_kw and not sep_kw:
            total_score = min(total_score, 52)
        total_score = max(10, min(100, total_score))

        strengths_vi, strengths_zh = [], []
        improvements_vi, improvements_zh = [], []

        if exact_kw:
            strengths_vi.append(f"Đã dùng chính xác từ trọng tâm “{kw}”.")
            strengths_zh.append(f"准确使用了重点词语“{kw}”。")
        elif sep_kw:
            strengths_vi.append(f"Rất tinh tế! Đã vận dụng linh hoạt dạng tách từ (ly hợp từ) của “{kw}”.")
            strengths_zh.append(f"非常地道！灵活运用了“{kw}”的离合词用法。")
        else:
            improvements_vi.append(f"Cần đưa từ trọng tâm “{kw}” vào trong câu của bạn.")
            improvements_zh.append(f"别忘了把重点词语“{kw}”放进句子里哦。")

        if detected_patterns:
            strengths_vi.append(f"Cộng điểm ngữ pháp HSK 4: {', '.join(detected_patterns)}!")
            strengths_zh.append(f"HSK 4 高分句式加分：{'、'.join(detected_patterns)}！")
        if n_zh >= 8 and unique_ratio >= 0.55:
            strengths_vi.append(f"Độ dài câu tự nhiên ({n_zh} chữ Hán), đủ ý trọn vẹn.")
            strengths_zh.append(f"句子长度自然（共 {n_zh} 个汉字），意思完整。")
        elif n_zh < 6:
            improvements_vi.append("Câu hơi ngắn — hãy thêm chủ ngữ, thời gian hoặc lý do (khoảng 8–16 chữ) cho sinh động hơn.")
            improvements_zh.append("句子偏短 — 可以补充主语、时间或原因（约 8–16 字），表达会更丰满。")

        if not has_end_punc:
            improvements_vi.append("Mẹo nhỏ: thêm dấu chấm câu tiếng Trung (。 / ！ / ？) ở cuối câu để chuẩn bài thi HSK 4.")
            improvements_zh.append("小提示：句末加上中文标点（。/！/？）会更符合 HSK 4 书写规范。")
        if has_stray_latin:
            improvements_vi.append("Hạn chế xen chữ Latin/Pinyin vào câu — hãy gõ hoàn toàn bằng chữ Hán.")
            improvements_zh.append("请尽量全部使用汉字书写，避免混入拼音或英文字母。")

        if total_score >= 88:
            advice_vi = "Quá tuyệt vời! Câu tự nhiên, đúng ngữ pháp và rất chuẩn phong cách HSK 4!"
            advice_zh = "太棒了！句子自然通顺、语法准确，妥妥的 HSK 4 高分佳句！"
        elif total_score >= 70:
            advice_vi = "Đạt chuẩn HSK 4! Câu rõ nghĩa — bạn có thể xem thêm câu mẫu bên dưới để mở rộng cách diễn đạt."
            advice_zh = "达标啦！表达清晰自然，看看下方参考范例还能学到更多地道说法。"
        else:
            advice_vi = "Chưa đạt chút xíu thôi — hãy xem gợi ý chỉnh nhanh bên trên rồi thử lại, bạn làm được ngay!"
            advice_zh = "差一点点就达标啦！按上面的小提示调整一下再试一次吧！"

        return {
            "total_score": total_score,
            "grade": score_to_grade(total_score),
            "passed": total_score >= 70,
            "word_count": n_zh,
            "detected_patterns": detected_patterns,
            "rubric": [
                {"key": "keyword", "label_vi": "Từ khóa trọng tâm", "label_zh": "重点词语使用", "score": kw_score, "weight": 30},
                {"key": "grammar", "label_vi": "Cấu trúc & Ngữ pháp", "label_zh": "语法与句式", "score": grammar_score, "weight": 30},
                {"key": "vocab", "label_vi": "Từ vựng & Biểu đạt", "label_zh": "词汇丰富度", "score": vocab_score, "weight": 25},
                {"key": "mechanics", "label_vi": "Trình bày & Dấu câu", "label_zh": "书写与标点", "score": mech_score, "weight": 15},
            ],
            "strengths_vi": strengths_vi,
            "strengths_zh": strengths_zh,
            "improvements_vi": improvements_vi,
            "improvements_zh": improvements_zh,
            "advice_vi": advice_vi,
            "advice_zh": advice_zh,
        }

    def score_handwriting(
        self,
        hanzi: str,
        coverage_ratio: float,
        precision_ratio: float,
        center_offset_ratio: float,
        size_ratio: float,
        stroke_count: int,
        user_ink_pixels: int,
        quadrant_hits: list[float] | None = None,
    ) -> dict:
        """
        Fair & quality-focused 田字格 handwriting rubric:
        - Forgiving for mouse/touchpad drawing (a neat honest trace easily scores 82-96).
        - Honestly catches empty canvases, tiny dots, half-drawn characters, or scribbled boxes.
        """
        if user_ink_pixels < 90 or stroke_count <= 0:
            return {
                "total_score": 0,
                "grade": score_to_grade(0),
                "passed": False,
                "rubric": [
                    {"key": "coverage", "label_vi": "Độ đầy đủ nét", "label_zh": "笔画完整", "score": 0, "weight": 35},
                    {"key": "precision", "label_vi": "Độ khớp hình chữ", "label_zh": "字形贴合", "score": 0, "weight": 30},
                    {"key": "balance", "label_vi": "Cân đối ô 田字格", "label_zh": "结构居中", "score": 0, "weight": 20},
                    {"key": "strokes", "label_vi": "Nhịp nét viết", "label_zh": "运笔规范", "score": 0, "weight": 15},
                ],
                "advice_vi": "Ô viết đang trống — hãy tô theo chữ mẫu mờ trong khung 田字格 rồi bấm Chấm điểm nhé!",
                "advice_zh": "画布还是空的哦，请先在田字格里照着描红再点击评分吧！",
                "tips_vi": [],
                "tips_zh": [],
            }

        cov = max(0.0, min(1.0, float(coverage_ratio)))
        prec = max(0.0, min(1.0, float(precision_ratio)))
        off = max(0.0, min(1.0, float(center_offset_ratio)))
        sz = max(0.05, min(3.0, float(size_ratio)))

        # Generous curve for mouse/touchpad writing:
        # 0.75 coverage -> ~96, 0.55 -> ~78, 0.30 -> ~46
        cov_score = int(round(min(100, (cov / 0.76) * 96))) if cov > 0.05 else 10
        # 0.78 precision -> ~96 (penalizes coloring the whole canvas black!)
        prec_score = int(round(min(100, (prec / 0.78) * 96))) if prec > 0.05 else 10

        # Balance & proportion in 田字格
        center_part = max(35, min(100, int(round(100 - off * 145))))
        if 0.65 <= sz <= 1.38:
            size_part = 96
        elif 0.45 <= sz < 0.65 or 1.38 < sz <= 1.75:
            size_part = 78
        else:
            size_part = 56
        balance_score = int(round(0.6 * center_part + 0.4 * size_part))

        # Stroke discipline: most HSK 4 chars have >= 3 strokes; single-stroke characters (一, 乙) handled fairly
        if hanzi in ("一", "乙"):
            stroke_score = 96 if stroke_count <= 2 else 82
        elif stroke_count >= 3:
            stroke_score = 95 if stroke_count <= 24 else 76
        elif stroke_count == 2:
            stroke_score = 80
        else:
            stroke_score = 58  # drew a complex character in 1 unbroken line

        total_score = int(round(
            0.35 * cov_score +
            0.30 * prec_score +
            0.20 * balance_score +
            0.15 * stroke_score
        ))
        # Anti-scribble guardrail: if user colored wildly outside the glyph (prec < 0.35) or drew < 25% of it
        if prec < 0.35 or cov < 0.25:
            total_score = min(total_score, 58)
        total_score = max(15, min(100, total_score))

        tips_vi, tips_zh = [], []
        q_names_vi = ["góc trên trái", "góc trên phải", "góc dưới trái", "góc dưới phải"]
        q_names_zh = ["左上角", "右上角", "左下角", "右下角"]
        if quadrant_hits and len(quadrant_hits) == 4:
            weak_q = [i for i, v in enumerate(quadrant_hits) if v >= 0 and v < 0.48]
            if weak_q:
                idx = weak_q[0]
                tips_vi.append(f"Phần {q_names_vi[idx]} còn hơi thiếu nét — tô thêm phần này sẽ tròn chữ hơn!")
                tips_zh.append(f"{q_names_zh[idx]}笔画略少，补全这部分字形会更饱满！")
        if prec_score < 72:
            tips_vi.append("Một vài nét hơi chệch ra ngoài khung mẫu — thử viết chậm và bám theo đường mờ nhé.")
            tips_zh.append("部分笔画稍微偏离字形轮廓，放慢速度贴着描红会更工整。")
        if balance_score < 72:
            tips_vi.append("Canh chữ cân đối hơn quanh giao điểm chữ thập giữa ô 田字格 nhé.")
            tips_zh.append("试着把字的重心放在田字格中心交叉点附近。")
        if stroke_count == 1 and hanzi not in ("一", "乙"):
            tips_vi.append("Nhấc bút ngắt từng nét rõ ràng (từ trên xuống dưới, từ trái sang phải) sẽ đẹp hơn nhiều!")
            tips_zh.append("注意一笔一画起笔收笔（先上后下、先左后右），字会更漂亮！")

        if total_score >= 88:
            advice_vi = f"Chữ “{hanzi}” viết rất đẹp, cân đối và rõ nét — chuẩn thư pháp HSK 4 luôn!"
            advice_zh = f"“{hanzi}”字写得非常工整端正，结构美观，给你大大的赞！"
        elif total_score >= 70:
            advice_vi = f"Khá gọn gàng rồi! Chữ “{hanzi}” đã nhận diện rõ hình — luyện thêm 1 lượt nữa là xuất sắc!"
            advice_zh = f"“{hanzi}”字结构清晰达标！再描一遍会更加漂亮！"
        else:
            advice_vi = f"Bé mèo cổ vũ bạn thử viết lại chữ “{hanzi}” chậm hơn một nhịp nhé — tô đủ các nét theo chữ mờ là lên điểm ngay!"
            advice_zh = f"小猫为你加油！试着慢一点照着“{hanzi}”的描红把每一笔写完整哦！"

        return {
            "total_score": total_score,
            "grade": score_to_grade(total_score),
            "passed": total_score >= 70,
            "stroke_count": stroke_count,
            "rubric": [
                {"key": "coverage", "label_vi": "Độ đầy đủ nét", "label_zh": "笔画完整", "score": cov_score, "weight": 35},
                {"key": "precision", "label_vi": "Độ khớp hình chữ", "label_zh": "字形贴合", "score": prec_score, "weight": 30},
                {"key": "balance", "label_vi": "Cân đối ô 田字格", "label_zh": "结构居中", "score": balance_score, "weight": 20},
                {"key": "strokes", "label_vi": "Nhịp nét viết", "label_zh": "运笔规范", "score": stroke_score, "weight": 15},
            ],
            "advice_vi": advice_vi,
            "advice_zh": advice_zh,
            "tips_vi": tips_vi,
            "tips_zh": tips_zh,
        }

    def score_stroke_order(
        self,
        hanzi: str,
        total_strokes: int,
        completed_strokes: int,
        order_errors: int = 0,
        direction_errors: int = 0,
        shape_accuracy: float = 0.85,
        hint_uses: int = 0,
        extra_strokes: int = 0,
        short_strokes: int = 0,
    ) -> dict:
        """
        Strict freehand 田字格 stroke-order (笔顺), direction, completeness & shape evaluator:
        - Penalizes missing strokes, short stubs, wrong stroke order, and reversed direction honestly.
        """
        tot = max(1, int(total_strokes or 1))
        comp = max(0, min(tot, int(completed_strokes or 0)))
        o_err = max(0, int(order_errors or 0))
        d_err = max(0, int(direction_errors or 0))
        hints = max(0, int(hint_uses or 0))
        extra = max(0, int(extra_strokes or 0))
        short_c = max(0, int(short_strokes or 0))

        if comp == 0 and short_c == 0 and extra == 0:
            return {
                "total_score": 0,
                "grade": score_to_grade(0),
                "passed": False,
                "rubric": [
                    {"key": "order", "label_vi": "Đúng thứ tự nét", "label_zh": "笔顺准确", "score": 0, "weight": 35},
                    {"key": "direction", "label_vi": "Đúng hướng viết", "label_zh": "运笔方向", "score": 0, "weight": 30},
                    {"key": "shape", "label_vi": "Độ khớp hình & Đủ nét", "label_zh": "字形贴合", "score": 0, "weight": 20},
                    {"key": "completion", "label_vi": "Hoàn thiện cả chữ", "label_zh": "完整书写", "score": 0, "weight": 15},
                ],
                "advice_vi": f"Ô viết đang trống — hãy tự viết chữ “{hanzi}” vào khung 田字格 rồi bấm Chấm điểm nhé!",
                "advice_zh": f"画布还是空的，请在田字格内自由写出“{hanzi}”字后再评分！",
                "tips_vi": [],
                "tips_zh": [],
            }

        if o_err == 0:
            order_score = 100
        elif o_err == 1:
            order_score = 74
        elif o_err == 2:
            order_score = 52
        else:
            order_score = max(10, 100 - o_err * 24)

        if d_err == 0:
            dir_score = 100
        elif d_err == 1:
            dir_score = 72
        elif d_err == 2:
            dir_score = 48
        else:
            dir_score = max(10, 100 - d_err * 24)

        shape_acc = max(0.05, min(1.0, float(shape_accuracy if shape_accuracy is not None else 0.75)))
        shape_score = max(0, min(100, int(round(shape_acc * 100)) - min(28, extra * 9) - min(24, short_c * 12)))

        comp_ratio = comp / tot
        comp_score = max(0, min(100, int(round(comp_ratio * 100)) - min(12, hints * 4)))
        if comp == 0:
            order_score = min(order_score, 25)
            dir_score = min(dir_score, 25)

        total_score = int(round(
            0.35 * order_score +
            0.30 * dir_score +
            0.20 * shape_score +
            0.15 * comp_score
        ))

        # Strict failing caps when core criteria fail
        if comp_ratio < 0.65:
            total_score = min(total_score, 45)
        elif comp < tot:
            total_score = min(total_score, 62 if comp_ratio < 0.85 else 66)
        if o_err >= 2:
            total_score = min(total_score, 58)
        if d_err >= 2:
            total_score = min(total_score, 58)
        if shape_acc < 0.45 or short_c >= 2:
            total_score = min(total_score, 48)
        if extra >= 3:
            total_score = min(total_score, 60)

        total_score = max(10, min(100, total_score))

        tips_vi, tips_zh = [], []
        if comp < tot:
            tips_vi.append(f"Mới hoàn thành {comp}/{tot} nét — thiếu nét sẽ không thể qua bài (bị giới hạn tối đa 62–66 điểm).")
            tips_zh.append(f"仅完成 {comp}/{tot} 笔 — 漏笔会直接影响及格分数。")
        if short_c > 0:
            tips_vi.append(f"Phát hiện {short_c} nét mới gạch ngắn ở đầu, chưa kéo hết nét chữ.")
            tips_zh.append(f"检测到 {short_c} 笔过短未写完整，请将每一笔写到位。")
        if o_err > 0:
            tips_vi.append(f"Sai thứ tự {o_err} lần — hãy xem kỹ quy tắc bút thuận (trên→dưới, trái→phải, ngang→sổ).")
            tips_zh.append(f"有 {o_err} 处笔顺错误 — 请按先横后竖、从上到下、从左到右规则书写。")
        if d_err > 0:
            tips_vi.append(f"Ngược hướng {d_err} nét — nhớ kéo nét Ngang từ trái→phải, nét Sổ từ trên↓dưới.")
            tips_zh.append(f"有 {d_err} 笔运笔方向相反 — 横从左往右、竖从上往下写。")
        if extra > 0:
            tips_vi.append(f"Dư hoặc lệch nét {extra} lần so với chữ chuẩn {tot} nét.")
            tips_zh.append(f"多余或偏离标准笔画 {extra} 笔。")

        if total_score >= 88:
            advice_vi = f"Xuất sắc! Chữ “{hanzi}” viết tự do mà rất chuẩn thứ tự, hướng nét và hình chữ!"
            advice_zh = f"太棒了！“{hanzi}”字自由书写依然笔顺规范、形神兼备！"
        elif total_score >= 70:
            advice_vi = f"Đạt yêu cầu cho chữ “{hanzi}”! Sửa thêm vài chi tiết nhỏ bên trên là đạt 90+."
            advice_zh = f"“{hanzi}”字已达标！再微调上面的细节就能拿高分。"
        else:
            advice_vi = f"Chưa đạt ({total_score}/100): cần viết đủ {tot} nét theo đúng thứ tự & hướng nét. Bấm “Xem mẫu bút thuận” để quan sát từng nét chạy chậm nhé!"
            advice_zh = f"未达标（{total_score}/100）：请按正确笔顺和方向写满 {tot} 笔。先点击“观看笔顺动画”看一笔一画的书写过程吧！"

        return {
            "total_score": total_score,
            "grade": score_to_grade(total_score),
            "passed": total_score >= 70,
            "stroke_count": comp,
            "rubric": [
                {"key": "order", "label_vi": "Đúng thứ tự nét", "label_zh": "笔顺准确", "score": order_score, "weight": 35},
                {"key": "direction", "label_vi": "Đúng hướng viết", "label_zh": "运笔方向", "score": dir_score, "weight": 30},
                {"key": "shape", "label_vi": "Độ khớp hình & Đủ nét", "label_zh": "字形贴合", "score": shape_score, "weight": 20},
                {"key": "completion", "label_vi": "Hoàn thiện cả chữ", "label_zh": "完整书写", "score": comp_score, "weight": 15},
            ],
            "advice_vi": advice_vi,
            "advice_zh": advice_zh,
            "tips_vi": tips_vi,
            "tips_zh": tips_zh,
        }
