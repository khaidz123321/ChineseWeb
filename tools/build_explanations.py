# -*- coding: utf-8 -*-
"""
Build `static/data/explanations.json` with detailed, sentence-specific RIGHT-vs-WRONG explanations for:
  1. `cmp`: 50/50 `比一比 · 做一做` items (handcrafted exact grammatical slot explanation per sentence!)
  2. `lx2`: 100/100 `练习 2` items (clean glosses for all 5 group options + collocation/context clue!)
  3. `ext`: 37/37 `扩展 · 同字词` items (clean glosses for all group options + context clue!)
  4. `kewen_qa`: 100/100 `课文` comprehension QA items (exact verbatim supporting sentence from the 课文!)
  5. `wbr`: 210/210 Workbook Reading (`二、阅读`) items (exact glosses for word bank + passage quote clue!)
"""
import json
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

BUNDLE_PATH = os.path.join(BASE_DIR, "dist", "static", "data", "bundle.json")
OUT_PATH = os.path.join(BASE_DIR, "static", "data", "explanations.json")

# 50/50 handcrafted sentence-specific explanations for 比一比 · 做一做 (VI + pure ZH)
CMP_ITEM_WHY = {
    # U1: 刚 vs 刚才
    "1-0": ("Cả hai đều đúng: đứng sau chủ ngữ 我 và trước động từ khẳng định 给.", "两者皆可：放在主语“我”后、肯定动词“给”前。"),
    "1-1": ("“刚才” chỉ vài phút trước; đi với 昨天 (hôm qua, theo cảm nhận là mới đến) chỉ dùng phó từ “刚”.", "“昨天”时间较长（主观觉得刚到），只能用副词“刚”，不能用“刚才”。"),
    "1-2": ("Chỗ trống đứng trước phủ định “不在” — phó từ “刚” KHÔNG đi với phủ định, phải dùng “刚才”.", "后面是否定词“不在”，副词“刚”不能修饰否定词，必须用“刚才”。"),
    "1-3": ("Chỗ trống đứng TRƯỚC chủ ngữ “我” — phó từ “刚” không đứng được đầu câu trước chủ ngữ, phải dùng “刚才”.", "放在主语“我”前面做时间状语，只有时间名词“刚才”可以。"),
    "1-4": ("Đã dọn tới được “一个星期” (một tuần, không phải vài phút trước) nên không dùng “刚才”, phải dùng “刚”.", "“一个星期”已非几分钟前，只能用表示主观时间短的副词“刚”。"),
    # U2: 差不多 vs 几乎
    "2-0": ("Cả hai đều đúng trước “人人都知道” để chỉ mức độ gần như toàn bộ.", "两者皆可：修饰“人人都知道”，表非常接近全部。"),
    "2-1": ("Chỗ trống đứng cuối câu làm VỊ NGỮ — “几乎” là phó từ không đứng cuối câu làm vị ngữ, phải dùng “差不多”.", "放在句尾作谓语，“几乎”是副词不能作谓语，必须用“差不多”。"),
    "2-2": ("“迟到了” là chuyện suýt nữa xảy ra (cảm giác sát ngưỡng may mà không xảy ra) → dùng “几乎” chuẩn tự nhiên.", "表示差一点就发生（还好没发生），用“几乎迟到了”最地道。"),
    "2-3": ("Đứng trực tiếp trước tính từ đơn âm “大” (không có 一样/了 phía sau) → chỉ “差不多” dùng được, “几乎” phải có 一样.", "直接修饰单音节形容词“大”（无“一样/了”），只能用“差不多”。"),
    "2-4": ("“忘了” là việc suýt nữa xảy ra nhờ bạn gọi điện nên tránh được → dùng “几乎” nhấn sắc thái suýt quên.", "表示“差点儿忘了”，强调几乎发生而幸未发生，用“几乎”。"),
    # U3: 另外 vs 另
    "3-0": ("Cả hai đều đúng trước “一个同学” (số lượng + danh từ, không có 的).", "两者皆可：直接接“一个同学”（数量+名词，无“的”）。"),
    "3-1": ("Chỗ trống làm liên từ đầu vế 2 (không có động từ đơn/số từ liền sau) → chỉ “另外” đứng độc lập làm liên từ được.", "单独作连词连接后一分句（“另外再……”），只有“另外”可单用。"),
    "3-2": ("Ngay sau chỗ trống có chữ “的” (“________的”) — “另” KHÔNG bao giờ đi với 的, bắt buộc dùng “另外”.", "后面紧跟“的”（……的），“另”不能加“的”，必须用“另外”。"),
    "3-3": ("Đứng độc lập đầu câu kèm dấu phẩy (“________，给我来杯绿茶”) chỉ có liên từ “另外”.", "句首独立成停顿做连词（“另外，”），只能用“另外”。"),
    "3-4": ("Cả hai đều đúng trước động từ “换” (đổi cái khác): “另外换一条” và “另换一条” đều chuẩn.", "两者皆可：修饰动词“换”，表示再换另一条。"),
    # U4: 原来 vs 本来
    "4-0": ("Cả hai đều đúng làm định ngữ trước “的计划” nghĩa là kế hoạch ban đầu.", "两者皆可：加“的”修饰“计划”，表示起初的计划。"),
    "4-1": ("Diễn tả vừa bất ngờ phát hiện sự thật “hóa ra là cậu à!” → chỉ “原来” mang nghĩa phát hiện mới, “本来” không có.", "表示突然发现以前不知道的情况（原来是你啊），只能用“原来”。"),
    "4-2": ("Cả hai đều đúng nghĩa “trước đây học chuyên ngành tiếng Trung, nay đã đổi nghề”.", "两者皆可：表示过去的情况与现在不同。"),
    "4-3": ("Nhấn dự định lẽ ra ban đầu (“lẽ ra thứ Ba đã về được, nhưng công ty giữ lại”) → dùng “本来”.", "表示按原计划或按道理应该如此，用“本来”。"),
    "4-4": ("Sau “才发现” (mới phát hiện ra sự thật hóa ra nhận nhầm người) → bắt buộc dùng “原来”.", "在“才发现”后引出新发现的真相，只能用“原来”。"),
    # U5: 尤其 vs 特别
    "5-0": ("Cả hai đều đúng khi nhấn mạnh trường hợp tiêu biểu trong tổng thể (“nhất là lúc làm toán”).", "两者皆可：在整体情况中进一步突出典型例子。"),
    "5-1": ("Đứng trước tính từ “高兴” chỉ mức độ “vô cùng vui” (không so sánh tổng thể) → dùng “特别”, không dùng “尤其”.", "直接修饰形容词“高兴”表示程度很高，只能用“特别”。"),
    "5-2": ("Làm vị ngữ tính từ nghĩa là “độc đáo, khác biệt” (“hương vị rất đặc biệt”) → chỉ “特别” là tính từ.", "作形容词表示“与众不同”，只能用“特别”。"),
    "5-3": ("Đứng trước tính từ “好看” chỉ mức độ “trông rất xinh” → dùng “特别” (không dùng “尤其”).", "直接修饰形容词“好看”表程度高，只能用“特别”。"),
    "5-4": ("Vế trước nói “mọi người nói chung”, vế sau thu hẹp nhấn mạnh “nhất là người trẻ” → dùng “尤其”.", "前句提出整体“人们”，后句突出其中“年轻人”，用“尤其”。"),
    # U6: 值得 vs 值
    "6-0": ("Cả hai đều đúng cuối câu hỏi “bạn nói xem có đáng không?”.", "两者皆可：问这样做“值不值得”。"),
    "6-1": ("Sau chỗ trống là cụm động từ “一看” (đáng để xem) → dùng “值得” (值 không đi với cụm động từ kiểu này).", "后面接动词短语“一看”，表“有意义去做”，必须用“值得”。"),
    "6-2": ("Sau chỗ trống là số tiền cụ thể “一千块” → chỉ “值” mới nối trực tiếp với giá tiền (值 + tiền).", "后面直接接价格“一千块”，只能用“值”。"),
    "6-3": ("Sau chỗ trống là “大家注意” (đáng để mọi người chú ý) → dùng “值得”.", "后面接动词短语“大家注意”，用“值得”。"),
    "6-4": ("Sau chỗ trống là hành động “花两千块钱” (bỏ ra 2.000 tệ mua áo len là không đáng) → dùng “值得”.", "后面接动词短语“花两千块钱”，表不划算去做，用“值得”。"),
    # U7: 估计 vs 可能
    "7-0": ("Cả hai đều đúng khi suy đoán “lúc này đi chắc/có lẽ không kịp nữa”.", "两者皆可：根据当前情况进行推测。"),
    "7-1": ("Chỗ trống đứng ngay sau chủ ngữ “我” và sau đó là mệnh đề “他们没机会” → “可能” không làm động từ của 我 (không nói *我可能他们...), phải dùng “估计”.", "结构为“我 + 动词 + 小句”，“可能”是能愿动词不能这样用，必须用“估计”。"),
    "7-2": ("Cả hai đều đúng để suy đoán nhẹ dựa trên tình huống “muộn thế này rồi”.", "两者皆可：根据“已经这么晚了”推测老师休息了。"),
    "7-3": ("Ngay sau “不” (“不________的事情”) → “估计” không dùng kiểu *不估计的事情, chỉ “可能” có “不可能”.", "用在“不”后修饰名词“事情”（不可能的事情），只能用“可能”。"),
    "7-4": ("Ngay sau phó từ mức độ “最” (“最________”) → “可能” làm được “最可能”, còn “估计” không đi với 最.", "受程度副词“最”修饰（最可能），只能用“可能”。"),
    # U8: 往往 vs 经常
    "8-0": ("Cả hai đều đúng khi nói về thói quen tiếp khách đã thành thông lệ.", "两者皆可：说的是已形成的常见规律。"),
    "8-1": ("Câu kể hành động đơn lẻ lặp lại của “ông nội tôi” (không phải quy luật chung có điều kiện) → dùng “经常”.", "陈述爷爷反复做的动作，并非一定条件下的规律，用“经常”。"),
    "8-2": ("Sau “以后咱们可以” nói về dự định/tương lai CHƯA xảy ra → “往往” chỉ tổng kết quá khứ, phải dùng “经常”.", "指“以后”主观打算反复去做，未发生的事只能用“经常”。"),
    "8-3": ("Nói về tần suất tăng ca cao của công việc này (không cần điều kiện cố định kèm theo) → dùng “经常”.", "说明动作出现频率高（无特定条件规律），用“经常”。"),
    "8-4": ("Cả hai đều đúng: tổng kết quy luật dưới điều kiện “平时工作紧张” của người trẻ 30 tuổi.", "两者皆可：总结“工作紧张”这一条件下常出现的规律。"),
    # U9: 通过 vs 经过
    "9-0": ("Cả hai đều đúng đầu câu trước “调查” (qua điều tra chúng tôi phát hiện).", "两者皆可：放句首表借助“调查”这一方式得出结论。"),
    "9-1": ("Chỉ phương tiện (“liên hệ qua số điện thoại ghi ở trên”) → nhấn công cụ/phương tiện dùng “通过”.", "强调把“上面的电话”作为联系方式手段，用“通过”。"),
    "9-2": ("Chỗ trống đứng sau “的” làm DANH TỪ (“diễn biến của sự việc”) → “通过” không làm danh từ này, phải dùng “经过”.", "作名词表示“事情的来龙去脉”，只能用“经过”。"),
    "9-3": ("Cả hai đều đúng trước “这段时间的学习” (qua quá trình học tập này).", "两者皆可：表示经过/通过一段时间的学习获得提高。"),
    "9-4": ("Cụm “________节食的方法来减肥” nhấn rõ cách thức/phương pháp → ưu tiên giới từ “通过”.", "强调以“节食的方法”为手段达到目的，用“通过”。"),
    # U10: 不过 vs 但是
    "10-0": ("Cả hai đều đúng đầu câu thứ hai diễn tả ý chuyển ngoặt nhẹ.", "两者皆可：放后句开头表示转折补充。"),
    "10-1": ("Chỗ trống đứng trước số từ “20岁” nghĩa là “chỉ mới 20 tuổi” → “但是” không có nghĩa “chỉ mới”, bắt buộc dùng “不过”.", "放在数字“20岁”前作副词表“仅仅”，只能用“不过”。"),
    "10-2": ("Cả hai đều đúng khi chuyển ý bổ sung “tuy vậy tiêu chuẩn này không hợp mọi người”.", "两者皆可：表示转折，补充说明并非适合所有人。"),
    "10-3": ("Ngữ cảnh nhân viên từ chối lịch sự rồi gợi ý giải pháp nhẹ nhàng (văn nói mềm mỏng) → “不过” tự nhiên hơn “但是”.", "委婉解释并提出建议，口语中用“不过”比“但是”更柔和。"),
    "10-4": ("Đứng trước “住两三天” nghĩa là “chỉ ở 2–3 ngày thôi” (phó từ nhấn số ít) → bắt buộc dùng “不过”.", "修饰“住两三天”表示“仅仅”，只能用“不过”。"),
}


