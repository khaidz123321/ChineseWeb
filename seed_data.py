import json
from datetime import datetime, timedelta
from db import ensure_default_user, get_conn, init_db

LEVELS = [
    (0, "Cấp 0 – Khởi động", "Trước HSK 1", 1, "Làm quen 4 thanh điệu, thanh nhẹ, biến điệu và bộ thủ kể chuyện để tạo móc nhớ ngay từ ngày đầu."),
    (1, "Cấp 1 – Sơ cấp 1", "HSK 1", 2, "Xây phản xạ nghe theo cụm với câu đơn, định ngữ đứng trước danh từ, thời gian/nơi chốn trước động từ và trợ từ cơ bản (吗, 的, 呢, 了, 吧)."),
    (2, "Cấp 2 – Sơ cấp 2", "HSK 2", 3, "Nắm vững câu so sánh 比, bổ ngữ trình độ 得, trợ từ động thái 过/着 và hội thoại đời sống nhanh hơn."),
    (3, "Cấp 3 – Sơ cấp 3", "HSK 3", 4, "Làm chủ câu chữ 把, câu bị động 被, cặp phó từ 就/才 và cấu trúc bổ ngữ xu hướng."),
]

SOURCES = [
    (
        "HSK 3.0 – Chuẩn trình độ tiếng Trung quốc tế (GF0025-2021)",
        "Tiêu chuẩn công khai (dùng làm khung phân cấp từ vựng & ngữ pháp)",
        "http://www.moe.gov.cn/",
        "Khung phân cấp Cấp 0–3, chọn lọc từ vựng & cấu trúc câu.",
    ),
    (
        "CC-CEDICT",
        "CC BY-SA 4.0",
        "https://cc-cedict.org/wiki/",
        "Tham khảo phiên âm pinyin và nghĩa gốc để biên soạn nghĩa tiếng Việt.",
    ),
    (
        "Unicode Unihan Database",
        "Unicode License v3",
        "https://unicode.org/charts/unihan.html",
        "Thông tin chữ giản thể/phồn thể, bộ thủ và trường kVietnamese tham khảo âm Hán Việt.",
    ),
    (
        "Nội dung sư phạm HánXuôi (tự biên soạn)",
        "Bản quyền nội bộ dự án (miễn phí trong bản nhẹ)",
        "#",
        "Hội thoại, gloss xuôi theo cụm, câu vần, câu chuyện bộ thủ, giải thích 15 trợ từ và hình minh họa vector.",
    ),
]

