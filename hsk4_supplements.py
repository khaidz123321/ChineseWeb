"""
Complete Textbook Supplements for 《HSK标准教程 4上》 (Giáo trình chuẩn HSK 4 · Tập 1, Units 1–10):
1. Missing 3rd dialogue per chapter (课文二 for Units 1–3, 5–10; 课文三 for Unit 4) -> 5 full 课文 (3 dialogues + 2 passages) in ALL 10 chapters (50 total)!
2. Textbook Comprehension Questions (根据课文内容回答问题) attached directly to every 课文.
3. Warm-up (热身), Fixed Collocations (扩展 · 词语搭配), and Chinese Culture Notes (文化) for ALL 10 chapters.
"""

MISSING_DIALOGUES = {
    1: (1, {
        "id": "u1_d_k2",
        "title_zh": "课文二 · 王静跟李老师聊她要结婚的事情",
        "title_vi": "Bài khóa 2 · Vương Tĩnh kể với thầy Lý chuyện cô sắp kết hôn",
        "setting_zh": "王静跟李老师聊她要结婚的事情。",
        "setting_vi": "Vương Tĩnh trò chuyện với thầy Lý về việc cô sắp kết hôn.",
        "grammar_tags": ["从来", "最好", "共同"],
        "turns": [
            {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "李老师，我下个月五号就要结婚了。", "py": "Lǐ lǎoshī, wǒ xià gè yuè wǔ hào jiù yào jiéhūn le.", "vi": "Thầy Lý ơi, mùng 5 tháng sau là em kết hôn rồi ạ."},
            {"speaker": "Thầy Lý", "speaker_zh": "李老师", "zh": "你是在开玩笑吧？你们不是才认识一个月？", "py": "Nǐ shì zài kāi wánxiào ba? Nǐmen búshì cái rènshi yī gè yuè?", "vi": "Em đang đùa đấy à? Chẳng phải hai đứa mới quen nhau có một tháng sao?"},
            {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "虽然我们认识的时间不长，但我从来没这么快乐过。", "py": "Suīrán wǒmen rènshi de shíjiān bù cháng, dàn wǒ cónglái méi zhème kuàilè guò.", "vi": "Tuy thời gian tụi em quen nhau chưa lâu nhưng em chưa bao giờ vui đến thế ạ."},
            {"speaker": "Thầy Lý", "speaker_zh": "李老师", "zh": "两个人在一起，最好能有共同的兴趣和爱好。", "py": "Liǎng gè rén zài yīqǐ, zuìhǎo néng yǒu gòngtóng de xìngqù hé àihào.", "vi": "Hai người ở bên nhau tốt nhất là có sở thích và đam mê chung."},
            {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "我们有很多共同的爱好，经常一起打球、唱歌、做菜。", "py": "Wǒmen yǒu hěn duō gòngtóng de àihào, jīngcháng yīqǐ dǎqiú, chànggē, zuòcài.", "vi": "Tụi em có rất nhiều sở thích chung, thường xuyên cùng nhau chơi bóng, hát hò, nấu ăn ạ."},
            {"speaker": "Thầy Lý", "speaker_zh": "李老师", "zh": "看来你真的找到适合你的人了。祝你们幸福！", "py": "Kànlái nǐ zhēn de zhǎodào shìhé nǐ de rén le. Zhù nǐmen xìngfú!", "vi": "Xem ra em thực sự tìm đúng người hợp với mình rồi. Chúc hai đứa hạnh phúc!"}
        ]
    }),
    2: (1, {
        "id": "u2_d_k2",
        "title_zh": "课文二 · 小李跟小林聊同学聚会的事情",
        "title_vi": "Bài khóa 2 · Tiểu Lý và Tiểu Lâm nói chuyện về buổi họp lớp",
        "setting_zh": "小李跟小林聊同学聚会的事情。",
        "setting_vi": "Tiểu Lý và Tiểu Lâm trò chuyện về buổi họp lớp Chủ nhật.",
        "grammar_tags": ["差不多", "专门", "麻烦"],
        "turns": [
            {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "星期天同学聚会，你能来吗？", "py": "Xīngqītiān tóngxué jùhuì, nǐ néng lái ma?", "vi": "Chủ nhật này họp lớp, cậu đến được không?"},
            {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "能来。班里同学你联系得怎么样了？来多少人？", "py": "Néng lái. Bān lǐ tóngxué nǐ liánxì de zěnmeyàng le? Lái duōshao rén?", "vi": "Đến được chứ. Các bạn trong lớp cậu liên hệ thế nào rồi? Bao nhiêu người tới?"},
            {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "差不多一半儿吧，张远还专门从国外飞回来呢。", "py": "Chàbuduō yībànr ba, Zhāng Yuǎn hái zhuānmén cóng guówài fēi huílái ne.", "vi": "Khoảng một nửa đấy, Trương Viễn còn bay riêng từ nước ngoài về cơ."},
            {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "是吗？毕业都快十年了，真想大家啊！对了，今天早上，我在地铁站遇到了王静，她毕业后就去上海工作了，她这次是来旅游的。", "py": "Shì ma? Bìyè dōu kuài shí nián le, zhēn xiǎng dàjiā a! Duìle, jīntiān zǎoshang, wǒ zài dìtiězhàn yùdào le Wáng Jìng, tā bìyè hòu jiù qù Shànghǎi gōngzuò le, tā zhè cì shì lái lǚyóu de.", "vi": "Thế à? Tốt nghiệp gần 10 năm rồi, nhớ mọi người quá! À đúng rồi, sáng nay mình gặp Vương Tĩnh ở ga tàu điện ngầm, ra trường xong cậu ấy vào Thượng Hải làm, lần này ra đây du lịch."},
            {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "那太好了！麻烦你跟她联系一下，请她一起来参加同学聚会。聚会就在学校门口那个饭店，六点半。别迟到啊！", "py": "Nà tài hǎo le! Máfan nǐ gēn tā liánxì yīxià, qǐng tā yīqǐ lái cānjiā tóngxué jùhuì. Jùhuì jiù zài xuéxiào ménkǒu nàge fàndiàn, liù diǎn bàn. Bié chídào a!", "vi": "Thế thì tuyệt quá! Phiền cậu liên hệ mời cậu ấy đi họp lớp cùng luôn nhé. Họp lớp ở nhà hàng ngay cổng trường, 6 giờ rưỡi. Đừng đến muộn đấy!"},
            {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "放心吧。星期天六点半见。", "py": "Fàngxīn ba. Xīngqītiān liù diǎn bàn jiàn.", "vi": "Yên tâm đi. 6 giờ rưỡi Chủ nhật gặp nhé."}
        ]
    }),
    3: (1, {
        "id": "u3_d_k2",
        "title_zh": "课文二 · 马经理和小林聊招聘的事情",
        "title_vi": "Bài khóa 2 · Giám đốc Mã và Tiểu Lâm nói chuyện về việc tuyển dụng",
        "setting_zh": "马经理和小林聊招聘的事情。",
        "setting_vi": "Giám đốc Mã trao đổi với Tiểu Lâm về đợt tuyển dụng.",
        "grammar_tags": ["本来", "应聘", "符合"],
        "turns": [
            {"speaker": "Giám đốc Mã", "speaker_zh": "马经理", "zh": "小林，这次招聘不是小李负责吗？", "py": "Xiǎo Lín, zhè cì zhāopìn búshì Xiǎo Lǐ fùzé ma?", "vi": "Tiểu Lâm, đợt tuyển dụng này chẳng phải Tiểu Lý phụ trách sao?"},
            {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "本来是小李负责的，但是他突然生病住院了，所以就交给我来做了。", "py": "Běnlái shì Xiǎo Lǐ fùzé de, dànshì tā tūrán shēngbìng zhùyuàn le, suǒyǐ jiù jiāogěi wǒ lái zuò le.", "vi": "Vốn dĩ là Tiểu Lý phụ trách, nhưng anh ấy đột nhiên ốm nhập viện nên bàn giao lại cho em làm ạ."},
            {"speaker": "Giám đốc Mã", "speaker_zh": "马经理", "zh": "哦，这次应聘的人多吗？", "py": "Ó, zhè cì yìngpìn de rén duō ma?", "vi": "Ồ, đợt này người ứng tuyển có đông không?"},
            {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "经理，这次来应聘的一共有15人。经过笔试和面试，有两个不错，这是他们的材料，你看看。", "py": "Jīnglǐ, zhè cì lái yìngpìn de yīgòng yǒu shíwǔ rén. Jīngguò bǐshì hé miànshì, yǒu liǎng gè búcuò, zhè shì tāmen de cáiliào, nǐ kànkan.", "vi": "Thưa giám đốc, đợt này tổng cộng có 15 người ứng tuyển. Qua thi viết và phỏng vấn có 2 người khá ổn, đây là hồ sơ của họ, anh xem qua ạ."},
            {"speaker": "Giám đốc Mã", "speaker_zh": "马经理", "zh": "这两个人的能力都比较符合我们的要求。你通知他们下周一上午九点来我办公室吧。", "py": "Zhè liǎng gè rén de nénglì dōu bǐjiào fúhé wǒmen de yāoqiú. Nǐ tōngzhī tāmen xià zhōuyī shàngwǔ jiǔ diǎn lái wǒ bàngōngshì ba.", "vi": "Năng lực cả hai người này đều khá đáp ứng yêu cầu của mình. Em báo họ 9 giờ sáng thứ Hai tuần sau tới văn phòng anh nhé."},
            {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "好的，那我马上跟他们联系。", "py": "Hǎo de, nà wǒ mǎshàng gēn tāmen liánxì.", "vi": "Vâng ạ, em sẽ liên hệ với họ ngay."}
        ]
    }),
    4: (2, {
        "id": "u4_d_k3",
        "title_zh": "课文三 · 王经理和马经理在说工作",
        "title_vi": "Bài khóa 3 · Giám đốc Vương và Giám đốc Mã nói chuyện về công việc",
        "setting_zh": "王经理和马经理在说工作。",
        "setting_vi": "Giám đốc Vương chúc mừng Giám đốc Mã chốt thành công hợp đồng làm ăn.",
        "grammar_tags": ["原来", "并", "积累"],
        "turns": [
            {"speaker": "Giám đốc Vương", "speaker_zh": "王经理", "zh": "什么事让你这么高兴啊？", "py": "Shénme shì ràng nǐ zhème gāoxìng a?", "vi": "Chuyện gì mà làm anh vui thế?"},
            {"speaker": "Giám đốc Mã", "speaker_zh": "马经理", "zh": "我们和上次那个公司的生意终于谈成了。", "py": "Wǒmen hé shàng cì nàge gōngsī de shēngyi zhōngyú tánchéng le.", "vi": "Vụ làm ăn với công ty lần trước tụi tôi cuối cùng đã đàm phán xong rồi."},
            {"speaker": "Giám đốc Vương", "speaker_zh": "王经理", "zh": "太好了！你工作那么努力，公司会越来越好的。", "py": "Tài hǎo le! Nǐ gōngzuò nàme nǔlì, gōngsī huì yuèláiyuè hǎo de.", "vi": "Tuyệt quá! Anh làm việc chăm chỉ thế, công ty sẽ ngày càng phát triển."},
            {"speaker": "Giám đốc Mã", "speaker_zh": "马经理", "zh": "我原来以为做生意很简单，后来才发现其实并不容易，现在赚钱越来越难了。", "py": "Wǒ yuánlái yǐwéi zuò shēngyi hěn jiǎndān, hòulái cái fāxiàn qíshí bìng bù róngyì, xiànzài zhuànqián yuèláiyuè nán le.", "vi": "Trước kia tôi cứ tưởng làm ăn đơn giản lắm, sau mới thấy thực ra chẳng dễ chút nào, giờ kiếm tiền ngày càng khó."},
            {"speaker": "Giám đốc Vương", "speaker_zh": "王经理", "zh": "慢慢来，万事开头难，重要的是要多积累经验。", "py": "Mànmàn lái, wànshì kāitóu nán, zhòngyào de shì yào duō jīlěi jīngyàn.", "vi": "Cứ từ từ, vạn sự khởi đầu nan, quan trọng là tích lũy thêm nhiều kinh nghiệm."},
            {"speaker": "Giám đốc Mã", "speaker_zh": "马经理", "zh": "我相信经过我们大家的努力，公司的生意会越做越大，一切都会好的。", "py": "Wǒ xiāngxìn jīngguò wǒmen dàjiā de nǔlì, gōngsī de shēngyi huì yuè zuò yuè dà, yīqiè dōu huì hǎo de.", "vi": "Tôi tin qua nỗ lực của mọi người, việc làm ăn sẽ ngày càng lớn mạnh, mọi thứ rồi sẽ ổn."}
        ]
    }),
    5: (1, {
        "id": "u5_d_k2",
        "title_zh": "课文二 · 王静和李进在商场买东西",
        "title_vi": "Bài khóa 2 · Vương Tĩnh và Lý Tiến mua đồ ở trung tâm thương mại",
        "setting_zh": "王静和李进在商场买东西。",
        "setting_vi": "Vương Tĩnh và Lý Tiến bàn chuyện mua thêm tủ lạnh mới.",
        "grammar_tags": ["顺便", "再说", "光"],
        "turns": [
            {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "咱家的冰箱太旧了，商场正好打折，我们顺便也买一台吧。", "py": "Zán jiā de bīngxiāng tài jiù le, shāngchǎng zhènghǎo dǎzhé, wǒmen shùnbiàn yě mǎi yī tái ba.", "vi": "Tủ lạnh nhà mình cũ quá rồi, trung tâm đúng dịp giảm giá, tụi mình tiện mua luôn một chiếc nhé."},
            {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "今天买的东西太多了。再说，这个月家里已经花了五千多了。", "py": "Jīntiān mǎi de dōngxi tài duō le. Zàishuō, zhège yuè jiā lǐ yǐjīng huā le wǔqiān duō le.", "vi": "Hôm nay mua nhiều đồ quá rồi. Hơn nữa tháng này nhà mình đã tiêu hơn 5.000 tệ rồi đấy."},
            {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "这么多？你不会是记错了吧？", "py": "Zhème duō? Nǐ búhuì shì jìcuò le ba?", "vi": "Nhiều thế à? Anh không nhớ nhầm đấy chứ?"},
            {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "没错。上个星期光买沙发就花了两千多。", "py": "Méi cuò. Shàng gè xīngqī guāng mǎi shāfā jiù huā le liǎngqiān duō.", "vi": "Không nhầm đâu. Tuần trước riêng mua sofa đã tốn hơn 2.000 rồi."},
            {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "但是咱家的冰箱实在太旧了，制冷效果也不太好了，还是买个新的吧。", "py": "Dànshì zán jiā de bīngxiāng shízài tài jiù le, zhìlěng xiàoguǒ yě bù tài hǎo le, háishi mǎi gè xīn de ba.", "vi": "Nhưng tủ lạnh nhà mình thật sự cũ quá, hiệu quả làm lạnh cũng kém rồi, vẫn nên mua chiếc mới đi anh."},
            {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "那好吧，我带的现金不够，用你的信用卡吧。", "py": "Nà hǎo ba, wǒ dài de xiànjīn búgòu, yòng nǐ de xìnyòngkǎ ba.", "vi": "Thôi được vậy, anh mang không đủ tiền mặt, dùng thẻ tín dụng của em nhé."}
        ]
    }),
    6: (1, {
        "id": "u6_d_k2",
        "title_zh": "课文二 · 王静在商店买西红柿",
        "title_vi": "Bài khóa 2 · Vương Tĩnh mua cà chua ở cửa hàng",
        "setting_zh": "王静在商店买西红柿。",
        "setting_vi": "Vương Tĩnh thắc mắc vì sao cà chua sạch đắt gấp đôi hôm qua.",
        "grammar_tags": ["竟然", "倍", "百分之百"],
        "turns": [
            {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "西红柿新鲜吗？怎么卖？", "py": "Xīhóngshì xīnxiān ma? Zěnme mài?", "vi": "Cà chua có tươi không? Bán thế nào ạ?"},
            {"speaker": "Nhân viên", "speaker_zh": "售货员", "zh": "七块钱一斤，您放心，保证百分之百新鲜。", "py": "Qī kuài qián yī jīn, nín fàngxīn, bǎozhèng bǎifēnzhībǎi xīnxiān.", "vi": "7 tệ một cân (500g), chị yên tâm, đảm bảo 100% tươi ngon ạ."},
            {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "怎么这么贵啊！我记得昨天还三块五一斤呢，今天价格竟然是昨天的两倍。", "py": "Zěnme zhème guì a! Wǒ jìde zuótiān hái sān kuài wǔ yī jīn ne, jīntiān jiàgé jìngrán shì zuótiān de liǎng bèi.", "vi": "Sao đắt thế! Tôi nhớ hôm qua còn 3 tệ rưỡi một cân, hôm nay giá thế mà gấp đôi hôm qua."},
            {"speaker": "Nhân viên", "speaker_zh": "售货员", "zh": "您问的那是普通的，这是“绿色”的。一分钱一分货，这种新鲜西红柿，每天吃一两个，对皮肤好，有好处。", "py": "Nín wèn de nà shì pǔtōng de, zhè shì “lǜsè” de. Yī fēn qián yī fēn huò, zhè zhǒng xīnxiān xīhóngshì, měitiān chī yī liǎng gè, duì pífū hǎo, yǒu hǎochu.", "vi": "Cái chị hỏi là loại thường, còn đây là rau sạch “hữu cơ”. Tiền nào của nấy, ăn 1–2 quả mỗi ngày rất tốt cho da và sức khỏe ạ."},
            {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "那好吧，那我先买一些尝尝。", "py": "Nà hǎo ba, nà wǒ xiān mǎi yīxiē chángchang.", "vi": "Thôi được, vậy tôi mua ít ăn thử trước."},
            {"speaker": "Nhân viên", "speaker_zh": "售货员", "zh": "好，给您西红柿，一共两斤，十四块钱。", "py": "Hǎo, gěi nín xīhóngshì, yīgòng liǎng jīn, shísì kuài qián.", "vi": "Vâng, cà chua của chị đây, tổng cộng 2 cân, 14 tệ ạ."}
        ]
    }),
    7: (1, {
        "id": "u7_d_k2",
        "title_zh": "课文二 · 小夏和小雨聊抽烟的事情",
        "title_vi": "Bài khóa 2 · Tiểu Hạ và Tiểu Vũ nói chuyện hút thuốc",
        "setting_zh": "小夏和小雨聊抽烟的事情。",
        "setting_vi": "Tiểu Vũ vẫn còn ho, Tiểu Hạ khuyên cậu bỏ thuốc vì sức khỏe bản thân và gia đình.",
        "grammar_tags": ["不仅……还……", "来不及", "反对"],
        "turns": [
            {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "你咳嗽好点儿了吗？医生怎么说的？", "py": "Nǐ késou hǎo diǎnr le ma? Yīshēng zěnme shuō de?", "vi": "Cậu bớt ho chưa? Bác sĩ nói thế nào?"},
            {"speaker": "Tiểu Vũ", "speaker_zh": "小雨", "zh": "还是老样子，他让我以后不要再抽烟了。", "py": "Háishi lǎo yàngzi, tā ràng wǒ yǐhòu búyào zài chōuyān le.", "vi": "Vẫn thế thôi, bác sĩ bảo mình sau này đừng hút thuốc nữa."},
            {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "抽烟对身体一点儿好处也没有。", "py": "Chōuyān duì shēntǐ yīdiǎnr hǎochu yě méiyǒu.", "vi": "Hút thuốc chẳng có chút lợi ích nào cho sức khỏe cả."},
            {"speaker": "Tiểu Vũ", "speaker_zh": "小雨", "zh": "我也知道，可是我觉得抽烟这个动作看上去很帅。", "py": "Wǒ yě zhīdào, kěshì wǒ juéde chōuyān zhège dòngzuò kàn shàngqù hěn shuài.", "vi": "Mình cũng biết, nhưng thấy động tác hút thuốc trông rất ngầu."},
            {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "等你身体出现问题了，后悔就来不及了。", "py": "Děng nǐ shēntǐ chūxiàn wèntí le, hòuhuǐ jiù láibují le.", "vi": "Đợi cơ thể cậu có vấn đề rồi thì hối hận cũng không kịp đâu."},
            {"speaker": "Tiểu Vũ", "speaker_zh": "小雨", "zh": "其实家人也一直反对我抽烟，我自己却觉得没什么。但最近总是咳嗽，所以我有些担心了。", "py": "Qíshí jiārén yě yīzhí fǎnduì wǒ chōuyān, wǒ zìjǐ què juéde méi shénme. Dàn zuìjìn zǒngshì késou, suǒyǐ wǒ yǒuxiē dānxīn le.", "vi": "Thật ra người nhà cũng phản đối suốt, mình cứ nghĩ chẳng sao. Nhưng dạo này ho mãi nên hơi lo rồi."},
            {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "抽烟不仅对自己没好处，还会影响周围人的身体健康。为了你和你的家人，别再抽了。", "py": "Chōuyān bùjǐn duì zìjǐ méi hǎochu, hái huì yǐngxiǎng zhōuwéi rén de shēntǐ jiànkāng. Wèile nǐ hé nǐ de jiārén, bié zài chōu le.", "vi": "Hút thuốc không chỉ hại mình mà còn ảnh hưởng sức khỏe người xung quanh. Vì cậu và gia đình, đừng hút nữa."}
        ]
    }),
    8: (1, {
        "id": "u8_d_k2",
        "title_zh": "课文二 · 小夏和马克聊上次足球比赛",
        "title_vi": "Bài khóa 2 · Tiểu Hạ và Marco nói về trận bóng đá lần trước",
        "setting_zh": "小夏和马克聊关于上次足球比赛的事情。",
        "setting_vi": "Marco an ủi Tiểu Hạ đừng mãi suy nghĩ về trận đấu đã qua.",
        "grammar_tags": ["放松", "压力", "回忆"],
        "turns": [
            {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "这里的景色真美，空气也好。", "py": "Zhèlǐ de jǐngsè zhēn měi, kōngqì yě hǎo.", "vi": "Cảnh ở đây đẹp thật, không khí cũng trong lành."},
            {"speaker": "Marco", "speaker_zh": "马克", "zh": "怎么样，心情好些了吗？", "py": "Zěnmeyàng, xīnqíng hǎo xiē le ma?", "vi": "Sao rồi, tâm trạng khá hơn chút nào chưa?"},
            {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "好多了，上次足球比赛后，好久都没这么放松了。", "py": "Hǎo duō le, shàng cì zúqiú bǐsài hòu, hǎojiǔ dōu méi zhème fàngsōng le.", "vi": "Khá hơn nhiều rồi, từ sau trận bóng lần trước lâu lắm mới thoải mái thế này."},
            {"speaker": "Marco", "speaker_zh": "马克", "zh": "你不要有压力，好好儿准备下次比赛就好了。", "py": "Nǐ búyào yǒu yālì, hǎohāor zhǔnbèi xià cì bǐsài jiù hǎo le.", "vi": "Cậu đừng tạo áp lực nữa, chuẩn bị thật tốt cho trận sau là được rồi."},
            {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "这段时间我经常一个人坐在房间里回忆那次比赛。要是我们能再努力一点儿，就一定会多进一个球。", "py": "Zhè duàn shíjiān wǒ jīngcháng yī gè rén zuò zài fángjiān lǐ huíyì nà cì bǐsài. Yàoshi wǒmen néng zài nǔlì yīdiǎnr, jiù yīdìng huì duō jìn yī gè qiú.", "vi": "Dạo này mình hay ngồi một mình trong phòng nhớ lại trận đó. Giá mà cố thêm chút chắc ghi thêm được một bàn."},
            {"speaker": "Marco", "speaker_zh": "马克", "zh": "事情已经发生了，过去的就让它成为过去吧。只要这次你好好儿准备，一定能把比赛踢好。", "py": "Shìqing yǐjīng fāshēng le, guòqù de jiù ràng tā chéngwéi guòqù ba. Zhǐyào zhè cì nǐ hǎohāor zhǔnbèi, yīdìng néng bǎ bǐsài tī hǎo.", "vi": "Chuyện đã qua rồi thì cứ để nó trôi qua đi. Chỉ cần lần này chuẩn bị kỹ, chắc chắn sẽ đá tốt."}
        ]
    }),
    9: (1, {
        "id": "u9_d_k2",
        "title_zh": "课文二 · 李进和张远聊打网球的经历",
        "title_vi": "Bài khóa 2 · Lý Tiến và Trương Viễn nói chuyện chơi quần vợt",
        "setting_zh": "李进和张远聊打网球的经历。",
        "setting_vi": "Trương Viễn chia sẻ bí quyết giành giải quốc tế là luyện tập không nghỉ ngày nào.",
        "grammar_tags": ["不管……", "通过", "坚持"],
        "turns": [
            {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "你网球打得真好，还得过那么多国际大奖！每次看你比赛，感觉你轻轻松松就赢了。", "py": "Nǐ wǎngqiú dǎ de zhēn hǎo, hái déguò nàme duō guójì dàjiǎng! Měi cì kàn nǐ bǐsài, gǎnjué nǐ qīngqīngsōngsōng jiù yíng le.", "vi": "Cậu đánh quần vợt giỏi thật, lại giành bao nhiêu giải quốc tế! Lần nào xem cậu đấu cũng thấy thắng nhẹ nhàng quá."},
            {"speaker": "Trương Viễn", "speaker_zh": "张远", "zh": "哪里啊！那是你没看到我辛苦练习的一面，没有人随随便便就能成功的。", "py": "Nǎli a! Nà shì nǐ méi kàndào wǒ xīnkǔ liànxí de yīmiàn, méiyǒu rén suísuíbiànbiàn jiù néng chénggōng de.", "vi": "Đâu có! Đó là cậu chưa thấy mặt vất vả luyện tập của mình thôi, không ai tùy tiện mà thành công được."},
            {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "我从小也对网球感兴趣，但是到现在还是打得不怎么样。", "py": "Wǒ cóngxiǎo yě duì wǎngqiú gǎn xìngqù, dànshì dào xiànzài háishi dǎ de bù zěnmeyàng.", "vi": "Từ nhỏ mình cũng thích quần vợt nhưng tới giờ vẫn đánh chẳng ra sao."},
            {"speaker": "Trương Viễn", "speaker_zh": "张远", "zh": "你知道吗？不管春夏秋冬，我练习从来没有休息过一天。", "py": "Nǐ zhīdào ma? Bùguǎn chūnxiàqiūdōng, wǒ liànxí cónglái méiyǒu xiūxi guò yī tiān.", "vi": "Cậu biết không? Bất kể xuân hạ thu đông, mình tập luyện chưa từng nghỉ một ngày nào."},
            {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "真是不容易啊！看来我只看到了你成功时获得的鲜花，却没注意到你成功前留下的汗水。", "py": "Zhēn shì bù róngyì a! Kànlái wǒ zhǐ kàndào le nǐ chénggōng shí huòdé de xiānhuā, què méi zhùyì dào nǐ chénggōng qián liúxià de hànshuǐ.", "vi": "Thật chẳng dễ dàng gì! Hóa ra mình chỉ thấy hoa tươi khi cậu thành công mà quên giọt mồ hôi cậu đổ trước đó."},
            {"speaker": "Trương Viễn", "speaker_zh": "张远", "zh": "任何成功都要通过努力才能得到。只要你坚持练习，我相信你也会越打越好的。", "py": "Rènhé chénggōng dōu yào tōngguò nǔlì cái néng dédào. Zhǐyào nǐ jiānchí liànxí, wǒ xiāngxìn nǐ yě huì yuè dǎ yuè hǎo de.", "vi": "Mọi thành công đều phải nỗ lực mới có. Chỉ cần kiên trì luyện, mình tin cậu cũng đánh ngày càng hay."}
        ]
    }),
    10: (1, {
        "id": "u10_d_k2",
        "title_zh": "课文二 · 高老师和李老师在谈幸福",
        "title_vi": "Bài khóa 2 · Cô Cao và thầy Lý nói chuyện về hạnh phúc",
        "setting_zh": "高老师和李老师在谈幸福。",
        "setting_vi": "Thầy Lý nhắc cô Cao rằng lúc mình ngưỡng mộ người khác, có khi họ cũng đang ngưỡng mộ mình.",
        "grammar_tags": ["确实", "兴奋", "羡慕"],
        "turns": [
            {"speaker": "Cô Cao", "speaker_zh": "高老师", "zh": "你看人家王老师，刚来这儿工作三年就当了教授，还有个好妻子，真让人羡慕！", "py": "Nǐ kàn rénjiā Wáng lǎoshī, gāng lái zhèr gōngzuò sān nián jiù dāng le jiàoshòu, hái yǒu gè hǎo qīzi, zhēn ràng rén xiànmù!", "vi": "Anh xem thầy Vương nhà người ta, mới đến đây 3 năm đã làm giáo sư, lại có người vợ tốt, thật ngưỡng mộ quá!"},
            {"speaker": "Thầy Lý", "speaker_zh": "李老师", "zh": "其实，你在别人眼中也是很幸福的，只是你自己没有发现。", "py": "Qíshí, nǐ zài biérén yǎn zhōng yě shì hěn xìngfú de, zhǐshì nǐ zìjǐ méiyǒu fāxiàn.", "vi": "Thật ra trong mắt người khác cô cũng rất hạnh phúc đấy, chỉ là tự cô không nhận ra thôi."},
            {"speaker": "Cô Cao", "speaker_zh": "高老师", "zh": "是吗？我哪能跟王老师比啊？", "py": "Shì ma? Wǒ nǎ néng gēn Wáng lǎoshī bǐ a?", "vi": "Thế à? Tôi sao có thể so với thầy Vương được chứ?"},
            {"speaker": "Thầy Lý", "speaker_zh": "李老师", "zh": "你有一个漂亮的女儿，还那么优秀，硕士毕业后就当了翻译。", "py": "Nǐ yǒu yī gè piàoliang de nǚ'ér, hái nàme yōuxiù, shuòshì bìyè hòu jiù dāng le fānyì.", "vi": "Cô có cô con gái xinh đẹp lại ưu tú, tốt nghiệp thạc sĩ xong là làm phiên dịch ngay."},
            {"speaker": "Cô Cao", "speaker_zh": "高老师", "zh": "我女儿确实不错，记得她刚拿到第一个月工资时，就兴奋地拉着我和她爸去商场，给我们买礼物，那时我和她爸心里别提多美了！", "py": "Wǒ nǚ'ér quèshí búcuò, jìde tā gāng nádào dì yī gè yuè gōngzī shí, jiù xīngfèn de lāzhe wǒ hé tā bà qù shāngchǎng, gěi wǒmen mǎi lǐwù, nà shí wǒ hé tā bà xīn lǐ bié tí duō měi le!", "vi": "Con gái tôi quả thật rất được, nhớ hồi nhận tháng lương đầu tiên nó phấn khởi kéo cả tôi với bố nó ra trung tâm mua quà, lúc ấy lòng vui không tả xiết!"},
            {"speaker": "Thầy Lý", "speaker_zh": "李老师", "zh": "所以说每个人有每个人的生活，不用羡慕别人。你羡慕别人的时候，他们可能也正在羡慕你呢。", "py": "Suǒyǐ shuō měi gè rén yǒu měi gè rén de shēnghuó, bùyòng xiànmù biérén. Nǐ xiànmù biérén de shíhou, tāmen kěnéng yě zhèngzài xiànmù nǐ ne.", "vi": "Nên mỗi người một cuộc sống riêng, không cần ngưỡng mộ người khác. Lúc cô ngưỡng mộ họ, có khi họ cũng đang ngưỡng mộ cô đấy."}
        ]
    }),
}


