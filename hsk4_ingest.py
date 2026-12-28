"""
Ingest official open-source HSK 1-4 vocabulary (drkameleon/complete-hsk-vocabulary)
joined with Chinese-Vietnamese & Hán-Việt readings (phucbm/xue-hanzi / CVDICT / Unihan)
plus structured HSK 4 Grammar Points & 4-Skill (Listening, Speaking, Reading, Writing)
exam-format practice bank into SQLite (hanxuoi.db).
"""
import json
import os
import re
from db import get_conn, init_db
from hsk4_bank import UNIFIED_CHAPTER_SKILLS
from hsk4_grammar_full import EXTRA_TEXTBOOK_WORDS, HSK4_FULL_GRAMMAR, TEXTBOOK_CORE_VOCAB
from hsk4_char_stories import CHAR_GUIDE
from hsk4_mnemonics import CORE_MNEMONICS, word_mnemonic_vi, word_radicals
from hsk4_tb_drills import TB_COMPARE_DRILLS, TB_CULTURE, TB_EXTENSION_DRILLS
from hsk4_tb_practise import TB_GRAMMAR_PRACTISE, TB_LIANXI2
from hsk4_texts import BOOK_UNIT_TEXTS
from hsk4_wb_rw import WB_READING_WRITING

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HSK_JSON = os.path.join(BASE_DIR, "data", "complete-hsk.min.json")
XUE_JSON = os.path.join(BASE_DIR, "data", "xue-dict.json")

POS_VI = {
    "n": "danh từ", "nr": "danh từ riêng", "ns": "địa danh", "nt": "tổ chức", "nz": "danh từ chuyên ngành",
    "v": "động từ", "vd": "động từ", "vn": "danh động từ",
    "a": "tính từ", "ad": "phó tính từ", "an": "tính từ",
    "d": "phó từ", "c": "liên từ", "cc": "liên từ",
    "p": "giới từ", "q": "lượng từ", "r": "đại từ", "m": "số từ",
    "u": "trợ từ", "e": "thán từ", "f": "phương vị từ", "t": "thời gian từ",
    "b": "tính từ định ngữ", "l": "cụm cố định", "i": "thành ngữ", "s": "nơi chốn",
    "z": "tính từ", "g": "danh từ", "o": "từ tượng thanh", "num": "số từ", "intj": "thán từ", "adv": "phó từ",
}

# Clean modern Vietnamese overrides for single-char HSK 1-4 homographs whose raw CEDICT entry 0 is a surname/variant
CLEAN_VI_OVERRIDES = {
    "过": ("guò", "4", "QUÁ", "qua, vượt qua, đón (tết); đã từng (trợ từ)"),
    "与": ("yǔ", "3", "DỮ", "và, cùng với (văn viết HSK 4)"),
    "当": ("dāng", "1", "ĐƯƠNG", "làm (nghề), đảm nhiệm; khi, lúc"),
    "之": ("zhī", "1", "CHI", "của (dùng trong cụm cố định: 之一 = một trong số...)"),
    "以": ("yǐ", "3", "DĨ", "lấy, dùng, bằng (trong 以为, 以后, 以及)"),
    "由": ("yóu", "2", "DO", "do, bởi (do ai phụ trách / bởi nguyên nhân gì)"),
    "将": ("jiāng", "1", "TƯƠNG", "sẽ; đem (tương tự 把 trong văn viết)"),
    "并": ("bìng", "4", "TỊNH", "và, đồng thời; (nhấn mạnh trước 不/没: 并不 = hoàn toàn không)"),
    "却": ("què", "4", "KHƯỚC", "nhưng lại, thế mà (đứng sau chủ ngữ)"),
    "仍": ("réng", "2", "NHƯNG", "vẫn, vẫn còn (tương tự 仍然)"),
    "而": ("ér", "2", "NHI", "mà, nhưng, còn (nối 2 vế đối lập hoặc bổ sung)"),
    "等": ("děng", "3", "ĐẲNG", "đợi, chờ; vân vân (đứng sau liệt kê)"),
    "按": ("àn", "4", "ÁN", "ấn, bấm; dựa theo, theo đúng (按时, 按照)"),
    "另": ("lìng", "4", "LỆNH", "khác, ngoài ra (另外)"),
    "各": ("gè", "4", "CÁC", "mỗi, từng, các (各种, 各位)"),
    "顺": ("shùn", "4", "THUẬN", "thuận lợi, xuôi theo (顺利, 顺便)"),
    "挺": ("tǐng", "3", "ĐỈNH", "khá, rất (khẩu ngữ: 挺好的)"),
    "嘛": ("ma", "5", "MA", "mà, chứ (trợ từ ngữ khí nhấn điều hiển nhiên)"),
    "呀": ("ya", "5", "NHA", "à, nha, ơi (trợ từ ngữ khí thân mật)"),
    "俩": ("liǎ", "3", "LÃ", "hai người, cả hai (khẩu ngữ thay 两个)"),
    "深": ("shēn", "1", "THÂM", "sâu, sâu sắc (ấn tượng sâu: 印象很深)"),
    "刚": ("gāng", "1", "CƯƠNG", "vừa mới (phó từ đứng sau chủ ngữ: 刚到)"),
    "够": ("gòu", "4", "CẤU", "đủ, vừa đủ (lượng hoặc mức độ)"),
    "亮": ("liàng", "4", "LƯỢNG", "sáng, tỏa sáng, thắp sáng"),
    "逛": ("guàng", "4", "CUỐNG", "dạo, đi dạo, đi mua sắm (逛街)"),
    "联系": ("liánxì", "2,4", "LIÊN HỆ", "liên lạc, liên hệ"),
    "陪": ("péi", "2", "BỒI", "đi cùng, ở bên cạnh, bầu bạn"),
    "留": ("liú", "2", "LƯU", "ở lại, giữ lại, để lại (印象/地址)"),
    "赚": ("zhuàn", "4", "TRẠM", "kiếm (tiền), thu lời (赚钱)"),
    "谈": ("tán", "2", "ĐÀM", "nói chuyện, bàn bạc, đàm phán"),
    "葡萄": ("pútao", "2,5", "BỒ ĐÀO", "quả nho"),
    "尝": ("cháng", "2", "THƯỜNG", "nếm, ăn thử, nếm thử"),
    "帅": ("shuài", "4", "SOÁI", "đẹp trai, bảnh bao, ngầu"),
    "既": ("jì", "4", "KÝ", "vừa... (thường đi cặp 既……又/也……)"),
    "赢": ("yíng", "2", "DOANH", "thắng, chiến thắng (trái nghĩa: 输)"),
    "汗": ("hàn", "4", "HÃN", "mồ hôi (流汗 / 出汗)"),
    "富": ("fù", "4", "PHÚ", "giàu, giàu có (trái nghĩa: 穷)"),
    # v56 QA audit fixes (replacing broken CEDICT/homograph/place-name meanings)
    "成功": ("chéng gōng", "2,1", "THÀNH CÔNG", "thành công, đạt được mục tiêu"),
    "大夫": ("dài fu", "4,5", "ĐẠI PHU", "bác sĩ (khẩu ngữ phổ biến trong 看病/医院)"),
    "好处": ("hǎo chù", "3,4", "HẢO XỨ", "lợi ích, mặt tốt, điểm lợi (trái nghĩa: 坏处)"),
    "生意": ("shēng yi", "1,5", "SINH Ý", "việc kinh doanh, buôn bán (做生意)"),
    "结果": ("jié guǒ", "2,3", "KẾT QUẢ", "kết quả; (liên từ) kết quả là, cuối cùng"),
    "提": ("tí", "2", "ĐỀ", "nhắc tới, nêu ra; xách, nâng cao (提高, 提问)"),
    "满": ("mǎn", "3", "MÃN", "đầy, tràn đầy; hài lòng (满意, 满足)"),
    "台": ("tái", "2", "ĐÀI", "cái, chiếc (lượng từ: 一台电脑); bục, sân khấu"),
    "年龄": ("nián líng", "2,2", "NIÊN LINH", "tuổi tác, độ tuổi"),
    "区别": ("qū bié", "1,2", "KHU BIỆT", "sự khác biệt, phân biệt"),
    "篇": ("piān", "1", "THIÊN", "bài (lượng từ cho bài văn, bài báo: 一篇文章)"),
    "接受": ("jiē shòu", "1,4", "TIẾP THỤ", "chấp nhận, tiếp nhận, đồng ý"),
    "母亲": ("mǔ qīn", "3,1", "MẪU THÂN", "mẹ (văn viết trang trọng)"),
    "困": ("kùn", "4", "KHỐN", "buồn ngủ; mắc kẹt, khó khăn (困难)"),
    "羡慕": ("xiàn mù", "4,4", "TIỆN MỘ", "ngưỡng mộ, ao ước và mong muốn có điều tốt đẹp như người khác"),
}

TEXTBOOK_URL = "https://online.anyflip.com/ikudo/bjsy/mobile/index.html"

HSK4_UNITS = [
    (1, "Tình yêu giản đơn"),
    (2, "Người bạn chân chính"),
    (3, "Giám đốc có ấn tượng tốt về tôi"),
    (4, "Đừng quá nôn nóng kiếm tiền"),
    (5, "Chỉ mua cái đúng, không mua cái đắt"),
    (6, "Tiền nào của nấy"),
    (7, "Bác sĩ tốt nhất là chính mình"),
    (8, "Cuộc sống không thiếu cái đẹp"),
    (9, "Sau cơn mưa trời lại sáng"),
    (10, "Tiêu chuẩn của hạnh phúc"),
]