PARTICLES = [
    {
        "hanzi": "的",
        "pinyin": "de",
        "tone_number": 5,
        "hsk_level": 1,
        "function_vi": "Gắn phần mô tả (định ngữ) hoặc chủ sở hữu vào TRƯỚC danh từ.",
        "position_vi": "[Mô tả / Chủ sở hữu] + 的 + [Danh từ chính]",
        "vi_equivalent": "Gần giống 'của' hoặc 'mà' trong tiếng Việt, nhưng đứng NGƯỢC chiều.",
        "vi_warning": "Cảnh báo: Tiếng Việt nói 'áo đẹp', tiếng Trung nói 'đẹp + 的 + áo' (漂亮的衣服). Không dịch là 'đẹp của áo'!",
        "common_mistakes": "Quên đảo định ngữ ra trước danh từ, hoặc lạm dụng 的 giữa người thân thiết (nên nói 我妈妈 thay vì 我的妈妈).",
        "rhyme_vi": "的 đứng trước danh, 地 đứng trước hành, 得 theo sau động từ mà thành mức độ.",
        "pairs": [
            {
                "without_zh": "新书",
                "without_py": "xīn shū",
                "without_vi": "sách mới (tính từ 1 âm tiết đứng sát danh từ, không cần 的)",
                "with_zh": "漂亮的新衣服",
                "with_py": "piàoliang de xīn yīfu",
                "with_vi": "bộ áo mới thật đẹp (mô tả dài 2+ âm tiết cần 的 để nối)",
                "diff": "Khi phần mô tả có 2 chữ trở lên hoặc chỉ sở hữu, 的 giúp tách rõ 'phần mô tả' và 'danh từ chính'."
            },
            {
                "without_zh": "朋友",
                "without_py": "péngyou",
                "without_vi": "bạn bè (nói chung)",
                "with_zh": "我的朋友",
                "with_py": "wǒ de péngyou",
                "with_vi": "bạn của tôi",
                "diff": "Thêm 的 xác định rõ quyền sở hữu 'của ai'."
            }
        ],
    },
    {
        "hanzi": "得",
        "pinyin": "de",
        "tone_number": 5,
        "hsk_level": 2,
        "function_vi": "Nối ĐỘNG TỪ với phần đánh giá mức độ/trạng thái phía sau (bổ ngữ trình độ).",
        "position_vi": "[Động từ] + 得 + [Mức độ / Tính từ]",
        "vi_equivalent": "Gần giống 'đến mức...', 'rất...' sau hành động.",
        "vi_warning": "Cảnh báo: Không dùng 的 hay 地 ở sau động từ để khen/chê hành động! Phải dùng 得.",
        "common_mistakes": "Nói sai '他跑很快' (thiếu 得) vì dịch thẳng từ tiếng Việt 'anh ấy chạy rất nhanh'.",
        "rhyme_vi": "Hành động ra sao, khen chê thế nào — cứ sau động từ, đặt 得 vào ngay!",
        "pairs": [
            {
                "without_zh": "他跑。",
                "without_py": "Tā pǎo.",
                "without_vi": "Anh ấy chạy. (chỉ nêu hành động)",
                "with_zh": "他跑得很快。",
                "with_py": "Tā pǎo de hěn kuài.",
                "with_vi": "Anh ấy chạy rất nhanh.",
                "diff": "得 mở ra phần đánh giá tốc độ 'rất nhanh' ngay sau động từ 跑."
            },
            {
                "without_zh": "她说汉语。",
                "without_py": "Tā shuō Hànyǔ.",
                "without_vi": "Cô ấy nói tiếng Trung.",
                "with_zh": "她汉语说得很好。",
                "with_py": "Tā Hànyǔ shuō de hěn hǎo.",
                "with_vi": "Cô ấy nói tiếng Trung rất giỏi.",
                "diff": "Khi có tân ngữ (汉语), phải đưa tân ngữ ra trước hoặc lặp lại động từ trước 得."
            }
        ],
    },
    {
        "hanzi": "地",
        "pinyin": "de",
        "tone_number": 5,
        "hsk_level": 2,
        "function_vi": "Biến tính từ thành trạng từ mô tả CÁCH THỨC làm hành động, đứng TRƯỚC động từ.",
        "position_vi": "[Tính từ / Trạng thái] + 地 + [Động từ]",
        "vi_equivalent": "Gần giống 'một cách...' trong tiếng Việt.",
        "vi_warning": "Cảnh báo: Tiếng Việt đặt 'một cách vui vẻ' sau động từ, tiếng Trung đặt TRƯỚC động từ.",
        "common_mistakes": "Nhầm 地 với 得: nhớ rằng 地 đi TRƯỚC động từ (tư thế chuẩn bị làm), 得 đi SAU động từ (kết quả/mức độ).",
        "rhyme_vi": "的 trước danh từ, 地 trước việc làm, muốn khen làm tốt, dùng 得 chớ nhầm.",
        "pairs": [
            {
                "without_zh": "他笑。",
                "without_py": "Tā xiào.",
                "without_vi": "Anh ấy cười.",
                "with_zh": "他高兴地笑。",
                "with_py": "Tā gāoxìng de xiào.",
                "with_vi": "Anh ấy cười một cách vui vẻ.",
                "diff": "地 gắn tâm trạng 'vui vẻ' vào ngay trước hành động 'cười'."
            },
            {
                "without_zh": "请听。",
                "without_py": "Qǐng tīng.",
                "without_vi": "Mời nghe.",
                "with_zh": "请认真地听。",
                "with_py": "Qǐng rènzhēn de tīng.",
                "with_vi": "Xin hãy chăm chú lắng nghe.",
                "diff": "Thêm 地 làm rõ thái độ thực hiện hành động."
            }
        ],
    },
    {
        "hanzi": "了",
        "pinyin": "le",
        "tone_number": 5,
        "hsk_level": 1,
        "function_vi": "Báo hiệu hành động ĐÃ HOÀN THÀNH (sau động từ) hoặc TÌNH HUỐNG ĐÃ THAY ĐỔI (cuối câu).",
        "position_vi": "Động từ + 了 (hoàn thành) | Cuối câu + 了 (thay đổi trạng thái)",
        "vi_equivalent": "Gần giống 'rồi', 'đã... rồi' trong tiếng Việt.",
        "vi_warning": "Cảnh báo: 了 KHÔNG phải là thì quá khứ! Câu tương lai cũng có thể dùng 了 (ví dụ: 明天吃了饭就走 = ngày mai ăn xong cơm rồi đi).",
        "common_mistakes": "Dùng 了 trong câu phủ định có 没 (sai: 我没吃了 → đúng: 我没吃). Đã có 没 thì bỏ 了 sau động từ.",
        "rhyme_vi": "Xong việc đặt 了 sau động từ, đổi mới tình hình 了 đứng cuối câu!",
        "pairs": [
            {
                "without_zh": "我吃饭。",
                "without_py": "Wǒ chī fàn.",
                "without_vi": "Tôi ăn cơm. (nói thói quen hoặc dự định chung)",
                "with_zh": "我吃了饭。",
                "with_py": "Wǒ chī le fàn.",
                "with_vi": "Tôi ăn cơm xong rồi.",
                "diff": "Có 了 báo hiệu hành động ăn đã hoàn tất."
            },
            {
                "without_zh": "今天很冷。",
                "without_py": "Jīntiān hěn lěng.",
                "without_vi": "Hôm nay rất lạnh. (miêu tả bình thường)",
                "with_zh": "天气冷了。",
                "with_py": "Tiānqì lěng le.",
                "with_vi": "Trời trở lạnh rồi! (trước đó ấm, nay đổi sang lạnh)",
                "diff": "了 cuối câu nhấn mạnh sự chuyển biến trạng thái mới."
            }
        ],
    },
    {
        "hanzi": "过",
        "pinyin": "guo",
        "tone_number": 5,
        "hsk_level": 2,
        "function_vi": "Chỉ KINH NGHIỆM đã từng trải qua ít nhất một lần trong đời (và nay không còn làm nữa).",
        "position_vi": "[Động từ] + 过 + [Tân ngữ]",
        "vi_equivalent": "Rất giống 'từng', 'đã từng... qua' trong tiếng Việt.",
        "vi_warning": "Cảnh báo: Khác với 了 (xong việc gần đây), 过 nhấn mạnh trải nghiệm đã qua. Phủ định dùng 没...过 (GIỮ nguyên 过!).",
        "common_mistakes": "Bỏ 过 khi phủ định với 没 (sai: 我没去北京 khi muốn nói chưa từng đi → đúng: 我没去过北京).",
        "rhyme_vi": "Trải nghiệm đã từng, nhớ chữ 过 ngay; phủ định 没...过, giữ nguyên chớ bay!",
        "pairs": [
            {
                "without_zh": "我去中国。",
                "without_py": "Wǒ qù Zhōngguó.",
                "without_vi": "Tôi đi Trung Quốc. (hiện tại/dự định)",
                "with_zh": "我去过中国。",
                "with_py": "Wǒ qù guo Zhōngguó.",
                "with_vi": "Tôi đã từng đi Trung Quốc rồi.",
                "diff": "过 cho biết bạn có trải nghiệm đi Trung Quốc trong quá khứ (và đã về)."
            },
            {
                "without_zh": "我吃了烤鸭。",
                "without_py": "Wǒ chī le kǎoyā.",
                "without_vi": "Tôi vừa ăn vịt quay xong.",
                "with_zh": "我吃过烤鸭。",
                "with_py": "Wǒ chī guo kǎoyā.",
                "with_vi": "Tôi đã từng ăn món vịt quay rồi (biết vị nó thế nào).",
                "diff": "了 nhấn mạnh vừa ăn xong; 过 nhấn mạnh từng có trải nghiệm ăn món đó."
            }
        ],
    },
    {
        "hanzi": "着",
        "pinyin": "zhe",
        "tone_number": 5,
        "hsk_level": 2,
        "function_vi": "Chỉ trạng thái đang DUY TRÌ, KÉO DÀI (cửa đang mở, mặc sẵn áo, mỉm cười mà nói).",
        "position_vi": "[Động từ] + 着",
        "vi_equivalent": "Gần giống 'đang...', 'cứ để...' trong tiếng Việt.",
        "vi_warning": "Cảnh báo: 着 thiên về TRẠNG THÁI tĩnh đang giữ nguyên, còn 在 thiên về HÀNH ĐỘNG đang diễn ra.",
        "common_mistakes": "Dùng 着 với động từ không duy trì được trạng thái (như 死, 去, 来).",
        "rhyme_vi": "Trạng thái giữ nguyên cứ thêm 着, cửa mở đèn sáng nhìn thấy rõ!",
        "pairs": [
            {
                "without_zh": "他开门。",
                "without_py": "Tā kāi mén.",
                "without_vi": "Anh ấy mở cửa. (hành động đẩy cửa)",
                "with_zh": "门开着。",
                "with_py": "Mén kāi zhe.",
                "with_vi": "Cửa đang mở sẵn.",
                "diff": "着 chuyển từ 'hành động mở' sang 'trạng thái đang mở'."
            },
            {
                "without_zh": "她笑说。",
                "without_py": "Tā xiào shuō.",
                "without_vi": "(Không tự nhiên trong tiếng Trung)",
                "with_zh": "她笑着说。",
                "with_py": "Tā xiào zhe shuō.",
                "with_vi": "Cô ấy vừa cười vừa nói.",
                "diff": "Động từ 1 + 着 + Động từ 2 diễn tả làm việc 2 trong trạng thái của việc 1."
            }
        ],
    },
    {
        "hanzi": "吗",
        "pinyin": "ma",
        "tone_number": 5,
        "hsk_level": 1,
        "function_vi": "Biến một câu khẳng định thành câu hỏi Có/Không mà KHÔNG cần đảo trật tự từ.",
        "position_vi": "[Câu trần thuật] + 吗 ?",
        "vi_equivalent": "Giống chữ 'không?' ở cuối câu tiếng Việt.",
        "vi_warning": "Cảnh báo: TUYỆT ĐỐI KHÔNG dùng 吗 khi câu đã có từ để hỏi như 什么 (cái gì), 谁 (ai), 哪儿 (đâu)!",
        "common_mistakes": "Nói sai '你叫什么名字吗?' (dư 吗 vì đã có 什么).",
        "rhyme_vi": "Muốn hỏi Có–Không, thêm 吗 cuối câu; đã có 'gì, đâu' thì 吗 đi ngủ!",
        "pairs": [
            {
                "without_zh": "你好。",
                "without_py": "Nǐ hǎo.",
                "without_vi": "Xin chào / Bạn khỏe.",
                "with_zh": "你好吗？",
                "with_py": "Nǐ hǎo ma?",
                "with_vi": "Bạn có khỏe không?",
                "diff": "Chỉ cần gắn 吗 cuối câu, câu chào thành câu hỏi thăm sức khỏe."
            },
            {
                "without_zh": "你是越南人。",
                "without_py": "Nǐ shì Yuènán rén.",
                "without_vi": "Bạn là người Việt Nam.",
                "with_zh": "你是越南人吗？",
                "with_py": "Nǐ shì Yuènán rén ma?",
                "with_vi": "Bạn có phải người Việt Nam không?",
                "diff": "Không cần đổi vị trí từ như tiếng Anh, chỉ thêm 吗 ở cuối!"
            }
        ],
    },
    {
        "hanzi": "呢",
        "pinyin": "ne",
        "tone_number": 5,
        "hsk_level": 1,
        "function_vi": "Hỏi ngược lại theo ngữ cảnh ('còn... thì sao?'), hỏi vị trí ('... đâu rồi?'), hoặc làm mềm giọng.",
        "position_vi": "[Danh từ / Đại từ] + 呢 ?  hoặc cuối câu kể để nhấn nhẹ",
        "vi_equivalent": "Gần giống 'thì sao?', 'đâu rồi?', 'đấy chứ!' trong tiếng Việt.",
        "vi_warning": "Cảnh báo: 呢 KHÔNG dùng để hỏi Có/Không như 吗. Nó cần ngữ cảnh phía trước!",
        "common_mistakes": "Dùng 呢 thay cho 吗 khi mới mở lời chưa có ngữ cảnh.",
        "rhyme_vi": "Hỏi lại 'còn bạn?', đặt 呢 thật duyên; tìm đồ 'đâu nhỉ?', cũng 呢 gọi tên!",
        "pairs": [
            {
                "without_zh": "我很好。",
                "without_py": "Wǒ hěn hǎo.",
                "without_vi": "Tôi rất khỏe.",
                "with_zh": "我很好，你呢？",
                "with_py": "Wǒ hěn hǎo, nǐ ne?",
                "with_vi": "Tôi rất khỏe, còn bạn thì sao?",
                "diff": "你呢？ ngắn gọn thay cho cả câu hỏi lặp lại 'Bạn có khỏe không?'."
            },
            {
                "without_zh": "我的书。",
                "without_py": "Wǒ de shū.",
                "without_vi": "Quyển sách của tôi. (chỉ là cụm danh từ)",
                "with_zh": "我的书呢？",
                "with_py": "Wǒ de shū ne?",
                "with_vi": "Sách của tôi đâu rồi nhỉ?",
                "diff": "Danh từ + 呢？ tự động mang nghĩa hỏi đồ vật/người đó đang ở đâu."
            }
        ],
    },
    {
        "hanzi": "吧",
        "pinyin": "ba",
        "tone_number": 5,
        "hsk_level": 1,
        "function_vi": "Đề nghị nhẹ nhàng ('nhé/đi'), phỏng đoán ('chắc là...'), hoặc đồng ý thoải mái ('thôi được').",
        "position_vi": "Cuối câu đề nghị / câu phỏng đoán + 吧",
        "vi_equivalent": "Rất giống 'nhé', 'đi', 'chắc là... nhỉ' trong tiếng Việt.",
        "vi_warning": "Cảnh báo: Dùng 吧 khi đoán có cơ sở (70-80% chắc); nếu hoàn toàn không biết thì dùng 吗.",
        "common_mistakes": "Quên thêm 吧 khi rủ rê khiến câu nghe giống ra lệnh cứng nhắc.",
        "rhyme_vi": "Rủ bạn đi chơi, thêm 吧 nhẹ nhàng; đoán điều gì đó, 吧 càng dễ thương!",
        "pairs": [
            {
                "without_zh": "我们走。",
                "without_py": "Wǒmen zǒu.",
                "without_vi": "Chúng ta đi. (giọng thông báo/mệnh lệnh)",
                "with_zh": "我们走吧！",
                "with_py": "Wǒmen zǒu ba!",
                "with_vi": "Chúng mình đi thôi nhé!",
                "diff": "Thêm 吧 biến câu thông báo thành lời rủ rê thân thiện."
            },
            {
                "without_zh": "你是老师吗？",
                "without_py": "Nǐ shì lǎoshī ma?",
                "without_vi": "Bạn có phải giáo viên không? (chưa biết gì)",
                "with_zh": "你是老师吧？",
                "with_py": "Nǐ shì lǎoshī ba?",
                "with_vi": "Bạn chắc là giáo viên nhỉ? (đã đoán trước)",
                "diff": "吧 thể hiện người nói đã có suy đoán và muốn xác nhận."
            }
        ],
    },
    {
        "hanzi": "啊",
        "pinyin": "a",
        "tone_number": 5,
        "hsk_level": 2,
        "function_vi": "Thể hiện cảm thán, thân mật, nhắc nhở nhẹ nhàng hoặc làm mềm câu hỏi.",
        "position_vi": "Cuối câu cảm thán / chào hỏi / nhắc nhở + 啊",
        "vi_equivalent": "Giống 'à', 'nha', 'quá đi', 'ơi' cuối câu tiếng Việt.",
        "vi_warning": "Cảnh báo: 啊 thay đổi sắc thái theo ngữ điệu; trong văn viết trang trọng nên hạn chế dùng.",
        "common_mistakes": "Bỏ qua trợ từ ngữ khí khiến hội thoại nghe khô cứng như robot.",
        "rhyme_vi": "Ngạc nhiên, thân mật, nhắc nhau nhẹ lời — cuối câu thêm 啊 nghe vui cả trời!",
        "pairs": [
            {
                "without_zh": "真好！",
                "without_py": "Zhēn hǎo!",
                "without_vi": "Thật tốt!",
                "with_zh": "真好啊！",
                "with_py": "Zhēn hǎo a!",
                "with_vi": "Thật tuyệt quá đi à!",
                "diff": "啊 kéo dài cảm xúc khen ngợi, tự nhiên hơn hẳn."
            },
            {
                "without_zh": "快点！",
                "without_py": "Kuài diǎn!",
                "without_vi": "Nhanh lên! (khá gắt)",
                "with_zh": "快点啊！",
                "with_py": "Kuài diǎn a!",
                "with_vi": "Nhanh lên nào / nhanh lên nha!",
                "diff": "啊 làm dịu mệnh lệnh thành lời giục thân mật."
            }
        ],
    },
    {
        "hanzi": "把",
        "pinyin": "bǎ",
        "tone_number": 3,
        "hsk_level": 3,
        "function_vi": "Đưa TÂN NGỮ (đồ vật xác định) lên TRƯỚC động từ để nhấn mạnh sự tác động, xử lý hay thay đổi vị trí của nó.",
        "position_vi": "[Chủ ngữ] + 把 + [Tân ngữ xác định] + [Động từ + Thành phần kết quả/vị trí]",
        "vi_equivalent": "Gần giống 'đem... (đặt/làm...)', 'lấy... (bỏ vào...)' trong tiếng Việt.",
        "vi_warning": "Cảnh báo: Sau động từ trong câu 把 BẮT BUỘC có thành phần kết quả/vị trí/了! Không nói cụt '我把书看'.",
        "common_mistakes": "Dùng 把 cho động từ không tác động thay đổi vật (như 喜欢, 知道, 是).",
        "rhyme_vi": "Đem vật xử lý, 把 kéo lên đầu; sau động từ nhớ gắn đuôi kết quả!",
        "pairs": [
            {
                "without_zh": "我放书在桌子上。",
                "without_py": "(Sai ngữ pháp Trung!)",
                "without_vi": "Tôi đặt sách lên bàn. (trật tự tiếng Việt không dùng trực tiếp được)",
                "with_zh": "我把书放在桌子上。",
                "with_py": "Wǒ bǎ shū fàng zài zhuōzi shàng.",
                "with_vi": "Tôi (đem) quyển sách đặt lên trên bàn.",
                "diff": "Khi nói 'đặt cái gì Ở ĐÂU', tiếng Trung gần như bắt buộc dùng khung 把."
            },
            {
                "without_zh": "我喝了茶。",
                "without_py": "Wǒ hē le chá.",
                "without_vi": "Tôi đã uống trà.",
                "with_zh": "我把茶喝完了。",
                "with_py": "Wǒ bǎ chá hē wán le.",
                "with_vi": "Tôi đã uống cạn sạch cốc trà rồi.",
                "diff": "Câu 把 nhấn mạnh kết quả tác động lên cốc trà (đã hết sạch)."
            }
        ],
    },
    {
        "hanzi": "被",
        "pinyin": "bèi",
        "tone_number": 4,
        "hsk_level": 3,
        "function_vi": "Tạo câu BỊ ĐỘNG (nhấn mạnh chủ thể chịu tác động, thường là việc ngoài ý muốn).",
        "position_vi": "[Đối tượng chịu tác động] + 被 + ([Tác nhân]) + [Động từ + Kết quả]",
        "vi_equivalent": "Rất giống 'bị' (đôi khi 'được') trong tiếng Việt.",
        "vi_warning": "Cảnh báo: Không phải mọi câu 'được' trong tiếng Việt đều dịch bằng 被; với chuyện vui thường dùng câu chủ động hơn.",
        "common_mistakes": "Quên thành phần kết quả/了 sau động từ trong câu 被.",
        "rhyme_vi": "Chịu điều bất ngờ, chữ 被 đứng ra; giống chữ 'bị' Việt nhưng nhớ kết quả!",
        "pairs": [
            {
                "without_zh": "弟弟吃了蛋糕。",
                "without_py": "Dìdi chī le dàngāo.",
                "without_vi": "Em trai đã ăn bánh kem.",
                "with_zh": "蛋糕被弟弟吃完了。",
                "with_py": "Dàngāo bèi dìdi chī wán le.",
                "with_vi": "Bánh kem bị em trai ăn hết mất rồi.",
                "diff": "Đưa 'bánh kem' lên làm chủ ngữ để nhấn mạnh sự tiếc nuối."
            },
            {
                "without_zh": "我拿走了伞。",
                "without_py": "Wǒ ná zǒu le sǎn.",
                "without_vi": "Tôi đã cầm chiếc ô đi.",
                "with_zh": "我的伞被人拿走了。",
                "with_py": "Wǒ de sǎn bèi rén ná zǒu le.",
                "with_vi": "Ô của tôi bị ai đó cầm đi mất rồi.",
                "diff": "Dùng 被人 khi không biết rõ người gây ra hành động."
            }
        ],
    },
    {
        "hanzi": "就",
        "pinyin": "jiù",
        "tone_number": 4,
        "hsk_level": 2,
        "function_vi": "Nhấn mạnh việc xảy ra SỚM, NHANH, DỄ DÀNG, hoặc kết nối 'hễ... thì liền...'.",
        "position_vi": "[Thời gian / Điều kiện] + 就 + [Động từ]",
        "vi_equivalent": "Gần giống 'liền', 'đã... ngay rồi', 'thì' trong tiếng Việt.",
        "vi_warning": "Cảnh báo: Câu có 就 thường đi kèm 了 cuối câu khi nói chuyện đã xong sớm; ngược hoàn toàn với 才!",
        "common_mistakes": "Nhầm 就 (sớm/nhanh) với 才 (muộn/khó/mãi mới).",
        "rhyme_vi": "Nhanh, sớm, dễ dàng — gọi ngay bạn 就; chậm, muộn, gian nan — để 才 đứng sau!",
        "pairs": [
            {
                "without_zh": "他七点来。",
                "without_py": "Tā qī diǎn lái.",
                "without_vi": "7 giờ anh ấy đến. (trung tính)",
                "with_zh": "他七点就来了。",
                "with_py": "Tā qī diǎn jiù lái le.",
                "with_vi": "Mới 7 giờ anh ấy đã đến rồi! (người nói thấy RẤT SỚM)",
                "diff": "就 mang cảm nhận chủ quan rằng thời điểm đó sớm/nhanh hơn dự kiến."
            },
            {
                "without_zh": "我学十分钟会。",
                "without_py": "(Chưa tự nhiên)",
                "with_zh": "我学了十分钟就会了。",
                "with_py": "Wǒ xué le shí fēnzhōng jiù huì le.",
                "with_vi": "Tôi học mới 10 phút là biết làm liền!",
                "diff": "Nhấn mạnh thời gian ngắn mà đạt kết quả dễ dàng."
            }
        ],
    },
    {
        "hanzi": "才",
        "pinyin": "cái",
        "tone_number": 2,
        "hsk_level": 2,
        "function_vi": "Nhấn mạnh việc xảy ra MUỘN, CHẬM, KHÓ KHĂN, hoặc điều kiện cần ('mãi mới...', 'chỉ mới...').",
        "position_vi": "[Thời gian / Số lượng] + 才 + [Động từ] (KHÔNG thêm 了 cuối câu)",
        "vi_equivalent": "Rất giống 'mới', 'mãi mới' trong tiếng Việt.",
        "vi_warning": "Cảnh báo: Câu có 才 thường KHÔNG thêm 了 ở cuối câu (sai: 他九点才来了 → đúng: 他九点才来).",
        "common_mistakes": "Thêm 了 vào cuối câu có 才 vì thói quen dịch chữ 'rồi'.",
        "rhyme_vi": "Mãi mới đến nơi, dùng 才 kể khổ; nhớ quy tắc vàng: có 才 không 了!",
        "pairs": [
            {
                "without_zh": "他九点来。",
                "without_py": "Tā jiǔ diǎn lái.",
                "without_vi": "9 giờ anh ấy đến.",
                "with_zh": "他九点才来。",
                "with_py": "Tā jiǔ diǎn cái lái.",
                "with_vi": "Tận 9 giờ anh ấy mới đến! (người nói thấy MUỘN)",
                "diff": "Đối lập trực tiếp với 就: 才 thể hiện cảm giác chậm trễ, chờ lâu."
            },
            {
                "without_zh": "他来了一天。",
                "without_py": "Tā lái le yī tiān.",
                "without_vi": "Anh ấy đến được 1 ngày rồi.",
                "with_zh": "他才来一天。",
                "with_py": "Tā cái lái yī tiān.",
                "with_vi": "Anh ấy mới đến có một ngày thôi (ít quá).",
                "diff": "才 trước động từ còn nhấn mạnh số lượng ít hoặc mới bắt đầu."
            }
        ],
    },
    {
        "hanzi": "都",
        "pinyin": "dōu",
        "tone_number": 1,
        "hsk_level": 1,
        "function_vi": "Bao quát TẤT CẢ các đối tượng đứng TRƯỚC nó ('đều').",
        "position_vi": "[Chủ ngữ số nhiều] + 都 + [Động từ / Tính từ]",
        "vi_equivalent": "Giống hệt chữ 'đều' trong tiếng Việt!",
        "vi_warning": "Cảnh báo: 都 chỉ bao quát phần ĐỨNG TRƯỚC nó! Muốn nói 'tôi thích tất cả', phải đảo 'tất cả' lên trước 都.",
        "common_mistakes": "Nói sai '我都喜欢这些书' (sai ý thành 'tôi đều thích') → đúng: '这些书我都喜欢'.",
        "rhyme_vi": "Chữ 都 giống 'đều', chỉ gom phía trước; muốn gom đồ vật, đưa lên trước 都!",
        "pairs": [
            {
                "without_zh": "我们是学生。",
                "without_py": "Wǒmen shì xuésheng.",
                "without_vi": "Chúng tôi là học sinh.",
                "with_zh": "我们都是学生。",
                "with_py": "Wǒmen dōu shì xuésheng.",
                "with_vi": "Chúng tôi đều là học sinh cả.",
                "diff": "都 nhấn mạnh không sót một ai trong nhóm 'chúng tôi'."
            },
            {
                "without_zh": "我不喝咖啡。",
                "without_py": "Wǒ bù hē kāfēi.",
                "without_vi": "Tôi không uống cà phê.",
                "with_zh": "我一点儿也不喝 / 我们都不喝咖啡。",
                "with_py": "Wǒmen dōu bù hē kāfēi.",
                "with_vi": "Chúng tôi chẳng ai uống cà phê cả (phủ định toàn bộ).",
                "diff": "都不 = tất cả đều không; 不都 = không phải tất cả đều."
            }
        ],
    },
]

