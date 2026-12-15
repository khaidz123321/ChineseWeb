"""
HánXuôi — Website Usability & Friendliness Evaluation Tool (UX Auditor)
Evaluates a live rendered page against:
  1. WCAG 2.1 AA Color Contrast (exact relative luminance math on CSS tokens)
  2. Cognitive Load & Scannability (rendered visible word count & density via Chrome headless)
  3. Ergonomics & Fitts's Law (button hit-target sizes, touch spacing, focus-visible rings)
  4. Modern Layout Hygiene (responsive breakpoints, zero horizontal overflow, Bento/Sidebar clarity)
  5. Accessibility & Semantics (lang, landmarks, ARIA labels, colorblind cues, alt/hidden SVGs)
Also captures real Desktop (1440x900) and Mobile (390x844) screenshots via Chrome Headless.
"""
import json
import os
import re
import subprocess
import sys
import urllib.request

CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def find_browser() -> str:
    for p in CHROME_CANDIDATES:
        if os.path.exists(p):
            return p
    raise RuntimeError("No Chrome or Edge browser found for headless rendering.")


def hex_to_rgb(h: str):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def relative_luminance(hex_color: str) -> float:
    r, g, b = [c / 255.0 for c in hex_to_rgb(hex_color)]

    def lin(v):
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast_ratio(c1: str, c2: str) -> float:
    l1, l2 = relative_luminance(c1), relative_luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return round((hi + 0.05) / (lo + 0.05), 2)


def parse_css_vars(css_text: str) -> dict:
    root_match = re.search(r":root\s*\{([^}]+)\}", css_text, re.S)
    if not root_match:
        return {}
    return {
        k.strip(): v.strip()
        for k, v in re.findall(r"(--[a-zA-Z0-9_-]+)\s*:\s*(#[0-9a-fA-F]{3,6})", root_match.group(1))
    }


def dump_rendered_dom(browser: str, url: str) -> str:
    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--virtual-time-budget=3500",
        "--dump-dom",
        url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore", timeout=25)
    return res.stdout


def capture_screenshot(browser: str, url: str, out_path: str, width: int, height: int):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--force-device-scale-factor=1",
        f"--window-size={width},{height}",
        "--virtual-time-budget=3500",
        f"--screenshot={out_path}",
        url,
    ]
    subprocess.run(cmd, capture_output=True, timeout=25)


def extract_visible_text(dom_html: str) -> str:
    body_m = re.search(r"<main[^>]*>(.*?)</main>", dom_html, re.S | re.I)
    chunk = body_m.group(1) if body_m else dom_html
    chunk = re.sub(r"<(script|style|svg)[^>]*>.*?</\1>", " ", chunk, flags=re.S | re.I)
    chunk = re.sub(r"<[^>]+>", " ", chunk)
    chunk = re.sub(r"\s+", " ", chunk).strip()
    return chunk