def short_meaning(raw: str) -> str:
    if not raw:
        return ""
    parts = [p.strip() for p in re.split(r"[;；/]", str(raw)) if p.strip()]
    good = [p for p in parts if not re.search(r"^\s*(họ|tên)\b", p, re.I) and "[" not in p]
    picked = good[0] if good else (parts[0] if parts else "")
    picked = re.sub(r"\([^)]*\)", "", picked).strip()
    return picked[:48] if picked else ""


def extract_clue_from_text(ans_text: str, full_lines: list) -> dict:
    """Find the verbatim sentence in a dialogue/passage/reading text with highest overlap with ans_text."""
    ans_clean = set(re.findall(r"[\u4e00-\u9fff]", ans_text or ""))
    # Ignore super common function chars so matching locks onto content words
    stop = set("的了是在有和也不都就我你他她它这那人个到说去上下来着过吗呢吧啊很")
    ans_key = ans_clean - stop
    if not ans_key:
        ans_key = ans_clean
    best = None
    best_score = -1
    for ln in full_lines:
        zh = ln.get("zh") or ""
        if not zh:
            continue
        lc = set(re.findall(r"[\u4e00-\u9fff]", zh))
        ov = len(ans_key & lc)
        if ov > best_score:
            best_score = ov
            best = ln
    if best and best_score >= 2:
        return {"zh": best.get("zh", ""), "vi": best.get("vi", "")}
    return {}