TOPICS_AND_LESSONS = [
    {
        "level_code": 0,
        "topic_name": "Làm quen âm thanh & Chữ tượng hình",
        "topic_icon": "music",
        "lessons": [
            {
                "code": "L0-1",
                "title": "4 Thanh điệu & Thanh nhẹ",
                "subtitle": "Nghe phân biệt ngay cao độ 4 thanh bằng câu vần Việt",
                "estimated_minutes": 10,
                "focus_particle_hanzi": "吗",
                "pattern_title": "4 Thanh điệu: Ngang – Vút – Võng – Rơi",
                "pattern_formula": "Thanh 1 (ā) · Thanh 2 (á) · Thanh 3 (ǎ) · Thanh 4 (à) · Thanh nhẹ (a)",
                "pattern_note": "Lưu ý gần đúng: Thanh 2 gần dấu sắc nhưng kéo đều từ giữa lên cao; Thanh 3 gần dấu hỏi nhưng hạ sâu rồi hơi nhấc; Thanh 4 rơi dứt khoát từ cao xuống thấp. Luôn nghe âm mẫu chuẩn!",
                "scene_illustration": "tones",
                "scene_description": "Cô giáo đang luyện phát âm 4 thanh điệu với chữ 'ma' — chỉ đổi thanh điệu là đổi hoàn toàn nghĩa!",
                "words": [
                    {
                        "hanzi": "妈", "traditional": "媽", "pinyin": "mā", "tone_numbers": "1",
                        "han_viet": "MA", "han_viet_guessable": 0, "meaning_vi": "mẹ, má",
                        "pos": "danh từ", "hsk_level": 1, "illustration_key": "mom",
                        "mnemonics": [
                            ("bộ thủ", "女 (phụ nữ) + 马 (mã – mượn âm 'ma') → người phụ nữ gọi là 'má/mẹ'."),
                            ("câu vần", "Thanh 1 ngang cao như tiếng ngân dài: mā – gọi mẹ hiền hòa!")
                        ],
                        "examples": [
                            {"zh": "妈妈好！", "py": "Māma hǎo!", "vi": "Con chào mẹ ạ!"},
                            {"zh": "这是我妈妈。", "py": "Zhè shì wǒ māma.", "vi": "Đây là mẹ của tôi."}
                        ]
                    },
                    {
                        "hanzi": "麻", "traditional": "麻", "pinyin": "má", "tone_numbers": "2",
                        "han_viet": "MA", "han_viet_guessable": 1, "meaning_vi": "cây gai, tê (rần), vừng/mè",
                        "pos": "danh từ / tính từ", "hsk_level": 2, "illustration_key": "sesame",
                        "mnemonics": [
                            ("Hán Việt", "Hán Việt 'ma' (trong 'tê ma', 'mè') — nghe phát đoán được ngay!"),
                            ("câu vần", "Thanh 2 vút lên như đang ngạc nhiên hỏi 'hả?': má!")
                        ],
                        "examples": [
                            {"zh": "芝麻很香。", "py": "Zhīma hěn xiāng.", "vi": "Hạt mè rất thơm."},
                            {"zh": "手有点麻。", "py": "Shǒu yǒudiǎn má.", "vi": "Tay hơi bị tê."}
                        ]
                    },
                    {
                        "hanzi": "马", "traditional": "馬", "pinyin": "mǎ", "tone_numbers": "3",
                        "han_viet": "MÃ", "han_viet_guessable": 1, "meaning_vi": "con ngựa",
                        "pos": "danh từ", "hsk_level": 1, "illustration_key": "horse",
                        "mnemonics": [
                            ("Hán Việt", "Hán Việt 'mã' (bạch mã, thiên lý mã) — cực dễ nhớ!"),
                            ("câu vần", "Thanh 3 võng xuống như lưng ngựa cong: mǎ!")
                        ],
                        "examples": [
                            {"zh": "一匹马。", "py": "Yī pǐ mǎ.", "vi": "Một con ngựa."},
                            {"zh": "马跑得很快。", "py": "Mǎ pǎo de hěn kuài.", "vi": "Ngựa chạy rất nhanh."}
                        ]
                    },
                    {
                        "hanzi": "骂", "traditional": "罵", "pinyin": "mà", "tone_numbers": "4",
                        "han_viet": "MẠ", "han_viet_guessable": 0, "meaning_vi": "mắng, trách mắng",
                        "pos": "động từ", "hsk_level": 3, "illustration_key": "scold",
                        "mnemonics": [
                            ("bộ thủ", "Hai cái miệng (口口) ở trên con ngựa (马) → mở miệng to tiếng mắng!"),
                            ("câu vần", "Thanh 4 rơi liền dứt khoát từ cao xuống: mà!")
                        ],
                        "examples": [
                            {"zh": "别骂他。", "py": "Bié mà tā.", "vi": "Đừng mắng anh ấy."},
                            {"zh": "妈妈没骂我。", "py": "Māma méi mà wǒ.", "vi": "Mẹ không mắng tôi."}
                        ]
                    },
                    {
                        "hanzi": "好", "traditional": "好", "pinyin": "hǎo", "tone_numbers": "3",
                        "han_viet": "HẢO", "han_viet_guessable": 1, "meaning_vi": "tốt, khỏe, ngon",
                        "pos": "tính từ", "hsk_level": 1, "illustration_key": "good",
                        "mnemonics": [
                            ("bộ thủ", "女 (mẹ/nữ) + 子 (con/tử) → có mẹ có con sum vầy là TỐT lành!"),
                            ("Hán Việt", "Hán Việt 'hảo' (hoàn hảo, hảo hạng).")
                        ],
                        "examples": [
                            {"zh": "你好！", "py": "Nǐ hǎo!", "vi": "Xin chào!"},
                            {"zh": "今天天气很好。", "py": "Jīntiān tiānqì hěn hǎo.", "vi": "Hôm nay thời tiết rất đẹp."}
                        ]
                    },
                    {
                        "hanzi": "你", "traditional": "你", "pinyin": "nǐ", "tone_numbers": "3",
                        "han_viet": "NHĨ", "han_viet_guessable": 0, "meaning_vi": "bạn, cậu, anh/chị",
                        "pos": "đại từ", "hsk_level": 1, "illustration_key": "you",
                        "mnemonics": [
                            ("bộ thủ", "亻(người đứng bên trái) → chỉ người đang đối diện nói chuyện với mình."),
                            ("câu vần", "Gặp hai thanh 3 (nǐ + hǎo), chữ đầu đổi lên thanh 2 thành ní hǎo!")
                        ],
                        "examples": [
                            {"zh": "你好吗？", "py": "Nǐ hǎo ma?", "vi": "Bạn có khỏe không?"},
                            {"zh": "谢谢你。", "py": "Xièxie nǐ.", "vi": "Cảm ơn bạn."}
                        ]
                    },
                ],
                "sentences": [
                    {
                        "speaker": "Minh", "context_role": "dialogue",
                        "hanzi": "妈妈你好吗？", "pinyin": "Māma nǐ hǎo ma?",
                        "natural_vi": "Mẹ ơi, mẹ có khỏe không ạ?",
                        "chunks": [
                            {"text": "妈妈", "pinyin": "Māma", "tone_numbers": "1,5", "gloss_xuoi": "mẹ", "role": "S"},
                            {"text": "你", "pinyin": "nǐ", "tone_numbers": "3", "gloss_xuoi": "người (mẹ)", "role": "S"},
                            {"text": "好", "pinyin": "hǎo", "tone_numbers": "3", "gloss_xuoi": "khỏe", "role": "V"},
                            {"text": "吗？", "pinyin": "ma?", "tone_numbers": "5", "gloss_xuoi": "(không?)", "role": "C"}
                        ]
                    },
                    {
                        "speaker": "Mẹ", "context_role": "dialogue",
                        "hanzi": "我很好。", "pinyin": "Wǒ hěn hǎo.",
                        "natural_vi": "Mẹ rất khỏe.",
                        "chunks": [
                            {"text": "我", "pinyin": "Wǒ", "tone_numbers": "3", "gloss_xuoi": "tôi/mẹ", "role": "S"},
                            {"text": "很", "pinyin": "hěn", "tone_numbers": "3", "gloss_xuoi": "rất", "role": "ADV"},
                            {"text": "好。", "pinyin": "hǎo.", "tone_numbers": "3", "gloss_xuoi": "khỏe", "role": "V"}
                        ]
                    },
                    {
                        "speaker": "Minh", "context_role": "dialogue",
                        "hanzi": "马跑得很快。", "pinyin": "Mǎ pǎo de hěn kuài.",
                        "natural_vi": "Con ngựa chạy rất nhanh.",
                        "chunks": [
                            {"text": "马", "pinyin": "Mǎ", "tone_numbers": "3", "gloss_xuoi": "ngựa", "role": "S"},
                            {"text": "跑", "pinyin": "pǎo", "tone_numbers": "3", "gloss_xuoi": "chạy", "role": "V"},
                            {"text": "得很快。", "pinyin": "de hěn kuài.", "tone_numbers": "5,3,4", "gloss_xuoi": "(đến mức) rất nhanh", "role": "C"}
                        ]
                    },
                ],
                "exercises": [
                    {
                        "kind": "listen_pic", "step_number": 5, "sort_order": 1,
                        "data": {
                            "prompt_zh": "马", "prompt_py": "mǎ", "time_limit_sec": 5,
                            "correct_idx": 1,
                            "options": [
                                {"label": "Mẹ (mā)", "illustration_key": "mom"},
                                {"label": "Con ngựa (mǎ)", "illustration_key": "horse"},
                                {"label": "Tốt / Khỏe (hǎo)", "illustration_key": "good"},
                                {"label": "Mắng (mà)", "illustration_key": "scold"}
                            ]
                        }
                    },
                    {
                        "kind": "listen_pic", "step_number": 5, "sort_order": 2,
                        "data": {
                            "prompt_zh": "妈妈", "prompt_py": "māma", "time_limit_sec": 5,
                            "correct_idx": 0,
                            "options": [
                                {"label": "Mẹ (māma)", "illustration_key": "mom"},
                                {"label": "Con ngựa (mǎ)", "illustration_key": "horse"},
                                {"label": "Hạt mè (má)", "illustration_key": "sesame"},
                                {"label": "Bạn (nǐ)", "illustration_key": "you"}
                            ]
                        }
                    },
                    {
                        "kind": "forward_gloss", "step_number": 5, "sort_order": 3,
                        "data": {
                            "natural_vi": "Mẹ ơi, mẹ có khỏe không?",
                            "steps": [
                                {"zh": "妈妈", "py": "Māma", "role": "S", "options": ["Mẹ", "Con ngựa", "Bố"], "correct_idx": 0},
                                {"zh": "好", "py": "hǎo", "role": "V", "options": ["chạy", "khỏe / tốt", "mắng"], "correct_idx": 1},
                                {"zh": "吗？", "py": "ma?", "role": "C", "options": ["rồi", "của", "(hỏi) không?"], "correct_idx": 2}
                            ]
                        }
                    },
                    {
                        "kind": "order_chunks", "step_number": 5, "sort_order": 4,
                        "data": {
                            "prompt_vi": "Bạn có khỏe không?",
                            "rule_hint": "Tiếng Trung giữ nguyên khung [Chủ ngữ + Vị ngữ] rồi gắn 吗 ở cuối câu!",
                            "slots": [
                                {"role": "S", "label": "Chủ ngữ", "expected_zh": "你", "py": "Nǐ"},
                                {"role": "V", "label": "Vị ngữ", "expected_zh": "好", "py": "hǎo"},
                                {"role": "C", "label": "Trợ từ hỏi", "expected_zh": "吗？", "py": "ma?"}
                            ]
                        }
                    },
                ],
            },
            {
                "code": "L0-2",
                "title": "Bộ thủ kể chuyện: Nhìn chữ đoán nghĩa",
                "subtitle": "Nhớ chữ Hán như xem tranh bằng cách ghép 6 bộ thủ cốt lõi",
                "estimated_minutes": 12,
                "focus_particle_hanzi": "都",
                "pattern_title": "Ghép bộ thủ tạo nghĩa + Trợ từ 都 (đều)",
                "pattern_formula": "[Chủ ngữ số nhiều] + 都 + [Động từ / Tính từ]",
                "pattern_note": "Mỗi chữ Hán ghép từ những khối ý nghĩa có sẵn. Nhìn thấy 亻là liên quan tới Người, 木 là Cây, 日 là Mặt trời, 月 là Mặt trăng!",
                "scene_illustration": "park",
                "scene_description": "Buổi sáng sáng sủa ở công viên, mọi người đang nghỉ ngơi dưới tán cây xanh.",
                "words": [
                    {
                        "hanzi": "休", "traditional": "休", "pinyin": "xiū", "tone_numbers": "1",
                        "han_viet": "HƯU", "han_viet_guessable": 1, "meaning_vi": "nghỉ ngơi",
                        "pos": "động từ", "hsk_level": 2, "illustration_key": "rest",
                        "mnemonics": [
                            ("bộ thủ", "亻(người) + 木 (cây) → người tựa lưng vào gốc cây là NGHỈ NGƠI!"),
                            ("Hán Việt", "Hán Việt 'hưu' (về hưu, nghỉ hưu).")
                        ],
                        "examples": [
                            {"zh": "我休息一下。", "py": "Wǒ xiūxi yīxià.", "vi": "Tôi nghỉ ngơi một chút."},
                            {"zh": "我们都休息吧。", "py": "Wǒmen dōu xiūxi ba.", "vi": "Chúng ta đều nghỉ ngơi đi."}
                        ]
                    },
                    {
                        "hanzi": "明", "traditional": "明", "pinyin": "míng", "tone_numbers": "2",
                        "han_viet": "MINH", "han_viet_guessable": 1, "meaning_vi": "sáng sủa, rõ ràng, ngày mai",
                        "pos": "tính từ", "hsk_level": 1, "illustration_key": "bright",
                        "mnemonics": [
                            ("bộ thủ", "日 (mặt trời) + 月 (mặt trăng) → có cả mặt trời lẫn mặt trăng thì SÁNG rực!"),
                            ("Hán Việt", "Hán Việt 'minh' (thông minh, bình minh, quang minh).")
                        ],
                        "examples": [
                            {"zh": "明天见！", "py": "Míngtiān jiàn!", "vi": "Ngày mai gặp lại!"},
                            {"zh": "我明白了。", "py": "Wǒ míngbai le.", "vi": "Tôi hiểu rõ rồi."}
                        ]
                    },
                    {
                        "hanzi": "看", "traditional": "看", "pinyin": "kàn", "tone_numbers": "4",
                        "han_viet": "KHÁN", "han_viet_guessable": 1, "meaning_vi": "nhìn, xem, đọc",
                        "pos": "động từ", "hsk_level": 1, "illustration_key": "look",
                        "mnemonics": [
                            ("bộ thủ", "手 (bàn tay ở trên) + 目 (con mắt ở dưới) → đưa tay che nắng lên trán để NHÌN ra xa!"),
                            ("Hán Việt", "Hán Việt 'khán' (khán giả, khán đài).")
                        ],
                        "examples": [
                            {"zh": "我看书。", "py": "Wǒ kàn shū.", "vi": "Tôi đọc sách."},
                            {"zh": "大家都在看。", "py": "Dàjiā dōu zài kàn.", "vi": "Mọi người đều đang xem."}
                        ]
                    },
                    {
                        "hanzi": "人", "traditional": "人", "pinyin": "rén", "tone_numbers": "2",
                        "han_viet": "NHÂN", "han_viet_guessable": 1, "meaning_vi": "người",
                        "pos": "danh từ", "hsk_level": 1, "illustration_key": "person",
                        "mnemonics": [
                            ("bộ thủ", "Hai nét tựa vào nhau như hai chân người đang bước đi."),
                            ("Hán Việt", "Hán Việt 'nhân' (nhân loại, siêu nhân).")
                        ],
                        "examples": [
                            {"zh": "我是越南人。", "py": "Wǒ shì Yuènán rén.", "vi": "Tôi là người Việt Nam."},
                            {"zh": "人很多。", "py": "Rén hěn duō.", "vi": "Rất đông người."}
                        ]
                    },
                    {
                        "hanzi": "木", "traditional": "木", "pinyin": "mù", "tone_numbers": "4",
                        "han_viet": "MỘC", "han_viet_guessable": 1, "meaning_vi": "cây, gỗ",
                        "pos": "danh từ", "hsk_level": 2, "illustration_key": "tree",
                        "mnemonics": [
                            ("bộ thủ", "Thân cây thẳng đứng, cành ngang và hai rễ xòe xuống đất."),
                            ("Hán Việt", "Hán Việt 'mộc' (thợ mộc, thảo mộc).")
                        ],
                        "examples": [
                            {"zh": "木头桌子。", "py": "Mùtou zhuōzi.", "vi": "Cái bàn bằng gỗ."},
                            {"zh": "休字左边是人，右边是木。", "py": "Xiū zì zuǒbiān shì rén, yòubiān shì mù.", "vi": "Chữ 休 bên trái là người, bên phải là cây."}
                        ]
                    },
                    {
                        "hanzi": "都", "traditional": "都", "pinyin": "dōu", "tone_numbers": "1",
                        "han_viet": "ĐÔ", "han_viet_guessable": 0, "meaning_vi": "đều (tất cả)",
                        "pos": "phó từ", "hsk_level": 1, "illustration_key": "all",
                        "mnemonics": [
                            ("câu vần", "Chữ 都 giống 'đều', chỉ gom phía trước — đứng ngay trước động từ!")
                        ],
                        "examples": [
                            {"zh": "我们都很好。", "py": "Wǒmen dōu hěn hǎo.", "vi": "Chúng tôi đều rất khỏe."},
                            {"zh": "他们都看书。", "py": "Tāmen dōu kàn shū.", "vi": "Họ đều đọc sách."}
                        ]
                    },
                ],
                "sentences": [
                    {
                        "speaker": "Lan", "context_role": "dialogue",
                        "hanzi": "我们都休息。", "pinyin": "Wǒmen dōu xiūxi.",
                        "natural_vi": "Chúng ta đều nghỉ ngơi.",
                        "chunks": [
                            {"text": "我们", "pinyin": "Wǒmen", "tone_numbers": "3,5", "gloss_xuoi": "chúng tôi", "role": "S"},
                            {"text": "都", "pinyin": "dōu", "tone_numbers": "1", "gloss_xuoi": "đều", "role": "ADV"},
                            {"text": "休息。", "pinyin": "xiūxi.", "tone_numbers": "1,5", "gloss_xuoi": "nghỉ ngơi", "role": "V"}
                        ]
                    },
                    {
                        "speaker": "Hùng", "context_role": "dialogue",
                        "hanzi": "明天我们都看书。", "pinyin": "Míngtiān wǒmen dōu kàn shū.",
                        "natural_vi": "Ngày mai tất cả chúng ta đều đọc sách.",
                        "chunks": [
                            {"text": "明天", "pinyin": "Míngtiān", "tone_numbers": "2,1", "gloss_xuoi": "ngày mai", "role": "T"},
                            {"text": "我们", "pinyin": "wǒmen", "tone_numbers": "3,5", "gloss_xuoi": "chúng ta", "role": "S"},
                            {"text": "都", "pinyin": "dōu", "tone_numbers": "1", "gloss_xuoi": "đều", "role": "ADV"},
                            {"text": "看", "pinyin": "kàn", "tone_numbers": "4", "gloss_xuoi": "đọc/xem", "role": "V"},
                            {"text": "书。", "pinyin": "shū.", "tone_numbers": "1", "gloss_xuoi": "sách", "role": "O"}
                        ]
                    },
                    {
                        "speaker": "Lan", "context_role": "dialogue",
                        "hanzi": "我明白了。", "pinyin": "Wǒ míngbai le.",
                        "natural_vi": "Tôi hiểu rõ rồi!",
                        "chunks": [
                            {"text": "我", "pinyin": "Wǒ", "tone_numbers": "3", "gloss_xuoi": "tôi", "role": "S"},
                            {"text": "明白", "pinyin": "míngbai", "tone_numbers": "2,5", "gloss_xuoi": "hiểu rõ", "role": "V"},
                            {"text": "了。", "pinyin": "le.", "tone_numbers": "5", "gloss_xuoi": "rồi", "role": "C"}
                        ]
                    },
                ],
                "exercises": [
                    {
                        "kind": "listen_pic", "step_number": 5, "sort_order": 1,
                        "data": {
                            "prompt_zh": "休息", "prompt_py": "xiūxi", "time_limit_sec": 5,
                            "correct_idx": 0,
                            "options": [
                                {"label": "Nghỉ ngơi (người tựa cây)", "illustration_key": "rest"},
                                {"label": "Sáng rõ (trời + trăng)", "illustration_key": "bright"},
                                {"label": "Nhìn / xem (tay che mắt)", "illustration_key": "look"},
                                {"label": "Cây gỗ (mù)", "illustration_key": "tree"}
                            ]
                        }
                    },
                    {
                        "kind": "listen_pic", "step_number": 5, "sort_order": 2,
                        "data": {
                            "prompt_zh": "看", "prompt_py": "kàn", "time_limit_sec": 5,
                            "correct_idx": 2,
                            "options": [
                                {"label": "Nghỉ ngơi (xiū)", "illustration_key": "rest"},
                                {"label": "Người (rén)", "illustration_key": "person"},
                                {"label": "Nhìn / Xem (kàn)", "illustration_key": "look"},
                                {"label": "Sáng sủa (míng)", "illustration_key": "bright"}
                            ]
                        }
                    },
                    {
                        "kind": "forward_gloss", "step_number": 5, "sort_order": 3,
                        "data": {
                            "natural_vi": "Ngày mai chúng ta đều đọc sách.",
                            "steps": [
                                {"zh": "明天", "py": "Míngtiān", "role": "T", "options": ["Hôm qua", "Ngày mai", "Buổi tối"], "correct_idx": 1},
                                {"zh": "我们", "py": "wǒmen", "role": "S", "options": ["chúng ta", "họ", "mẹ"], "correct_idx": 0},
                                {"zh": "都", "py": "dōu", "role": "ADV", "options": ["rất", "không", "đều"], "correct_idx": 2},
                                {"zh": "看书。", "py": "kàn shū.", "role": "V", "options": ["nghỉ ngơi", "đọc sách", "chạy bộ"], "correct_idx": 1}
                            ]
                        }
                    },
                    {
                        "kind": "order_chunks", "step_number": 5, "sort_order": 4,
                        "data": {
                            "prompt_vi": "Chúng ta đều nghỉ ngơi.",
                            "rule_hint": "Phó từ 都 (đều) luôn đứng sau Chủ ngữ và TRƯỚC Động từ!",
                            "slots": [
                                {"role": "S", "label": "Chủ ngữ", "expected_zh": "我们", "py": "Wǒmen"},
                                {"role": "ADV", "label": "Phó từ", "expected_zh": "都", "py": "dōu"},
                                {"role": "V", "label": "Động từ", "expected_zh": "休息。", "py": "xiūxi."}
                            ]
                        }
                    },
                ],
            },
        ],
    },
    {
        "level_code": 1,
        "topic_name": "Giao tiếp hằng ngày & Khung câu cốt lõi",
        "topic_icon": "chat",
        "lessons": [
            {
                "code": "L1-1",
                "title": "Chào hỏi & Làm quen",
                "subtitle": "Khung câu Chủ – Động – Tân và hỏi Có/Không với 吗",
                "estimated_minutes": 15,
                "focus_particle_hanzi": "吗",
                "pattern_title": "Khung câu giới thiệu bản thân (giống hệt trật tự Việt!)",
                "pattern_formula": "[Chủ ngữ S] + 是 (là) + [Tân ngữ O] (+ 吗?)",
                "pattern_note": "Tin vui cho người Việt: khung Chủ – Động – Tân cơ bản của tiếng Trung giống hệt tiếng Việt! Bạn chỉ cần nhớ thêm 吗 ở cuối để hỏi.",
                "scene_illustration": "greeting",
                "scene_description": "Hai sinh viên mới gặp nhau ở cổng thư viện đại học và vui vẻ chào hỏi làm quen.",
                "words": [
                    {
                        "hanzi": "我", "traditional": "我", "pinyin": "wǒ", "tone_numbers": "3",
                        "han_viet": "NGÃ", "han_viet_guessable": 0, "meaning_vi": "tôi, mình, tớ",
                        "pos": "đại từ", "hsk_level": 1, "illustration_key": "me",
                        "mnemonics": [
                            ("bộ thủ", "Bàn tay cầm cây thương (戈) bảo vệ chính mình → TÔI."),
                            ("Hán Việt", "Hán Việt 'ngã' (bản ngã = cái tôi).")
                        ],
                        "examples": [
                            {"zh": "我是学生。", "py": "Wǒ shì xuésheng.", "vi": "Tôi là học sinh."},
                            {"zh": "我学习汉语。", "py": "Wǒ xuéxí Hànyǔ.", "vi": "Tôi học tiếng Trung."}
                        ]
                    },
                    {
                        "hanzi": "是", "traditional": "是", "pinyin": "shì", "tone_numbers": "4",
                        "han_viet": "THỊ", "han_viet_guessable": 0, "meaning_vi": "là, đúng vậy",
                        "pos": "động từ", "hsk_level": 1, "illustration_key": "yes",
                        "mnemonics": [
                            ("bộ thủ", "Mặt trời (日) soi thẳng chính giữa (正) → đúng đắn, chính LÀ."),
                            ("câu vần", "Chữ 是 nối danh từ như 'là'; nhưng gặp tính từ đừng cho 是 vào nha!")
                        ],
                        "examples": [
                            {"zh": "她是老师。", "py": "Tā shì lǎoshī.", "vi": "Cô ấy là giáo viên."},
                            {"zh": "你是越南人吗？", "py": "Nǐ shì Yuènán rén ma?", "vi": "Bạn có phải người Việt Nam không?"}
                        ]
                    },
                    {
                        "hanzi": "学生", "traditional": "學生", "pinyin": "xuésheng", "tone_numbers": "2,5",
                        "han_viet": "HỌC SINH", "han_viet_guessable": 1, "meaning_vi": "học sinh, sinh viên",
                        "pos": "danh từ", "hsk_level": 1, "illustration_key": "student",
                        "mnemonics": [
                            ("Hán Việt", "学生 = HỌC SINH — trùng khớp 100% âm và nghĩa tiếng Việt!")
                        ],
                        "examples": [
                            {"zh": "我是大学生。", "py": "Wǒ shì dàxuésheng.", "vi": "Tôi là sinh viên đại học."},
                            {"zh": "我们都是学生。", "py": "Wǒmen dōu shì xuésheng.", "vi": "Chúng tôi đều là học sinh."}
                        ]
                    },
                    {
                        "hanzi": "老师", "traditional": "老師", "pinyin": "lǎoshī", "tone_numbers": "3,1",
                        "han_viet": "LÃO SƯ", "han_viet_guessable": 1, "meaning_vi": "thầy giáo, cô giáo",
                        "pos": "danh từ", "hsk_level": 1, "illustration_key": "teacher",
                        "mnemonics": [
                            ("Hán Việt", "老师 = LÃO SƯ (thầy dạy) — cực kỳ quen thuộc với người Việt!")
                        ],
                        "examples": [
                            {"zh": "老师好！", "py": "Lǎoshī hǎo!", "vi": "Em chào thầy/cô ạ!"},
                            {"zh": "王老师很好。", "py": "Wáng lǎoshī hěn hǎo.", "vi": "Thầy Vương rất tốt bụng."}
                        ]
                    },
                    {
                        "hanzi": "越南", "traditional": "越南", "pinyin": "Yuènán", "tone_numbers": "4,2",
                        "han_viet": "VIỆT NAM", "han_viet_guessable": 1, "meaning_vi": "Việt Nam",
                        "pos": "danh từ riêng", "hsk_level": 1, "illustration_key": "vietnam",
                        "mnemonics": [
                            ("Hán Việt", "越南 = VIỆT NAM — nhớ ngay lập tức!")
                        ],
                        "examples": [
                            {"zh": "我是越南人。", "py": "Wǒ shì Yuènán rén.", "vi": "Tôi là người Việt Nam."},
                            {"zh": "我爱越南。", "py": "Wǒ ài Yuènán.", "vi": "Tôi yêu Việt Nam."}
                        ]
                    },
                    {
                        "hanzi": "谢谢", "traditional": "謝謝", "pinyin": "xièxie", "tone_numbers": "4,5",
                        "han_viet": "TẠ TẠ", "han_viet_guessable": 1, "meaning_vi": "cảm ơn",
                        "pos": "động từ", "hsk_level": 1, "illustration_key": "thanks",
                        "mnemonics": [
                            ("Hán Việt", "Tạ (cảm tạ, đa tạ) lặp 2 lần; chữ thứ hai đọc thanh nhẹ thật dịu.")
                        ],
                        "examples": [
                            {"zh": "谢谢老师！", "py": "Xièxie lǎoshī!", "vi": "Em cảm ơn cô/thầy!"},
                            {"zh": "谢谢你。", "py": "Xièxie nǐ.", "vi": "Cảm ơn bạn."}
                        ]
                    },
                ],
                "sentences": [
                    {
                        "speaker": "Minh", "context_role": "dialogue",
                        "hanzi": "你好！我是越南学生。", "pinyin": "Nǐ hǎo! Wǒ shì Yuènán xuésheng.",
                        "natural_vi": "Xin chào! Tôi là sinh viên Việt Nam.",
                        "chunks": [
                            {"text": "你好！", "pinyin": "Nǐ hǎo!", "tone_numbers": "3,3", "gloss_xuoi": "xin chào!", "role": "C"},
                            {"text": "我", "pinyin": "Wǒ", "tone_numbers": "3", "gloss_xuoi": "tôi", "role": "S"},
                            {"text": "是", "pinyin": "shì", "tone_numbers": "4", "gloss_xuoi": "là", "role": "V"},
                            {"text": "越南学生。", "pinyin": "Yuènán xuésheng.", "tone_numbers": "4,2,2,5", "gloss_xuoi": "Việt Nam / học sinh", "role": "O"}
                        ]
                    },
                    {
                        "speaker": "Linh", "context_role": "dialogue",
                        "hanzi": "你是老师吗？", "pinyin": "Nǐ shì lǎoshī ma?",
                        "natural_vi": "Bạn có phải là giáo viên không?",
                        "chunks": [
                            {"text": "你", "pinyin": "Nǐ", "tone_numbers": "3", "gloss_xuoi": "bạn", "role": "S"},
                            {"text": "是", "pinyin": "shì", "tone_numbers": "4", "gloss_xuoi": "là", "role": "V"},
                            {"text": "老师", "pinyin": "lǎoshī", "tone_numbers": "3,1", "gloss_xuoi": "giáo viên", "role": "O"},
                            {"text": "吗？", "pinyin": "ma?", "tone_numbers": "5", "gloss_xuoi": "(không?)", "role": "C"}
                        ]
                    },
                    {
                        "speaker": "Cô Vương", "context_role": "dialogue",
                        "hanzi": "我是汉语老师，谢谢你们！", "pinyin": "Wǒ shì Hànyǔ lǎoshī, xièxie nǐmen!",
                        "natural_vi": "Cô là giáo viên tiếng Trung, cảm ơn các em!",
                        "chunks": [
                            {"text": "我", "pinyin": "Wǒ", "tone_numbers": "3", "gloss_xuoi": "tôi/cô", "role": "S"},
                            {"text": "是", "pinyin": "shì", "tone_numbers": "4", "gloss_xuoi": "là", "role": "V"},
                            {"text": "汉语老师，", "pinyin": "Hànyǔ lǎoshī,", "tone_numbers": "4,3,3,1", "gloss_xuoi": "tiếng Trung / giáo viên", "role": "O"},
                            {"text": "谢谢", "pinyin": "xièxie", "tone_numbers": "4,5", "gloss_xuoi": "cảm ơn", "role": "V"},
                            {"text": "你们！", "pinyin": "nǐmen!", "tone_numbers": "3,5", "gloss_xuoi": "các bạn", "role": "O"}
                        ]
                    },
                ],
                "exercises": [
                    {
                        "kind": "listen_pic", "step_number": 5, "sort_order": 1,
                        "data": {
                            "prompt_zh": "老师", "prompt_py": "lǎoshī", "time_limit_sec": 5,
                            "correct_idx": 1,
                            "options": [
                                {"label": "Học sinh (xuésheng)", "illustration_key": "student"},
                                {"label": "Giáo viên (lǎoshī)", "illustration_key": "teacher"},
                                {"label": "Việt Nam (Yuènán)", "illustration_key": "vietnam"},
                                {"label": "Cảm ơn (xièxie)", "illustration_key": "thanks"}
                            ]
                        }
                    },
                    {
                        "kind": "listen_pic", "step_number": 5, "sort_order": 2,
                        "data": {
                            "prompt_zh": "学生", "prompt_py": "xuésheng", "time_limit_sec": 5,
                            "correct_idx": 0,
                            "options": [
                                {"label": "Học sinh (xuésheng)", "illustration_key": "student"},
                                {"label": "Giáo viên (lǎoshī)", "illustration_key": "teacher"},
                                {"label": "Nghỉ ngơi (xiūxi)", "illustration_key": "rest"},
                                {"label": "Mẹ (māma)", "illustration_key": "mom"}
                            ]
                        }
                    },
                    {
                        "kind": "forward_gloss", "step_number": 5, "sort_order": 3,
                        "data": {
                            "natural_vi": "Bạn có phải là sinh viên Việt Nam không?",
                            "steps": [
                                {"zh": "你", "py": "Nǐ", "role": "S", "options": ["Tôi", "Bạn", "Anh ấy"], "correct_idx": 1},
                                {"zh": "是", "py": "shì", "role": "V", "options": ["là", "ăn", "xem"], "correct_idx": 0},
                                {"zh": "越南学生", "py": "Yuènán xuésheng", "role": "O", "options": ["giáo viên Việt Nam", "sinh viên Việt Nam", "bạn học"], "correct_idx": 1},
                                {"zh": "吗？", "py": "ma?", "role": "C", "options": ["rồi", "nhé", "(hỏi) không?"], "correct_idx": 2}
                            ]
                        }
                    },
                    {
                        "kind": "order_chunks", "step_number": 5, "sort_order": 4,
                        "data": {
                            "prompt_vi": "Bạn có phải giáo viên không?",
                            "rule_hint": "Xếp theo khung: Chủ ngữ (你) → Động từ (是) → Tân ngữ (老师) → Trợ từ hỏi (吗).",
                            "slots": [
                                {"role": "S", "label": "Chủ ngữ", "expected_zh": "你", "py": "Nǐ"},
                                {"role": "V", "label": "Động từ", "expected_zh": "是", "py": "shì"},
                                {"role": "O", "label": "Tân ngữ", "expected_zh": "老师", "py": "lǎoshī"},
                                {"role": "C", "label": "Trợ từ hỏi", "expected_zh": "吗？", "py": "ma?"}
                            ]
                        }
                    },
                ],
            },
            {
                "code": "L1-2",
                "title": "Định ngữ đứng trước: Phá giải 'ngược tiếng'",
                "subtitle": "Hiểu xuôi cụm [Mô tả + 的 + Danh từ] như 漂亮的衣服 mà không cần dịch ngược",
                "estimated_minutes": 15,
                "focus_particle_hanzi": "的",
                "pattern_title": "Trật tự mô tả: Phẩm chất / Sở hữu + 的 + Danh từ",
                "pattern_formula": "[Chủ ngữ S] + [Động từ V] + [Mô tả + 的 + Danh từ O]",
                "pattern_note": "Bí quyết hết 'load lâu': khi nghe 漂亮的衣服, đừng chờ nghe hết rồi đảo thành 'áo đẹp'. Hãy tập nhìn thẳng thành hình ảnh: [đẹp] → [cái áo]!",
                "scene_illustration": "shop",
                "scene_description": "Hai người bạn đang chọn một chiếc áo đẹp và sách mới trong cửa tiệm nhỏ ấm cúng.",
                "words": [
                    {
                        "hanzi": "漂亮", "traditional": "漂亮", "pinyin": "piàoliang", "tone_numbers": "4,5",
                        "han_viet": "PHIÊU LƯỢNG", "han_viet_guessable": 0, "meaning_vi": "xinh đẹp, đẹp mắt",
                        "pos": "tính từ", "hsk_level": 1, "illustration_key": "pretty",
                        "mnemonics": [
                            ("hình ảnh", "Ánh sáng lung linh trên mặt nước (氵+ 亮 sáng) → đẹp rạng rỡ!"),
                            ("câu vần", "Đồ đẹp 漂亮 đứng trước danh từ, nối bằng chữ 的 chẳng hề chần chừ!")
                        ],
                        "examples": [
                            {"zh": "漂亮的衣服。", "py": "Piàoliang de yīfu.", "vi": "Bộ quần áo đẹp."},
                            {"zh": "这件衣服很漂亮。", "py": "Zhè jiàn yīfu hěn piàoliang.", "vi": "Chiếc áo này rất đẹp."}
                        ]
                    },
                    {
                        "hanzi": "衣服", "traditional": "衣服", "pinyin": "yīfu", "tone_numbers": "1,5",
                        "han_viet": "Y PHỤC", "han_viet_guessable": 1, "meaning_vi": "quần áo, trang phục",
                        "pos": "danh từ", "hsk_level": 1, "illustration_key": "clothes",
                        "mnemonics": [
                            ("Hán Việt", "衣服 = Y PHỤC (quần áo) — đoán nghĩa trong 1 giây!")
                        ],
                        "examples": [
                            {"zh": "我的衣服。", "py": "Wǒ de yīfu.", "vi": "Quần áo của tôi."},
                            {"zh": "我买漂亮的衣服。", "py": "Wǒ mǎi piàoliang de yīfu.", "vi": "Tôi mua quần áo đẹp."}
                        ]
                    },
                    {
                        "hanzi": "朋友", "traditional": "朋友", "pinyin": "péngyou", "tone_numbers": "2,5",
                        "han_viet": "BẰNG HỮU", "han_viet_guessable": 1, "meaning_vi": "bạn bè",
                        "pos": "danh từ", "hsk_level": 1, "illustration_key": "friend",
                        "mnemonics": [
                            ("bộ thủ", "朋 = hai mặt trăng (月月) sóng đôi bên nhau → bạn bè luôn đồng hành!"),
                            ("Hán Việt", "朋友 = BẰNG HỮU.")
                        ],
                        "examples": [
                            {"zh": "我的好朋友。", "py": "Wǒ de hǎo péngyou.", "vi": "Người bạn thân của tôi."},
                            {"zh": "你有很多朋友吗？", "py": "Nǐ yǒu hěn duō péngyou ma?", "vi": "Bạn có nhiều bạn bè không?"}
                        ]
                    },
                    {
                        "hanzi": "书", "traditional": "書", "pinyin": "shū", "tone_numbers": "1",
                        "han_viet": "THƯ", "han_viet_guessable": 1, "meaning_vi": "sách",
                        "pos": "danh từ", "hsk_level": 1, "illustration_key": "book",
                        "mnemonics": [
                            ("Hán Việt", "书 = THƯ (thư viện, đồ thư quán, tiểu thư).")
                        ],
                        "examples": [
                            {"zh": "三本书。", "py": "Sān běn shū.", "vi": "Ba quyển sách."},
                            {"zh": "这是我的汉语书。", "py": "Zhè shì wǒ de Hànyǔ shū.", "vi": "Đây là sách tiếng Trung của tôi."}
                        ]
                    },
                    {
                        "hanzi": "喜欢", "traditional": "喜歡", "pinyin": "xǐhuan", "tone_numbers": "3,5",
                        "han_viet": "HỶ HOAN", "han_viet_guessable": 1, "meaning_vi": "thích, yêu thích",
                        "pos": "động từ", "hsk_level": 1, "illustration_key": "heart",
                        "mnemonics": [
                            ("Hán Việt", "喜欢 = HỶ HOAN (vui mừng, thích thú).")
                        ],
                        "examples": [
                            {"zh": "我喜欢看书。", "py": "Wǒ xǐhuan kàn shū.", "vi": "Tôi thích đọc sách."},
                            {"zh": "我喜欢漂亮的衣服。", "py": "Wǒ xǐhuan piàoliang de yīfu.", "vi": "Tôi thích quần áo đẹp."}
                        ]
                    },
                    {
                        "hanzi": "图书馆", "traditional": "圖書館", "pinyin": "túshūguǎn", "tone_numbers": "2,1,3",
                        "han_viet": "ĐỒ THƯ QUÁN", "han_viet_guessable": 1, "meaning_vi": "thư viện",
                        "pos": "danh từ", "hsk_level": 2, "illustration_key": "library",
                        "mnemonics": [
                            ("Hán Việt", "图书馆 = ĐỒ THƯ QUÁN (nơi cất giữ sách vở) → Thư viện!")
                        ],
                        "examples": [
                            {"zh": "学校的图书馆。", "py": "Xuéxiào de túshūguǎn.", "vi": "Thư viện của trường học."},
                            {"zh": "我在图书馆看书。", "py": "Wǒ zài túshūguǎn kàn shū.", "vi": "Tôi đọc sách ở thư viện."}
                        ]
                    },
                ],
                "sentences": [
                    {
                        "speaker": "An", "context_role": "dialogue",
                        "hanzi": "我喜欢漂亮的衣服。", "pinyin": "Wǒ xǐhuan piàoliang de yīfu.",
                        "natural_vi": "Tôi thích quần áo đẹp.",
                        "chunks": [
                            {"text": "我", "pinyin": "Wǒ", "tone_numbers": "3", "gloss_xuoi": "tôi", "role": "S"},
                            {"text": "喜欢", "pinyin": "xǐhuan", "tone_numbers": "3,5", "gloss_xuoi": "thích", "role": "V"},
                            {"text": "漂亮的衣服。", "pinyin": "piàoliang de yīfu.", "tone_numbers": "4,5,5,1,5", "gloss_xuoi": "đẹp (của) quần áo", "role": "O"}
                        ]
                    },
                    {
                        "speaker": "Bình", "context_role": "dialogue",
                        "hanzi": "这是我的好朋友，你呢？", "pinyin": "Zhè shì wǒ de hǎo péngyou, nǐ ne?",
                        "natural_vi": "Đây là bạn thân của tôi, còn bạn thì sao?",
                        "chunks": [
                            {"text": "这", "pinyin": "Zhè", "tone_numbers": "4", "gloss_xuoi": "đây", "role": "S"},
                            {"text": "是", "pinyin": "shì", "tone_numbers": "4", "gloss_xuoi": "là", "role": "V"},
                            {"text": "我的好朋友，", "pinyin": "wǒ de hǎo péngyou,", "tone_numbers": "3,5,3,2,5", "gloss_xuoi": "của tôi / bạn thân", "role": "O"},
                            {"text": "你呢？", "pinyin": "nǐ ne?", "tone_numbers": "3,5", "gloss_xuoi": "còn bạn thì sao?", "role": "C"}
                        ]
                    },
                    {
                        "speaker": "An", "context_role": "dialogue",
                        "hanzi": "我的朋友喜欢图书馆的书。", "pinyin": "Wǒ de péngyou xǐhuan túshūguǎn de shū.",
                        "natural_vi": "Bạn của tôi thích sách của thư viện.",
                        "chunks": [
                            {"text": "我的朋友", "pinyin": "Wǒ de péngyou", "tone_numbers": "3,5,2,5", "gloss_xuoi": "của tôi / bạn", "role": "S"},
                            {"text": "喜欢", "pinyin": "xǐhuan", "tone_numbers": "3,5", "gloss_xuoi": "thích", "role": "V"},
                            {"text": "图书馆的书。", "pinyin": "túshūguǎn de shū.", "tone_numbers": "2,1,3,5,1", "gloss_xuoi": "thư viện (của) sách", "role": "O"}
                        ]
                    },
                ],
                "exercises": [
                    {
                        "kind": "listen_pic", "step_number": 5, "sort_order": 1,
                        "data": {
                            "prompt_zh": "漂亮的衣服", "prompt_py": "piàoliang de yīfu", "time_limit_sec": 5,
                            "correct_idx": 0,
                            "options": [
                                {"label": "Quần áo đẹp", "illustration_key": "clothes"},
                                {"label": "Thư viện", "illustration_key": "library"},
                                {"label": "Quyển sách", "illustration_key": "book"},
                                {"label": "Bạn bè", "illustration_key": "friend"}
                            ]
                        }
                    },
                    {
                        "kind": "listen_pic", "step_number": 5, "sort_order": 2,
                        "data": {
                            "prompt_zh": "图书馆", "prompt_py": "túshūguǎn", "time_limit_sec": 5,
                            "correct_idx": 2,
                            "options": [
                                {"label": "Bạn bè (péngyou)", "illustration_key": "friend"},
                                {"label": "Quần áo (yīfu)", "illustration_key": "clothes"},
                                {"label": "Thư viện (túshūguǎn)", "illustration_key": "library"},
                                {"label": "Thích (xǐhuan)", "illustration_key": "heart"}
                            ]
                        }
                    },
                    {
                        "kind": "forward_gloss", "step_number": 5, "sort_order": 3,
                        "data": {
                            "natural_vi": "Bạn của tôi thích quần áo đẹp.",
                            "steps": [
                                {"zh": "我的朋友", "py": "Wǒ de péngyou", "role": "S", "options": ["Sách của tôi", "Bạn của tôi", "Mẹ của tôi"], "correct_idx": 1},
                                {"zh": "喜欢", "py": "xǐhuan", "role": "V", "options": ["thích", "xem", "là"], "correct_idx": 0},
                                {"zh": "漂亮的衣服。", "py": "piàoliang de yīfu.", "role": "O", "options": ["thư viện đẹp", "sách mới", "quần áo đẹp"], "correct_idx": 2}
                            ]
                        }
                    },
                    {
                        "kind": "order_chunks", "step_number": 5, "sort_order": 4,
                        "data": {
                            "prompt_vi": "Tôi thích quần áo đẹp.",
                            "rule_hint": "Nhớ quy tắc 'định ngữ đứng trước': 漂亮的 (đẹp) phải đi trước 衣服 (áo) thành một cụm tân ngữ!",
                            "slots": [
                                {"role": "S", "label": "Chủ ngữ", "expected_zh": "我", "py": "Wǒ"},
                                {"role": "V", "label": "Động từ", "expected_zh": "喜欢", "py": "xǐhuan"},
                                {"role": "O", "label": "Cụm mô tả + Danh từ", "expected_zh": "漂亮的衣服。", "py": "piàoliang de yīfu."}
                            ]
                        }
                    },
                ],
            },
            {
                "code": "L1-3",
                "title": "Thời gian, Nơi chốn & Ăn uống",
                "subtitle": "Khung vàng [Chủ ngữ → Thời gian → Nơi chốn → Động từ] và trợ từ 了 / 吧",
                "estimated_minutes": 15,
                "focus_particle_hanzi": "了",
                "pattern_title": "Khung vàng chống dịch ngược: AI + KHI NÀO + Ở ĐÂU + LÀM GÌ",
                "pattern_formula": "[Chủ ngữ S] + [Thời gian T] + [Nơi chốn P] + [Động từ V] + [Tân ngữ O]",
                "pattern_note": "Người Việt nói 'Tôi ăn cơm ở nhà hôm qua'. Người Trung dựng sân khấu trước rồi mới diễn: 'Tôi → hôm qua → ở nhà → ăn cơm' (我昨天在家吃饭)!",
                "scene_illustration": "dining",
                "scene_description": "Bữa cơm ấm cúng tại nhà với bát cơm nóng và trà thơm.",
                "words": [
                    {
                        "hanzi": "今天", "traditional": "今天", "pinyin": "jīntiān", "tone_numbers": "1,1",
                        "han_viet": "KIM THIÊN", "han_viet_guessable": 0, "meaning_vi": "hôm nay",
                        "pos": "danh từ thời gian", "hsk_level": 1, "illustration_key": "today",
                        "mnemonics": [
                            ("Hán Việt", "今 (kim = nay, trong 'cổ kim') + 天 (thiên = ngày/trời) → Hôm nay!")
                        ],
                        "examples": [
                            {"zh": "今天很热。", "py": "Jīntiān hěn rè.", "vi": "Hôm nay rất nóng."},
                            {"zh": "我今天在家吃饭。", "py": "Wǒ jīntiān zài jiā chī fàn.", "vi": "Hôm nay tôi ăn cơm ở nhà."}
                        ]
                    },
                    {
                        "hanzi": "昨天", "traditional": "昨天", "pinyin": "zuótiān", "tone_numbers": "2,1",
                        "han_viet": "TẠC THIÊN", "han_viet_guessable": 0, "meaning_vi": "hôm qua",
                        "pos": "danh từ thời gian", "hsk_level": 1, "illustration_key": "yesterday",
                        "mnemonics": [
                            ("bộ thủ", "昨 có bộ 日 (mặt trời) — ngày mặt trời đã lặn qua rồi là HÔM QUA.")
                        ],
                        "examples": [
                            {"zh": "我昨天在家吃饭。", "py": "Wǒ zuótiān zài jiā chī fàn.", "vi": "Hôm qua tôi ăn cơm ở nhà."},
                            {"zh": "昨天我看书了。", "py": "Zuótiān wǒ kàn shū le.", "vi": "Hôm qua tôi đã đọc sách rồi."}
                        ]
                    },
                    {
                        "hanzi": "在家", "traditional": "在家", "pinyin": "zài jiā", "tone_numbers": "4,1",
                        "han_viet": "TẠI GIA", "han_viet_guessable": 1, "meaning_vi": "ở nhà",
                        "pos": "cụm nơi chốn", "hsk_level": 1, "illustration_key": "home",
                        "mnemonics": [
                            ("Hán Việt", "在家 = TẠI GIA (ở tại nhà) — khớp ngay tiếng Việt!"),
                            ("bộ thủ", "家 = mái nhà (宀) che con heo (豕) → ngày xưa có mái nhà nuôi lợn là GIA ĐÌNH.")
                        ],
                        "examples": [
                            {"zh": "我在家休息。", "py": "Wǒ zài jiā xiūxi.", "vi": "Tôi nghỉ ngơi ở nhà."},
                            {"zh": "妈妈在家吗？", "py": "Māma zài jiā ma?", "vi": "Mẹ có ở nhà không?"}
                        ]
                    },
                    {
                        "hanzi": "吃饭", "traditional": "吃飯", "pinyin": "chī fàn", "tone_numbers": "1,4",
                        "han_viet": "NGẬT PHẠN", "han_viet_guessable": 0, "meaning_vi": "ăn cơm",
                        "pos": "động từ", "hsk_level": 1, "illustration_key": "eat",
                        "mnemonics": [
                            ("bộ thủ", "吃 có bộ 口 (miệng) → dùng miệng ăn; 饭 có bộ 饣(thực/đồ ăn) → cơm!")
                        ],
                        "examples": [
                            {"zh": "我们吃饭吧！", "py": "Wǒmen chī fàn ba!", "vi": "Chúng ta ăn cơm thôi nhé!"},
                            {"zh": "我吃了饭。", "py": "Wǒ chī le fàn.", "vi": "Tôi ăn cơm xong rồi."}
                        ]
                    },
                    {
                        "hanzi": "喝茶", "traditional": "喝茶", "pinyin": "hē chá", "tone_numbers": "1,2",
                        "han_viet": "HÁT TRÀ", "han_viet_guessable": 1, "meaning_vi": "uống trà",
                        "pos": "động từ", "hsk_level": 1, "illustration_key": "tea",
                        "mnemonics": [
                            ("bộ thủ", "茶 = cỏ (艹) + người (人) + cây (木) → con người hái lá cây cỏ pha thành TRÀ!"),
                            ("Hán Việt", "茶 = TRÀ — âm đọc gần như y hệt tiếng Việt!")
                        ],
                        "examples": [
                            {"zh": "请喝茶。", "py": "Qǐng hē chá.", "vi": "Mời uống trà."},
                            {"zh": "今天我在家喝茶。", "py": "Jīntiān wǒ zài jiā hē chá.", "vi": "Hôm nay tôi uống trà ở nhà."}
                        ]
                    },
                    {
                        "hanzi": "走", "traditional": "走", "pinyin": "zǒu", "tone_numbers": "3",
                        "han_viet": "TẨU", "han_viet_guessable": 1, "meaning_vi": "đi, đi bộ, rời đi",
                        "pos": "động từ", "hsk_level": 1, "illustration_key": "walk",
                        "mnemonics": [
                            ("Hán Việt", "走 = TẨU (tẩu thoát, hành tẩu).")
                        ],
                        "examples": [
                            {"zh": "我们走吧！", "py": "Wǒmen zǒu ba!", "vi": "Chúng mình đi thôi nhé!"},
                            {"zh": "他走了。", "py": "Tā zǒu le.", "vi": "Anh ấy đi rồi."}
                        ]
                    },
                ],
                "sentences": [
                    {
                        "speaker": "Minh", "context_role": "dialogue",
                        "hanzi": "我昨天在家吃饭。", "pinyin": "Wǒ zuótiān zài jiā chī fàn.",
                        "natural_vi": "Hôm qua tôi ăn cơm ở nhà.",
                        "chunks": [
                            {"text": "我", "pinyin": "Wǒ", "tone_numbers": "3", "gloss_xuoi": "tôi", "role": "S"},
                            {"text": "昨天", "pinyin": "zuótiān", "tone_numbers": "2,1", "gloss_xuoi": "hôm qua", "role": "T"},
                            {"text": "在家", "pinyin": "zài jiā", "tone_numbers": "4,1", "gloss_xuoi": "ở nhà", "role": "P"},
                            {"text": "吃饭。", "pinyin": "chī fàn.", "tone_numbers": "1,4", "gloss_xuoi": "ăn cơm", "role": "V"}
                        ]
                    },
                    {
                        "speaker": "Hoa", "context_role": "dialogue",
                        "hanzi": "你今天喝茶了吗？", "pinyin": "Nǐ jīntiān hē chá le ma?",
                        "natural_vi": "Hôm nay bạn đã uống trà chưa?",
                        "chunks": [
                            {"text": "你", "pinyin": "Nǐ", "tone_numbers": "3", "gloss_xuoi": "bạn", "role": "S"},
                            {"text": "今天", "pinyin": "jīntiān", "tone_numbers": "1,1", "gloss_xuoi": "hôm nay", "role": "T"},
                            {"text": "喝茶", "pinyin": "hē chá", "tone_numbers": "1,2", "gloss_xuoi": "uống trà", "role": "V"},
                            {"text": "了吗？", "pinyin": "le ma?", "tone_numbers": "5,5", "gloss_xuoi": "rồi không?", "role": "C"}
                        ]
                    },
                    {
                        "speaker": "Minh", "context_role": "dialogue",
                        "hanzi": "我喝了，我们现在走吧！", "pinyin": "Wǒ hē le, wǒmen xiànzài zǒu ba!",
                        "natural_vi": "Mình uống rồi, bây giờ chúng ta đi thôi nhé!",
                        "chunks": [
                            {"text": "我", "pinyin": "Wǒ", "tone_numbers": "3", "gloss_xuoi": "tôi", "role": "S"},
                            {"text": "喝了，", "pinyin": "hē le,", "tone_numbers": "1,5", "gloss_xuoi": "uống rồi,", "role": "V"},
                            {"text": "我们", "pinyin": "wǒmen", "tone_numbers": "3,5", "gloss_xuoi": "chúng ta", "role": "S"},
                            {"text": "现在", "pinyin": "xiànzài", "tone_numbers": "4,4", "gloss_xuoi": "bây giờ", "role": "T"},
                            {"text": "走吧！", "pinyin": "zǒu ba!", "tone_numbers": "3,5", "gloss_xuoi": "đi nhé!", "role": "V"}
                        ]
                    },
                ],
                "exercises": [
                    {
                        "kind": "listen_pic", "step_number": 5, "sort_order": 1,
                        "data": {
                            "prompt_zh": "在家吃饭", "prompt_py": "zài jiā chī fàn", "time_limit_sec": 5,
                            "correct_idx": 1,
                            "options": [
                                {"label": "Uống trà (hē chá)", "illustration_key": "tea"},
                                {"label": "Ăn cơm ở nhà (zài jiā chī fàn)", "illustration_key": "eat"},
                                {"label": "Đi bộ (zǒu)", "illustration_key": "walk"},
                                {"label": "Đọc sách (kàn shū)", "illustration_key": "book"}
                            ]
                        }
                    },
                    {
                        "kind": "listen_pic", "step_number": 5, "sort_order": 2,
                        "data": {
                            "prompt_zh": "喝茶", "prompt_py": "hē chá", "time_limit_sec": 5,
                            "correct_idx": 0,
                            "options": [
                                {"label": "Uống trà (hē chá)", "illustration_key": "tea"},
                                {"label": "Ăn cơm (chī fàn)", "illustration_key": "eat"},
                                {"label": "Ở nhà (zài jiā)", "illustration_key": "home"},
                                {"label": "Đi thôi (zǒu)", "illustration_key": "walk"}
                            ]
                        }
                    },
                    {
                        "kind": "forward_gloss", "step_number": 5, "sort_order": 3,
                        "data": {
                            "natural_vi": "Hôm qua tôi ăn cơm ở nhà.",
                            "steps": [
                                {"zh": "我", "py": "Wǒ", "role": "S", "options": ["Tôi", "Bạn", "Mẹ"], "correct_idx": 0},
                                {"zh": "昨天", "py": "zuótiān", "role": "T", "options": ["hôm nay", "ngày mai", "hôm qua"], "correct_idx": 2},
                                {"zh": "在家", "py": "zài jiā", "role": "P", "options": ["ở thư viện", "ở nhà", "ở trường"], "correct_idx": 1},
                                {"zh": "吃饭。", "py": "chī fàn.", "role": "V", "options": ["ăn cơm", "uống trà", "ngủ"], "correct_idx": 0}
                            ]
                        }
                    },
                    {
                        "kind": "order_chunks", "step_number": 5, "sort_order": 4,
                        "data": {
                            "prompt_vi": "Hôm qua tôi ăn cơm ở nhà.",
                            "rule_hint": "Nhớ dựng sân khấu trước: Chủ ngữ (我) → Thời gian (昨天) → Nơi chốn (在家) → Hành động (吃饭)!",
                            "slots": [
                                {"role": "S", "label": "Chủ ngữ", "expected_zh": "我", "py": "Wǒ"},
                                {"role": "T", "label": "Thời gian", "expected_zh": "昨天", "py": "zuótiān"},
                                {"role": "P", "label": "Nơi chốn", "expected_zh": "在家", "py": "zài jiā"},
                                {"role": "V", "label": "Hành động", "expected_zh": "吃饭。", "py": "chī fàn."}
                            ]
                        }
                    },
                ],
            },
        ],
    },
    {
        "level_code": 2,
        "topic_name": "So sánh & Mô tả mức độ hành động",
        "topic_icon": "bolt",
        "lessons": [
            {
                "code": "L2-1",
                "title": "So sánh 比 & Bổ ngữ trình độ 得",
                "subtitle": "Nói 'tôi cao hơn bạn' và 'anh ấy chạy rất nhanh' đúng trật tự Trung",
                "estimated_minutes": 15,
                "focus_particle_hanzi": "得",
                "pattern_title": "Hai cấu trúc dễ ngược nhất ở HSK 2",
                "pattern_formula": "A + 比 + B + Tính từ  |  S + Động từ + 得 + Mức độ",
                "pattern_note": "So sánh 比 đặt đối tượng so sánh TRƯỚC tính từ (我比你高 = tôi so-với-bạn cao). Còn khen hành động nhanh/giỏi thì gắn 得 ngay SAU động từ (跑得很快).",
                "scene_illustration": "run",
                "scene_description": "Hai người bạn chạy bộ trong công viên sáng sớm và so tài xem ai chạy nhanh hơn.",
                "words": [
                    {
                        "hanzi": "比", "traditional": "比", "pinyin": "bǐ", "tone_numbers": "3",
                        "han_viet": "TỶ", "han_viet_guessable": 1, "meaning_vi": "so với, hơn",
                        "pos": "giới từ", "hsk_level": 2, "illustration_key": "compare",
                        "mnemonics": [
                            ("bộ thủ", "Hai người đứng cạnh nhau so chiều cao → SO SÁNH (比)!"),
                            ("Hán Việt", "Hán Việt 'tỷ' (tỷ số, tỷ lệ, so bì).")
                        ],
                        "examples": [
                            {"zh": "我比你高。", "py": "Wǒ bǐ nǐ gāo.", "vi": "Tôi cao hơn bạn."},
                            {"zh": "今天比昨天热。", "py": "Jīntiān bǐ zuótiān rè.", "vi": "Hôm nay nóng hơn hôm qua."}
                        ]
                    },
                    {
                        "hanzi": "高", "traditional": "高", "pinyin": "gāo", "tone_numbers": "1",
                        "han_viet": "CAO", "han_viet_guessable": 1, "meaning_vi": "cao",
                        "pos": "tính từ", "hsk_level": 2, "illustration_key": "tall",
                        "mnemonics": [
                            ("bộ thủ", "Hình một tòa tháp nhiều tầng cao vút!"),
                            ("Hán Việt", "高 = CAO — giống hệt tiếng Việt!")
                        ],
                        "examples": [
                            {"zh": "他很高。", "py": "Tā hěn gāo.", "vi": "Anh ấy rất cao."},
                            {"zh": "我比你高。", "py": "Wǒ bǐ nǐ gāo.", "vi": "Tôi cao hơn bạn."}
                        ]
                    },
                    {
                        "hanzi": "跑", "traditional": "跑", "pinyin": "pǎo", "tone_numbers": "3",
                        "han_viet": "BÀO", "han_viet_guessable": 0, "meaning_vi": "chạy",
                        "pos": "động từ", "hsk_level": 2, "illustration_key": "run",
                        "mnemonics": [
                            ("bộ thủ", "Bộ 足 (bàn chân) bên trái → dùng chân để CHẠY!")
                        ],
                        "examples": [
                            {"zh": "他跑得很快。", "py": "Tā pǎo de hěn kuài.", "vi": "Anh ấy chạy rất nhanh."},
                            {"zh": "我每天跑步。", "py": "Wǒ měitiān pǎobù.", "vi": "Mỗi ngày tôi đều chạy bộ."}
                        ]
                    },
                    {
                        "hanzi": "快", "traditional": "快", "pinyin": "kuài", "tone_numbers": "4",
                        "han_viet": "KHOÁI", "han_viet_guessable": 1, "meaning_vi": "nhanh, mau",
                        "pos": "tính từ", "hsk_level": 2, "illustration_key": "fast",
                        "mnemonics": [
                            ("Hán Việt", "快 = KHOÁI (khoái mã = ngựa chạy nhanh, sảng khoái).")
                        ],
                        "examples": [
                            {"zh": "他跑得很快。", "py": "Tā pǎo de hěn kuài.", "vi": "Anh ấy chạy rất nhanh."},
                            {"zh": "快点吧！", "py": "Kuài diǎn ba!", "vi": "Nhanh lên nào!"}
                        ]
                    },
                    {
                        "hanzi": "说", "traditional": "說", "pinyin": "shuō", "tone_numbers": "1",
                        "han_viet": "THUYẾT", "han_viet_guessable": 1, "meaning_vi": "nói",
                        "pos": "động từ", "hsk_level": 1, "illustration_key": "speak",
                        "mnemonics": [
                            ("bộ thủ", "Bộ 讠(ngôn = lời nói) bên trái → mở lời NÓI chuyện."),
                            ("Hán Việt", "说 = THUYẾT (thuyết trình, tiểu thuyết).")
                        ],
                        "examples": [
                            {"zh": "他说汉语。", "py": "Tā shuō Hànyǔ.", "vi": "Anh ấy nói tiếng Trung."},
                            {"zh": "你说得很好！", "py": "Nǐ shuō de hěn hǎo!", "vi": "Bạn nói rất tốt!"}
                        ]
                    },
                    {
                        "hanzi": "汉语", "traditional": "漢語", "pinyin": "Hànyǔ", "tone_numbers": "4,3",
                        "han_viet": "HÁN NGỮ", "han_viet_guessable": 1, "meaning_vi": "tiếng Trung (Hán ngữ)",
                        "pos": "danh từ", "hsk_level": 1, "illustration_key": "chinese",
                        "mnemonics": [
                            ("Hán Việt", "汉语 = HÁN NGỮ — hiểu ngay lập tức!")
                        ],
                        "examples": [
                            {"zh": "我学习汉语。", "py": "Wǒ xuéxí Hànyǔ.", "vi": "Tôi học tiếng Trung."},
                            {"zh": "他汉语说得很快。", "py": "Tā Hànyǔ shuō de hěn kuài.", "vi": "Anh ấy nói tiếng Trung rất nhanh."}
                        ]
                    },
                ],
                "sentences": [
                    {
                        "speaker": "Nam", "context_role": "dialogue",
                        "hanzi": "我比你高。", "pinyin": "Wǒ bǐ nǐ gāo.",
                        "natural_vi": "Tôi cao hơn bạn.",
                        "chunks": [
                            {"text": "我", "pinyin": "Wǒ", "tone_numbers": "3", "gloss_xuoi": "tôi", "role": "S"},
                            {"text": "比你", "pinyin": "bǐ nǐ", "tone_numbers": "3,3", "gloss_xuoi": "so với bạn", "role": "ADV"},
                            {"text": "高。", "pinyin": "gāo.", "tone_numbers": "1", "gloss_xuoi": "cao", "role": "V"}
                        ]
                    },
                    {
                        "speaker": "Huy", "context_role": "dialogue",
                        "hanzi": "他跑得很快。", "pinyin": "Tā pǎo de hěn kuài.",
                        "natural_vi": "Anh ấy chạy rất nhanh.",
                        "chunks": [
                            {"text": "他", "pinyin": "Tā", "tone_numbers": "1", "gloss_xuoi": "anh ấy", "role": "S"},
                            {"text": "跑", "pinyin": "pǎo", "tone_numbers": "3", "gloss_xuoi": "chạy", "role": "V"},
                            {"text": "得很快。", "pinyin": "de hěn kuài.", "tone_numbers": "5,3,4", "gloss_xuoi": "(đến mức) rất nhanh", "role": "C"}
                        ]
                    },
                    {
                        "speaker": "Nam", "context_role": "dialogue",
                        "hanzi": "你汉语说得很好！", "pinyin": "Nǐ Hànyǔ shuō de hěn hǎo!",
                        "natural_vi": "Bạn nói tiếng Trung giỏi quá!",
                        "chunks": [
                            {"text": "你", "pinyin": "Nǐ", "tone_numbers": "3", "gloss_xuoi": "bạn", "role": "S"},
                            {"text": "汉语", "pinyin": "Hànyǔ", "tone_numbers": "4,3", "gloss_xuoi": "tiếng Trung", "role": "O"},
                            {"text": "说", "pinyin": "shuō", "tone_numbers": "1", "gloss_xuoi": "nói", "role": "V"},
                            {"text": "得很好！", "pinyin": "de hěn hǎo!", "tone_numbers": "5,3,3", "gloss_xuoi": "(đến mức) rất giỏi!", "role": "C"}
                        ]
                    },
                ],
                "exercises": [
                    {
                        "kind": "listen_pic", "step_number": 5, "sort_order": 1,
                        "data": {
                            "prompt_zh": "跑得很快", "prompt_py": "pǎo de hěn kuài", "time_limit_sec": 5,
                            "correct_idx": 0,
                            "options": [
                                {"label": "Chạy rất nhanh", "illustration_key": "run"},
                                {"label": "So sánh (bǐ)", "illustration_key": "compare"},
                                {"label": "Nói tiếng Trung", "illustration_key": "speak"},
                                {"label": "Uống trà", "illustration_key": "tea"}
                            ]
                        }
                    },
                    {
                        "kind": "forward_gloss", "step_number": 5, "sort_order": 2,
                        "data": {
                            "natural_vi": "Tôi cao hơn bạn.",
                            "steps": [
                                {"zh": "我", "py": "Wǒ", "role": "S", "options": ["Tôi", "Anh ấy", "Bạn"], "correct_idx": 0},
                                {"zh": "比你", "py": "bǐ nǐ", "role": "ADV", "options": ["ở nhà bạn", "so với bạn", "của bạn"], "correct_idx": 1},
                                {"zh": "高。", "py": "gāo.", "role": "V", "options": ["nhanh", "khỏe", "cao"], "correct_idx": 2}
                            ]
                        }
                    },
                    {
                        "kind": "order_chunks", "step_number": 5, "sort_order": 3,
                        "data": {
                            "prompt_vi": "Anh ấy chạy rất nhanh.",
                            "rule_hint": "Động từ (跑) đi trước, ngay sau đó là 得 + mức độ (得很快)!",
                            "slots": [
                                {"role": "S", "label": "Chủ ngữ", "expected_zh": "他", "py": "Tā"},
                                {"role": "V", "label": "Động từ", "expected_zh": "跑", "py": "pǎo"},
                                {"role": "C", "label": "Bổ ngữ trình độ", "expected_zh": "得很快。", "py": "de hěn kuài."}
                            ]
                        }
                    },
                ],
            },
        ],
    },
]