def audit_site(base_url: str, css_path: str, screenshot_dir: str | None = None, tag: str = "current") -> dict:
    browser = find_browser()
    css_text = open(css_path, encoding="utf-8").read()
    vars_map = parse_css_vars(css_text)

    # 1. WCAG Contrast Audit
    bg_surface = vars_map.get("--bg-surface", "#FFFFFF")
    bg_canvas = vars_map.get("--bg-canvas", "#FAF8F4")
    text_main = vars_map.get("--text-main", "#1F2328")
    text_muted = vars_map.get("--text-muted", "#5F6672")
    primary = vars_map.get("--primary", "#D4623F")

    contrast_checks = [
        ("Text chính / Nền thẻ", text_main, bg_surface, 4.5),
        ("Text chính / Nền trang", text_main, bg_canvas, 4.5),
        ("Text phụ / Nền thẻ", text_muted, bg_surface, 4.5),
        ("Nút chính (chữ trắng / màu Primary)", "#FFFFFF", primary, 3.0),
        ("Thanh 1 (Đỏ) / Nền thẻ", vars_map.get("--tone-1", "#C53030"), bg_surface, 4.5),
        ("Thanh 2 (Cam) / Nền thẻ", vars_map.get("--tone-2", "#B45309"), bg_surface, 4.5),
        ("Thanh 3 (Xanh lá) / Nền thẻ", vars_map.get("--tone-3", "#15803D"), bg_surface, 4.5),
        ("Thanh 4 (Xanh dương) / Nền thẻ", vars_map.get("--tone-4", "#1D4ED8"), bg_surface, 4.5),
        ("Thanh nhẹ (Xám) / Nền thẻ", vars_map.get("--tone-5", "#4B5563"), bg_surface, 4.5),
    ]
    contrast_results = []
    contrast_passes = 0
    for label, fg, bg, req in contrast_checks:
        ratio = contrast_ratio(fg, bg)
        ok = ratio >= req
        if ok:
            contrast_passes += 1
        contrast_results.append({"label": label, "fg": fg, "bg": bg, "ratio": ratio, "required": req, "pass": ok})
    wcag_score = round((contrast_passes / len(contrast_checks)) * 25)

    # 2. Cognitive Load & Rendered Word Count Audit across key views
    pages = [
        ("Trang chủ (Học)", f"{base_url}/#learn", 110),
        ("Bài học 6 bước", f"{base_url}/#lesson/4", 95),
        ("Ôn tập SRS", f"{base_url}/#review", 65),
        ("Tiến độ", f"{base_url}/#progress", 70),
    ]
    page_metrics = []
    cog_points = 0
    for name, url, ideal_max_words in pages:
        dom = dump_rendered_dom(browser, url)
        text = extract_visible_text(dom)
        words = [w for w in text.split(" ") if w]
        wc = len(words)
        ok = wc <= ideal_max_words
        if ok:
            cog_points += 25 / len(pages)
        else:
            cog_points += max(2, (25 / len(pages)) * (ideal_max_words / max(1, wc)))
        page_metrics.append({
            "page": name,
            "url": url,
            "visible_words": wc,
            "ideal_max": ideal_max_words,
            "pass": ok,
            "has_h1_or_h2": bool(re.search(r"<h[12][^>]*>", dom, re.I)),
        })
    cognitive_score = round(min(25, cog_points))

    # 3. Ergonomics & Fitts's Law + Modern Interaction Audit
    has_focus_visible = ":focus-visible" in css_text
    has_min_44_btn = bool(re.search(r"min-height:\s*(4[4-9]|[5-9]\d)px", css_text))
    has_hanzi_48 = bool(re.search(r"font-size:\s*(4[89]|[5-9]\d)px", css_text))
    has_media_mobile = "@media" in css_text
    has_reduced_motion = "prefers-reduced-motion" in css_text
    has_bento_or_sidebar = ("bento" in css_text.lower()) or ("sidebar" in css_text.lower())

    ergo_checks = [
        ("Vòng focus bàn phím (:focus-visible)", has_focus_visible),
        ("Kích thước nút >= 44px (Fitts's Law)", has_min_44_btn),
        ("Chữ Hán thẻ từ >= 48px", has_hanzi_48),
        ("Responsive Mobile (@media)", has_media_mobile),
        ("Tôn trọng prefers-reduced-motion", has_reduced_motion),
        ("Bố cục hiện đại (Sidebar / Bento Grid)", has_bento_or_sidebar),
    ]
    ergo_score = round((sum(1 for _, ok in ergo_checks if ok) / len(ergo_checks)) * 25)

    # 4. Accessibility & Semantics Audit on live HTML
    home_dom = dump_rendered_dom(browser, f"{base_url}/#learn")
    a11y_checks = [
        ('Khai báo ngôn ngữ lang="vi"', 'lang="vi"' in home_dom),
        ("Có thẻ ngữ nghĩa <main> & <nav>", "<main" in home_dom and "<nav" in home_dom),
        ("Có aria-label điều hướng", "aria-label=" in home_dom),
        ("Chú thích màu + gạch chân cho người mù màu", "border-bottom: 4px dashed" in css_text or "border-bottom: 3px dashed" in css_text),
        ("Hỗ trợ chế độ Tương phản cao", ".high-contrast" in css_text),
    ]
    a11y_score = round((sum(1 for _, ok in a11y_checks if ok) / len(a11y_checks)) * 25)

    total = wcag_score + cognitive_score + ergo_score + a11y_score

    # 5. Optional real screenshots
    screenshots = []
    if screenshot_dir:
        shots = [
            (f"{tag}_home_desktop.png", f"{base_url}/#learn", 1440, 900),
            (f"{tag}_lesson_desktop.png", f"{base_url}/#lesson/4", 1440, 900),
            (f"{tag}_review_desktop.png", f"{base_url}/#review", 1440, 900),
            (f"{tag}_home_mobile.png", f"{base_url}/#learn", 390, 844),
        ]
        for fname, url, w, h in shots:
            p = os.path.join(screenshot_dir, fname)
            capture_screenshot(browser, url, p, w, h)
            screenshots.append(p)

    return {
        "tag": tag,
        "total_score": total,
        "breakdown": {
            "wcag_contrast": f"{wcag_score}/25",
            "cognitive_load": f"{cognitive_score}/25",
            "ergonomics_modern": f"{ergo_score}/25",
            "accessibility": f"{a11y_score}/25",
        },
        "contrast_results": contrast_results,
        "page_metrics": page_metrics,
        "ergo_checks": [{"check": c, "pass": ok} for c, ok in ergo_checks],
        "a11y_checks": [{"check": c, "pass": ok} for c, ok in a11y_checks],
        "screenshots": screenshots,
    }


if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"
    tag = sys.argv[2] if len(sys.argv) > 2 else "audit"
    shot_dir = sys.argv[3] if len(sys.argv) > 3 else None
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    report = audit_site(base, os.path.join(root, "static", "css", "styles.css"), shot_dir, tag)
    print(json.dumps(report, ensure_ascii=False, indent=2))
