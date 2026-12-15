"""
Fetch open-source Chinese character stroke-order SVG + median vectors from
`hanzi-writer-data` (Make Me a Hanzi / Arphic Public License) and bundle them
into `static/data/strokes.json` so both local app.py and GitHub Pages work
100% offline with zero runtime CDN latency.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import sys
import urllib.parse
import requests

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

import app as hanxuoi_app  # noqa: E402
from db import get_conn  # noqa: E402

OUT_PATH = os.path.join(BASE_DIR, "static", "data", "strokes.json")

# Core demo chars for the 7 Stroke-Order Rules (7 Quy tắc Bút thuận) + foundational HSK 4 chars
CORE_DEMO_CHARS = list(
    "十干丰人八入二三旦明阳打问同用国田目小水木"
    "爱简单朋友印象经理赚买贵医自己美光风雨幸福好学你我他"
)


def _fetch_one(ch: str) -> tuple[str, dict | None]:
    enc = urllib.parse.quote(ch)
    url = f"https://cdn.jsdelivr.net/npm/hanzi-writer-data@2.0/{enc}.json"
    for attempt in range(2):
        try:
            r = requests.get(url, timeout=12)
            if r.status_code == 200:
                d = r.json()
                if d.get("strokes") and d.get("medians"):
                    return ch, {
                        "s": d["strokes"],
                        "m": d["medians"],
                        "r": d.get("radStrokes") or [],
                    }
        except Exception:
            pass
    return ch, None


def collect_target_chars() -> list[str]:
    conn = get_conn()
    chars: list[str] = []
    seen: set[str] = set()
    try:
        for ch in CORE_DEMO_CHARS:
            if "\u4e00" <= ch <= "\u9fff" and ch not in seen:
                chars.append(ch)
                seen.add(ch)
        for u in range(0, 11):
            for row in hanxuoi_app._build_stroke_chars(conn, unit_no=u):
                ch = row["hanzi"]
                if ch and "\u4e00" <= ch <= "\u9fff" and ch not in seen:
                    chars.append(ch)
                    seen.add(ch)
        # Also top 40 most frequent single-char HSK 1-4 chars for general lookup
        for r in conn.execute(
            "SELECT hanzi FROM hsk_vocab WHERE length(hanzi) = 1 ORDER BY frequency ASC LIMIT 60"
        ).fetchall():
            ch = r["hanzi"]
            if ch not in seen:
                chars.append(ch)
                seen.add(ch)
    finally:
        conn.close()
    return chars


def main():
    existing = {}
    if os.path.exists(OUT_PATH):
        try:
            with open(OUT_PATH, encoding="utf-8") as f:
                existing = json.load(f)
        except Exception:
            existing = {}

    targets = collect_target_chars()
    missing = [ch for ch in targets if ch not in existing]
    print(f"Target chars: {len(targets)}, already cached: {len(existing)}, fetching: {len(missing)}")

    if missing:
        with ThreadPoolExecutor(max_workers=12) as pool:
            futs = [pool.submit(_fetch_one, ch) for ch in missing]
            for fut in as_completed(futs):
                ch, data = fut.result()
                if data:
                    existing[ch] = data

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(existing, f, ensure_ascii=False, separators=(",", ":"))

    kb = os.path.getsize(OUT_PATH) / 1024.0
    print(f"Saved {len(existing)} stroke-order chars -> {OUT_PATH} ({kb:.1f} KB)")
    assert len(existing) >= 100


if __name__ == "__main__":
    main()
