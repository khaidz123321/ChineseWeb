# -*- coding: utf-8 -*-
"""
Build concise, structured radical & character-by-character breakdowns for ALL 315 core words
(436 unique chars) of 《HSK标准教程 4上》 using verified Make Me a Hanzi data, `strokes.json`,
`complete-hsk.min.json`, `xue-dict.json`, and `hsk4_mnemonics.CORE_MNEMONICS`.

Output: static/data/char_breakdowns.json
  {
    "chars": { "<ch>": { ch, py, tone, vi, rad, rad_vi, rad_zh, strokes, layout_vi, layout_zh, comp, parts, ety_vi, ety_zh, tip_vi, tip_zh } },
    "words": { "<word>": { summary_vi, summary_zh, related: [ { hz, py, vi } ] } }
  }
"""
import json
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from hsk4_grammar_full import TEXTBOOK_CORE_VOCAB  # noqa: E402
from hsk4_mnemonics import CORE_MNEMONICS  # noqa: E402

MMAH_PATH = os.environ.get(
    "MMAH_DICT",
    r"C:\Users\DD\.gemini\antigravity\brain\13d557aa-925c-49a4-871f-3b9234a60dab\scratch\mmah_dict.txt",
)
STROKES_PATH = os.path.join(BASE_DIR, "static", "data", "strokes.json")
HSK_JSON = os.path.join(BASE_DIR, "data", "complete-hsk.min.json")
XUE_JSON = os.path.join(BASE_DIR, "data", "xue-dict.json")
OUT_PATH = os.path.join(BASE_DIR, "static", "data", "char_breakdowns.json")