# Interactive Comprehension Questions (根据课文内容回答问题) for all 50 texts (keyed by text id)
TEXT_QUESTIONS = {
    # Unit 1 (10 official-aligned questions, 2 per Kewen — balanced A/B/C)
    'u1_d1': [
        {'q_zh': '王静和男朋友李进是怎么认识的？', 'q_vi': 'Vương Tĩnh và bạn trai Lý Tiến quen nhau trong dịp nào?', 'options_zh': ['在朋友家里认识的', '在同一个法律班认识的', '在一次足球比赛中认识的'], 'options_vi': ['Ở nhà một người bạn', 'Trong cùng lớp học luật', 'Trong một trận đấu bóng đá'], 'answer_idx': 2},
        {'q_zh': '王静为什么喜欢李进？', 'q_vi': 'Vì sao Vương Tĩnh thích Lý Tiến?', 'options_zh': ['他学的是法律专业', '他不仅足球踢得好，性格也不错', '他和王静是同班同学'], 'options_vi': ['Anh ấy học chuyên ngành luật', 'Anh ấy không những đá bóng giỏi mà tính cách cũng tốt', 'Anh ấy là bạn cùng lớp với Vương Tĩnh'], 'answer_idx': 1},
    ],
    'u1_d_k2': [
        {'q_zh': '王静和男朋友认识多久了？什么时候结婚？', 'q_vi': 'Vương Tĩnh và bạn trai quen nhau bao lâu và khi nào kết hôn?', 'options_zh': ['认识一年了，明年春节结婚', '认识快十年了，今年六月结婚', '才认识一个月，下个月五号结婚'], 'options_vi': ['Quen 1 năm, Tết năm sau cưới', 'Quen gần 10 năm, tháng 6 năm nay cưới', 'Mới quen một tháng, mùng 5 tháng sau kết hôn'], 'answer_idx': 2},
        {'q_zh': '王静和男朋友有哪些共同的爱好？', 'q_vi': 'Vương Tĩnh và bạn trai có những sở thích chung nào?', 'options_zh': ['一起看电影、逛街、画画', '一起看书、旅游、游泳', '一起打球、唱歌、做菜'], 'options_vi': ['Cùng xem phim, dạo phố, vẽ tranh', 'Cùng đọc sách, du lịch, bơi lội', 'Cùng chơi bóng, hát hò, nấu ăn'], 'answer_idx': 2},
    ],
    'u1_d2': [
        {'q_zh': '李老师认为两个人在一起时间长了，怎样才能更好地生活？', 'q_vi': 'Thầy Lý cho rằng khi ở cạnh nhau lâu, làm sao để chung sống tốt hơn?', 'options_zh': ['尽量少见面聊天', '只要每天保持新鲜感', '只有接受了对方的缺点'], 'options_vi': ['Cố gắng ít gặp nhau trò chuyện', 'Chỉ cần ngày nào cũng giữ cảm giác mới lạ', 'Phải chấp nhận khuyết điểm của đối phương'], 'answer_idx': 2},
        {'q_zh': '李老师和妻子到6月9号结婚多少年了？', 'q_vi': 'Thầy Lý và vợ đến mùng 9/6 kết hôn được bao nhiêu năm?', 'options_zh': ['结婚五年了', '结婚十年了', '结婚二十年了'], 'options_vi': ['Kết hôn 5 năm rồi', 'Kết hôn 10 năm rồi', 'Kết hôn 20 năm rồi'], 'answer_idx': 2},
    ],
    'u1_p1': [
        {'q_zh': '中年人觉得什么是浪漫？', 'q_vi': 'Người trung niên thấy điều gì là lãng mạn?', 'options_zh': ['她想要月亮时不会给她星星', '即使加班到零点，到家时家里也还亮着灯', '每天一起唱歌做菜'], 'options_vi': ['Khi cô ấy muốn mặt trăng thì không đưa ngôi sao', 'Dù tăng ca tới 12 giờ đêm về nhà vẫn còn đèn sáng', 'Ngày nào cũng cùng hát và nấu ăn'], 'answer_idx': 1},
        {'q_zh': '老年人认为什么是浪漫？', 'q_vi': 'Người lớn tuổi cho rằng điều gì là lãng mạn?', 'options_zh': ['想要月亮时不给星星', '晚上加班到零点', '和你一起慢慢变老'], 'options_vi': ['Muốn mặt trăng không đưa ngôi sao', 'Tăng ca tới nửa đêm', 'Cùng em chậm rãi già đi'], 'answer_idx': 2},
    ],
    'u1_p2': [
        {'q_zh': '课文五里的“我丈夫”是个什么样的人？', 'q_vi': 'Người chồng trong Bài khóa 5 có tính cách thế nào?', 'options_zh': ['很幽默，脾气也不错', '经常因为小事红脸', '性格非常严肃'], 'options_vi': ['Rất hài hước và tính tình cũng tốt', 'Thường đỏ mặt cãi nhau vì chuyện nhỏ', 'Tính cách rất nghiêm nghị'], 'answer_idx': 0},
        {'q_zh': '作者和丈夫结婚快十年了，他们俩关系怎么样？', 'q_vi': 'Tác giả và chồng cưới gần 10 năm, mối quan hệ hai người thế nào?', 'options_zh': ['很少一起聊天交流', '经常吵架，脾气都不好', '几乎没因什么事红过脸，很多人都羡慕'], 'options_vi': ['Ít trò chuyện trao đổi', 'Thường cãi nhau, tính nóng', 'Hầu như chưa cãi nhau đỏ mặt bao giờ, nhiều người ngưỡng mộ'], 'answer_idx': 2},
    ],
    # Unit 2 (10 official-aligned questions, 2 per Kewen — balanced A/B/C)
    'u2_d1': [
        {'q_zh': '马克和他新交的中国朋友是在哪儿认识的？', 'q_vi': 'Marco và người bạn Trung Quốc mới quen nhau ở đâu?', 'options_zh': ['在地铁站认识的', '在足球场认识的', '在图书馆认识的'], 'options_vi': ['Ở ga tàu điện ngầm', 'Ở sân bóng đá', 'Ở thư viện'], 'answer_idx': 2},
        {'q_zh': '马克和中国朋友平时常一起做什么？', 'q_vi': 'Marco và bạn Trung Quốc bình thường hay làm gì cùng nhau?', 'options_zh': ['看书、逛街、踢足球，还发幽默短信', '游泳、唱歌、做饭', '打网球、爬山、看电影'], 'options_vi': ['Đọc sách, dạo phố, đá bóng, nhắn tin hài hước', 'Bơi, hát, nấu ăn', 'Chơi tennis, leo núi, xem phim'], 'answer_idx': 0},
    ],
    'u2_d_k2': [
        {'q_zh': '小林今天早上在地铁站遇到了谁？', 'q_vi': 'Sáng nay Tiểu Lâm tình cờ gặp ai ở ga tàu điện ngầm?', 'options_zh': ['王静（从上海来旅游）', '张远（从国外飞回来）', '李老师'], 'options_vi': ['Vương Tĩnh (từ Thượng Hải ra du lịch)', 'Trương Viễn (từ nước ngoài bay về)', 'Thầy Lý'], 'answer_idx': 0},
        {'q_zh': '星期天的同学聚会在哪儿举行？几点开始？', 'q_vi': 'Buổi họp lớp Chủ nhật tổ chức ở đâu và mấy giờ?', 'options_zh': ['地铁站旁边的公园，七点', '学校门口那个饭店，六点半', '公司会议室，八点'], 'options_vi': ['Công viên gần ga tàu điện, 7 giờ', 'Nhà hàng cổng trường, 6 giờ rưỡi', 'Phòng họp công ty, 8 giờ'], 'answer_idx': 1},
    ],
    'u2_d2': [
        {'q_zh': '孙月看到照片后打算一会儿做什么？', 'q_vi': 'Sau khi xem ảnh, Tôn Nguyệt định lát nữa làm gì?', 'options_zh': ['买一张去南方的机票', '给去南方工作的大学好朋友打个电话', '重新拍一张照片'], 'options_vi': ['Mua vé máy bay vào miền Nam', 'Gọi điện cho bạn thân thời đại học ở miền Nam', 'Chụp lại một tấm ảnh mới'], 'answer_idx': 1},
        {'q_zh': '王静看到大学照片时有什么感觉？', 'q_vi': 'Khi nhìn ảnh thời đại học, Vương Tĩnh cảm thấy thế nào?', 'options_zh': ['想起快乐的日子，好像重新回到了校园', '觉得自己变化很大很伤心', '后悔当年没多学习'], 'options_vi': ['Nhớ lại ngày vui, như được quay về trường cũ', 'Thấy buồn vì thay đổi nhiều', 'Hối hận hồi xưa không học thêm'], 'answer_idx': 0},
    ],
    'u2_p1': [
        {'q_zh': '根据课文四，为什么脾气不好的人很难交朋友？', 'q_vi': 'Theo Bài khóa 4, vì sao người nóng tính khó kết bạn?', 'options_zh': ['他们不愿意去图书馆', '没有人喜欢跟总是容易生气的人在一起', '他们说话太小声'], 'options_vi': ['Họ không chịu đi thư viện', 'Không ai thích ở cạnh người lúc nào cũng dễ nổi giận', 'Họ nói quá nhỏ'], 'answer_idx': 1},
        {'q_zh': '除了好脾气，还要怎么做才容易交到朋友？', 'q_vi': 'Ngoài tính tình tốt, cần làm gì thêm để dễ kết bạn?', 'options_zh': ['尽量少和别人说话', '经常跟周围的人交流', '每天只发短信不见面'], 'options_vi': ['Cố gắng ít nói chuyện với người khác', 'Thường xuyên giao lưu trò chuyện với mọi người xung quanh', 'Ngày nào cũng chỉ nhắn tin'], 'answer_idx': 1},
    ],
    'u2_p2': [
        {'q_zh': '作者认为“真正的朋友”在遇到困难时会怎么做？', 'q_vi': 'Tác giả cho rằng bạn chân chính sẽ làm gì khi ta gặp khó khăn?', 'options_zh': ['只给你发幽默短信', '像陌生人一样不管不问', '站出来，及时给你帮助'], 'options_vi': ['Chỉ gửi tin nhắn hài hước', 'Lờ đi như người lạ', 'Đứng ra kịp thời giúp đỡ'], 'answer_idx': 2},
        {'q_zh': '当你无聊或难过时，真正的朋友会怎么做？', 'q_vi': 'Khi bạn buồn chán hoặc khó chịu, người bạn chân chính sẽ làm gì?', 'options_zh': ['把问题留给你自己解决', '让你一个人待在家里', '陪在你身边，想办法让你感到幸福'], 'options_vi': ['Để bạn tự xoay xở', 'Để bạn ở nhà một mình', 'Ở bên cạnh bạn, tìm cách giúp bạn thấy hạnh phúc'], 'answer_idx': 2},
    ],
    # Unit 3 (10 official-aligned questions, 2 per Kewen — balanced A/B/C)
    'u3_d1': [
        {'q_zh': '小雨觉得上午面试的问题怎么样？', 'q_vi': 'Tiểu Vũ cảm thấy các câu hỏi phỏng vấn sáng nay thế nào?', 'options_zh': ['都挺容易的，就是有点儿紧张', '太难了，完全不会回答', '只有一道专业题'], 'options_vi': ['Đều khá dễ, chỉ hơi căng thẳng chút', 'Khó quá, hoàn toàn không biết trả lời', 'Chỉ có 1 câu chuyên môn'], 'answer_idx': 0},
        {'q_zh': '3月15号上午8点在学校体育馆有什么活动？', 'q_vi': '8 giờ sáng ngày 15/3 ở nhà thi đấu trường có hoạt động gì?', 'options_zh': ['一场足球比赛', '一个提供很多工作机会的招聘会', '一次毕业同学聚会'], 'options_vi': ['Một trận đá bóng', 'Một buổi hội chợ tuyển dụng nhiều cơ hội việc làm', 'Một buổi họp lớp tốt nghiệp'], 'answer_idx': 1},
    ],
    'u3_d_k2': [
        {'q_zh': '这次来应聘的一共有多少人？马经理看中了几个？', 'q_vi': 'Đợt này tổng cộng bao nhiêu người ứng tuyển và sếp Mã chọn mấy người?', 'options_zh': ['一共有5人，全部录用', '一共有30人，一个也没选', '一共有15人，有两个不错'], 'options_vi': ['Tổng cộng 5 người, nhận cả 5', 'Tổng cộng 30 người, không chọn ai', 'Tổng cộng 15 người, có 2 người khá ổn'], 'answer_idx': 2},
        {'q_zh': '这次招聘本来是谁负责的？为什么换成了小林？', 'q_vi': 'Đợt tuyển dụng vốn ai phụ trách? Sao lại đổi sang Tiểu Lâm?', 'options_zh': ['本来是小李，因为他突然生病住院了', '本来是王静，因为她去上海了', '本来是马经理，因为他出差了'], 'options_vi': ['Vốn là Tiểu Lý, vì anh đột nhiên ốm nhập viện', 'Vốn là Vương Tĩnh, vì cô đi Thượng Hải', 'Vốn là sếp Mã, vì anh đi công tác'], 'answer_idx': 0},
    ],
    'u3_d2': [
        {'q_zh': '王静为什么很喜欢现在当律师的工作？', 'q_vi': 'Vì sao Vương Tĩnh rất thích công việc luật sư hiện tại?', 'options_zh': ['离家里非常近，不用加班', '学的是法律专业，同事喜欢她，收入也不错', '不需要经常跟客户见面'], 'options_vi': ['Rất gần nhà, không phải tăng ca', 'Học đúng ngành luật, đồng nghiệp quý, thu nhập tốt', 'Không cần gặp khách hàng nhiều'], 'answer_idx': 1},
        {'q_zh': '王静大学毕业后去了哪儿做什么工作？', 'q_vi': 'Sau khi tốt nghiệp đại học, Vương Tĩnh đi đâu làm nghề gì?', 'options_zh': ['留在北京当医生', '去上海当律师', '去南方当老师'], 'options_vi': ['Ở lại Bắc Kinh làm bác sĩ', 'Vào Thượng Hải làm luật sư', 'Vào miền Nam làm giáo viên'], 'answer_idx': 1},
    ],
    'u3_p1': [
        {'q_zh': '课文四认为面试中最重要的是什么？', 'q_vi': 'Bài khóa 4 cho rằng điều quan trọng nhất khi phỏng vấn là gì?', 'options_zh': ['回答问题要诚实', '说话速度越快越好', '穿最贵的衣服'], 'options_vi': ['Trả lời câu hỏi phải trung thực', 'Nói càng nhanh càng tốt', 'Mặc quần áo đắt nhất'], 'answer_idx': 0},
        {'q_zh': '去面试时，穿衣服和回答问题要注意什么？', 'q_vi': 'Khi đi phỏng vấn, ăn mặc và trả lời câu hỏi cần chú ý gì?', 'options_zh': ['穿休闲装，说话越快越好', '穿正式的衣服，说话别太快、声音别太小', '穿打折衣服，声音越小越好'], 'options_vi': ['Mặc đồ thoải mái, nói càng nhanh càng tốt', 'Mặc đồ lịch sự, nói không quá nhanh và không quá nhỏ', 'Mặc đồ giảm giá, nói thật nhỏ'], 'answer_idx': 1},
    ],
    'u3_p2': [
        {'q_zh': '第一印象会影响什么？', 'q_vi': 'Ấn tượng đầu tiên sẽ ảnh hưởng đến điều gì?', 'options_zh': ['公司的招聘时间', '你大学的专业成绩', '别人以后对你的感觉和判断'], 'options_vi': ['Thời gian tuyển dụng của công ty', 'Điểm chuyên ngành đại học của bạn', 'Cảm giác và phán đoán của người khác về bạn sau này'], 'answer_idx': 2},
        {'q_zh': '关于“第一印象”，短文说了什么？', 'q_vi': 'Về ấn tượng đầu tiên, đoạn văn nói điều gì?', 'options_zh': ['一定是完全正确的', '不总是对的，但如果想改变却很困难', '随时都可以轻松改变'], 'options_vi': ['Luôn luôn hoàn toàn đúng', 'Không phải lúc nào cũng đúng, nhưng muốn thay đổi rất khó', 'Lúc nào cũng đổi dễ dàng'], 'answer_idx': 1},
    ],
    # Unit 4 (10 official-aligned questions, 2 per Kewen — balanced A/B/C)
    'u4_d1': [
        {'q_zh': '小李今年已经换了几次工作？小林认为完全适应新工作需要多久？', 'q_vi': 'Năm nay Tiểu Lý đã đổi việc mấy lần? Tiểu Lâm cho rằng thích nghi hoàn toàn việc mới cần bao lâu?', 'options_zh': ['换了一次；需要一个月', '今年换了三次；完全适应需要一年时间', '换了五次；需要半年'], 'options_vi': ['Đổi 1 lần; cần 1 tháng', 'Năm nay đổi 3 lần; cần 1 năm để thích nghi hoàn toàn', 'Đổi 5 lần; cần nửa năm'], 'answer_idx': 1},
        {'q_zh': '小林对刚到新公司的小李有什么建议？', 'q_vi': 'Tiểu Lâm khuyên Tiểu Lý mới tới công ty mới điều gì?', 'options_zh': ['做两个月不满意就换', '马上找收入更高的工作', '不要太急着赚钱，多学习才是最重要的'], 'options_vi': ['Làm 2 tháng không thích là nghỉ', 'Tìm ngay việc lương cao hơn', 'Đừng quá vội kiếm tiền, học hỏi nhiều mới quan trọng nhất'], 'answer_idx': 2},
    ],
    'u4_d2': [
        {'q_zh': '王经理每天早上用什么办法安排工作？', 'q_vi': 'Giám đốc Vương dùng cách nào mỗi sáng để sắp xếp công việc?', 'options_zh': ['把当天计划要做的事情写在笔记本上', '把工作全部交给同事', '晚上通宵加班'], 'options_vi': ['Ghi việc dự định làm trong ngày vào sổ tay', 'Giao hết việc cho đồng nghiệp', 'Thức xuyên đêm làm việc'], 'answer_idx': 0},
        {'q_zh': '那份调查按原计划需要多久？小李保证什么时候做完？', 'q_vi': 'Bản khảo sát theo kế hoạch cũ mất bao lâu? Tiểu Lý đảm bảo bao giờ xong?', 'options_zh': ['原计划两周，保证周末提前做完', '原计划一个月，保证下个月做完', '原计划三天，需要推迟一周'], 'options_vi': ['Kế hoạch cũ 2 tuần, đảm bảo xong sớm cuối tuần', 'Kế hoạch cũ 1 tháng, tháng sau xong', 'Kế hoạch cũ 3 ngày, hoãn 1 tuần'], 'answer_idx': 0},
    ],
    'u4_d_k3': [
        {'q_zh': '马经理今天为什么这么高兴？', 'q_vi': 'Hôm nay vì sao Giám đốc Mã lại vui đến thế?', 'options_zh': ['马上要放长假了', '和上次那个公司的生意终于谈成了', '公司新招了十个人'], 'options_vi': ['Sắp được nghỉ dài ngày', 'Vụ làm ăn với công ty lần trước cuối cùng đã đàm phán xong', 'Công ty mới tuyển 10 người'], 'answer_idx': 1},
        {'q_zh': '王经理建议马经理做生意时重要的是什么？', 'q_vi': 'Giám đốc Vương khuyên Giám đốc Mã điều gì quan trọng khi làm ăn?', 'options_zh': ['慢慢来，重要的是多积累经验', '不要跟大公司合作', '只做最简单的生意'], 'options_vi': ['Cứ từ từ, quan trọng là tích lũy thêm nhiều kinh nghiệm', 'Đừng hợp tác với công ty lớn', 'Chỉ làm việc đơn giản nhất'], 'answer_idx': 0},
    ],
    'u4_p1': [
        {'q_zh': '因为大家按时完成了工作，公司决定发多少奖金？', 'q_vi': 'Vì mọi người hoàn thành công việc đúng hạn, công ty thưởng thêm bao nhiêu tiền?', 'options_zh': ['给每人放三天假', '每人发五百元购物卡', '这个月给每人多发三千元奖金'], 'options_vi': ['Nghỉ phép 3 ngày', 'Mỗi người 500 tệ phiếu mua sắm', 'Tháng này thưởng thêm mỗi người 3.000 tệ'], 'answer_idx': 2},
        {'q_zh': '这几个月的团队工作过程怎么样？', 'q_vi': 'Quá trình làm việc mấy tháng vừa qua của cả nhóm thế nào?', 'options_zh': ['非常轻松，没有遇到任何困难', '尽管很紧张遇到很多困难，但顺利完成了', '因为太难没有按时完成'], 'options_vi': ['Rất nhàn, không gặp khó khăn nào', 'Dù căng thẳng gặp nhiều khó khăn nhưng vẫn hoàn thành thuận lợi', 'Khó quá nên không xong đúng hạn'], 'answer_idx': 1},
    ],
    'u4_p2': [
        {'q_zh': '短文认为做不喜欢的工作时，我们最需要什么？', 'q_vi': 'Đoạn văn cho rằng khi làm việc mình không thích, ta cần nhất điều gì?', 'options_zh': ['对工作的责任心', '更高的工资和奖金', '经常换新公司'], 'options_vi': ['Tinh thần trách nhiệm với công việc', 'Lương thưởng cao hơn', 'Thường xuyên đổi công ty mới'], 'answer_idx': 0},
        {'q_zh': '在工作的前几年，什么比收入重要多了？', 'q_vi': 'Trong mấy năm đầu đi làm, điều gì quan trọng hơn thu nhập rất nhiều?', 'options_zh': ['尽量多请假休息', '马上买大房子和好车', '丰富经验、学习与同事交流、积累专业知识'], 'options_vi': ['Xin nghỉ phép càng nhiều càng tốt', 'Mua ngay nhà to xe đẹp', 'Tích lũy kinh nghiệm, học giao tiếp đồng nghiệp, kiến thức chuyên môn'], 'answer_idx': 2},
    ],
    # Unit 5 (10 official-aligned questions, 2 per Kewen — balanced A/B/C)
    'u5_d1': [
        {'q_zh': '王静最后决定买什么颜色的沙发？', 'q_vi': 'Cuối cùng Vương Tĩnh quyết định mua chiếc sofa màu gì?', 'options_zh': ['蓝色的沙发', '红色的沙发', '白色的沙发'], 'options_vi': ['Chiếc sofa màu xanh dương', 'Chiếc màu đỏ', 'Chiếc màu trắng'], 'answer_idx': 0},
        {'q_zh': '这个沙发现在打折，比平时便宜多少钱？', 'q_vi': 'Chiếc sofa này đang giảm giá, rẻ hơn ngày thường bao nhiêu?', 'options_zh': ['比平时便宜了一千块', '比平时便宜了两百块', '比平时便宜了五千块'], 'options_vi': ['Rẻ hơn ngày thường 1.000 tệ', 'Rẻ hơn 200 tệ', 'Rẻ hơn 5.000 tệ'], 'answer_idx': 0},
    ],
    'u5_d_k2': [
        {'q_zh': '这个月家里已经花了多少钱？最后他们打算怎么付冰箱的钱？', 'q_vi': 'Tháng này nhà họ đã tiêu bao nhiêu? Cuối cùng họ trả tiền tủ lạnh bằng cách nào?', 'options_zh': ['花了两千多；用现金付', '已经花了五千多；用王静的信用卡付', '花了一千块；先不买了'], 'options_vi': ['Tiêu hơn 2.000 tệ; trả tiền mặt', 'Đã tiêu hơn 5.000 tệ; dùng thẻ tín dụng của Vương Tĩnh', 'Tiêu 1.000 tệ; tạm không mua'], 'answer_idx': 1},
        {'q_zh': '王静为什么坚持想买一台新冰箱？', 'q_vi': 'Vì sao Vương Tĩnh muốn mua tủ lạnh mới?', 'options_zh': ['朋友推荐了一款打折冰箱', '家里没有冰箱', '旧冰箱太旧，制冷效果不太好了'], 'options_vi': ['Bạn giới thiệu mẫu giảm giá', 'Nhà chưa có tủ lạnh', 'Tủ lạnh cũ quá rồi, hiệu quả làm lạnh kém'], 'answer_idx': 2},
    ],
    'u5_d2': [
        {'q_zh': '李进为什么说不能完全相信广告？', 'q_vi': 'Vì sao Lý Tiến nói không thể tin hoàn toàn vào quảng cáo?', 'options_zh': ['李老师不喜欢喝酒', '广告上的葡萄酒太贵了', '广告只会介绍优点，不会说缺点'], 'options_vi': ['Thầy Lý không thích uống rượu', 'Rượu vang trên quảng cáo đắt quá', 'Quảng cáo chỉ nói ưu điểm, không nói nhược điểm'], 'answer_idx': 2},
        {'q_zh': '李进和王静打算给李老师买什么礼物？', 'q_vi': 'Lý Tiến và Vương Tĩnh định mua quà gì tặng thầy Lý?', 'options_zh': ['两瓶葡萄酒', '一台新手机', '一盒巧克力'], 'options_vi': ['Hai chai rượu vang nho', 'Một chiếc điện thoại mới', 'Một hộp sô-cô-la'], 'answer_idx': 0},
    ],
    'u5_p1': [
        {'q_zh': '作者认为即使花钱很少，什么时候也是一种浪费？', 'q_vi': 'Tác giả cho rằng dù tốn ít tiền nhưng khi nào vẫn là lãng phí?', 'options_zh': ['如果衣服不适合自己', '如果是网上买的衣服', '如果是冬天买的衣服'], 'options_vi': ['Nếu quần áo không phù hợp với mình', 'Nếu mua qua mạng', 'Nếu mua vào mùa đông'], 'answer_idx': 0},
        {'q_zh': '作者买衣服的标准是什么？', 'q_vi': 'Tiêu chuẩn mua quần áo của tác giả là gì?', 'options_zh': ['只挑最流行最贵的牌子', '穿着舒服、质量要好、不能太贵', '越便宜越好，不管质量'], 'options_vi': ['Chỉ chọn hiệu đắt và mốt nhất', 'Mặc thoải mái, chất lượng tốt, không quá đắt', 'Càng rẻ càng tốt, không cần chất lượng'], 'answer_idx': 1},
    ],
    'u5_p2': [
        {'q_zh': '短文提到的网上购物受欢迎的两大原因是什么？', 'q_vi': 'Hai lý do chính khiến mua sắm online được yêu thích trong bài là gì?', 'options_zh': ['质量百分之百最好，永远不退货', '东西多且比商店便宜，随时可买并直接寄到', '只能买书和衣服'], 'options_vi': ['Chất lượng 100% tốt nhất, không bao giờ đổi trả', 'Nhiều hàng lại rẻ hơn tiệm, mua lúc nào cũng được và giao tận nơi', 'Chỉ mua được sách và quần áo'], 'answer_idx': 1},
        {'q_zh': '在网上买的东西怎么送到顾客手里？', 'q_vi': 'Đồ mua trên mạng được giao đến cho khách bằng cách nào?', 'options_zh': ['顾客必须自己去仓库拿', '卖家直接寄到办公室或者家里', '只能寄到学校门口'], 'options_vi': ['Khách phải tự ra kho lấy', 'Người bán gửi trực tiếp tới văn phòng hoặc nhà riêng', 'Chỉ gửi tới cổng trường'], 'answer_idx': 1},
    ],
    # Unit 6 (10 official-aligned questions, 2 per Kewen — balanced A/B/C)
    'u6_d1': [
        {'q_zh': '李进和妻子昨天去商场，回家后发现忘了买什么？', 'q_vi': 'Lý Tiến và vợ hôm qua đi mua sắm, về nhà mới phát hiện quên mua gì?', 'options_zh': ['两双袜子', '裤子和衬衫', '果汁'], 'options_vi': ['Hai đôi tất', 'Quần và áo sơ mi', 'Nước ép trái cây'], 'answer_idx': 2},
        {'q_zh': '张远昨晚给李进打电话为什么没人接？', 'q_vi': 'Tối qua Trương Viễn gọi Lý Tiến sao không ai nghe máy?', 'options_zh': ['李进陪妻子去逛商场，把手机忘在家里了', '李进手机没电关机了', '李进一直在公司加班'], 'options_vi': ['Lý Tiến đi dạo trung tâm với vợ, quên điện thoại ở nhà', 'Điện thoại hết pin sập nguồn', 'Lý Tiến tăng ca suốt ở công ty'], 'answer_idx': 0},
    ],
    'u6_d_k2': [
        {'q_zh': '王静最后买了多少西红柿？一共多少钱？', 'q_vi': 'Cuối cùng Vương Tĩnh mua bao nhiêu cà chua và hết bao nhiêu tiền?', 'options_zh': ['一共一斤，七块钱', '一共两斤，十四块钱', '一共两斤，七块钱'], 'options_vi': ['Tổng 1 cân, 7 tệ', 'Tổng 2 cân (1kg), 14 tệ', 'Tổng 2 cân, 7 tệ'], 'answer_idx': 1},
        {'q_zh': '今天这种“绿色”西红柿多少钱一斤？比昨天贵多少？', 'q_vi': 'Cà chua sạch hôm nay bao nhiêu một cân và đắt hơn hôm qua thế nào?', 'options_zh': ['七块钱一斤，价格是昨天的两倍', '三块五一斤，和昨天一样', '十四块钱一斤，比昨天便宜'], 'options_vi': ['7 tệ một cân, gấp đôi hôm qua', '3 tệ rưỡi một cân, bằng hôm qua', '14 tệ một cân, rẻ hơn hôm qua'], 'answer_idx': 0},
    ],
    'u6_d2': [
        {'q_zh': '李进买的行李箱打完折多少钱？保修服务是什么？', 'q_vi': 'Chiếc vali Lý Tiến mua sau giảm giá bao nhiêu tiền và bảo hành thế nào?', 'options_zh': ['1500元，半年免费换新', '999元，一年内免费修理', '500元，不负责修理'], 'options_vi': ['1500 tệ, đổi mới miễn phí nửa năm', '999 tệ, sửa miễn phí trong 1 năm', '500 tệ, không bảo hành'], 'answer_idx': 1},
        {'q_zh': '李进想买什么样的行李箱？', 'q_vi': 'Lý Tiến muốn mua chiếc vali như thế nào?', 'options_zh': ['一个最便宜不用保修的', '一个最大最重的', '一个轻一点儿的'], 'options_vi': ['Một chiếc rẻ nhất không bảo hành', 'Một chiếc to và nặng nhất', 'Một chiếc nhẹ một chút'], 'answer_idx': 2},
    ],
    'u6_p1': [
        {'q_zh': '在书店活动中，购书满多少钱可以免费办会员卡？', 'q_vi': 'Trong chương trình ở hiệu sách, mua đủ bao nhiêu tiền được làm thẻ hội viên miễn phí?', 'options_zh': ['购书满二百元', '购书满一百元', '购书满五百元'], 'options_vi': ['Đủ 200 tệ', 'Đủ 100 tệ', 'Đủ 500 tệ'], 'answer_idx': 2},
        {'q_zh': '书店活动中，留学考试用书打几折？', 'q_vi': 'Trong khuyến mãi hiệu sách, sách ôn thi du học giảm còn mấy phần (mấy 折)?', 'options_zh': ['打7.5折（便宜25%）', '打6折（便宜40%）', '打8折（便宜20%）'], 'options_vi': ['Còn 7.5 折 (giảm 25%)', 'Còn 6 折 (giảm 40%)', 'Còn 8 折 (giảm 20%)'], 'answer_idx': 1},
    ],
    'u6_p2': [
        {'q_zh': '什么时候质量很好的东西也会很便宜？', 'q_vi': 'Khi nào đồ chất lượng tốt cũng có giá rất rẻ?', 'options_zh': ['买得越少越便宜', '每天上午开门前', '换季打折或节日商场举办降价活动时'], 'options_vi': ['Mua càng ít càng rẻ', 'Mỗi sáng trước khi mở cửa', 'Dịp giao mùa giảm giá hoặc lễ hội khuyến mãi của trung tâm'], 'answer_idx': 2},
        {'q_zh': '“一分钱一分货”是什么意思？', 'q_vi': 'Câu “一分钱一分货” có nghĩa là gì?', 'options_zh': ['花钱越多一定买不到好货', '所有便宜东西质量都更好', '东西的质量和价格有很大的关系'], 'options_vi': ['Càng đắt càng không tốt', 'Mọi đồ rẻ đều tốt hơn', 'Chất lượng và giá cả có quan hệ mật thiết'], 'answer_idx': 2},
    ],
    # Unit 7 (10 official-aligned questions, 2 per Kewen — balanced A/B/C)
    'u7_d1': [
        {'q_zh': '小林觉得自己为什么流鼻血？小李得了什么病？', 'q_vi': 'Tiểu Lâm nghĩ vì sao mình chảy máu cam? Tiểu Lý bị gì?', 'options_zh': ['看电脑太久；小李眼睛疼', '昨天打球撞到了；小李发烧住院', '不习惯北方干燥气候；小李感冒了'], 'options_vi': ['Xem máy tính lâu; Tiểu Lý đau mắt', 'Va chạm khi chơi bóng; Tiểu Lý nằm viện', 'Chưa quen khí hậu khô phương Bắc; Tiểu Lý bị cảm'], 'answer_idx': 2},
        {'q_zh': '小林建议小李春天预防感冒要注意什么？', 'q_vi': 'Tiểu Lâm khuyên Tiểu Lý mùa xuân phòng cảm cần chú ý gì?', 'options_zh': ['不要开窗户，整天开空调', '每天少喝水少穿衣服', '多注意保暖，经常打开窗户换空气'], 'options_vi': ['Đóng kín cửa bật điều hòa cả ngày', 'Uống ít nước mặc ít đồ', 'Chú ý giữ ấm, thường mở cửa sổ đổi không khí'], 'answer_idx': 2},
    ],
    'u7_d_k2': [
        {'q_zh': '医生让小雨以后不要再做什么？小夏怎么劝他？', 'q_vi': 'Bác sĩ bảo Tiểu Vũ đừng làm gì nữa? Tiểu Hạ khuyên sao?', 'options_zh': ['不要再加班；早点睡觉', '不要再跑步；多喝热水', '不要再抽烟；抽烟害己又影响周围人健康'], 'options_vi': ['Đừng tăng ca nữa; ngủ sớm', 'Đừng chạy bộ nữa; uống nhiều nước nóng', 'Đừng hút thuốc nữa; hút thuốc hại mình và ảnh hưởng người quanh mình'], 'answer_idx': 2},
        {'q_zh': '小雨以前明明知道抽烟不好，为什么还是抽？', 'q_vi': 'Tiểu Vũ biết hút thuốc không tốt nhưng trước kia sao vẫn hút?', 'options_zh': ['觉得抽烟可以治咳嗽', '觉得抽烟这个动作看上去很帅', '家人特别支持他抽烟'], 'options_vi': ['Tưởng hút thuốc chữa được ho', 'Thấy động tác hút thuốc trông rất ngầu', 'Người nhà rất ủng hộ'], 'answer_idx': 1},
    ],
    'u7_d2': [
        {'q_zh': '研究发现如果人一天静坐超过多少小时会影响健康？', 'q_vi': 'Nghiên cứu thấy ngồi yên quá mấy tiếng mỗi ngày sẽ ảnh hưởng sức khỏe?', 'options_zh': ['超过1小时', '超过6小时', '超过2小时'], 'options_vi': ['Quá 1 tiếng', 'Quá 6 tiếng', 'Quá 2 tiếng'], 'answer_idx': 1},
        {'q_zh': '医生建议长时间看电脑的人怎么保护眼睛？', 'q_vi': 'Bác sĩ khuyên người dùng máy tính lâu làm sao để bảo vệ mắt?', 'options_zh': ['每小时休息一下，多向远处和绿色植物看看', '每天只看黑色屏幕', '吃晚饭后马上去睡觉'], 'options_vi': ['Mỗi tiếng nghỉ chút, nhìn ra xa và ngắm cây xanh', 'Chỉ nhìn màn hình màu đen', 'Ăn tối xong đi ngủ ngay'], 'answer_idx': 0},
    ],
    'u7_p1': [
        {'q_zh': '教授用数字比喻健康时，“1”代表什么？', 'q_vi': 'Khi giáo sư ví von bằng con số, số “1” đại diện cho điều gì?', 'options_zh': ['健康（没有1，多少0也没用）', '工作收入', '好朋友'], 'options_vi': ['Sức khỏe (không có số 1 thì bao nhiêu số 0 cũng vô ích)', 'Thu nhập công việc', 'Bạn tốt'], 'answer_idx': 0},
        {'q_zh': '现在人们认识到，什么是“真正的健康”？', 'q_vi': 'Ngày nay mọi người nhận ra thế nào là “sức khỏe thật sự”?', 'options_zh': ['每天吃很多保健品', '只要平时不感冒发烧', '只有身体和精神都健康'], 'options_vi': ['Ngày nào cũng uống thực phẩm chức năng', 'Chỉ cần không cảm sốt', 'Chỉ khi cả cơ thể và tinh thần đều khỏe'], 'answer_idx': 2},
    ],
    'u7_p2': [
        {'q_zh': '作者对医生那句话里的哪一条完全同意？', 'q_vi': 'Tác giả hoàn toàn đồng ý với vế nào trong câu nói của bác sĩ?', 'options_zh': ['最好的运动是散步', '最好的医生是自己', '最好的药是时间'], 'options_vi': ['Vận động tốt nhất là đi bộ', 'Bác sĩ tốt nhất là chính mình', 'Thuốc tốt nhất là thời gian'], 'answer_idx': 0},
        {'q_zh': '晚饭后一家人一起散步有哪些好处？', 'q_vi': 'Cả nhà cùng đi dạo sau bữa tối có lợi ích gì?', 'options_zh': ['能活动身体、加深感情，烦恼也跑掉了', '比跑步更辛苦更累', '会让家人越来越少交流'], 'options_vi': ['Vận động cơ thể, gắn bó tình cảm và xua tan phiền muộn', 'Mệt hơn cả chạy bộ', 'Làm gia đình ít nói chuyện hơn'], 'answer_idx': 0},
    ],
    # Unit 8 (10 official-aligned questions, 2 per Kewen — balanced A/B/C)
    'u8_d1': [
        {'q_zh': '高老师的巧克力是从哪儿来的？听说伤心时吃巧克力有什么用？', 'q_vi': 'Sô-cô-la của thầy Cao từ đâu có? Ăn lúc buồn có tác dụng gì?', 'options_zh': ['亲戚送的；帮助减肥', '自己超市买的；让人想睡觉', '女儿从国外带回来的礼物；使人心情愉快'], 'options_vi': ['Người thân tặng; giúp giảm cân', 'Tự mua siêu thị; dễ ngủ', 'Quà con gái mang từ nước ngoài về; giúp tâm trạng vui vẻ'], 'answer_idx': 2},
        {'q_zh': '为什么很多女性喜欢吃巧克力？', 'q_vi': 'Vì sao nhiều phụ nữ thích ăn sô-cô-la?', 'options_zh': ['巧克力大多是甜的，很多女性喜欢吃甜食', '因为巧克力可以减肥', '因为巧克力很便宜'], 'options_vi': ['Sô-cô-la đa phần ngọt, nhiều phụ nữ thích đồ ngọt', 'Vì ăn sô-cô-la giúp giảm cân', 'Vì sô-cô-la rất rẻ'], 'answer_idx': 0},
    ],
    'u8_d_k2': [
        {'q_zh': '这段时间小夏经常一个人坐在房间里做什么？马克怎么劝他？', 'q_vi': 'Dạo này Tiểu Hạ hay ngồi một mình trong phòng làm gì? Marco khuyên sao?', 'options_zh': ['写工作报告；换个地方住', '看电视休息；多吃巧克力', '回忆上次足球比赛；过去的让它过去，好好准备下次'], 'options_vi': ['Viết báo cáo; chuyển chỗ ở', 'Xem TV nghỉ ngơi; ăn thêm sô-cô-la', 'Nhớ lại trận bóng trước; chuyện qua rồi hãy để qua, lo chuẩn bị trận tới'], 'answer_idx': 2},
        {'q_zh': '小夏觉得上次足球比赛怎么样？', 'q_vi': 'Tiểu Hạ cảm thấy thế nào về trận bóng lần trước?', 'options_zh': ['觉得要是再努力一点，一定能多进一个球', '觉得自己踢得非常完美', '已经完全忘了那场比赛'], 'options_vi': ['Giá như cố thêm chút thì chắc ghi thêm 1 bàn', 'Thấy mình đá hoàn hảo lắm', 'Đã quên sạch trận đó'], 'answer_idx': 0},
    ],
    'u8_d2': [
        {'q_zh': '遇到堵车时，出租车师傅是怎么调节心情的？', 'q_vi': 'Khi gặp tắc đường, bác tài xế điều chỉnh tâm trạng thế nào?', 'options_zh': ['马上停车不开了', '不停按喇叭抱怨', '休息一下，听听自己喜欢的音乐'], 'options_vi': ['Dừng xe không chạy nữa', 'Bấm còi than phiền liên tục', 'Nghỉ ngơi chút, nghe bản nhạc mình thích'], 'answer_idx': 2},
        {'q_zh': '马克去大使馆，为什么司机走另外一条路？', 'q_vi': 'Marco đi đại sứ quán, sao bác tài lại đi đường khác?', 'options_zh': ['那条路景色更美但远一倍', '司机记错了大使馆的地址', '上班时间前面有点儿堵车，距离差不多'], 'options_vi': ['Đường đó đẹp hơn nhưng xa gấp đôi', 'Tài xế nhớ nhầm địa chỉ', 'Giờ đi làm phía trước hơi tắc đường, quãng đường tương đương'], 'answer_idx': 2},
    ],
    'u8_p1': [
        {'q_zh': '根据课文四，遇到无法改变的“窗外样子”时，我们可以选择什么？', 'q_vi': 'Theo Bài khóa 4, khi không đổi được cảnh ngoài cửa sổ, ta có thể chọn gì?', 'options_zh': ['选择站在能够带给我们快乐的窗户前', '把所有窗户都关上', '天天坐在屋里烦恼'], 'options_vi': ['Chọn đứng trước khung cửa sổ mang lại niềm vui', 'Đóng kín mọi cửa sổ', 'Suốt ngày ngồi buồn rầu'], 'answer_idx': 0},
        {'q_zh': '课文四说生活中缺少的是什么？', 'q_vi': 'Bài khóa 4 nói cuộc sống thiếu điều gì?', 'options_zh': ['缺少贵重的礼物', '缺少漂亮的风景', '缺少发现美的眼睛'], 'options_vi': ['Thiếu quà tặng đắt tiền', 'Thiếu phong cảnh đẹp', 'Thiếu đôi mắt phát hiện ra cái đẹp'], 'answer_idx': 2},
    ],
    'u8_p2': [
        {'q_zh': '根据课文五，哪种颜色容易让人感到舒服、安静下来？', 'q_vi': 'Theo Bài khóa 5, màu nào dễ khiến người ta thoải mái, bình tĩnh lại?', 'options_zh': ['蓝色', '红色', '黑色'], 'options_vi': ['Màu xanh dương', 'Màu đỏ', 'Màu đen'], 'answer_idx': 0},
        {'q_zh': '喜欢穿白色衣服的女孩子通常有什么性格特点？', 'q_vi': 'Bạn gái thích mặc đồ trắng thường có tính cách gì?', 'options_zh': ['性格非常伤心难过', '性格比较阳光，生活态度积极向上', '性格比较害羞安静'], 'options_vi': ['Tính cách hay buồn bã', 'Tính cách tươi vui lạc quan, thái độ sống tích cực', 'Tính cách rụt rè ít nói'], 'answer_idx': 1},
    ],
    # Unit 9 (10 official-aligned questions, 2 per Kewen — balanced A/B/C)
    'u9_d1': [
        {'q_zh': '孙月减肥一个月轻了多少？最后她把饼干和巧克力怎么处理了？', 'q_vi': 'Tôn Nguyệt giảm cân 1 tháng nhẹ mấy ký? Cuối cùng cô xử lý chỗ bánh thế nào?', 'options_zh': ['只轻了一公斤；全送给王静了', '轻了五公斤；全吃完了', '没轻；扔掉了'], 'options_vi': ['Chỉ nhẹ 1kg; tặng hết cho Vương Tĩnh', 'Nhẹ 5kg; ăn hết sạch', 'Không giảm; vứt đi'], 'answer_idx': 0},
        {'q_zh': '王静认为怎样才能减肥成功？', 'q_vi': 'Vương Tĩnh cho rằng làm sao mới giảm cân thành công?', 'options_zh': ['少吃多运动，而且要坚持才会慢慢有效果', '一个月不吃任何东西', '多吃饼干和巧克力'], 'options_vi': ['Ăn ít tập nhiều và phải kiên trì mới có hiệu quả dần', 'Nhịn ăn hoàn toàn một tháng', 'Ăn thêm bánh quy sô-cô-la'], 'answer_idx': 0},
    ],
    'u9_d_k2': [
        {'q_zh': '张远能多次拿国际网球大奖的秘诀是什么？', 'q_vi': 'Bí quyết giúp Trương Viễn giành nhiều giải quần vợt quốc tế là gì?', 'options_zh': ['天生比别人聪明不用练', '不管春夏秋冬，练习从来没有休息过一天', '运气一直很好'], 'options_vi': ['Bẩm sinh thông minh khỏi cần tập', 'Bất kể 4 mùa, chưa từng nghỉ tập một ngày nào', 'May mắn luôn mỉm cười'], 'answer_idx': 1},
        {'q_zh': '李进听完张远的话，觉得自己以前没注意到什么？', 'q_vi': 'Nghe Trương Viễn kể xong, Lý Tiến thấy trước đây mình chưa chú ý điều gì?', 'options_zh': ['没注意到张远拿过多少奖', '没注意到张远成功前留下的汗水', '没注意到张远喜欢什么运动'], 'options_vi': ['Không biết cậu ấy đạt bao nhiêu giải', 'Chưa chú ý tới giọt mồ hôi trước khi thành công', 'Không biết cậu ấy thích môn gì'], 'answer_idx': 1},
    ],
    'u9_d2': [
        {'q_zh': '王红毕业后放弃了什么工作，后来成了什么？', 'q_vi': 'Sau khi tốt nghiệp Vương Hồng bỏ nghề gì và sau đó trở thành ai?', 'options_zh': ['放弃了老师工作，成为网球教练', '放弃了律师工作，成为有名的作家', '放弃了翻译工作，成为经理'], 'options_vi': ['Bỏ nghề giáo, làm HLV tennis', 'Bỏ nghề luật sư, trở thành nhà văn nổi tiếng', 'Bỏ nghề phiên dịch, làm giám đốc'], 'answer_idx': 1},
        {'q_zh': '小林认为人们怎样能更容易取得成功？', 'q_vi': 'Tiểu Lâm cho rằng làm sao người ta dễ thành công hơn?', 'options_zh': ['找到正确的方法，再加上自己的努力', '什么事都不要放弃', '靠运气不用努力'], 'options_vi': ['Tìm đúng phương pháp cộng thêm nỗ lực bản thân', 'Chuyện gì cũng không được bỏ', 'Dựa vào may mắn không cần cố'], 'answer_idx': 0},
    ],
    'u9_p1': [
        {'q_zh': '为什么短文说不要太看重结果？', 'q_vi': 'Vì sao đoạn văn nói đừng quá đặt nặng kết quả?', 'options_zh': ['只要不关心结果就会变有钱', '太看重结果会带来压力，努力的过程中已学到很多', '失败了什么也没用'], 'options_vi': ['Chỉ cần mặc kệ kết quả sẽ giàu', 'Đặt nặng kết quả gây áp lực, quá trình nỗ lực đã giúp ta học được nhiều', 'Thất bại chẳng ích gì'], 'answer_idx': 1},
        {'q_zh': '只要我们真正努力过了，即使失败也没关系的原因是什么？', 'q_vi': 'Vì sao chỉ cần ta đã thật sự cố gắng rồi thì dù thất bại cũng học được nhiều?', 'options_zh': ['因为很快就会有人帮忙成功', '因为失败的人不用负责任', '因为在努力的过程中，已经学到了很多东西'], 'options_vi': ['Vì sẽ có người làm giúp ngay', 'Vì người thất bại không phải chịu trách nhiệm', 'Vì trong quá trình nỗ lực ta đã học được rất nhiều điều'], 'answer_idx': 2},
    ],
    'u9_p2': [
        {'q_zh': '成功的人遇到困难和普通人有什么不同？', 'q_vi': 'Khi gặp khó khăn, người thành công khác người thường ở điểm nào?', 'options_zh': ['想办法解决，并认真总结失败经验', '遇到困难就选择放弃', '假装没有看到困难'], 'options_vi': ['Tìm cách giải quyết và nghiêm túc đúc kết kinh nghiệm từ thất bại', 'Gặp khó là bỏ cuộc ngay', 'Giả vờ không thấy khó khăn'], 'answer_idx': 0},
        {'q_zh': '“阳光总在风雨后”想告诉我们什么道理？', 'q_vi': 'Câu “阳光总在风雨后” muốn nhắn nhủ bài học gì?', 'options_zh': ['成功的人从来不会遇到困难', '下雨天不要出门散步', '经历困难并勇敢面对，才能见到成功和彩虹'], 'options_vi': ['Người thành công không bao giờ gặp khó', 'Trời mưa đừng ra ngoài đi dạo', 'Trải qua khó khăn và dũng cảm đối mặt mới thấy thành công và cầu vồng'], 'answer_idx': 2},
    ],
    # Unit 10 (10 official-aligned questions, 2 per Kewen — balanced A/B/C)
    'u10_d1': [
        {'q_zh': '王静虽然又忙又辛苦，但为什么还是觉得很幸福？', 'q_vi': 'Vương Tĩnh tuy bận rộn vất vả nhưng vì sao vẫn thấy rất hạnh phúc?', 'options_zh': ['她马上要去旅游一个月', '有母亲和孩子陪伴，让她有了努力的方向', '她刚换了一份轻松的工作'], 'options_vi': ['Cô sắp đi du lịch một tháng', 'Có mẹ và con bên cạnh, cho cô phương hướng cố gắng', 'Cô mới đổi việc nhàn'], 'answer_idx': 1},
        {'q_zh': '孙月为什么邀请王静礼拜天去逛街？', 'q_vi': 'Vì sao Tôn Nguyệt rủ Vương Tĩnh Chủ nhật đi dạo phố?', 'options_zh': ['想给自己买新冰箱', '想给丈夫买个生日礼物', '想去公司参加面试'], 'options_vi': ['Muốn mua tủ lạnh mới', 'Muốn mua quà sinh nhật cho chồng', 'Muốn đi phỏng vấn ở công ty'], 'answer_idx': 1},
    ],
    'u10_d_k2': [
        {'q_zh': '李老师为什么说高老师其实也很幸福？', 'q_vi': 'Vì sao thầy Lý nói cô Cao thật ra cũng rất hạnh phúc?', 'options_zh': ['女儿漂亮又优秀，硕士毕业后当翻译并懂事送礼物', '高老师刚当上教授', '高老师刚买了一套大房子'], 'options_vi': ['Con gái xinh đẹp ưu tú, tốt nghiệp thạc sĩ làm phiên dịch và hiếu thảo tặng quà', 'Cô Cao mới làm giáo sư', 'Cô Cao mới mua nhà to'], 'answer_idx': 0},
        {'q_zh': '高老师的女儿刚拿到第一个月工资时做了什么？', 'q_vi': 'Con gái cô Cao đã làm gì khi mới nhận tháng lương đầu tiên?', 'options_zh': ['马上把钱全部存进银行', '一个人出国旅游去了', '兴奋地拉着父母去商场买礼物'], 'options_vi': ['Gửi hết tiền vào ngân hàng ngay', 'Đi du lịch nước ngoài một mình', 'Phấn khởi kéo bố mẹ ra trung tâm mua quà'], 'answer_idx': 2},
    ],
    'u10_d2': [
        {'q_zh': '在小雨看来，选择职业时什么才是关键？', 'q_vi': 'Theo Tiểu Vũ, điều gì mới là then chốt khi chọn nghề nghiệp?', 'options_zh': ['赚钱多少最重要', '兴趣才是关键', '工作时间越短越好'], 'options_vi': ['Kiếm bao nhiêu tiền quan trọng nhất', 'Sở thích mới là then chốt', 'Giờ làm càng ngắn càng tốt'], 'answer_idx': 1},
        {'q_zh': '小雨觉得什么样的日常场景就很幸福？', 'q_vi': 'Tiểu Vũ cảm thấy khung cảnh đời thường nào đã rất hạnh phúc rồi?', 'options_zh': ['只看工资不关心健康', '每天买很多最贵的名牌衣服', '下班洗热水澡，躺床上看书听音乐困了就睡'], 'options_vi': ['Chỉ nhìn lương không quan tâm sức khỏe', 'Ngày nào cũng mua đồ hiệu đắt tiền', 'Tan làm tắm nước nóng, nằm đọc sách nghe nhạc buồn ngủ thì ngủ'], 'answer_idx': 2},
    ],
    'u10_p1': [
        {'q_zh': '根据课文四，为什么说“有钱不一定幸福，没钱也很难幸福”？', 'q_vi': 'Theo Bài khóa 4, vì sao nói “có tiền chưa chắc hạnh phúc, không tiền cũng khó hạnh phúc”?', 'options_zh': ['时间感情买不到；缺钱生病时连健康都难保证', '富人都喜欢当穷人', '钱可以买到所有东西'], 'options_vi': ['Thời gian tình cảm không mua được; thiếu tiền ốm đau khó đảm bảo sức khỏe', 'Người giàu đều thích nghèo', 'Tiền mua được mọi thứ'], 'answer_idx': 0},
        {'q_zh': '下面哪件事是短文提到的“不能用钱买到的东西”？', 'q_vi': 'Điều nào dưới đây đoạn văn nêu là thứ “không thể mua bằng tiền”?', 'options_zh': ['好手机和好汽车', '大房子和漂亮衣服', '时间、感情、生活经历'], 'options_vi': ['Điện thoại xịn và ô tô đẹp', 'Nhà to và quần áo đẹp', 'Thời gian, tình cảm, trải nghiệm sống'], 'answer_idx': 2},
    ],
    'u10_p2': [
        {'q_zh': '课文五说“小时候的幸福”和“长大后的幸福”分别是什么？', 'q_vi': 'Bài khóa 5 nói hạnh phúc thuở nhỏ và khi lớn lên lần lượt là gì?', 'options_zh': ['小时候是赚钱，长大后是吃糖', '小时候是一件东西，长大后是一种态度', '幸福有一个标准答案'], 'options_vi': ['Nhỏ là kiếm tiền, lớn là ăn kẹo', 'Thuở nhỏ là một món đồ, lớn lên là một thái độ sống', 'Hạnh phúc có một đáp án chuẩn'], 'answer_idx': 1},
        {'q_zh': '根据课文五，怎样才能发现属于自己的幸福？', 'q_vi': 'Theo Bài khóa 5, làm sao để tìm thấy hạnh phúc của riêng mình?', 'options_zh': ['只要用心去找，就一定能发现它', '照搬别人唯一的标准答案', '工资一定要越来越高'], 'options_vi': ['Chỉ cần để tâm tìm kiếm nhất định sẽ thấy', 'Sao chép đáp án chuẩn duy nhất của người khác', 'Lương bắt buộc phải ngày càng cao'], 'answer_idx': 0},
    ],
}