BOOK_UNITS_DATA = [
    {
        "unit_no": 1, "title_zh": "简单的爱情", "title_vi": "Tình yêu giản đơn", "pinyin": "Jiǎndān de àiqíng",
        "summary_vi": "Cảm xúc, tính cách, sự phù hợp và hạnh phúc lứa đôi.",
        "summary_zh": "谈论爱情、性格、共同话题与幸福生活。",
        "illustration_key": "u1_love",
        "seed_words": ["爱情", "浪漫", "合适", "适合", "幸福", "性格", "共同", "印象", "深", "熟悉", "不仅", "从来", "刚", "缺点", "接受", "羡慕", "俩", "法律", "生活", "开玩笑"],
        "practice": {
            "listening": {
                "audio_zh": "他们俩性格很合适，不但有很多共同的爱好，而且从来不吵架。",
                "audio_py": "Tāmen liǎ xìnggé hěn héshì, búdàn yǒu hěn duō gòngtóng de àihào, érqiě cónglái bù chǎojià.",
                "audio_vi": "Hai người họ tính cách rất hợp nhau, không những có nhiều sở thích chung mà chưa từng cãi nhau.",
                "question_vi": "Hai người họ có điểm gì nổi bật?",
                "question_zh": "他们俩有什么特点？",
                "options": ["Tính cách hợp, có nhiều sở thích chung", "Thường xuyên cãi nhau vì sở thích khác", "Mới quen nhau nên chưa hiểu nhiều", "Không thích nói chuyện với nhau"],
                "options_zh": ["性格很合适，有很多共同的爱好", "因为爱好不同，经常吵架", "刚刚认识，彼此还不熟悉", "平时不太喜欢聊天"],
                "correct_idx": 0,
                "explain_vi": "Chú ý cụm '性格很合适' (tính cách hợp) và '共同的爱好' (sở thích chung).",
                "explain_zh": "注意“性格很合适”和“共同的爱好”。"
            },
            "fill_blank": {
                "sentence_zh": "找伴侣最重要的是双方______合适，能互相理解和包容。",
                "sentence_vi": "Tìm bạn đời quan trọng nhất là hai bên ______ phù hợp, hiểu và bao dung nhau.",
                "options": [{"zh": "性格", "py": "xìnggé", "hv": "TÍNH CÁCH"}, {"zh": "法律", "py": "fǎlǜ", "hv": "PHÁP LUẬT"}, {"zh": "缺点", "py": "quēdiǎn", "hv": "KHUYẾT ĐIỂM"}, {"zh": "广告", "py": "guǎnggào", "hv": "QUẢNG CÁO"}],
                "correct_idx": 0,
                "explain_vi": "Đi với '合适' (phù hợp) trong tình cảm dùng 性格 (tính cách)."
            },
            "unscramble": {
                "prompt_vi": "Hai người họ có rất nhiều sở thích chung.",
                "rule_hint": "Khung câu: Chủ ngữ (他们俩) + Động từ (有) + Định ngữ + 的 + Danh từ (很多共同的爱好).",
                "slots": [
                    {"role": "S", "label": "Chủ ngữ", "expected_zh": "他们俩", "py": "Tāmen liǎ"},
                    {"role": "V", "label": "Động từ", "expected_zh": "有", "py": "yǒu"},
                    {"role": "O", "label": "Tân ngữ", "expected_zh": "很多共同的爱好。", "py": "hěn duō gòngtóng de àihào."}
                ]
            },
            "speaking": {
                "hanzi": "简单的爱情就是两个人互相理解、一起生活。",
                "pinyin": "Jiǎndān de àiqíng jiùshì liǎng gè rén hùxiāng lǐjiě, yīqǐ shēnghuó.",
                "tone_numbers": "3,1,5,4,2,4,4,3,4,2,4,1,3,3,1,3,1,2",
                "natural_vi": "Tình yêu giản đơn chính là hai người thấu hiểu nhau và cùng nhau sống."
            }
        }
    },
    {
        "unit_no": 2, "title_zh": "真正的朋友", "title_vi": "Người bạn chân chính", "pinyin": "Zhēnzhèng de péngyou",
        "summary_vi": "Tình bạn lâu bền, sự thấu hiểu, sẻ chia và giữ liên lạc.",
        "summary_zh": "聊聊真正的友谊、互相帮助与保持联系。",
        "illustration_key": "u2_friends",
        "seed_words": ["真正", "友谊", "适应", "交", "平时", "逛", "短信", "正好", "聚会", "联系", "差不多", "专门", "毕业", "麻烦", "好像", "重新", "尽管", "感动", "幽默", "脾气", "理解", "原谅", "互相", "吸引", "坚持", "仔细", "丰富", "甚至"],
        "practice": {
            "listening": {
                "audio_zh": "虽然毕业以后我们在不同的城市工作，但是平时还是经常打电话联系。",
                "audio_py": "Suīrán bìyè yǐhòu wǒmen zài bùtóng de chéngshì gōngzuò, dànshì píngshí háishì jīngcháng dǎ diànhuà liánxì.",
                "audio_vi": "Tuy sau khi tốt nghiệp tụi mình làm việc ở hai thành phố khác nhau nhưng bình thường vẫn hay gọi điện liên lạc.",
                "question_vi": "Sau khi tốt nghiệp, tình bạn của họ thế nào?",
                "question_zh": "毕业以后他们的关系怎么样？",
                "options": ["Vẫn thường xuyên gọi điện giữ liên lạc", "Làm chung một công ty ở cùng thành phố", "Đã lâu không còn liên lạc nữa", "Chỉ gặp nhau khi đi du lịch"],
                "options_zh": ["平时还是经常打电话保持联系", "在同一个城市的公司工作", "很久没有互相联系了", "只有在旅游时才见面"],
                "correct_idx": 0,
                "explain_vi": "Cụm cốt lõi sau '但是': '经常打电话联系' (thường xuyên gọi điện liên lạc).",
                "explain_zh": "关键信息在“但是”后面：“经常打电话联系”。"
            },
            "fill_blank": {
                "sentence_zh": "真正的朋友会在你遇到困难的时候，______帮助你。",
                "sentence_vi": "Người bạn chân chính sẽ ______ giúp đỡ bạn khi bạn gặp khó khăn.",
                "options": [{"zh": "主动", "py": "zhǔdòng", "hv": "CHỦ ĐỘNG"}, {"zh": "麻烦", "py": "máfan", "hv": "PHIỀN PHỨC"}, {"zh": "浪费", "py": "làngfèi", "hv": "LÃNG PHÍ"}, {"zh": "紧张", "py": "jǐnzhāng", "hv": "CĂNG THẲNG"}],
                "correct_idx": 0,
                "explain_vi": "主动帮助 = chủ động giúp đỡ, rất đúng tinh thần 'người bạn chân chính'."
            },
            "unscramble": {
                "prompt_vi": "Tuy chúng tôi rất lâu không gặp nhưng tình bạn vẫn rất sâu đậm.",
                "rule_hint": "Cặp liên từ 虽然……但是…… nối 2 vế tương phản.",
                "slots": [
                    {"role": "ADV", "label": "Vế 1", "expected_zh": "虽然很久没见，", "py": "Suīrán hěn jiǔ méi jiàn,"},
                    {"role": "S", "label": "Chủ ngữ", "expected_zh": "我们的友谊", "py": "wǒmen de yǒuyì"},
                    {"role": "V", "label": "Vị ngữ", "expected_zh": "但是依然很深。", "py": "dànshì yīrán hěn shēn."}
                ]
            },
            "speaking": {
                "hanzi": "真正的朋友不但能分享快乐，还能分担烦恼。",
                "pinyin": "Zhēnzhèng de péngyou búdàn néng fēnxiǎng kuàilè, hái néng fēndān fánnǎo.",
                "tone_numbers": "1,4,5,2,5,2,4,2,1,3,4,4,2,2,1,1,2,3",
                "natural_vi": "Người bạn chân chính không những chia sẻ niềm vui mà còn san sẻ nỗi buồn."
            }
        }
    },
    {
        "unit_no": 3, "title_zh": "经理对我印象不错", "title_vi": "Giám đốc có ấn tượng tốt về tôi", "pinyin": "Jīnglǐ duì wǒ yìnxiàng búcuò",
        "summary_vi": "Phỏng vấn xin việc, ấn tượng đầu tiên và năng lực công việc.",
        "summary_zh": "职场面试、简历准备与给面试官留下好印象。",
        "illustration_key": "u3_interview",
        "seed_words": ["经理", "挺", "紧张", "信心", "能力", "招聘", "提供", "负责", "本来", "应聘", "材料", "符合", "通知", "律师", "专业", "另外", "收入", "咱们", "安排", "面试", "表格", "消息", "迟到", "交流"],
        "practice": {
            "listening": {
                "audio_zh": "面试的时候不要太紧张，只要提前准备好材料，就能给经理留下好印象。",
                "audio_py": "Miànshì de shíhou bùyào tài jǐnzhāng, zhǐyào tíqián zhǔnbèi hǎo cáiliào, jiù néng gěi jīnglǐ liúxià hǎo yìnxiàng.",
                "audio_vi": "Khi phỏng vấn đừng quá căng thẳng, chỉ cần chuẩn bị trước hồ sơ thật tốt là sẽ để lại ấn tượng tốt với giám đốc.",
                "question_vi": "Làm thế nào để để lại ấn tượng tốt khi phỏng vấn?",
                "question_zh": "面试时怎样才能留下好印象？",
                "options": ["Chuẩn bị trước hồ sơ và giữ bình tĩnh", "Đến muộn một chút để chuẩn bị thêm", "Hỏi ngay mức lương ở câu đầu tiên", "Nói thật nhanh để tiết kiệm thời gian"],
                "options_zh": ["提前准备好材料，不要太紧张", "稍微迟到一会儿再做准备", "一开始就马上问工资多少", "语速很快地回答所有问题"],
                "correct_idx": 0,
                "explain_vi": "Bắt cụm '不要太紧张' (đừng quá căng thẳng) và '提前准备好材料' (chuẩn bị trước tài liệu).",
                "explain_zh": "抓住关键词：“不要太紧张”和“提前准备好材料”。"
            },
            "fill_blank": {
                "sentence_zh": "你的专业和工作经验非常______这家公司的招聘要求。",
                "sentence_vi": "Chuyên ngành và kinh nghiệm của bạn cực kỳ ______ yêu cầu tuyển dụng của công ty này.",
                "options": [{"zh": "符合", "py": "fúhé", "hv": "PHÙ HỢP"}, {"zh": "取消", "py": "qǔxiāo", "hv": "HỦY BỎ"}, {"zh": "推迟", "py": "tuīchí", "hv": "HOÃN LẠI"}, {"zh": "原谅", "py": "yuánliàng", "hv": "THA THỨ"}],
                "correct_idx": 0,
                "explain_vi": "Cụm cố định HSK 4: 符合要求 = đáp ứng / phù hợp yêu cầu."
            },
            "unscramble": {
                "prompt_vi": "Giám đốc có ấn tượng rất tốt về tôi.",
                "rule_hint": "Cấu trúc: A + 对 + B + 印象不错 (A có ấn tượng tốt về B).",
                "slots": [
                    {"role": "S", "label": "Chủ ngữ", "expected_zh": "经理", "py": "Jīnglǐ"},
                    {"role": "ADV", "label": "Đối tượng", "expected_zh": "对我", "py": "duì wǒ"},
                    {"role": "V", "label": "Đánh giá", "expected_zh": "印象很不错。", "py": "yìnxiàng hěn búcuò."}
                ]
            },
            "speaking": {
                "hanzi": "我对这次面试很有信心，因为我做了充分的准备。",
                "pinyin": "Wǒ duì zhè cì miànshì hěn yǒu xìnxīn, yīnwèi wǒ zuò le chōngfèn de zhǔnbèi.",
                "tone_numbers": "3,4,4,4,4,4,3,3,4,1,1,4,3,4,5,1,4,5,3,4",
                "natural_vi": "Tôi rất tự tin vào buổi phỏng vấn lần này vì tôi đã chuẩn bị kỹ lưỡng."
            }
        }
    },
    {
        "unit_no": 4, "title_zh": "不要太着急赚钱", "title_vi": "Đừng quá nôn nóng kiếm tiền", "pinyin": "Búyào tài zháojí zhuànqián",
        "summary_vi": "Tích lũy kinh nghiệm, thái độ nghề nghiệp và giá trị lâu dài.",
        "summary_zh": "年轻人在职场中积累经验、端正工作态度。",
        "illustration_key": "u4_career",
        "seed_words": ["赚", "调查", "原来", "延长", "害羞", "严格", "管", "工资", "方法", "知识", "不得不", "责任", "并且", "经验", "积累", "经济", "态度", "选择", "看法", "计划", "提高", "按时"],
        "practice": {
            "listening": {
                "audio_zh": "刚参加工作的年轻人不要太着急赚钱，更重要的是积累经验和知识。",
                "audio_py": "Gāng cānjiā gōngzuò de niánqīngrén búyào tài zháojí zhuànqián, gèng zhòngyào de shì jīlěi jīngyàn hé zhīshi.",
                "audio_vi": "Người trẻ mới đi làm đừng quá vội kiếm tiền, điều quan trọng hơn là tích lũy kinh nghiệm và kiến thức.",
                "question_vi": "Theo đoạn nghe, người mới đi làm nên ưu tiên điều gì?",
                "question_zh": "刚工作的人更应该重视什么？",
                "options": ["Tích lũy kinh nghiệm và kiến thức", "Đổi việc liên tục để tăng lương nhanh", "Chỉ chọn việc nhẹ nhàng nhất", "Làm thêm giờ suốt cả tuần"],
                "options_zh": ["积累工作经验和知识", "经常换工作来提高收入", "只挑选最轻松的任务", "每天加班到很晚"],
                "correct_idx": 0,
                "explain_vi": "Từ khóa sau '更重要的是': 积累经验和知识 (tích lũy kinh nghiệm và kiến thức).",
                "explain_zh": "“更重要的是”后面点明重点：积累经验和知识。"
            },
            "fill_blank": {
                "sentence_zh": "通过这三年的努力，他在工作中______了丰富的经验。",
                "sentence_vi": "Thông qua 3 năm nỗ lực, anh ấy đã ______ kinh nghiệm phong phú trong công việc.",
                "options": [{"zh": "积累", "py": "jīlěi", "hv": "TÍCH LŨY"}, {"zh": "打折", "py": "dǎzhé", "hv": "GIẢM GIÁ"}, {"zh": "散步", "py": "sànbù", "hv": "ĐI DẠO"}, {"zh": "后悔", "py": "hòuhuǐ", "hv": "HỐI HẬN"}],
                "correct_idx": 0,
                "explain_vi": "Cụm chuẩn HSK 4: 积累经验 = tích lũy kinh nghiệm."
            },
            "unscramble": {
                "prompt_vi": "Bạn đừng quá nôn nóng kiếm tiền.",
                "rule_hint": "Cấu trúc khuyên nhủ: Chủ ngữ + 不要太 + Tính từ + Hành động.",
                "slots": [
                    {"role": "S", "label": "Chủ ngữ", "expected_zh": "你", "py": "Nǐ"},
                    {"role": "ADV", "label": "Phó từ", "expected_zh": "不要太着急", "py": "búyào tài zháojí"},
                    {"role": "V", "label": "Hành động", "expected_zh": "赚钱。", "py": "zhuànqián."}
                ]
            },
            "speaking": {
                "hanzi": "工作态度认真的人，迟早会获得成功。",
                "pinyin": "Gōngzuò tàidù rènzhēn de rén, chízǎo huì huòdé chénggōng.",
                "tone_numbers": "1,4,4,4,4,1,5,2,2,3,4,4,2,2,1",
                "natural_vi": "Người có thái độ làm việc nghiêm túc sớm muộn gì cũng sẽ thành công."
            }
        }
    },
    {
        "unit_no": 5, "title_zh": "只买对的，不买贵的", "title_vi": "Chỉ mua cái đúng, không mua cái đắt", "pinyin": "Zhǐ mǎi duì de, bù mǎi guì de",
        "summary_vi": "Mua sắm thông minh, chất lượng, giảm giá và tiêu dùng hợp lý.",
        "summary_zh": "理性购物、比较价格与质量、不盲目追求高价。",
        "illustration_key": "u5_shopping",
        "seed_words": ["家具", "沙发", "打折", "价格", "质量", "肯定", "流行", "顺便", "抬", "塑料袋", "既然", "广告", "味道", "优点", "实际", "考虑", "标准", "样子", "年龄", "浪费", "购物", "便宜", "毛巾"],
        "practice": {
            "listening": {
                "audio_zh": "这件衣服虽然正在打折，但是我平时很少穿这种颜色，买了也是浪费。",
                "audio_py": "Zhè jiàn yīfu suīrán zhèngzài dǎzhé, dànshì wǒ píngshí hěn shǎo chuān zhè zhǒng yánsè, mǎi le yě shì làngfèi.",
                "audio_vi": "Chiếc áo này tuy đang giảm giá nhưng bình thường tôi rất ít mặc màu này, mua về cũng lãng phí.",
                "question_vi": "Vì sao người nói không muốn mua chiếc áo?",
                "question_zh": "说话人为什么不想买这件衣服？",
                "options": ["Ít mặc màu đó, mua sẽ lãng phí", "Giá quá đắt không giảm giá", "Chất lượng vải không tốt", "Cửa hàng đã hết cỡ vừa người"],
                "options_zh": ["平时很少穿这种颜色，买了会浪费", "价格太贵而且没有打折", "衣服的质量不太好", "商店里没有合适的尺码"],
                "correct_idx": 0,
                "explain_vi": "Lý do nằm sau '但是': ít mặc màu này và '买了也是浪费' (mua cũng phí).",
                "explain_zh": "原因在“但是”后面：很少穿这种颜色，“买了也是浪费”。"
            },
            "fill_blank": {
                "sentence_zh": "买东西的时候，我们应该先______它的质量和实际需要。",
                "sentence_vi": "Khi mua đồ, chúng ta nên ______ chất lượng và nhu cầu thực tế trước.",
                "options": [{"zh": "考虑", "py": "kǎolǜ", "hv": "KHẢO LỰ"}, {"zh": "原谅", "py": "yuánliàng", "hv": "THA THỨ"}, {"zh": "祝贺", "py": "zhùhè", "hv": "CHÚC MỪNG"}, {"zh": "加班", "py": "jiābān", "hv": "TĂNG CA"}],
                "correct_idx": 0,
                "explain_vi": "考虑质量和需要 = cân nhắc chất lượng và nhu cầu."
            },
            "unscramble": {
                "prompt_vi": "Mua đồ chỉ nên chọn cái phù hợp, đừng mua cái đắt.",
                "rule_hint": "Vế đối xứng: 只买对的，不买贵的!",
                "slots": [
                    {"role": "S", "label": "Chủ ngữ", "expected_zh": "买东西", "py": "Mǎi dōngxi"},
                    {"role": "V", "label": "Nên chọn", "expected_zh": "只买对的，", "py": "zhǐ mǎi duì de,"},
                    {"role": "C", "label": "Đối lập", "expected_zh": "不买贵的。", "py": "bù mǎi guì de."}
                ]
            },
            "speaking": {
                "hanzi": "既然不需要，打折再便宜也不要浪费钱。",
                "pinyin": "Jìrán bù xūyào, dǎzhé zài piányi yě búyào làngfèi qián.",
                "tone_numbers": "4,2,4,1,4,3,2,4,2,5,3,2,4,4,4,2",
                "natural_vi": "Đã không cần dùng thì giảm giá rẻ đến mấy cũng đừng lãng phí tiền."
            }
        }
    },
    {
        "unit_no": 6, "title_zh": "一分钱一分货", "title_vi": "Tiền nào của nấy", "pinyin": "Yì fēn qián yì fēn huò",
        "summary_vi": "Giá trị sản phẩm, dịch vụ khách hàng và lựa chọn thông minh.",
        "summary_zh": "理解商品价值、服务质量与顾客体验。",
        "illustration_key": "u6_market",
        "seed_words": ["货", "顾客", "售货员", "提醒", "果汁", "葡萄", "艺术", "著名", "值得", "活动", "免费", "修理", "支持", "举行", "满", "确实", "任何", "提供", "服务", "保证", "收到"],
        "practice": {
            "listening": {
                "audio_zh": "这家店的手机价格虽然贵一点，但是质量确实有保证，而且一年内免费修理。",
                "audio_py": "Zhè jiā diàn de shǒujī jiàgé suīrán guì yīdiǎn, dànshì zhìliàng quèshí yǒu bǎozhèng, érqiě yī nián nèi miǎnfèi xiūlǐ.",
                "audio_vi": "Điện thoại tiệm này giá tuy đắt hơn chút nhưng chất lượng thật sự đảm bảo, lại còn sửa miễn phí trong 1 năm.",
                "question_vi": "Cửa hàng này có ưu điểm gì?",
                "question_zh": "这家店有什么优点？",
                "options": ["Chất lượng đảm bảo và bảo hành miễn phí 1 năm", "Giá rẻ nhất thành phố", "Bán kèm đồ ăn miễn phí", "Mở cửa suốt 24 giờ mỗi ngày"],
                "options_zh": ["质量有保证，一年内免费修理", "价格是全城最便宜的", "买手机会赠送免费饮料", "每天二十四小时营业"],
                "correct_idx": 0,
                "explain_vi": "Bắt cụm '质量确实有保证' và '一年内免费修理' (sửa miễn phí trong 1 năm).",
                "explain_zh": "重点是“质量确实有保证”和“一年内免费修理”。"
            },
            "fill_blank": {
                "sentence_zh": "这部电影的内容非常精彩，非常______大家去看。",
                "sentence_vi": "Nội dung bộ phim này cực kỳ đặc sắc, rất ______ để mọi người đi xem.",
                "options": [{"zh": "值得", "py": "zhídé", "hv": "TRỊ ĐẮC"}, {"zh": "免费", "py": "miǎnfèi", "hv": "MIỄN PHÍ"}, {"zh": "修理", "py": "xiūlǐ", "hv": "TU LÝ"}, {"zh": "提醒", "py": "tíxǐng", "hv": "NHẮC NHỞ"}],
                "correct_idx": 0,
                "explain_vi": "值得 + Động từ = đáng để làm gì (值得去看 = rất đáng xem)."
            },
            "unscramble": {
                "prompt_vi": "Hàng ở cửa tiệm này chất lượng thật sự rất tốt.",
                "rule_hint": "Chủ ngữ (这家店的货) + Phó từ nhấn mạnh (质量确实) + Vị ngữ (很好).",
                "slots": [
                    {"role": "S", "label": "Chủ ngữ", "expected_zh": "这家店的货", "py": "Zhè jiā diàn de huò"},
                    {"role": "ADV", "label": "Nhấn mạnh", "expected_zh": "质量确实", "py": "zhìliàng quèshí"},
                    {"role": "V", "label": "Đánh giá", "expected_zh": "非常好。", "py": "fēicháng hǎo."}
                ]
            },
            "speaking": {
                "hanzi": "俗话说一分钱一分货，质量好才用得久。",
                "pinyin": "Súhuà shuō yī fēn qián yī fēn huò, zhìliàng hǎo cái yòng de jiǔ.",
                "tone_numbers": "2,4,1,1,1,2,1,1,4,4,4,3,2,4,5,3",
                "natural_vi": "Tục ngữ nói tiền nào của nấy, chất lượng tốt mới dùng được lâu."
            }
        }
    },
    {
        "unit_no": 7, "title_zh": "最好的医生是自己", "title_vi": "Bác sĩ tốt nhất là chính mình", "pinyin": "Zuì hǎo de yīshēng shì zìjǐ",
        "summary_vi": "Sức khỏe, thói quen sinh hoạt, giấc ngủ, thể thao và giảm áp lực.",
        "summary_zh": "关注身体健康、规律作息、坚持锻炼与减压。",
        "illustration_key": "u7_health",
        "seed_words": ["医生", "锻炼", "散步", "减肥", "辛苦", "肚子", "烦恼", "抽烟", "药", "科学", "养成", "习惯", "睡眠", "压力", "放松", "舒服", "规律", "适当", "建议", "健康"],
        "practice": {
            "listening": {
                "audio_zh": "与其生病以后再去吃药，不如平时就养成早睡早起、坚持锻炼的好习惯。",
                "audio_py": "Yǔqí shēngbìng yǐhòu zài qù chīyào, bùrú píngshí jiù yǎngchéng zǎoshuì zǎoqǐ, jiānchí duànliàn de hǎo xíguàn.",
                "audio_vi": "Thay vì ốm rồi mới đi uống thuốc, chi bằng bình thường hình thành thói quen ngủ sớm dậy sớm và tập thể dục.",
                "question_vi": "Người nói khuyên chúng ta nên làm gì?",
                "question_zh": "说话人建议我们怎么做？",
                "options": ["Tạo thói quen ngủ sớm và tập thể dục hằng ngày", "Mua sẵn nhiều loại thuốc ở nhà", "Chỉ tập thể dục khi cảm thấy mệt", "Uống cà phê để làm việc khuya hơn"],
                "options_zh": ["养成早睡早起、坚持锻炼的好习惯", "平时在家里多准备一些药", "生病以后再开始锻炼身体", "晚上多喝咖啡来熬夜工作"],
                "correct_idx": 0,
                "explain_vi": "Nhớ ngữ pháp HSK 4 '与其 A，不如 B' — lời khuyên luôn nằm sau 不如!",
                "explain_zh": "“与其……不如……”结构中，建议的做法在“不如”后面。"
            },
            "fill_blank": {
                "sentence_zh": "每天坚持运动半小时，有助于我们______工作压力。",
                "sentence_vi": "Mỗi ngày kiên trì vận động nửa tiếng giúp chúng ta ______ áp lực công việc.",
                "options": [{"zh": "减轻", "py": "jiǎnqīng", "hv": "GIẢM KHINH"}, {"zh": "增加", "py": "zēngjiā", "hv": "TĂNG GIA"}, {"zh": "延长", "py": "yáncháng", "hv": "KÉO DÀI"}, {"zh": "拒绝", "py": "jùjué", "hv": "TỪ CHỐI"}],
                "correct_idx": 0,
                "explain_vi": "Cụm cố định HSK 4: 减轻压力 = giảm bớt áp lực."
            },
            "unscramble": {
                "prompt_vi": "Thay vì ở nhà xem điện thoại, chi bằng ra công viên đi dạo.",
                "rule_hint": "Khung câu: 与其 + A，不如 + B.",
                "slots": [
                    {"role": "ADV", "label": "Thay vì", "expected_zh": "与其在家看手机，", "py": "Yǔqí zài jiā kàn shǒujī,"},
                    {"role": "ADV", "label": "Chi bằng", "expected_zh": "不如", "py": "bùrú"},
                    {"role": "V", "label": "Hành động", "expected_zh": "去公园散步。", "py": "qù gōngyuán sànbù."}
                ]
            },
            "speaking": {
                "hanzi": "保持好心情和规律的睡眠，就是最好的医生。",
                "pinyin": "Bǎochí hǎo xīnqíng hé guīlǜ de shuìmián, jiùshì zuì hǎo de yīshēng.",
                "tone_numbers": "3,2,3,1,2,2,1,4,5,4,2,4,4,4,3,5,1,1",
                "natural_vi": "Giữ tâm trạng tốt và giấc ngủ điều độ chính là bác sĩ tốt nhất."
            }
        }
    },
    {
        "unit_no": 8, "title_zh": "生活中不缺少美", "title_vi": "Cuộc sống không thiếu cái đẹp", "pinyin": "Shēnghuó zhōng bù quēshǎo měi",
        "summary_vi": "Góc nhìn tích cực, quan sát tinh tế và thưởng thức vẻ đẹp quanh ta.",
        "summary_zh": "换个角度观察生活，用心发现身边的美好。",
        "illustration_key": "u8_beauty",
        "seed_words": ["缺少", "到处", "因此", "往往", "温柔", "耐心", "积极", "乐观", "发现", "风景", "角度", "欣赏", "建筑", "充满", "精神", "创造", "心情"],
        "practice": {
            "listening": {
                "audio_zh": "生活中并不是缺少美，而是缺少发现美的眼睛。只要我们放慢脚步，到处都是好风景。",
                "audio_py": "Shēnghuó zhōng bìng bùshì quēshǎo měi, érshì quēshǎo fāxiàn měi de yǎnjing. Zhǐyào wǒmen fàngmàn jiǎobù, dàochù dōu shì hǎo fēngjǐng.",
                "audio_vi": "Cuộc sống vốn không thiếu cái đẹp, mà thiếu đôi mắt phát hiện cái đẹp. Chỉ cần bước chậm lại, đâu đâu cũng là cảnh đẹp.",
                "question_vi": "Đoạn văn muốn nhắn nhủ điều gì?",
                "question_zh": "这段话主要想告诉我们什么？",
                "options": ["Hãy chậm lại và dùng tâm quan sát vẻ đẹp quanh mình", "Phải đi du lịch nước ngoài mới thấy cảnh đẹp", "Cuộc sống hiện đại rất ít điều đẹp đẽ", "Cần mua máy ảnh đắt tiền để chụp phong cảnh"],
                "options_zh": ["放慢脚步，用心发现身边的美", "只有出国旅游才能看到风景", "现代生活中很难找到美好", "需要买昂贵的相机拍照"],
                "correct_idx": 0,
                "explain_vi": "Cấu trúc '并不是……而是……' nhấn mạnh ý ở vế sau: cần đôi mắt biết quan sát.",
                "explain_zh": "“并不是……而是……”强调后半句：需要善于发现美的眼睛。"
            },
            "fill_blank": {
                "sentence_zh": "换一个______看问题，你会发现事情其实没那么糟。",
                "sentence_vi": "Đổi một ______ nhìn vấn đề, bạn sẽ thấy mọi chuyện thật ra không tệ thế.",
                "options": [{"zh": "角度", "py": "jiǎodù", "hv": "GÓC ĐỘ"}, {"zh": "速度", "py": "sùdù", "hv": "TỐC ĐỘ"}, {"zh": "温度", "py": "wēndù", "hv": "NHIỆT ĐỘ"}, {"zh": "长度", "py": "chángdù", "hv": "CHIỀU DÀI"}],
                "correct_idx": 0,
                "explain_vi": "Cụm hay thi HSK 4: 换个角度看问题 = đổi góc độ nhìn vấn đề."
            },
            "unscramble": {
                "prompt_vi": "Chỉ cần bạn chú ý quan sát thì sẽ phát hiện cái đẹp khắp nơi.",
                "rule_hint": "Khung điều kiện 只要……就……",
                "slots": [
                    {"role": "ADV", "label": "Điều kiện", "expected_zh": "只要你仔细观察，", "py": "Zhǐyào nǐ zǐxì guānchá,"},
                    {"role": "ADV", "label": "Kết quả", "expected_zh": "就会发现", "py": "jiù huì fāxiàn"},
                    {"role": "O", "label": "Tân ngữ", "expected_zh": "到处都是美。", "py": "dàochù dōu shì měi."}
                ]
            },
            "speaking": {
                "hanzi": "用乐观的心态面对生活，每天都充满阳光。",
                "pinyin": "Yòng lèguān de xīntài miànduì shēnghuó, měitiān dōu chōngmǎn yángguāng.",
                "tone_numbers": "4,4,1,5,1,4,4,4,1,2,3,1,1,1,3,2,1",
                "natural_vi": "Dùng tâm thế lạc quan đối diện cuộc sống, mỗi ngày đều ngập tràn ánh nắng."
            }
        }
    },
    {
        "unit_no": 9, "title_zh": "阳光总在风雨后", "title_vi": "Sau cơn mưa trời lại sáng", "pinyin": "Yángguāng zǒng zài fēngyǔ hòu",
        "summary_vi": "Vượt qua thất bại, bản lĩnh, sự kiên trì và theo đuổi ước mơ.",
        "summary_zh": "勇敢面对失败与困难，坚持梦想终会迎来彩虹。",
        "illustration_key": "u9_rainbow",
        "seed_words": ["阳光", "失败", "放弃", "鼓励", "勇敢", "面对", "困难", "过程", "结果", "经历", "宝贵", "无论", "即使", "终于", "收获", "成功", "梦想", "自信", "成熟"],
        "practice": {
            "listening": {
                "audio_zh": "没有人能随随便便成功，每一次失败都是一次宝贵的经历，只要不放弃就一定有收获。",
                "audio_py": "Méiyǒu rén néng suísuíbiànbiàn chénggōng, měi yī cì shībài dōu shì yī cì bǎoguì de jīnglì, zhǐyào bù fàngqì jiù yīdìng yǒu shōuhuò.",
                "audio_vi": "Không ai thành công một cách dễ dàng, mỗi lần thất bại đều là trải nghiệm quý giá, chỉ cần không bỏ cuộc chắc chắn sẽ gặt hái.",
                "question_vi": "Người nói nhìn nhận thất bại như thế nào?",
                "question_zh": "说话人怎么看待失败？",
                "options": ["Là một trải nghiệm quý giá để trưởng thành", "Là dấu hiệu nên từ bỏ ngay lập tức", "Chỉ những người kém may mắn mới thất bại", "Không liên quan gì đến thành công"],
                "options_zh": ["把它当成一次宝贵的经历", "遇到失败就应该立刻放弃", "只有运气不好的人才会失败", "失败和成功没有任何关系"],
                "correct_idx": 0,
                "explain_vi": "Nghe rõ cụm '一次宝贵的经历' (một trải nghiệm quý giá).",
                "explain_zh": "关键句：“每一次失败都是一次宝贵的经历”。"
            },
            "fill_blank": {
                "sentence_zh": "______遇到再大的困难，我们也不能轻易放弃自己的梦想。",
                "sentence_vi": "______ gặp khó khăn lớn đến đâu, chúng ta cũng không thể dễ dàng từ bỏ ước mơ.",
                "options": [{"zh": "即使", "py": "jíshǐ", "hv": "TỨC SỬ (CHO DÙ)"}, {"zh": "因为", "py": "yīnwèi", "hv": "NHÂN VÌ"}, {"zh": "所以", "py": "suǒyǐ", "hv": "SỞ DĨ"}, {"zh": "于是", "py": "yúshì", "hv": "Ư THỊ"}],
                "correct_idx": 0,
                "explain_vi": "Vế 2 có '也' (cũng) + giả thiết '再大的困难' → dùng 即使……也……!"
            },
            "unscramble": {
                "prompt_vi": "Bất kể khó khăn lớn đến đâu, anh ấy đều dũng cảm đối mặt.",
                "rule_hint": "Cặp 无论……都……: 无论 + khó khăn → Chủ ngữ → 都 + động từ.",
                "slots": [
                    {"role": "ADV", "label": "Bất kể", "expected_zh": "无论困难多大，", "py": "Wúlùn kùnnan duō dà,"},
                    {"role": "S", "label": "Chủ ngữ", "expected_zh": "他都", "py": "tā dōu"},
                    {"role": "V", "label": "Hành động", "expected_zh": "勇敢面对。", "py": "yǒnggǎn miànduì."}
                ]
            },
            "speaking": {
                "hanzi": "阳光总在风雨后，坚持下去就一定会看到彩虹。",
                "pinyin": "Yángguāng zǒng zài fēngyǔ hòu, jiānchí xiàqù jiù yīdìng huì kàndào cǎihóng.",
                "tone_numbers": "2,1,3,4,1,3,4,1,2,4,4,4,1,4,4,4,4,3,2",
                "natural_vi": "Sau cơn mưa trời lại sáng, cứ kiên trì tiếp tục nhất định sẽ thấy cầu vồng."
            }
        }
    },
    {
        "unit_no": 10, "title_zh": "幸福的标准", "title_vi": "Tiêu chuẩn của hạnh phúc", "pinyin": "Xìngfú de biāozhǔn",
        "summary_vi": "Ý nghĩa hạnh phúc, sự biết đủ, trân trọng hiện tại và lòng biết ơn.",
        "summary_zh": "思考幸福的真正意义，学会珍惜当下与感恩。",
        "illustration_key": "u10_happiness",
        "seed_words": ["满足", "简单", "愉快", "轻松", "比较", "珍惜", "拥有", "尊重", "信任", "感谢", "温暖", "意义", "决定", "感受", "快乐", "财富", "追求", "内心"],
        "practice": {
            "listening": {
                "audio_zh": "其实幸福并没有统一的标准，身体健康、家人平安、每天过得开心，就已经很幸福了。",
                "audio_py": "Qíshí xìngfú bìng méiyǒu tǒngyī de biāozhǔn, shēntǐ jiànkāng, jiārén píng'ān, měitiān guò de kāixīn, jiù yǐjīng hěn xìngfú le.",
                "audio_vi": "Thật ra hạnh phúc không có tiêu chuẩn cố định, cơ thể khỏe mạnh, gia đình bình an, mỗi ngày vui vẻ đã là rất hạnh phúc rồi.",
                "question_vi": "Theo đoạn nghe, hạnh phúc là gì?",
                "question_zh": "根据这段话，什么是幸福？",
                "options": ["Khỏe mạnh, gia đình bình an và sống vui mỗi ngày", "Phải có thật nhiều tài sản và địa vị cao", "Có một tiêu chuẩn duy nhất cho mọi người", "Không bao giờ phải đi làm vất vả"],
                "options_zh": ["身体健康、家人平安、每天过得开心", "必须拥有很多财富和地位", "所有人的幸福标准都完全一样", "每天不用辛苦工作学习"],
                "correct_idx": 0,
                "explain_vi": "Bắt cụm '没有统一的标准' và 3 điều: 身体健康, 家人平安, 每天开心.",
                "explain_zh": "关键信息：“身体健康、家人平安、每天过得开心”。"
            },
            "fill_blank": {
                "sentence_zh": "懂得______现在拥有的一切，人就会感到更加快乐。",
                "sentence_vi": "Biết ______ tất cả những gì đang có hiện tại, con người sẽ thấy vui vẻ hơn.",
                "options": [{"zh": "珍惜", "py": "zhēnxī", "hv": "TRÂN TÍCH"}, {"zh": "浪费", "py": "làngfèi", "hv": "LÃNG PHÍ"}, {"zh": "怀疑", "py": "huáiyí", "hv": "HOÀI NGHI"}, {"zh": "取消", "py": "qǔxiāo", "hv": "HỦY BỎ"}],
                "correct_idx": 0,
                "explain_vi": "Cụm rất đẹp ở HSK 4: 珍惜拥有的一切 = trân trọng mọi điều đang có."
            },
            "unscramble": {
                "prompt_vi": "Tiêu chuẩn hạnh phúc của mỗi người đều không giống nhau.",
                "rule_hint": "Định ngữ đứng trước danh từ: 每个人的幸福标准 + 都不一样.",
                "slots": [
                    {"role": "S", "label": "Chủ ngữ", "expected_zh": "每个人的", "py": "Měi gè rén de"},
                    {"role": "O", "label": "Danh từ chính", "expected_zh": "幸福标准", "py": "xìngfú biāozhǔn"},
                    {"role": "V", "label": "Vị ngữ", "expected_zh": "都不一样。", "py": "dōu bù yīyàng."}
                ]
            },
            "speaking": {
                "hanzi": "学会珍惜身边的温暖，幸福其实就在眼前。",
                "pinyin": "Xuéhuì zhēnxī shēnbiān de wēnnuǎn, xìngfú qíshí jiù zài yǎnqián.",
                "tone_numbers": "2,4,1,1,1,1,5,1,3,4,2,2,2,4,4,3,2",
                "natural_vi": "Học cách trân trọng sự ấm áp bên cạnh, hạnh phúc thật ra ở ngay trước mắt."
            }
        }
    },
]