# All 142 unique radicals across the 436 core chars (+ common component variants)
RADICAL_INFO = {
    "⺌": ("Tiểu (đầu)", "小字头"),
    "⺗": ("Tâm (dưới — biến thể 心, trái tim)", "心字底"),
    "⺮": ("Trúc (đầu — tre)", "竹字头"),
    "⺼": ("Nhục (biến thể 肉 — thịt, cơ thể)", "肉月旁"),
    "一": ("Nhất — số một, nét ngang", "一字"),
    "丨": ("Cổn — nét sổ", "竖"),
    "丬": ("Tường — giường, giá gỗ", "将字旁"),
    "丶": ("Chủ — dấu chấm", "点"),
    "丷": ("Bát (đầu)", "倒八"),
    "丿": ("Phiệt — nét phẩy", "撇"),
    "乚": ("Ất — móc cong", "竖弯钩"),
    "二": ("Nhị — số hai", "二字"),
    "亠": ("Đầu — nắp đậy", "京字头"),
    "人": ("Nhân — người", "人字头"),
    "亻": ("Nhân đứng — người", "单人旁"),
    "儿": ("Nhi — đôi chân, trẻ nhỏ", "儿字底"),
    "入": ("Nhập — đi vào", "入字"),
    "八": ("Bát — tách ra, số tám", "八字"),
    "冫": ("Băng — hai chấm băng lạnh", "两点水"),
    "凵": ("Khảm — hố, miệng mở lên", "凶字框"),
    "刀": ("Đao — con dao", "刀字"),
    "刂": ("Đao đứng — con dao", "立刀旁"),
    "力": ("Lực — sức mạnh", "力字旁"),
    "匸": ("Hệ — hộp che đậy", "三框儿"),
    "十": ("Thập — số mười", "十字"),
    "卜": ("Bốc — xem bói", "卜字"),
    "卩": ("Tiết — con dấu, khớp", "单耳刀"),
    "厂": ("Hán — vách đá, mái xưởng", "厂字旁"),
    "又": ("Hựu — bàn tay, lại nữa", "又字旁"),
    "口": ("Khẩu — miệng, cửa", "口字旁"),
    "囗": ("Vi — vòng bao quanh", "国字框"),
    "土": ("Thổ — đất", "提土旁"),
    "士": ("Sĩ — người học thức", "士字"),
    "夂": ("Truy — bước chân đi tới", "折文"),
    "夕": ("Tịch — buổi chiều tối", "夕字旁"),
    "大": ("Đại — to lớn, dang tay", "大字"),
    "女": ("Nữ — phụ nữ", "女字旁"),
    "子": ("Tử — đứa trẻ, hạt", "子字旁"),
    "宀": ("Miên — mái nhà", "宝盖头"),
    "寸": ("Thốn — bàn tay, tấc", "寸字旁"),
    "小": ("Tiểu — nhỏ bé", "小字"),
    "尢": ("Uông — chân khập khiễng", "尤字旁"),
    "尸": ("Thi — thân người, nhà", "尸字头"),
    "工": ("Công — công việc, thước thợ", "工字"),
    "巾": ("Cân — khăn vải", "巾字旁"),
    "干": ("Can — cái khiên, khô", "干字"),
    "幺": ("Yêu — sợi tơ nhỏ", "幺字"),
    "广": ("Nghiễm — mái hiên rộng", "广字旁"),
    "廴": ("Dẫn — bước dài", "建字旁"),
    "廾": ("Củng — hai tay nâng", "弄字底"),
    "弋": ("Dặc — mũi tên, cọc", "弋字"),
    "弓": ("Cung — cây cung", "弓字旁"),
    "彡": ("Sam — nét vẽ, tóc dài", "三撇"),
    "彳": ("Xích — bước chân nhỏ", "双人旁"),
    "心": ("Tâm — trái tim, cảm xúc", "心字底"),
    "忄": ("Tâm đứng — cảm xúc, tâm trí", "竖心旁"),
    "戈": ("Qua — cây giáo, vũ khí", "戈字旁"),
    "户": ("Hộ — cánh cửa, hộ gia đình", "户字头"),
    "手": ("Thủ — bàn tay", "手字"),
    "扌": ("Thủ (đề) — động tác bằng tay", "提手旁"),
    "支": ("Chi — cành cây, chống đỡ", "支字"),
    "攵": ("Phộc — tay cầm gậy đánh", "反文旁"),
    "斗": ("Đẩu — cái đấu đong", "斗字"),
    "斤": ("Cân — cái rìu, cân nặng", "斤字"),
    "方": ("Phương — hướng, vuông", "方字旁"),
    "无": ("Vô — không có", "无字"),
    "旡": ("Ký — nghẹn hơi", "旡字"),
    "日": ("Nhật — mặt trời, ngày", "日字旁"),
    "曰": ("Viết — nói rằng", "曰字"),
    "月": ("Nguyệt — mặt trăng, tháng", "月字旁"),
    "木": ("Mộc — cây, gỗ", "木字旁"),
    "欠": ("Khiếm — há miệng, thiếu", "欠字旁"),
    "止": ("Chỉ — bàn chân, dừng lại", "止字"),
    "母": ("Mẫu — người mẹ", "母字"),
    "比": ("Bỉ — so sánh", "比字"),
    "气": ("Khí — hơi thở, không khí", "气字头"),
    "水": ("Thủy — nước", "水字"),
    "氵": ("Thủy (3 chấm) — nước, chất lỏng", "三点水"),
    "火": ("Hỏa — lửa", "火字旁"),
    "灬": ("Hỏa (4 chấm) — lửa nóng", "四点底"),
    "爫": ("Trảo (đầu) — bàn tay nắm", "爪字头"),
    "牛": ("Ngưu — con trâu/bò", "牛字旁"),
    "王": ("Vương — ngọc, vua", "王字旁"),
    "甘": ("Cam — vị ngọt", "甘字"),
    "生": ("Sinh — mầm sống, nảy nở", "生字"),
    "用": ("Dụng — sử dụng", "用字"),
    "田": ("Điền — ruộng đất", "田字"),
    "白": ("Bạch — màu trắng, sáng", "白字"),
    "皮": ("Bì — lớp da", "皮字"),
    "目": ("Mục — con mắt, nhìn", "目字旁"),
    "矢": ("Thỉ — mũi tên", "矢字"),
    "石": ("Thạch — đá", "石字旁"),
    "礻": ("Thị — thần linh, phúc lễ", "示字旁"),
    "禸": ("Nhựu — dấu chân thú", "禸字"),
    "禾": ("Hòa — cây lúa, ngũ cốc", "禾木旁"),
    "穴": ("Huyệt — hang động", "穴宝盖"),
    "立": ("Lập — đứng thẳng", "立字旁"),
    "米": ("Mễ — hạt gạo", "米字旁"),
    "糸": ("Mịch — sợi tơ", "糸字底"),
    "纟": ("Mịch (rút gọn) — sợi chỉ, dệt", "绞丝旁"),
    "缶": ("Phẫu — vò gốm", "缶字"),
    "网": ("Võng — tấm lưới", "网字"),
    "羊": ("Dương — con dê, cừu", "羊字头"),
    "羽": ("Vũ — lông chim, cánh", "羽字"),
    "耂": ("Lão — người già", "老字头"),
    "而": ("Nhi — râu, mà còn", "而字"),
    "耳": ("Nhĩ — cái tai, nghe", "耳字旁"),
    "自": ("Tự — cái mũi, bản thân", "自字"),
    "至": ("Chí — đi đến nơi", "至字"),
    "色": ("Sắc — màu sắc, vẻ mặt", "色字"),
    "艹": ("Thảo — cỏ cây, hoa lá", "草字头"),
    "虫": ("Trùng — sâu bọ, côn trùng", "虫字旁"),
    "血": ("Huyết — máu", "血字"),
    "行": ("Hành — ngã tư đường, đi", "行字"),
    "衤": ("Y — áo quần, trang phục", "衣字旁"),
    "西": ("Tây — phương tây, che đậy", "西字头"),
    "覀": ("Tây (đầu) — che phủ", "西字头"),
    "见": ("Kiến — nhìn thấy", "见字"),
    "角": ("Giác — cái sừng, góc", "角字"),
    "讠": ("Ngôn — lời nói, ngôn ngữ", "言字旁"),
    "豕": ("Thỉ — con lợn", "豕字"),
    "贝": ("Bối — vỏ sò, tiền bạc", "贝字旁"),
    "走": ("Tẩu — đi, chạy", "走字"),
    "足": ("Túc — bàn chân, bước", "足字旁"),
    "身": ("Thân — thân thể", "身字"),
    "车": ("Xa — xe cộ", "车字旁"),
    "辛": ("Tân — cay, vất vả", "辛字"),
    "辶": ("Sước — bước đi, di chuyển", "走之底"),
    "酉": ("Dậu — bình rượu", "酉字旁"),
    "里": ("Lý — làng xóm, bên trong", "里字"),
    "金": ("Kim — kim loại, vàng", "金字"),
    "钅": ("Kim (rút gọn) — kim loại, tiền", "金字旁"),
    "门": ("Môn — cánh cửa", "门字框"),
    "阝": ("Phụ/Ấp — gò đất (trái) / vùng đất (phải)", "双耳旁"),
    "面": ("Diện — khuôn mặt, bề mặt", "面字"),
    "页": ("Hiệt — cái đầu, trang giấy", "页字旁"),
    "饣": ("Thực — thức ăn, ăn uống", "食字旁"),
    "首": ("Thủ — cái đầu, đứng đầu", "首字"),
    "马": ("Mã — con ngựa", "马字旁"),
    "麻": ("Ma — cây gai, tê", "麻字"),
    "黑": ("Hắc — màu đen", "黑字"),
    "齿": ("Xỉ — cái răng", "齿字"),
    # Extra common semantic parts (non-radical)
    "竹": ("trúc, cây tre", "竹"),
    "肉": ("thịt, cơ thể", "肉"),
    "言": ("lời nói", "言"),
    "食": ("ăn uống", "食"),
    "衣": ("áo quần", "衣"),
    "贝": ("tiền bạc", "贝"),
    "⺈": ("đao (đầu)", "刀头"),
    "龵": ("tay cầm", "手头"),
    "𠂊": ("đao nhỏ", "斜刀头"),
    "攵": ("cầm gậy gõ nhẹ", "反文旁"),
}