PLACEMENT_QUESTIONS = [
    {
        "id": 1, "level": 0, "kind": "listen",
        "prompt": "Nghe âm thanh và chọn nghĩa đúng (lưu ý thanh điệu!):",
        "audio_zh": "马", "hint_py": "mǎ (thanh 3)",
        "options": ["Mẹ (mā)", "Con ngựa (mǎ)", "Mắng (mà)", "Hạt mè (má)"],
        "correct_idx": 1
    },
    {
        "id": 2, "level": 0, "kind": "hanzi",
        "prompt": "Chữ '休' (亻người + 木 cây) có nghĩa là gì?",
        "display_zh": "休",
        "options": ["Nghỉ ngơi", "Sáng sủa", "Ăn cơm", "Chạy bộ"],
        "correct_idx": 0
    },
    {
        "id": 3, "level": 1, "kind": "grammar",
        "prompt": "Câu tiếng Trung nào đúng nghĩa 'áo đẹp'?",
        "display_zh": "áo đẹp = ?",
        "options": ["衣服的漂亮", "漂亮的衣服", "衣服漂亮吗", "漂亮得衣服"],
        "correct_idx": 1
    },
    {
        "id": 4, "level": 1, "kind": "order",
        "prompt": "Trật tự nào đúng cho câu 'Hôm qua tôi ăn cơm ở nhà'?",
        "display_zh": "我 / 昨天 / 在家 / 吃饭",
        "options": ["我吃饭在家昨天", "我昨天在家吃饭", "我在家吃饭昨天", "吃饭我昨天在家"],
        "correct_idx": 1
    },
    {
        "id": 5, "level": 2, "kind": "particle",
        "prompt": "Điền trợ từ đúng vào câu 'Anh ấy chạy rất nhanh': 他跑___很快。",
        "display_zh": "他跑 ___ 很快。",
        "options": ["的", "地", "得", "吗"],
        "correct_idx": 2
    },
    {
        "id": 6, "level": 2, "kind": "particle",
        "prompt": "Câu '我比你高' nghĩa tự nhiên là gì?",
        "display_zh": "我比你高。",
        "options": ["Bạn cao hơn tôi.", "Tôi cao bằng bạn.", "Tôi cao hơn bạn.", "Tôi rất cao."],
        "correct_idx": 2
    },
]