EXTRA_SOURCES = [
    (
        "Giáo trình chuẩn HSK 4 – Tập 1 (《HSK标准教程 4上》 · Đầy đủ 10 bài)",
        "Bám sát 100% cấu trúc & mạch kiến thức giáo trình chuẩn HSK 4 Tập 1",
        TEXTBOOK_URL,
        "Trọn bộ 10 bài (Bài 1–10): Khởi động (热身), đủ 50 Bài khóa (课文一~五) kèm câu hỏi đọc hiểu, 313 Từ mới chuẩn sách giáo khoa (生词), 50 Chú thích ngữ pháp & Phân biệt từ cận nghĩa (注释 & 比一比 + 练一练), 40 nhóm Từ ghép cố định (词语搭配) và 10 bài Văn hóa (文化).",
    ),
    (
        "Complete HSK Vocabulary (drkameleon — HSK 2.0 & HSK 3.0 GF0025-2021)",
        "MIT / Open Data (CC BY-SA 4.0 cho dữ liệu dẫn xuất CC-CEDICT)",
        "https://github.com/drkameleon/complete-hsk-vocabulary",
        "Toàn bộ danh sách từ vựng chuẩn HSK 1–4 (598 từ HSK 4 2.0 & 972 từ HSK 4 3.0), pinyin, bộ thủ, tần suất.",
    ),
    (
        "Xue-Hanzi / CVDICT / Unicode Unihan (kVietnamese)",
        "CC BY-SA 4.0 & Unicode License",
        "https://github.com/phucbm/xue-hanzi",
        "Nghĩa tiếng Việt hiện đại và âm Hán Việt chuẩn cho toàn bộ kho từ vựng HSK 1–4.",
    ),
    (
        "Make Me a Hanzi / Hanzi Writer Data",
        "Arphic Public License (APL)",
        "https://github.com/skishore/makemeahanzi",
        "Dữ liệu vector thứ tự nét bút thuận (strokes & medians) cho luyện viết chữ Hán Ô Điền tự cách.",
    ),
]

