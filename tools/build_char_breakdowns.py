# -*- coding: utf-8 -*-
"""
Dựng dữ liệu cho cửa sổ "Giải thích bộ thủ & từ liên quan" (313 từ mới, 428 chữ của 《HSK标准教程 4上》).

Nội dung soạn tay nằm ở hsk4_char_stories.py (từng chữ), hsk4_mnemonics.py (từng từ) và
tools/related_words.py (từ liên quan), tools/word_examples.py (câu ví dụ thêm). Script này chỉ ghép
chúng với số nét, câu ví dụ trong giáo trình (dist/static/data/bundle.json) và danh sách từ HSK 1–6.

Output: static/data/char_breakdowns.json
"""
import json
import os
import re
import sys
import unicodedata

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
sys.path.insert(0, os.path.join(BASE_DIR, "tools"))

from hsk4_char_stories import CHAR_GUIDE, COMPONENTS, RADICAL_PINYIN, RADICALS, parse_parts, part_gloss  # noqa: E402
from hsk4_grammar_full import TEXTBOOK_CORE_VOCAB  # noqa: E402
from hsk4_mnemonics import CORE_MNEMONICS, word_pieces  # noqa: E402
from related_words import RELATED_DROP, RELATED_PICKS, RELATED_VI  # noqa: E402
from word_examples import PREFER_THESE, WORD_EXAMPLES  # noqa: E402

STROKES_PATH = os.path.join(BASE_DIR, "static", "data", "strokes.json")
HSK_JSON = os.path.join(BASE_DIR, "data", "complete-hsk.min.json")
XUE_JSON = os.path.join(BASE_DIR, "data", "xue-dict.json")
BUNDLE_PATH = os.path.join(BASE_DIR, "dist", "static", "data", "bundle.json")
OUT_PATH = os.path.join(BASE_DIR, "static", "data", "char_breakdowns.json")

MAX_RELATED = 4
TONE_MARKS = {"\u0304": 1, "\u0301": 2, "\u030c": 3, "\u0300": 4}


def detect_tone(py: str) -> int:
    for mark in unicodedata.normalize("NFD", py):
        if mark in TONE_MARKS:
            return TONE_MARKS[mark]
    return 5


def rhyme(py: str) -> str:
    """Vần chính, bỏ dấu thanh, phụ âm đầu và âm đệm: "jiǎo" và "yāo" đều là "ao"."""
    plain = "".join(c for c in unicodedata.normalize("NFD", py) if c not in TONE_MARKS)
    final = re.sub(r"^(zh|ch|sh|[bpmfdtnlgkhjqxrzcsyw])", "", plain)
    final = {"iu": "ou", "ui": "ei", "un": "en"}.get(final, final)
    return re.sub(r"^[iu](?=[aeo])", "", final)


def show_comp(comp: str) -> str:
    return comp.replace("⺼", "月")


def build_part(comp: str, role: str, custom: str, ch: str) -> dict:
    guide = CHAR_GUIDE[ch]
    name, _, name_zh = RADICALS.get(comp, ("", "", ""))
    gloss = part_gloss(comp, custom)
    # Bộ phận chỉ gợi âm thì nghĩa riêng của nó dễ gây rối, trừ khi cách nhớ có nhắc tới
    if role == "a" and not custom and f"({show_comp(comp)})" not in guide["story_vi"]:
        name = gloss = ""
    vi = f"bộ {name}: {gloss}" if name and not custom else gloss

    roles_vi, roles_zh = [], []
    if "n" in role:
        roles_vi.append("gợi nghĩa")
        roles_zh.append("表意")
    if "a" in role:
        part_py = RADICAL_PINYIN.get(comp) or COMPONENTS[comp][1]
        differs = "" if rhyme(part_py) == rhyme(guide["py"]) else ", nay đọc hơi khác"
        roles_vi.append(f"gợi âm ({part_py} → {guide['py']}{differs})")
        roles_zh.append(f"表音（{part_py} → {guide['py']}）")
    return {
        "p": show_comp(comp),
        "vi": vi,
        "zh": name_zh,
        "role_vi": " + ".join(roles_vi) or "hình để nhớ",
        "role_zh": "、".join(roles_zh) or "助记",
    }


def build_char(ch: str, stroke_count: int, assoc: list[dict]) -> dict:
    guide = CHAR_GUIDE[ch]
    name, meaning, name_zh = RADICALS[guide["rad"]]
    rad = show_comp(guide["rad"])
    return {
        "ch": ch,
        "py": guide["py"],
        "tone": detect_tone(guide["py"]),
        "hv": guide["hv"],
        "vi": guide["vi"],
        "rad": f"{name} {rad} ({meaning})",
        "rad_zh": f"{rad}（{name_zh}）",
        "strokes": stroke_count,
        "parts": [build_part(comp, role, custom, ch) for comp, role, custom in parse_parts(guide["parts"])],
        "story_vi": guide["story_vi"],
        "story_zh": guide["story_zh"],
        "assoc": assoc,
    }