IDS_ARITY = {
    "⿰": 2, "⿱": 2, "⿲": 3, "⿳": 3, "⿴": 2, "⿵": 2,
    "⿶": 2, "⿷": 2, "⿸": 2, "⿹": 2, "⿺": 2, "⿻": 2,
}
IDS_LAYOUT = {
    "⿰": ("Trái–phải", "左右结构"),
    "⿱": ("Trên–dưới", "上下结构"),
    "⿲": ("Trái–giữa–phải", "左中右结构"),
    "⿳": ("Trên–giữa–dưới", "上中下结构"),
    "⿴": ("Bao kín", "全包围"),
    "⿵": ("Bao trên", "半包围"),
    "⿶": ("Bao dưới", "半包围"),
    "⿷": ("Bao trái", "半包围"),
    "⿸": ("Bao trên–trái", "半包围"),
    "⿹": ("Bao trên–phải", "半包围"),
    "⿺": ("Bao dưới–trái", "半包围"),
    "⿻": ("Chồng nét", "镶嵌结构"),
}

TONE_MAP = {
    "ā": 1, "ē": 1, "ī": 1, "ō": 1, "ū": 1, "ǖ": 1,
    "á": 2, "é": 2, "í": 2, "ó": 2, "ú": 2, "ǘ": 2,
    "ǎ": 3, "ě": 3, "ǐ": 3, "ǒ": 3, "ǔ": 3, "ǚ": 3,
    "à": 4, "è": 4, "ì": 4, "ò": 4, "ù": 4, "ǜ": 4,
}