HSK4_GRAMMAR = [
    {
        "unit_no": 1,
        "pattern": "不但……，而且……",
        "pinyin": "búdàn..., érqiě...",
        "category": "Liên từ tăng tiến",
        "formula": "Chủ ngữ + 不但 + A，而且 + B (cùng chủ ngữ: 不但 đứng sau chủ ngữ)",
        "explanation_vi": "Không những... mà còn... — dùng để bổ sung ý mạnh hơn cho vế trước.",
        "vi_trap": "Lưu ý vị trí chủ ngữ: Nếu 2 vế CÙNG chủ ngữ thì Chủ ngữ đứng TRƯỚC 不但 (他不但聪明，而且努力). Nếu KHÁC chủ ngữ thì 不但 đứng đầu câu!",
        "example_zh": "他不但汉语说得好，而且写得也很快。",
        "example_py": "Tā búdàn Hànyǔ shuō de hǎo, érqiě xiě de yě hěn kuài.",
        "example_vi": "Anh ấy không những nói tiếng Trung giỏi mà viết cũng rất nhanh.",
        "chunks": [
            {"text": "他", "pinyin": "Tā", "tone_numbers": "1", "gloss_xuoi": "anh ấy", "role": "S"},
            {"text": "不但", "pinyin": "búdàn", "tone_numbers": "2,4", "gloss_xuoi": "không những", "role": "ADV"},
            {"text": "汉语说得好，", "pinyin": "Hànyǔ shuō de hǎo,", "tone_numbers": "4,3,1,5,3", "gloss_xuoi": "tiếng Trung nói rất giỏi,", "role": "V"},
            {"text": "而且", "pinyin": "érqiě", "tone_numbers": "2,3", "gloss_xuoi": "mà còn", "role": "ADV"},
            {"text": "写得也很快。", "pinyin": "xiě de yě hěn kuài.", "tone_numbers": "3,5,3,3,4", "gloss_xuoi": "viết cũng rất nhanh.", "role": "C"},
        ],
    },
    {
        "unit_no": 1,
        "pattern": "虽然……，但是……",
        "pinyin": "suīrán..., dànshì...",
        "category": "Liên từ chuyển ngoặt",
        "formula": "虽然 + Tình huống A，但是 + Kết quả trái ngược B",
        "explanation_vi": "Tuy rằng... nhưng... — cực kỳ thông dụng trong Đọc hiểu và Viết HSK 4.",
        "vi_trap": "Tiếng Việt có thể bỏ 'nhưng', còn tiếng Trung trong văn viết HSK 4 hầu như luôn giữ cặp 虽然...但是 (hoặc 可/却) đi cùng nhau.",
        "example_zh": "虽然工作很忙，但是他每天都坚持锻炼。",
        "example_py": "Suīrán gōngzuò hěn máng, dànshì tā měitiān dōu jiānchí duànliàn.",
        "example_vi": "Tuy công việc rất bận nhưng ngày nào anh ấy cũng kiên trì tập thể dục.",
        "chunks": [
            {"text": "虽然", "pinyin": "Suīrán", "tone_numbers": "1,2", "gloss_xuoi": "tuy rằng", "role": "ADV"},
            {"text": "工作很忙，", "pinyin": "gōngzuò hěn máng,", "tone_numbers": "1,4,3,2", "gloss_xuoi": "công việc rất bận,", "role": "S"},
            {"text": "但是", "pinyin": "dànshì", "tone_numbers": "4,4", "gloss_xuoi": "nhưng", "role": "ADV"},
            {"text": "他每天都", "pinyin": "tā měitiān dōu", "tone_numbers": "1,3,1,1", "gloss_xuoi": "anh ấy mỗi ngày đều", "role": "T"},
            {"text": "坚持锻炼。", "pinyin": "jiānchí duànliàn.", "tone_numbers": "1,2,4,4", "gloss_xuoi": "kiên trì rèn luyện.", "role": "V"},
        ],
    },
    {
        "unit_no": 2,
        "pattern": "只要……，就……",
        "pinyin": "zhǐyào..., jiù...",
        "category": "Điều kiện đủ",
        "formula": "只要 + Điều kiện A，(Chủ ngữ) + 就 + Kết quả B",
        "explanation_vi": "Chỉ cần A là sẽ B (điều kiện dễ đạt, đủ để xảy ra kết quả).",
        "vi_trap": "Đừng nhầm với 只有……才 (Chỉ có... mới — điều kiện duy nhất, khắt khe hơn)!",
        "example_zh": "只要每天练习二十分钟，听力就会提高。",
        "example_py": "Zhǐyào měitiān liànxí èrshí fēnzhōng, tīnglì jiù huì tígāo.",
        "example_vi": "Chỉ cần luyện tập 20 phút mỗi ngày là kỹ năng nghe sẽ tiến bộ.",
        "chunks": [
            {"text": "只要", "pinyin": "Zhǐyào", "tone_numbers": "3,4", "gloss_xuoi": "chỉ cần", "role": "ADV"},
            {"text": "每天练习二十分钟，", "pinyin": "měitiān liànxí èrshí fēnzhōng,", "tone_numbers": "3,1,4,2,4,2,1,1", "gloss_xuoi": "mỗi ngày luyện 20 phút,", "role": "T"},
            {"text": "听力", "pinyin": "tīnglì", "tone_numbers": "1,4", "gloss_xuoi": "khả năng nghe", "role": "S"},
            {"text": "就会", "pinyin": "jiù huì", "tone_numbers": "4,4", "gloss_xuoi": "thì sẽ", "role": "ADV"},
            {"text": "提高。", "pinyin": "tígāo.", "tone_numbers": "2,1", "gloss_xuoi": "nâng cao.", "role": "V"},
        ],
    },
    {
        "unit_no": 2,
        "pattern": "只有……，才……",
        "pinyin": "zhǐyǒu..., cái...",
        "category": "Điều kiện duy nhất",
        "formula": "只有 + Điều kiện bắt buộc A，(Chủ ngữ) + 才 + Kết quả B",
        "explanation_vi": "Chỉ có A thì mới B — nhấn mạnh điều kiện duy nhất không thể thiếu.",
        "vi_trap": "Luôn ghép 只有 với 才 (KHÔNG ghép với 就!). Trong đề Đọc Phần 1 HSK 4 rất hay bẫy cặp 只要/就 vs 只有/才.",
        "example_zh": "只有认真准备，才能通过这次面试。",
        "example_py": "Zhǐyǒu rènzhēn zhǔnbèi, cái néng tōngguò zhè cì miànshì.",
        "example_vi": "Chỉ có chuẩn bị nghiêm túc mới có thể vượt qua buổi phỏng vấn lần này.",
        "chunks": [
            {"text": "只有", "pinyin": "Zhǐyǒu", "tone_numbers": "3,3", "gloss_xuoi": "chỉ có", "role": "ADV"},
            {"text": "认真准备，", "pinyin": "rènzhēn zhǔnbèi,", "tone_numbers": "4,1,3,4", "gloss_xuoi": "nghiêm túc chuẩn bị,", "role": "V"},
            {"text": "才能", "pinyin": "cái néng", "tone_numbers": "2,2", "gloss_xuoi": "mới có thể", "role": "ADV"},
            {"text": "通过", "pinyin": "tōngguò", "tone_numbers": "1,4", "gloss_xuoi": "vượt qua", "role": "V"},
            {"text": "这次面试。", "pinyin": "zhè cì miànshì.", "tone_numbers": "4,4,4,4", "gloss_xuoi": "buổi phỏng vấn này.", "role": "O"},
        ],
    },
    {
        "unit_no": 3,
        "pattern": "无论……，都……",
        "pinyin": "wúlùn..., dōu...",
        "category": "Điều kiện không đổi",
        "formula": "无论 + (多么/什么/怎么/A还是B)，Chủ ngữ + 都/也 + Kết quả",
        "explanation_vi": "Bất kể... đều... — kết quả không thay đổi dù hoàn cảnh thế nào.",
        "vi_trap": "Sau 无论 BẮT BUỘC có yếu tố nghi vấn (什么, 哪儿, 多么) hoặc lựa chọn (A还是B), và vế sau phải có 都 hoặc 也!",
        "example_zh": "无论遇到什么困难，我们都要保持冷静。",
        "example_py": "Wúlùn yùdào shénme kùnnan, wǒmen dōu yào bǎochí lěngjìng.",
        "example_vi": "Bất kể gặp khó khăn gì, chúng ta đều phải giữ bình tĩnh.",
        "chunks": [
            {"text": "无论", "pinyin": "Wúlùn", "tone_numbers": "2,4", "gloss_xuoi": "bất kể", "role": "ADV"},
            {"text": "遇到什么困难，", "pinyin": "yùdào shénme kùnnan,", "tone_numbers": "4,4,2,5,4,5", "gloss_xuoi": "gặp khó khăn gì,", "role": "V"},
            {"text": "我们", "pinyin": "wǒmen", "tone_numbers": "3,5", "gloss_xuoi": "chúng ta", "role": "S"},
            {"text": "都要", "pinyin": "dōu yào", "tone_numbers": "1,4", "gloss_xuoi": "đều phải", "role": "ADV"},
            {"text": "保持冷静。", "pinyin": "bǎochí lěngjìng.", "tone_numbers": "3,2,3,4", "gloss_xuoi": "giữ bình tĩnh.", "role": "V"},
        ],
    },
    {
        "unit_no": 4,
        "pattern": "即使……，也……",
        "pinyin": "jíshǐ..., yě...",
        "category": "Giả thiết nhượng bộ",
        "formula": "即使 + Giả thiết cực đoan A，(Chủ ngữ) + 也 + Kết quả B",
        "explanation_vi": "Cho dù / Ngay cả khi A đi nữa thì vẫn B (giả định chưa xảy ra).",
        "vi_trap": "Phân biệt: 虽然 (sự thật đã xảy ra) vs 即使 (giả thiết 'cho dù có xảy ra đi nữa').",
        "example_zh": "即使明天下大雨，我也要按时去上课。",
        "example_py": "Jíshǐ míngtiān xià dàyǔ, wǒ yě yào ànshí qù shàngkè.",
        "example_vi": "Cho dù ngày mai trời mưa to, tôi vẫn sẽ đi học đúng giờ.",
        "chunks": [
            {"text": "即使", "pinyin": "Jíshǐ", "tone_numbers": "2,3", "gloss_xuoi": "cho dù", "role": "ADV"},
            {"text": "明天下大雨，", "pinyin": "míngtiān xià dàyǔ,", "tone_numbers": "2,1,4,4,3", "gloss_xuoi": "ngày mai mưa to,", "role": "T"},
            {"text": "我也", "pinyin": "wǒ yě", "tone_numbers": "3,3", "gloss_xuoi": "tôi vẫn", "role": "S"},
            {"text": "要按时", "pinyin": "yào ànshí", "tone_numbers": "4,4,2", "gloss_xuoi": "phải đúng giờ", "role": "ADV"},
            {"text": "去上课。", "pinyin": "qù shàngkè.", "tone_numbers": "4,4,4", "gloss_xuoi": "đi lên lớp.", "role": "V"},
        ],
    },
    {
        "unit_no": 5,
        "pattern": "既然……，就……",
        "pinyin": "jìrán..., jiù...",
        "category": "Suy luận từ sự thật",
        "formula": "既然 + Sự thật đã rõ A，(Chủ ngữ) + 就 + Đề nghị / Kết luận B",
        "explanation_vi": "Đã... (sự thật rồi) thì... — dùng để suy ra quyết định hợp lý.",
        "vi_trap": "Khác với 因为 (giải thích nguyên nhân chung), 既然 dùng khi CẢ HAI NGƯỜI đều đã biết sự việc A rồi.",
        "example_zh": "既然你已经决定了，就勇敢去做吧。",
        "example_py": "Jìrán nǐ yǐjīng juédìng le, jiù yǒnggǎn qù zuò ba.",
        "example_vi": "Đã lỡ quyết định rồi thì bạn cứ dũng cảm làm đi nhé.",
        "chunks": [
            {"text": "既然", "pinyin": "Jìrán", "tone_numbers": "4,2", "gloss_xuoi": "đã (rồi)", "role": "ADV"},
            {"text": "你已经决定了，", "pinyin": "nǐ yǐjīng juédìng le,", "tone_numbers": "3,3,1,2,4,5", "gloss_xuoi": "bạn đã quyết định rồi,", "role": "S"},
            {"text": "就", "pinyin": "jiù", "tone_numbers": "4", "gloss_xuoi": "thì", "role": "ADV"},
            {"text": "勇敢", "pinyin": "yǒnggǎn", "tone_numbers": "3,3", "gloss_xuoi": "dũng cảm", "role": "ADV"},
            {"text": "去做吧。", "pinyin": "qù zuò ba.", "tone_numbers": "4,4,5", "gloss_xuoi": "đi làm nhé.", "role": "V"},
        ],
    },
    {
        "unit_no": 6,
        "pattern": "尽管……，还是/却……",
        "pinyin": "jǐnguǎn..., háishì/què...",
        "category": "Nhượng bộ trang trọng",
        "formula": "尽管 + Thực tế A，Chủ ngữ + 还是 / 却 + Kết quả B",
        "explanation_vi": "Mặc dù... nhưng vẫn... — tương tự 虽然 nhưng sắc thái văn viết HSK 4 rõ hơn.",
        "vi_trap": "Phó từ 却 luôn đứng SAU chủ ngữ (他却没有放弃), không đứng trước chủ ngữ như 但是!",
        "example_zh": "尽管路很远，大家还是准时到达了。",
        "example_py": "Jǐnguǎn lù hěn yuǎn, dàjiā háishì zhǔnshí dàodá le.",
        "example_vi": "Mặc dù đường rất xa nhưng mọi người vẫn đến nơi đúng giờ.",
        "chunks": [
            {"text": "尽管", "pinyin": "Jǐnguǎn", "tone_numbers": "3,3", "gloss_xuoi": "mặc dù", "role": "ADV"},
            {"text": "路很远，", "pinyin": "lù hěn yuǎn,", "tone_numbers": "4,3,3", "gloss_xuoi": "đường rất xa,", "role": "S"},
            {"text": "大家", "pinyin": "dàjiā", "tone_numbers": "4,1", "gloss_xuoi": "mọi người", "role": "S"},
            {"text": "还是", "pinyin": "háishì", "tone_numbers": "2,4", "gloss_xuoi": "vẫn", "role": "ADV"},
            {"text": "准时到达了。", "pinyin": "zhǔnshí dàodá le.", "tone_numbers": "3,2,4,2,5", "gloss_xuoi": "đúng giờ đến nơi rồi.", "role": "V"},
        ],
    },
    {
        "unit_no": 7,
        "pattern": "来得及 / 来不及",
        "pinyin": "láidejí / láibují",
        "category": "Bổ ngữ khả năng",
        "formula": "Chủ ngữ + 来得及 (kịp) / 来不及 (không kịp) + [Động từ]",
        "explanation_vi": "Kịp giờ / Không kịp giờ làm việc gì — xuất hiện dày đặc trong đề Nghe HSK 4!",
        "vi_trap": "Chú ý nghe 1 âm tiết quyết định giữa 得 (kịp) và 不 (không kịp) khi tốc độ nói nhanh!",
        "example_zh": "现在出发，我们应该还来得及赶上火车。",
        "example_py": "Xiànzài chūfā, wǒmen yīnggāi hái láidejí gǎnshàng huǒchē.",
        "example_vi": "Xuất phát ngay bây giờ thì chắc chúng ta vẫn kịp chuyến tàu hỏa.",
        "chunks": [
            {"text": "现在出发，", "pinyin": "Xiànzài chūfā,", "tone_numbers": "4,4,1,1", "gloss_xuoi": "bây giờ xuất phát,", "role": "T"},
            {"text": "我们", "pinyin": "wǒmen", "tone_numbers": "3,5", "gloss_xuoi": "chúng ta", "role": "S"},
            {"text": "应该还来得及", "pinyin": "yīnggāi hái láidejí", "tone_numbers": "1,1,2,2,5,2", "gloss_xuoi": "chắc vẫn kịp", "role": "ADV"},
            {"text": "赶上", "pinyin": "gǎnshàng", "tone_numbers": "3,4", "gloss_xuoi": "bắt kịp", "role": "V"},
            {"text": "火车。", "pinyin": "huǒchē.", "tone_numbers": "3,1", "gloss_xuoi": "tàu hỏa.", "role": "O"},
        ],
    },
    {
        "unit_no": 8,
        "pattern": "难道……吗？",
        "pinyin": "nándào... ma?",
        "category": "Câu hỏi tu từ",
        "formula": "难道 + [Câu trần thuật] + 吗？",
        "explanation_vi": "Lẽ nào... sao? Chẳng lẽ... à? — dùng để nhấn mạnh sự ngạc nhiên hoặc phản bác.",
        "vi_trap": "Câu 难道 KHÔNG dùng để hỏi lấy thông tin! Trong đề Nghe HSK 4, câu '难道你不喜欢吗？' mang nghĩa 'Chẳng lẽ bạn không thích?' (= Bạn thích chứ!).",
        "example_zh": "这件事这么重要，难道你忘了吗？",
        "example_py": "Zhè jiàn shì zhème zhòngyào, nándào nǐ wàng le ma?",
        "example_vi": "Chuyện này quan trọng như vậy, lẽ nào bạn quên rồi sao?",
        "chunks": [
            {"text": "这件事", "pinyin": "Zhè jiàn shì", "tone_numbers": "4,4,4", "gloss_xuoi": "việc này", "role": "S"},
            {"text": "这么重要，", "pinyin": "zhème zhòngyào,", "tone_numbers": "4,5,4,4", "gloss_xuoi": "quan trọng thế,", "role": "C"},
            {"text": "难道", "pinyin": "nándào", "tone_numbers": "2,4", "gloss_xuoi": "lẽ nào", "role": "ADV"},
            {"text": "你忘了", "pinyin": "nǐ wàng le", "tone_numbers": "3,4,5", "gloss_xuoi": "bạn quên rồi", "role": "V"},
            {"text": "吗？", "pinyin": "ma?", "tone_numbers": "5", "gloss_xuoi": "sao?", "role": "C"},
        ],
    },
    {
        "unit_no": 9,
        "pattern": "不得不",
        "pinyin": "bùdébù",
        "category": "Phủ định kép",
        "formula": "Chủ ngữ + 不得不 + [Động từ]",
        "explanation_vi": "Không thể không / Đành phải — thể hiện tình thế bắt buộc, không có lựa chọn khác.",
        "vi_trap": "Phủ định kép = Khẳng định mạnh! Nhớ nghĩa là 'đành phải làm', không phải 'không được làm'.",
        "example_zh": "因为突然生病，他不得不取消了旅行计划。",
        "example_py": "Yīnwèi tūrán shēngbìng, tā bùdébù qǔxiāo le lǚxíng jìhuà.",
        "example_vi": "Vì bất ngờ bị ốm, anh ấy đành phải hủy kế hoạch du lịch.",
        "chunks": [
            {"text": "因为突然生病，", "pinyin": "Yīnwèi tūrán shēngbìng,", "tone_numbers": "1,4,1,2,1,4", "gloss_xuoi": "vì đột nhiên ốm,", "role": "ADV"},
            {"text": "他", "pinyin": "tā", "tone_numbers": "1", "gloss_xuoi": "anh ấy", "role": "S"},
            {"text": "不得不", "pinyin": "bùdébù", "tone_numbers": "4,2,4", "gloss_xuoi": "đành phải", "role": "ADV"},
            {"text": "取消了", "pinyin": "qǔxiāo le", "tone_numbers": "3,1,5", "gloss_xuoi": "hủy bỏ rồi", "role": "V"},
            {"text": "旅行计划。", "pinyin": "lǚxíng jìhuà.", "tone_numbers": "3,2,4,4", "gloss_xuoi": "kế hoạch du lịch.", "role": "O"},
        ],
    },
    {
        "unit_no": 10,
        "pattern": "通过……",
        "pinyin": "tōngguò...",
        "category": "Giới từ phương tiện",
        "formula": "通过 + [Cách thức / Quá trình]，Chủ ngữ + [Kết quả]",
        "explanation_vi": "Thông qua... (đạt được kết quả gì) — cực phổ biến ở đoạn văn Đọc & Viết HSK 4.",
        "vi_trap": "Cẩn thận lỗi thiếu chủ ngữ! Sai: 通过学习，让我提高 → Đúng: 通过学习，我提高了 (chỉ giữ 1 chủ ngữ).",
        "example_zh": "通过这次交流，我们互相了解了很多。",
        "example_py": "Tōngguò zhè cì jiāoliú, wǒmen hùxiāng liǎojiě le hěn duō.",
        "example_vi": "Thông qua buổi giao lưu lần này, chúng tôi hiểu nhau hơn rất nhiều.",
        "chunks": [
            {"text": "通过这次交流，", "pinyin": "Tōngguò zhè cì jiāoliú,", "tone_numbers": "1,4,4,4,1,2", "gloss_xuoi": "thông qua lần giao lưu này,", "role": "ADV"},
            {"text": "我们", "pinyin": "wǒmen", "tone_numbers": "3,5", "gloss_xuoi": "chúng tôi", "role": "S"},
            {"text": "互相", "pinyin": "hùxiāng", "tone_numbers": "4,1", "gloss_xuoi": "lẫn nhau", "role": "ADV"},
            {"text": "了解了", "pinyin": "liǎojiě le", "tone_numbers": "3,3,5", "gloss_xuoi": "hiểu rõ rồi", "role": "V"},
            {"text": "很多。", "pinyin": "hěn duō.", "tone_numbers": "3,1", "gloss_xuoi": "rất nhiều.", "role": "C"},
        ],
    },
    {
        "unit_no": 11,
        "pattern": "与其……，不如……",
        "pinyin": "yǔqí..., bùrú...",
        "category": "So sánh lựa chọn",
        "formula": "与其 + Lựa chọn kém hơn A，不如 + Lựa chọn tốt hơn B",
        "explanation_vi": "Thà... còn hơn... / Thay vì A thì chi bằng B.",
        "vi_trap": "Nhớ rõ vế SAU 不如 mới là phương án người nói KHUYÊN LÀM!",
        "example_zh": "与其在家担心，不如马上开始行动。",
        "example_py": "Yǔqí zài jiā dānxīn, bùrú mǎshàng kāishǐ xíngdòng.",
        "example_vi": "Thay vì ở nhà lo lắng, chi bằng bắt đầu hành động ngay đi.",
        "chunks": [
            {"text": "与其", "pinyin": "Yǔqí", "tone_numbers": "3,2", "gloss_xuoi": "thay vì", "role": "ADV"},
            {"text": "在家担心，", "pinyin": "zài jiā dānxīn,", "tone_numbers": "4,1,1,1", "gloss_xuoi": "ở nhà lo lắng,", "role": "P"},
            {"text": "不如", "pinyin": "bùrú", "tone_numbers": "4,2", "gloss_xuoi": "chi bằng", "role": "ADV"},
            {"text": "马上", "pinyin": "mǎshàng", "tone_numbers": "3,4", "gloss_xuoi": "lập tức", "role": "T"},
            {"text": "开始行动。", "pinyin": "kāishǐ xíngdòng.", "tone_numbers": "1,3,2,4", "gloss_xuoi": "bắt đầu hành động.", "role": "V"},
        ],
    },
    {
        "unit_no": 12,
        "pattern": "连……也/都……",
        "pinyin": "lián... yě/dōu...",
        "category": "Nhấn mạnh mức độ",
        "formula": "Chủ ngữ + 连 + [Trường hợp cực đoan nhất] + 也/都 + [Vị ngữ]",
        "explanation_vi": "Ngay cả... cũng... — nhấn mạnh ví dụ rõ nhất để suy ra toàn bộ.",
        "vi_trap": "Trật tự ngược tiếng Việt nếu đối tượng là tân ngữ: 'Tôi ngay cả cơm cũng chưa ăn' → 我连饭都没吃.",
        "example_zh": "他太忙了，连午饭都来不及吃。",
        "example_py": "Tā tài máng le, lián wǔfàn dōu láibují chī.",
        "example_vi": "Anh ấy bận quá, ngay cả cơm trưa cũng không kịp ăn.",
        "chunks": [
            {"text": "他太忙了，", "pinyin": "Tā tài máng le,", "tone_numbers": "1,4,2,5", "gloss_xuoi": "anh ấy quá bận rồi,", "role": "S"},
            {"text": "连午饭", "pinyin": "lián wǔfàn", "tone_numbers": "2,3,4", "gloss_xuoi": "ngay cả cơm trưa", "role": "O"},
            {"text": "都", "pinyin": "dōu", "tone_numbers": "1", "gloss_xuoi": "cũng", "role": "ADV"},
            {"text": "来不及", "pinyin": "láibují", "tone_numbers": "2,4,2", "gloss_xuoi": "không kịp", "role": "ADV"},
            {"text": "吃。", "pinyin": "chī.", "tone_numbers": "1", "gloss_xuoi": "ăn.", "role": "V"},
        ],
    },
]