def collect_sentences(bundle: dict) -> list[dict]:
    """Mọi câu trong giáo trình: hội thoại, bài khóa, văn hóa, bài tập và ngữ pháp."""
    official_sents = []
    for u in (bundle.get("units") or {}).values():
        tx = u.get("texts") or {}
        for item in (tx.get("dialogues") or []) + (tx.get("passages") or []):
            for s in (item.get("turns") or []) + (item.get("sentences") or []):
                if s.get("zh"):
                    official_sents.append({"zh": s["zh"], "py": s.get("py", ""), "vi": s.get("vi", ""), "pri": 0})
        cult = tx.get("culture") or {}
        for s in cult.get("sentences") or []:
            if s.get("zh"):
                official_sents.append({"zh": s["zh"], "py": s.get("py", ""), "vi": s.get("vi", ""), "pri": 1})
        lx2 = tx.get("tb_lianxi2") or {}
        for gr in lx2.get("groups") or []:
            for it in gr.get("items") or []:
                ans_clean = re.sub(r"\s*\(.*?\)", "", it.get("answer", ""))
                sent = it.get("prompt", "").replace("________", ans_clean)
                if sent:
                    official_sents.append({"zh": sent, "py": "", "vi": "", "pri": 2})
        cmp = tx.get("tb_compare") or {}
        for it in cmp.get("items") or []:
            v0 = (it.get("valid") or [""])[0]
            sent = it.get("prompt", "").replace("________", v0)
            if sent:
                official_sents.append({"zh": sent, "py": "", "vi": "", "pri": 2})
        ext = tx.get("tb_extension") or {}
        for it in ext.get("items") or []:
            sent = it.get("prompt", "").replace("________", it.get("answer", ""))
            if sent:
                official_sents.append({"zh": sent, "py": "", "vi": "", "pri": 2})
    for g in bundle.get("hsk4_grammar") or []:
        if g.get("example_zh"):
            official_sents.append({"zh": g["example_zh"], "py": g.get("example_py", ""), "vi": g.get("example_vi", ""), "pri": 0})
    return official_sents


def pinyin_tokens(py: str) -> set[str]:
    """Các từ trong dòng pinyin, vì pinyin giáo trình viết liền theo từ: {"tā", "xuéxí", …}."""
    return set(re.findall(r"[^\W\d_]+", unicodedata.normalize("NFC", py).lower()))


def uses_word(word: str, pinyin: str, sentence: dict) -> bool:
    """
    Câu có dùng đúng từ này không, hay chỉ chứa mặt chữ? Loại 葡萄 trong 葡萄酒 và 得 trong 值得;
    riêng từ một chữ còn phải khớp pinyin để loại 轻 trong 年轻 và 得 (de) khi đang học 得 (děi).
    """
    text = sentence["zh"]
    for longer in CORE_MNEMONICS:
        if word in longer and word != longer:
            text = text.replace(longer, "")
    if word not in text:
        return False
    return len(word) > 1 or pinyin.lower() in pinyin_tokens(sentence["py"])


def pick_examples(word: str, pinyin: str, sentences: list[dict]) -> list[dict]:
    """Hai câu ví dụ: câu giáo trình dễ đọc trước, rồi câu soạn thêm, cuối cùng mới tới câu dài hoặc thiếu dịch."""
    usable = [s for s in sentences if uses_word(word, pinyin, s)]
    usable.sort(key=lambda s: (s["pri"], abs(len(s["zh"]) - 18)))

    def easy(s):
        return bool(s["py"] and s["vi"]) and 6 <= len(s["zh"]) <= 54

    extra = [{"zh": zh, "py": py, "vi": vi} for zh, py, vi in WORD_EXAMPLES.get(word, [])]
    textbook = [s for s in usable if easy(s)]
    ordered = extra + textbook if word in PREFER_THESE else textbook + extra
    ordered += [s for s in usable if not easy(s)]
    picked = {}
    for s in ordered:
        picked.setdefault(s["zh"], {"zh": s["zh"], "py": s["py"], "vi": s["vi"]})
    return list(picked.values())[:2]


def short_vi(raw: str) -> str:
    """Nghĩa đầu tiên dùng được trong dòng từ điển thô."""
    for clause in re.split(r"[;；/]", raw or ""):
        clause = re.sub(r"\([^)]*\)", "", clause).strip()
        if clause and "[" not in clause and not re.match(r"(họ|tên|biến thể)\b", clause, re.I):
            return clause
    return ""