def seed_all(db_path: str | None = None) -> None:
    init_db(db_path)
    conn = get_conn(db_path)

    # Check if already seeded
    existing_levels = conn.execute("SELECT COUNT(*) AS c FROM levels").fetchone()["c"]
    if existing_levels > 0:
        conn.close()
        ensure_default_user(db_path)
        return

    cur = conn.cursor()

    # 1. Sources
    for src in SOURCES:
        cur.execute(
            "INSERT INTO sources (name, license, url, scope) VALUES (?, ?, ?, ?)",
            src,
        )

    # 2. Levels
    level_id_map = {}
    for code, name, hsk, sort_order, desc in LEVELS:
        cur.execute(
            "INSERT INTO levels (code, name, hsk_equiv, sort_order, description) VALUES (?, ?, ?, ?, ?)",
            (code, name, hsk, sort_order, desc),
        )
        level_id_map[code] = cur.lastrowid

    # 3. 15 Particles
    for p in PARTICLES:
        cur.execute(
            """
            INSERT INTO particles (
                hanzi, pinyin, tone_number, function_vi, position_vi,
                vi_equivalent, vi_warning, common_mistakes, rhyme_vi, pairs_json, hsk_level
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                p["hanzi"], p["pinyin"], p["tone_number"], p["function_vi"], p["position_vi"],
                p["vi_equivalent"], p["vi_warning"], p["common_mistakes"], p["rhyme_vi"],
                json.dumps(p["pairs"], ensure_ascii=False), p["hsk_level"],
            ),
        )

    # 4. Topics, Lessons, Words, Mnemonics, Sentences, Exercises
    topic_order = 0
    for block in TOPICS_AND_LESSONS:
        topic_order += 1
        cur.execute(
            "INSERT INTO topics (level_id, name, sort_order, icon) VALUES (?, ?, ?, ?)",
            (level_id_map[block["level_code"]], block["topic_name"], topic_order, block["topic_icon"]),
        )
        topic_id = cur.lastrowid

        for l_idx, lesson in enumerate(block["lessons"], start=1):
            cur.execute(
                """
                INSERT INTO lessons (
                    topic_id, sort_order, code, title, subtitle, estimated_minutes, status,
                    focus_particle_hanzi, pattern_title, pattern_formula, pattern_note,
                    scene_illustration, scene_description
                ) VALUES (?, ?, ?, ?, ?, ?, 'published', ?, ?, ?, ?, ?, ?)
                """,
                (
                    topic_id, l_idx, lesson["code"], lesson["title"], lesson["subtitle"],
                    lesson["estimated_minutes"], lesson["focus_particle_hanzi"],
                    lesson["pattern_title"], lesson["pattern_formula"], lesson["pattern_note"],
                    lesson["scene_illustration"], lesson["scene_description"],
                ),
            )
            lesson_id = cur.lastrowid

            for w in lesson["words"]:
                existing_w = cur.execute("SELECT id FROM words WHERE hanzi = ?", (w["hanzi"],)).fetchone()
                if existing_w:
                    word_id = existing_w["id"]
                else:
                    cur.execute(
                        """
                        INSERT INTO words (
                            hanzi, traditional, pinyin, tone_numbers, han_viet, han_viet_guessable,
                            meaning_vi, pos, hsk_level, illustration_key, lesson_id, examples_json
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            w["hanzi"], w["traditional"], w["pinyin"], w["tone_numbers"],
                            w["han_viet"], w["han_viet_guessable"], w["meaning_vi"], w["pos"],
                            w["hsk_level"], w["illustration_key"], lesson_id,
                            json.dumps(w["examples"], ensure_ascii=False),
                        ),
                    )
                    word_id = cur.lastrowid
                    for kind, content in w.get("mnemonics", []):
                        cur.execute(
                            "INSERT INTO mnemonics (word_id, kind, content, approved) VALUES (?, ?, ?, 1)",
                            (word_id, kind, content),
                        )

            for s_idx, sent in enumerate(lesson["sentences"], start=1):
                cur.execute(
                    """
                    INSERT INTO sentences (
                        lesson_id, sort_order, speaker, context_role, hanzi, pinyin, natural_vi, chunks_json
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        lesson_id, s_idx, sent["speaker"], sent["context_role"],
                        sent["hanzi"], sent["pinyin"], sent["natural_vi"],
                        json.dumps(sent["chunks"], ensure_ascii=False),
                    ),
                )

            for ex in lesson["exercises"]:
                cur.execute(
                    """
                    INSERT INTO exercises (lesson_id, step_number, kind, sort_order, data_json)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        lesson_id, ex["step_number"], ex["kind"], ex["sort_order"],
                        json.dumps(ex["data"], ensure_ascii=False),
                    ),
                )

    conn.commit()
    conn.close()

    # 5. Seed default demo user + a few starter SRS cards & sample reflex logs
    uid = ensure_default_user(db_path)
    conn = get_conn(db_path)
    now = datetime.utcnow()
    starter_words = conn.execute("SELECT id FROM words ORDER BY id LIMIT 6").fetchall()
    for i, row in enumerate(starter_words):
        due = (now - timedelta(hours=2)).isoformat(timespec="seconds") if i < 4 else (now + timedelta(days=2)).isoformat(timespec="seconds")
        lapses = 1 if i == 1 else 0
        reps = 0 if i < 4 else 2
        conn.execute(
            """
            INSERT OR IGNORE INTO review_cards (user_id, item_type, item_id, due_at, interval_days, ease_factor, repetitions, lapses)
            VALUES (?, 'word', ?, ?, ?, 2.5, ?, ?)
            """,
            (uid, row["id"], due, 0 if i < 4 else 4, reps, lapses),
        )

    # Seed realistic weekly reflex progress data so chart renders nicely right away
    sample_reflex = [
        (3450, 1, 21), (3200, 1, 14), (2850, 1, 7), (2420, 1, 2), (2180, 1, 0)
    ]
    for ms, ok, days_ago in sample_reflex:
        ts = (now - timedelta(days=days_ago)).isoformat(timespec="seconds")
        conn.execute(
            "INSERT INTO reflex_logs (user_id, lesson_id, exercise_kind, response_ms, is_correct, created_at) VALUES (?, 1, 'listen_pic', ?, ?, ?)",
            (uid, ms, ok, ts),
        )
    conn.commit()
    conn.close()


if __name__ == "__main__":
    seed_all()
    print("Database seeded successfully.")
