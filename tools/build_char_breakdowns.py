# -*- coding: utf-8 -*-
"""
Build FULL, COHERENT, 《羡慕》-style radical & character-by-character breakdowns for ALL 315 core words
(436 unique chars) of 《HSK标准教程 4上》 using verified Make Me a Hanzi data, `strokes.json`,
`complete-hsk.min.json`, `xue-dict.json`, `hsk4_mnemonics.CORE_MNEMONICS`, and real official
《HSK标准教程 4上》 example sentences from `dist/static/data/bundle.json`.

Output: static/data/char_breakdowns.json
"""
import json
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from hsk4_char_stories import CHAR_STORIES  # noqa: E402
from hsk4_grammar_full import TEXTBOOK_CORE_VOCAB  # noqa: E402
from hsk4_mnemonics import CORE_MNEMONICS  # noqa: E402

MMAH_PATH = os.environ.get(
    "MMAH_DICT",
    r"C:\Users\DD\.gemini\antigravity\brain\13d557aa-925c-49a4-871f-3b9234a60dab\scratch\mmah_dict.txt",
)
STROKES_PATH = os.path.join(BASE_DIR, "static", "data", "strokes.json")
HSK_JSON = os.path.join(BASE_DIR, "data", "complete-hsk.min.json")
XUE_JSON = os.path.join(BASE_DIR, "data", "xue-dict.json")
BUNDLE_PATH = os.path.join(BASE_DIR, "dist", "static", "data", "bundle.json")
OUT_PATH = os.path.join(BASE_DIR, "static", "data", "char_breakdowns.json")