class RelatedWords:
    """Từ HSK 1–6 thông dụng có chung chữ, nghĩa ưu tiên bản đã soát tay."""

    def __init__(self, vocab: list[dict], hsk_db: list[dict], xue_db: list[dict]):
        self.py = {}
        self.vi = {}
        for x in xue_db:
            self.vi.setdefault(x.get("s"), short_vi(x.get("vi")))
            self.py.setdefault(x.get("s"), x.get("p") or "")
        pool = []
        for item in hsk_db:
            hz = item.get("s") or ""
            levels = [int(re.sub(r"\D", "", lv)) for lv in item.get("l") or [] if re.search(r"\d", lv)]
            py = ((item.get("f") or [{}])[0].get("i") or {}).get("y") or ""
            if py:
                self.py[hz] = py
            if levels and min(levels) <= 6 and 2 <= len(hz) <= 4:
                pool.append((min(levels), int(item.get("q") or 99999), hz))
        for v in vocab:
            self.py[v["hanzi"]] = v["pinyin"]
        self.vi.update({w: entry["vi"].split(";")[0] for w, entry in CORE_MNEMONICS.items()})
        self.vi.update(RELATED_VI)

        self.by_char = {}
        for ch, picks in RELATED_PICKS.items():
            self.by_char[ch] = [hz for hz, _, _ in picks]
            for hz, py, vi in picks:
                self.py[hz], self.vi[hz] = py, vi
        for _, _, hz in sorted(pool):
            if hz in RELATED_DROP or not self.vi.get(hz):
                continue
            for ch in set(hz):
                words = self.by_char.setdefault(ch, [])
                if hz not in words:
                    words.append(hz)

    def entry(self, hz: str) -> dict:
        return {"hz": hz, "py": self.py[hz].replace("\u200b", ""), "vi": self.vi[hz]}

    def for_char(self, ch: str, count: int = 3) -> list[dict]:
        return [self.entry(hz) for hz in self.by_char.get(ch, [])[:count]]

    def for_word(self, word: str) -> list[dict]:
        """Lần lượt lấy mỗi chữ một từ để các chữ trong từ đều có ví dụ."""
        queues = [[hz for hz in self.by_char.get(ch, []) if hz != word] for ch in dict.fromkeys(word)]
        picked = []
        while len(picked) < MAX_RELATED and any(queues):
            for queue in queues:
                while queue and queue[0] in picked:
                    queue.pop(0)
                if queue and len(picked) < MAX_RELATED:
                    picked.append(queue.pop(0))
        return [self.entry(hz) for hz in picked]


def load_json(path: str):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def build():
    strokes = load_json(STROKES_PATH)
    bundle = load_json(BUNDLE_PATH)
    sentences = collect_sentences(bundle)
    related = RelatedWords(bundle.get("hsk4_vocab") or [], load_json(HSK_JSON), load_json(XUE_JSON))

    core_words = list(dict.fromkeys(w for u in range(1, 11) for w in TEXTBOOK_CORE_VOCAB[u]))
    core_chars = sorted(set("".join(core_words)))

    chars_out = {
        ch: build_char(ch, len((strokes.get(ch) or {}).get("s") or []), related.for_char(ch))
        for ch in core_chars
    }
    words_out = {
        w: {
            "meaning_vi": CORE_MNEMONICS[w]["vi"],
            "hv": CORE_MNEMONICS[w].get("hv", " ".join(CHAR_GUIDE[ch]["hv"] for ch in w)),
            "examples": pick_examples(w, related.py[w], sentences),
            "pieces": [{"label": label, "desc": desc} for label, desc in word_pieces(w)],
            "note_vi": CORE_MNEMONICS[w]["note"],
            "combine_zh": CORE_MNEMONICS[w]["zh"],
            "related": related.for_word(w),
        }
        for w in core_words
    }

    # Chế độ 中文 không được lẫn chữ tiếng Việt (bỏ qua các dấu thanh pinyin)
    vi_re = re.compile(r"[ăâđêôơưĂÂĐÊÔƠƯảãạằắẳẵặầấẩẫậẻẽẹềếểễệỉĩịỏõọồốổỗộờớởỡợủũụừứửữựỳýỷỹỵ]")
    zh_texts = [(ch, t) for ch, d in chars_out.items()
                for t in (d["rad_zh"], d["story_zh"], *(p["zh"] + p["role_zh"] for p in d["parts"]))]
    zh_texts += [(w, d["combine_zh"]) for w, d in words_out.items()]
    leaks = [(key, text) for key, text in zh_texts if vi_re.search(text)]
    assert not leaks, f"Vietnamese leaked into ZH fields: {leaks[:5]}"
    assert len(words_out) == 313 and len(chars_out) == 428
    assert all(d["strokes"] for d in chars_out.values()), "Missing stroke counts"

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump({"chars": chars_out, "words": words_out}, f, ensure_ascii=False, separators=(",", ":"))
    with_examples = sum(1 for d in words_out.values() if d["examples"])
    print(f"Saved {OUT_PATH} ({os.path.getsize(OUT_PATH) / 1024:.1f} KB): "
          f"{len(chars_out)} chars, {len(words_out)} words, {with_examples} words with examples.")


if __name__ == "__main__":
    build()