def detect_tone(py: str) -> int:
    for ch in (py or "").lower():
        if ch in TONE_MAP:
            return TONE_MAP[ch]
    return 5


def parse_ids_top(ids_str: str):
    """Parse IDS string into (top_op, [top-level child substrings])."""
    if not ids_str or ids_str[0] not in IDS_ARITY:
        return None, []
    op = ids_str[0]
    need = IDS_ARITY[op]

    def read_node(s, idx):
        if idx >= len(s):
            return "", idx
        c = s[idx]
        if c in IDS_ARITY:
            k = IDS_ARITY[c]
            pos = idx + 1
            parts = [c]
            for _ in range(k):
                sub, pos = read_node(s, pos)
                parts.append(sub)
            return "".join(parts), pos
        return c, idx + 1

    children = []
    pos = 1
    for _ in range(need):
        node, pos = read_node(ids_str, pos)
        # Strip inner IDS operators so display reads cleanly (keep single char or clean combo)
        clean_node = "".join(c for c in node if c not in IDS_ARITY and c != "？")
        if clean_node:
            children.append(clean_node)
    return op, children


def short_vi(raw: str, max_len: int = 28) -> str:
    if not raw:
        return ""
    clauses = [c.strip() for c in re.split(r"[;；/]", str(raw)) if c.strip()]
    picked = ""
    for cl in clauses:
        # Skip noisy dictionary surname glosses like "họ [Mo4]" or "tên người"
        if re.search(r"^\s*(họ|tên)\b", cl, flags=re.IGNORECASE) or "[" in cl:
            continue
        cleaned = re.sub(r"\([^)]*\)", "", cl).strip()
        if cleaned:
            picked = cleaned
            break
    if not picked:
        return ""
    if re.match(r"^\s*(họ|tên)\b", picked, flags=re.IGNORECASE):
        return ""
    if len(picked) > max_len:
        picked = picked[:max_len].rsplit(" ", 1)[0] + "…"
    return picked


# Curated ultra-crisp overrides modeled directly on the user's `羡慕` example
CHAR_OVERRIDES = {
    "羡": {
        "rad": "八 / 羊",
        "rad_vi": "Dương (con dê/cừu) · sách cũ xếp bộ Bát (八)",
        "rad_zh": "羊字头（传统部首：八）",
        "tip_vi": "Con cừu (羊) thật đẹp khiến ai nhìn thấy cũng ao ước, thèm muốn có được.",
        "tip_zh": "羊 + 次：看见别人有美好的羊而心生向往羡慕。",
    },
    "慕": {
        "rad": "心 / ⺗",
        "rad_vi": "Tâm (⺗ — biến thể của 心, trái tim)",
        "rad_zh": "心字底（⺗）",
        "tip_vi": "Người mình ngưỡng mộ (莫 gợi âm) luôn được đặt sâu trong trái tim (⺗).",
        "tip_zh": "莫（声）+ ⺗（心，形）：打心底里仰慕、向往。",
    },
}


