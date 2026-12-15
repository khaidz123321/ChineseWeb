"""
Unified 4-Skill HSK 4A Exam-Format Bank (10 Chapters x 4 Skills x 3 Items = 120 Curated Drills)
Aligned 1-to-1 with Giáo trình chuẩn HSK 4 – Tập 1 (Lessons 1–10).
Every item includes both Vietnamese-bilingual fields and pure-Chinese (_zh) fields
for 100% pure-Chinese immersion mode.
"""

def _u(unit_no, skill, subtype, title, data):
    return {
        "unit_no": unit_no,
        "skill": skill,
        "subtype": subtype,
        "hsk_level": 4,
        "title": title,
        "data": data,
    }


UNIFIED_CHAPTER_SKILLS = [
    # =========================================================================
    # BÀI 1: 简单的爱情 (Tình yêu giản đơn) — 12 bài (3 Nghe, 3 Nói, 3 Đọc, 3 Viết)
    # =========================================================================
    _u(1, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #1", {
        "audio_zh": "他们俩性格很合适，不但有很多共同的爱好，而且从来不吵架。",
        "audio_py": "Tāmen liǎ xìnggé hěn héshì, búdàn yǒu hěn duō gòngtóng de àihào, érqiě cónglái bù chǎojià.",
        "audio_vi": "Hai người họ tính cách rất hợp nhau, không những có nhiều sở thích chung mà chưa từng cãi nhau.",
        "statement_zh": "★ 他们俩有很多共同的爱好。",
        "statement_vi": "Hai người họ có rất nhiều sở thích chung.",
        "is_true": True,
        "explain_vi": "Đúng! Nghe rõ cụm '不但有很多共同的爱好' (không những có nhiều sở thích chung).",
        "explain_zh": "正确！录音中提到“不但有很多共同的爱好”。",
    }),
    _u(1, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #2", {
        "audio_zh": "刚认识的时候，我觉得他不太浪漫，但是结婚以后才发现他对我非常体贴。",
        "audio_py": "Gāng rènshi de shíhou, wǒ juéde tā bù tài làngmàn, dànshì jiéhūn yǐhòu cái fāxiàn tā duì wǒ fēicháng tǐtiē.",
        "audio_vi": "Lúc mới quen mình thấy anh ấy không lãng mạn lắm, nhưng kết hôn rồi mới phát hiện anh ấy cực kỳ chu đáo.",
        "statement_zh": "★ 结婚以后，他变得不体贴了。",
        "statement_vi": "Sau khi kết hôn, anh ấy trở nên thiếu chu đáo.",
        "is_true": False,
        "explain_vi": "Sai! Sau '但是' nói ngược lại: kết hôn xong mới thấy anh ấy '非常体贴' (rất chu đáo).",
        "explain_zh": "错误！“但是”后面说结婚以后才发现他“非常体贴”。",
    }),
    _u(1, "listening", "dialogue_mcq", "HSK 4 Phần 2 · Hội thoại ngắn #1", {
        "turns": [
            {"speaker": "Nữ", "zh": "听说你下个月要结婚了，真替你高兴！你们是怎么认识的？", "py": "Tīngshuō nǐ xià gè yuè yào jiéhūn le, zhēn tì nǐ gāoxìng! Nǐmen shì zěnme rènshi de?", "vi": "Nghe nói tháng sau bạn kết hôn rồi, thật mừng cho bạn! Hai bạn quen nhau thế nào?"},
            {"speaker": "Nam", "zh": "我们本来是大学同学，毕业后在同一个城市工作，慢慢就熟悉了。", "py": "Wǒmen běnlái shì dàxué tóngxué, bìyè hòu zài tóng yī gè chéngshì gōngzuò, mànmàn jiù shúxī le.", "vi": "Tụi mình vốn là bạn đại học, tốt nghiệp xong làm cùng thành phố rồi dần thân thiết."}
        ],
        "question_zh": "男的和他女朋友以前是什么关系？",
        "question_vi": "Người nam và bạn gái trước đây có quan hệ gì?",
        "options": [
            "A. 大学同学 (Bạn học đại học)",
            "B. 邻居 (Hàng xóm)",
            "C. 同事 (Đồng nghiệp cùng công ty)",
            "D. 亲戚 (Họ hàng)"
        ],
        "correct_idx": 0,
        "explain_vi": "Người nam nói ngay câu đầu: '我们本来是大学同学' (chúng tôi vốn là bạn đại học).",
        "explain_zh": "男的明确说：“我们本来是大学同学”。",
    }),
    _u(1, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #1", {
        "hanzi": "简单的爱情就是两个人互相理解、一起生活。",
        "pinyin": "Jiǎndān de àiqíng jiùshì liǎng gè rén hùxiāng lǐjiě, yīqǐ shēnghuó.",
        "tone_numbers": "3,1,5,4,2,4,4,3,4,2,4,1,3,3,1,3,1,2",
        "natural_vi": "Tình yêu giản đơn chính là hai người hiểu nhau và cùng sống bên nhau.",
        "tip_vi": "Chú ý biến điệu thanh 3 ở 理解 (líjiě) và 一起 (yīqǐ)."
    }),
    _u(1, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #2", {
        "hanzi": "找伴侣不仅要看外表，更重要的是性格合适。",
        "pinyin": "Zhǎo bànlǚ bùjǐn yào kàn wàibiǎo, gèng zhòngyào de shì xìnggé héshì.",
        "tone_numbers": "3,4,3,4,3,4,4,4,3,4,4,4,5,4,4,2,2,4",
        "natural_vi": "Tìm bạn đời không chỉ nhìn ngoại hình mà quan trọng hơn là tính cách hợp nhau.",
        "tip_vi": "Nhấn rõ cặp 不仅……更重要的是……"
    }),
    _u(1, "speaking", "qa", "HSKK Phần 3 · Trả lời câu hỏi mở #1", {
        "question_zh": "你认为理想的伴侣应该具备哪些特点？",
        "question_py": "Nǐ rènwéi lǐxiǎng de bànlǚ yīnggāi jùbèi nǎxiē tèdiǎn?",
        "question_vi": "Bạn cho rằng người bạn đời lý tưởng nên có những đặc điểm nào?",
        "keywords": ["性格合适 (tính cách hợp)", "共同爱好 (sở thích chung)", "不仅……而且……", "理解 (thấu hiểu)", "幽默 (hài hước)"],
        "sample_zh": "我认为理想的伴侣不仅要性格合适，而且要懂得互相理解。如果有共同的爱好，生活一定会很幸福。",
        "sample_py": "Wǒ rènwéi lǐxiǎng de bànlǚ bùjǐn yào xìnggé héshì, érqiě yào dǒngde hùxiāng lǐjiě. Rúguǒ yǒu gòngtóng de àihào, shēnghuó yīdìng huì hěn xìngfú.",
        "sample_vi": "Tôi cho rằng bạn đời lý tưởng không chỉ hợp tính cách mà còn biết thấu hiểu nhau. Nếu có sở thích chung, cuộc sống nhất định rất hạnh phúc."
    }),
    _u(1, "reading", "fill_blank", "HSK 4 Đọc Phần 1 · Chọn từ điền chỗ trống #1", {
        "sentence_zh": "找伴侣最重要的是双方______合适，能互相理解和包容。",
        "sentence_py": "Zhǎo bànlǚ zuì zhòngyào de shì shuāngfāng ______ héshì, néng hùxiāng lǐjiě hé bāoróng.",
        "sentence_vi": "Tìm bạn đời quan trọng nhất là hai bên ______ phù hợp, biết hiểu và bao dung nhau.",
        "options": [
            {"zh": "性格", "py": "xìnggé", "hv": "TÍNH CÁCH"},
            {"zh": "法律", "py": "fǎlǜ", "hv": "PHÁP LUẬT"},
            {"zh": "缺点", "py": "quēdiǎn", "hv": "KHUYẾT ĐIỂM"},
            {"zh": "广告", "py": "guǎnggào", "hv": "QUẢNG CÁO"}
        ],
        "correct_idx": 0,
        "explain_vi": "Cụm chuẩn Bài 1: 性格合适 = tính cách hợp nhau.",
        "explain_zh": "固定搭配：“性格合适”。",
    }),
    _u(1, "reading", "order_abc", "HSK 4 Đọc Phần 2 · Sắp xếp đoạn A–B–C #1", {
        "sentences": {
            "A": {"zh": "而是能在平凡的日子里互相照顾和理解。", "py": "Érshì néng zài píngfán de rìzi lǐ hùxiāng zhàogù hé lǐjiě."},
            "B": {"zh": "其实，真正的浪漫并不是每天送玫瑰花，", "py": "Qíshí, zhēnzhèng de làngmàn bìng bùshì měitiān sòng méiguīhuā,"},
            "C": {"zh": "这样简单的爱情才能走得长久。", "py": "Zhèyàng jiǎndān de àiqíng cái néng zǒu de chángjiǔ."}
        },
        "correct_order": "BAC",
        "explain_vi": "B mở đầu với '并不是……' → A nối ngay bằng '而是……' → C chốt kết luận '这样……' ⇒ B–A–C!",
        "explain_zh": "B提出“并不是”，A用“而是”承接，C用“这样”总结，顺序为 B-A-C。",
    }),
    _u(1, "reading", "passage_mcq", "HSK 4 Đọc Phần 3 · Đọc hiểu đoạn văn #1", {
        "passage_zh": "很多人羡慕别人浪漫的爱情，其实每个人都有自己的缺点。两个人在一起生活，不可能从来不发生矛盾。最重要的是学会接受对方的缺点，多站在对方的角度想问题。",
        "passage_py": "Hěn duō rén xiànmù biérén làngmàn de àiqíng, qíshí měi gè rén dōu yǒu zìjǐ de quēdiǎn. Liǎng gè rén zài yīqǐ shēnghuó, bù kěnéng cónglái bù fāshēng máodùn. Zuì zhòngyào de shì xuéhuì jiēshòu duìfāng de quēdiǎn, duō zhàn zài duìfāng de jiǎodù xiǎng wèntí.",
        "passage_vi": "Nhiều người ngưỡng mộ tình yêu lãng mạn của người khác, thật ra ai cũng có khuyết điểm. Hai người sống bên nhau không thể chưa từng mâu thuẫn. Quan trọng nhất là học cách chấp nhận khuyết điểm của đối phương và nghĩ từ góc độ của họ.",
        "question_zh": "根据这段话，两个人在一起生活最重要的是什么？",
        "question_vi": "Theo đoạn văn, khi hai người sống bên nhau điều gì quan trọng nhất?",
        "options": [
            "A. 从来不发生任何矛盾 (Chưa từng xảy ra bất kỳ mâu thuẫn nào)",
            "B. 学会接受对方的缺点 (Học cách chấp nhận khuyết điểm của đối phương)",
            "C. 每天准备浪漫的礼物 (Mỗi ngày chuẩn bị quà lãng mạn)",
            "D. 寻找没有任何缺点的人 (Tìm người không có khuyết điểm nào)"
        ],
        "correct_idx": 1,
        "explain_vi": "Câu cuối nêu thẳng: '最重要的是学会接受对方的缺点'.",
        "explain_zh": "最后一句明确指出：“最重要的是学会接受对方的缺点”。",
    }),
    _u(1, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #1 (连词成句)", {
        "prompt_vi": "Hai người họ có rất nhiều sở thích chung.",
        "rule_hint": "Chủ ngữ (他们俩) + Động từ (有) + Định ngữ có 的 + Danh từ (很多共同的爱好).",
        "slots": [
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "他们俩", "py": "Tāmen liǎ"},
            {"role": "V", "label": "Động từ", "expected_zh": "有", "py": "yǒu"},
            {"role": "O", "label": "Tân ngữ", "expected_zh": "很多共同的爱好。", "py": "hěn duō gòngtóng de àihào."}
        ]
    }),
    _u(1, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #2 (连词成句)", {
        "prompt_vi": "Anh ấy chưa bao giờ nói dối tôi.",
        "rule_hint": "Phó từ 从来 đứng trước cụm phủ định 不/没 + Động từ.",
        "slots": [
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "他", "py": "Tā"},
            {"role": "ADV", "label": "Phó từ", "expected_zh": "从来不", "py": "cónglái bù"},
            {"role": "V", "label": "Động từ", "expected_zh": "骗我。", "py": "piàn wǒ."}
        ]
    }),
    _u(1, "writing", "make_sentence", "HSK 4 Viết Phần 2 · Đặt câu với từ trọng tâm #1 (看词造句)", {
        "keyword": "适合",
        "pinyin": "shìhé",
        "han_viet": "THÍCH HỢP",
        "meaning_vi": "phù hợp, thích hợp (động từ)",
        "context_vi": "Tình huống: Nói về công việc, quần áo hoặc người phù hợp với mình.",
        "samples": [
            {"zh": "这份工作非常适合我的专业。", "py": "Zhè fèn gōngzuò fēicháng shìhé wǒ de zhuānyè.", "vi": "Công việc này cực kỳ phù hợp với chuyên ngành của tôi."},
            {"zh": "我们俩的性格非常适合在一起生活。", "py": "Wǒmen liǎ de xìnggé fēicháng shìhé zài yīqǐ shēnghuó.", "vi": "Tính cách hai đứa mình rất hợp để sống cùng nhau."}
        ]
    }),

    # =========================================================================
    # BÀI 2: 真正的朋友 (Người bạn chân chính)
    # =========================================================================
    _u(2, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #1", {
        "audio_zh": "虽然毕业以后我们在不同的城市工作，但是平时还是经常打电话联系。",
        "audio_py": "Suīrán bìyè yǐhòu wǒmen zài bùtóng de chéngshì gōngzuò, dànshì píngshí háishì jīngcháng dǎ diànhuà liánxì.",
        "audio_vi": "Tuy sau khi tốt nghiệp tụi mình làm ở các thành phố khác nhau nhưng bình thường vẫn hay gọi điện liên lạc.",
        "statement_zh": "★ 毕业后他们依然经常联系。",
        "statement_vi": "Sau khi tốt nghiệp họ vẫn thường xuyên liên lạc.",
        "is_true": True,
        "explain_vi": "Đúng! Sau '但是' nói rõ: '平时还是经常打电话联系'.",
        "explain_zh": "正确！“平时还是经常打电话联系”说明保持着联系。",
    }),
    _u(2, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #2", {
        "audio_zh": "昨天晚上我发短信约小李周末去逛街，结果他今天早上才回复说要加班。",
        "audio_py": "Zuótiān wǎnshang wǒ fā duǎnxìn yuē Xiǎo Lǐ zhōumò qù guàngjiē, jiéguǒ tā jīntiān zǎoshang cái huífù shuō yào jiābān.",
        "audio_vi": "Tối qua mình nhắn tin rủ Tiểu Lý cuối tuần đi dạo phố, kết quả sáng nay cậu ấy mới trả lời là phải tăng ca.",
        "statement_zh": "★ 小李周末有空去逛街。",
        "statement_vi": "Cuối tuần Tiểu Lý rảnh đi dạo phố.",
        "is_true": False,
        "explain_vi": "Sai! Tiểu Lý nhắn lại là '要加班' (phải làm thêm giờ).",
        "explain_zh": "错误！小李回复说周末要加班，没空逛街。",
    }),
    _u(2, "listening", "dialogue_mcq", "HSK 4 Phần 2 · Hội thoại ngắn #1", {
        "turns": [
            {"speaker": "Nam", "zh": "真不好意思，这么晚还麻烦你帮我搬家。", "py": "Zhēn bù hǎoyìsi, zhème wǎn hái máfan nǐ bāng wǒ bānjiā.", "vi": "Ngại quá, muộn thế này còn làm phiền bạn giúp mình chuyển nhà."},
            {"speaker": "Nữ", "zh": "咱们是十几年的老朋友了，别这么客气，快把箱子搬上车吧！", "py": "Zánmen shì shíjǐ nián de lǎo péngyou le, bié zhème kèqi, kuài bǎ xiāngzi bān shàng chē ba!", "vi": "Tụi mình là bạn cũ hơn chục năm rồi, đừng khách sáo thế, mau khiêng thùng lên xe đi!"}
        ],
        "question_zh": "女的正在做什么？",
        "question_vi": "Người nữ đang làm gì?",
        "options": [
            "A. 帮朋友搬家 (Giúp bạn chuyển nhà)",
            "B. 买新家具 (Mua đồ nội thất mới)",
            "C. 准备聚会 (Chuẩn bị buổi tiệc)",
            "D. 在公司加班 (Tăng ca ở công ty)"
        ],
        "correct_idx": 0,
        "explain_vi": "Người nam nói '麻烦你帮我搬家' và người nữ đang cùng khiêng thùng lên xe.",
        "explain_zh": "男的说“麻烦你帮我搬家”，女的正在帮忙搬箱子。",
    }),
    _u(2, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #1", {
        "hanzi": "真正的朋友不但能分享快乐，还能分担烦恼。",
        "pinyin": "Zhēnzhèng de péngyou búdàn néng fēnxiǎng kuàilè, hái néng fēndān fánnǎo.",
        "tone_numbers": "1,4,5,2,5,2,4,2,1,3,4,4,2,2,1,1,2,3",
        "natural_vi": "Người bạn chân chính không những chia sẻ niềm vui mà còn san sẻ nỗi buồn.",
        "tip_vi": "Ngắt nhịp rõ ở dấu phẩy giữa 快乐 và 还能."
    }),
    _u(2, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #2", {
        "hanzi": "尽管我们平时工作都很忙，但还是会抽时间聚会。",
        "pinyin": "Jǐnguǎn wǒmen píngshí gōngzuò dōu hěn máng, dàn háishì huì chōu shíjiān jùhuì.",
        "tone_numbers": "3,3,3,5,2,2,1,4,1,3,2,4,2,4,4,1,2,1,4,4",
        "natural_vi": "Mặc dù bình thường đều rất bận rộn, chúng tôi vẫn tranh thủ thời gian tụ họp.",
        "tip_vi": "Chú ý cặp 尽管……但还是……"
    }),
    _u(2, "speaking", "qa", "HSKK Phần 3 · Trả lời câu hỏi mở #1", {
        "question_zh": "你觉得一个真正的朋友应该是什么样的？",
        "question_py": "Nǐ juéde yī gè zhēnzhèng de péngyou yīnggāi shì shénme yàng de?",
        "question_vi": "Bạn thấy một người bạn chân chính nên là người như thế nào?",
        "keywords": ["友谊 (tình bạn)", "幽默 (hài hước)", "互相帮助 (giúp đỡ nhau)", "尽管……还是……", "信任 (tin tưởng)"],
        "sample_zh": "我觉得真正的朋友首先应该互相理解、互相帮助。尽管平时不能经常见面，但在你需要的时候，他一定会支持你。",
        "sample_py": "Wǒ juéde zhēnzhèng de péngyou shǒuxiān yīnggāi hùxiāng lǐjiě, hùxiāng bāngzhù. Jǐnguǎn píngshí bù néng jīngcháng jiànmiàn, dàn zài nǐ xūyào de shíhou, tā yīdìng huì zhīchí nǐ.",
        "sample_vi": "Mình thấy người bạn chân chính trước hết phải hiểu và giúp đỡ nhau. Dù bình thường không hay gặp nhưng lúc bạn cần, họ nhất định sẽ ủng hộ bạn."
    }),
    _u(2, "reading", "fill_blank", "HSK 4 Đọc Phần 1 · Chọn từ điền chỗ trống #1", {
        "sentence_zh": "真正的朋友会在你遇到困难的时候，______帮助你。",
        "sentence_py": "Zhēnzhèng de péngyou huì zài nǐ yùdào kùnnan de shíhou, ______ bāngzhù nǐ.",
        "sentence_vi": "Người bạn chân chính sẽ ______ giúp đỡ bạn khi bạn gặp khó khăn.",
        "options": [
            {"zh": "主动", "py": "zhǔdòng", "hv": "CHỦ ĐỘNG"},
            {"zh": "麻烦", "py": "máfan", "hv": "PHIỀN PHỨC"},
            {"zh": "浪费", "py": "làngfèi", "hv": "LÃNG PHÍ"},
            {"zh": "紧张", "py": "jǐnzhāng", "hv": "CĂNG THẲNG"}
        ],
        "correct_idx": 0,
        "explain_vi": "主动帮助 = chủ động giúp đỡ.",
        "explain_zh": "搭配自然：“主动帮助”。",
    }),
    _u(2, "reading", "order_abc", "HSK 4 Đọc Phần 2 · Sắp xếp đoạn A–B–C #1", {
        "sentences": {
            "A": {"zh": "平时如果太久不联系，感情也会慢慢变淡。", "py": "Píngshí rúguǒ tài jiǔ bù liánxì, gǎnqíng yě huì mànmàn biàn dàn."},
            "B": {"zh": "因此，不管多忙，也要记得常常问候老朋友。", "py": "Yīncǐ, bùguǎn duō máng, yě yào jìde chángcháng wènhòu lǎo péngyou."},
            "C": {"zh": "真正的友谊需要双方用心去维护。", "py": "Zhēnzhèng de yǒuyì xūyào shuāngfāng yòngxīn qù wéihù."}
        },
        "correct_order": "CAB",
        "explain_vi": "C mở chủ đề (tình bạn cần vun đắp) → A giải thích nếu lâu không liên lạc → B chốt bằng '因此' ⇒ C–A–B!",
        "explain_zh": "C总起，A反面说明，B用“因此”得出结论，顺序为 C-A-B。",
    }),
    _u(2, "reading", "passage_mcq", "HSK 4 Đọc Phần 3 · Đọc hiểu đoạn văn #1", {
        "passage_zh": "小张性格非常幽默，跟他聊天总是特别开心。更重要的是，他对朋友非常真诚，只要朋友遇到麻烦，他一定会抽出时间帮忙，所以身边的朋友都非常信任他。",
        "passage_py": "Xiǎo Zhāng xìnggé fēicháng yōumò, gēn tā liáotiān zǒngshì tèbié kāixīn. Gèng zhòngyào de shì, tā duì péngyou fēicháng zhēnchéng, zhǐyào péngyou yùdào máfan, tā yīdìng huì chōuchū shíjiān bāngmáng, suǒyǐ shēnbiān de péngyou dōu fēicháng xìnrèn tā.",
        "passage_vi": "Tiểu Trương tính cách rất hài hước, trò chuyện với cậu ấy lúc nào cũng vui. Quan trọng hơn là cậu ấy cực kỳ chân thành, hễ bạn bè gặp rắc rối là cậu ấy nhất định dành thời gian giúp, nên ai cũng tin tưởng cậu ấy.",
        "question_zh": "大家为什么非常信任小张？",
        "question_vi": "Vì sao mọi người rất tin tưởng Tiểu Trương?",
        "options": [
            "A. 他对朋友真诚而且乐于助人 (Cậu ấy chân thành và sẵn lòng giúp bạn)",
            "B. 他在一家大公司当经理 (Cậu ấy làm giám đốc công ty lớn)",
            "C. 他从来不给朋友发短信 (Cậu ấy chưa từng nhắn tin cho bạn)",
            "D. 他经常请大家吃大餐 (Cậu ấy hay mời mọi người ăn tiệc)"
        ],
        "correct_idx": 0,
        "explain_vi": "Đoạn văn nhấn mạnh '对朋友非常真诚' và luôn giúp khi bạn gặp khó.",
        "explain_zh": "文中强调他对朋友真诚且一定会帮忙。",
    }),
    _u(2, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #1 (连词成句)", {
        "prompt_vi": "Tuy đã lâu không gặp nhưng tình bạn của chúng tôi vẫn rất sâu đậm.",
        "rule_hint": "Cặp liên từ 虽然……但是……",
        "slots": [
            {"role": "ADV", "label": "Vế 1", "expected_zh": "虽然很久没见，", "py": "Suīrán hěn jiǔ méi jiàn,"},
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "但是我们的友谊", "py": "dànshì wǒmen de yǒuyì"},
            {"role": "V", "label": "Vị ngữ", "expected_zh": "依然很深。", "py": "yīrán hěn shēn."}
        ]
    }),
    _u(2, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #2 (连词成句)", {
        "prompt_vi": "Tôi đã thích nghi với cuộc sống ở đây rồi.",
        "rule_hint": "Chủ ngữ (我) + Phó từ (已经) + Động từ (适应了) + Tân ngữ (这里的生活).",
        "slots": [
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "我", "py": "Wǒ"},
            {"role": "ADV", "label": "Phó từ", "expected_zh": "已经适应了", "py": "yǐjīng shìyìng le"},
            {"role": "O", "label": "Tân ngữ", "expected_zh": "这里的生活。", "py": "zhèlǐ de shēnghuó."}
        ]
    }),
    _u(2, "writing", "make_sentence", "HSK 4 Viết Phần 2 · Đặt câu với từ trọng tâm #1 (看词造句)", {
        "keyword": "联系",
        "pinyin": "liánxì",
        "han_viet": "LIÊN HỆ",
        "meaning_vi": "liên lạc, giữ liên hệ (động từ / danh từ)",
        "context_vi": "Tình huống: Hẹn giữ liên lạc với bạn cũ hoặc đồng nghiệp.",
        "samples": [
            {"zh": "毕业以后，我们一直保持着联系。", "py": "Bìyè yǐhòu, wǒmen yīzhí bǎochí zhe liánxì.", "vi": "Sau khi tốt nghiệp, chúng tôi vẫn luôn giữ liên lạc."},
            {"zh": "如果你有什么需要帮忙的，随时联系我。", "py": "Rúguǒ nǐ yǒu shénme xūyào bāngmáng de, suíshí liánxì wǒ.", "vi": "Nếu bạn cần giúp gì, cứ liên hệ tôi bất cứ lúc nào."}
        ]
    }),

    # =========================================================================
    # BÀI 3: 经理对我印象不错 (Giám đốc có ấn tượng tốt về tôi)
    # =========================================================================
    _u(3, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #1", {
        "audio_zh": "今天的会议原本定在上午九点，但是因为经理的航班推迟了，所以改到了下午两点。",
        "audio_py": "Jīntiān de huìyì yuánběn dìng zài shàngwǔ jiǔ diǎn, dànshì yīnwèi jīnglǐ de hángbān tuīchí le, suǒyǐ gǎi dào le xiàwǔ liǎng diǎn.",
        "audio_vi": "Cuộc họp hôm nay vốn định 9 giờ sáng, nhưng vì chuyến bay của giám đốc bị hoãn nên đổi sang 2 giờ chiều.",
        "statement_zh": "★ 会议改到了下午两点。",
        "statement_vi": "Cuộc họp đã đổi sang 2 giờ chiều.",
        "is_true": True,
        "explain_vi": "Đúng! Chú ý kết quả cuối câu: '改到了下午两点'.",
        "explain_zh": "正确！最后明确说明改到了下午两点。",
    }),
    _u(3, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #2", {
        "audio_zh": "面试的时候不要太紧张，只要提前准备好材料，就能给经理留下好印象。",
        "audio_py": "Miànshì de shíhou bùyào tài jǐnzhāng, zhǐyào tíqián zhǔnbèi hǎo cáiliào, jiù néng gěi jīnglǐ liúxià hǎo yìnxiàng.",
        "audio_vi": "Khi phỏng vấn đừng quá căng thẳng, chỉ cần chuẩn bị kỹ hồ sơ là sẽ gây ấn tượng tốt với giám đốc.",
        "statement_zh": "★ 面试前不需要准备材料。",
        "statement_vi": "Trước khi phỏng vấn không cần chuẩn bị tài liệu.",
        "is_true": False,
        "explain_vi": "Sai! Đoạn nghe nhấn mạnh '提前准备好材料' (chuẩn bị kỹ tài liệu trước).",
        "explain_zh": "错误！录音强调要“提前准备好材料”。",
    }),
    _u(3, "listening", "dialogue_mcq", "HSK 4 Phần 2 · Hội thoại ngắn #1", {
        "turns": [
            {"speaker": "Nữ", "zh": "你这次面试感觉怎么样？紧张吗？", "py": "Nǐ zhè cì miànshì gǎnjué zěnmeyàng? Jǐnzhāng ma?", "vi": "Buổi phỏng vấn lần này bạn thấy thế nào? Có hồi hộp không?"},
            {"speaker": "Nam", "zh": "刚开始有点紧张，后来聊得很顺利，经理说下周一给我通知。", "py": "Gāng kāishǐ yǒudiǎn jǐnzhāng, hòulái liáo de hěn shùnlì, jīnglǐ shuō xià zhōuyī gěi wǒ tōngzhī.", "vi": "Lúc đầu hơi hồi hộp, sau nói chuyện rất suôn sẻ, giám đốc bảo thứ Hai tuần sau báo kết quả."}
        ],
        "question_zh": "关于男的，可以知道什么？",
        "question_vi": "Về người nam, ta có thể biết điều gì?",
        "options": [
            "A. 面试一直很紧张 (Suốt buổi phỏng vấn đều rất căng thẳng)",
            "B. 面试进行得比较顺利 (Buổi phỏng vấn diễn ra khá suôn sẻ)",
            "C. 已经收到通知了 (Đã nhận được thông báo rồi)",
            "D. 不想换工作 (Không muốn đổi việc)"
        ],
        "correct_idx": 1,
        "explain_vi": "Người nam nói '后来聊得很顺利' (sau đó trò chuyện rất suôn sẻ).",
        "explain_zh": "男的说“后来聊得很顺利”。",
    }),
    _u(3, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #1", {
        "hanzi": "我对这次面试很有信心，因为我做了充分的准备。",
        "pinyin": "Wǒ duì zhè cì miànshì hěn yǒu xìnxīn, yīnwèi wǒ zuò le chōngfèn de zhǔnbèi.",
        "tone_numbers": "3,4,4,4,4,4,3,3,4,1,1,4,3,4,5,1,4,5,3,4",
        "natural_vi": "Tôi rất tự tin vào buổi phỏng vấn lần này vì đã chuẩn bị kỹ lưỡng.",
        "tip_vi": "Chú ý thanh 4 dứt khoát ở 面试 và 准备."
    }),
    _u(3, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #2", {
        "hanzi": "只有认真准备，才能给面试官留下好印象。",
        "pinyin": "Zhǐyǒu rènzhēn zhǔnbèi, cái néng gěi miànshìguān liúxià hǎo yìnxiàng.",
        "tone_numbers": "3,3,4,1,3,4,2,2,3,4,4,1,2,4,3,4,4",
        "natural_vi": "Chỉ có chuẩn bị nghiêm túc mới có thể để lại ấn tượng tốt cho nhà tuyển dụng.",
        "tip_vi": "Nhấn rõ cấu trúc điều kiện 只有……才能……"
    }),
    _u(3, "speaking", "qa", "HSKK Phần 3 · Trả lời câu hỏi mở #1", {
        "question_zh": "你觉得参加面试时，怎样才能给公司留下好印象？",
        "question_py": "Nǐ juéde cānjiā miànshì shí, zěnyàng cái néng gěi gōngsī liúxià hǎo yìnxiàng?",
        "question_vi": "Bạn thấy khi đi phỏng vấn cần làm gì để tạo ấn tượng tốt với công ty?",
        "keywords": ["按时 (đúng giờ)", "材料 (tài liệu)", "自信 (tự tin)", "能力 (năng lực)", "负责 (có trách nhiệm)"],
        "sample_zh": "首先一定要按时到达，千万不要迟到。其次要提前了解公司情况，回答问题时保持自信和礼貌，展示自己的专业能力。",
        "sample_py": "Shǒuxiān yīdìng yào ànshí dàodá, qiānwàn búyào chídào. Qícì yào tíqián liǎojiě gōngsī qíngkuàng, huídá wèntí shí bǎochí zìxìn hé lǐmào, zhǎnshì zìjǐ de zhuānyè nénglì.",
        "sample_vi": "Trước tiên nhất định phải đến đúng giờ. Tiếp theo cần tìm hiểu trước về công ty, giữ tự tin lịch sự và thể hiện năng lực chuyên môn."
    }),
    _u(3, "reading", "fill_blank", "HSK 4 Đọc Phần 1 · Chọn từ điền chỗ trống #1", {
        "sentence_zh": "你的专业和工作经验非常______这家公司的招聘要求。",
        "sentence_py": "Nǐ de zhuānyè hé gōngzuò jīngyàn fēicháng ______ zhè jiā gōngsī de zhāopìn yāoqiú.",
        "sentence_vi": "Chuyên ngành và kinh nghiệm của bạn cực kỳ ______ yêu cầu tuyển dụng của công ty này.",
        "options": [
            {"zh": "符合", "py": "fúhé", "hv": "PHÙ HỢP"},
            {"zh": "取消", "py": "qǔxiāo", "hv": "HỦY BỎ"},
            {"zh": "推迟", "py": "tuīchí", "hv": "HOÃN LẠI"},
            {"zh": "原谅", "py": "yuánliàng", "hv": "THA THỨ"}
        ],
        "correct_idx": 0,
        "explain_vi": "Cụm chuẩn Bài 3: 符合要求 = đáp ứng yêu cầu.",
        "explain_zh": "固定搭配：“符合招聘要求”。",
    }),
    _u(3, "reading", "order_abc", "HSK 4 Đọc Phần 2 · Sắp xếp đoạn A–B–C #1", {
        "sentences": {
            "A": {"zh": "另外，还要把个人简历和相关材料整理整齐。", "py": "Lìngwài, hái yào bǎ gèrén jiǎnlì hé xiāngguān cáiliào zhěnglǐ zhěngqí."},
            "B": {"zh": "参加面试前，我们应该先了解公司的基本情况。", "py": "Cānjiā miànshì qián, wǒmen yīnggāi xiān liǎojiě gōngsī de jīběn qíngkuàng."},
            "C": {"zh": "做好这两点，面试时自然会更有信心。", "py": "Zuò hǎo zhè liǎng diǎn, miànshì shí zìrán huì gèng yǒu xìnxīn."}
        },
        "correct_order": "BAC",
        "explain_vi": "B nêu điểm 1 ('先了解') → A nối điểm 2 ('另外') → C tổng kết '做好这两点' ⇒ B–A–C!",
        "explain_zh": "B先说第一点，A用“另外”补充第二点，C用“这两点”总结，顺序 B-A-C。",
    }),
    _u(3, "reading", "passage_mcq", "HSK 4 Đọc Phần 3 · Đọc hiểu đoạn văn #1", {
        "passage_zh": "第一印象在职场中非常重要。如果一个人面试时迟到了，或者说话很没有礼貌，即使他的专业能力很强，公司也可能会犹豫要不要录取他。因此，注重细节往往能带来更多机会。",
        "passage_py": "Dì-yī yìnxiàng zài zhíchǎng zhōng fēicháng zhòngyào. Rúguǒ yī gè rén miànshì shí chídào le, huòzhě shuōhuà hěn méiyǒu lǐmào, jíshǐ tā de zhuānyè nénglì hěn qiáng, gōngsī yě kěnéng huì yóuyù yào bú yào lùqǔ tā. Yīncǐ, zhùzhòng xìjié wǎngwǎng néng dàilái gèng duō jīhuì.",
        "passage_vi": "Ấn tượng đầu tiên nơi công sở rất quan trọng. Nếu đi phỏng vấn muộn hoặc nói năng thiếu lịch sự, cho dù năng lực chuyên môn mạnh, công ty cũng có thể do dự tuyển dụng. Vì vậy chú trọng chi tiết thường mang lại nhiều cơ hội hơn.",
        "question_zh": "这段话主要想强调什么？",
        "question_vi": "Đoạn văn chủ yếu muốn nhấn mạnh điều gì?",
        "options": [
            "A. 第一印象和细节在职场很重要 (Ấn tượng đầu và sự tỉ mỉ rất quan trọng)",
            "B. 专业能力在面试中完全没用 (Năng lực chuyên môn không có ích)",
            "C. 迟到一会儿没关系 (Đến muộn một lát không sao)",
            "D. 找工作全靠运气 (Tìm việc hoàn toàn nhờ may mắn)"
        ],
        "correct_idx": 0,
        "explain_vi": "Câu đầu & câu cuối đều nhấn mạnh '第一印象' và '注重细节'.",
        "explain_zh": "首尾句共同点明：第一印象和细节非常重要。",
    }),
    _u(3, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #1 (连词成句)", {
        "prompt_vi": "Giám đốc có ấn tượng rất tốt về tôi.",
        "rule_hint": "A + 对 + B + 印象不错.",
        "slots": [
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "经理", "py": "Jīnglǐ"},
            {"role": "ADV", "label": "Đối tượng", "expected_zh": "对我", "py": "duì wǒ"},
            {"role": "V", "label": "Đánh giá", "expected_zh": "印象很不错。", "py": "yìnxiàng hěn búcuò."}
        ]
    }),
    _u(3, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #2 (连词成句)", {
        "prompt_vi": "Anh ấy đặt bản kế hoạch lên bàn của giám đốc rồi.",
        "rule_hint": "Câu chữ 把: Chủ ngữ + 把 + Tân ngữ + Động từ + Vị trí.",
        "slots": [
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "他", "py": "Tā"},
            {"role": "O", "label": "把 + Tân ngữ", "expected_zh": "把那份材料", "py": "bǎ nà fèn cáiliào"},
            {"role": "V", "label": "Động từ + Vị trí", "expected_zh": "放在经理桌子上了。", "py": "fàng zài jīnglǐ zhuōzi shàng le."}
        ]
    }),
    _u(3, "writing", "make_sentence", "HSK 4 Viết Phần 2 · Đặt câu với từ trọng tâm #1 (看词造句)", {
        "keyword": "安排",
        "pinyin": "ānpái",
        "han_viet": "AN BÀI",
        "meaning_vi": "sắp xếp, bố trí (động từ / danh từ)",
        "context_vi": "Tình huống: Sắp xếp lịch họp hoặc lịch phỏng vấn.",
        "samples": [
            {"zh": "经理已经安排好下周的面试时间了。", "py": "Jīnglǐ yǐjīng ānpái hǎo xià zhōu de miànshì shíjiān le.", "vi": "Giám đốc đã sắp xếp xong lịch phỏng vấn tuần sau rồi."},
            {"zh": "谢谢你帮我安排这次会议。", "py": "Xièxie nǐ bāng wǒ ānpái zhè cì huìyì.", "vi": "Cảm ơn bạn đã giúp tôi sắp xếp cuộc họp này."}
        ]
    }),

    # =========================================================================
    # BÀI 4: 不要太着急赚钱 (Đừng quá nôn nóng kiếm tiền)
    # =========================================================================
    _u(4, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #1", {
        "audio_zh": "刚参加工作的年轻人不要太着急赚钱，更重要的是积累经验和知识。",
        "audio_py": "Gāng cānjiā gōngzuò de niánqīngrén búyào tài zháojí zhuànqián, gèng zhòngyào de shì jīlěi jīngyàn hé zhīshi.",
        "audio_vi": "Người trẻ mới đi làm đừng quá vội kiếm tiền, quan trọng hơn là tích lũy kinh nghiệm và kiến thức.",
        "statement_zh": "★ 刚工作的人应该重视积累经验。",
        "statement_vi": "Người mới đi làm nên coi trọng việc tích lũy kinh nghiệm.",
        "is_true": True,
        "explain_vi": "Đúng! Nghe rõ '更重要的是积累经验和知识'.",
        "explain_zh": "正确！录音强调“更重要的是积累经验和知识”。",
    }),
    _u(4, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #2", {
        "audio_zh": "王师傅对新员工非常严格，刚开始大家有点怕他，后来才明白他是为了让我们快点成长。",
        "audio_py": "Wáng shīfu duì xīn yuángōng fēicháng yángé, gāng kāishǐ dàjiā yǒudiǎn pà tā, hòulái cái míngbai tā shì wèile ràng wǒmen kuài diǎn chéngzhǎng.",
        "audio_vi": "Thầy Vương rất nghiêm khắc với nhân viên mới, lúc đầu ai cũng hơi sợ, sau mới hiểu ông muốn chúng tôi mau trưởng thành.",
        "statement_zh": "★ 新员工一直很不喜欢王师傅。",
        "statement_vi": "Nhân viên mới lúc nào cũng rất không thích thầy Vương.",
        "is_true": False,
        "explain_vi": "Sai! Chỉ lúc đầu hơi sợ ('刚开始'), sau đó mọi người đã hiểu tấm lòng của thầy.",
        "explain_zh": "错误！大家后来明白了王师傅的良苦用心。",
    }),
    _u(4, "listening", "dialogue_mcq", "HSK 4 Phần 2 · Hội thoại ngắn #1", {
        "turns": [
            {"speaker": "Nam", "zh": "听说你辞掉了原来的高薪工作，为什么呀？", "py": "Tīngshuō nǐ cídiào le yuánlái de gāoxīn gōngzuò, wèishénme ya?", "vi": "Nghe nói bạn nghỉ công việc lương cao cũ rồi, sao thế?"},
            {"speaker": "Nữ", "zh": "那份工作虽然工资高，但每天重复一样的事，学不到新东西，我想找更有挑战性的。", "py": "Nà fèn gōngzuò suīrán gōngzī gāo, dàn měitiān chóngfù yīyàng de shì, xué bù dào xīn dōngxi, wǒ xiǎng zhǎo gèng yǒu tiǎozhànxìng de.", "vi": "Việc đó tuy lương cao nhưng ngày nào cũng lặp đi lặp lại không học được gì mới, mình muốn tìm việc thử thách hơn."}
        ],
        "question_zh": "女的为什么换工作？",
        "question_vi": "Vì sao người nữ đổi việc?",
        "options": [
            "A. 原来的工作学不到新东西 (Công việc cũ không học được điều mới)",
            "B. 原来的工资太低 (Lương cũ quá thấp)",
            "C. 公司离家太远 (Công ty quá xa nhà)",
            "D. 跟同事关系不好 (Quan hệ đồng nghiệp không tốt)"
        ],
        "correct_idx": 0,
        "explain_vi": "Người nữ giải thích rõ: '学不到新东西，想找更有挑战性的'.",
        "explain_zh": "女的表示原来的工作重复且“学不到新东西”。",
    }),
    _u(4, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #1", {
        "hanzi": "工作态度认真的人，迟早会获得成功。",
        "pinyin": "Gōngzuò tàidù rènzhēn de rén, chízǎo huì huòdé chénggōng.",
        "tone_numbers": "1,4,4,4,4,1,5,2,2,3,4,4,2,2,1",
        "natural_vi": "Người có thái độ làm việc nghiêm túc sớm muộn gì cũng sẽ thành công.",
        "tip_vi": "Đọc dứt khoát cụm 态度认真."
    }),
    _u(4, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #2", {
        "hanzi": "只要把每一件小事做好，收入自然会慢慢提高。",
        "pinyin": "Zhǐyào bǎ měi yī jiàn xiǎoshì zuò hǎo, shōurù zìrán huì mànmàn tígāo.",
        "tone_numbers": "3,4,3,3,1,4,3,4,4,3,1,4,4,2,4,4,4,2,1",
        "natural_vi": "Chỉ cần làm tốt từng việc nhỏ, thu nhập tự nhiên sẽ dần tăng lên.",
        "tip_vi": "Giữ nhịp trôi chảy giữa 只要 và 自然会."
    }),
    _u(4, "speaking", "qa", "HSKK Phần 3 · Trả lời câu hỏi mở #1", {
        "question_zh": "选择第一份工作时，你更看重高工资还是积累经验？",
        "question_py": "Xuǎnzé dì-yī fèn gōngzuò shí, nǐ gèng kànzhòng gāo gōngzī háishì jīlěi jīngyàn?",
        "question_vi": "Khi chọn công việc đầu tiên, bạn coi trọng lương cao hay tích lũy kinh nghiệm hơn?",
        "keywords": ["积累经验 (tích lũy kinh nghiệm)", "方法 (phương pháp)", "知识 (kiến thức)", "不仅……而且……", "责任 (trách nhiệm)"],
        "sample_zh": "我更看重积累经验。因为刚毕业时，学到正确的工作方法和专业知识比短期工资更重要，能力提高以后，收入自然会增加。",
        "sample_py": "Wǒ gèng kànzhòng jīlěi jīngyàn. Yīnwèi gāng bìyè shí, xuédào zhèngquè de gōngzuò fāngfǎ hé zhuānyè zhīshi bǐ duǎnqī gōngzī gèng zhòngyào, nénglì tígāo yǐhòu, shōurù zìrán huì zēngjiā.",
        "sample_vi": "Mình coi trọng tích lũy kinh nghiệm hơn vì lúc mới ra trường, học phương pháp làm việc và kiến thức quan trọng hơn lương trước mắt."
    }),
    _u(4, "reading", "fill_blank", "HSK 4 Đọc Phần 1 · Chọn từ điền chỗ trống #1", {
        "sentence_zh": "通过这三年的努力，他在工作中______了丰富的经验。",
        "sentence_py": "Tōngguò zhè sān nián de nǔlì, tā zài gōngzuò zhōng ______ le fēngfù de jīngyàn.",
        "sentence_vi": "Thông qua 3 năm nỗ lực, anh ấy đã ______ kinh nghiệm phong phú trong công việc.",
        "options": [
            {"zh": "积累", "py": "jīlěi", "hv": "TÍCH LŨY"},
            {"zh": "打折", "py": "dǎzhé", "hv": "GIẢM GIÁ"},
            {"zh": "散步", "py": "sànbù", "hv": "ĐI DẠO"},
            {"zh": "后悔", "py": "hòuhuǐ", "hv": "HỐI HẬN"}
        ],
        "correct_idx": 0,
        "explain_vi": "Cụm chuẩn: 积累经验 = tích lũy kinh nghiệm.",
        "explain_zh": "固定搭配：“积累经验”。",
    }),
    _u(4, "reading", "order_abc", "HSK 4 Đọc Phần 2 · Sắp xếp đoạn A–B–C #1", {
        "sentences": {
            "A": {"zh": "所以，刚进入职场时不要只看眼前的工资。", "py": "Suǒyǐ, gāng jìnrù zhíchǎng shí búyào zhǐ kàn yǎnqián de gōngzī."},
            "B": {"zh": "一个人的收入往往和他的能力成正比。", "py": "Yī gè rén de shōurù wǎngwǎng hé tā de nénglì chéng zhèngbǐ."},
            "C": {"zh": "只要你认真学习，把本领练强了，机会自然会来。", "py": "Zhǐyào nǐ rènzhēn xuéxí, bǎ běnlǐng liàn qiáng le, jīhuì zìrán huì lái."}
        },
        "correct_order": "BAC",
        "explain_vi": "B nêu quy luật chung → A suy ra '所以' → C khẳng định hướng đi '只要……自然……' ⇒ B–A–C!",
        "explain_zh": "B提出规律，A用“所以”承接，C进一步鼓励，顺序 B-A-C。",
    }),
    _u(4, "reading", "passage_mcq", "HSK 4 Đọc Phần 3 · Đọc hiểu đoạn văn #1", {
        "passage_zh": "调查显示，很多成功的职场前辈在刚工作的前三年里，几乎没有太在意工资高低。他们把精力放在学习专业知识和总结工作方法上，遇到困难也从不推卸责任，因此后来发展得非常快。",
        "passage_py": "Diàochá xiǎnshì, hěn duō chénggōng de zhíchǎng qiánbèi zài gāng gōngzuò de qián sān nián lǐ, jīhū méiyǒu tài zàiyì gōngzī gāodī. Tāmen bǎ jīnglì fàng zài xuéxí zhuānyè zhīshi hé zǒngjié gōngzuò fāngfǎ shàng, yùdào kùnnan yě cóng bù tuīxiè zérèn, yīncǐ hòulái fāzhǎn de fēicháng kuài.",
        "passage_vi": "Khảo sát cho thấy nhiều tiền bối thành công trong 3 năm đầu hầu như không quá để tâm lương cao thấp. Họ dồn sức học kiến thức, tổng kết phương pháp và không né tránh trách nhiệm, nên sau này phát triển rất nhanh.",
        "question_zh": "这些成功的职场前辈刚工作时最注重什么？",
        "question_vi": "Các tiền bối thành công chú trọng điều gì nhất khi mới đi làm?",
        "options": [
            "A. 学习知识和工作方法 (Học kiến thức và phương pháp làm việc)",
            "B. 每天少加班多休息 (Ít tăng ca và nghỉ ngơi nhiều)",
            "C. 第一年就赚很多钱 (Kiếm thật nhiều tiền ngay năm đầu)",
            "D. 频繁更换不同行业 (Thay đổi ngành nghề liên tục)"
        ],
        "correct_idx": 0,
        "explain_vi": "Rõ trong câu 2: '把精力放在学习专业知识和总结工作方法上'.",
        "explain_zh": "文中指出他们把精力放在学习知识和总结工作方法上。",
    }),
    _u(4, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #1 (连词成句)", {
        "prompt_vi": "Bạn đừng quá nôn nóng kiếm tiền.",
        "rule_hint": "Chủ ngữ + 不要太 + Tính từ + Hành động.",
        "slots": [
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "你", "py": "Nǐ"},
            {"role": "ADV", "label": "Phó từ", "expected_zh": "不要太着急", "py": "búyào tài zháojí"},
            {"role": "V", "label": "Hành động", "expected_zh": "赚钱。", "py": "zhuànqián."}
        ]
    }),
    _u(4, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #2 (连词成句)", {
        "prompt_vi": "Vì có việc gấp nên tôi đành phải tăng ca.",
        "rule_hint": "Phủ định kép 不得不 = đành phải.",
        "slots": [
            {"role": "ADV", "label": "Nguyên nhân", "expected_zh": "因为有急事，", "py": "Yīnwèi yǒu jíshì,"},
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "我不得不", "py": "wǒ bùdébù"},
            {"role": "V", "label": "Hành động", "expected_zh": "继续加班。", "py": "jìxù jiābān."}
        ]
    }),
    _u(4, "writing", "make_sentence", "HSK 4 Viết Phần 2 · Đặt câu với từ trọng tâm #1 (看词造句)", {
        "keyword": "经验",
        "pinyin": "jīngyàn",
        "han_viet": "KINH NGHIỆM",
        "meaning_vi": "kinh nghiệm (danh từ)",
        "context_vi": "Tình huống: Chia sẻ kinh nghiệm học tập hoặc làm việc.",
        "samples": [
            {"zh": "她在教学方面有十多年的丰富经验。", "py": "Tā zài jiàoxué fāngmiàn yǒu shí duō nián de fēngfù jīngyàn.", "vi": "Cô ấy có hơn mười năm kinh nghiệm giảng dạy phong phú."},
            {"zh": "多听前辈的经验，能帮我们少走弯路。", "py": "Duō tīng qiánbèi de jīngyàn, néng bāng wǒmen shǎo zǒu wānlù.", "vi": "Nghe nhiều kinh nghiệm của tiền bối giúp ta bớt đi đường vòng."}
        ]
    }),

    # =========================================================================
    # BÀI 5: 只买对的，不买贵的 (Chỉ mua cái đúng, không mua cái đắt)
    # =========================================================================
    _u(5, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #1", {
        "audio_zh": "这件衣服虽然正在打折，但是我平时很少穿这种颜色，买了也是浪费。",
        "audio_py": "Zhè jiàn yīfu suīrán zhèngzài dǎzhé, dànshì wǒ píngshí hěn shǎo chuān zhè zhǒng yánsè, mǎi le yě shì làngfèi.",
        "audio_vi": "Chiếc áo này tuy đang giảm giá nhưng bình thường tôi rất ít mặc màu này, mua về cũng lãng phí.",
        "statement_zh": "★ 说话人打算买这件打折的衣服。",
        "statement_vi": "Người nói dự định mua chiếc áo đang giảm giá này.",
        "is_true": False,
        "explain_vi": "Sai! Người nói bảo '买了也是浪费' (mua cũng lãng phí).",
        "explain_zh": "错误！说话人认为很少穿这种颜色，买了也是浪费。",
    }),
    _u(5, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #2", {
        "audio_zh": "去超市购物的时候，我习惯自己带环保袋，尽量少用塑料袋。",
        "audio_py": "Qù chāoshì gòuwù de shíhou, wǒ xíguàn zìjǐ dài huánbǎodài, jǐnliàng shǎo yòng sùliàodài.",
        "audio_vi": "Khi đi siêu thị mua sắm, mình quen tự mang túi vải môi trường, hạn chế tối đa túi nilon.",
        "statement_zh": "★ 说话人购物时会自带袋子。",
        "statement_vi": "Người nói tự mang túi khi đi mua sắm.",
        "is_true": True,
        "explain_vi": "Đúng! Nghe rõ '自己带环保袋'.",
        "explain_zh": "正确！录音中说“习惯自己带环保袋”。",
    }),
    _u(5, "listening", "dialogue_mcq", "HSK 4 Phần 2 · Hội thoại ngắn #1", {
        "turns": [
            {"speaker": "Nam", "zh": "这张沙发样式真流行，要不咱们买下来放在客厅吧？", "py": "Zhè zhāng shāfā yàngshì zhēn liúxíng, yàobù zánmen mǎi xiàlái fàng zài kètīng ba?", "vi": "Bộ sofa này kiểu dáng hợp mốt thật, hay mình mua về để phòng khách đi?"},
            {"speaker": "Nữ", "zh": "样式确实好看，但咱们客厅不大，这张沙发太占地方了，还是看看小一点的吧。", "py": "Yàngshì quèshí hǎokàn, dàn zánmen kètīng bú dà, zhè zhāng shāfā tài zhàn dìfang le, háishì kànkan xiǎo yīdiǎn de ba.", "vi": "Kiểu dáng đẹp thật nhưng phòng khách mình nhỏ, bộ này chiếm chỗ quá, xem bộ nhỏ hơn đi."}
        ],
        "question_zh": "女的为什么不想买这张沙发？",
        "question_vi": "Vì sao người nữ không muốn mua bộ sofa này?",
        "options": [
            "A. 沙发太大，太占地方 (Sofa quá to, chiếm nhiều chỗ)",
            "B. 沙发样式不够流行 (Kiểu dáng chưa hợp mốt)",
            "C. 价格太便宜质量差 (Giá rẻ quá sợ kém chất lượng)",
            "D. 颜色和墙不搭配 (Màu không hợp với tường)"
        ],
        "correct_idx": 0,
        "explain_vi": "Người nữ nêu rõ: '客厅不大，这张沙发太占地方了'.",
        "explain_zh": "女的说客厅不大，这张沙发“太占地方了”。",
    }),
    _u(5, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #1", {
        "hanzi": "既然不需要，打折再便宜也不要浪费钱。",
        "pinyin": "Jìrán bù xūyào, dǎzhé zài piányi yě búyào làngfèi qián.",
        "tone_numbers": "4,2,4,1,4,3,2,4,2,5,3,2,4,4,4,2",
        "natural_vi": "Đã không cần dùng thì giảm giá rẻ đến mấy cũng đừng phí tiền.",
        "tip_vi": "Nhấn rõ cặp 既然……也不要……"
    }),
    _u(5, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #2", {
        "hanzi": "买家具不能只看广告，更要考虑实际质量和大小。",
        "pinyin": "Mǎi jiājù bù néng zhǐ kàn guǎnggào, gèng yào kǎolǜ shíjì zhìliàng hé dàxiǎo.",
        "tone_numbers": "3,1,4,4,2,3,4,3,4,4,4,3,4,2,4,4,4,2,4,3",
        "natural_vi": "Mua nội thất không thể chỉ xem quảng cáo, càng phải cân nhắc chất lượng và kích cỡ thực tế.",
        "tip_vi": "Chú ý thanh 3 liên tiếp ở 广告 và 考虑."
    }),
    _u(5, "speaking", "qa", "HSKK Phần 3 · Trả lời câu hỏi mở #1", {
        "question_zh": "你平时买东西最看重价格、质量还是品牌？为什么？",
        "question_py": "Nǐ píngshí mǎi dōngxi zuì kànzhòng jiàgé, zhìliàng háishì pǐnpái? Wèishénme?",
        "question_vi": "Bình thường khi mua đồ bạn coi trọng giá cả, chất lượng hay thương hiệu nhất? Vì sao?",
        "keywords": ["质量 (chất lượng)", "价格 (giá cả)", "实际需要 (nhu cầu thực tế)", "浪费 (lãng phí)", "打折 (giảm giá)"],
        "sample_zh": "我最看重质量和实际需要。如果东西质量不好，再便宜也用不了多久；只有买适合自己的好东西，才真正划算。",
        "sample_py": "Wǒ zuì kànzhòng zhìliàng hé shíjì xūyào. Rúguǒ dōngxi zhìliàng bù hǎo, zài piányi yě yòng bù liǎo duō jiǔ; zhǐyǒu mǎi shìhé zìjǐ de hǎo dōngxi, cái zhēnzhèng huásuàn.",
        "sample_vi": "Tôi coi trọng chất lượng và nhu cầu thực tế nhất. Đồ chất lượng kém dù rẻ mấy cũng chẳng dùng được lâu."
    }),
    _u(5, "reading", "fill_blank", "HSK 4 Đọc Phần 1 · Chọn từ điền chỗ trống #1", {
        "sentence_zh": "买东西的时候，我们应该先______它的质量和实际需要。",
        "sentence_py": "Mǎi dōngxi de shíhou, wǒmen yīnggāi xiān ______ tā de zhìliàng hé shíjì xūyào.",
        "sentence_vi": "Khi mua đồ, chúng ta nên ______ chất lượng và nhu cầu thực tế trước.",
        "options": [
            {"zh": "考虑", "py": "kǎolǜ", "hv": "KHẢO LỰ"},
            {"zh": "原谅", "py": "yuánliàng", "hv": "THA THỨ"},
            {"zh": "祝贺", "py": "zhùhè", "hv": "CHÚC MỪNG"},
            {"zh": "加班", "py": "jiābān", "hv": "TĂNG CA"}
        ],
        "correct_idx": 0,
        "explain_vi": "考虑质量和需要 = cân nhắc chất lượng và nhu cầu.",
        "explain_zh": "固定搭配：“考虑质量和实际需要”。",
    }),
    _u(5, "reading", "order_abc", "HSK 4 Đọc Phần 2 · Sắp xếp đoạn A–B–C #1", {
        "sentences": {
            "A": {"zh": "结果买回家以后，很多东西一次都没用过。", "py": "Jiéguǒ mǎi huíjiā yǐhòu, hěn duō dōngxi yī cì dōu méi yòng guo."},
            "B": {"zh": "现在网上经常有各种打折活动，吸引大家购物。", "py": "Xiànzài wǎngshàng jīngcháng yǒu gèzhǒng dǎzhé huódòng, xīyǐn dàjiā gòuwù."},
            "C": {"zh": "所以，下单前最好问问自己是不是真的需要。", "py": "Suǒyǐ, xiàdān qián zuìhǎo wènwen zìjǐ shì bùshì zhēnde xūyào."}
        },
        "correct_order": "BAC",
        "explain_vi": "B nêu bối cảnh khuyến mãi → A nêu hệ quả '结果' → C chốt lời khuyên '所以' ⇒ B–A–C!",
        "explain_zh": "B引出现象，A用“结果”说明问题，C用“所以”提出建议，顺序 B-A-C。",
    }),
    _u(5, "reading", "passage_mcq", "HSK 4 Đọc Phần 3 · Đọc hiểu đoạn văn #1", {
        "passage_zh": "很多广告会把商品拍得非常漂亮，让人看了就忍不住想买。但真正聪明的消费者不会被广告牵着鼻子走，他们会比较不同产品的优点和缺点，只买适合自己、性价比高的商品。",
        "passage_py": "Hěn duō guǎnggào huì bǎ shāngpǐn pāi de fēicháng piàoliang, ràng rén kàn le jiù rěn bù zhù xiǎng mǎi. Dàn zhēnzhèng cōngmíng de xiāofèizhě bù huì bèi guǎnggào qiān zhe bízi zǒu, tāmen huì bǐjiào bùtóng chǎnpǐn de yōudiǎn hé quēdiǎn, zhǐ mǎi shìhé zìjǐ, xìngjiàbǐ gāo de shāngpǐn.",
        "passage_vi": "Nhiều quảng cáo quay sản phẩm cực đẹp khiến ai xem cũng muốn mua. Nhưng người tiêu dùng thông minh không bị quảng cáo dắt mũi, họ so sánh ưu nhược điểm và chỉ mua sản phẩm hợp mình, giá trị tốt.",
        "question_zh": "聪明的消费者购物时会怎么做？",
        "question_vi": "Người tiêu dùng thông minh sẽ làm gì khi mua sắm?",
        "options": [
            "A. 比较优缺点，买适合自己的 (So sánh ưu nhược điểm, mua đồ hợp mình)",
            "B. 看到漂亮的广告就马上买 (Thấy quảng cáo đẹp là mua ngay)",
            "C. 只挑价格最贵的商品 (Chỉ chọn món đắt tiền nhất)",
            "D. 从来不在网上买东西 (Chưa bao giờ mua đồ online)"
        ],
        "correct_idx": 0,
        "explain_vi": "Câu cuối nói rõ: '比较不同产品的优点和缺点，只买适合自己的'.",
        "explain_zh": "末句说明他们会比较优缺点，只买适合自己的商品。",
    }),
    _u(5, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #1 (连词成句)", {
        "prompt_vi": "Mua đồ chỉ mua cái đúng, không mua cái đắt.",
        "rule_hint": "Vế đối xứng nổi tiếng của Bài 5: 只买对的，不买贵的!",
        "slots": [
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "买东西", "py": "Mǎi dōngxi"},
            {"role": "V", "label": "Nên chọn", "expected_zh": "只买对的，", "py": "zhǐ mǎi duì de,"},
            {"role": "C", "label": "Đối lập", "expected_zh": "不买贵的。", "py": "bù mǎi guì de."}
        ]
    }),
    _u(5, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #2 (连词成句)", {
        "prompt_vi": "Tiện đường bạn giúp tôi mua một chai nước trái cây nhé.",
        "rule_hint": "Phó từ 顺便 (tiện thể) đứng trước động từ 帮我买.",
        "slots": [
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "你", "py": "Nǐ"},
            {"role": "ADV", "label": "Phó từ", "expected_zh": "顺便帮我买", "py": "shùnbiàn bāng wǒ mǎi"},
            {"role": "O", "label": "Tân ngữ", "expected_zh": "一瓶果汁吧。", "py": "yī píng guǒzhī ba."}
        ]
    }),
    _u(5, "writing", "make_sentence", "HSK 4 Viết Phần 2 · Đặt câu với từ trọng tâm #1 (看词造句)", {
        "keyword": "质量",
        "pinyin": "zhìliàng",
        "han_viet": "CHẤT LƯỢNG",
        "meaning_vi": "chất lượng (danh từ)",
        "context_vi": "Tình huống: Đánh giá chất lượng sản phẩm hoặc chất lượng giấc ngủ.",
        "samples": [
            {"zh": "这家店的衣服虽然不贵，但是质量非常好。", "py": "Zhè jiā diàn de yīfu suīrán bú guì, dànshì zhìliàng fēicháng hǎo.", "vi": "Quần áo tiệm này tuy không đắt nhưng chất lượng rất tốt."},
            {"zh": "睡前玩手机会影响我们的睡眠质量。", "py": "Shuìqián wán shǒujī huì yǐngxiǎng wǒmen de shuìmián zhìliàng.", "vi": "Chơi điện thoại trước khi ngủ sẽ ảnh hưởng chất lượng giấc ngủ."}
        ]
    }),

    # =========================================================================
    # BÀI 6: 一分钱一分货 (Tiền nào của nấy)
    # =========================================================================
    _u(6, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #1", {
        "audio_zh": "这家店的手机价格虽然贵一点，但是质量确实有保证，而且一年内免费修理。",
        "audio_py": "Zhè jiā diàn de shǒujī jiàgé suīrán guì yīdiǎn, dànshì zhìliàng quèshí yǒu bǎozhèng, érqiě yī nián nèi miǎnfèi xiūlǐ.",
        "audio_vi": "Điện thoại tiệm này giá tuy đắt hơn chút nhưng chất lượng thật sự đảm bảo, lại sửa miễn phí trong 1 năm.",
        "statement_zh": "★ 这家店一年内可以免费修理手机。",
        "statement_vi": "Cửa hàng này bảo hành sửa điện thoại miễn phí trong 1 năm.",
        "is_true": True,
        "explain_vi": "Đúng! Nghe rõ cụm cuối '一年内免费修理'.",
        "explain_zh": "正确！录音最后提到“一年内免费修理”。",
    }),
    _u(6, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #2", {
        "audio_zh": "那位售货员非常有耐心，不但详细介绍了各种果汁的味道，还提醒我们活动今天结束。",
        "audio_py": "Nà wèi shòuhuòyuán fēicháng yǒu nàixīn, búdàn xiángxì jièshào le gèzhǒng guǒzhī de wèidào, hái tíxǐng wǒmen huódòng jīntiān jiéshù.",
        "audio_vi": "Nhân viên bán hàng đó rất kiên nhẫn, không chỉ giới thiệu kỹ vị các loại nước ép mà còn nhắc hôm nay hết khuyến mãi.",
        "statement_zh": "★ 售货员的态度不太友好。",
        "statement_vi": "Thái độ nhân viên bán hàng không thân thiện lắm.",
        "is_true": False,
        "explain_vi": "Sai! Nhân viên đó '非常有耐心' (rất kiên nhẫn) và còn nhiệt tình nhắc khách.",
        "explain_zh": "错误！售货员非常有耐心，服务周到。",
    }),
    _u(6, "listening", "dialogue_mcq", "HSK 4 Phần 2 · Hội thoại ngắn #1", {
        "turns": [
            {"speaker": "Nữ", "zh": "请问，我上周在这儿买的电脑屏幕有点问题，能帮忙看看吗？", "py": "Qǐngwèn, wǒ shàng zhōu zài zhèr mǎi de diànnǎo píngmù yǒudiǎn wèntí, néng bāngmáng kànkan ma?", "vi": "Xin hỏi, màn hình máy tính tôi mua ở đây tuần trước hơi có vấn đề, xem giúp tôi được không?"},
            {"speaker": "Nam", "zh": "您放心，产品在一个月内可以免费修理或者直接换新的，请出示一下发票。", "py": "Nín fàngxīn, chǎnpǐn zài yī gè yuè nèi kěyǐ miǎnfèi xiūlǐ huòzhě zhíjiē huàn xīn de, qǐng chūshì yīxià fāpiào.", "vi": "Chị yên tâm, trong 1 tháng sản phẩm được sửa miễn phí hoặc đổi mới trực tiếp, vui lòng cho xem hóa đơn."}
        ],
        "question_zh": "这段对话最可能发生在哪儿？",
        "question_vi": "Đoạn hội thoại này có khả năng xảy ra ở đâu nhất?",
        "options": [
            "A. 电子产品商店 (Cửa hàng đồ điện tử)",
            "B. 医院挂号处 (Quầy đăng ký bệnh viện)",
            "C. 银行柜台 (Quầy ngân hàng)",
            "D. 图书馆借书处 (Quầy mượn sách thư viện)"
        ],
        "correct_idx": 0,
        "explain_vi": "Các từ khóa: 电脑屏幕, 免费修理, 换新的, 发票 → Cửa hàng đồ điện tử.",
        "explain_zh": "关键词“电脑屏幕、免费修理、换新的”说明在电子产品商店。",
    }),
    _u(6, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #1", {
        "hanzi": "俗话说一分钱一分货，质量好才用得久。",
        "pinyin": "Súhuà shuō yī fēn qián yī fēn huò, zhìliàng hǎo cái yòng de jiǔ.",
        "tone_numbers": "2,4,1,1,1,2,1,1,4,4,4,3,2,4,5,3",
        "natural_vi": "Tục ngữ nói tiền nào của nấy, chất lượng tốt mới dùng được lâu.",
        "tip_vi": "Ngắt hơi tự nhiên sau 一分货."
    }),
    _u(6, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #2", {
        "hanzi": "这家餐厅既干净又舒服，非常值得推荐给朋友。",
        "pinyin": "Zhè jiā cāntīng jì gānjìng yòu shūfu, fēicháng zhídé tuījiàn gěi péngyou.",
        "tone_numbers": "4,1,1,1,4,1,4,4,1,5,1,2,2,2,1,4,3,2,5",
        "natural_vi": "Nhà hàng này vừa sạch vừa thoải mái, rất đáng giới thiệu cho bạn bè.",
        "tip_vi": "Nhấn rõ cặp 既……又…… và 值得."
    }),
    _u(6, "speaking", "qa", "HSKK Phần 3 · Trả lời câu hỏi mở #1", {
        "question_zh": "你同意“一分钱一分货”这句话吗？请举一个例子说明。",
        "question_py": "Nǐ tóngyì 'yī fēn qián yī fēn huò' zhè jù huà ma? Qǐng jǔ yī gè lìzi shuōmíng.",
        "question_vi": "Bạn có đồng ý với câu 'Tiền nào của nấy' không? Hãy nêu 1 ví dụ minh họa.",
        "keywords": ["确实 (thật sự)", "值得 (xứng đáng)", "服务 (dịch vụ)", "保证 (đảm bảo)", "既……又……"],
        "sample_zh": "大部分情况下我同意这句话。比如买一双运动鞋，价格稍贵的往往既舒服又耐穿，售后服务也更有保证，长远来看很值得。",
        "sample_py": "Dàbùfen qíngkuàng xià wǒ tóngyì zhè jù huà. Bǐrú mǎi yī shuāng yùndòngxié, jiàgé shāo guì de wǎngwǎng jì shūfu yòu nàichuān, shòuhòu fúwù yě gèng yǒu bǎozhèng, chángyuǎn lái kàn hěn zhídé.",
        "sample_vi": "Phần lớn trường hợp tôi đồng ý. Ví dụ mua giày thể thao, đôi đắt hơn chút thường vừa êm vừa bền và có bảo hành tốt."
    }),
    _u(6, "reading", "fill_blank", "HSK 4 Đọc Phần 1 · Chọn từ điền chỗ trống #1", {
        "sentence_zh": "这部电影的内容非常精彩，非常______大家去看。",
        "sentence_py": "Zhè bù diànyǐng de nèiróng fēicháng jīngcǎi, fēicháng ______ dàjiā qù kàn.",
        "sentence_vi": "Nội dung bộ phim này cực kỳ đặc sắc, rất ______ để mọi người đi xem.",
        "options": [
            {"zh": "值得", "py": "zhídé", "hv": "TRỊ ĐẮC"},
            {"zh": "免费", "py": "miǎnfèi", "hv": "MIỄN PHÍ"},
            {"zh": "修理", "py": "xiūlǐ", "hv": "TU LÝ"},
            {"zh": "提醒", "py": "tíxǐng", "hv": "NHẮC NHỞ"}
        ],
        "correct_idx": 0,
        "explain_vi": "值得 + Động từ = đáng để làm gì.",
        "explain_zh": "固定搭配：“值得大家去看”。",
    }),
    _u(6, "reading", "order_abc", "HSK 4 Đọc Phần 2 · Sắp xếp đoạn A–B–C #1", {
        "sentences": {
            "A": {"zh": "而且售后服务非常周到，一年内免费维修。", "py": "Érqiě shòuhòu fúwù fēicháng zhōudào, yī nián nèi miǎnfèi wéixiū."},
            "B": {"zh": "虽然这个品牌的价格比普通牌子高一些，", "py": "Suīrán zhège pǐnpái de jiàgé bǐ pǔtōng páizi gāo yīxiē,"},
            "C": {"zh": "但它的产品确实非常耐用，", "py": "Dàn tā de chǎnpǐn quèshí fēicháng nàiyòng,"}
        },
        "correct_order": "BCA",
        "explain_vi": "B mở '虽然' → C chuyển ngoặt '但' → A bổ sung '而且' ⇒ B–C–A!",
        "explain_zh": "B“虽然”起头，C“但”转折，A“而且”递进，顺序 B-C-A。",
    }),
    _u(6, "reading", "passage_mcq", "HSK 4 Đọc Phần 3 · Đọc hiểu đoạn văn #1", {
        "passage_zh": "一家商店想要留住老顾客，靠的不仅仅是低价格。更重要的是过硬的产品质量和热情耐心的服务。如果顾客对产品和服务都很满意，他们不仅会再次光顾，还会主动推荐给身边的亲友。",
        "passage_py": "Yī jiā shāngdiàn xiǎng yào liúzhù lǎo gùkè, kào de bù jǐnjǐn shì dī jiàgé. Gèng zhòngyào de shì guòyìng de chǎnpǐn zhìliàng hé rèqíng nàixīn de fúwù. Rúguǒ gùkè duì chǎnpǐn hé fúwù dōu hěn mǎnyì, tāmen bùjǐn huì zàicì guānggù, hái huì zhǔdòng tuījiàn gěi shēnbiān de qīnyǒu.",
        "passage_vi": "Một cửa hàng muốn giữ chân khách quen không chỉ dựa vào giá rẻ mà quan trọng hơn là chất lượng tốt và dịch vụ nhiệt tình. Nếu khách hài lòng, họ sẽ quay lại và giới thiệu cho bạn bè.",
        "question_zh": "商店留住老顾客最重要的是什么？",
        "question_vi": "Điều gì quan trọng nhất giúp cửa hàng giữ chân khách quen?",
        "options": [
            "A. 好质量和好服务 (Chất lượng tốt và dịch vụ tốt)",
            "B. 每天举行免费抽奖 (Mỗi ngày tổ chức bốc thăm miễn phí)",
            "C. 把价格降到最低 (Hạ giá xuống mức thấp nhất)",
            "D. 请著名演员拍广告 (Mời diễn viên nổi tiếng quảng cáo)"
        ],
        "correct_idx": 0,
        "explain_vi": "Câu 2 nêu rõ: '更重要的是过硬的产品质量和热情耐心的服务'.",
        "explain_zh": "文中第二句点明：过硬的产品质量和热情耐心的服务。",
    }),
    _u(6, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #1 (连词成句)", {
        "prompt_vi": "Hàng ở tiệm này chất lượng thật sự rất tốt.",
        "rule_hint": "Chủ ngữ + 质量确实 + 非常好.",
        "slots": [
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "这家店的货", "py": "Zhè jiā diàn de huò"},
            {"role": "ADV", "label": "Nhấn mạnh", "expected_zh": "质量确实", "py": "zhìliàng quèshí"},
            {"role": "V", "label": "Đánh giá", "expected_zh": "非常好。", "py": "fēicháng hǎo."}
        ]
    }),
    _u(6, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #2 (连词成句)", {
        "prompt_vi": "Cảm ơn bạn đã nhắc tôi mang theo ô.",
        "rule_hint": "谢谢你 + 提醒我 + Động từ.",
        "slots": [
            {"role": "V", "label": "Cảm ơn", "expected_zh": "谢谢你", "py": "Xièxie nǐ"},
            {"role": "V", "label": "Nhắc nhở", "expected_zh": "提醒我", "py": "tíxǐng wǒ"},
            {"role": "O", "label": "Nội dung", "expected_zh": "带上雨伞。", "py": "dài shàng yǔsǎn."}
        ]
    }),
    _u(6, "writing", "make_sentence", "HSK 4 Viết Phần 2 · Đặt câu với từ trọng tâm #1 (看词造句)", {
        "keyword": "值得",
        "pinyin": "zhídé",
        "han_viet": "TRỊ ĐẮC",
        "meaning_vi": "đáng, xứng đáng (động từ)",
        "context_vi": "Tình huống: Khen một cuốn sách, chuyến đi hoặc bộ phim rất đáng trải nghiệm.",
        "samples": [
            {"zh": "这本书内容很实用，非常值得仔细阅读。", "py": "Zhè běn shū nèiróng hěn shíyòng, fēicháng zhídé zǐxì yuèdú.", "vi": "Cuốn sách này nội dung rất thiết thực, cực đáng đọc kỹ."},
            {"zh": "这次旅行虽然有点累，但是非常值得。", "py": "Zhè cì lǚxíng suīrán yǒudiǎn lèi, dànshì fēicháng zhídé.", "vi": "Chuyến du lịch này tuy hơi mệt nhưng rất đáng giá."}
        ]
    }),

    # =========================================================================
    # BÀI 7: 最好的医生是自己 (Bác sĩ tốt nhất là chính mình)
    # =========================================================================
    _u(7, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #1", {
        "audio_zh": "很多人以为喝咖啡能让人更有精神，其实如果晚上喝太多，反而会影响睡眠质量。",
        "audio_py": "Hěn duō rén yǐwéi hē kāfēi néng ràng rén gèng yǒu jīngshén, qíshí rúguǒ wǎnshang hē tài duō, fǎn'ér huì yǐngxiǎng shuìmián zhìliàng.",
        "audio_vi": "Nhiều người tưởng uống cà phê giúp tỉnh táo, thật ra tối uống nhiều quá lại ảnh hưởng chất lượng giấc ngủ.",
        "statement_zh": "★ 晚上喝太多咖啡对睡眠不好。",
        "statement_vi": "Buổi tối uống quá nhiều cà phê không tốt cho giấc ngủ.",
        "is_true": True,
        "explain_vi": "Đúng! '影响睡眠质量' đồng nghĩa với '对睡眠不好'.",
        "explain_zh": "正确！“影响睡眠质量”即对睡眠不好。",
    }),
    _u(7, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #2", {
        "audio_zh": "与其生病以后再去吃药，不如平时就养成早睡早起、坚持锻炼的好习惯。",
        "audio_py": "Yǔqí shēngbìng yǐhòu zài qù chīyào, bùrú píngshí jiù yǎngchéng zǎoshuì zǎoqǐ, jiānchí duànliàn de hǎo xíguàn.",
        "audio_vi": "Thay vì ốm rồi mới uống thuốc, chi bằng bình thường rèn thói quen ngủ sớm dậy sớm và tập thể dục.",
        "statement_zh": "★ 平时坚持锻炼比生病吃药更重要。",
        "statement_vi": "Bình thường tập thể dục quan trọng hơn bị ốm mới uống thuốc.",
        "is_true": True,
        "explain_vi": "Đúng! Trong '与其 A，不如 B', vế sau 不如 là điều được khuyên ưu tiên.",
        "explain_zh": "正确！“与其……不如……”强调后者更可取。",
    }),
    _u(7, "listening", "dialogue_mcq", "HSK 4 Phần 2 · Hội thoại ngắn #1", {
        "turns": [
            {"speaker": "Nữ", "zh": "你最近气色好多了，是不是在坚持锻炼？", "py": "Nǐ zuìjìn qìsè hǎo duō le, shì bùshì zài jiānchí duànliàn?", "vi": "Gần đây sắc mặt bạn tốt hơn nhiều, có phải đang chăm tập thể dục không?"},
            {"speaker": "Nam", "zh": "对，医生建议我戒烟并且每天晚饭后散步四十分钟，现在晚上睡得特别香。", "py": "Duì, yīshēng jiànyì wǒ jièyān bìngqiě měitiān wǎnfàn hòu sànbù sìshí fēnzhōng, xiànzài wǎnshang shuì de tèbié xiāng.", "vi": "Đúng rồi, bác sĩ khuyên mình bỏ thuốc và đi bộ 40 phút sau bữa tối, giờ đêm ngủ ngon lắm."}
        ],
        "question_zh": "男的最近养成了什么习惯？",
        "question_vi": "Gần đây người nam đã rèn được thói quen gì?",
        "options": [
            "A. 晚饭后散步锻炼 (Đi bộ tập thể dục sau bữa tối)",
            "B. 每天早上喝浓茶 (Uống trà đặc mỗi sáng)",
            "C. 熬夜看书学习 (Thức khuya đọc sách)",
            "D. 周末去爬山 (Cuối tuần đi leo núi)"
        ],
        "correct_idx": 0,
        "explain_vi": "Nghe rõ '每天晚饭后散步四十分钟'.",
        "explain_zh": "男的说他听从医生建议，每天晚饭后散步。",
    }),
    _u(7, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #1", {
        "hanzi": "保持好心情和规律的睡眠，就是最好的医生。",
        "pinyin": "Bǎochí hǎo xīnqíng hé guīlǜ de shuìmián, jiùshì zuì hǎo de yīshēng.",
        "tone_numbers": "3,2,3,1,2,2,1,4,5,4,2,4,4,4,3,5,1,1",
        "natural_vi": "Giữ tâm trạng vui và giấc ngủ điều độ chính là bác sĩ tốt nhất.",
        "tip_vi": "Chú ý tròn môi âm ü ở 规律 (guīlǜ)."
    }),
    _u(7, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #2", {
        "hanzi": "工作压力再大，也不能忽视自己的身体健康。",
        "pinyin": "Gōngzuò yālì zài dà, yě bù néng hūshì zìjǐ de shēntǐ jiànkāng.",
        "tone_numbers": "1,4,1,4,4,4,3,4,2,1,4,4,3,5,1,3,4,1",
        "natural_vi": "Áp lực công việc lớn đến mấy cũng không thể xem nhẹ sức khỏe bản thân.",
        "tip_vi": "Nhấn rõ cặp 再……也不能……"
    }),
    _u(7, "speaking", "qa", "HSKK Phần 3 · Trả lời câu hỏi mở #1", {
        "question_zh": "平时工作或学习压力大的时候，你一般怎么放松自己？",
        "question_py": "Píngshí gōngzuò huò xuéxí yālì dà de shíhou, nǐ yībān zěnme fàngsōng zìjǐ?",
        "question_vi": "Khi công việc hoặc học tập áp lực lớn, bạn thường thư giãn cách nào?",
        "keywords": ["压力 (áp lực)", "放松 (thư giãn)", "散步 (đi dạo)", "睡眠 (giấc ngủ)", "不但……而且……"],
        "sample_zh": "压力大的时候，我喜欢去公园散步或者听音乐。这样不但能放松心情，而且对身体健康也很有帮助。",
        "sample_py": "Yālì dà de shíhou, wǒ xǐhuan qù gōngyuán sànbù huòzhě tīng yīnyuè. Zhèyàng búdàn néng fàngsōng xīnqíng, érqiě duì shēntǐ jiànkāng yě hěn yǒu bāngzhù.",
        "sample_vi": "Lúc áp lực tôi thích đi dạo công viên hoặc nghe nhạc, vừa thư giãn tâm trạng vừa tốt cho sức khỏe."
    }),
    _u(7, "reading", "fill_blank", "HSK 4 Đọc Phần 1 · Chọn từ điền chỗ trống #1", {
        "sentence_zh": "每天坚持运动半小时，有助于我们______工作压力。",
        "sentence_py": "Měitiān jiānchí yùndòng bàn xiǎoshí, yǒuzhùyú wǒmen ______ gōngzuò yālì.",
        "sentence_vi": "Mỗi ngày vận động nửa tiếng giúp chúng ta ______ áp lực công việc.",
        "options": [
            {"zh": "减轻", "py": "jiǎnqīng", "hv": "GIẢM KHINH"},
            {"zh": "增加", "py": "zēngjiā", "hv": "TĂNG GIA"},
            {"zh": "延长", "py": "yáncháng", "hv": "KÉO DÀI"},
            {"zh": "拒绝", "py": "jùjué", "hv": "TỪ CHỐI"}
        ],
        "correct_idx": 0,
        "explain_vi": "减轻压力 = giảm bớt áp lực.",
        "explain_zh": "固定搭配：“减轻工作压力”。",
    }),
    _u(7, "reading", "order_abc", "HSK 4 Đọc Phần 2 · Sắp xếp đoạn A–B–C #1", {
        "sentences": {
            "A": {"zh": "不仅如此，它还能帮助我们减轻工作压力。", "py": "Bùjǐn rúcǐ, tā hái néng bāngzhù wǒmen jiǎnqīng gōngzuò yālì."},
            "B": {"zh": "每天坚持跑步三十分钟对身体有很多好处。", "py": "Měitiān jiānchí pǎobù sānshí fēnzhōng duì shēntǐ yǒu hěn duō hǎochu."},
            "C": {"zh": "首先，跑步可以增强我们的体质，减少生病的机会。", "py": "Shǒuxiān, pǎobù kěyǐ zēngqiáng wǒmen de tǐzhì, jiǎnshǎo shēngbìng de jīhuì."}
        },
        "correct_order": "BCA",
        "explain_vi": "B nêu câu chủ đề → C có '首先' → A nối '不仅如此' ⇒ B–C–A!",
        "explain_zh": "B总起，C以“首先”分述，A以“不仅如此”递进，顺序 B-C-A。",
    }),
    _u(7, "reading", "passage_mcq", "HSK 4 Đọc Phần 3 · Đọc hiểu đoạn văn #1", {
        "passage_zh": "许多现代人平时不注意饮食规律，经常熬夜加班，等到身体不舒服了才慌忙去医院看病。其实，最好的医生就是我们自己：合理的饮食、充足的睡眠和适当的锻炼，比任何药物都有效。",
        "passage_py": "Xǔduō xiàndàirén píngshí bù zhùyì yǐnshí guīlǜ, jīngcháng áoyè jiābān, děngdào shēntǐ bù shūfu le cái huāngmáng qù yīyuàn kànbìng. Qíshí, zuì hǎo de yīshēng jiùshì wǒmen zìjǐ: hélǐ de yǐnshí, chōngzú de shuìmián hé shìdàng de duànliàn, bǐ rènhé yàowù dōu yǒuxiào.",
        "passage_vi": "Nhiều người hiện đại không chú ý ăn uống điều độ, hay thức khuya, đợi ốm mới vội đi viện. Thật ra bác sĩ tốt nhất là chính mình: ăn uống hợp lý, ngủ đủ và vận động đều đặn hiệu quả hơn mọi loại thuốc.",
        "question_zh": "为什么说“最好的医生是自己”？",
        "question_vi": "Vì sao nói 'Bác sĩ tốt nhất là chính mình'?",
        "options": [
            "A. 健康的生活习惯比药物更有效 (Thói quen sống lành mạnh hiệu quả hơn thuốc)",
            "B. 医院里的医生都不够专业 (Bác sĩ ở bệnh viện không đủ chuyên môn)",
            "C. 生病的时候不需要吃药 (Khi bị ốm không cần uống thuốc)",
            "D. 自己买药比去医院便宜 (Tự mua thuốc rẻ hơn đi viện)"
        ],
        "correct_idx": 0,
        "explain_vi": "Câu cuối giải thích rõ: ăn uống, ngủ đủ và vận động hiệu quả hơn mọi thuốc.",
        "explain_zh": "最后一句解释：合理饮食、充足睡眠和适当锻炼比任何药物都有效。",
    }),
    _u(7, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #1 (连词成句)", {
        "prompt_vi": "Thay vì ở nhà xem điện thoại, chi bằng ra công viên đi dạo.",
        "rule_hint": "Khung câu: 与其 + A，不如 + B.",
        "slots": [
            {"role": "ADV", "label": "Thay vì", "expected_zh": "与其在家看手机，", "py": "Yǔqí zài jiā kàn shǒujī,"},
            {"role": "ADV", "label": "Chi bằng", "expected_zh": "不如", "py": "bùrú"},
            {"role": "V", "label": "Hành động", "expected_zh": "去公园散步。", "py": "qù gōngyuán sànbù."}
        ]
    }),
    _u(7, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #2 (连词成句)", {
        "prompt_vi": "Chúng ta nên hình thành thói quen ngủ sớm dậy sớm.",
        "rule_hint": "Chủ ngữ + 应该养成 + Định ngữ + 的好习惯.",
        "slots": [
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "我们", "py": "Wǒmen"},
            {"role": "V", "label": "Động từ", "expected_zh": "应该养成", "py": "yīnggāi yǎngchéng"},
            {"role": "O", "label": "Tân ngữ", "expected_zh": "早睡早起的好习惯。", "py": "zǎoshuì zǎoqǐ de hǎo xíguàn."}
        ]
    }),
    _u(7, "writing", "make_sentence", "HSK 4 Viết Phần 2 · Đặt câu với từ trọng tâm #1 (看词造句)", {
        "keyword": "养成",
        "pinyin": "yǎngchéng",
        "han_viet": "DƯỠNG THÀNH",
        "meaning_vi": "hình thành, rèn luyện thành (thói quen)",
        "context_vi": "Tình huống: Nói về thói quen tốt cho sức khỏe hoặc việc học.",
        "samples": [
            {"zh": "我养成了每天早上锻炼半小时的好习惯。", "py": "Wǒ yǎngchéng le měitiān zǎoshang duànliàn bàn xiǎoshí de hǎo xíguàn.", "vi": "Tôi đã hình thành thói quen tốt tập thể dục nửa tiếng mỗi sáng."},
            {"zh": "从小养成读书的习惯让人受益一生。", "py": "Cóngxiǎo yǎngchéng dúshū de xíguàn ràng rén shòuyì yīshēng.", "vi": "Rèn thói quen đọc sách từ nhỏ mang lại lợi ích cả đời."}
        ]
    }),

    # =========================================================================
    # BÀI 8: 生活中不缺少美 (Cuộc sống không thiếu cái đẹp)
    # =========================================================================
    _u(8, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #1", {
        "audio_zh": "生活中并不是缺少美，而是缺少发现美的眼睛。只要我们放慢脚步，到处都是好风景。",
        "audio_py": "Shēnghuó zhōng bìng bùshì quēshǎo měi, érshì quēshǎo fāxiàn měi de yǎnjing. Zhǐyào wǒmen fàngmàn jiǎobù, dàochù dōu shì hǎo fēngjǐng.",
        "audio_vi": "Cuộc sống vốn không thiếu cái đẹp, mà thiếu đôi mắt phát hiện cái đẹp. Chỉ cần bước chậm lại, đâu đâu cũng là cảnh đẹp.",
        "statement_zh": "★ 只要仔细观察，身边到处都是美。",
        "statement_vi": "Chỉ cần quan sát kỹ, xung quanh đâu đâu cũng có cái đẹp.",
        "is_true": True,
        "explain_vi": "Đúng! Ý chính trùng khớp câu '放慢脚步，到处都是好风景'.",
        "explain_zh": "正确！放慢脚步留心观察，到处都是好风景。",
    }),
    _u(8, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #2", {
        "audio_zh": "今天下了一整天雨，本来心情有点低落，后来看到雨后清新的树叶，突然觉得很舒服。",
        "audio_py": "Jīntiān xià le yī zhěng tiān yǔ, běnlái xīnqíng yǒudiǎn dīluò, hòulái kàndào yǔhòu qīngxīn de shùyè, tūrán juéde hěn shūfu.",
        "audio_vi": "Hôm nay mưa suốt cả ngày, vốn tâm trạng hơi trầm, sau thấy lá cây tươi mát sau mưa bỗng thấy rất dễ chịu.",
        "statement_zh": "★ 说话人最后的心情变好了。",
        "statement_vi": "Tâm trạng người nói cuối cùng đã tốt lên.",
        "is_true": True,
        "explain_vi": "Đúng! Sau '后来' người nói cảm thấy '突然觉得很舒服'.",
        "explain_zh": "正确！“后来……突然觉得很舒服”说明心情变好了。",
    }),
    _u(8, "listening", "dialogue_mcq", "HSK 4 Phần 2 · Hội thoại ngắn #1", {
        "turns": [
            {"speaker": "Nam", "zh": "这张照片拍得真漂亮！你去哪儿旅游拍的？", "py": "Zhè zhāng zhàopiàn pāi de zhēn piàoliang! Nǐ qù nǎr lǚyóu pāi de?", "vi": "Bức ảnh này chụp đẹp quá! Bạn đi du lịch ở đâu chụp thế?"},
            {"speaker": "Nữ", "zh": "哈哈，哪儿也没去，就是今天早上在去公司的路上，阳光照在老建筑上特别美。", "py": "Hāhā, nǎr yě méi qù, jiùshì jīntiān zǎoshang zài qù gōngsī de lùshang, yángguāng zhào zài lǎo jiànzhù shàng tèbié měi.", "vi": "Haha có đi đâu đâu, sáng nay trên đường đi làm thấy nắng chiếu lên tòa nhà cổ đẹp quá."}
        ],
        "question_zh": "这张照片是在哪儿拍的？",
        "question_vi": "Bức ảnh này được chụp ở đâu?",
        "options": [
            "A. 上班的路上 (Trên đường đi làm)",
            "B. 著名的旅游城市 (Thành phố du lịch nổi tiếng)",
            "C. 艺术博物馆里 (Trong bảo tàng nghệ thuật)",
            "D. 老家公园里 (Ở công viên quê nhà)"
        ],
        "correct_idx": 0,
        "explain_vi": "Người nữ nói '今天早上在去公司的路上' (trên đường đến công ty sáng nay).",
        "explain_zh": "女的说是在“去公司的路上”拍的。",
    }),
    _u(8, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #1", {
        "hanzi": "用乐观的心态面对生活，每天都充满阳光。",
        "pinyin": "Yòng lèguān de xīntài miànduì shēnghuó, měitiān dōu chōngmǎn yángguāng.",
        "tone_numbers": "4,4,1,5,1,4,4,4,1,2,3,1,1,1,3,2,1",
        "natural_vi": "Dùng tâm thế lạc quan đối diện cuộc sống, mỗi ngày đều ngập tràn ánh nắng.",
        "tip_vi": "Đọc tròn vành 乐观 (lèguān) và 充满 (chōngmǎn)."
    }),
    _u(8, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #2", {
        "hanzi": "换一个角度欣赏世界，你会发现许多意想不到的美。",
        "pinyin": "Huàn yī gè jiǎodù xīnshǎng shìjiè, nǐ huì fāxiàn xǔduō yìxiǎngbúdào de měi.",
        "tone_numbers": "4,1,4,3,4,1,3,4,4,3,4,1,4,3,1,4,3,2,4,5,3",
        "natural_vi": "Đổi góc nhìn thưởng thức thế giới, bạn sẽ phát hiện nhiều vẻ đẹp bất ngờ.",
        "tip_vi": "Ngắt nhẹ sau 世界 để câu dài nghe tự nhiên."
    }),
    _u(8, "speaking", "qa", "HSKK Phần 3 · Trả lời câu hỏi mở #1", {
        "question_zh": "说说你在日常生活中发现过哪些让人感动的小美好？",
        "question_py": "Shuōshuo nǐ zài rìcháng shēnghuó zhōng fāxiàn guo nǎxiē ràng rén gǎndòng de xiǎo měihǎo?",
        "question_vi": "Kể về một vẻ đẹp nhỏ bé khiến bạn xúc động trong đời sống hằng ngày.",
        "keywords": ["发现 (phát hiện)", "角度 (góc độ)", "乐观 (lạc quan)", "风景 (phong cảnh)", "感动 (cảm động)"],
        "sample_zh": "平时上班路上，我常常看到阳光照在绿树上，或者陌生人互相微笑让座。只要用心观察，这些小事都能让一整天充满好心情。",
        "sample_py": "Píngshí shàngbān lùshang, wǒ chángcháng kàndào yángguāng zhào zài lǜshù shàng, huòzhě mòshēngrén hùxiāng wēixiào ràngzuò. Zhǐyào yòngxīn guānchá, zhèxiē xiǎoshì dōu néng ràng yī zhěng tiān chōngmǎn hǎo xīnqíng.",
        "sample_vi": "Trên đường đi làm mình hay thấy nắng chiếu tán cây xanh hoặc người lạ mỉm cười nhường ghế, những điều nhỏ bé ấy làm cả ngày vui vẻ."
    }),
    _u(8, "reading", "fill_blank", "HSK 4 Đọc Phần 1 · Chọn từ điền chỗ trống #1", {
        "sentence_zh": "换一个______看问题，你会发现事情其实没那么糟。",
        "sentence_py": "Huàn yī gè ______ kàn wèntí, nǐ huì fāxiàn shìqing qíshí méi nàme zāo.",
        "sentence_vi": "Đổi một ______ nhìn vấn đề, bạn sẽ thấy chuyện thật ra không tệ thế.",
        "options": [
            {"zh": "角度", "py": "jiǎodù", "hv": "GÓC ĐỘ"},
            {"zh": "速度", "py": "sùdù", "hv": "TỐC ĐỘ"},
            {"zh": "温度", "py": "wēndù", "hv": "NHIỆT ĐỘ"},
            {"zh": "长度", "py": "chángdù", "hv": "CHIỀU DÀI"}
        ],
        "correct_idx": 0,
        "explain_vi": "Cụm hay thi HSK 4: 换个角度看问题 = đổi góc nhìn vấn đề.",
        "explain_zh": "固定搭配：“换一个角度看问题”。",
    }),
    _u(8, "reading", "order_abc", "HSK 4 Đọc Phần 2 · Sắp xếp đoạn A–B–C #1", {
        "sentences": {
            "A": {"zh": "而乐观的人总能看到事情积极的一面，", "py": "Ér lèguān de rén zǒng néng kàndào shìqing jījí de yīmiàn,"},
            "B": {"zh": "因此他们更容易感受到生活的快乐。", "py": "Yīncǐ tāmen gèng róngyì gǎnshòu dào shēnghuó de kuàilè."},
            "C": {"zh": "面对同样的阴雨天，有人只会抱怨天气太差，", "py": "Miànduì tóngyàng de yīnyǔtiān, yǒurén zhǐ huì bàoyuàn tiānqì tài chà,"}
        },
        "correct_order": "CAB",
        "explain_vi": "C mở đối chiếu ('有人……') → A đối lập ('而乐观的人……') → B chốt '因此' ⇒ C–A–B!",
        "explain_zh": "C引出对比，A用“而”转折对比，B用“因此”总结，顺序 C-A-B。",
    }),
    _u(8, "reading", "passage_mcq", "HSK 4 Đọc Phần 3 · Đọc hiểu đoạn văn #1", {
        "passage_zh": "我们每天走在同一条上班的路上，往往因为脚步太快而忽略了周围的变化。其实，春天新发的嫩芽、秋天金黄的落叶，还有街头充满生活气息的老建筑，都在静静地等待着我们去欣赏。",
        "passage_py": "Wǒmen měitiān zǒu zài tóng yī tiáo shàngbān de lùshang, wǎngwǎng yīnwèi jiǎobù tài kuài ér hūlüè le zhōuwéi de biànhuà. Qíshí, chūntiān xīn fā de nènyá, qiūtiān jīnhuáng de luòyè, hái yǒu jiētóu chōngmǎn shēnghuó qìxī de lǎo jiànzhù, dōu zài jìngjìng de děngdài zhe wǒmen qù xīnshǎng.",
        "passage_vi": "Mỗi ngày đi trên cùng con đường đi làm, ta thường bước quá nhanh nên bỏ qua sự thay đổi xung quanh. Thật ra chồi non mùa xuân, lá vàng mùa thu và những ngôi nhà cổ đều đang lặng lẽ chờ ta thưởng thức.",
        "question_zh": "为什么我们经常忽略周围的风景？",
        "question_vi": "Vì sao chúng ta hay bỏ qua phong cảnh xung quanh?",
        "options": [
            "A. 平时脚步太快不够留心 (Bình thường bước quá vội không chú ý)",
            "B. 城市里没有任何老建筑 (Trong thành phố không có nhà cổ)",
            "C. 只有春天和秋天有风景 (Chỉ có mùa xuân và thu có cảnh đẹp)",
            "D. 上班的路太短了 (Đường đi làm quá ngắn)"
        ],
        "correct_idx": 0,
        "explain_vi": "Câu đầu nêu rõ: '往往因为脚步太快而忽略了周围的变化'.",
        "explain_zh": "首句指出原因：“往往因为脚步太快”。",
    }),
    _u(8, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #1 (连词成句)", {
        "prompt_vi": "Chỉ cần bạn chú ý quan sát thì sẽ phát hiện cái đẹp khắp nơi.",
        "rule_hint": "Khung điều kiện 只要……就……",
        "slots": [
            {"role": "ADV", "label": "Điều kiện", "expected_zh": "只要你仔细观察，", "py": "Zhǐyào nǐ zǐxì guānchá,"},
            {"role": "ADV", "label": "Kết quả", "expected_zh": "就会发现", "py": "jiù huì fāxiàn"},
            {"role": "O", "label": "Tân ngữ", "expected_zh": "到处都是美。", "py": "dàochù dōu shì měi."}
        ]
    }),
    _u(8, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #2 (连词成句)", {
        "prompt_vi": "Tôi rất có hứng thú với nghệ thuật kiến trúc cổ.",
        "rule_hint": "Chủ ngữ + 对 + Đối tượng + 很感兴趣.",
        "slots": [
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "我", "py": "Wǒ"},
            {"role": "ADV", "label": "Đối tượng", "expected_zh": "对传统建筑艺术", "py": "duì chuántǒng jiànzhù yìshù"},
            {"role": "V", "label": "Vị ngữ", "expected_zh": "很感兴趣。", "py": "hěn gǎn xìngqù."}
        ]
    }),
    _u(8, "writing", "make_sentence", "HSK 4 Viết Phần 2 · Đặt câu với từ trọng tâm #1 (看词造句)", {
        "keyword": "充满",
        "pinyin": "chōngmǎn",
        "han_viet": "SUNG MÃN",
        "meaning_vi": "tràn đầy, ngập tràn (động từ)",
        "context_vi": "Tình huống: Miêu tả căn phòng tràn ngập ánh nắng hoặc lòng tràn đầy tự tin.",
        "samples": [
            {"zh": "清晨的阳光让整个房间充满了温暖。", "py": "Qīngchén de yángguāng ràng zhěnggè fángjiān chōngmǎn le wēnnuǎn.", "vi": "Ánh nắng sớm mai làm cả căn phòng tràn ngập ấm áp."},
            {"zh": "他对未来的生活充满了信心。", "py": "Tā duì wèilái de shēnghuó chōngmǎn le xìnxīn.", "vi": "Anh ấy tràn đầy tự tin vào cuộc sống tương lai."}
        ]
    }),

    # =========================================================================
    # BÀI 9: 阳光总在风雨后 (Sau cơn mưa trời lại sáng)
    # =========================================================================
    _u(9, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #1", {
        "audio_zh": "没有人能随随便便成功，每一次失败都是一次宝贵的经历，只要不放弃就一定有收获。",
        "audio_py": "Méiyǒu rén néng suísuíbiànbiàn chénggōng, měi yī cì shībài dōu shì yī cì bǎoguì de jīnglì, zhǐyào bù fàngqì jiù yīdìng yǒu shōuhuò.",
        "audio_vi": "Không ai dễ dàng thành công, mỗi lần thất bại là trải nghiệm quý giá, chỉ cần không bỏ cuộc nhất định sẽ gặt hái.",
        "statement_zh": "★ 失败也能带给我们宝贵的收获。",
        "statement_vi": "Thất bại cũng có thể mang lại cho ta những trải nghiệm quý giá.",
        "is_true": True,
        "explain_vi": "Đúng! '每一次失败都是一次宝贵的经历'.",
        "explain_zh": "正确！录音认为每次失败都是宝贵的经历。",
    }),
    _u(9, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #2", {
        "audio_zh": "虽然第一次参加HSK四级考试没通过，但他总结了错题、坚持复习，第二次终于考了高分。",
        "audio_py": "Suīrán dì-yī cì cānjiā HSK sì jí kǎoshì méi tōngguò, dàn tā zǒngjié le cuòtí, jiānchí fùxí, dì-èr cì zhōngyú kǎo le gāofēn.",
        "audio_vi": "Tuy lần đầu thi HSK 4 chưa đỗ nhưng anh ấy tổng kết câu sai, kiên trì ôn tập, lần hai cuối cùng đạt điểm cao.",
        "statement_zh": "★ 他第二次参加考试通过了。",
        "statement_vi": "Lần thi thứ hai anh ấy đã đỗ.",
        "is_true": True,
        "explain_vi": "Đúng! '第二次终于考了高分' (lần hai cuối cùng thi đạt điểm cao).",
        "explain_zh": "正确！“第二次终于考了高分”。",
    }),
    _u(9, "listening", "dialogue_mcq", "HSK 4 Phần 2 · Hội thoại ngắn #1", {
        "turns": [
            {"speaker": "Nữ", "zh": "这次比赛又没拿到名次，我真想放弃了。", "py": "Zhè cì bǐsài yòu méi nádào míngcì, wǒ zhēn xiǎng fàngqì le.", "vi": "Cuộc thi này lại không có giải, mình thật sự muốn bỏ cuộc rồi."},
            {"speaker": "Nam", "zh": "别灰心呀，你已经比上次进步很多了，阳光总在风雨后，我们一起找出问题继续练吧！", "py": "Bié huīxīn ya, nǐ yǐjīng bǐ shàng cì jìnbù hěn duō le, yángguāng zǒng zài fēngyǔ hòu, wǒmen yīqǐ zhǎochū wèntí jìxù liàn ba!", "vi": "Đừng nản nhé, bạn tiến bộ hơn lần trước nhiều rồi, sau cơn mưa trời lại sáng, cùng tìm lỗi luyện tiếp nào!"}
        ],
        "question_zh": "男的正在做什么？",
        "question_vi": "Người nam đang làm gì?",
        "options": [
            "A. 鼓励朋友不要放弃 (Động viên bạn đừng bỏ cuộc)",
            "B. 批评朋友不够努力 (Phê bình bạn chưa cố gắng)",
            "C. 祝贺朋友赢得第一名 (Chúc mừng bạn giành giải nhất)",
            "D. 建议朋友换个比赛 (Khuyên bạn đổi cuộc thi khác)"
        ],
        "correct_idx": 0,
        "explain_vi": "Người nam an ủi '别灰心' và khích lệ tiếp tục cố gắng.",
        "explain_zh": "男的用“别灰心”、“阳光总在风雨后”鼓励朋友坚持。",
    }),
    _u(9, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #1", {
        "hanzi": "阳光总在风雨后，坚持下去就一定会看到彩虹。",
        "pinyin": "Yángguāng zǒng zài fēngyǔ hòu, jiānchí xiàqù jiù yīdìng huì kàndào cǎihóng.",
        "tone_numbers": "2,1,3,4,1,3,4,1,2,4,4,4,1,4,4,4,4,3,2",
        "natural_vi": "Sau cơn mưa trời lại sáng, kiên trì tiếp tục nhất định sẽ thấy cầu vồng.",
        "tip_vi": "Đọc mượt cụm 坚持下去 (jiānchí xiàqù)."
    }),
    _u(9, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #2", {
        "hanzi": "即使遇到再大的困难，我们也不能轻易放弃梦想。",
        "pinyin": "Jíshǐ yùdào zài dà de kùnnan, wǒmen yě bù néng qīngyì fàngqì mèngxiǎng.",
        "tone_numbers": "2,3,4,4,4,4,5,4,5,3,5,3,4,2,1,4,4,4,4,3",
        "natural_vi": "Cho dù gặp khó khăn lớn đến đâu, ta cũng không thể dễ dàng từ bỏ ước mơ.",
        "tip_vi": "Nhấn rõ cấu trúc 即使……也……"
    }),
    _u(9, "speaking", "qa", "HSKK Phần 3 · Trả lời câu hỏi mở #1", {
        "question_zh": "当你遇到失败或者很大困难的时候，你会怎样鼓励自己？",
        "question_py": "Dāng nǐ yùdào shībài huòzhě hěn dà kùnnan de shíhou, nǐ huì zěnyàng gǔlì zìjǐ?",
        "question_vi": "Khi gặp thất bại hoặc khó khăn lớn, bạn tự động viên mình thế nào?",
        "keywords": ["勇敢 (dũng cảm)", "宝贵经历 (trải nghiệm quý)", "坚持 (kiên trì)", "无论……都……", "自信 (tự tin)"],
        "sample_zh": "遇到失败时，我会先冷静下来分析原因，告诉自己这只是一次宝贵的经历。无论过程多辛苦，只要勇敢坚持，最后一定会有收获。",
        "sample_py": "Yùdào shībài shí, wǒ huì xiān lěngjìng xiàlái fēnxī yuányīn, gàosu zìjǐ zhè zhǐshì yī cì bǎoguì de jīnglì. Wúlùn guòchéng duō xīnkǔ, zhǐyào yǒnggǎn jiānchí, zuìhòu yīdìng huì yǒu shōuhuò.",
        "sample_vi": "Khi gặp thất bại tôi sẽ bình tĩnh phân tích nguyên nhân và coi đó là trải nghiệm quý báu, cứ dũng cảm kiên trì chắc chắn sẽ gặt hái."
    }),
    _u(9, "reading", "fill_blank", "HSK 4 Đọc Phần 1 · Chọn từ điền chỗ trống #1", {
        "sentence_zh": "______遇到再大的困难，我们也不能轻易放弃自己的梦想。",
        "sentence_py": "______ yùdào zài dà de kùnnan, wǒmen yě bù néng qīngyì fàngqì zìjǐ de mèngxiǎng.",
        "sentence_vi": "______ gặp khó khăn lớn đến đâu, chúng ta cũng không thể dễ dàng bỏ ước mơ.",
        "options": [
            {"zh": "即使", "py": "jíshǐ", "hv": "TỨC SỬ (CHO DÙ)"},
            {"zh": "因为", "py": "yīnwèi", "hv": "NHÂN VÌ"},
            {"zh": "所以", "py": "suǒyǐ", "hv": "SỞ DĨ"},
            {"zh": "于是", "py": "yúshì", "hv": "Ư THỊ"}
        ],
        "correct_idx": 0,
        "explain_vi": "Vế 2 có '也' + giả thiết '再大的困难' → dùng cặp 即使……也……!",
        "explain_zh": "固定搭配：“即使……也……”。",
    }),
    _u(9, "reading", "order_abc", "HSK 4 Đọc Phần 2 · Sắp xếp đoạn A–B–C #1", {
        "sentences": {
            "A": {"zh": "而是从失败中总结经验、重新出发。", "py": "Érshì cóng shībài zhōng zǒngjié jīngyàn, chóngxīn chūfā."},
            "B": {"zh": "这样的人，最终往往能迎来成功的阳光。", "py": "Zhèyàng de rén, zuìzhōng wǎngwǎng néng yínglái chénggōng de yángguāng."},
            "C": {"zh": "真正成熟的人遇到挫折时，不会一味抱怨，", "py": "Zhēnzhèng chéngshú de rén yùdào cuòzhé shí, bù huì yīwèi bàoyuàn,"}
        },
        "correct_order": "CAB",
        "explain_vi": "C có '不会……' → A đối lập ngay '而是……' → B chốt '这样的人' ⇒ C–A–B!",
        "explain_zh": "C“不会”与A“而是”呼应，B用“这样的人”收尾，顺序 C-A-B。",
    }),
    _u(9, "reading", "passage_mcq", "HSK 4 Đọc Phần 3 · Đọc hiểu đoạn văn #1", {
        "passage_zh": "在生活中，我们难免会遇到失败。有些人失败以后就会放弃，觉得自己不够聪明；而真正成功的人，往往会把失败当成一次宝贵的经验，认真总结原因，然后继续努力。",
        "passage_py": "Zài shēnghuó zhōng, wǒmen nánmiǎn huì yùdào shībài. Yǒuxiē rén shībài yǐhòu jiù huì fàngqì, juéde zìjǐ bùgòu cōngmíng; ér zhēnzhèng chénggōng de rén, wǎngwǎng huì bǎ shībài dàngchéng yī cì bǎoguì de jīngyàn, rènzhēn zǒngjié yuányīn, ránhòu jìxù nǔlì.",
        "passage_vi": "Trong cuộc sống ta khó tránh khỏi thất bại. Có người thất bại liền bỏ cuộc; còn người thật sự thành công thường coi thất bại là kinh nghiệm quý báu, tổng kết nguyên nhân rồi tiếp tục nỗ lực.",
        "question_zh": "根据这段话，真正成功的人会怎么看待失败？",
        "question_vi": "Theo đoạn văn, người thật sự thành công nhìn nhận thất bại ra sao?",
        "options": [
            "A. 把失败当成宝贵的经验 (Coi thất bại là kinh nghiệm quý báu)",
            "B. 马上放弃原来的目标 (Lập tức từ bỏ mục tiêu ban đầu)",
            "C. 觉得自己不够聪明 (Nghĩ rằng mình không đủ thông minh)",
            "D. 从来不会遇到失败 (Chưa bao giờ gặp thất bại)"
        ],
        "correct_idx": 0,
        "explain_vi": "Rõ trong vế sau '而': '把失败当成一次宝贵的经验'.",
        "explain_zh": "文中指出他们“会把失败当成一次宝贵的经验”。",
    }),
    _u(9, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #1 (连词成句)", {
        "prompt_vi": "Bất kể khó khăn lớn đến đâu, anh ấy đều dũng cảm đối mặt.",
        "rule_hint": "Cặp 无论……都……",
        "slots": [
            {"role": "ADV", "label": "Bất kể", "expected_zh": "无论困难多大，", "py": "Wúlùn kùnnan duō dà,"},
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "他都", "py": "tā dōu"},
            {"role": "V", "label": "Hành động", "expected_zh": "勇敢面对。", "py": "yǒnggǎn miànduì."}
        ]
    }),
    _u(9, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #2 (连词成句)", {
        "prompt_vi": "Chỉ cần có kiên nhẫn, vấn đề này nhất định giải quyết được.",
        "rule_hint": "Cặp 只要……就……",
        "slots": [
            {"role": "ADV", "label": "Điều kiện", "expected_zh": "只要有耐心，", "py": "Zhǐyào yǒu nàixīn,"},
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "这个问题", "py": "zhè gè wèntí"},
            {"role": "V", "label": "Kết quả", "expected_zh": "就一定能解决。", "py": "jiù yīdìng néng jiějué."}
        ]
    }),
    _u(9, "writing", "make_sentence", "HSK 4 Viết Phần 2 · Đặt câu với từ trọng tâm #1 (看词造句)", {
        "keyword": "坚持",
        "pinyin": "jiānchí",
        "han_viet": "KIÊN TRÌ",
        "meaning_vi": "kiên trì, giữ vững (động từ)",
        "context_vi": "Tình huống: Nói về việc kiên trì học HSK 4 hoặc theo đuổi ước mơ.",
        "samples": [
            {"zh": "他每天坚持背二十个生词，进步特别快。", "py": "Tā měitiān jiānchí bèi èrshí gè shēngcí, jìnbù tèbié kuài.", "vi": "Anh ấy mỗi ngày kiên trì thuộc 20 từ mới, tiến bộ cực nhanh."},
            {"zh": "只要坚持下去，你一定会通过HSK四级。", "py": "Zhǐyào jiānchí xiàqù, nǐ yīdìng huì tōngguò HSK sì jí.", "vi": "Chỉ cần kiên trì tiếp tục, bạn nhất định sẽ đỗ HSK 4."}
        ]
    }),

    # =========================================================================
    # BÀI 10: 幸福的标准 (Tiêu chuẩn của hạnh phúc)
    # =========================================================================
    _u(10, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #1", {
        "audio_zh": "其实幸福并没有统一的标准，身体健康、家人平安、每天过得开心，就已经很幸福了。",
        "audio_py": "Qíshí xìngfú bìng méiyǒu tǒngyī de biāozhǔn, shēntǐ jiànkāng, jiārén píng'ān, měitiān guò de kāixīn, jiù yǐjīng hěn xìngfú le.",
        "audio_vi": "Thật ra hạnh phúc không có tiêu chuẩn cố định, cơ thể khỏe mạnh, gia đình bình an, mỗi ngày vui vẻ đã là rất hạnh phúc.",
        "statement_zh": "★ 每个人的幸福标准都是一样的。",
        "statement_vi": "Tiêu chuẩn hạnh phúc của mọi người đều giống hệt nhau.",
        "is_true": False,
        "explain_vi": "Sai! Câu đầu khẳng định '并没有统一的标准' (không có tiêu chuẩn thống nhất).",
        "explain_zh": "错误！录音明确说“幸福并没有统一的标准”。",
    }),
    _u(10, "listening", "tf", "HSK 4 Phần 1 · Đúng hay Sai #2", {
        "audio_zh": "人如果总是拿自己跟别人比较，就很难感到满足；学会珍惜现在拥有的，内心才会轻松愉快。",
        "audio_py": "Rén rúguǒ zǒngshì ná zìjǐ gēn biérén bǐjiào, jiù hěn nán gǎndào mǎnzú; xuéhuì zhēnxī xiànzài yōngyǒu de, nèixīn cái huì qīngsōng yúkuài.",
        "audio_vi": "Nếu cứ so sánh mình với người khác thì khó thấy hài lòng; học cách trân trọng hiện tại thì trong lòng mới nhẹ nhõm vui vẻ.",
        "statement_zh": "★ 懂得珍惜眼前的一切能让人更快乐。",
        "statement_vi": "Biết trân trọng những gì trước mắt giúp con người vui vẻ hơn.",
        "is_true": True,
        "explain_vi": "Đúng! '学会珍惜现在拥有的，内心才会轻松愉快'.",
        "explain_zh": "正确！学会珍惜现在拥有的，内心才会轻松愉快。",
    }),
    _u(10, "listening", "dialogue_mcq", "HSK 4 Phần 2 · Hội thoại ngắn #1", {
        "turns": [
            {"speaker": "Nam", "zh": "你每天下班回家都自己做饭，不觉得累吗？", "py": "Nǐ měitiān xiàbān huíjiā dōu zìjǐ zuòfàn, bù juéde lèi ma?", "vi": "Mỗi ngày tan làm về bạn đều tự nấu ăn, không thấy mệt sao?"},
            {"speaker": "Nữ", "zh": "一点儿也不累，一家人围在桌边吃热乎乎的饭菜、聊聊天，对我来说就是最大的幸福。", "py": "Yīdiǎnr yě bú lèi, yījiārén wéi zài zhuōbiān chī rèhūhū de fàncài, liáoliaotiān, duì wǒ lái shuō jiùshì zuì dà de xìngfú.", "vi": "Chẳng mệt chút nào, cả nhà quây quần ăn cơm nóng trò chuyện, với mình đó là hạnh phúc lớn nhất."}
        ],
        "question_zh": "对女的来说，什么是最大的幸福？",
        "question_vi": "Với người nữ, điều gì là hạnh phúc lớn nhất?",
        "options": [
            "A. 和家人一起吃饭聊天 (Ăn cơm và trò chuyện cùng gia đình)",
            "B. 每天去高档餐厅吃晚饭 (Mỗi ngày đi ăn nhà hàng sang trọng)",
            "C. 赚到很多财富 (Kiếm được thật nhiều tài sản)",
            "D. 周末一个人去旅行 (Cuối tuần đi du lịch một mình)"
        ],
        "correct_idx": 0,
        "explain_vi": "Người nữ nói '一家人围在桌边吃热乎乎的饭菜、聊聊天'.",
        "explain_zh": "女的说一家人一起吃饭聊天就是最大的幸福。",
    }),
    _u(10, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #1", {
        "hanzi": "学会珍惜身边的温暖，幸福其实就在眼前。",
        "pinyin": "Xuéhuì zhēnxī shēnbiān de wēnnuǎn, xìngfú qíshí jiù zài yǎnqián.",
        "tone_numbers": "2,4,1,1,1,1,5,1,3,4,2,2,2,4,4,3,2",
        "natural_vi": "Học cách trân trọng sự ấm áp bên cạnh, hạnh phúc thật ra ở ngay trước mắt.",
        "tip_vi": "Đọc êm dịu và rõ thanh 3 ở 温暖 (wēnnuǎn) và 眼前 (yǎnqián)."
    }),
    _u(10, "speaking", "repeat", "HSKK Phần 1 · Nghe & Nhắc lại #2", {
        "hanzi": "幸福不一定意味着拥有很多财富，更重要的是内心的满足。",
        "pinyin": "Xìngfú bù yīdìng yìwèi zhe yōngyǒu hěn duō cáifù, gèng zhòngyào de shì nèixīn de mǎnzú.",
        "tone_numbers": "4,2,4,1,4,4,4,5,1,3,3,1,2,4,4,4,4,5,4,4,1,5,3,2",
        "natural_vi": "Hạnh phúc không nhất thiết là sở hữu nhiều tài sản, quan trọng hơn là sự đủ đầy trong tâm.",
        "tip_vi": "Ngắt hơi sau 财富 để giữ hơi đều."
    }),
    _u(10, "speaking", "qa", "HSKK Phần 3 · Trả lời câu hỏi mở #1", {
        "question_zh": "对你来说，什么样的生活才算是幸福的？",
        "question_py": "Duì nǐ lái shuō, shénme yàng de shēnghuó cái suànshì xìngfú de?",
        "question_vi": "Với bạn, cuộc sống như thế nào mới được coi là hạnh phúc?",
        "keywords": ["标准 (tiêu chuẩn)", "珍惜 (trân trọng)", "满足 (hài lòng)", "健康 (khỏe mạnh)", "温暖 (ấm áp)"],
        "sample_zh": "对我来说，幸福的标准其实很简单：第一，家人和自己都身体健康；第二，有一份自己喜欢的工作；第三，懂得感恩和珍惜身边的温暖。",
        "sample_py": "Duì wǒ lái shuō, xìngfú de biāozhǔn qíshí hěn jiǎndān: dì-yī, jiārén hé zìjǐ dōu shēntǐ jiànkāng; dì-èr, yǒu yī fèn zìjǐ xǐhuan de gōngzuò; dì-sān, dǒngde gǎn'ēn hé zhēnxī shēnbiān de wēnnuǎn.",
        "sample_vi": "Với mình tiêu chuẩn hạnh phúc rất đơn giản: gia đình khỏe mạnh, có công việc yêu thích và biết trân trọng sự ấm áp quanh mình."
    }),
    _u(10, "reading", "fill_blank", "HSK 4 Đọc Phần 1 · Chọn từ điền chỗ trống #1", {
        "sentence_zh": "懂得______现在拥有的一切，人就会感到更加快乐。",
        "sentence_py": "Dǒngde ______ xiànzài yōngyǒu de yīqiè, rén jiù huì gǎndào gèngjiā kuàilè.",
        "sentence_vi": "Biết ______ tất cả những gì đang có hiện tại, con người sẽ thấy vui vẻ hơn.",
        "options": [
            {"zh": "珍惜", "py": "zhēnxī", "hv": "TRÂN TÍCH"},
            {"zh": "浪费", "py": "làngfèi", "hv": "LÃNG PHÍ"},
            {"zh": "怀疑", "py": "huáiyí", "hv": "HOÀI NGHI"},
            {"zh": "取消", "py": "qǔxiāo", "hv": "HỦY BỎ"}
        ],
        "correct_idx": 0,
        "explain_vi": "Cụm hay dùng ở Bài 10: 珍惜拥有的一切 = trân trọng mọi điều đang có.",
        "explain_zh": "固定搭配：“珍惜现在拥有的一切”。",
    }),
    _u(10, "reading", "order_abc", "HSK 4 Đọc Phần 2 · Sắp xếp đoạn A–B–C #1", {
        "sentences": {
            "A": {"zh": "但实际上，真正决定幸福感的往往是我们的心态。", "py": "Dàn shíjì shàng, zhēnzhèng juédìng xìngfúgǎn de wǎngwǎng shì wǒmen de xīntài."},
            "B": {"zh": "很多人以为只要赚到足够多的钱就会幸福，", "py": "Hěn duō rén yǐwéi zhǐyào zhuàndào zúgòu duō de qián jiù huì xìngfú,"},
            "C": {"zh": "心里常怀感谢和满足，生活自然就充满温暖。", "py": "Xīnlǐ cháng huái gǎnxiè hé mǎnzú, shēnghuó zìrán jiù chōngmǎn wēnnuǎn."}
        },
        "correct_order": "BAC",
        "explain_vi": "B nêu suy nghĩ phổ biến ('很多人以为') → A phản bác nhẹ ('但实际上') → C chốt ý ⇒ B–A–C!",
        "explain_zh": "B提出常见看法，A用“但实际上”转折，C具体展开，顺序 B-A-C。",
    }),
    _u(10, "reading", "passage_mcq", "HSK 4 Đọc Phần 3 · Đọc hiểu đoạn văn #1", {
        "passage_zh": "每个人对幸福的定义都不相同。在孩子眼里，幸福可能是一块甜美的蛋糕；在忙碌的上班族眼里，幸福也许是周末睡到自然醒。既然幸福的标准掌握在自己手里，我们就不必总是羡慕别人，用心过好自己的日子就够了。",
        "passage_py": "Měi gè rén duì xìngfú de dìngyì dōu bù xiāngtóng. Zài háizi yǎnlǐ, xìngfú kěnéng shì yī kuài tiánměi de dàngāo; zài mánglù de shàngbānzú yǎnlǐ, xìngfú yěxǔ shì zhōumò shuì dào zìrán xǐng. Jìrán xìngfú de biāozhǔn zhǎngwò zài zìjǐ shǒulǐ, wǒmen jiù búbì zǒngshì xiànmù biérén, yòngxīn guò hǎo zìjǐ de rìzi jiù gòu le.",
        "passage_vi": "Định nghĩa hạnh phúc của mỗi người đều khác nhau. Với trẻ con có thể là miếng bánh ngọt, với người đi làm có thể là ngủ nướng cuối tuần. Đã tự nắm tiêu chuẩn hạnh phúc trong tay, ta không cần luôn ghen tị với người khác.",
        "question_zh": "这段话想告诉我们什么道理？",
        "question_vi": "Đoạn văn muốn nhắn gửi bài học gì?",
        "options": [
            "A. 不必羡慕别人，过好自己的生活 (Không cần ghen tị người khác, sống tốt cuộc đời mình)",
            "B. 只有孩子才容易感到幸福 (Chỉ trẻ con mới dễ cảm thấy hạnh phúc)",
            "C. 上班族周末从来不睡觉 (Người đi làm cuối tuần không ngủ)",
            "D. 幸福必须要有统一的定义 (Hạnh phúc phải có định nghĩa thống nhất)"
        ],
        "correct_idx": 0,
        "explain_vi": "Câu cuối kết luận thẳng: '不必总是羡慕别人，用心过好自己的日子就够了'.",
        "explain_zh": "最后一句直接点题：不必总是羡慕别人，用心过好自己的日子。",
    }),
    _u(10, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #1 (连词成句)", {
        "prompt_vi": "Tiêu chuẩn hạnh phúc của mỗi người đều không giống nhau.",
        "rule_hint": "Định ngữ + 的 + Danh từ làm chủ ngữ.",
        "slots": [
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "每个人的", "py": "Měi gè rén de"},
            {"role": "O", "label": "Danh từ chính", "expected_zh": "幸福标准", "py": "xìngfú biāozhǔn"},
            {"role": "V", "label": "Vị ngữ", "expected_zh": "都不一样。", "py": "dōu bù yīyàng."}
        ]
    }),
    _u(10, "writing", "unscramble", "HSK 4 Viết Phần 1 · Sắp xếp thành câu #2 (连词成句)", {
        "prompt_vi": "Mọi người nên tôn trọng và thấu hiểu lẫn nhau.",
        "rule_hint": "Chủ ngữ + 应该互相 + Động từ.",
        "slots": [
            {"role": "S", "label": "Chủ ngữ", "expected_zh": "人与人之间", "py": "Rén yǔ rén zhījiān"},
            {"role": "ADV", "label": "Phó từ", "expected_zh": "应该互相", "py": "yīnggāi hùxiāng"},
            {"role": "V", "label": "Động từ", "expected_zh": "尊重和理解。", "py": "zūnzhòng hé lǐjiě."}
        ]
    }),
    _u(10, "writing", "make_sentence", "HSK 4 Viết Phần 2 · Đặt câu với từ trọng tâm #1 (看词造句)", {
        "keyword": "珍惜",
        "pinyin": "zhēnxī",
        "han_viet": "TRÂN TÍCH",
        "meaning_vi": "trân trọng, nâng niu (động từ)",
        "context_vi": "Tình huống: Nhắn nhủ trân trọng thời gian, sức khỏe hoặc người thân.",
        "samples": [
            {"zh": "时间过得太快了，我们要好好珍惜每一天。", "py": "Shíjiān guò de tài kuài le, wǒmen yào hǎohǎo zhēnxī měi yī tiān.", "vi": "Thời gian trôi nhanh quá, chúng ta phải trân trọng mỗi ngày."},
            {"zh": "请珍惜身边一直默默支持你的家人和朋友。", "py": "Qǐng zhēnxī shēnbiān yīzhí mòmò zhīchí nǐ de jiārén hé péngyou.", "vi": "Hãy trân trọng gia đình và bạn bè luôn âm thầm ủng hộ bạn."}
        ]
    }),
]
