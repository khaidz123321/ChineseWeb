"""
Build a 100% self-contained static GitHub Pages bundle in `dist/` directly from SQLite (`hanxuoi.db`).
Local `python app.py` remains unchanged; GitHub Pages serves `dist/` with full interactivity!
"""
import json
import os
import shutil
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

import app as hanxuoi_app  # noqa: E402
from db import get_conn  # noqa: E402
from hsk4_ingest import ingest_hsk4_curriculum  # noqa: E402
from seed_data import PLACEMENT_QUESTIONS, seed_all  # noqa: E402

DIST_DIR = os.path.join(BASE_DIR, "dist")


def build_pages():
    seed_all()
    ingest_hsk4_curriculum()

    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)
    os.makedirs(DIST_DIR, exist_ok=True)

    # 1. Copy static assets -> dist/static/
    shutil.copytree(os.path.join(BASE_DIR, "static"), os.path.join(DIST_DIR, "static"))

    # 2. Rewrite /static/img/ & /static/data/ -> ./static/... for GitHub Pages subpath
    illus_path = os.path.join(DIST_DIR, "static", "js", "illustrations.js")
    with open(illus_path, encoding="utf-8") as f:
        illus_js = f.read()
    with open(illus_path, "w", encoding="utf-8") as f:
        f.write(illus_js.replace('"/static/img/', '"./static/img/'))

    hsk4_js_path = os.path.join(DIST_DIR, "static", "js", "hsk4.js")
    with open(hsk4_js_path, encoding="utf-8") as f:
        hsk4_js = f.read()
    with open(hsk4_js_path, "w", encoding="utf-8") as f:
        f.write(hsk4_js.replace('"/static/data/', '"./static/data/').replace('"/static/img/', '"./static/img/'))

    cat_js_path = os.path.join(DIST_DIR, "static", "js", "cat_pet.js")
    if os.path.exists(cat_js_path):
        with open(cat_js_path, encoding="utf-8") as f:
            cat_js = f.read()
        with open(cat_js_path, "w", encoding="utf-8") as f:
            f.write(cat_js.replace('"/static/img/', '"./static/img/'))

    # 3. Create dist/index.html with static meta flag + relative ./static/ paths + static_adapter.js
    with open(os.path.join(BASE_DIR, "static", "index.html"), encoding="utf-8") as f:
        html = f.read()
    html = html.replace('href="/static/', 'href="./static/').replace('src="/static/', 'src="./static/')
    html = html.replace(
        '<meta name="viewport" content="width=device-width, initial-scale=1.0" />',
        '<meta name="viewport" content="width=device-width, initial-scale=1.0" />\n  <meta name="hanxuoi-static" content="1" />',
    )
    html = html.replace(
        '<script src="./static/js/api.js',
        '<script src="./static/js/static_adapter.js?v=51"></script>\n  <script src="./static/js/api.js',
    )
    with open(os.path.join(DIST_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)

    # Add .nojekyll for clean GitHub Pages asset serving
    with open(os.path.join(DIST_DIR, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")

    # 4. Export full SQLite curriculum & dictionary into dist/static/data/bundle.json
    conn = get_conn()
    try:
        # Use app handlers directly so bundle schema matches live REST API 1-to-1!
        dashboard = hanxuoi_app.api_dashboard()
        hsk4_overview = hanxuoi_app.api_hsk4_overview()
        particles = hanxuoi_app.api_particles()["particles"]
        sources = hanxuoi_app.api_sources()["sources"]
        hsk4_grammar = hanxuoi_app.api_hsk4_grammar()["grammar"]

        units = {}
        for u in hsk4_overview["units"]:
            uno = u["unit_no"]
            units[str(uno)] = hanxuoi_app.api_book_unit_detail(uno)

        lessons_by_id = {}
        for r in conn.execute("SELECT id FROM lessons ORDER BY id").fetchall():
            lessons_by_id[str(r["id"])] = hanxuoi_app.api_get_lesson(r["id"])

        hsk4_vocab = [
            {
                "id": r["id"],
                "hanzi": r["hanzi"],
                "pinyin": r["pinyin"],
                "tone_numbers": r["tone_numbers"],
                "han_viet": r["han_viet"],
                "meaning_vi": r["meaning_vi"],
                "pos": r["pos"],
                "radical": r["radical"],
                "hsk2_level": r["hsk2_level"],
                "hsk3_level": r["hsk3_level"],
                "unit_no": r["unit_no"],
                "unit_title": r["unit_title"],
                "is_core": r["is_core"],
                "radicals": r["radicals"],
                "mnemonic_vi": r["mnemonic_vi"],
                "mnemonic_zh": r["mnemonic_zh"],
            }
            for r in conn.execute("SELECT * FROM hsk_vocab ORDER BY is_core DESC, frequency ASC").fetchall()
        ]

        # Build compact Highlight-to-Translate + Pinyin dictionary (all HSK 1-4 + single chars from 119k dict)
        full_dict, char_hv = hanxuoi_app._load_full_dict()
        dict_map = {}
        for v in hsk4_vocab:
            dict_map[v["hanzi"]] = {"p": v["pinyin"], "hv": v["han_viet"], "vi": v["meaning_vi"]}
        # Add single-char readings & common 2-char words from full_dict for highlight-to-translate coverage
        for hz, entry in full_dict.items():
            if hz not in dict_map and len(hz) == 1 and entry.get("vi"):
                dict_map[hz] = {"p": entry.get("pinyin", ""), "hv": char_hv.get(hz, entry.get("sv", "")), "vi": entry["vi"]}
        # Also include all words appearing in the 120 chapter exercises so highlighting any text in any exercise translates cleanly!
        ex_text_blob = json.dumps(units, ensure_ascii=False)
        for hz, entry in full_dict.items():
            if hz not in dict_map and 2 <= len(hz) <= 6 and hz in ex_text_blob and entry.get("vi"):
                hv = " ".join(char_hv.get(c, "") for c in hz).strip() or entry.get("sv", "")
                dict_map[hz] = {"p": entry.get("pinyin", ""), "hv": hv, "vi": entry["vi"]}

        bundle = {
            "dashboard": dashboard,
            "hsk4_overview": hsk4_overview,
            "units": units,
            "lessons_by_id": lessons_by_id,
            "particles": particles,
            "placement": PLACEMENT_QUESTIONS,
            "sources": sources,
            "hsk4_vocab": hsk4_vocab,
            "hsk4_grammar": hsk4_grammar,
            "dict_map": dict_map,
        }
    finally:
        conn.close()

    data_dir = os.path.join(DIST_DIR, "static", "data")
    os.makedirs(data_dir, exist_ok=True)
    out_json = os.path.join(data_dir, "bundle.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(bundle, f, ensure_ascii=False, separators=(",", ":"))

    kb = os.path.getsize(out_json) / 1024.0
    print(f"Built GitHub Pages dist/ successfully! bundle.json = {kb:.1f} KB, dict entries = {len(dict_map)}")

    # Integrity checks
    assert os.path.exists(os.path.join(DIST_DIR, "index.html"))
    assert len(units) == 10
    assert len(hsk4_grammar) == 50, f"Expected 50 grammar points, got {len(hsk4_grammar)}"
    for uno_str, u_detail in units.items():
        assert len(u_detail["texts"]["dialogues"]) == 3, f"Unit {uno_str} expected 3 dialogues"
        assert len(u_detail["texts"]["passages"]) == 2, f"Unit {uno_str} expected 2 passages"
        for tx_item in u_detail["texts"]["dialogues"] + u_detail["texts"]["passages"]:
            assert tx_item.get("audio_url", "").startswith("https://archive.org/download/hsk4-baihoc/"), f"Missing real MP3 on {tx_item.get('id')}"
        wb_aud = u_detail["texts"].get("workbook_audio") or []
        assert len(wb_aud) == 3, f"Unit {uno_str} expected 3 workbook listening MP3s"
        for tr in wb_aud:
            assert tr.get("audio_url", "").startswith("https://archive.org/download/h4baitap/"), f"Missing workbook MP3 on unit {uno_str}"
        assert u_detail["texts"].get("warmup"), f"Unit {uno_str} missing warmup"
        assert len(u_detail["texts"].get("collocations") or []) == 4, f"Unit {uno_str} missing collocations"
        assert u_detail["texts"].get("culture"), f"Unit {uno_str} missing culture"
        assert u_detail["texts"].get("workbook_reading"), f"Unit {uno_str} missing workbook_reading"
        assert u_detail["texts"].get("workbook_writing"), f"Unit {uno_str} missing workbook_writing"
        assert u_detail["texts"].get("tb_compare"), f"Unit {uno_str} missing tb_compare"
        assert u_detail["texts"].get("tb_extension"), f"Unit {uno_str} missing tb_extension"
        assert len(u_detail["grammar"]) == 5, f"Unit {uno_str} expected 5 grammar points"
    assert sum(1 for v in hsk4_vocab if v["is_core"] == 1) == 313, "Expected EXACTLY 313 core vocab rows"
    assert sum(1 for v in hsk4_vocab if v["is_core"] == 1 and v["mnemonic_vi"]) == 313, "Expected 313/313 core mnemonics"
    from hsk4_grammar_full import TEXTBOOK_CORE_VOCAB
    for uno_str, u_detail in units.items():
        uno_i = int(uno_str)
        allowed_chars = {c for w in TEXTBOOK_CORE_VOCAB[uno_i] for c in w if "\u4e00" <= c <= "\u9fff"}
        for sc in u_detail["stroke_chars"]:
            assert sc["hanzi"] in allowed_chars, f"U{uno_i} leaked non-core char {sc['hanzi']}!"
    assert os.path.exists(os.path.join(DIST_DIR, "static", "img", "wb_write", "u1_q49.jpg"))
    assert len(hsk4_vocab) >= 3300
    assert os.path.exists(os.path.join(DIST_DIR, "static", "data", "strokes.json"))
    assert os.path.exists(os.path.join(DIST_DIR, "static", "data", "char_breakdowns.json"))
    assert os.path.exists(os.path.join(DIST_DIR, "static", "data", "explanations.json"))
    assert os.path.exists(os.path.join(DIST_DIR, "static", "data", "cue_cards.json"))
    assert os.path.exists(os.path.join(DIST_DIR, "static", "img", "units", "u1_love.jpg"))
    assert os.path.exists(os.path.join(DIST_DIR, "static", "img", "cat", "white_cat_sheet.png"))
    assert os.path.exists(os.path.join(DIST_DIR, "static", "img", "cat", "cat_house_open.png"))
    assert os.path.exists(os.path.join(DIST_DIR, "static", "img", "cat", "cat_house_closed.png"))
    assert os.path.exists(os.path.join(DIST_DIR, "static", "img", "cat", "food_bowl_full.png"))
    assert os.path.exists(os.path.join(DIST_DIR, "static", "img", "cat", "food_bowl_half.png"))
    assert os.path.exists(os.path.join(DIST_DIR, "static", "img", "cat", "food_bowl_empty.png"))
    assert os.path.exists(os.path.join(DIST_DIR, "static", "img", "memes", "meme_victory.jpg"))
    assert os.path.exists(os.path.join(DIST_DIR, "static", "img", "stickers", "cat_high.png"))


if __name__ == "__main__":
    build_pages()