def build():
    mmah = {}
    with open(MMAH_PATH, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                obj = json.loads(line)
                mmah[obj["character"]] = obj

    with open(STROKES_PATH, encoding="utf-8") as f:
        strokes_db = json.load(f)

    with open(HSK_JSON, encoding="utf-8") as f:
        hsk_db = json.load(f)

    with open(XUE_JSON, encoding="utf-8") as f:
        xue_db = json.load(f)

    # Index Vietnamese & pinyin meanings for single chars and words (prefer non-surname rows!)
    xue_map = {}
    for x in xue_db:
        s = x.get("s")
        vi_raw = str(x.get("vi") or "").strip()
        if not s:
            continue
        is_surname = bool(re.match(r"^\s*(họ|tên)\b", vi_raw, flags=re.IGNORECASE))
        prev = xue_map.get(s)
        if not prev:
            xue_map[s] = x
        else:
            prev_vi = str(prev.get("vi") or "").strip()
            prev_sur = bool(re.match(r"^\s*(họ|tên)\b", prev_vi, flags=re.IGNORECASE))
            if (not prev_vi and vi_raw) or (prev_sur and vi_raw and not is_surname):
                xue_map[s] = x

    # Clean HSK 1–4 word pool for real "Từ liên quan"
    hsk_pool = []
    hsk_py = {}
    for item in hsk_db:
        hz = item.get("s") or ""
        if not hz or not (1 <= len(hz) <= 4):
            continue
        lvls = item.get("l") or []
        lvl_nums = [int(re.sub(r"\D", "", str(l))) for l in lvls if re.sub(r"\D", "", str(l))]
        min_lvl = min(lvl_nums) if lvl_nums else 9
        form0 = (item.get("f") or [{}])[0]
        py = (form0.get("i") or {}).get("y") or ""
        hsk_py[hz] = py
        if min_lvl <= 5 and len(hz) >= 2:
            x = xue_map.get(hz) or {}
            vi = short_vi(x.get("vi") or "", 26)
            if vi:
                hsk_pool.append((min_lvl, int(item.get("q") or 99999), hz, py, vi))
    hsk_pool.sort()

    # Pre-index char -> top related HSK words
    by_char = {}
    for min_lvl, freq, hz, py, vi in hsk_pool:
        for c in set(hz):
            if "\u4e00" <= c <= "\u9fff":
                lst = by_char.setdefault(c, [])
                if len(lst) < 12:
                    lst.append((hz, py, vi))

    # Secondary fallback index from xue-dict (119k real everyday words) for rarer core chars (e.g. 逛, 赚, 咳嗽, 躺, 糖)
    fallback_by_char = {}
    for hz, x in xue_map.items():
        if not (2 <= len(hz) <= 3):
            continue
        vi_s = short_vi(x.get("vi") or "", 26)
        if not vi_s:
            continue
        py_s = x.get("p") or hsk_py.get(hz) or ""
        if not py_s:
            continue
        for c in set(hz):
            if "\u4e00" <= c <= "\u9fff":
                lst = fallback_by_char.setdefault(c, [])
                if len(lst) < 8:
                    lst.append((hz, py_s, vi_s))

    core_words = []
    seen_w = set()
    for u in range(1, 11):
        for w in TEXTBOOK_CORE_VOCAB[u]:
            if w not in seen_w:
                core_words.append(w)
                seen_w.add(w)

    core_chars = sorted({c for w in core_words for c in w if "\u4e00" <= c <= "\u9fff"})

    # Helper: extract concise per-char clause from CORE_MNEMONICS if present
    def char_tip_from_word_mnemonic(ch: str):
        for w in core_words:
            if ch not in w:
                continue
            mn = CORE_MNEMONICS.get(w) or {}
            rads = mn.get("radicals") or ""
            for seg in rads.split("·"):
                seg = seg.strip()
                if seg.startswith(ch + " =") or seg.startswith(ch + "="):
                    return seg
        return ""

    chars_out = {}
    for ch in core_chars:
        m = mmah.get(ch) or {}
        py = ((m.get("pinyin") or [""])[0]) or hsk_py.get(ch) or (xue_map.get(ch) or {}).get("p") or ""
        tone = detect_tone(py)
        rad = m.get("radical") or ch
        rad_vi, rad_zh = RADICAL_INFO.get(rad, (rad, rad))
        st_count = len((strokes_db.get(ch) or {}).get("s") or [])
        ids_raw = m.get("decomposition") or ""
        op, top_parts = parse_ids_top(ids_raw)
        if op:
            layout_vi, layout_zh = IDS_LAYOUT.get(op, ("Tổ hợp", "合体字"))
            comp = " + ".join(top_parts) if top_parts else ch
        else:
            layout_vi, layout_zh = ("Đơn thể", "独体字")
            comp = ch
            top_parts = [ch]

        parts_detail = []
        ety = m.get("etymology") or {}
        sem_p = ety.get("semantic") or ""
        pho_p = ety.get("phonetic") or ""

        for p in top_parts:
            if p == ch and len(top_parts) == 1:
                parts_detail.append({
                    "p": p,
                    "vi": short_vi((xue_map.get(p) or {}).get("vi") or rad_vi, 24) or rad_vi,
                    "zh": "独体象形" if ety.get("type") == "pictographic" else "核心部件",
                })
                continue
            roles_vi = []
            roles_zh = []
            if p in RADICAL_INFO:
                roles_vi.append(RADICAL_INFO[p][0])
                roles_zh.append(RADICAL_INFO[p][1])
            elif len(p) == 1:
                p_vi = short_vi((xue_map.get(p) or {}).get("vi") or "", 22)
                if p_vi:
                    roles_vi.append(p_vi)
                p_py = ((mmah.get(p) or {}).get("pinyin") or [""])[0]
                if p_py:
                    roles_zh.append(f"音 {p_py}")
            if pho_p and (p == pho_p or pho_p in p):
                p_py = ((mmah.get(pho_p) or {}).get("pinyin") or [""])[0]
                roles_vi.append(f"gợi âm {p_py}" if p_py else "gợi âm")
                roles_zh.append("表音")
            if sem_p and (p == sem_p or sem_p in p):
                roles_vi.append("gợi nghĩa")
                roles_zh.append("表意")
            parts_detail.append({
                "p": p,
                "vi": " · ".join(dict.fromkeys(r for r in roles_vi if r)) or "bộ phận cấu tạo",
                "zh": " · ".join(dict.fromkeys(r for r in roles_zh if r)) or "构字部件",
            })

        ety_type = ety.get("type") or ""
        if ety_type == "pictophonetic" and (sem_p or pho_p):
            ety_vi = f"Hình thanh: {pho_p or '?'} gợi âm, {sem_p or '?'} gợi nghĩa"
            ety_zh = f"形声字：{pho_p or '?'} 表音，{sem_p or '?'} 表意"
        elif ety_type == "ideographic":
            ety_vi = "Hội ý: ghép ý các bộ phận"
            ety_zh = "会意字：部件会意"
        elif ety_type == "pictographic":
            ety_vi = "Tượng hình: mô phỏng hình vật"
            ety_zh = "象形字：摹写事物形状"
        else:
            ety_vi = ""
            ety_zh = ""

        ov = CHAR_OVERRIDES.get(ch) or {}
        if ov:
            rad = ov.get("rad", rad)
            rad_vi = ov.get("rad_vi", rad_vi)
            rad_zh = ov.get("rad_zh", rad_zh)

        ch_vi = short_vi((xue_map.get(ch) or {}).get("vi") or "", 26)
        tip_clause = char_tip_from_word_mnemonic(ch)
        if ov.get("tip_vi"):
            tip_vi = ov["tip_vi"]
            tip_zh = ov["tip_zh"]
        else:
            if ety_vi:
                tip_vi = f"{comp} ({layout_vi.lower()}) — {ety_vi.lower()}."
            elif tip_clause:
                tip_vi = tip_clause.replace(f"{ch} =", "").strip()
            else:
                tip_vi = f"Gồm {comp}, nhớ bộ thủ {rad} ({rad_vi.split('—')[0].strip()})."
            tip_zh = f"{layout_zh}：{comp}" + (f" · {ety_zh}" if ety_zh else "")

        chars_out[ch] = {
            "ch": ch,
            "py": py,
            "tone": tone,
            "vi": ch_vi,
            "rad": rad,
            "rad_vi": rad_vi,
            "rad_zh": rad_zh,
            "strokes": st_count,
            "layout_vi": layout_vi,
            "layout_zh": layout_zh,
            "comp": comp,
            "parts": parts_detail,
            "ety_vi": ety_vi,
            "ety_zh": ety_zh,
            "tip_vi": tip_vi,
            "tip_zh": tip_zh,
        }

    # Build word-level summary + real HSK related words for ALL 315 core words
    words_out = {}
    for w in core_words:
        mn = CORE_MNEMONICS.get(w) or {}
        rel = []
        seen_rel = {w}
        w_chars = [c for c in w if "\u4e00" <= c <= "\u9fff"]
        # Pull up to 2 related words per char (balanced across the chars in the word), max 4 total
        for c in w_chars:
            added = 0
            for hz, py, vi in by_char.get(c, []):
                if hz in seen_rel:
                    continue
                seen_rel.add(hz)
                rel.append({"hz": hz, "py": py, "vi": vi})
                added += 1
                if added >= 2 or len(rel) >= 4:
                    break
            if len(rel) >= 4:
                break
        # If still < 3, top up from remaining HSK candidates, then fallback xue-dict everyday words
        if len(rel) < 3:
            for c in w_chars:
                for hz, py, vi in by_char.get(c, []):
                    if hz not in seen_rel:
                        seen_rel.add(hz)
                        rel.append({"hz": hz, "py": py, "vi": vi})
                        if len(rel) >= 4:
                            break
                if len(rel) >= 4:
                    break
        if len(rel) < 3:
            for c in w_chars:
                for hz, py, vi in fallback_by_char.get(c, []):
                    if hz not in seen_rel:
                        seen_rel.add(hz)
                        rel.append({"hz": hz, "py": py, "vi": vi})
                        if len(rel) >= 4:
                            break
                if len(rel) >= 4:
                    break
        words_out[w] = {
            "summary_vi": mn.get("vi", ""),
            "summary_zh": mn.get("zh", ""),
            "related": rel[:4],
        }

    # Make 羡慕's related list include the exact classic trio when available
    if "羡慕" in words_out:
        xm_rel = []
        for hz, fallback_py, fallback_vi in [
            ("爱慕", "àimù", "ái mộ, yêu mến"),
            ("仰慕", "yǎngmù", "ngưỡng mộ, kính phục"),
            ("羡慕别人", "xiànmù biérén", "ngưỡng mộ người khác"),
            ("令人羡慕", "lìng rén xiànmù", "khiến người khác ngưỡng mộ"),
        ]:
            x = xue_map.get(hz) or {}
            xm_rel.append({"hz": hz, "py": hsk_py.get(hz) or fallback_py, "vi": short_vi(x.get("vi") or fallback_vi, 28) or fallback_vi})
        words_out["羡慕"]["related"] = xm_rel

    out = {"chars": chars_out, "words": words_out}
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))

    kb = os.path.getsize(OUT_PATH) / 1024.0
    print(f"Saved {OUT_PATH} ({kb:.1f} KB): {len(chars_out)} chars, {len(words_out)} core words.")

    # Strict pure-ZH check (check uniquely Vietnamese letters/marks, excluding Pinyin tones ó/à/ì/ù/è/é/á/í/ú)
    vi_re = re.compile(r"[ăâđêôơưĂÂĐÊÔƠƯảãạằắẳẵặầấẩẫậẻẽẹềếểễệỉĩịỏõọồốổỗộờớởỡợủũụừứửữựỳýỷỹỵ]")
    bad_zh = []
    for ch, d in chars_out.items():
        for k in ("rad_zh", "layout_zh", "ety_zh", "tip_zh"):
            if vi_re.search(d.get(k, "")):
                bad_zh.append((ch, k, d[k]))
    for w, d in words_out.items():
        if vi_re.search(d.get("summary_zh", "")):
            bad_zh.append((w, "summary_zh", d["summary_zh"]))
    assert not bad_zh, f"Vietnamese leaked into ZH fields: {bad_zh[:5]}"
    assert len(words_out) == 315, f"Expected 315 words, got {len(words_out)}"
    assert len(chars_out) == 436, f"Expected 436 chars, got {len(chars_out)}"
    print("Pure-ZH check: 0 leaks. Sample 羡慕:")
    print(json.dumps({"羡": chars_out["羡"], "慕": chars_out["慕"], "羡慕": words_out["羡慕"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    build()
