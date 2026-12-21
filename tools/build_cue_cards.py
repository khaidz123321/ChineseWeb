# -*- coding: utf-8 -*-
"""
Generate multi-format per-lesson Cue Cards (`static/data/cue_cards.json`) strictly from
each lesson's official 《HSK标准教程 4上》 core vocabulary (315 words), grammar points (50),
real textbook sentences (课文 / 练习 2 / 比一比 / 扩展), and verified explanations.

6 active-recall card types per lesson (inspired by Anki HSK / Spoonfed Chinese / Cloze best practices):
  1. `vocab`   - Hanzi → Pinyin, Meaning, Example, Radical Breakdown, Stroke Pad
  2. `cloze`   - Contextual fill-in-the-blank sentence (real textbook sentence + 4 options)
  3. `audio`   - Audio-first listening recall (Hanzi hidden until flipped + 4 options)
  4. `meaning` - Meaning/Hán-Việt → Hanzi active production (+ 4 options & stroke pad)
  5. `grammar` - Cloze deletion on official 注释 grammar pattern example sentence
  6. `compare` - Near-synonym 比一比 / same-char 扩展 contrast card with exact explanation
"""
import json
import os
import random
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from hsk4_grammar_full import TEXTBOOK_CORE_VOCAB  # noqa: E402

BUNDLE_PATH = os.path.join(BASE_DIR, "dist", "static", "data", "bundle.json")
CB_PATH = os.path.join(BASE_DIR, "static", "data", "char_breakdowns.json")
EXP_PATH = os.path.join(BASE_DIR, "static", "data", "explanations.json")
OUT_PATH = os.path.join(BASE_DIR, "static", "data", "cue_cards.json")


def short_vi(raw: str, max_len: int = 44) -> str:
    if not raw:
        return ""
    s = re.split(r"[;；/]", str(raw))[0].strip()
    s = re.sub(r"\([^)]*\)", "", s).strip() or s
    if len(s) > max_len:
        s = s[:max_len].rsplit(" ", 1)[0] + "…"
    return s


def pick_distractors(target_word: str, pool: list, count: int = 3, rng: random.Random = None):
    cands = [w for w in pool if w != target_word]
    if rng:
        rng.shuffle(cands)
    return cands[:count]