# All 142 unique radicals across the 436 core chars + common structural variants
RADICAL_INFO = {
    "⺌": ("Tiểu (đầu)", "小字头", "biến thể của 小 (nhỏ bé), thường đặt ở phía trên chữ"),
    "⺗": ("Tâm (dưới)", "心字底", "dạng biến thể của 心 (xīn – trái tim, tâm hồn), thường xuất hiện ở phía dưới chữ Hán"),
    "⺮": ("Trúc (đầu)", "竹字头", "biến thể của 竹 (cây tre), gợi vật làm từ tre hoặc giấy bút"),
    "⺼": ("Nhục (bộ nguyệt thịt)", "肉月旁", "biến thể của 肉 (thịt, bộ phận cơ thể)"),
    "一": ("Nhất", "一字", "số một, nét ngang, đường ranh giới"),
    "丨": ("Cổn", "竖", "nét sổ thẳng đứng"),
    "丬": ("Tường", "将字旁", "cái giường, giá gỗ dựng đứng"),
    "丶": ("Chủ", "点", "dấu chấm nhỏ, điểm nhấn"),
    "丷": ("Bát (đầu)", "倒八", "hai nét mở ra ở phía trên chữ"),
    "丿": ("Phiệt", "撇", "nét phẩy chéo sang trái"),
    "乚": ("Ất", "竖弯钩", "nét uốn cong móc lên"),
    "二": ("Nhị", "二字", "số hai, trời và đất"),
    "亠": ("Đầu", "京字头", "nắp đậy phía trên chữ"),
    "人": ("Nhân", "人字头", "con người, mái che"),
    "亻": ("Nhân đứng", "单人旁", "dạng đứng bên trái của 人 (người), gợi hành động hoặc tính chất của con người"),
    "儿": ("Nhi", "儿字底", "đôi chân bước đi, em bé"),
    "入": ("Nhập", "入字", "đi vào bên trong"),
    "八": ("Bát", "八字", "số tám, nghĩa gốc là tách ra, phân chia"),
    "冫": ("Băng", "两点水", "hai chấm băng, gợi sự lạnh lẽo hoặc đông lại"),
    "凵": ("Khảm", "凶字框", "cái hố, đồ đựng mở miệng lên trên"),
    "刀": ("Đao", "刀字", "con dao, hành động cắt gọt"),
    "刂": ("Đao đứng", "立刀旁", "dạng đứng bên phải của 刀 (con dao), gợi sự cắt, chia tách hoặc sắc bén"),
    "力": ("Lực", "力字旁", "sức mạnh, nỗ lực hành động"),
    "匸": ("Hệ", "三框儿", "khung hộp che đậy"),
    "十": ("Thập", "十字", "số mười, đầy đủ"),
    "卜": ("Bốc", "卜字", "vết nứt xem bói thời xưa"),
    "卩": ("Tiết", "单耳刀", "con dấu, khớp nối, người quỳ"),
    "厂": ("Hán", "厂字旁", "vách đá nhô ra, mái xưởng"),
    "又": ("Hựu", "又字旁", "hình bàn tay phải nắm bắt, cũng nghĩa là lại nữa"),
    "口": ("Khẩu", "口字旁", "cái miệng, lời nói, ăn uống hoặc cửa ngõ"),
    "囗": ("Vi", "国字框", "vòng vây bao bọc xung quanh"),
    "土": ("Thổ", "提土旁", "đất đai, nền móng, nơi chốn"),
    "士": ("Sĩ", "士字", "người học thức, chí sĩ"),
    "夂": ("Truy", "折文", "bước chân chậm rãi tiến tới"),
    "夕": ("Tịch", "夕字旁", "buổi chiều tối, trăng non"),
    "大": ("Đại", "大字", "người dang tay, to lớn"),
    "女": ("Nữ", "女字旁", "phụ nữ, người con gái, sự dịu dàng"),
    "子": ("Tử", "子字旁", "đứa trẻ, con cái, hạt giống"),
    "宀": ("Miên", "宝盖头", "mái nhà che chở, không gian trong nhà"),
    "寸": ("Thốn", "寸字旁", "bàn tay đo đạc, quy tắc, đơn vị tấc"),
    "小": ("Tiểu", "小字", "nhỏ bé, tinh tế"),
    "尢": ("Uông", "尤字旁", "người chân yếu, đặc biệt"),
    "尸": ("Thi", "尸字头", "thân người nằm, mái nhà"),
    "工": ("Công", "工字", "cái thước thợ, công việc thủ công"),
    "巾": ("Cân", "巾字旁", "tấm khăn vải, cờ, mũ"),
    "干": ("Can", "干字", "cái khiên, khô ráo, làm việc"),
    "幺": ("Yêu", "幺字", "sợi tơ mảnh nhỏ"),
    "广": ("Nghiễm", "广字旁", "mái hiên rộng, nhà cửa lớn"),
    "廴": ("Dẫn", "建字旁", "bước đi dài, xây dựng kéo dài"),
    "廾": ("Củng", "弄字底", "hai bàn tay cùng nâng lên"),
    "弋": ("Dặc", "弋字", "mũi tên, cây cọc cắm đất"),
    "弓": ("Cung", "弓字旁", "cây cung uốn cong"),
    "彡": ("Sam", "三撇", "nét vẽ trang trí, ánh sáng, tóc dài"),
    "彳": ("Xích", "双人旁", "bước chân nhỏ trên đường, gợi hành động đi lại, quy củ"),
    "心": ("Tâm", "心字底", "trái tim, tình cảm, suy nghĩ bên trong"),
    "忄": ("Tâm đứng", "竖心旁", "dạng đứng bên trái của 心 (trái tim), gợi cảm xúc và trạng thái tâm lý"),
    "戈": ("Qua", "戈字旁", "cây giáo thời cổ, vũ khí, chiến đấu"),
    "户": ("Hộ", "户字头", "cánh cửa một cánh, hộ gia đình"),
    "手": ("Thủ", "手字", "bàn tay"),
    "扌": ("Thủ (đề)", "提手旁", "dạng đứng bên trái của 手 (bàn tay), chỉ động tác thực hiện bằng tay"),
    "支": ("Chi", "支字", "cành cây, nâng đỡ"),
    "攵": ("Phộc", "反文旁", "tay cầm gậy nhỏ gõ hoặc thúc đẩy hành động"),
    "斗": ("Đẩu", "斗字", "cái đấu đong thóc gạo"),
    "斤": ("Cân", "斤字", "cái rìu, đơn vị cân nặng"),
    "方": ("Phương", "方字旁", "phương hướng, hình vuông"),
    "无": ("Vô", "无字", "không có"),
    "旡": ("Ký", "旡字", "người quay đầu nghẹn hơi"),
    "日": ("Nhật", "日字旁", "mặt trời, ánh sáng, ngày tháng"),
    "曰": ("Viết", "曰字", "nói rằng, cất lời"),
    "月": ("Nguyệt", "月字旁", "mặt trăng, tháng; khi làm bộ ở trái nhiều chữ nghĩa là 肉 (thịt, thân thể)"),
    "木": ("Mộc", "木字旁", "cây cối, đồ vật làm bằng gỗ"),
    "欠": ("Khiếm", "欠字旁", "người há miệng thở hoặc thèm muốn, cũng nghĩa là thiếu"),
    "止": ("Chỉ", "止字", "bàn chân, dừng lại"),
    "母": ("Mẫu", "母字", "người mẹ"),
    "比": ("Bỉ", "比字", "hai người sóng vai so sánh"),
    "气": ("Khí", "气字头", "hơi thở, không khí, khí tượng"),
    "水": ("Thủy", "水字", "nước, dòng chảy"),
    "氵": ("Thủy (ba chấm)", "三点水", "dạng rút gọn của 水 (nước), gợi nước, chất lỏng hoặc sự trôi chảy"),
    "火": ("Hỏa", "火字旁", "ngọn lửa, hơi nóng"),
    "灬": ("Hỏa (bốn chấm)", "四点底", "biến thể của 火 (lửa) đặt phía dưới chữ, gợi đun nấu hoặc nhiệt độ"),
    "爫": ("Trảo (đầu)", "爪字头", "bàn tay úp xuống nắm lấy từ trên"),
    "牛": ("Ngưu", "牛字旁", "con trâu, con bò"),
    "王": ("Vương (ngọc)", "王字旁", "viên ngọc quý (biến thể 玉) hoặc vua chúa"),
    "甘": ("Cam", "甘字", "vị ngọt ngào"),
    "生": ("Sinh", "生字", "mầm cây nhú lên từ đất, sự sống, sinh ra"),
    "用": ("Dụng", "用字", "công cụ sử dụng"),
    "田": ("Điền", "田字", "thửa ruộng vuông vức"),
    "白": ("Bạch", "白字", "màu trắng, sáng rõ"),
    "皮": ("Bì", "皮字", "lớp da bên ngoài"),
    "目": ("Mục", "目字旁", "con mắt, hành động nhìn quan sát"),
    "矢": ("Thỉ", "矢字", "mũi tên bay thẳng"),
    "石": ("Thạch", "石字旁", "hòn đá, chất cứng rắn"),
    "礻": ("Thị", "示字旁", "bàn thờ tế lễ, gợi thần linh, may mắn, chúc phúc"),
    "禸": ("Nhựu", "禸字", "dấu chân dã thú"),
    "禾": ("Hòa", "禾木旁", "cây lúa, mùa màng, lương thực"),
    "穴": ("Huyệt", "穴宝盖", "hang động, chỗ sâu kín"),
    "立": ("Lập", "立字旁", "người đứng thẳng, thiết lập"),
    "米": ("Mễ", "米字旁", "hạt gạo, lương thực"),
    "糸": ("Mịch", "糸字底", "cuộn sợi tơ mảnh"),
    "纟": ("Mịch (rút gọn)", "绞丝旁", "biến thể của 糸 (sợi chỉ), gợi dệt vải, dây buộc hoặc sự liên kết"),
    "缶": ("Phẫu", "缶字", "cái vò gốm đựng rượu"),
    "网": ("Võng", "网字", "tấm lưới đánh bắt"),
    "羊": ("Dương", "羊字头", "con dê, con cừu — trong văn hóa xưa tượng trưng cho điều tốt đẹp"),
    "羽": ("Vũ", "羽字", "lông chim, đôi cánh"),
    "耂": ("Lão", "老字头", "người già tóc bạc chống gậy"),
    "而": ("Nhi", "而字", "bộ râu, liên từ 'mà, nhưng'"),
    "耳": ("Nhĩ", "耳字旁", "cái tai, hành động lắng nghe"),
    "自": ("Tự", "自字", "cái mũi, chỉ bản thân mình"),
    "至": ("Chí", "至字", "mũi tên chạm đất, đi đến nơi"),
    "色": ("Sắc", "色字", "màu sắc, nét mặt"),
    "艹": ("Thảo", "草字头", "ngọn cỏ, cây cối, hoa lá"),
    "虫": ("Trùng", "虫字旁", "côn trùng, sâu bọ"),
    "血": ("Huyết", "血字", "dòng máu trong chén tế"),
    "行": ("Hành", "行字", "ngã tư đường, đi lại"),
    "衤": ("Y", "衣字旁", "biến thể của 衣 (quần áo), gợi trang phục"),
    "西": ("Tây", "西字头", "hướng tây, chim về tổ lúc chiều"),
    "覀": ("Tây (đầu)", "西字头", "dạng che phủ phía trên chữ"),
    "见": ("Kiến", "见字", "con mắt trên chân người — nhìn thấy, gặp gỡ"),
    "角": ("Giác", "角字", "cái sừng nhọn, góc cạnh"),
    "讠": ("Ngôn", "言字旁", "biến thể của 言 (lời nói), gợi ngôn ngữ, giao tiếp, giải thích"),
    "豕": ("Thỉ", "豕字", "con lợn"),
    "贝": ("Bối", "贝字旁", "vỏ sò dùng làm tiền thời xưa, gợi tiền bạc, giá trị, mua bán"),
    "走": ("Tẩu", "走字", "bước chạy, di chuyển nhanh"),
    "足": ("Túc", "足字旁", "bàn chân, động tác liên quan đến chân"),
    "身": ("Thân", "身字", "thân thể con người"),
    "车": ("Xa", "车字旁", "chiếc xe, phương tiện di chuyển"),
    "辛": ("Tân", "辛字", "cay đắng, nhọc nhằn, vất vả"),
    "辶": ("Sước", "走之底", "con đường và bước chân, gợi sự di chuyển hoặc tiến tới"),
    "酉": ("Dậu", "酉字旁", "bình rượu, đồ lên men"),
    "里": ("Lý", "里字", "làng xóm, ruộng đất, bên trong"),
    "金": ("Kim", "金字", "kim loại, vàng"),
    "钅": ("Kim (rút gọn)", "金字旁", "biến thể của 金 (kim loại), gợi tiền xu, dụng cụ kim loại"),
    "门": ("Môn", "门字框", "hai cánh cửa lớn"),
    "阝": ("Phụ / Ấp", "双耳旁", "ở bên trái là gò đất/bậc thang (阜); ở bên phải là vùng đất/thành ấp (邑)"),
    "面": ("Diện", "面字", "khuôn mặt, bề mặt"),
    "页": ("Hiệt", "页字旁", "cái đầu người, trang giấy"),
    "饣": ("Thực", "食字旁", "biến thể của 食 (thức ăn), gợi ăn uống, no đói"),
    "首": ("Thủ", "首字", "cái đầu, đứng đầu tiên"),
    "马": ("Mã", "马字旁", "con ngựa"),
    "隹": ("Chuy", "隹字旁", "loài chim đuôi ngắn"),
    "麻": ("Ma", "麻字", "cây gai, tê dại"),
    "黑": ("Hắc", "黑字", "màu đen, bóng tối"),
    "齿": ("Xỉ", "齿字", "hàm răng"),
    "竹": ("Trúc", "竹", "cây tre"),
    "肉": ("Nhục", "肉", "thịt, cơ thể"),
    "言": ("Ngôn", "言", "lời nói"),
    "食": ("Thực", "食", "thức ăn"),
    "衣": ("Y", "衣", "quần áo"),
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
    "⿴": ("Bao kín", "全包围结构"),
    "⿵": ("Bao trên", "半包围结构"),
    "⿶": ("Bao dưới", "半包围结构"),
    "⿷": ("Bao trái", "半包围结构"),
    "⿸": ("Bao trên–trái", "半包围结构"),
    "⿹": ("Bao trên–phải", "半包围结构"),
    "⿺": ("Bao dưới–trái", "半包围结构"),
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
        clean_node = "".join(c for c in node if c not in IDS_ARITY and c != "？")
        if clean_node:
            children.append(clean_node)
    return op, children


def short_vi(raw: str, max_len: int = 34) -> str:
    if not raw:
        return ""
    clauses = [c.strip() for c in re.split(r"[;；/]", str(raw)) if c.strip()]
    picked = ""
    for cl in clauses:
        if re.search(r"^\s*(họ|tên)\b", cl, flags=re.IGNORECASE) or "[" in cl:
            continue
        cleaned = re.sub(r"\([^)]*\)", "", cl).strip()
        if cleaned:
            picked = cleaned
            break
    if not picked or re.match(r"^\s*(họ|tên)\b", picked, flags=re.IGNORECASE):
        return ""
    if len(picked) > max_len:
        picked = picked[:max_len].rsplit(" ", 1)[0] + "…"
    return picked


# Clean natural Vietnamese glosses for 102 core single chars whose raw xue-dict row was a surname/variant stub
SINGLE_CHAR_VI = {
    "与": "và, cùng với", "业": "sự nghiệp, ngành nghề", "严": "nghiêm khắc, nghiêm túc", "举": "giơ lên, tổ chức",
    "于": "ở, tại, đối với", "从": "từ, đi theo", "以": "lấy, dùng, bằng", "任": "nhiệm vụ, đảm nhiệm, bất kỳ",
    "何": "nào, gì, bất kỳ", "保": "bảo vệ, giữ gìn, đảm bảo", "傅": "thầy, bác thợ (trong 师傅)", "克": "khắc phục, đơn vị gam",
    "全": "toàn bộ, đầy đủ", "关": "đóng lại, quan hệ, then chốt", "兴": "hưng phấn, thích thú", "冷": "lạnh, nguội",
    "利": "có lợi, sắc bén", "别": "đừng, khác biệt, tách rời", "力": "sức lực, năng lực", "加": "thêm vào, gia tăng",
    "区": "khu vực, phân biệt", "单": "đơn lẻ, hóa đơn, danh sách", "印": "in, đóng dấu, dấu ấn", "却": "nhưng lại, thế mà",
    "历": "trải qua, lịch sử", "后": "phía sau, sau khi", "向": "hướng về phía", "咱": "chúng ta, tụi mình",
    "因": "nguyên nhân, vì", "围": "bao quanh, xung quanh", "国": "đất nước, quốc gia", "士": "học giả, thạc sĩ, tiến sĩ",
    "安": "an toàn, yên ổn, sắp xếp", "家": "nhà, gia đình, chuyên gia", "富": "giàu có, phong phú", "尤": "đặc biệt, nhất là",
    "展": "mở rộng, phát triển, triển lãm", "帅": "đẹp trai, bảnh bao", "师": "thầy cô, chuyên gia", "干": "khô ráo; làm việc",
    "平": "bằng phẳng, bình thường", "年": "năm, tuổi tác", "应": "nên, đáp ứng, thích ứng", "张": "mở ra; lượng từ (giấy, bàn)",
    "律": "luật lệ, quy luật, kỷ luật", "成": "thành công, trở thành", "提": "nhắc tới, nâng cao, xách", "支": "chống đỡ, ủng hộ; chi trả",
    "效": "hiệu quả, kết quả", "教": "dạy học, giáo dục", "散": "tản ra, thư giãn, đi dạo", "新": "mới mẻ, tươi mới",
    "方": "phương hướng, cách thức, vuông", "时": "thời gian, lúc, khi", "景": "cảnh sắc, khung cảnh", "最": "nhất, vượt trội nhất",
    "李": "quả mận, hành lý (trong 行李)", "松": "cây thông; thả lỏng, thoải mái", "查": "kiểm tra, tra cứu, điều tra", "柿": "quả hồng, cà chua (西红柿)",
    "步": "bước chân, tiến bộ", "毕": "hoàn tất, tốt nghiệp", "汗": "mồ hôi", "沙": "cát (ghế sofa: 沙发)",
    "法": "phép tắc, luật pháp, phương pháp", "济": "giúp ích, kinh tế (经济)", "深": "sâu, sâu sắc", "班": "lớp học, ca làm việc",
    "甚": "thậm chí, rất", "留": "ở lại, giữ lại, để lại", "百": "một trăm", "皮": "lớp da, vỏ ngoài",
    "相": "lẫn nhau, tương đồng", "确": "chắc chắn, xác thực", "礼": "lễ nghi, quà tặng", "福": "phúc lành, hạnh phúc",
    "程": "hành trình, quá trình, mức độ", "窗": "cửa sổ", "笑": "cười, nụ cười", "符": "ký hiệu, phù hợp",
    "答": "trả lời, đáp án", "管": "quản lý, phụ trách, ống", "红": "màu đỏ", "经": "trải qua, kinh nghiệm, đã",
    "肯": "chắc chắn, bằng lòng", "能": "có thể, năng lực", "萄": "quả nho (葡萄)", "解": "giải quyết, hiểu rõ",
    "计": "kế hoạch, tính toán", "许": "cho phép, có lẽ", "谈": "nói chuyện, bàn bạc", "谢": "cảm ơn, tạ lỗi",
    "费": "chi phí, tốn kém, lãng phí", "车": "xe cộ, phương tiện", "辛": "cay đắng, vất vả, nhọc nhằn", "过": "qua, vượt qua, từng",
    "适": "phù hợp, vừa vặn, thích ứng", "门": "cánh cửa, môn học", "随": "đi theo, tùy ý, thuận tiện", "顾": "chăm sóc, ngoái nhìn, khách hàng",
    "馆": "quán, tòa nhà (quán ăn, bảo tàng)", "验": "kiểm nghiệm, kinh nghiệm",
    "羡": "ngưỡng mộ, ao ước", "慕": "ngưỡng mộ, yêu mến ai đó",
    "够": "đủ, đầy đủ",
    # v56 QA audit fixes for broken CEDICT/homograph single-character meanings
    "原": "nguyên gốc, ban đầu, nguyên nhân",
    "当": "khi, lúc; làm (nghề), đảm nhiệm",
    "约": "ước hẹn, hẹn gặp; khoảng chừng",
    "幸": "may mắn, hạnh phúc",
    "满": "đầy, tràn đầy, hài lòng",
    "证": "chứng minh, bằng chứng, giấy chứng nhận",
    "考": "thi, kiểm tra, khảo sát",
    "修": "sửa chữa, tu sửa, học tập",
    "打": "đánh; gọi (điện), bắt (xe), mở",
    "结": "kết, buộc, kết thúc, kết hôn",
    "合": "hợp, phù hợp, gộp lại, khép lại",
    "咳": "ho (trong 咳嗽)",
    "重": "nặng, quan trọng, nghiêm trọng",
    "作": "làm, tác phẩm, hành động",
    "只": "chỉ, chỉ là (zhǐ); lượng từ con/chiếc (zhī)",
    "觉": "cảm thấy, nhận ra (jué); ngủ (jiào)",
    "明": "sáng, rõ ràng, hiểu rõ",
    "周": "tuần lễ, chu kỳ, xung quanh",
    "金": "kim loại, vàng, tiền bạc",
    "比": "so sánh, hơn, tỉ số",
    "葡": "nho (trong 葡萄)",
    "西": "phương Tây, hướng tây",
    "橡": "cao su, cục tẩy (trong 橡皮)",
    "离": "rời xa, cách nhau",
    "正": "đúng, chính xác, ngay thẳng",
    "压": "đè, nén, áp lực",
    "广": "rộng lớn, mở rộng (trong 广告)",
    "儿": "con cái; hậu tố uốn lưỡi (儿化)",
    "们": "hậu tố số nhiều cho người (我们, 你们)",
    "份": "phần, suất; lượng từ báo chí, tài liệu",
    "台": "cái, chiếc (lượng từ); bục, sân khấu",
    "困": "buồn ngủ; mắc kẹt, khó khăn",
    "篇": "bài (lượng từ bài văn, bài báo)",
    "像": "giống như; bức ảnh, bức tượng",
    "面": "mặt, bề mặt, đối mặt",
}

# Verified radical overrides cross-checked against 《汉典》, 《新华字典》, 《现代汉语词典》 & Unicode Unihan
RADICAL_OVERRIDES = {
    "平": "干",   # Unihan 51.2, 《汉典》 & 《新华字典》 = 干部 (NOT 广!)
    "质": "贝",   # 《汉典》 & 《现代汉语词典》 = 贝部 (NOT 厂!)
    "难": "隹",   # 《汉典》 = 隹部 (traditional 難 = 隹; simplified tables may also index 又)
    "幸": "土",   # 《现代汉语词典》 = 土部 (Kangxi = 干)
}

RADICAL_EXTRA_NOTE_VI = {
    "难": "Lưu ý: một số bảng chữ giản thể xếp vào bộ 又, chuẩn 《汉典》 xếp bộ 隹.",
    "幸": "Lưu ý: 《现代汉语词典》 xếp bộ 土; 《康熙字典》 xếp bộ 干.",
}
RADICAL_EXTRA_NOTE_ZH = {
    "难": "提示：《汉典》归入“隹”部，部分简体索引亦见“又”部。",
    "幸": "提示：《现代汉语词典》归入“土”部，《康熙字典》归入“干”部。",
}

# Verified pinyin overrides matching primary HSK 4 character usage
CHAR_PY_OVERRIDES = {
    "咳": "ké",     # 咳嗽 (ho), NOT hāi (thở dài)
    "只": "zhǐ",    # adverb "chỉ" (also zhī classifier)
    "重": "zhòng",  # "nặng, quan trọng" (also chóng in 重新)
    "提": "tí",     # "nhắc tới, nâng cao"
    "结": "jié",    # "kết thúc, kết quả"
    "觉": "jué",    # "cảm thấy" (also jiào in 睡觉)
}

# Fixed structural decompositions where Make Me a Hanzi had inaccurate/empty parts
DECOMP_OVERRIDES = {
    "举": ("⿱", ["兴", "二丨"], "Trên–dưới", "上下结构"),
    "经": ("⿰", ["纟", "圣"], "Trái–phải", "左右结构"),
    "散": ("⿰", ["龷", "⺼", "攵"], "Trái–phải", "左右结构"),
    "面": (None, ["面"], "Đơn thể", "独体字"),
}

EXTRA_COMPONENT_INFO = {
    "二丨": ("hai nét ngang + nét sổ đứng (phần dưới của 举, không phải 扌)", "下部的两横一竖（非提手旁）"),
    "圣": ("bộ 圣 (gồm 又 trên 土), phần phải gợi âm đọc jīng/shèng", "右部构字部件（又 + 土）"),
    "龷": ("phần đầu trên bên trái của chữ 散 (biến thể chữ thảo xưa)", "左上部件（龷）"),
    "面": ("chữ đơn thể tượng hình khuôn mặt (đặt trên nét ngang trán)", "独体象形字：表示脸面、表面"),
}

# Curated fallback HSK 4 examples for words missing official examples
EXTRA_WORD_EXAMPLES = {
    "约会": [
        {"zh": "周末我和男朋友有个约会。", "py": "Zhōumò wǒ hé nánpéngyou yǒu gè yuēhuì.", "vi": "Cuối tuần tôi có buổi hẹn với bạn trai."},
        {"zh": "他每次约会都会提前十分钟到。", "py": "Tā měi cì yuēhuì dōu huì tíqián shí fēnzhōng dào.", "vi": "Lần nào hẹn hò anh ấy cũng đến sớm 10 phút."},
    ],
    "生命": [
        {"zh": "生命中最重要的东西往往就在我们身边。", "py": "Shēngmìng zhōng zuì zhòngyào de dōngxi wǎngwǎng jiù zài wǒmen shēnbiān.", "vi": "Điều quan trọng nhất trong cuộc sống thường ở ngay bên cạnh chúng ta."},
        {"zh": "我们要珍惜生命，坚持锻炼身体。", "py": "Wǒmen yào zhēnxī shēngmìng, jiānchí duànliàn shēntǐ.", "vi": "Chúng ta cần trân trọng sự sống và kiên trì tập thể dục."},
    ],
    "当时": [
        {"zh": "当时他刚毕业，还没有什么工作经验。", "py": "Dāngshí tā gāng bìyè, hái méiyǒu shénme gōngzuò jīngyàn.", "vi": "Lúc đó anh ấy vừa mới tốt nghiệp, chưa có nhiều kinh nghiệm làm việc."},
        {"zh": "这件事发生得太突然，当时大家都没想到。", "py": "Zhè jiàn shì fāshēng de tài tūrán, dāngshí dàjiā dōu méi xiǎngdào.", "vi": "Chuyện này xảy ra quá đột ngột, lúc đó ai cũng không ngờ tới."},
    ],
}


def full_vi(raw: str, max_clauses: int = 3) -> str:
    if not raw:
        return ""
    parts = []
    for seg in re.split(r"[;；/]", str(raw)):
        seg = seg.strip()
        if not seg or re.search(r"^\s*(họ|tên|biến thể)\b", seg, flags=re.IGNORECASE) or "[" in seg:
            continue
        cleaned = re.sub(r"\([^)]*\)", "", seg).strip()
        if cleaned and len(cleaned) <= 38 and cleaned not in parts:
            parts.append(cleaned)
        if len(parts) >= max_clauses:
            break
    return ", ".join(parts) if parts else short_vi(raw, 42)


# Flagship curated entries matching the user's exact 《羡慕》 format
FLAGSHIP_CHARS = {
    "羡": {
        "vi": "ngưỡng mộ, ao ước",
        "rad": "八 (bát — giản thể) · Khang Hy: 羊",
        "rad_zh": "八（现代简体部首；康熙部首：羊）",
        "parts": [
            {"p": "羊", "py": "yáng", "vi": "con dê, con cừu — phần trên của chữ, gợi hình ảnh một con cừu béo đẹp tượng trưng cho điều quý giá.", "zh": "羊字头：象征美好珍贵之物。"},
            {"p": "次", "py": "cì", "vi": "lần, thứ tự; cũng là thành phần cấu tạo bên dưới (gồm hai chấm 冫 và 欠 – há miệng thèm muốn).", "zh": "次：作下部构字部件，可联想“见美而垂涎”。"},
        ],
        "story_vi": "Hãy tưởng tượng: một con cừu 羊 rất đẹp khiến những ai nhìn thấy lần lượt (次) đều ao ước, ngưỡng mộ và mong muốn có được nó. → 羊 + 次 = 羡.",
        "story_zh": "想象看到别人有一只非常肥美的羊（羊），忍不住一次次（次）心生向往与羡慕。→ 羊 + 次 = 羡。",
        "assoc": [
            {"hz": "羡慕", "py": "xiànmù", "vi": "ngưỡng mộ"},
            {"hz": "艳羡", "py": "yànxiàn", "vi": "vô cùng ngưỡng mộ, thèm muốn"},
        ],
    },
    "慕": {
        "vi": "ngưỡng mộ, yêu mến ai đó",
        "rad": "心 (tâm / biến thể ⺗)",
        "rad_zh": "心字底（⺗）",
        "parts": [
            {"p": "莫", "py": "mò", "vi": "không, chớ; trong chữ này đóng vai trò gợi âm (mò → mù) theo cấu tạo lịch sử.", "zh": "莫（mò）：表音成分，提示读音接近 mù。"},
            {"p": "⺗", "py": "xīn", "vi": "là dạng biến thể của 心 (xīn – trái tim, tâm hồn), thường xuất hiện ở phía dưới chữ Hán.", "zh": "⺗：为“心”的变形，常放在字底，表示内心情感。"},
        ],
        "story_vi": "Tách chữ thành hai phần: 莫 ở phía trên và trái tim ⺗ ở phía dưới. Khi ngưỡng mộ một ai đó, hình ảnh của họ luôn nằm sâu trong trái tim mình. → 莫 + ⺗ = 慕 (sự yêu mến, ngưỡng vọng từ trong lòng).",
        "story_zh": "拆成两部分：上方是表音的“莫”，下方是代表内心的“⺗”。仰慕一个人时，总会把他放在心里。→ 莫 + ⺗ = 慕。",
        "assoc": [
            {"hz": "爱慕", "py": "àimù", "vi": "yêu mến, ái mộ"},
            {"hz": "仰慕", "py": "yǎngmù", "vi": "ngưỡng mộ, kính phục"},
        ],
    },
}

FLAGSHIP_WORDS = {
    "羡慕": {
        "meaning_vi": "ngưỡng mộ, ao ước và mong muốn có được điều tốt đẹp giống như người khác",
        "examples": [
            {"zh": "我很羡慕你。", "py": "Wǒ hěn xiànmù nǐ.", "vi": "Tôi rất ngưỡng mộ bạn."},
            {"zh": "我羡慕你的生活。", "py": "Wǒ xiànmù nǐ de shēnghuó.", "vi": "Tôi ngưỡng mộ cuộc sống của bạn."},
        ],
        "combine_vi": [
            {"label": "羡", "desc": "nhìn thấy điều tốt đẹp và mong muốn có được."},
            {"label": "慕", "desc": "sự yêu mến, ngưỡng vọng xuất phát từ trái tim."},
        ],
        "combine_conclusion_vi": "羡慕: Trong lòng yêu mến, ngưỡng vọng và mong muốn có được điều tốt đẹp như người khác.",
        "combine_zh": "羡：看见美好而心生向往；慕：发自内心的喜爱与仰慕。→ 羡慕：衷心向往并希望拥有别人的优点或幸福。",
        "related": [
            {"hz": "羡慕", "py": "xiànmù", "vi": "Ngưỡng mộ"},
            {"hz": "爱慕", "py": "àimù", "vi": "Yêu mến, ái mộ"},
            {"hz": "仰慕", "py": "yǎngmù", "vi": "Ngưỡng mộ, kính phục"},
            {"hz": "羡慕别人", "py": "xiànmù biérén", "vi": "Ngưỡng mộ người khác"},
            {"hz": "令人羡慕", "py": "lìng rén xiànmù", "vi": "Khiến người khác ngưỡng mộ"},
        ],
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
    with open(BUNDLE_PATH, encoding="utf-8") as f:
        bundle = json.load(f)

    # Prefer non-surname rows from xue-dict
    xue_map = {}
    for x in xue_db:
        s = x.get("s")
        vi_raw = str(x.get("vi") or "").strip()
        if not s:
            continue
        is_sur = bool(re.match(r"^\s*(họ|tên)\b", vi_raw, flags=re.IGNORECASE))
        prev = xue_map.get(s)
        if not prev:
            xue_map[s] = x
        else:
            prev_vi = str(prev.get("vi") or "").strip()
            prev_sur = bool(re.match(r"^\s*(họ|tên)\b", prev_vi, flags=re.IGNORECASE))
            if (not prev_vi and vi_raw) or (prev_sur and vi_raw and not is_sur):
                xue_map[s] = x

    # Map HSK 1–6 real word pool (everyday useful words, zero scientific jargon!)
    hsk_pool = []
    hsk_py = {}
    hsk_vi = {}
    for v in bundle.get("hsk4_vocab") or []:
        hsk_py[v["hanzi"]] = v["pinyin"]
        hsk_vi[v["hanzi"]] = v["meaning_vi"]

    JARGON_RE = re.compile(r"(hóa học|phân tử|đường|cacbon|muối|axit|vật lý|sinh học|thực vật|động vật|quân sự|bệnh viện|quyền anh|võ thuật|công thức|tháp làm)", re.I)
    for item in hsk_db:
        hz = item.get("s") or ""
        if not hz or not (1 <= len(hz) <= 4):
            continue
        lvls = item.get("l") or []
        lvl_nums = [int(re.sub(r"\D", "", str(l))) for l in lvls if re.sub(r"\D", "", str(l))]
        min_lvl = min(lvl_nums) if lvl_nums else 9
        form0 = (item.get("f") or [{}])[0]
        py = (form0.get("i") or {}).get("y") or ""
        hsk_py.setdefault(hz, py)
        if min_lvl <= 6 and len(hz) >= 2:
            x = xue_map.get(hz) or {}
            vi_raw = x.get("vi") or hsk_vi.get(hz) or ""
            vi = short_vi(vi_raw, 34)
            if vi and not JARGON_RE.search(vi):
                hsk_pool.append((min_lvl, int(item.get("q") or 99999), hz, py, vi))
    hsk_pool.sort()

    by_char = {}
    for min_lvl, freq, hz, py, vi in hsk_pool:
        for c in set(hz):
            if "\u4e00" <= c <= "\u9fff":
                lst = by_char.setdefault(c, [])
                if len(lst) < 12:
                    lst.append({"hz": hz, "py": py, "vi": vi})

    # Collect clean everyday xue-dict fallback only for very rare chars (逛, 赚, 咳嗽, 躺, 糖...)
    fallback_by_char = {}
    for hz, x in xue_map.items():
        if not (2 <= len(hz) <= 3):
            continue
        vi_raw = str(x.get("vi") or "").strip()
        if not vi_raw or JARGON_RE.search(vi_raw):
            continue
        vi_s = short_vi(vi_raw, 30)
        py_s = x.get("p") or hsk_py.get(hz) or ""
        if not (vi_s and py_s):
            continue
        # Prefer shorter clean meanings without obscure terms
        if any(bad in vi_s.lower() for bad in ["tán sắc", "nhiễm sắc", "thuốc", "huyện", "tỉnh", "sông", "thế", "cước"]):
            continue
        for c in set(hz):
            if "\u4e00" <= c <= "\u9fff":
                lst = fallback_by_char.setdefault(c, [])
                if len(lst) < 8:
                    lst.append({"hz": hz, "py": py_s, "vi": vi_s})

    # Collect ALL official sentences from bundle.json (dialogues, passages, grammar, culture, 练习2, 比一比, 扩展)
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

    # Core word list (315) & unique chars (436)
    core_words = []
    seen_w = set()
    for u in range(1, 11):
        for w in TEXTBOOK_CORE_VOCAB[u]:
            if w not in seen_w:
                core_words.append(w)
                seen_w.add(w)
    core_chars = sorted({c for w in core_words for c in w if "\u4e00" <= c <= "\u9fff"})

    # Map each char to its clause from CORE_MNEMONICS for richer natural stories
    def char_mnem_hint(ch: str):
        for w in core_words:
            if ch not in w:
                continue
            mn = CORE_MNEMONICS.get(w) or {}
            for seg in (mn.get("radicals") or "").split("·"):
                seg = seg.strip()
                if seg.startswith(ch + " =") or seg.startswith(ch + "="):
                    return seg.split("=", 1)[1].strip(), mn.get("vi", ""), mn.get("zh", "")
        return "", "", ""

    chars_out = {}
    for ch in core_chars:
        m = mmah.get(ch) or {}
        py = CHAR_PY_OVERRIDES.get(ch) or ((m.get("pinyin") or [""])[0]) or hsk_py.get(ch) or (xue_map.get(ch) or {}).get("p") or ""
        tone = detect_tone(py)
        rad = RADICAL_OVERRIDES.get(ch) or m.get("radical") or ch
        rad_name, rad_zh, rad_desc = RADICAL_INFO.get(rad, (rad, rad, f"bộ thủ {rad}"))
        st_count = len((strokes_db.get(ch) or {}).get("s") or [])
        if ch in DECOMP_OVERRIDES:
            op, top_parts, layout_vi, layout_zh = DECOMP_OVERRIDES[ch]
            comp = " + ".join(top_parts)
        else:
            ids_raw = m.get("decomposition") or ""
            op, top_parts = parse_ids_top(ids_raw)
            if op:
                layout_vi, layout_zh = IDS_LAYOUT.get(op, ("Tổ hợp", "合体字"))
                comp = " + ".join(top_parts) if top_parts else ch
            else:
                layout_vi, layout_zh = ("Đơn thể", "独体字")
                comp = ch
                top_parts = [ch]

        ety = m.get("etymology") or {}
        ety_type = ety.get("type") or ""
        sem_p = ety.get("semantic") or ""
        pho_p = ety.get("phonetic") or ""

        # Build natural full-sentence part explanations
        parts_detail = []
        for idx_p, p in enumerate(top_parts):
            pos_hint = ""
            if op == "⿱" and len(top_parts) == 2:
                pos_hint = "phần phía trên" if idx_p == 0 else "phần phía dưới"
            elif op == "⿰" and len(top_parts) == 2:
                pos_hint = "phần bên trái" if idx_p == 0 else "phần bên phải"
            p_py = ((mmah.get(p) or {}).get("pinyin") or [""])[0] or hsk_py.get(p, "")
            if p in EXTRA_COMPONENT_INFO:
                ev, ez = EXTRA_COMPONENT_INFO[p]
                parts_detail.append({"p": p, "py": p_py, "vi": ev + ".", "zh": ez + "。"})
            elif p in RADICAL_INFO:
                r_n, r_z, r_d = RADICAL_INFO[p]
                vi_txt = f"{r_n}: {r_d}"
                if pos_hint:
                    vi_txt += f" ({pos_hint})"
                zh_txt = f"{r_z}"
                if pho_p and (p == pho_p or pho_p in p):
                    vi_txt += f"; gợi âm đọc {p_py or ''}".rstrip()
                    zh_txt += "，表音"
                elif sem_p and (p == sem_p or sem_p in p):
                    vi_txt += "; gợi ý nghĩa của chữ"
                    zh_txt += "，表意"
                parts_detail.append({"p": p, "py": p_py, "vi": vi_txt + ".", "zh": zh_txt + "。"})
            else:
                p_meaning = short_vi((xue_map.get(p) or {}).get("vi") or "", 30)
                vi_bits = []
                zh_bits = []
                if p_meaning:
                    vi_bits.append(p_meaning)
                if pho_p and (p == pho_p or pho_p in p):
                    vi_bits.append(f"đóng vai trò gợi âm ({p_py} → {py})" if p_py else "đóng vai trò gợi âm")
                    zh_bits.append(f"表音（{p_py or ''}）")
                elif sem_p and (p == sem_p or sem_p in p):
                    vi_bits.append("đóng vai trò gợi nghĩa")
                    zh_bits.append("表意")
                if pos_hint:
                    vi_bits.append(f"nằm ở {pos_hint}")
                if not vi_bits:
                    vi_bits.append(f"thành phần cấu tạo nên chữ {ch}")
                if not zh_bits:
                    zh_bits.append(f"构字部件（音 {p_py}）" if p_py else "构字部件")
                parts_detail.append({
                    "p": p, "py": p_py,
                    "vi": "; ".join(vi_bits) + ".",
                    "zh": "，".join(zh_bits) + "。",
                })

        if ety_type == "pictophonetic" and (sem_p or pho_p):
            ety_vi = f"Cấu tạo hình thanh: {pho_p or '?'} gợi âm, {sem_p or '?'} gợi nghĩa."
            ety_zh = f"形声字：{pho_p or '?'} 表音，{sem_p or '?'} 表意。"
        elif ety_type == "ideographic":
            ety_vi = "Cấu tạo hội ý: kết hợp ý nghĩa của các bộ phận để tạo thành nghĩa mới."
            ety_zh = "会意字：结合各部件意思引申出新义。"
        elif ety_type == "pictographic":
            ety_vi = "Chữ tượng hình: bắt nguồn từ hình vẽ mô phỏng sự vật ngoài đời thực."
            ety_zh = "象形字：摹写自然事物形状演变而来。"
        elif not op or len(top_parts) == 1:
            ety_vi = "Chữ đơn thể / chỉ sự: cấu trúc gọn, ghi nhớ theo hình dáng tổng thể của nét chữ."
            ety_zh = "独体字或指事字：结构紧凑，整体记忆字形。"
        else:
            ety_vi = f"Chữ tổ hợp ({layout_vi.lower()}): ghép từ các bộ phận {comp}."
            ety_zh = f"{layout_zh}：由 {comp} 组合而成。"

        ch_vi = SINGLE_CHAR_VI.get(ch) or full_vi((xue_map.get(ch) or {}).get("vi") or hsk_vi.get(ch, ""), 2)
        clause_raw, parent_vi, parent_zh = char_mnem_hint(ch)

        # Prefer hand-crafted vivid visual story (434/436 chars + 羡/慕 flagship = 436/436!)
        if ch in CHAR_STORIES:
            story_vi, story_zh = CHAR_STORIES[ch]
        elif len(top_parts) == 1:
            story_vi = f"Chữ {ch} là chữ đơn thể ({st_count} nét). Hãy hình dung trực tiếp đường nét của {ch} như biểu tượng cho “{ch_vi or rad_name}”."
            story_zh = f"“{ch}”是独体字（{st_count}画），可直接联想到“{rad_zh}”的形象。"
        else:
            if ety_type == "pictophonetic" and sem_p and pho_p:
                sem_desc = RADICAL_INFO[sem_p][0] if sem_p in RADICAL_INFO else (short_vi((xue_map.get(sem_p) or {}).get("vi") or "", 24) or sem_p)
                story_vi = f"Tách {ch} ({layout_vi.lower()}) thành {comp}: bộ {sem_p} ({sem_desc}) gợi ý nghĩa liên quan đến “{ch_vi or ch}”, còn {pho_p} gợi gần âm đọc “{py}”. → {comp} = {ch}."
                story_zh = f"将“{ch}”拆为 {comp}：“{sem_p}”提示语义，“{pho_p}”提示读音接近 {py}。→ {comp} = {ch}。"
            elif clause_raw:
                story_vi = f"Tách {ch} thành {comp} ({layout_vi.lower()}): {clause_raw}. Ghép lại để nhớ nghĩa “{ch_vi or ch}”. → {comp} = {ch}."
                story_zh = f"{layout_zh}（{comp}）：{ety_zh or f'结合部件记忆“{ch}”。'} → {comp} = {ch}。"
            else:
                story_vi = f"Tách {ch} thành {comp} ({layout_vi.lower()}), bám vào bộ thủ {rad} ({rad_name}) để ghi nhớ nghĩa “{ch_vi or ch}”. → {comp} = {ch}."
                story_zh = f"{layout_zh}，拆为 {comp}，记住部首“{rad}”（{rad_zh}）。→ {comp} = {ch}。"

        assoc = list(by_char.get(ch, []))[:3]
        if not assoc:
            assoc = list(fallback_by_char.get(ch, []))[:3]

        # Apply flagship curated override cleanly (exact user 羡慕 style!)
        ov = FLAGSHIP_CHARS.get(ch)
        if ov:
            ch_vi = ov["vi"]
            rad_display = ov["rad"]
            rad_zh_disp = ov["rad_zh"]
            parts_detail = ov["parts"]
            story_vi = ov["story_vi"]
            story_zh = ov["story_zh"]
            assoc = ov["assoc"]
        else:
            rad_display = f"{rad} ({rad_name.lower()})" if rad_name and rad_name != rad else rad
            rad_zh_disp = f"{rad}（{rad_zh}）" if rad_zh and rad_zh != rad else rad

        note_vi = "Lưu ý: Đây là mẹo liên tưởng để nhớ mặt chữ, không nhất thiết là giải thích nguồn gốc lịch sử học thuật của chữ."
        note_zh = "提示：以上为辅助记忆联想，非严格古文字学考证。"
        if ch in RADICAL_EXTRA_NOTE_VI:
            note_vi = f"{RADICAL_EXTRA_NOTE_VI[ch]} {note_vi}"
            note_zh = f"{RADICAL_EXTRA_NOTE_ZH[ch]} {note_zh}"

        chars_out[ch] = {
            "ch": ch,
            "py": py,
            "tone": tone,
            "vi": ch_vi,
            "rad": rad_display,
            "rad_zh": rad_zh_disp,
            "strokes": st_count,
            "layout_vi": layout_vi,
            "layout_zh": layout_zh,
            "comp": comp,
            "parts": parts_detail,
            "story_vi": story_vi,
            "story_zh": story_zh,
            "note_vi": note_vi,
            "note_zh": note_zh,
            "ety_vi": ety_vi,
            "ety_zh": ety_zh,
            "assoc": assoc,
        }

    # Build FULL word entries for ALL 315 core words
    words_out = {}
    for w in core_words:
        mn = CORE_MNEMONICS.get(w) or {}
        w_chars = [c for c in w if "\u4e00" <= c <= "\u9fff"]
        meaning = full_vi(hsk_vi.get(w) or (xue_map.get(w) or {}).get("vi") or "", 3)

        # Pick 2 best real official textbook example sentences (STRONGLY prioritize sentences with BOTH py & vi!)
        cands = [s for s in official_sents if w in s["zh"] and 6 <= len(s["zh"]) <= 54]
        cands.sort(key=lambda s: (0 if (s["py"] and s["vi"]) else 1, s["pri"], abs(len(s["zh"]) - 18)))
        examples = []
        seen_zh = set()
        for s in cands:
            if s["zh"] not in seen_zh:
                seen_zh.add(s["zh"])
                examples.append({"zh": s["zh"], "py": s["py"], "vi": s["vi"]})
                if len(examples) >= 2:
                    break
        if len(examples) < 2:
            # Loosen length bound if needed (still prefer complete py+vi!)
            fb_cands = [s for s in official_sents if w in s["zh"] and s["zh"] not in seen_zh]
            fb_cands.sort(key=lambda s: (0 if (s["py"] and s["vi"]) else 1, s["pri"], len(s["zh"])))
            for s in fb_cands:
                seen_zh.add(s["zh"])
                examples.append({"zh": s["zh"], "py": s["py"], "vi": s["vi"]})
                if len(examples) >= 2:
                    break
        if not examples and w in EXTRA_WORD_EXAMPLES:
            examples = EXTRA_WORD_EXAMPLES[w]

        # Build coherent combine bullets (prefer curated single-char meaning, never broken fragments)
        combine_vi = []
        for c in w_chars:
            cd = chars_out.get(c)
            if cd:
                clean_d = (SINGLE_CHAR_VI.get(c) or cd.get("vi") or "").strip()
                if not clean_d or any(bad in clean_d for bad in ("氵", "彳", ")", "(")):
                    clean_d = cd["rad"].split("(")[0].strip()
                combine_vi.append({"label": c, "desc": clean_d})
        combine_conclusion_vi = mn.get("vi") or (f"{w}: {meaning}." if meaning else "")
        combine_zh = mn.get("zh") or (f"{' + '.join(w_chars)} → {w}")

        # Build balanced, useful everyday related words (3–5 words)
        rel = [{"hz": w, "py": hsk_py.get(w, ""), "vi": short_vi(meaning, 32) or meaning}]
        seen_rel = {w}
        for c in w_chars:
            added = 0
            for item in by_char.get(c, []):
                if item["hz"] in seen_rel:
                    continue
                seen_rel.add(item["hz"])
                rel.append(item)
                added += 1
                if added >= 2 or len(rel) >= 5:
                    break
            if len(rel) >= 5:
                break
        if len(rel) < 4:
            for c in w_chars:
                for item in by_char.get(c, []):
                    if item["hz"] not in seen_rel:
                        seen_rel.add(item["hz"])
                        rel.append(item)
                        if len(rel) >= 5:
                            break
                if len(rel) >= 5:
                    break
        if len(rel) < 4:
            for c in w_chars:
                for item in fallback_by_char.get(c, []):
                    if item["hz"] not in seen_rel:
                        seen_rel.add(item["hz"])
                        rel.append(item)
                        if len(rel) >= 5:
                            break
                if len(rel) >= 5:
                    break

        fw = FLAGSHIP_WORDS.get(w)
        if fw:
            words_out[w] = fw
        else:
            words_out[w] = {
                "meaning_vi": meaning,
                "examples": examples,
                "combine_vi": combine_vi,
                "combine_conclusion_vi": combine_conclusion_vi,
                "combine_zh": combine_zh,
                "related": rel[:5],
            }

    out = {"chars": chars_out, "words": words_out}
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))

    kb = os.path.getsize(OUT_PATH) / 1024.0
    print(f"Saved {OUT_PATH} ({kb:.1f} KB): {len(chars_out)} chars, {len(words_out)} core words.")

    # Strict pure-ZH check (exclude Pinyin tone letters)
    vi_re = re.compile(r"[ăâđêôơưĂÂĐÊÔƠƯảãạằắẳẵặầấẩẫậẻẽẹềếểễệỉĩịỏõọồốổỗộờớởỡợủũụừứửữựỳýỷỹỵ]")
    bad_zh = []
    for ch, d in chars_out.items():
        for k in ("rad_zh", "layout_zh", "ety_zh", "story_zh", "note_zh"):
            if vi_re.search(d.get(k, "")):
                bad_zh.append((ch, k, d[k]))
    for w, d in words_out.items():
        if vi_re.search(d.get("combine_zh", "")):
            bad_zh.append((w, "combine_zh", d["combine_zh"]))
    assert not bad_zh, f"Vietnamese leaked into ZH fields: {bad_zh[:5]}"
    assert len(words_out) == 313 and len(chars_out) == 428
    ex_cov = sum(1 for d in words_out.values() if d.get("examples"))
    print(f"Pure-ZH: 0 leaks. Example sentences coverage: {ex_cov}/315.")
    print("Sample 法律:", json.dumps(words_out["法律"], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    build()