# Official Textbook Sections: 热身 (Warmup) + 扩展·词语搭配 (Collocations) + 文化 (Culture) for Units 1..10
UNIT_EXTRAS = {
    1: {
        "warmup": {
            "prompt_vi": "Khởi động (热身): Ghép từ khóa chủ đề Tình yêu & Tính cách với ngữ cảnh đúng trong sách",
            "prompt_zh": "热身：将本课核心词语与对应的生活情境连线匹配",
            "pairs": [
                {"word": "浪漫", "py": "làngmàn", "match_vi": "Tặng hoa, ngắm sao hoặc để đèn chờ cơm tối khi về muộn", "match_zh": "送鲜花、看星星，或加班晚归时家里亮着的一盏灯"},
                {"word": "印象", "py": "yìnxiàng", "match_vi": "Cảm nhận sâu sắc để lại trong lòng khi mới quen một người", "match_zh": "第一次见面或某件事留在心里的深刻感觉"},
                {"word": "幽默", "py": "yōumò", "match_vi": "Nói chuyện dí dỏm, chuyện bình thường kể ra cũng thấy vui", "match_zh": "说话风趣，普通的小事也能说得很有意思"},
                {"word": "缺点", "py": "quēdiǎn", "match_vi": "Điểm chưa hoàn hảo của đối phương cần học cách bao dung", "match_zh": "每个人身上不够完美的地方，共同生活需要互相接受"},
            ],
            "discuss_zh": ["在你看来，两个人在一起最重要的是什么？", "你喜欢什么样性格的朋友或伴侣？"],
            "discuss_vi": ["Theo bạn, hai người ở bên nhau điều gì là quan trọng nhất?", "Bạn thích người bạn hoặc bạn đời có tính cách như thế nào?"],
        },
        "collocations": [
            {"head": "印象", "phrases": [{"zh": "留印象", "py": "liú yìnxiàng", "vi": "để lại ấn tượng"}, {"zh": "印象很深", "py": "yìnxiàng hěn shēn", "vi": "ấn tượng rất sâu sắc"}, {"zh": "好印象", "py": "hǎo yìnxiàng", "vi": "ấn tượng tốt"}]},
            {"head": "性格", "phrases": [{"zh": "性格合适", "py": "xìnggé héshì", "vi": "tính cách phù hợp"}, {"zh": "性格幽默", "py": "xìnggé yōumò", "vi": "tính tình hài hước"}, {"zh": "了解性格", "py": "liǎojiě xìnggé", "vi": "hiểu rõ tính cách"}]},
            {"head": "共同", "phrases": [{"zh": "共同爱好", "py": "gòngtóng àihào", "vi": "sở thích chung"}, {"zh": "共同生活", "py": "gòngtóng shēnghuó", "vi": "chung sống cùng nhau"}, {"zh": "共同努力", "py": "gòngtóng nǔlì", "vi": "cùng nhau nỗ lực"}]},
            {"head": "接受", "phrases": [{"zh": "接受缺点", "py": "jiēshòu quēdiǎn", "vi": "chấp nhận khuyết điểm"}, {"zh": "接受意见", "py": "jiēshòu yìjiàn", "vi": "tiếp thu ý kiến"}, {"zh": "接受礼物", "py": "jiēshòu lǐwù", "vi": "nhận món quà"}]},
        ],
        "culture": {
            "title_zh": "文化 · 中国的传统节日——七夕节",
            "title_vi": "Văn hóa · Lễ Thất Tịch (七夕节) — Ngày lễ tình nhân truyền thống Trung Quốc",
            "sentences": [
                {"zh": "农历七月初七是中国传统的“七夕节”，也常被现代人称为“中国情人节”。", "py": "Nónglì qīyuè chūqī shì Zhōngguó chuántǒng de “Qīxījié”, yě cháng bèi xiàndàirén chēngwéi “Zhōngguó Qíngrénjié”.", "vi": "Mùng 7 tháng 7 âm lịch là Lễ Thất Tịch truyền thống của Trung Quốc, ngày nay thường được gọi là Ngày lễ tình nhân Trung Hoa."},
                {"zh": "这个节日源于牛郎和织女的美丽传说：两人深深相爱，每年七月初七喜鹊会在银河上搭起鹊桥让他们相会。", "py": "Zhè gè jiérì yuányú Niúláng hé Zhīnǚ de měilì chuánshuō: liǎng rén shēnshēn xiāng'ài, měinián qīyuè chūqī xǐquè huì zài Yínhé shàng dāqǐ quèqiáo ràng tāmen xiānghuì.", "vi": "Ngày lễ bắt nguồn từ truyền thuyết Ngưu Lang – Chức Nữ yêu nhau sâu nặng, mỗi năm chim khách bắc cầu Ô Thước qua sông Ngân Hà để hai người gặp lại."},
                {"zh": "如今每到七夕，中国的年轻情侣会互送礼物、一起吃晚餐，表达对长久幸福爱情的心愿。", "py": "Rújīn měi dào Qīxī, Zhōngguó de niánqīng qínglǚ huì hùsòng lǐwù, yīqǐ chī wǎncān, biǎodá duì chángjiǔ xìngfú àiqíng de xīnyuàn.", "vi": "Ngày nay mỗi dịp Thất Tịch, các cặp đôi trẻ thường tặng quà và ăn tối cùng nhau, gửi gắm ước nguyện về tình yêu bền lâu hạnh phúc."}
            ],
        },
    },
    2: {
        "warmup": {
            "prompt_vi": "Khởi động (热身): Ghép từ khóa Tình bạn & Giao tiếp với tình huống thực tế",
            "prompt_zh": "热身：将交友与聚会相关的核心词与情境匹配",
            "pairs": [
                {"word": "聚会", "py": "jùhuì", "match_vi": "Bạn học cũ lâu năm hẹn gặp mặt ăn uống trò chuyện", "match_zh": "毕业多年的老同学约在周末一起吃饭聊天"},
                {"word": "联系", "py": "liánxì", "match_vi": "Gọi điện, nhắn tin hỏi thăm nhau dù ở xa", "match_zh": "平时发短信或打电话问候朋友近况"},
                {"word": "适应", "py": "shìyìng", "match_vi": "Quen dần với thành phố mới, công việc mới", "match_zh": "慢慢习惯陌生的城市环境与新工作节奏"},
                {"word": "友谊", "py": "yǒuyì", "match_vi": "Tình cảm gắn bó, sẵn sàng giúp đỡ khi bạn gặp khó khăn", "match_zh": "朋友之间互相理解、在困难时无私支持的情谊"},
            ],
            "discuss_zh": ["你和老同学平时怎么保持联系？", "你觉得什么样的人才是“真正的朋友”？"],
            "discuss_vi": ["Bạn và bạn học cũ thường giữ liên lạc với nhau bằng cách nào?", "Theo bạn người như thế nào mới là “người bạn chân chính”?"],
        },
        "collocations": [
            {"head": "适应", "phrases": [{"zh": "适应环境", "py": "shìyìng huánjìng", "vi": "thích nghi môi trường"}, {"zh": "适应气候", "py": "shìyìng qìhòu", "vi": "quen với khí hậu"}, {"zh": "适应生活", "py": "shìyìng shēnghuó", "vi": "thích nghi cuộc sống"}]},
            {"head": "交", "phrases": [{"zh": "交朋友", "py": "jiāo péngyou", "vi": "kết bạn"}, {"zh": "交学费", "py": "jiāo xuéfèi", "vi": "nộp học phí"}, {"zh": "交给经理", "py": "jiāogěi jīnglǐ", "vi": "bàn giao cho giám đốc"}]},
            {"head": "脾气", "phrases": [{"zh": "发脾气", "py": "fā píqi", "vi": "nổi nóng, cáu gắt"}, {"zh": "脾气好", "py": "píqi hǎo", "vi": "tính tình hiền hòa"}, {"zh": "脾气急", "py": "píqi jí", "vi": "tính nóng vội"}]},
            {"head": "联系", "phrases": [{"zh": "保持联系", "py": "bǎochí liánxì", "vi": "giữ liên lạc"}, {"zh": "发短信联系", "py": "fā duǎnxìn liánxì", "vi": "nhắn tin liên hệ"}, {"zh": "失去联系", "py": "shīqù liánxì", "vi": "mất liên lạc"}]},
        ],
        "culture": {
            "title_zh": "文化 · 中国人的交友观——“在家靠父母，出门靠朋友”",
            "title_vi": "Văn hóa · Quan niệm kết giao: “Ở nhà nhờ cha mẹ, ra đường cậy bạn bè”",
            "sentences": [
                {"zh": "中国人常说“在家靠父母，出门靠朋友”，这句话体现了友谊在中国人心中的重要地位。", "py": "Zhōngguórén cháng shuō “zàijiā kào fùmǔ, chūmén kào péngyou”, zhè jù huà tǐxiàn le yǒuyì zài Zhōngguórén xīnzhōng de zhòngyào dìwèi.", "vi": "Người Trung Quốc hay nói “Ở nhà nhờ cha mẹ, ra ngoài cậy bạn bè”, thể hiện vị trí quan trọng của tình bạn trong văn hóa truyền thống."},
                {"zh": "古人还把真正知心的好朋友称为“知音”，意思是能听懂你心里话、理解你志向的人。", "py": "Gǔrén hái bǎ zhēnzhèng zhīxīn de hǎo péngyou chēngwéi “zhīyīn”, yìsi shì néng tīngdǒng nǐ xīnlǐhuà, lǐjiě nǐ zhìxiàng de rén.", "vi": "Người xưa còn gọi bạn tri kỷ là “tri âm” — người hiểu được tiếng lòng và chí hướng của mình."},
                {"zh": "在现代社会，无论是同学聚会还是日常互助，“有福同享，有难同当”依然是中国人最看重的交友标准。", "py": "Zài xiàndài shèhuì, wúlùn shì tóngxué jùhuì háishì rìcháng hùzhù, “yǒufú tóngxiǎng, yǒunàn tóngdāng” yīrán shì Zhōngguórén zuì kànzhòng de jiāoyǒu biāozhǔn.", "vi": "Trong xã hội hiện đại, “có phúc cùng hưởng, có họa cùng chia” vẫn là chuẩn mực kết giao được trân trọng nhất."}
            ],
        },
    },
    3: {
        "warmup": {
            "prompt_vi": "Khởi động (热身): Ghép từ khóa Tuyển dụng & Phỏng vấn với ý nghĩa chuẩn",
            "prompt_zh": "热身：将求职与面试场景中的核心词与说明匹配",
            "pairs": [
                {"word": "应聘", "py": "yìngpìn", "match_vi": "Nộp hồ sơ ứng tuyển vào vị trí công ty đang đăng tuyển", "match_zh": "看到公司招聘广告后投递简历申请职位"},
                {"word": "符合", "py": "fúhé", "match_vi": "Chuyên ngành và năng lực đáp ứng đúng yêu cầu đề ra", "match_zh": "专业、经验与公司的招聘条件完全一致"},
                {"word": "紧张", "py": "jǐnzhāng", "match_vi": "Hồi hộp lo lắng khi lần đầu bước vào phòng phỏng vấn", "match_zh": "第一次参加正式面试时心里不安、心跳加快"},
                {"word": "负责", "py": "fùzé", "match_vi": "Đảm nhận công việc đến nơi đến chốn, đáng tin cậy", "match_zh": "认真承担自己的工作任务并做好每一个细节"},
            ],
            "discuss_zh": ["你第一次参加面试时紧张吗？", "去面试以前应该做哪些准备？"],
            "discuss_vi": ["Lần đầu đi phỏng vấn bạn có hồi hộp không?", "Trước khi đi phỏng vấn cần chuẩn bị những gì?"],
        },
        "collocations": [
            {"head": "提供", "phrases": [{"zh": "提供机会", "py": "tígōng jīhuì", "vi": "cung cấp cơ hội"}, {"zh": "提供材料", "py": "tígōng cáiliào", "vi": "cung cấp tài liệu"}, {"zh": "提供服务", "py": "tígōng fúwù", "vi": "cung cấp dịch vụ"}]},
            {"head": "符合", "phrases": [{"zh": "符合要求", "py": "fúhé yāoqiú", "vi": "đáp ứng yêu cầu"}, {"zh": "符合标准", "py": "fúhé biāozhǔn", "vi": "đạt tiêu chuẩn"}, {"zh": "符合条件", "py": "fúhé tiáojiàn", "vi": "phù hợp điều kiện"}]},
            {"head": "负责", "phrases": [{"zh": "负责招聘", "py": "fùzé zhāopìn", "vi": "phụ trách tuyển dụng"}, {"zh": "认真负责", "py": "rènzhēn fùzé", "vi": "nghiêm túc trách nhiệm"}, {"zh": "对工作负责", "py": "duì gōngzuò fùzé", "vi": "có trách nhiệm với việc"}]},
            {"head": "通知", "phrases": [{"zh": "通知结果", "py": "tōngzhī jiéguǒ", "vi": "thông báo kết quả"}, {"zh": "接到通知", "py": "jiēdào tōngzhī", "vi": "nhận được thông báo"}, {"zh": "提前通知", "py": "tíqián tōngzhī", "vi": "báo trước"}]},
        ],
        "culture": {
            "title_zh": "文化 · 中国的传统正装——中山装与旗袍",
            "title_vi": "Văn hóa · Trang phục lịch sự truyền thống — Trung Sơn trang & Sườn xám",
            "sentences": [
                {"zh": "在重要场合或正式会面时，得体的服装往往能给人留下端庄自信的第一印象。", "py": "Zài zhòngyào chǎnghé huò zhèngshì huìmiàn shí, détǐ de fúzhuāng wǎngwǎng néng gěi rén liúxià duānzhuāng zìxìn de dì yī yìnxiàng.", "vi": "Trong những dịp trang trọng hay gặp gỡ chính thức, trang phục chỉnh tề luôn để lại ấn tượng đầu tiên đĩnh đạc và tự tin."},
                {"zh": "在中国，除了现代西装以外，男士代表性的传统正装是“中山装”，设计简洁庄重；女士则是“旗袍”，优雅大方地展现出东方女性的柔和美。", "py": "Zài Zhōngguó, chúle xiàndài xīzhuāng yǐwài, nánshì dàibiǎoxìng de chuántǒng zhèngzhuāng shì “Zhōngshānzhuāng”, shèjì jiǎnjié zhuāngzhòng; nǚshì zé shì “qípáo”, yōuyǎ dàfāng de zhǎnxiàn chū dōngfāng nǚxìng de róuhé měi.", "vi": "Ở Trung Quốc, ngoài âu phục hiện đại, lễ phục truyền thống tiêu biểu của nam là Trung Sơn trang trang nghiêm, còn của nữ là Sườn xám tôn lên vẻ thanh lịch dịu dàng."},
                {"zh": "如今在外交礼仪、婚礼庆典或文化节日中，中山装和旗袍依然深受人们喜爱。", "py": "Rújīn zài wàijiāo lǐyí, hūnlǐ qìngdiǎn huò wénhuà jiérì zhōng, Zhōngshānzhuāng hé qípáo yīrán shēnshòu rénmen xǐ'ài.", "vi": "Ngày nay trong nghi lễ ngoại giao, đám cưới hay lễ hội văn hóa, Trung Sơn trang và Sườn xám vẫn rất được yêu chuộng."}
            ],
        },
    },
    4: {
        "warmup": {
            "prompt_vi": "Khởi động (热身): Ghép từ khóa Công việc & Sự nghiệp với mô tả đúng",
            "prompt_zh": "热身：将职场成长相关的核心词语与含义连线",
            "pairs": [
                {"word": "积累", "py": "jīlěi", "match_vi": "Tích góp từng chút kinh nghiệm và kiến thức qua năm tháng", "match_zh": "在日常工作中一点一滴地收集经验与知识"},
                {"word": "按照", "py": "ànzhào", "match_vi": "Thực hiện công việc đúng theo kế hoạch hoặc quy định", "match_zh": "根据原有的计划、要求或标准去做事"},
                {"word": "调查", "py": "diàochá", "match_vi": "Tìm hiểu, thu thập số liệu thực tế về thị trường/khách hàng", "match_zh": "为了了解市场情况而收集数据与意见"},
                {"word": "态度", "py": "tàidù", "match_vi": "Sự nghiêm túc, chủ động đối với nhiệm vụ được giao", "match_zh": "对待工作是否认真、积极的看法与表现"},
            ],
            "discuss_zh": ["刚毕业找工作时，收入和经验哪个更重要？", "怎样才能提前完成工作计划？"],
            "discuss_vi": ["Mới ra trường tìm việc thì thu nhập hay kinh nghiệm quan trọng hơn?", "Làm thế nào để hoàn thành kế hoạch công việc sớm hơn dự kiến?"],
        },
        "collocations": [
            {"head": "经验", "phrases": [{"zh": "积累经验", "py": "jīlěi jīngyàn", "vi": "tích lũy kinh nghiệm"}, {"zh": "经验丰富", "py": "jīngyàn fēngfù", "vi": "kinh nghiệm phong phú"}, {"zh": "总结经验", "py": "zǒngjié jīngyàn", "vi": "tổng kết kinh nghiệm"}]},
            {"head": "按照", "phrases": [{"zh": "按照计划", "py": "ànzhào jìhuà", "vi": "theo đúng kế hoạch"}, {"zh": "按照要求", "py": "ànzhào yāoqiú", "vi": "theo yêu cầu"}, {"zh": "按照规定", "py": "ànzhào guīdìng", "vi": "theo quy định"}]},
            {"head": "保证", "phrases": [{"zh": "保证完成", "py": "bǎozhèng wánchéng", "vi": "đảm bảo hoàn thành"}, {"zh": "保证质量", "py": "bǎozhèng zhìliàng", "vi": "đảm bảo chất lượng"}, {"zh": "有保证", "py": "yǒu bǎozhèng", "vi": "có sự bảo đảm"}]},
            {"head": "责任", "phrases": [{"zh": "承担责任", "py": "chéngdān zérèn", "vi": "gánh vác trách nhiệm"}, {"zh": "有责任心", "py": "yǒu zérènxīn", "vi": "có tinh thần trách nhiệm"}, {"zh": "重大责任", "py": "zhòngdà zérèn", "vi": "trách nhiệm lớn"}]},
        ],
        "culture": {
            "title_zh": "文化 · 中国人的财富观——“君子爱财，取之有道”",
            "title_vi": "Văn hóa · Quan niệm tiền tài: “Quân tử yêu tài lộc, kiếm tiền đúng đạo lý”",
            "sentences": [
                {"zh": "中国古话常说“君子爱财，取之有道”，意思是追求财富很正常，但应当通过诚实劳动和正当方法去获得。", "py": "Zhōngguó gǔhuà cháng shuō “jūnzǐ ài cái, qǔ zhī yǒu dào”, yìsi shì zhuīqiú cáifù hěn zhèngcháng, dàn yīngdāng tōngguò chéngshí láodòng hé zhèngdàng fāngfǎ qù huòdé.", "vi": "Tục ngữ Trung Hoa có câu “Quân tử ái tài, thủ chi hữu đạo” — mưu cầu tài lộc là chính đáng nhưng phải bằng lao động trung thực và phương pháp đúng đắn."},
                {"zh": "同时，传统文化也强调“厚积薄发”，鼓励年轻人在事业初期耐心学习本领、打好基础，不要急于求成。", "py": "Tóngshí, chuántǒng wénhuà yě qiángdiào “hòujī-bófā”, gǔlì niánqīngrén zài shìyè chūqī nàixīn xuéxí běnlǐng, dǎhǎo jīchǔ, búyào jíyúqiúchéng.", "vi": "Đồng thời văn hóa truyền thống đề cao “tích lũy dày mới bứt phá mạnh”, khuyên người trẻ kiên nhẫn rèn kỹ năng, xây nền tảng vững thay vì nóng vội."},
                {"zh": "如今越来越多的职场人也更加注重工作收入与身心健康、家庭生活的平衡。", "py": "Rújīn yuèláiyuè duō de zhíchǎngrén yě gèngjiā zhùzhòng gōngzuò shōurù yǔ shēnxīn jiànkāng, jiātíng shēnghuó de pínghéng.", "vi": "Ngày nay người đi làm càng chú trọng cân bằng giữa thu nhập với sức khỏe và gia đình."}
            ],
        },
    },
    5: {
        "warmup": {
            "prompt_vi": "Khởi động (热身): Ghép từ khóa Mua sắm & Tiêu dùng với tình huống đúng",
            "prompt_zh": "热身：将购物与理性消费关键词与情境匹配",
            "pairs": [
                {"word": "打折", "py": "dǎzhé", "match_vi": "Cửa hàng giảm giá 20%–50% nhân dịp lễ hoặc cuối mùa", "match_zh": "商场在节日或换季时降低商品价格促销"},
                {"word": "顺便", "py": "shùnbiàn", "match_vi": "Nhân tiện trên đường đi siêu thị ghé làm luôn việc khác", "match_zh": "做一件事的时候方便捎带着做另一件事"},
                {"word": "浪费", "py": "làngfèi", "match_vi": "Mua đồ giảm giá về chất đầy tủ nhưng chẳng bao giờ dùng", "match_zh": "买了很多不需要的东西放在家里一次也不用"},
                {"word": "实际", "py": "shíjì", "match_vi": "Xem xét công dụng thật sự trong đời sống hằng ngày", "match_zh": "符合日常生活真正需要，不追求虚荣外表"},
            ],
            "discuss_zh": ["商场打折的时候你会买很多东西吗？", "你平时喜欢去商场买东西还是网上购物？为什么？"],
            "discuss_vi": ["Khi trung tâm thương mại giảm giá bạn có hay mua nhiều đồ không?", "Bạn thích mua trực tiếp ở cửa hàng hay mua sắm online hơn? Vì sao?"],
        },
        "collocations": [
            {"head": "打折", "phrases": [{"zh": "打八折", "py": "dǎ bā zhé", "vi": "giảm còn 80% (giảm 20%)"}, {"zh": "打折活动", "py": "dǎzhé huódòng", "vi": "chương trình giảm giá"}, {"zh": "质量不打折", "py": "zhìliàng bù dǎzhé", "vi": "chất lượng không giảm"}]},
            {"head": "考虑", "phrases": [{"zh": "考虑清楚", "py": "kǎolǜ qīngchu", "vi": "cân nhắc kỹ càng"}, {"zh": "考虑问题", "py": "kǎolǜ wèntí", "vi": "suy xét vấn đề"}, {"zh": "为别人考虑", "py": "wèi biérén kǎolǜ", "vi": "nghĩ cho người khác"}]},
            {"head": "标准", "phrases": [{"zh": "符合标准", "py": "fúhé biāozhǔn", "vi": "đạt tiêu chuẩn"}, {"zh": "降低标准", "py": "jiàngdī biāozhǔn", "vi": "hạ tiêu chuẩn"}, {"zh": "生活标准", "py": "shēnghuó biāozhǔn", "vi": "mức chuẩn sống"}]},
            {"head": "流行", "phrases": [{"zh": "流行歌曲", "py": "liúxíng gēqǔ", "vi": "nhạc trẻ thịnh hành"}, {"zh": "十分流行", "py": "shífēn liúxíng", "vi": "vô cùng thịnh hành"}, {"zh": "流行颜色", "py": "liúxíng yánsè", "vi": "màu sắc đang mốt"}]},
        ],
        "culture": {
            "title_zh": "文化 · 当代中国人的移动支付与理性网购",
            "title_vi": "Văn hóa · Thanh toán di động & Thói quen mua sắm thông minh tại Trung Quốc",
            "sentences": [
                {"zh": "注意中文里“打八折”的意思是按原价的百分之八十付款（即便宜百分之二十），这和越南语说“giảm 20%”顺序正好相反！", "py": "Zhùyì Zhōngwén lǐ “dǎ bā zhé” de yìsi shì àn yuánjià de bǎifēnzhī bāshí fùkuǎn (jí piányi bǎifēnzhī èrshí), zhè hé Yuènányǔ shuō “giảm 20%” shùnxù zhènghǎo xiāngfǎn!", "vi": "Lưu ý cực quan trọng: Trong tiếng Trung “打八折” nghĩa là trả 80% giá gốc (tức giảm 20%), ngược cách nói phần trăm với tiếng Việt!"},
                {"zh": "近年来，电子商务与手机扫码支付在中国普及到每一个角落，出门几乎不需要带现金。", "py": "Jìnnián lái, diànzǐ shāngwù yǔ shǒujī sǎomǎ zhīfù zài Zhōngguó pǔjí dào měi yī gè jiǎoluò, chūmén jīhū bù xūyào dài xiànjīn.", "vi": "Những năm gần đây, thương mại điện tử và quét mã thanh toán trên điện thoại phổ biến khắp nơi tại Trung Quốc, ra đường hầu như không cần mang tiền mặt."},
                {"zh": "面对“双十一”等大型促销节，越来越多年轻人也从冲动消费转向“只买对的，不买贵的”环保理性消费。", "py": "Miànduì “Shuāng Shíyī” děng dàxíng cùxiāojié, yuèláiyuè duō niánqīngrén yě cóng chōngdòng xiāofèi zhuǎnxiàng “zhǐ mǎi duì de, bù mǎi guì de” huánbǎo lǐxìng xiāofèi.", "vi": "Trước các lễ hội săn sale lớn như 11/11, giới trẻ ngày càng chuyển từ mua sắm bốc đồng sang tiêu dùng xanh, thực tế và thông minh."}
            ],
        },
    },
    6: {
        "warmup": {
            "prompt_vi": "Khởi động (热身): Ghép từ khóa Chất lượng & Dịch vụ với giải thích đúng",
            "prompt_zh": "热身：将商品价格、质量与服务核心词配对",
            "pairs": [
                {"word": "值得", "py": "zhídé", "match_vi": "Xứng đáng bỏ tiền hoặc thời gian ra trải nghiệm", "match_zh": "花钱或花时间去做某件事很有价值、很划算"},
                {"word": "免费", "py": "miǎnfèi", "match_vi": "Được sửa chữa hoặc tặng kèm mà không tốn tiền", "match_zh": "不需要交钱就能享受保修或赠送服务"},
                {"word": "竟然", "py": "jìngrán", "match_vi": "Bất ngờ ngoài dự đoán (đi siêu thị mua nước ép lại quên đúng nước ép!)", "match_zh": "结果出乎意料、让人没想到"},
                {"word": "售货员", "py": "shòuhuòyuán", "match_vi": "Nhân viên tư vấn bán hàng trong siêu thị, cửa tiệm", "match_zh": "在商店或商场里为顾客介绍商品的工作人员"},
            ],
            "discuss_zh": ["你同意“一分钱一分货”这句话吗？", "买电子产品时，价格和售后服务哪个更重要？"],
            "discuss_vi": ["Bạn có đồng tình với câu “tiền nào của nấy” không?", "Khi mua đồ điện tử, giá bán hay chế độ bảo hành quan trọng hơn?"],
        },
        "collocations": [
            {"head": "值得", "phrases": [{"zh": "值得买", "py": "zhídé mǎi", "vi": "đáng mua"}, {"zh": "值得学习", "py": "zhídé xuéxí", "vi": "đáng học hỏi"}, {"zh": "值得信任", "py": "zhídé xìnrèn", "vi": "đáng tin cậy"}]},
            {"head": "举行", "phrases": [{"zh": "举行活动", "py": "jǔxíng huódòng", "vi": "tổ chức hoạt động"}, {"zh": "举行比赛", "py": "jǔxíng bǐsài", "vi": "tổ chức cuộc thi"}, {"zh": "举行婚礼", "py": "jǔxíng hūnlǐ", "vi": "tổ chức hôn lễ"}]},
            {"head": "支持", "phrases": [{"zh": "支持朋友", "py": "zhīchí péngyou", "vi": "ủng hộ bạn bè"}, {"zh": "长期支持", "py": "chángqī zhīchí", "vi": "ủng hộ lâu dài"}, {"zh": "互相支持", "py": "hùxiāng zhīchí", "vi": "ủng hộ lẫn nhau"}]},
            {"head": "放心", "phrases": [{"zh": "质量放心", "py": "zhìliàng fàngxīn", "vi": "yên tâm chất lượng"}, {"zh": "让人放心", "py": "ràng rén fàngxīn", "vi": "khiến người ta yên tâm"}, {"zh": "放心使用", "py": "fàngxīn shǐyòng", "vi": "an tâm sử dụng"}]},
        ],
        "culture": {
            "title_zh": "文化 · 中国商业俗语与老字号诚信文化",
            "title_vi": "Văn hóa · Tục ngữ “Tiền nào của nấy” & Chữ Tín của các hiệu buôn lâu đời",
            "sentences": [
                {"zh": "“一分钱，一分货”是中国民间流传最广的商业俗语，提醒人们好品质背后往往有真材实料与匠心成本。", "py": "“Yī fēn qián, yī fēn huò” shì Zhōngguó mínjiān liúchuán zuì guǎng de shāngyè súyǔ, tíxǐng rénmen hǎo pǐnzhì bèihòu wǎngwǎng yǒu zhēncái-shíliào yǔ jiàngxīn chéngběn.", "vi": "“Tiền nào của nấy” là câu tục ngữ thương mại phổ biến nhất Trung Quốc, nhắc rằng chất lượng tốt luôn đi liền với nguyên liệu thật và công sức chế tác."},
                {"zh": "在中国许多百年“老字号”店铺里，至今挂着“货真价实、童叟无欺”的牌匾，意思是商品实在，对老人小孩绝不欺骗。", "py": "Zài Zhōngguó xǔduō bǎinián “lǎozìhào” diànpù lǐ, zhìjīn guàzhe “huòzhēn-jiàshí, tóngsǒu-wúqī” de páibiǎn, yìsi shì shāngpǐn shízài, duì lǎorén xiǎohái jué bù qīpiàn.", "vi": "Ở nhiều cửa hiệu trăm năm tuổi (“Lão tự hiệu”), đến nay vẫn treo bức hoành “Hàng thật giá thật, trẻ nhỏ người già đều không lừa dối”."},
                {"zh": "讲求诚信与售后服务，正是中国传统商业文化代代相传的核心。", "py": "Jiǎngqiú chéngxìn yǔ shòuhòu fúwù, zhèngshì Zhōngguó chuántǒng shāngyè wénhuà dàidài xiāngchuán de héxīn.", "vi": "Đề cao chữ Tín và trách nhiệm hậu mãi chính là cốt lõi truyền đời của văn hóa kinh doanh Trung Hoa."}
            ],
        },
    },
    7: {
        "warmup": {
            "prompt_vi": "Khởi động (热身): Ghép từ khóa Sức khỏe & Thói quen sống lành mạnh",
            "prompt_zh": "热身：将健康养生与生活习惯词汇配对",
            "pairs": [
                {"word": "养成", "py": "yǎngchéng", "match_vi": "Rèn luyện dần thành thói quen tốt như ngủ sớm, tập thể dục", "match_zh": "通过长期坚持形成早睡早起、爱运动的好习惯"},
                {"word": "后悔", "py": "hòuhuǐ", "match_vi": "Tiếc nuối muộn màng vì trước đó không giữ gìn sức khỏe", "match_zh": "生病以后才懊恼以前没有好好照顾身体"},
                {"word": "气候", "py": "qìhòu", "match_vi": "Đặc điểm thời tiết hanh khô hoặc ẩm ướt của một vùng", "match_zh": "一个地区长期的天气特点，如北方冬天比较干燥"},
                {"word": "估计", "py": "gūjì", "match_vi": "Phán đoán nguyên nhân dựa trên triệu chứng hiện có", "match_zh": "根据已有情况进行推测和判断"},
            ],
            "discuss_zh": ["你平时有什么保持健康的好习惯？", "工作或学习压力大的时候，你怎么放松自己？"],
            "discuss_vi": ["Bình thường bạn có thói quen tốt nào để giữ gìn sức khỏe?", "Khi áp lực học tập hoặc công việc lớn, bạn thư giãn bằng cách nào?"],
        },
        "collocations": [
            {"head": "习惯", "phrases": [{"zh": "养成习惯", "py": "yǎngchéng xíguàn", "vi": "hình thành thói quen"}, {"zh": "好习惯", "py": "hǎo xíguàn", "vi": "thói quen tốt"}, {"zh": "生活习惯", "py": "shēnghuó xíguàn", "vi": "thói quen sinh hoạt"}]},
            {"head": "压力", "phrases": [{"zh": "减轻压力", "py": "jiǎnqīng yālì", "vi": "giảm bớt áp lực"}, {"zh": "工作压力", "py": "gōngzuò yālì", "vi": "áp lực công việc"}, {"zh": "压力很大", "py": "yālì hěn dà", "vi": "áp lực rất lớn"}]},
            {"head": "精神", "phrases": [{"zh": "很有精神", "py": "hěn yǒu jīngshén", "vi": "rất tỉnh táo, tràn sức sống"}, {"zh": "精神健康", "py": "jīngshén jiànkāng", "vi": "sức khỏe tinh thần"}, {"zh": "没精神", "py": "méi jīngshén", "vi": "uể oải, thiếu sức sống"}]},
            {"head": "锻炼", "phrases": [{"zh": "坚持锻炼", "py": "jiānchí duànliàn", "vi": "kiên trì rèn luyện"}, {"zh": "锻炼身体", "py": "duànliàn shēntǐ", "vi": "tập luyện thân thể"}, {"zh": "适当锻炼", "py": "shìdàng duànliàn", "vi": "tập luyện vừa sức"}]},
        ],
        "culture": {
            "title_zh": "文化 · 太极拳——动静结合的中国养生智慧",
            "title_vi": "Văn hóa · Thái Cực Quyền — Nghệ thuật dưỡng sinh động tĩnh hài hòa",
            "sentences": [
                {"zh": "清晨走进中国的公园，常常能看到人们伴着舒缓的音乐练习太极拳。", "py": "Qīngchén zǒujìn Zhōngguó de gōngyuán, chángcháng néng kàndào rénmen bànzhe shūhuǎn de yīnyuè liànxí Tàijíquán.", "vi": "Sáng sớm bước vào các công viên ở Trung Quốc, ta thường thấy mọi người tập Thái Cực Quyền theo tiếng nhạc êm dịu."},
                {"zh": "太极拳融合了中国传统哲学与中医养生理念，动作柔和连贯，讲究呼吸自然、心静体松。", "py": "Tàijíquán rónghé le Zhōngguó chuántǒng zhéxué yǔ Zhōngyī yǎngshēng lǐniàn, dòngzuò róuhé liánguàn, jiǎngjiu hūxī zìrán, xīnjìng-tǐsōng.", "vi": "Thái Cực Quyền kết hợp triết học cổ truyền và dưỡng sinh Đông y, động tác uyển chuyển liền mạch, chú trọng hơi thở tự nhiên và tâm tĩnh thân thư."},
                {"zh": "不论老年人还是上班族，经常练太极既能增强体质，又能平静心情、减轻压力。", "py": "Búlùn lǎoniánrén háishì shàngbānzú, jīngcháng liàn Tàijí jì néng zēngqiáng tǐzhì, yòu néng píngjìng xīnqíng, jiǎnqīng yālì.", "vi": "Dù người lớn tuổi hay dân văn phòng, tập Thái Cực thường xuyên vừa giúp tăng thể lực vừa làm dịu tâm trí, xả áp lực."}
            ],
        },
    },
    8: {
        "warmup": {
            "prompt_vi": "Khởi động (热身): Ghép từ khóa Cảm xúc & Vẻ đẹp cuộc sống",
            "prompt_zh": "热身：将情绪调节与发现生活之美核心词配对",
            "pairs": [
                {"word": "愉快", "py": "yúkuài", "match_vi": "Tâm trạng vui tươi, nhẹ nhõm và thoải mái", "match_zh": "心情轻松、高兴、充满快乐"},
                {"word": "缺少", "py": "quēshǎo", "match_vi": "Thiếu vắng thứ gì đó (như thiếu đôi mắt biết nhìn ra cái đẹp)", "match_zh": "不够或没有某种必要的东西"},
                {"word": "耐心", "py": "nàixīn", "match_vi": "Bình tĩnh chờ đợi không cáu gắt dù gặp tắc đường", "match_zh": "心里不急躁，能安静等待或细致做事"},
                {"word": "积极", "py": "jījí", "match_vi": "Chủ động, lạc quan nhìn về mặt tươi sáng của vấn đề", "match_zh": "乐观向上、主动面对生活与工作的态度"},
            ],
            "discuss_zh": ["心情不好的时候，你一般做什么让自己愉快起来？", "今天路上你注意到了什么美好的小细节吗？"],
            "discuss_vi": ["Lúc tâm trạng không vui, bạn thường làm gì để thấy thoải mái hơn?", "Hôm nay trên đường đi bạn có để ý thấy chi tiết nhỏ đẹp đẽ nào không?"],
        },
        "collocations": [
            {"head": "心情", "phrases": [{"zh": "心情愉快", "py": "xīnqíng yúkuài", "vi": "tâm trạng vui vẻ"}, {"zh": "调节心情", "py": "tiáojié xīnqíng", "vi": "điều chỉnh tâm trạng"}, {"zh": "放松心情", "py": "fàngsōng xīnqíng", "vi": "thư giãn tâm trạng"}]},
            {"head": "缺少", "phrases": [{"zh": "缺少美", "py": "quēshǎo měi", "vi": "thiếu cái đẹp"}, {"zh": "缺少耐心", "py": "quēshǎo nàixīn", "vi": "thiếu kiên nhẫn"}, {"zh": "不可缺少", "py": "bùkě quēshǎo", "vi": "không thể thiếu"}]},
            {"head": "角度", "phrases": [{"zh": "换个角度", "py": "huàn gè jiǎodù", "vi": "đổi góc nhìn"}, {"zh": "不同角度", "py": "bùtóng jiǎodù", "vi": "góc độ khác nhau"}, {"zh": "对方角度", "py": "duìfāng jiǎodù", "vi": "góc nhìn của đối phương"}]},
            {"head": "充满", "phrases": [{"zh": "充满阳光", "py": "chōngmǎn yángguāng", "vi": "tràn ngập ánh nắng"}, {"zh": "充满信心", "py": "chōngmǎn xìnxīn", "vi": "tràn đầy tự tin"}, {"zh": "充满希望", "py": "chōngmǎn xīwàng", "vi": "tràn trề hy vọng"}]},
        ],
        "culture": {
            "title_zh": "文化 · 中国古典园林——“虽由人作，宛自天开”",
            "title_vi": "Văn hóa · Lâm viên cổ điển Trung Hoa — Vẻ đẹp hòa quyện thiên nhiên",
            "sentences": [
                {"zh": "以苏州园林为代表的中国古典园林，体现了中国人“虽由人作，宛自天开”的审美追求。", "py": "Yǐ Sūzhōu yuánlín wéi dàibiǎo de Zhōngguó gǔdiǎn yuánlín, tǐxiàn le Zhōngguórén “suī yóu rén zuò, wǎn zì tiān kāi” de shěnměi zhuīqiú.", "vi": "Lâm viên cổ điển Trung Quốc mà tiêu biểu là Tô Châu viên lâm thể hiện triết lý thẩm mỹ “dù do người dựng mà tự nhiên như trời đất sinh ra”."},
                {"zh": "园内巧妙地把假山、流水、亭台与四季花木结合在一起，每走几步就能看到一幅不同的山水画。", "py": "Yuán nèi qiǎomiào de bǎ jiǎshān, liúshuǐ, tíngtái yǔ sìjì huāmù jiéhé zài yīqǐ, měi zǒu jǐ bù jiù néng kàndào yī fú bùtóng de shānshuǐhuà.", "vi": "Trong vườn khéo léo kết hợp non bộ, suối chảy, lầu đình với hoa cỏ bốn mùa; cứ bước vài bước lại mở ra một bức tranh sơn thủy mới."},
                {"zh": "这正如本课所说：只要怀着安静欣赏的心，平凡的空间里也处处藏着诗意与美。", "py": "Zhè zhèngrú běn kè suǒ shuō: zhǐyào huáizhe ānjìng xīnshǎng de xīn, píngfán de kōngjiān lǐ yě chùchù cángzhe shīyì yǔ měi.", "vi": "Đúng như thông điệp bài học: chỉ cần mang tâm thế tĩnh tại thưởng thức, không gian bình dị nào cũng ẩn chứa chất thơ và cái đẹp."}
            ],
        },
    },
    9: {
        "warmup": {
            "prompt_vi": "Khởi động (热身): Ghép từ khóa Ý chí & Vượt qua thử thách",
            "prompt_zh": "热身：将坚持与面对挫折的核心词语配对",
            "pairs": [
                {"word": "放弃", "py": "fàngqì", "match_vi": "Bỏ cuộc nửa chừng khi chưa thấy kết quả ngay", "match_zh": "遇到困难或短期没看到效果就停止努力"},
                {"word": "坚持", "py": "jiānchí", "match_vi": "Bền bỉ giữ vững mục tiêu tới cùng dù gặp trở ngại", "match_zh": "不管多难都不停下，一直努力到最后"},
                {"word": "证明", "py": "zhèngmíng", "match_vi": "Dùng kết quả thực tế để khẳng định sự thật hoặc năng lực", "match_zh": "用事实或实验结果说明某个道理是对的"},
                {"word": "经历", "py": "jīnglì", "match_vi": "Những trải nghiệm từng đi qua giúp con người trưởng thành", "match_zh": "亲身走过的过程，是让人成熟的宝贵财富"},
            ],
            "discuss_zh": ["你有没有坚持做一件事最后成功的经历？", "遇到失败想放弃时，你会怎么鼓励自己？"],
            "discuss_vi": ["Bạn từng có trải nghiệm kiên trì theo đuổi một việc tới lúc thành công chưa?", "Khi gặp thất bại muốn bỏ cuộc, bạn tự động viên mình thế nào?"],
        },
        "collocations": [
            {"head": "坚持", "phrases": [{"zh": "坚持到底", "py": "jiānchí dàodǐ", "vi": "kiên trì đến cùng"}, {"zh": "坚持原则", "py": "jiānchí yuánzé", "vi": "giữ vững nguyên tắc"}, {"zh": "坚持学习", "py": "jiānchí xuéxí", "vi": "kiên trì học tập"}]},
            {"head": "放弃", "phrases": [{"zh": "千万别放弃", "py": "qiānwàn bié fàngqì", "vi": "tuyệt đối đừng bỏ cuộc"}, {"zh": "放弃机会", "py": "fàngqì jīhuì", "vi": "từ bỏ cơ hội"}, {"zh": "轻易放弃", "py": "qīngyì fàngqì", "vi": "dễ dàng bỏ cuộc"}]},
            {"head": "经历", "phrases": [{"zh": "宝贵经历", "py": "bǎoguì jīnglì", "vi": "trải nghiệm quý giá"}, {"zh": "经历风雨", "py": "jīnglì fēngyǔ", "vi": "trải qua sóng gió"}, {"zh": "工作经历", "py": "gōngzuò jīnglì", "vi": "quá trình làm việc"}]},
            {"head": "结果", "phrases": [{"zh": "好结果", "py": "hǎo jiéguǒ", "vi": "kết quả tốt"}, {"zh": "调查结果", "py": "diàochá jiéguǒ", "vi": "kết quả khảo sát"}, {"zh": "注重过程与结果", "py": "zhùzhòng guòchéng yǔ jiéguǒ", "vi": "coi trọng cả quá trình và kết quả"}]},
        ],
        "culture": {
            "title_zh": "文化 · 中国励志成语——“失败是成功之母”与自强精神",
            "title_vi": "Văn hóa · Thành ngữ “Thất bại là mẹ thành công” & Tinh thần tự cường",
            "sentences": [
                {"zh": "汉语里有许多鼓励人们勇敢面对挫折的俗语和成语，比如“失败是成功之母”和“阳光总在风雨后”。", "py": "Hànyǔ lǐ yǒu xǔduō gǔlì rénmen yǒnggǎn miànduì cuòzhé de súyǔ hé chéngyǔ, bǐrú “shībài shì chénggōng zhī mǔ” hé “yángguāng zǒng zài fēngyǔ hòu”.", "vi": "Tiếng Trung có rất nhiều thành ngữ, tục ngữ khích lệ con người vượt qua vấp ngã như “Thất bại là mẹ thành công” hay “Sau cơn mưa trời lại sáng”."},
                {"zh": "中国传统文化把竹子和梅花视为坚韧品格的象征：竹子在大风中弯而不折，梅花在寒冬大雪中依然盛开。", "py": "Zhōngguó chuántǒng wénhuà bǎ zhúzi hé méihuā shìwéi jiānrèn pǐngé de xiàngzhēng: zhúzi zài dàfēng zhōng wān ér bù zhé, méihuā zài hándōng dàxuě zhōng yīrán shèngkāi.", "vi": "Văn hóa Trung Hoa xem cây tre và hoa mai là biểu tượng của bản lĩnh kiên cường: tre gặp gió lớn cong mà không gãy, hoa mai giữa tuyết đông vẫn nở rộ."},
                {"zh": "这种在逆境中不低头、一步一步踏实前行的精神，一直激励着一代又一代学习者与奋斗者。", "py": "Zhè zhǒng zài nìjìng zhōng bù dītóu, yī bù yī bù tàshi qiánxíng de jīngshén, yīzhí jīlì zhe yī dài yòu yī dài xuéxízhě yǔ fèndòuzhě.", "vi": "Tinh thần không cúi đầu trước nghịch cảnh, bền bỉ tiến từng bước ấy luôn truyền lửa cho bao thế hệ người học."}
            ],
        },
    },
    10: {
        "warmup": {
            "prompt_vi": "Khởi động (热身): Ghép từ khóa Hạnh phúc & Lý tưởng sống",
            "prompt_zh": "热身：将幸福观与人生追求相关的核心词配对",
            "pairs": [
                {"word": "满足", "py": "mǎnzú", "match_vi": "Cảm thấy hài lòng, biết đủ với những điều bình dị đang có", "match_zh": "对目前拥有的生活感到知足和快乐"},
                {"word": "方向", "py": "fāngxiàng", "match_vi": "Mục tiêu, con đường nghề nghiệp mà mình thật sự yêu thích", "match_zh": "未来学习、事业或人生前进的目标"},
                {"word": "确实", "py": "quèshí", "match_vi": "Khẳng định một sự thật khách quan đúng là như vậy", "match_zh": "客观情况真的如此、毫无疑问"},
                {"word": "永远", "py": "yǒngyuǎn", "match_vi": "Mãi mãi, lâu bền không thay đổi theo thời gian", "match_zh": "时间长久、一直持续下去不改变"},
            ],
            "discuss_zh": ["在你看来，幸福最重要的三个条件是什么？", "学好汉语以后，你未来有什么理想或方向？"],
            "discuss_vi": ["Theo cách nhìn của bạn, 3 điều kiện quan trọng nhất của hạnh phúc là gì?", "Sau khi học giỏi tiếng Trung, bạn có dự định hay hướng đi nào cho tương lai?"],
        },
        "collocations": [
            {"head": "方向", "phrases": [{"zh": "选对方向", "py": "xuǎn duì fāngxiàng", "vi": "chọn đúng hướng đi"}, {"zh": "发展方向", "py": "fāzhǎn fāngxiàng", "vi": "hướng phát triển"}, {"zh": "找到方向", "py": "zhǎodào fāngxiàng", "vi": "tìm thấy phương hướng"}]},
            {"head": "满足", "phrases": [{"zh": "感到满足", "py": "gǎndào mǎnzú", "vi": "cảm thấy mãn nguyện"}, {"zh": "满足要求", "py": "mǎnzú yāoqiú", "vi": "đáp ứng yêu cầu"}, {"zh": "容易满足", "py": "róngyì mǎnzú", "vi": "dễ hài lòng, biết đủ"}]},
            {"head": "条件", "phrases": [{"zh": "经济条件", "py": "jīngjì tiáojiàn", "vi": "điều kiện kinh tế"}, {"zh": "符合条件", "py": "fúhé tiáojiàn", "vi": "đủ điều kiện"}, {"zh": "生活条件", "py": "shēnghuó tiáojiàn", "vi": "điều kiện sống"}]},
            {"head": "优秀", "phrases": [{"zh": "优秀的翻译", "py": "yōuxiù de fānyì", "vi": "phiên dịch viên xuất sắc"}, {"zh": "成绩优秀", "py": "chéngjì yōuxiù", "vi": "thành tích xuất sắc"}, {"zh": "优秀人才", "py": "yōuxiù réncái", "vi": "nhân tài ưu tú"}]},
        ],
        "culture": {
            "title_zh": "文化 · 中国的“福”文化与倒贴“福”字",
            "title_vi": "Văn hóa · Văn hóa chữ “Phúc” (福) & Phong tục dán chữ Phúc ngược",
            "sentences": [
                {"zh": "在中国文化里，“福”是最受喜爱的汉字之一，代表着平安、健康、团圆和美满。", "py": "Zài Zhōngguó wénhuà lǐ, “fú” shì zuì shòu xǐ'ài de hànzì zhī yī, dàibiǎo zhe píng'ān, jiànkāng, tuányuán hé měimǎn.", "vi": "Trong văn hóa Trung Quốc, chữ “Phúc” (福) là một trong những chữ Hán được yêu quý nhất, tượng trưng cho bình an, sức khỏe, đoàn viên và viên mãn."},
                {"zh": "每逢春节，家家户户都会在门上贴红纸写的“福”字；有趣的是，很多人喜欢把“福”字倒过来贴。", "py": "Měiféng Chūnjié, jiājiāhùhù dōu huì zài mén shàng tiē hóngzhǐ xiě de “fú” zì; yǒuqù de shì, hěn duō rén xǐhuan bǎ “fú” zì dào guòlái tiē.", "vi": "Mỗi dịp Tết Nguyên đán, nhà nhà đều dán chữ “Phúc” giấy đỏ lên cửa; thú vị là nhiều người thích dán ngược chữ “Phúc” lại."},
                {"zh": "因为汉语里“福倒了”和“福到了”发音一样，寄托着人们希望幸福早日来到家门的美好祝福。", "py": "Yīnwèi Hànyǔ lǐ “fú dào le” hé “fú dào le” fāyīn yīyàng, jìtuō zhe rénmen xīwàng xìngfú zǎorì láidào jiāmén de měihǎo zhùfú.", "vi": "Bởi trong tiếng Trung “Phúc ngược rồi” (福倒了) đồng âm với “Phúc đến rồi” (福到了), gửi gắm lời chúc hạnh phúc gõ cửa mọi nhà."}
            ],
        },
    },
}