def build():
    rng = random.Random(20261221)
    bundle = json.load(open(BUNDLE_PATH, encoding="utf-8"))
    cb = json.load(open(CB_PATH, encoding="utf-8"))
    ex = json.load(open(EXP_PATH, encoding="utf-8"))

    v_map = {}
    for v in bundle.get("hsk4_vocab") or []:
        if v["hanzi"] not in v_map or v.get("is_core"):
            v_map[v["hanzi"]] = v

    # Official sentence pool per unit (dialogues + passages + culture + grammar)
    unit_sents = {}
    for uno_str, u in (bundle.get("units") or {}).items():
        uno = int(uno_str)
        sents = []
        tx = u.get("texts") or {}
        for item in (tx.get("dialogues") or []) + (tx.get("passages") or []):
            for s in (item.get("turns") or []) + (item.get("sentences") or []):
                if s.get("zh"):
                    sents.append({"zh": s["zh"], "py": s.get("py", ""), "vi": s.get("vi", "")})
        for s in (tx.get("culture") or {}).get("sentences") or []:
            if s.get("zh"):
                sents.append({"zh": s["zh"], "py": s.get("py", ""), "vi": s.get("vi", "")})
        for g in u.get("grammar") or []:
            if g.get("example_zh"):
                sents.append({"zh": g["example_zh"], "py": g.get("example_py", ""), "vi": g.get("example_vi", "")})
        unit_sents[uno] = sents

    decks = {}
    totals_by_type = {}

    for uno in range(1, 11):
        u_obj = (bundle.get("units") or {}).get(str(uno)) or {}
        u_meta = u_obj.get("unit") or {}
        tx = u_obj.get("texts") or {}
        core_list = list(TEXTBOOK_CORE_VOCAB[uno])
        cards = []
        cid = 1

        def add_card(ctype: str, payload: dict):
            nonlocal cid
            c = {"id": f"u{uno}-{ctype}-{cid}", "unit_no": uno, "type": ctype, **payload}
            cards.append(c)
            totals_by_type[ctype] = totals_by_type.get(ctype, 0) + 1
            cid += 1

        # 1. Core vocabulary cards: `vocab` (all 315) + balanced `cloze`, `audio`, `meaning`
        for wi, w in enumerate(core_list):
            v = v_map.get(w) or {}
            w_cb = (cb.get("words") or {}).get(w) or {}
            py = v.get("pinyin", "")
            tones = v.get("tone_numbers", "")
            hv = v.get("han_viet", "")
            vi_full = v.get("meaning_vi", "") or w_cb.get("meaning_vi", "")
            vi_short = short_vi(vi_full, 40)
            pos = v.get("pos", "")
            rad = v.get("radical", "")

            # Best real example sentence containing `w`
            ex_list = w_cb.get("examples") or []
            best_ex = next((e for e in ex_list if w in e.get("zh", "")), None)
            if not best_ex:
                best_ex = next((s for s in unit_sents.get(uno, []) if w in s.get("zh", "")), None)

            # (A) Standard recognition card (Hanzi -> Pinyin/Meaning/Example/Breakdown)
            add_card("vocab", {
                "hanzi": w,
                "pinyin": py,
                "tone_numbers": tones,
                "han_viet": hv,
                "meaning_vi": vi_full,
                "pos": pos,
                "radical": rad,
                "example_zh": best_ex["zh"] if best_ex else "",
                "example_py": best_ex.get("py", "") if best_ex else "",
                "example_vi": best_ex.get("vi", "") if best_ex else "",
            })

            # (B) Cloze deletion card (every word that has a clean real textbook sentence!)
            if best_ex and w in best_ex["zh"]:
                blank_zh = best_ex["zh"].replace(w, "________", 1)
                d_words = pick_distractors(w, core_list, 3, rng)
                opts = [w] + d_words
                rng.shuffle(opts)
                opt_meta = {ow: {"py": (v_map.get(ow) or {}).get("pinyin", ""), "vi": short_vi((v_map.get(ow) or {}).get("meaning_vi", ""), 32)} for ow in opts}
                add_card("cloze", {
                    "hanzi": w,
                    "pinyin": py,
                    "han_viet": hv,
                    "meaning_vi": vi_short,
                    "prompt_zh": blank_zh,
                    "full_zh": best_ex["zh"],
                    "full_py": best_ex.get("py", ""),
                    "full_vi": best_ex.get("vi", ""),
                    "hint_vi": f"{pos} · {hv}" if (pos and hv) else (hv or pos),
                    "hint_zh": f"部首 {rad}" if rad else "",
                    "options": opts,
                    "opt_meta": opt_meta,
                    "answer": w,
                })

            # (C) Audio-first listening recall card (every 2nd word -> ~158 focused listening cards)
            if wi % 2 == 0:
                d_words = pick_distractors(w, core_list, 3, rng)
                opts = [w] + d_words
                rng.shuffle(opts)
                opt_meta = {ow: {"py": (v_map.get(ow) or {}).get("pinyin", ""), "vi": short_vi((v_map.get(ow) or {}).get("meaning_vi", ""), 32)} for ow in opts}
                add_card("audio", {
                    "hanzi": w,
                    "pinyin": py,
                    "tone_numbers": tones,
                    "han_viet": hv,
                    "meaning_vi": vi_short,
                    "pos": pos,
                    "example_zh": best_ex["zh"] if best_ex else "",
                    "example_vi": best_ex.get("vi", "") if best_ex else "",
                    "options": opts,
                    "opt_meta": opt_meta,
                    "answer": w,
                })

            # (D) Active production card: Meaning / Hán-Việt → Hanzi (every other word -> ~157 cards)
            if wi % 2 == 1:
                d_words = pick_distractors(w, core_list, 3, rng)
                opts = [w] + d_words
                rng.shuffle(opts)
                opt_meta = {ow: {"py": (v_map.get(ow) or {}).get("pinyin", ""), "vi": short_vi((v_map.get(ow) or {}).get("meaning_vi", ""), 32)} for ow in opts}
                # Pure-ZH clue uses cloze or radical/char count (ZERO Vietnamese!)
                zh_cue = best_ex["zh"].replace(w, "________", 1) if (best_ex and w in best_ex["zh"]) else f"{len(w)} 个字 · 部首 {rad}"
                add_card("meaning", {
                    "hanzi": w,
                    "pinyin": py,
                    "tone_numbers": tones,
                    "han_viet": hv,
                    "meaning_vi": vi_full,
                    "pos": pos,
                    "cue_zh": zh_cue,
                    "example_zh": best_ex["zh"] if best_ex else "",
                    "example_vi": best_ex.get("vi", "") if best_ex else "",
                    "options": opts,
                    "opt_meta": opt_meta,
                    "answer": w,
                })

        # 2. Grammar Pattern Cue Cards (`grammar` — all 50 official 注释 & 比一比 points!)
        for g in u_obj.get("grammar") or []:
            qz = g.get("quiz") or {}
            if qz.get("q_zh") and qz.get("options"):
                ans_idx = int(qz.get("answer_idx", 0))
                opts = list(qz["options"])
                ans = opts[ans_idx] if 0 <= ans_idx < len(opts) else opts[0]
                add_card("grammar", {
                    "pattern": g["pattern"],
                    "pinyin": g.get("pinyin", ""),
                    "formula_vi": g.get("formula", ""),
                    "formula_zh": g.get("formula_zh", ""),
                    "prompt_zh": qz["q_zh"],
                    "full_zh": g.get("example_zh", ""),
                    "full_py": g.get("example_py", ""),
                    "full_vi": g.get("example_vi", ""),
                    "explain_vi": qz.get("explain_vi", "") or g.get("explanation_vi", ""),
                    "explain_zh": qz.get("explain_zh", "") or g.get("explanation_zh", ""),
                    "vi_trap": g.get("vi_trap", ""),
                    "options": opts,
                    "answer": ans,
                })

        # 3. Near-synonym 比一比 + Same-char 扩展 contrast cue cards (`compare` — 87 items!)
        cmp = tx.get("tb_compare") or {}
        pair = cmp.get("pair") or []
        for idx_c, it in enumerate(cmp.get("items") or []):
            valid = it.get("valid") or []
            exp_obj = (ex.get("cmp") or {}).get(f"{uno}-{idx_c}") or {}
            if pair and valid:
                add_card("compare", {
                    "kind": "biyi",
                    "label_vi": f"比一比 · {' vs '.join(pair)}",
                    "label_zh": f"比一比 · {' vs '.join(pair)}",
                    "prompt_zh": it["prompt"],
                    "options": pair,
                    "valid": valid,
                    "answer": valid[0],
                    "explain_vi": exp_obj.get("vi", ""),
                    "explain_zh": exp_obj.get("zh", ""),
                })
        ext = tx.get("tb_extension") or {}
        ext_words = ext.get("words") or []
        ext_gloss = ex.get("ext_gloss") or {}
        for it in ext.get("items") or []:
            ans = it.get("answer", "")
            if ext_words and ans:
                a_info = ext_gloss.get(ans) or {}
                opt_meta = {ow: ext_gloss.get(ow) or {} for ow in ext_words}
                add_card("compare", {
                    "kind": "ext",
                    "label_vi": f"Đồng tự “{ext.get('char', '')}”",
                    "label_zh": f"同字词 “{ext.get('char', '')}”",
                    "prompt_zh": it["prompt"],
                    "options": ext_words,
                    "opt_meta": opt_meta,
                    "valid": [ans],
                    "answer": ans,
                    "explain_vi": f"{ans} ({a_info.get('py', '')}) — {a_info.get('vi', '')}" if a_info.get("vi") else "",
                    "explain_zh": f"{ans}（{a_info.get('py', '')}）",
                })

        # Also add 5 real `练习 2` cloze cards per unit if any words didn't get a cloze yet? No, already 312+ cloze cards!
        # Lightly interleave order? Keep grouped nicely OR provide shuffle button in UI (UI defaults to smart mixed order!)
        decks[str(uno)] = {
            "unit_no": uno,
            "title_zh": u_meta.get("title_zh", ""),
            "title_vi": u_meta.get("title_vi", ""),
            "total": len(cards),
            "counts": {
                ct: sum(1 for c in cards if c["type"] == ct)
                for ct in ("vocab", "cloze", "audio", "meaning", "grammar", "compare")
            },
            "cards": cards,
        }

    out = {
        "total_cards": sum(d["total"] for d in decks.values()),
        "totals_by_type": totals_by_type,
        "decks": decks,
    }
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))

    kb = os.path.getsize(OUT_PATH) / 1024.0
    print(f"Saved {OUT_PATH} ({kb:.1f} KB): {out['total_cards']} total cue cards across 10 lessons!")
    print("  By type:", totals_by_type)
    for uno in range(1, 11):
        d = decks[str(uno)]
        print(f"  U{uno:02d}: {d['total']} cards -> {d['counts']}")


if __name__ == "__main__":
    build()