def build():
    bundle = json.load(open(BUNDLE_PATH, encoding="utf-8"))
    dict_map = bundle.get("dict_map") or {}
    # Also map clean meanings from hsk4_vocab (priority!)
    v_map = {}
    for v in bundle.get("hsk4_vocab") or []:
        if v["hanzi"] not in v_map or v.get("is_core"):
            v_map[v["hanzi"]] = {"py": v.get("pinyin", ""), "vi": short_meaning(v.get("meaning_vi", ""))}

    def lookup(w: str):
        wc = re.sub(r"\s*\(.*?\)", "", str(w or "")).strip()
        if wc in v_map:
            return v_map[wc]
        if wc in dict_map:
            d = dict_map[wc]
            return {"py": d.get("p", ""), "vi": short_meaning(d.get("vi", ""))}
        return {"py": "", "vi": ""}

    # Extra manual glosses for single-char bank items whose raw dict entry might be noisy
    EXTRA_GLOSS = {
        "得 (děi)": {"py": "děi", "vi": "phải, cần phải (động từ năng nguyện)"},
        "百分之": {"py": "bǎifēnzhī", "vi": "phần trăm (đi trước con số)"},
        "轻": {"py": "qīng", "vi": "nhẹ, nhẹ nhàng"},
        "内": {"py": "nèi", "vi": "trong vòng, bên trong (三日内)"},
        "尝": {"py": "cháng", "vi": "nếm thử"},
        "满": {"py": "mǎn", "vi": "đủ, đạt mức (满400元)"},
        "各": {"py": "gè", "vi": "các, mọi (各方面)"},
        "指": {"py": "zhǐ", "vi": "chỉ, có nghĩa là (是指)"},
        "擦": {"py": "cā", "vi": "lau, chùi sạch"},
        "低": {"py": "dī", "vi": "thấp (高矮/高低)"},
        "困": {"py": "kùn", "vi": "buồn ngủ"},
        "拉": {"py": "lā", "vi": "kéo (拉近距离)"},
        "躺": {"py": "tǎng", "vi": "nằm"},
        "汗": {"py": "hàn", "vi": "mồ hôi (满头大汗)"},
        "取": {"py": "qǔ", "vi": "lấy (取行李)"},
        "台": {"py": "tái", "vi": "lượng từ máy móc (一台电脑)"},
        "留": {"py": "liú", "vi": "ở lại, giữ lại"},
        "陪": {"py": "péi", "vi": "đi cùng, bầu bạn"},
        "研究": {"py": "yánjiū", "vi": "nghiên cứu (研究生 = học viên cao học)"},
        "只要": {"py": "zhǐyào", "vi": "chỉ cần (đi với 就)"},
        "空儿": {"py": "kòngr", "vi": "thời gian rảnh (有空儿)"},
    }

    def lookup_bank(w: str):
        if w in EXTRA_GLOSS:
            return EXTRA_GLOSS[w]
        return lookup(w)

    out = {
        "cmp": {},
        "lx2_gloss": {},
        "ext_gloss": {},
        "kewen_qa": {},
        "wbr": {},
        "wbr_gloss": {},
    }

    # 1. cmp: 50 handcrafted explanations
    for k, (vi, zh) in CMP_ITEM_WHY.items():
        out["cmp"][k] = {"vi": vi, "zh": zh}

    # 2. lx2 / ext / kewen_qa / wbr across all 10 units
    for uno_str, u in sorted((bundle.get("units") or {}).items(), key=lambda kv: int(kv[0])):
        uno = int(uno_str)
        tx = u.get("texts") or {}

        # lx2 group glosses
        for gr in (tx.get("tb_lianxi2") or {}).get("groups") or []:
            for w in gr.get("words") or []:
                out["lx2_gloss"][w] = lookup_bank(w)

        # ext group glosses
        for w in (tx.get("tb_extension") or {}).get("words") or []:
            out["ext_gloss"][w] = lookup_bank(w)

        # kewen_qa supporting quotes (dialogues + passages order matches hsk4.js _buildUnitTextDrills!)
        all_txs = list(tx.get("dialogues") or []) + list(tx.get("passages") or [])
        for ti, t_item in enumerate(all_txs):
            lines = (t_item.get("turns") or []) + (t_item.get("sentences") or [])
            for qi, q in enumerate(t_item.get("questions") or []):
                ans_idx = q.get("answer_idx", 0)
                ans_zh = (q.get("options_zh") or [""])[ans_idx] if ans_idx < len(q.get("options_zh") or []) else ""
                clue = extract_clue_from_text(ans_zh, lines)
                out["kewen_qa"][f"{uno}-{ti}-{qi}"] = {
                    "ans_zh": ans_zh,
                    "ans_vi": (q.get("options_vi") or [""])[ans_idx] if ans_idx < len(q.get("options_vi") or []) else "",
                    "clue_zh": clue.get("zh", ""),
                    "clue_vi": clue.get("vi", ""),
                }

        # workbook_reading glosses & passage clues
        wbr = tx.get("workbook_reading") or {}
        for part_key in ("p1_sent", "p1_dial"):
            part = wbr.get(part_key) or {}
            opts = part.get("options") or {}
            for k, w in opts.items():
                out["wbr_gloss"][w] = lookup_bank(w)
            for it in part.get("items") or []:
                ans_k = it.get("answer", "")
                ans_w = opts.get(ans_k, "")
                info = lookup_bank(ans_w)
                out["wbr"][f"{uno}-{it['no']}"] = {
                    "type": "fill",
                    "ans_word": ans_w,
                    "py": info.get("py", ""),
                    "vi": info.get("vi", ""),
                }
        p2_items = wbr.get("p2_order") if isinstance(wbr.get("p2_order"), list) else (wbr.get("p2_order") or {}).get("items") or []
        for it in p2_items:
            sents = it.get("sentences") or {}
            order = list(it.get("answer") or "")
            seq_txt = " → ".join(f"{k}" for k in order)
            first_k = order[0] if order else ""
            out["wbr"][f"{uno}-{it['no']}"] = {
                "type": "order",
                "order": seq_txt,
                "first_zh": sents.get(first_k, "") if isinstance(sents, dict) else "",
            }
        p3_items = wbr.get("p3_mcq") if isinstance(wbr.get("p3_mcq"), list) else (wbr.get("p3_mcq") or {}).get("items") or []
        for it in p3_items:
            passage = it.get("passage") or ""
            p_lines = [{"zh": s.strip() + "。", "vi": ""} for s in re.split(r"[。！？；]", passage) if s.strip()]
            ans_k = it.get("answer", "")
            ans_idx = ord(ans_k) - 65 if ans_k else 0
            opts = it.get("options") or []
            ans_opt = opts[ans_idx] if 0 <= ans_idx < len(opts) else ""
            clue = extract_clue_from_text(ans_opt, p_lines)
            out["wbr"][f"{uno}-{it['no']}"] = {
                "type": "mcq",
                "clue_zh": clue.get("zh", ""),
            }

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))

    kb = os.path.getsize(OUT_PATH) / 1024.0
    print(f"Saved {OUT_PATH} ({kb:.1f} KB)")
    print(f"  cmp: {len(out['cmp'])}/50")
    print(f"  lx2_gloss: {len(out['lx2_gloss'])}, ext_gloss: {len(out['ext_gloss'])}")
    print(f"  kewen_qa: {len(out['kewen_qa'])}/100 (with verbatim clue: {sum(1 for x in out['kewen_qa'].values() if x['clue_zh'])})")
    print(f"  wbr: {len(out['wbr'])}/210 (fill: {sum(1 for x in out['wbr'].values() if x['type']=='fill')}, order: {sum(1 for x in out['wbr'].values() if x['type']=='order')}, mcq w/ clue: {sum(1 for x in out['wbr'].values() if x['type']=='mcq' and x['clue_zh'])})")
    print("  Sample kewen_qa 1-0-0:", out["kewen_qa"]["1-0-0"])
    print("  Sample cmp 1-2:", out["cmp"]["1-2"])


if __name__ == "__main__":
    build()
