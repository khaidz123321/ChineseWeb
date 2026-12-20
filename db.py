import hashlib
import hmac
import json
import os
import secrets
import sqlite3
from datetime import datetime, timedelta

DB_PATH = os.environ.get(
    "CHINESEWEB_DB",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "hanxuoi.db"),
)


def get_conn(db_path: str | None = None) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path or DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db(db_path: str | None = None) -> None:
    conn = get_conn(db_path)
    cur = conn.cursor()
    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            daily_goal_minutes INTEGER NOT NULL DEFAULT 15,
            recommended_level INTEGER NOT NULL DEFAULT 0,
            voice_consent INTEGER NOT NULL DEFAULT 0,
            save_recordings INTEGER NOT NULL DEFAULT 0,
            sound_effects INTEGER NOT NULL DEFAULT 1,
            high_contrast INTEGER NOT NULL DEFAULT 0,
            streak_days INTEGER NOT NULL DEFAULT 1,
            last_study_date TEXT,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS sessions (
            token TEXT PRIMARY KEY,
            user_id INTEGER NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS levels (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code INTEGER UNIQUE NOT NULL,
            name TEXT NOT NULL,
            hsk_equiv TEXT NOT NULL,
            sort_order INTEGER NOT NULL,
            description TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS topics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            level_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            sort_order INTEGER NOT NULL,
            icon TEXT NOT NULL DEFAULT 'book',
            FOREIGN KEY (level_id) REFERENCES levels(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS lessons (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic_id INTEGER NOT NULL,
            sort_order INTEGER NOT NULL,
            code TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            subtitle TEXT NOT NULL DEFAULT '',
            estimated_minutes INTEGER NOT NULL DEFAULT 15,
            status TEXT NOT NULL DEFAULT 'published',
            focus_particle_hanzi TEXT,
            pattern_title TEXT DEFAULT '',
            pattern_formula TEXT DEFAULT '',
            pattern_note TEXT DEFAULT '',
            scene_illustration TEXT DEFAULT 'cafe',
            scene_description TEXT DEFAULT '',
            FOREIGN KEY (topic_id) REFERENCES topics(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS words (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hanzi TEXT UNIQUE NOT NULL,
            traditional TEXT NOT NULL DEFAULT '',
            pinyin TEXT NOT NULL,
            tone_numbers TEXT NOT NULL DEFAULT '',
            han_viet TEXT NOT NULL,
            han_viet_guessable INTEGER NOT NULL DEFAULT 0,
            meaning_vi TEXT NOT NULL,
            pos TEXT NOT NULL DEFAULT 'danh từ',
            hsk_level INTEGER NOT NULL DEFAULT 1,
            illustration_key TEXT NOT NULL DEFAULT 'spark',
            lesson_id INTEGER,
            examples_json TEXT NOT NULL DEFAULT '[]',
            FOREIGN KEY (lesson_id) REFERENCES lessons(id) ON DELETE SET NULL
        );

        CREATE TABLE IF NOT EXISTS mnemonics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word_id INTEGER,
            particle_id INTEGER,
            kind TEXT NOT NULL,
            content TEXT NOT NULL,
            approved INTEGER NOT NULL DEFAULT 1,
            FOREIGN KEY (word_id) REFERENCES words(id) ON DELETE CASCADE,
            FOREIGN KEY (particle_id) REFERENCES particles(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS particles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hanzi TEXT UNIQUE NOT NULL,
            pinyin TEXT NOT NULL,
            tone_number INTEGER NOT NULL DEFAULT 5,
            function_vi TEXT NOT NULL,
            position_vi TEXT NOT NULL,
            vi_equivalent TEXT NOT NULL,
            vi_warning TEXT NOT NULL,
            common_mistakes TEXT NOT NULL,
            rhyme_vi TEXT NOT NULL,
            pairs_json TEXT NOT NULL DEFAULT '[]',
            hsk_level INTEGER NOT NULL DEFAULT 1
        );

        CREATE TABLE IF NOT EXISTS sentences (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lesson_id INTEGER NOT NULL,
            sort_order INTEGER NOT NULL DEFAULT 1,
            speaker TEXT NOT NULL DEFAULT '',
            context_role TEXT NOT NULL DEFAULT 'dialogue',
            hanzi TEXT NOT NULL,
            pinyin TEXT NOT NULL,
            natural_vi TEXT NOT NULL,
            chunks_json TEXT NOT NULL DEFAULT '[]',
            FOREIGN KEY (lesson_id) REFERENCES lessons(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS exercises (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lesson_id INTEGER NOT NULL,
            step_number INTEGER NOT NULL DEFAULT 5,
            kind TEXT NOT NULL,
            sort_order INTEGER NOT NULL DEFAULT 1,
            data_json TEXT NOT NULL,
            FOREIGN KEY (lesson_id) REFERENCES lessons(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS user_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            lesson_id INTEGER NOT NULL,
            score INTEGER NOT NULL DEFAULT 0,
            avg_reflex_ms INTEGER NOT NULL DEFAULT 0,
            passed INTEGER NOT NULL DEFAULT 0,
            completed_at TEXT NOT NULL,
            UNIQUE(user_id, lesson_id),
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            FOREIGN KEY (lesson_id) REFERENCES lessons(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS review_cards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            item_type TEXT NOT NULL,
            item_id INTEGER NOT NULL,
            due_at TEXT NOT NULL,
            interval_days REAL NOT NULL DEFAULT 0,
            ease_factor REAL NOT NULL DEFAULT 2.5,
            repetitions INTEGER NOT NULL DEFAULT 0,
            lapses INTEGER NOT NULL DEFAULT 0,
            last_reviewed_at TEXT,
            UNIQUE(user_id, item_type, item_id),
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS speech_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            sentence_id INTEGER,
            target_hanzi TEXT NOT NULL,
            recognized_text TEXT NOT NULL DEFAULT '',
            total_score INTEGER NOT NULL,
            fluency_score INTEGER NOT NULL DEFAULT 80,
            completeness_score INTEGER NOT NULL DEFAULT 80,
            char_scores_json TEXT NOT NULL DEFAULT '[]',
            advice_vi TEXT NOT NULL DEFAULT '',
            saved_audio_note TEXT NOT NULL DEFAULT '',
            created_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS reflex_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            lesson_id INTEGER,
            exercise_kind TEXT NOT NULL,
            response_ms INTEGER NOT NULL,
            is_correct INTEGER NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS sources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            license TEXT NOT NULL,
            url TEXT NOT NULL,
            scope TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS hsk_vocab (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hanzi TEXT UNIQUE NOT NULL,
            traditional TEXT NOT NULL DEFAULT '',
            pinyin TEXT NOT NULL,
            tone_numbers TEXT NOT NULL DEFAULT '',
            han_viet TEXT NOT NULL DEFAULT '',
            meaning_vi TEXT NOT NULL DEFAULT '',
            meaning_en TEXT NOT NULL DEFAULT '',
            pos TEXT NOT NULL DEFAULT '',
            radical TEXT NOT NULL DEFAULT '',
            frequency INTEGER NOT NULL DEFAULT 99999,
            hsk2_level INTEGER NOT NULL DEFAULT 0,
            hsk3_level INTEGER NOT NULL DEFAULT 0,
            unit_no INTEGER NOT NULL DEFAULT 1,
            unit_title TEXT NOT NULL DEFAULT '',
            is_core INTEGER NOT NULL DEFAULT 0,
            radicals TEXT NOT NULL DEFAULT '',
            mnemonic_vi TEXT NOT NULL DEFAULT '',
            mnemonic_zh TEXT NOT NULL DEFAULT ''
        );

        CREATE INDEX IF NOT EXISTS idx_hsk_vocab_hsk2 ON hsk_vocab(hsk2_level);
        CREATE INDEX IF NOT EXISTS idx_hsk_vocab_hsk3 ON hsk_vocab(hsk3_level);
        CREATE INDEX IF NOT EXISTS idx_hsk_vocab_unit ON hsk_vocab(unit_no);

        CREATE TABLE IF NOT EXISTS hsk_grammar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            unit_no INTEGER NOT NULL DEFAULT 1,
            pattern TEXT UNIQUE NOT NULL,
            pinyin TEXT NOT NULL DEFAULT '',
            category TEXT NOT NULL DEFAULT 'Liên từ',
            category_zh TEXT NOT NULL DEFAULT '',
            explanation_vi TEXT NOT NULL,
            explanation_zh TEXT NOT NULL DEFAULT '',
            vi_trap TEXT NOT NULL DEFAULT '',
            formula TEXT NOT NULL DEFAULT '',
            formula_zh TEXT NOT NULL DEFAULT '',
            example_zh TEXT NOT NULL,
            example_py TEXT NOT NULL,
            example_vi TEXT NOT NULL,
            chunks_json TEXT NOT NULL DEFAULT '[]',
            quiz_json TEXT NOT NULL DEFAULT '{}'
        );

        CREATE TABLE IF NOT EXISTS skill_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            skill TEXT NOT NULL,
            subtype TEXT NOT NULL,
            unit_no INTEGER NOT NULL DEFAULT 1,
            hsk_level INTEGER NOT NULL DEFAULT 4,
            title TEXT NOT NULL,
            data_json TEXT NOT NULL
        );

        CREATE INDEX IF NOT EXISTS idx_skill_items_skill ON skill_items(skill);

        CREATE TABLE IF NOT EXISTS skill_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            skill TEXT NOT NULL,
            item_id INTEGER,
            score INTEGER NOT NULL DEFAULT 0,
            is_correct INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS book_units (
            unit_no INTEGER PRIMARY KEY,
            title_zh TEXT NOT NULL,
            title_vi TEXT NOT NULL,
            pinyin TEXT NOT NULL DEFAULT '',
            summary_vi TEXT NOT NULL DEFAULT '',
            summary_zh TEXT NOT NULL DEFAULT '',
            illustration_key TEXT NOT NULL DEFAULT 'pretty',
            textbook_url TEXT NOT NULL DEFAULT '',
            practice_json TEXT NOT NULL DEFAULT '{}',
            texts_json TEXT NOT NULL DEFAULT '{}'
        );

        CREATE TABLE IF NOT EXISTS user_notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            hanzi TEXT NOT NULL,
            pinyin TEXT NOT NULL DEFAULT '',
            han_viet TEXT NOT NULL DEFAULT '',
            meaning_vi TEXT NOT NULL DEFAULT '',
            note_text TEXT NOT NULL DEFAULT '',
            tag TEXT NOT NULL DEFAULT 'Cần nhớ',
            unit_no INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );
        """
    )
    # Safe column migration for existing SQLite files
    cols = {r[1] for r in conn.execute("PRAGMA table_info(book_units)").fetchall()}
    if "texts_json" not in cols:
        conn.execute("ALTER TABLE book_units ADD COLUMN texts_json TEXT NOT NULL DEFAULT '{}'")

    v_cols = {r[1] for r in conn.execute("PRAGMA table_info(hsk_vocab)").fetchall()}
    for col_name, col_def in (
        ("is_core", "INTEGER NOT NULL DEFAULT 0"),
        ("radicals", "TEXT NOT NULL DEFAULT ''"),
        ("mnemonic_vi", "TEXT NOT NULL DEFAULT ''"),
        ("mnemonic_zh", "TEXT NOT NULL DEFAULT ''"),
    ):
        if col_name not in v_cols:
            conn.execute(f"ALTER TABLE hsk_vocab ADD COLUMN {col_name} {col_def}")

    g_cols = {r[1] for r in conn.execute("PRAGMA table_info(hsk_grammar)").fetchall()}
    for col_name, col_def in (
        ("category_zh", "TEXT NOT NULL DEFAULT ''"),
        ("explanation_zh", "TEXT NOT NULL DEFAULT ''"),
        ("formula_zh", "TEXT NOT NULL DEFAULT ''"),
        ("quiz_json", "TEXT NOT NULL DEFAULT '{}'"),
    ):
        if col_name not in g_cols:
            conn.execute(f"ALTER TABLE hsk_grammar ADD COLUMN {col_name} {col_def}")
    conn.commit()
    conn.close()


# ---- Password & Auth helpers ----

def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 120000)
    return f"{salt}${dk.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        salt, expected = stored.split("$", 1)
    except ValueError:
        return False
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 120000)
    return hmac.compare_digest(dk.hex(), expected)


# ---- SM-2 Spaced Repetition Algorithm ----

def compute_sm2(
    quality: int,
    repetitions: int,
    interval_days: float,
    ease_factor: float,
    lapses: int,
) -> dict:
    """
    SM-2 adapted to 4 friendly user buttons:
      1 = Quên rồi (Again -> grade 1)
      2 = Hơi khó (Hard  -> grade 3)
      3 = Nhớ được (Good -> grade 4)
      4 = Quá dễ (Easy   -> grade 5)
    """
    grade_map = {1: 1, 2: 3, 3: 4, 4: 5}
    q = grade_map.get(quality, 4)
    now = datetime.utcnow()

    if q < 3:
        new_reps = 0
        new_interval = 0.0
        new_lapses = lapses + 1
        new_ef = max(1.3, ease_factor - 0.2)
        due_at = now + timedelta(minutes=2)  # return in same session
    else:
        new_lapses = lapses
        if repetitions == 0:
            new_interval = 1.0 if q != 5 else 2.0
        elif repetitions == 1:
            new_interval = 4.0 if q == 3 else (6.0 if q == 4 else 8.0)
        else:
            factor = 0.85 if q == 3 else (1.0 if q == 4 else 1.3)
            new_interval = round(interval_days * ease_factor * factor, 1)
        new_reps = repetitions + 1
        new_ef = max(1.3, round(ease_factor + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02)), 2))
        due_at = now + timedelta(days=new_interval)

    return {
        "repetitions": new_reps,
        "interval_days": new_interval,
        "ease_factor": new_ef,
        "lapses": new_lapses,
        "due_at": due_at.isoformat(timespec="seconds"),
    }


def ensure_default_user(db_path: str | None = None) -> int:
    conn = get_conn(db_path)
    row = conn.execute("SELECT id FROM users WHERE email = ?", ("demo@hanxuoi.vn",)).fetchone()
    if row:
        uid = row["id"]
        conn.close()
        return uid
    now = datetime.utcnow().isoformat(timespec="seconds")
    today = datetime.utcnow().date().isoformat()
    cur = conn.execute(
        """
        INSERT INTO users (email, name, password_hash, daily_goal_minutes, recommended_level, streak_days, last_study_date, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        ("demo@hanxuoi.vn", "Bạn học mới", hash_password("hanxuoi123"), 15, 0, 3, today, now),
    )
    uid = cur.lastrowid
    conn.commit()
    conn.close()
    return uid


def touch_streak(conn: sqlite3.Connection, user_id: int) -> int:
    today = datetime.utcnow().date()
    row = conn.execute("SELECT streak_days, last_study_date FROM users WHERE id = ?", (user_id,)).fetchone()
    if not row:
        return 1
    streak = row["streak_days"] or 0
    last_str = row["last_study_date"]
    if not last_str:
        streak = 1
    else:
        try:
            last_date = datetime.fromisoformat(last_str).date()
        except ValueError:
            last_date = today
        delta = (today - last_date).days
        if delta == 1:
            streak += 1
        elif delta > 1:
            streak = 1
        elif streak == 0:
            streak = 1
    conn.execute(
        "UPDATE users SET streak_days = ?, last_study_date = ? WHERE id = ?",
        (streak, today.isoformat(), user_id),
    )
    return streak