SKILL_ITEMS = [
    # ========== 1. NGHE (LISTENING — 听力 HSK 4) ==========
    {
        "skill": "listening", "subtype": "tf", "unit_no": 1, "hsk_level": 4,
        "title": "HSK 4 Phần 1 · Đúng hay Sai #1",
        "data": {
            "audio_zh": "小王不但工作非常认真，而且总是乐意帮助新同事，所以大家都很喜欢他。",
            "audio_py": "Xiǎo Wáng búdàn gōngzuò fēicháng rènzhēn, érqiě zǒngshì lèyì bāngzhù xīn tóngshì, suǒyǐ dàjiā dōu hěn xǐhuan tā.",
            "audio_vi": "Tiểu Vương không những làm việc cực kỳ nghiêm túc mà còn luôn sẵn lòng giúp đồng nghiệp mới, nên ai cũng rất quý anh ấy.",
            "statement_zh": "★ 大家很喜欢小王。",
            "statement_vi": "Mọi người rất thích Tiểu Vương.",
            "is_true": True,
            "explain_vi": "Chính xác! Chú ý cụm kết quả '所以大家都很喜欢他' (vì vậy ai cũng rất thích anh ấy)."
        }
    },
    {
        "skill": "listening", "subtype": "tf", "unit_no": 2, "hsk_level": 4,
        "title": "HSK 4 Phần 1 · Đúng hay Sai #2",
        "data": {
            "audio_zh": "今天的会议原本定在上午九点，但是因为经理的航班推迟了，所以改到了下午两点。",
            "audio_py": "Jīntiān de huìyì yuánběn dìng zài shàngwǔ jiǔ diǎn, dànshì yīnwèi jīnglǐ de hángbān tuīchí le, suǒyǐ gǎi dào le xiàwǔ liǎng diǎn.",
            "audio_vi": "Cuộc họp hôm nay vốn định 9 giờ sáng, nhưng vì chuyến bay của giám đốc bị hoãn nên đổi sang 2 giờ chiều.",
            "statement_zh": "★ 会议在上午九点开始。",
            "statement_vi": "Cuộc họp bắt đầu lúc 9 giờ sáng.",
            "is_true": False,
            "explain_vi": "Sai! Bẫy kinh điển HSK 4: 9 giờ chỉ là lịch CŨ (原本), sau từ '但是' đã đổi thành 下午两点 (2 giờ chiều)."
        }
    },
    {
        "skill": "listening", "subtype": "tf", "unit_no": 5, "hsk_level": 4,
        "title": "HSK 4 Phần 1 · Đúng hay Sai #3",
        "data": {
            "audio_zh": "很多人以为喝咖啡能让人更有精神，其实如果晚上喝太多，反而会影响睡眠质量。",
            "audio_py": "Hěn duō rén yǐwéi hē kāfēi néng ràng rén gèng yǒu jīngshén, qíshí rúguǒ wǎnshang hē tài duō, fǎn'ér huì yǐngxiǎng shuìmián zhìliàng.",
            "audio_vi": "Nhiều người tưởng uống cà phê giúp tỉnh táo hơn, thật ra nếu buổi tối uống nhiều quá ngược lại sẽ ảnh hưởng chất lượng giấc ngủ.",
            "statement_zh": "★ 晚上喝太多咖啡对睡眠不好。",
            "statement_vi": "Buổi tối uống quá nhiều cà phê không tốt cho giấc ngủ.",
            "is_true": True,
            "explain_vi": "Đúng! '影响睡眠质量' (ảnh hưởng chất lượng giấc ngủ) đồng nghĩa với '对睡眠不好'."
        }
    },
    {
        "skill": "listening", "subtype": "dialogue_mcq", "unit_no": 2, "hsk_level": 4,
        "title": "HSK 4 Phần 2 · Hội thoại ngắn #1",
        "data": {
            "turns": [
                {"speaker": "Nữ", "zh": "你这次面试感觉怎么样？紧张吗？", "py": "Nǐ zhè cì miànshì gǎnjué zěnmeyàng? Jǐnzhāng ma?", "vi": "Buổi phỏng vấn lần này bạn thấy thế nào? Có hồi hộp không?"},
                {"speaker": "Nam", "zh": "刚开始有点紧张，后来聊得很顺利，经理说下周一给我通知。", "py": "Gāng kāishǐ yǒudiǎn jǐnzhāng, hòulái liáo de hěn shùnlì, jīnglǐ shuō xià zhōuyī gěi wǒ tōngzhī.", "vi": "Lúc đầu hơi hồi hộp, sau nói chuyện rất suôn sẻ, giám đốc bảo thứ Hai tuần sau báo kết quả."}
            ],
            "question_zh": "关于男的，可以知道什么？",
            "question_vi": "Về người nam, ta có thể biết điều gì?",
            "options": [
                "A. 面试一直很紧张 (Suốt buổi phỏng vấn đều rất căng thẳng)",
                "B. 面试进行得比较顺利 (Buổi phỏng vấn diễn ra khá suôn sẻ)",
                "C. 他已经收到录取通知了 (Anh ấy đã nhận giấy báo trúng tuyển rồi)",
                "D. 他不想去这家公司 (Anh ấy không muốn vào công ty này)"
            ],
            "correct_idx": 1,
            "explain_vi": "Người nam nói '后来聊得很顺利' (sau đó trò chuyện rất suôn sẻ), và thứ Hai tuần sau mới có thông báo."
        }
    },
    {
        "skill": "listening", "subtype": "dialogue_mcq", "unit_no": 7, "hsk_level": 4,
        "title": "HSK 4 Phần 2 · Hội thoại ngắn #2",
        "data": {
            "turns": [
                {"speaker": "Nam", "zh": "已经七点半了，咱们坐地铁去机场吧，开车怕堵车来不及。", "py": "Yǐjīng qī diǎn bàn le, zánmen zuò dìtiě qù jīchǎng ba, kāichē pà dǔchē láibují.", "vi": "7 rưỡi rồi, tụi mình đi tàu điện ngầm ra sân bay đi, lái xe sợ tắc đường không kịp."},
                {"speaker": "Nữ", "zh": "好主意，地铁既快又准时，走吧！", "py": "Hǎo zhǔyi, dìtiě jì kuài yòu zhǔnshí, zǒu ba!", "vi": "Ý kiến hay đấy, tàu điện ngầm vừa nhanh vừa đúng giờ, đi thôi!"}
            ],
            "question_zh": "他们打算怎么去机场？",
            "question_vi": "Họ dự định đi sân bay bằng cách nào?",
            "options": [
                "A. 开车 (Lái xe ô tô)",
                "B. 坐出租车 (Đi taxi)",
                "C. 坐地铁 (Đi tàu điện ngầm)",
                "D. 坐公共汽车 (Đi xe buýt)"
            ],
            "correct_idx": 2,
            "explain_vi": "Nghe từ khóa '坐地铁' (đi tàu điện ngầm) và người nữ đồng ý '好主意' (ý hay đấy)."
        }
    },
    {
        "skill": "listening", "subtype": "dialogue_mcq", "unit_no": 4, "hsk_level": 4,
        "title": "HSK 4 Phần 2 · Hội thoại ngắn #3",
        "data": {
            "turns": [
                {"speaker": "Nữ", "zh": "你的汉语进步真快，平时是怎么练习的？", "py": "Nǐ de Hànyǔ jìnbù zhēn kuài, píngshí shì zěnme liànxí de?", "vi": "Tiếng Trung của bạn tiến bộ nhanh thật, bình thường bạn luyện thế nào?"},
                {"speaker": "Nam", "zh": "我每天早上听二十分钟中文广播，遇到不懂的词就记在笔记本上。", "py": "Wǒ měitiān zǎoshang tīng èrshí fēnzhōng Zhōngwén guǎngbō, yùdào bù dǒng de cí jiù jì zài bǐjìběn shàng.", "vi": "Sáng nào mình cũng nghe 20 phút radio tiếng Trung, gặp từ không hiểu thì ghi vào sổ tay."}
            ],
            "question_zh": "男的每天早上做什么？",
            "question_vi": "Người nam làm gì vào mỗi buổi sáng?",
            "options": [
                "A. 看中文电影 (Xem phim Trung Quốc)",
                "B. 听中文广播 (Nghe radio tiếng Trung)",
                "C. 写中文日记 (Viết nhật ký tiếng Trung)",
                "D. 去图书馆看书 (Đến thư viện đọc sách)"
            ],
            "correct_idx": 1,
            "explain_vi": "Bắt cụm '每天早上听二十分钟中文广播' (mỗi sáng nghe 20 phút phát thanh tiếng Trung)."
        }
    },

    # ========== 2. NÓI (SPEAKING — HSKK TRUNG CẤP) ==========
    {
        "skill": "speaking", "subtype": "repeat", "unit_no": 1, "hsk_level": 4,
        "title": "HSKK Phần 1 · Nghe & Nhắc lại #1",
        "data": {
            "hanzi": "只要每天坚持练习，你的汉语水平一定会提高。",
            "pinyin": "Zhǐyào měitiān jiānchí liànxí, nǐ de Hànyǔ shuǐpíng yīdìng huì tígāo.",
            "tone_numbers": "3,4,3,1,1,2,4,2,3,5,4,3,3,2,1,4,4,2,1",
            "natural_vi": "Chỉ cần mỗi ngày kiên trì luyện tập, trình độ tiếng Trung của bạn nhất định sẽ tiến bộ.",
            "tip_vi": "Ngắt hơi nhẹ sau dấu phẩy, nhấn rõ cặp 只要……一定……"
        }
    },
    {
        "skill": "speaking", "subtype": "repeat", "unit_no": 2, "hsk_level": 4,
        "title": "HSKK Phần 1 · Nghe & Nhắc lại #2",
        "data": {
            "hanzi": "虽然这次任务很困难，但是我们按时完成了。",
            "pinyin": "Suīrán zhè cì rènwu hěn kùnnan, dànshì wǒmen ànshí wánchéng le.",
            "tone_numbers": "1,2,4,4,4,5,3,4,5,4,4,3,5,4,2,2,2,5",
            "natural_vi": "Tuy nhiệm vụ lần này rất khó khăn nhưng chúng tôi đã hoàn thành đúng hạn.",
            "tip_vi": "Đọc dứt khoát thanh 4 ở 这, 次, 任, 困, 但, 按."
        }
    },
    {
        "skill": "speaking", "subtype": "repeat", "unit_no": 6, "hsk_level": 4,
        "title": "HSKK Phần 1 · Nghe & Nhắc lại #3",
        "data": {
            "hanzi": "通过这次旅行，我不仅看到了美景，还交了很多新朋友。",
            "pinyin": "Tōngguò zhè cì lǚxíng, wǒ bùjǐn kàndào le měijǐng, hái jiāo le hěn duō xīn péngyou.",
            "tone_numbers": "1,4,4,4,3,2,3,4,3,4,4,5,3,3,2,1,5,3,1,1,2,5",
            "natural_vi": "Thông qua chuyến du lịch này, tôi không chỉ ngắm cảnh đẹp mà còn kết thêm nhiều bạn mới.",
            "tip_vi": "Lưu ý biến điệu thanh 3 ở 美景 (méijǐng) và 很多 (hěn duō)."
        }
    },
    {
        "skill": "speaking", "subtype": "qa", "unit_no": 4, "hsk_level": 4,
        "title": "HSKK Phần 3 · Trả lời câu hỏi mở #1",
        "data": {
            "question_zh": "你觉得学习一门外语最重要的方法是什么？",
            "question_py": "Nǐ juéde xuéxí yī mén wàiyǔ zuì zhòngyào de fāngfǎ shì shénme?",
            "question_vi": "Bạn thấy phương pháp quan trọng nhất để học một ngoại ngữ là gì?",
            "keywords": ["坚持 (kiên trì)", "练习 (luyện tập)", "只要……就……", "提高 (nâng cao)", "习惯 (thói quen)"],
            "sample_zh": "我觉得学习外语最重要的是养成每天练习的习惯。只要每天听和说二十分钟，语感就会慢慢提高。",
            "sample_py": "Wǒ juéde xuéxí wàiyǔ zuì zhòngyào de shì yǎngchéng měitiān liànxí de xíguàn. Zhǐyào měitiān tīng hé shuō èrshí fēnzhōng, yǔgǎn jiù huì mànmàn tígāo.",
            "sample_vi": "Mình thấy quan trọng nhất khi học ngoại ngữ là hình thành thói quen luyện tập mỗi ngày. Chỉ cần nghe và nói 20 phút mỗi ngày, cảm giác ngôn ngữ sẽ dần tiến bộ."
        }
    },
    {
        "skill": "speaking", "subtype": "qa", "unit_no": 5, "hsk_level": 4,
        "title": "HSKK Phần 3 · Trả lời câu hỏi mở #2",
        "data": {
            "question_zh": "平时工作或学习压力大的时候，你一般怎么放松自己？",
            "question_py": "Píngshí gōngzuò huò xuéxí yālì dà de shíhou, nǐ yībān zěnme fàngsōng zìjǐ?",
            "question_vi": "Bình thường khi công việc hoặc học tập áp lực lớn, bạn thường thư giãn thế nào?",
            "keywords": ["压力 (áp lực)", "放松 (thư giãn)", "锻炼 (tập thể dục)", "散步 (đi dạo)", "不但……而且……"],
            "sample_zh": "压力大的时候，我喜欢去公园散步或者听音乐。这样不但能放松心情，而且对身体健康也很有帮助。",
            "sample_py": "Yālì dà de shíhou, wǒ xǐhuan qù gōngyuán sànbù huòzhě tīng yīnyuè. Zhèyàng búdàn néng fàngsōng xīnqíng, érqiě duì shēntǐ jiànkāng yě hěn yǒu bāngzhù.",
            "sample_vi": "Lúc áp lực lớn, tôi thích ra công viên đi dạo hoặc nghe nhạc. Như vậy không những thư giãn tinh thần mà còn rất tốt cho sức khỏe."
        }
    },

    # ========== 3. ĐỌC (READING — 阅读 HSK 4) ==========
    {
        "skill": "reading", "subtype": "fill_blank", "unit_no": 2, "hsk_level": 4,
        "title": "HSK 4 Đọc Phần 1 · Chọn từ điền chỗ trống #1",
        "data": {
            "sentence_zh": "为了明天能______到达机场，我们最好今晚就把行李整理好。",
            "sentence_py": "Wèile míngtiān néng ______ dàodá jīchǎng, wǒmen zuìhǎo jīnwǎn jiù bǎ xíngli zhěnglǐ hǎo.",
            "sentence_vi": "Để ngày mai có thể đến sân bay ______, tốt nhất tối nay chúng ta sắp xếp hành lý sẵn đi.",
            "options": [
                {"zh": "按时", "py": "ànshí", "hv": "ÁN THỜI", "vi": "đúng giờ"},
                {"zh": "耐心", "py": "nàixīn", "hv": "NẠI TÂM", "vi": "kiên nhẫn"},
                {"zh": "骄傲", "py": "jiāo'ào", "hv": "KIÊU NGẠO", "vi": "tự hào / kiêu ngạo"},
                {"zh": "丰富", "py": "fēngfù", "hv": "PHONG PHÚ", "vi": "phong phú"}
            ],
            "correct_idx": 0,
            "explain_vi": "Đi với động từ '到达机场' (đến sân bay) cần phó từ chỉ thời gian: 按时 (đúng giờ)."
        }
    },
    {
        "skill": "reading", "subtype": "fill_blank", "unit_no": 4, "hsk_level": 4,
        "title": "HSK 4 Đọc Phần 1 · Chọn từ điền chỗ trống #2",
        "data": {
            "sentence_zh": "在面试的时候，一定要保持自信，千万不要太______。",
            "sentence_py": "Zài miànshì de shíhou, yīdìng yào bǎochí zìxìn, qiānwàn bùyào tài ______.",
            "sentence_vi": "Khi phỏng vấn nhất định phải giữ tự tin, tuyệt đối đừng quá ______.",
            "options": [
                {"zh": "热闹", "py": "rènao", "hv": "NHIỆT NÁO", "vi": "náo nhiệt"},
                {"zh": "紧张", "py": "jǐnzhāng", "hv": "KHẨN TRƯƠNG", "vi": "căng thẳng / hồi hộp"},
                {"zh": "幽默", "py": "yōumò", "hv": "U MẶC", "vi": "hài hước"},
                {"zh": "详细", "py": "xiángxì", "hv": "TƯỜNG TẾ", "vi": "chi tiết"}
            ],
            "correct_idx": 1,
            "explain_vi": "Đối lập với '保持自信' (giữ tự tin) khi đi phỏng vấn là '紧张' (căng thẳng, hồi hộp)."
        }
    },
    {
        "skill": "reading", "subtype": "fill_blank", "unit_no": 1, "hsk_level": 4,
        "title": "HSK 4 Đọc Phần 1 · Chọn từ điền chỗ trống #3",
        "data": {
            "sentence_zh": "______遇到什么问题，我们都可以一起商量解决。",
            "sentence_py": "______ yùdào shénme wèntí, wǒmen dōu kěyǐ yīqǐ shāngliang jiějué.",
            "sentence_vi": "______ gặp vấn đề gì, chúng ta đều có thể cùng nhau bàn bạc giải quyết.",
            "options": [
                {"zh": "无论", "py": "wúlùn", "hv": "VÔ LUẬN", "vi": "bất kể"},
                {"zh": "既然", "py": "jìrán", "hv": "KÝ NHIÊN", "vi": "đã (rồi)"},
                {"zh": "于是", "py": "yúshì", "hv": "Ư THỊ", "vi": "thế là"},
                {"zh": "原来", "py": "yuánlái", "hv": "NGUYÊN LAI", "vi": "hóa ra / vốn dĩ"}
            ],
            "correct_idx": 0,
            "explain_vi": "Có từ nghi vấn '什么' ở vế 1 + '都' ở vế 2 → chắc chắn chọn cặp 无论……都……!"
        }
    },
    {
        "skill": "reading", "subtype": "order_abc", "unit_no": 4, "hsk_level": 4,
        "title": "HSK 4 Đọc Phần 2 · Sắp xếp đoạn A–B–C #1",
        "data": {
            "sentences": {
                "A": {"zh": "所以，制定一个合理的学习计划非常重要。", "py": "Suǒyǐ, zhìdìng yī gè hélǐ de xuéxí jìhuà fēicháng zhòngyào.", "vi": "Vì vậy, lập một kế hoạch học tập hợp lý là cực kỳ quan trọng."},
                "B": {"zh": "但是如果不分轻重，往往会浪费很多时间。", "py": "Dànshì rúguǒ bù fēn qīngzhòng, wǎngwǎng huì làngfèi hěn duō shíjiān.", "vi": "Nhưng nếu không phân biệt nặng nhẹ, thường sẽ lãng phí rất nhiều thời gian."},
                "C": {"zh": "很多同学每天都非常努力地复习。", "py": "Hěn duō tóngxué měitiān dōu fēicháng nǔlì de fùxí.", "vi": "Rất nhiều bạn học mỗi ngày đều ôn tập cực kỳ chăm chỉ."}
            },
            "correct_order": "CBA",
            "explain_vi": "Mẹo HSK 4 cực nhanh: C mở đầu nêu thực tế → B có '但是' (nhưng) nối tiếp → A có '所以' (vì vậy) chốt kết luận ⇒ C – B – A!"
        }
    },
    {
        "skill": "reading", "subtype": "order_abc", "unit_no": 5, "hsk_level": 4,
        "title": "HSK 4 Đọc Phần 2 · Sắp xếp đoạn A–B–C #2",
        "data": {
            "sentences": {
                "A": {"zh": "不仅如此，它还能帮助我们减轻工作压力。", "py": "Bùjǐn rúcǐ, tā hái néng bāngzhù wǒmen jiǎnqīng gōngzuò yālì.", "vi": "Không chỉ vậy, nó còn giúp chúng ta giảm bớt áp lực công việc."},
                "B": {"zh": "每天坚持跑步三十分钟对身体有很多好处。", "py": "Měitiān jiānchí pǎobù sānshí fēnzhōng duì shēntǐ yǒu hěn duō hǎochu.", "vi": "Mỗi ngày kiên trì chạy bộ 30 phút mang lại rất nhiều lợi ích cho cơ thể."},
                "C": {"zh": "首先，跑步可以增强我们的体质，减少生病的机会。", "py": "Shǒuxiān, pǎobù kěyǐ zēngqiáng wǒmen de tǐzhì, jiǎnshǎo shēngbìng de jīhuì.", "vi": "Trước tiên, chạy bộ có thể tăng cường thể chất, giảm cơ hội bị ốm."}
            },
            "correct_order": "BCA",
            "explain_vi": "B nêu câu chủ đề → C có '首先' (trước tiên) → A có '不仅如此' (không chỉ thế, và dùng đại từ 它 thay cho chạy bộ) ⇒ B – C – A!"
        }
    },
    {
        "skill": "reading", "subtype": "passage_mcq", "unit_no": 8, "hsk_level": 4,
        "title": "HSK 4 Đọc Phần 3 · Đọc hiểu đoạn văn #1",
        "data": {
            "passage_zh": "在生活中，我们难免会遇到失败。有些人失败以后就会放弃，觉得自己不够聪明；而真正成功的人，往往会把失败当成一次宝贵的经验，认真总结原因，然后继续努力。",
            "passage_py": "Zài shēnghuó zhōng, wǒmen nánmiǎn huì yùdào shībài. Yǒuxiē rén shībài yǐhòu jiù huì fàngqì, juéde zìjǐ bùgòu cōngmíng; ér zhēnzhèng chénggōng de rén, wǎngwǎng huì bǎ shībài dàngchéng yī cì bǎoguì de jīngyàn, rènzhēn zǒngjié yuányīn, ránhòu jìxù nǔlì.",
            "passage_vi": "Trong cuộc sống, chúng ta khó tránh khỏi thất bại. Có người sau khi thất bại liền bỏ cuộc, nghĩ mình không đủ thông minh; còn người thật sự thành công thường coi thất bại là một kinh nghiệm quý báu, nghiêm túc tổng kết nguyên nhân rồi tiếp tục nỗ lực.",
            "question_zh": "根据这段话，真正成功的人会怎么看待失败？",
            "question_vi": "Theo đoạn văn, người thật sự thành công nhìn nhận thất bại thế nào?",
            "options": [
                "A. 觉得自己不够聪明 (Nghĩ rằng bản thân không đủ thông minh)",
                "B. 马上放弃原来的目标 (Lập tức từ bỏ mục tiêu ban đầu)",
                "C. 把失败当成宝贵的经验 (Coi thất bại là một kinh nghiệm quý báu)",
                "D. 从来不会遇到失败 (Chưa bao giờ gặp phải thất bại)"
            ],
            "correct_idx": 2,
            "explain_vi": "Cụm cốt lõi ở vế sau '而': '把失败当成一次宝贵的经验' (coi thất bại là một kinh nghiệm quý báu)."
        }
    },

    # ========== 4. VIẾT (WRITING — 书写 HSK 4) ==========
    {
        "skill": "writing", "subtype": "unscramble", "unit_no": 1, "hsk_level": 4,
        "title": "HSK 4 Viết Phần 1 · Sắp xếp thành câu #1 (连词成句)",
        "data": {
            "prompt_vi": "Anh ấy đặt quyển từ điển lên trên bàn rồi.",
            "rule_hint": "Khung câu chữ 把: Chủ ngữ (他) → 把 + Tân ngữ (把那本词典) → Động từ + Vị trí (放在桌子上了).",
            "slots": [
                {"role": "S", "label": "Chủ ngữ", "expected_zh": "他", "py": "Tā"},
                {"role": "O", "label": "把 + Tân ngữ", "expected_zh": "把那本词典", "py": "bǎ nà běn cídiǎn"},
                {"role": "V", "label": "Động từ + Vị trí", "expected_zh": "放在桌子上了。", "py": "fàng zài zhuōzi shàng le."}
            ]
        }
    },
    {
        "skill": "writing", "subtype": "unscramble", "unit_no": 2, "hsk_level": 4,
        "title": "HSK 4 Viết Phần 1 · Sắp xếp thành câu #2 (连词成句)",
        "data": {
            "prompt_vi": "Chỉ cần có kiên nhẫn, vấn đề này nhất định có thể giải quyết.",
            "rule_hint": "Khung điều kiện 只要……就: 只要 + Điều kiện → Chủ ngữ → 就 + Động từ.",
            "slots": [
                {"role": "ADV", "label": "Điều kiện", "expected_zh": "只要有耐心，", "py": "Zhǐyào yǒu nàixīn,"},
                {"role": "S", "label": "Chủ ngữ", "expected_zh": "这个问题", "py": "zhè gè wèntí"},
                {"role": "ADV", "label": "Phó từ", "expected_zh": "就一定能", "py": "jiù yīdìng néng"},
                {"role": "V", "label": "Động từ", "expected_zh": "解决。", "py": "jiějué."}
            ]
        }
    },
    {
        "skill": "writing", "subtype": "unscramble", "unit_no": 10, "hsk_level": 4,
        "title": "HSK 4 Viết Phần 1 · Sắp xếp thành câu #3 (连词成句)",
        "data": {
            "prompt_vi": "Tôi rất có hứng thú với văn hóa Trung Quốc.",
            "rule_hint": "Cụm cố định HSK 4: Chủ ngữ + 对 + [Đối tượng] + 很感兴趣!",
            "slots": [
                {"role": "S", "label": "Chủ ngữ", "expected_zh": "我", "py": "Wǒ"},
                {"role": "ADV", "label": "对 + Đối tượng", "expected_zh": "对中国文化", "py": "duì Zhōngguó wénhuà"},
                {"role": "V", "label": "Cụm vị ngữ", "expected_zh": "很感兴趣。", "py": "hěn gǎn xìngqù."}
            ]
        }
    },
    {
        "skill": "writing", "subtype": "make_sentence", "unit_no": 2, "hsk_level": 4,
        "title": "HSK 4 Viết Phần 2 · Đặt câu với từ trọng tâm #1 (看词造句)",
        "data": {
            "keyword": "安排",
            "pinyin": "ānpái",
            "han_viet": "AN BÀI",
            "meaning_vi": "sắp xếp, lên kế hoạch (động từ / danh từ)",
            "context_vi": "Tình huống: Bạn vừa sắp xếp xong lịch trình công tác hoặc du lịch tuần sau.",
            "samples": [
                {"zh": "我已经安排好下周的旅行计划了。", "py": "Wǒ yǐjīng ānpái hǎo xià zhōu de lǚxíng jìhuà le.", "vi": "Tôi đã sắp xếp xong kế hoạch du lịch tuần sau rồi."},
                {"zh": "谢谢你帮我安排这次会议。", "py": "Xièxie nǐ bāng wǒ ānpái zhè cì huìyì.", "vi": "Cảm ơn bạn đã giúp tôi sắp xếp cuộc họp lần này."}
            ]
        }
    },
    {
        "skill": "writing", "subtype": "make_sentence", "unit_no": 4, "hsk_level": 4,
        "title": "HSK 4 Viết Phần 2 · Đặt câu với từ trọng tâm #2 (看词造句)",
        "data": {
            "keyword": "坚持",
            "pinyin": "jiānchí",
            "han_viet": "KIÊN TRÌ",
            "meaning_vi": "kiên trì, giữ vững (động từ)",
            "context_vi": "Tình huống: Kể về một thói quen học tiếng Trung hoặc tập thể dục bạn duy trì mỗi ngày.",
            "samples": [
                {"zh": "他每天坚持背二十个生词。", "py": "Tā měitiān jiānchí bèi èrshí gè shēngcí.", "vi": "Anh ấy mỗi ngày đều kiên trì học thuộc 20 từ mới."},
                {"zh": "只要坚持下去，你一定会成功。", "py": "Zhǐyào jiānchí xiàqù, nǐ yīdìng huì chénggōng.", "vi": "Chỉ cần kiên trì tiếp tục, bạn nhất định sẽ thành công."}
            ]
        }
    },
    {
        "skill": "writing", "subtype": "make_sentence", "unit_no": 5, "hsk_level": 4,
        "title": "HSK 4 Viết Phần 2 · Đặt câu với từ trọng tâm #3 (看词造句)",
        "data": {
            "keyword": "鼓励",
            "pinyin": "gǔlì",
            "han_viet": "CỔ LỆ",
            "meaning_vi": "khích lệ, động viên (động từ / danh từ)",
            "context_vi": "Tình huống: Thầy cô hoặc bạn bè động viên bạn khi bạn chuẩn bị thi HSK 4.",
            "samples": [
                {"zh": "老师经常鼓励我们多说汉语。", "py": "Lǎoshī jīngcháng gǔlì wǒmen duō shuō Hànyǔ.", "vi": "Cô giáo thường xuyên khích lệ chúng tôi nói tiếng Trung nhiều hơn."},
                {"zh": "有了朋友的鼓励，我更有信心了。", "py": "Yǒu le péngyou de gǔlì, wǒ gèng yǒu xìnxīn le.", "vi": "Có sự động viên của bạn bè, tôi càng tự tin hơn."}
            ]
        }
    },
]