def apply_supplements(book_unit_texts: dict) -> dict:
    from hsk4_audio import get_unit_workbook_audio, textbook_track_url

    for uno, content in book_unit_texts.items():
        dls = content.get("dialogues", [])
        # Insert missing dialogue once (idempotent check)
        if uno in MISSING_DIALOGUES:
            ins_pos, new_dl = MISSING_DIALOGUES[uno]
            if not any(d.get("id") == new_dl["id"] for d in dls):
                dls.insert(min(ins_pos, len(dls)), new_dl)
        # Normalize passage Chinese titles to 课文四 / 课文五 & Vietnamese titles to Bài khóa 4 / Bài khóa 5
        pss = content.get("passages", [])
        for idx, ps in enumerate(pss):
            k_no = 4 + idx
            if ps.get("title_vi", "").startswith("Bài đọc 1"):
                ps["title_vi"] = ps["title_vi"].replace("Bài đọc 1", f"Bài khóa {k_no} (Đoạn văn)")
            elif ps.get("title_vi", "").startswith("Bài đọc 2"):
                ps["title_vi"] = ps["title_vi"].replace("Bài đọc 2", f"Bài khóa {k_no} (Đoạn văn)")
        # Attach comprehension questions AND official textbook studio MP3 audio_url to all 5 texts
        for idx, dl in enumerate(dls):
            dl["questions"] = TEXT_QUESTIONS.get(dl["id"], [])
            dl["audio_url"] = textbook_track_url(uno, idx + 1)
        for idx, ps in enumerate(pss):
            ps["questions"] = TEXT_QUESTIONS.get(ps["id"], [])
            ps["audio_url"] = textbook_track_url(uno, 4 + idx)
        # Attach official workbook listening audio tracks (Parts 1, 2, 3)
        content["workbook_audio"] = get_unit_workbook_audio(uno)
        # Attach warmup, collocations, and culture
        extras = UNIT_EXTRAS.get(uno, {})
        content["warmup"] = extras.get("warmup", {})
        content["collocations"] = extras.get("collocations", [])
        content["culture"] = extras.get("culture", {})
    return book_unit_texts