def _pick_best_form(forms: list[dict]) -> dict:
    if not forms:
        return {}
    bad_m = re.compile(r"^(surname |variant of |old variant|archaic variant|\(onom\.\)|abbr\. for)", re.I)
    for f in forms:
        py = (f.get("i") or {}).get("y") or ""
        m0 = (f.get("m") or [""])[0]
        if py and py[0].islower() and not bad_m.search(m0):
            return f
    for f in forms:
        m0 = (f.get("m") or [""])[0]
        if not bad_m.search(m0):
            return f
    return forms[0]


def _is_noisy_vi(vi: str) -> bool:
    if not vi:
        return True
    return bool(re.search(r"^(họ\b|biến thể|từ tượng thanh|\(từ tượng thanh\))", vi.strip(), re.I))


def _clean_vi(raw: str) -> str:
    if not raw:
        return ""
    # Strip classifier tags like / LT:份[fen4] and collapse excessive alternatives to first 3 clear meanings
    text = re.sub(r"\s*/\s*LT:[^/]+", "", raw)
    text = re.sub(r"\[[^\]]+\]", "", text)
    parts = [p.strip() for p in re.split(r"\s*/\s*", text) if p.strip()]
    return "; ".join(parts[:3])


def _extract_level_num(levels: list[str], prefix: str) -> int:
    nums = []
    for lv in levels:
        if lv.startswith(prefix) and lv[1:].isdigit():
            nums.append(int(lv[1:]))
    return min(nums) if nums else 0


def _tones_from_numeric(num_py: str) -> str:
    tones = re.findall(r"[1-5]", num_py or "")
    return ",".join(tones)


def ingest_hsk4_curriculum(db_path: str | None = None, force: bool = False) -> dict:
    init_db(db_path)
    conn = get_conn(db_path)

    existing_vocab = conn.execute("SELECT COUNT(*) AS c FROM hsk_vocab").fetchone()["c"]
    existing_core = conn.execute("SELECT COUNT(*) AS c FROM hsk_vocab WHERE is_core = 1").fetchone()["c"]
    existing_grammar = conn.execute("SELECT COUNT(*) AS c FROM hsk_grammar").fetchone()["c"]
    existing_skills = conn.execute("SELECT COUNT(*) AS c FROM skill_items").fetchone()["c"]
    empty_texts = conn.execute(
        "SELECT COUNT(*) AS c FROM book_units WHERE texts_json = '' OR texts_json = '{}'"
    ).fetchone()["c"]
    u1_row = conn.execute("SELECT texts_json FROM book_units WHERE unit_no = 1").fetchone()
    u1_tx = json.loads((u1_row["texts_json"] if u1_row else "") or "{}")
    u1_dls = u1_tx.get("dialogues", [])
    u1_dl_count = len(u1_dls)
    u2_row = conn.execute("SELECT texts_json FROM book_units WHERE unit_no = 2").fetchone()
    u2_tx = json.loads((u2_row["texts_json"] if u2_row else "") or "{}")
    u2_wb = u2_tx.get("workbook_audio") or []
    u1_has_audio = bool(
        u1_dls
        and u1_dls[0].get("audio_url")
        and len(u1_tx.get("workbook_audio") or []) == 3
        and bool((u1_tx.get("workbook_audio") or [{}])[0].get("questions"))
        and len(u2_wb) >= 3
        and bool(u2_wb[1].get("questions"))
        and bool(u2_wb[2].get("questions"))
        and (u2_wb[1]["questions"][0].get("type") == "mcq")
        and (len(u1_dls[1].get("questions") or []) >= 2)
        and bool(u1_tx.get("workbook_reading"))
        and bool(u1_tx.get("workbook_writing"))
        and bool(u1_tx.get("tb_compare"))
        and bool(u1_tx.get("tb_extension"))
        and bool(u1_tx.get("tb_lianxi2"))
        and "七夕" in ((u1_tx.get("culture") or {}).get("title_zh") or "")
        and conn.execute("SELECT COUNT(*) AS c FROM hsk_vocab WHERE is_core = 1").fetchone()["c"] == 315
        and conn.execute("SELECT COUNT(*) AS c FROM hsk_vocab WHERE is_core = 1 AND mnemonic_vi != ''").fetchone()["c"] == 315
        and conn.execute("SELECT COUNT(*) AS c FROM hsk_grammar WHERE pattern = '可是' AND unit_no = 9").fetchone()["c"] == 1
        and conn.execute("SELECT COUNT(*) AS c FROM hsk_grammar WHERE quiz_json LIKE '%\"practise\"%'").fetchone()["c"] == 50
    )
    if (
        existing_vocab > 0
        and existing_core >= 280
        and existing_grammar >= len(HSK4_FULL_GRAMMAR)
        and existing_skills >= len(UNIFIED_CHAPTER_SKILLS)
        and empty_texts == 0
        and u1_dl_count >= 3
        and u1_has_audio
        and not force
    ):
        conn.close()
        return {
            "skipped": True,
            "hsk_vocab": existing_vocab,
            "core_vocab": existing_core,
            "hsk_grammar": existing_grammar,
            "skill_items": existing_skills,
        }

    # Ensure sources registered
    for name, lic, url, scope in EXTRA_SOURCES:
        exists = conn.execute("SELECT id FROM sources WHERE name = ?", (name,)).fetchone()
        if not exists:
            conn.execute(
                "INSERT INTO sources (name, license, url, scope) VALUES (?, ?, ?, ?)",
                (name, lic, url, scope),
            )

    # Load open datasets safely with context managers
    hsk_entries = []
    if os.path.exists(HSK_JSON):
        with open(HSK_JSON, encoding="utf-8") as fh:
            hsk_entries = json.load(fh)
    xue_entries = []
    if os.path.exists(XUE_JSON):
        with open(XUE_JSON, encoding="utf-8") as fx:
            xue_entries = json.load(fx)

    # Build fast lookup maps from xue-dict (full word + single character Hán-Việt)
    xue_by_word = {}
    char_hv = {}
    for x in xue_entries:
        s = x.get("s")
        if not s:
            continue
        if s not in xue_by_word or (not xue_by_word[s].get("vi") and x.get("vi")):
            xue_by_word[s] = x
        if len(s) == 1 and x.get("sv") and s not in char_hv:
            # First reading if multiple separated by space/comma
            hv_clean = re.split(r"[,;/]", str(x["sv"]))[0].strip()
            if hv_clean:
                char_hv[s] = hv_clean.upper()
    # xue-dict đôi khi xếp âm Nôm lên trước (吸 = "cộp"), nên ưu tiên âm Hán Việt đã soát trong CHAR_GUIDE
    char_hv.update({ch: guide["hv"] for ch, guide in CHAR_GUIDE.items() if guide["hv"]})

    def compose_han_viet(hanzi: str, entry: dict) -> str:
        # Compose per-character Sino-Vietnamese reading for multi-char words
        chars = [ch for ch in hanzi if "\u4e00" <= ch <= "\u9fff"]
        if len(chars) > 1 and all(ch in char_hv for ch in chars):
            return " ".join(char_hv[ch] for ch in chars)
        sv = (entry.get("sv") or "").strip()
        if sv:
            return sv.upper()
        if chars and any(ch in char_hv for ch in chars):
            return " ".join(char_hv.get(ch, "?") for ch in chars)
        return ""

    def core_fields(hanzi: str) -> dict:
        """Nghĩa, Hán Việt, từ loại và mẹo nhớ đã soát tay cho từ mới trong giáo trình."""
        entry = CORE_MNEMONICS.get(hanzi)
        if not entry:
            return {}
        fields = {
            "meaning_vi": entry["vi"],
            "han_viet": entry.get("hv", " ".join(CHAR_GUIDE[ch]["hv"] for ch in hanzi)),
            "radical": CHAR_GUIDE[hanzi[0]]["rad"].replace("⺼", "月"),
            "radicals": word_radicals(hanzi),
            "mnemonic_vi": word_mnemonic_vi(hanzi),
            "mnemonic_zh": entry["zh"],
        }
        for key, column in (("pos", "pos"), ("py", "pinyin"), ("tones", "tone_numbers")):
            if key in entry:
                fields[column] = entry[key]
        return fields

    # Filter official HSK 1-4 entries (HSK 2.0 Levels 1-4 OR HSK 3.0 Levels 1-4)
    filtered = []
    for item in hsk_entries:
        lvls = item.get("l") or []
        h2 = _extract_level_num(lvls, "o")
        h3 = _extract_level_num(lvls, "n")
        if (1 <= h2 <= 4) or (1 <= h3 <= 4):
            filtered.append((item, h2, h3))

    # Map ONLY official textbook lesson 生词 (TEXTBOOK_CORE_VOCAB) directly to their exact HSK 4A chapter (1..10) with is_core = 1.
    # All other HSK 1–4 words stay unit_no = 0 (global vocab library) so lessons NEVER show off-book filler words!
    hsk4_unit_map = {}
    core_vocab_set = set()
    unit_title_by_no = {u["unit_no"]: u["title_vi"] for u in BOOK_UNITS_DATA}
    for u_no, w_list in TEXTBOOK_CORE_VOCAB.items():
        for w_hz in w_list:
            core_vocab_set.add(w_hz)
            hsk4_unit_map.setdefault(w_hz, (u_no, unit_title_by_no[u_no]))

    inserted_vocab = 0
    seen_hanzi = set()
    cur = conn.cursor()
    # Reset stale is_core & unit_no flags from any prior ingestion so ONLY official TEXTBOOK_CORE_VOCAB stays attached to lessons 1..10
    cur.execute("UPDATE hsk_vocab SET is_core = 0, unit_no = 0")
    for item, h2, h3 in filtered:
        hanzi = item["s"]
        seen_hanzi.add(hanzi)
        form0 = _pick_best_form(item.get("f") or [])
        trad = form0.get("t") or hanzi
        trans = form0.get("i") or {}
        pinyin = trans.get("y") or ""
        tones = _tones_from_numeric(trans.get("n") or "")
        en_meanings = "; ".join((form0.get("m") or [])[:3])
        pos_codes = item.get("p") or []
        pos_label = POS_VI.get(pos_codes[0], pos_codes[0]) if pos_codes else "từ vựng"
        radical = item.get("r") or ""
        freq = int(item.get("q") or 99999)

        xue = xue_by_word.get(hanzi) or {}
        raw_vi = _clean_vi(xue.get("vi") or "")
        meaning_vi = raw_vi if not _is_noisy_vi(raw_vi) else en_meanings
        han_viet = compose_han_viet(hanzi, xue)

        if hanzi in CLEAN_VI_OVERRIDES:
            o_py, o_tones, o_hv, o_vi = CLEAN_VI_OVERRIDES[hanzi]
            pinyin, tones, han_viet, meaning_vi = o_py, o_tones, o_hv, o_vi
        elif hanzi in EXTRA_TEXTBOOK_WORDS and (not meaning_vi or meaning_vi == en_meanings):
            e_py, e_tones, e_hv, e_vi, e_pos, e_rad = EXTRA_TEXTBOOK_WORDS[hanzi]
            pinyin = pinyin or e_py
            tones = tones or e_tones.replace(" ", ",")
            han_viet = han_viet or e_hv.upper()
            meaning_vi = e_vi
            pos_label = POS_VI.get(e_pos, e_pos)
            radical = radical or e_rad

        is_core = 1 if hanzi in core_vocab_set else 0
        if hanzi in hsk4_unit_map:
            unit_no, unit_title = hsk4_unit_map[hanzi]
        else:
            lvl_ref = h2 or h3
            unit_no = 0
            unit_title = f"Nền tảng HSK {lvl_ref}"

        core = core_fields(hanzi)
        cur.execute(
            """
            INSERT OR REPLACE INTO hsk_vocab (
                hanzi, traditional, pinyin, tone_numbers, han_viet, meaning_vi, meaning_en,
                pos, radical, frequency, hsk2_level, hsk3_level, unit_no, unit_title, is_core,
                radicals, mnemonic_vi, mnemonic_zh
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                hanzi, trad, core.get("pinyin", pinyin), core.get("tone_numbers", tones),
                core.get("han_viet", han_viet), core.get("meaning_vi", meaning_vi), en_meanings,
                core.get("pos", pos_label), core.get("radical", radical), freq, h2, h3, unit_no, unit_title, is_core,
                core.get("radicals", ""), core.get("mnemonic_vi", ""), core.get("mnemonic_zh", ""),
            ),
        )
        inserted_vocab += 1

    # Also insert any multi-character official textbook 生词 not standalone in complete-hsk.min.json
    for hanzi, (e_py, e_tones, e_hv, e_vi, e_pos, e_rad) in EXTRA_TEXTBOOK_WORDS.items():
        if hanzi in seen_hanzi:
            continue
        u_no, u_title = hsk4_unit_map.get(hanzi, (0, "Nền tảng HSK 4"))
        hv_val = compose_han_viet(hanzi, xue_by_word.get(hanzi) or {}) or e_hv.upper()
        core = core_fields(hanzi)
        cur.execute(
            """
            INSERT OR REPLACE INTO hsk_vocab (
                hanzi, traditional, pinyin, tone_numbers, han_viet, meaning_vi, meaning_en,
                pos, radical, frequency, hsk2_level, hsk3_level, unit_no, unit_title, is_core,
                radicals, mnemonic_vi, mnemonic_zh
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                hanzi, hanzi, e_py, e_tones.replace(" ", ","),
                core.get("han_viet", hv_val), core.get("meaning_vi", e_vi), "",
                core.get("pos", POS_VI.get(e_pos, e_pos)), core.get("radical", e_rad), 3500, 4, 4, u_no, u_title,
                1 if hanzi in core_vocab_set else 0,
                core.get("radicals", ""), core.get("mnemonic_vi", ""), core.get("mnemonic_zh", ""),
            ),
        )
        inserted_vocab += 1

    # Seed 10 Book Units (Giáo trình chuẩn HSK 4 Tập 1) including 50 Bài khóa, 热身, 词语搭配,
    # official Workbook Reading/Writing (Q23-50), official Textbook 比一比/扩展 drills & verbatim 文化!
    for u in BOOK_UNITS_DATA:
        uno = u["unit_no"]
        unit_texts = dict(BOOK_UNIT_TEXTS.get(uno, {"dialogues": [], "passages": []}))
        rw = WB_READING_WRITING.get(uno) or {}
        unit_texts["workbook_reading"] = rw.get("reading", {})
        unit_texts["workbook_writing"] = rw.get("writing", {})
        unit_texts["tb_compare"] = TB_COMPARE_DRILLS.get(uno, {})
        unit_texts["tb_extension"] = TB_EXTENSION_DRILLS.get(uno, {})
        unit_texts["tb_lianxi2"] = TB_LIANXI2.get(uno, {})
        if uno in TB_CULTURE:
            unit_texts["culture"] = TB_CULTURE[uno]
        cur.execute(
            """
            INSERT OR REPLACE INTO book_units (
                unit_no, title_zh, title_vi, pinyin, summary_vi, summary_zh,
                illustration_key, textbook_url, practice_json, texts_json
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                uno, u["title_zh"], u["title_vi"], u["pinyin"],
                u["summary_vi"], u["summary_zh"], u["illustration_key"],
                TEXTBOOK_URL,
                json.dumps(u["practice"], ensure_ascii=False),
                json.dumps(unit_texts, ensure_ascii=False),
            ),
        )

    # Seed all 50 Official Textbook 注释 (Grammar Notes) & 比一比 (Near-Synonym Comparisons)
    cur.execute("DELETE FROM hsk_grammar")
    for g in HSK4_FULL_GRAMMAR:
        norm_chunks = [
            c if isinstance(c, dict) else {"text": str(c), "pinyin": "", "tone_numbers": "", "gloss_xuoi": "", "role": "V"}
            for c in (g.get("chunks") or [])
        ]
        quiz_payload = dict(g.get("quiz") or {})
        pr_info = TB_GRAMMAR_PRACTISE.get((min(10, g["unit_no"]), g["pattern"]))
        if pr_info:
            quiz_payload["practise"] = pr_info
        cur.execute(
            """
            INSERT OR REPLACE INTO hsk_grammar (
                unit_no, pattern, pinyin, category, category_zh, explanation_vi, explanation_zh,
                vi_trap, formula, formula_zh, example_zh, example_py, example_vi, chunks_json, quiz_json
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                min(10, g["unit_no"]), g["pattern"], g["pinyin"],
                g["category"], g.get("category_zh", ""),
                g["explanation_vi"], g.get("explanation_zh", ""),
                g["vi_trap"], g["formula"], g.get("formula_zh", ""),
                g["example_zh"], g["example_py"], g["example_vi"],
                json.dumps(norm_chunks, ensure_ascii=False),
                json.dumps(quiz_payload, ensure_ascii=False),
            ),
        )

    # Seed Unified 4-Skill HSK 4 Practice Bank (10 Chapters x 4 Skills x 3 Items = 120 items)
    cur.execute("DELETE FROM skill_items")
    for s in UNIFIED_CHAPTER_SKILLS:
        cur.execute(
            """
            INSERT INTO skill_items (skill, subtype, unit_no, hsk_level, title, data_json)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                s["skill"], s["subtype"], s["unit_no"], s["hsk_level"], s["title"],
                json.dumps(s["data"], ensure_ascii=False),
            ),
        )

    conn.commit()
    stats = {
        "hsk_vocab_total": inserted_vocab,
        "hsk4_v2_count": conn.execute("SELECT COUNT(*) FROM hsk_vocab WHERE hsk2_level = 4").fetchone()[0],
        "hsk4_v3_count": conn.execute("SELECT COUNT(*) FROM hsk_vocab WHERE hsk3_level = 4").fetchone()[0],
        "hsk_grammar_count": conn.execute("SELECT COUNT(*) FROM hsk_grammar").fetchone()[0],
        "skill_items_count": conn.execute("SELECT COUNT(*) FROM skill_items").fetchone()[0],
    }
    conn.close()
    return stats


if __name__ == "__main__":
    print(json.dumps(ingest_hsk4_curriculum(force=True), ensure_ascii=False, indent=2))
