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
        "title_zh": "课文二 · 抽烟的坏处与早点戒烟",
        "title_vi": "Bài khóa 2 · Tác hại của thuốc lá và chuyện cai thuốc",
        "setting_zh": "张远咳嗽得厉害，李进劝他为了家人健康趁早戒烟。",
        "setting_vi": "Trương Viễn bị ho nặng, Lý Tiến khuyên anh bỏ thuốc lá sớm trước khi hối hận.",
        "grammar_tags": ["估计", "来不及", "既……又……"],
        "turns": [
            {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "听你一直咳嗽，声音都变了，情况严重吗？去医院看了没有？", "py": "Tīng nǐ yīzhí késou, shēngyīn dōu biàn le, qíngkuàng yánzhòng ma? Qù yīyuàn kàn le méiyǒu?", "vi": "Nghe cậu ho suốt, giọng khàn cả đi rồi, có nặng không? Đã đi bệnh viện khám chưa?"},
            {"speaker": "Trương Viễn", "speaker_zh": "张远", "zh": "估计是最近抽烟太多，加上空气不好，嗓子特别不舒服。", "py": "Gūjì shì zuìjìn chōuyān tài duō, jiāshàng kōngqì bù hǎo, sǎngzi tèbié bù shūfu.", "vi": "Đoán là dạo này hút thuốc nhiều quá, cộng thêm không khí xấu nên cổ họng khó chịu kinh khủng."},
            {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "抽烟既伤害自己的身体，又影响家人的健康。要是等真的生了大病再后悔，那就来不及了！", "py": "Chōuyān jì shānghài zìjǐ de shēntǐ, yòu yǐngxiǎng jiārén de jiànkāng. Yàoshi děng zhēnde shēng le dàbìng zài hòuhuǐ, nà jiù láibují le!", "vi": "Hút thuốc vừa hại cơ thể mình vừa ảnh hưởng sức khỏe người nhà. Nếu đợi đến lúc mắc bệnh nặng mới hối hận thì không kịp nữa đâu!"},
            {"speaker": "Trương Viễn", "speaker_zh": "张远", "zh": "你说得对，我把窗户打开通通风，从今天开始下决心把烟戒掉！", "py": "Nǐ shuō de duì, wǒ bǎ chuānghu dǎkāi tōngtōngfēng, cóng jīntiān kāishǐ xià juéxīn bǎ yān jièdiào!", "vi": "Cậu nói đúng, để mình mở cửa sổ cho thoáng khí, từ hôm nay quyết tâm bỏ thuốc!"}
        ]
    }),
    8: (1, {
        "id": "u8_d_k2",
        "title_zh": "课文二 · 堵车时换一种好心情",
        "title_vi": "Bài khóa 2 · Giữ tâm trạng vui vẻ khi tắc đường",
        "setting_zh": "上班路上遇到严重堵车，小李劝着急的小林放宽心听听音乐。",
        "setting_vi": "Trên đường đi làm gặp kẹt xe, Tiểu Lý khuyên Tiểu Lâm bình tĩnh nghe nhạc thư giãn.",
        "grammar_tags": ["只要……就……", "使", "耐心"],
        "turns": [
            {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "前面又堵车了，二十分钟才走了不到五百米，真让人着急、没有耐心！", "py": "Qiánmiàn yòu dǔchē le, èrshí fēnzhōng cái zǒu le búdào wǔbǎi mǐ, zhēn ràng rén zháojí, méiyǒu nàixīn!", "vi": "Phía trước lại tắc đường rồi, 20 phút mới nhích chưa nổi 500 mét, thật khiến người ta sốt ruột hết cả kiên nhẫn!"},
            {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "生气也没用呀，堵车的时候着急只会使心情变得更糟糕。", "py": "Shēngqì yě méiyòng ya, dǔchē de shíhou zháojí zhǐ huì shǐ xīnqíng biànde gèng zāogāo.", "vi": "Tức giận cũng đâu ích gì, lúc tắc đường càng sốt ruột chỉ càng khiến tâm trạng tệ hơn thôi."},
            {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "那能怎么办呢？我怕一会儿开会迟到。", "py": "Nà néng zěnmebàn ne? Wǒ pà yīhuìr kāihuì chídào.", "vi": "Thế biết làm sao giờ? Mình sợ lát nữa họp bị trễ."},
            {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "我们已经提前半小时出发了，肯定来得及。只要打开广播听几首轻松的歌，看看路边开得正漂亮的花，等待的时间也会变得很愉快。", "py": "Wǒmen yǐjīng tíqián bàn xiǎoshí chūfā le, kěndìng láidejí. Zhǐyào dǎkāi guǎngbō tīng jǐ shǒu qīngsōng de gē, kànkan lùbiān kāi de zhèng piàoliang de huā, děngdài de shíjiān yě huì biànde hěn yúkuài.", "vi": "Mình đã đi sớm nửa tiếng rồi, chắc chắn kịp. Chỉ cần bật đài nghe vài bài nhạc nhẹ, ngắm hoa nở bên đường thì thời gian chờ đợi cũng thành dễ chịu ngay."}
        ]
    }),
    9: (1, {
        "id": "u9_d_k2",
        "title_zh": "课文二 · 爱迪生与不放弃的精神",
        "title_vi": "Bài khóa 2 · Edison và tinh thần không bỏ cuộc",
        "setting_zh": "高老师和学生聊发明家爱迪生面对上千次失败的态度。",
        "setting_vi": "Thầy Cao trò chuyện với học trò về cách nhà phát minh Edison đối mặt thất bại.",
        "grammar_tags": ["……之类", "结果", "不过"],
        "turns": [
            {"speaker": "Học sinh", "speaker_zh": "学生", "zh": "高老师，我最近参加写作和演讲之类的比赛总是拿不到奖，觉得特别灰心。", "py": "Gāo lǎoshī, wǒ zuìjìn cānjiā xiězuò hé yǎnjiǎng zhīlèi de bǐsài zǒngshì ná bu dào jiǎng, juéde tèbié huīxīn.", "vi": "Thầy Cao ơi, gần đây em tham gia mấy cuộc thi kiểu viết văn với hùng biện toàn không đạt giải, thấy nản lòng quá ạ."},
            {"speaker": "Thầy Cao", "speaker_zh": "高老师", "zh": "你听说过著名科学家爱迪生发明电灯的故事吗？他做了上千次实验都没有成功，结果他却一点儿也不伤心。", "py": "Nǐ tīngshuōguò zhùmíng kēxuéjiā Àidíshēng fāmíng diàndēng de gùshi ma? Tā zuò le shàng qiān cì shíyàn dōu méiyǒu chénggōng, jiéguǒ tā què yīdiǎnr yě bù shāngxīn.", "vi": "Em nghe chuyện nhà khoa học nổi tiếng Edison phát minh bóng đèn chưa? Ông ấy làm hàng nghìn thí nghiệm chưa thành, kết quả ông ấy chẳng buồn chút nào."},
            {"speaker": "Học sinh", "speaker_zh": "学生", "zh": "失败了上千次还不难过？他是怎么想的呢？", "py": "Shībài le shàng qiān cì hái bù nánguò? Tā shì zěnme xiǎng de ne?", "vi": "Thất bại cả nghìn lần mà không buồn ạ? Ông ấy nghĩ thế nào vậy thầy?"},
            {"speaker": "Thầy Cao", "speaker_zh": "高老师", "zh": "他说自己并没有失败，不过是证明了那一千多种材料不适合做灯丝罢了。每次比赛都是一次锻炼，坚持下去终会成功！", "py": "Tā shuō zìjǐ bìng méiyǒu shībài, búguò shì zhèngmíng le nà yīqiān duō zhǒng cáiliào bú shìhé zuò dēngsī bàle. Měi cì bǐsài dōu shì yī cì duànliàn, jiānchí xiàqù zhōng huì chénggōng!", "vi": "Ông nói mình đâu có thất bại, chẳng qua đã chứng minh được hơn nghìn vật liệu đó không hợp làm dây tóc mà thôi. Mỗi cuộc thi là một lần rèn luyện, kiên trì ắt thành công!"}
        ]
    }),
    10: (1, {
        "id": "u10_d_k2",
        "title_zh": "课文二 · 工资高就一定更幸福吗",
        "title_vi": "Bài khóa 2 · Lương cao có chắc chắn hạnh phúc hơn?",
        "setting_zh": "李进和张远讨论工作收入、个人时间与幸福感的关系。",
        "setting_vi": "Lý Tiến và Trương Viễn bàn luận về tiền lương, thời gian rảnh và hạnh phúc.",
        "grammar_tags": ["在……看来", "确实", "由于"],
        "turns": [
            {"speaker": "Trương Viễn", "speaker_zh": "张远", "zh": "听说你拒绝了那家跨国公司的高薪邀请，留在现在的学校当老师，是真的吗？", "py": "Tīngshuō nǐ jùjué le nà jiā kuàguó gōngsī de gāoxīn yāoqǐng, liú zài xiànzài de xuéxiào dāng lǎoshī, shì zhēnde ma?", "vi": "Nghe nói cậu từ chối lời mời lương cao của tập đoàn đa quốc gia kia để ở lại trường hiện tại làm giáo viên, thật à?"},
            {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "是真的。那份工作的收入确实比现在高不少，不过由于经常要出差加班，几乎没有时间陪家人。", "py": "Shì zhēnde. Nà fèn gōngzuò de shōurù quèshí bǐ xiànzài gāo bù shǎo, búguò yóuyú jīngcháng yào chūchāi jiābān, jīhū méiyǒu shíjiān péi jiārén.", "vi": "Thật đấy. Thu nhập chỗ đó quả thật cao hơn hiện tại kha khá, nhưng do thường xuyên phải đi công tác và tăng ca nên hầu như không có thời gian bên gia đình."},
            {"speaker": "Trương Viễn", "speaker_zh": "张远", "zh": "换作别人可能早就去了，你一点儿也不觉得可惜吗？", "py": "Huànzuò biérén kěnéng zǎo jiù qù le, nǐ yīdiǎnr yě bù juéde kěxī ma?", "vi": "Đổi lại người khác chắc đi lâu rồi, cậu không thấy tiếc chút nào sao?"},
            {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "在我看来，钱够花就行。现在的工作既能做我喜欢的教育研究，比如写写文章，周末又能陪父母和孩子，这才是属于我的幸福。", "py": "Zài wǒ kànlái, qián gòu huā jiù xíng. Xiànzài de gōngzuò jì néng zuò wǒ xǐhuan de jiàoyù yánjiū, bǐrú xiěxie wénzhāng, zhōumò yòu néng péi fùmǔ hé háizi, zhè cái shì shǔyú wǒ de xìngfú.", "vi": "Theo cách nhìn của mình, tiền đủ tiêu là được. Công việc hiện tại vừa được làm nghiên cứu giáo dục mình thích như viết bài, cuối tuần lại được bên bố mẹ và con, đó mới là hạnh phúc của riêng mình."}
        ]
    }),
}


# Interactive Comprehension Questions (根据课文内容回答问题) for all 50 texts (keyed by text id)
TEXT_QUESTIONS = {
    # Unit 1 (Aligned verbatim to 《HSK标准教程 4上》 Lesson 1)
    "u1_d1": [
        {"q_zh": "王静和男朋友李进是怎么认识的？", "q_vi": "Vương Tĩnh và bạn trai Lý Tiến quen nhau trong dịp nào?", "options_zh": ["在一次足球比赛中认识的", "在同一个法律班认识的", "在朋友家里认识的"], "options_vi": ["Trong một trận đấu bóng đá", "Trong cùng lớp học luật", "Ở nhà một người bạn"], "answer_idx": 0},
        {"q_zh": "王静为什么喜欢李进？", "q_vi": "Vì sao Vương Tĩnh thích Lý Tiến?", "options_zh": ["他不仅足球踢得好，性格也不错", "他学的是法律专业", "他和王静是同班同学"], "options_vi": ["Anh ấy không những đá bóng giỏi mà tính cách cũng tốt", "Anh ấy học chuyên ngành luật", "Anh ấy là bạn cùng lớp với Vương Tĩnh"], "answer_idx": 0},
    ],
    "u1_d_k2": [
        {"q_zh": "王静和男朋友认识多久了？什么时候结婚？", "q_vi": "Vương Tĩnh và bạn trai quen nhau bao lâu và khi nào kết hôn?", "options_zh": ["才认识一个月，下个月五号结婚", "认识快十年了，今年六月结婚", "认识一年了，明年春节结婚"], "options_vi": ["Mới quen một tháng, mùng 5 tháng sau kết hôn", "Quen gần 10 năm, tháng 6 năm nay cưới", "Quen 1 năm, Tết năm sau cưới"], "answer_idx": 0},
    ],
    "u1_d2": [
        {"q_zh": "李老师认为两个人在一起时间长了，怎样才能更好地生活？", "q_vi": "Thầy Lý cho rằng khi ở cạnh nhau lâu, làm sao để chung sống tốt hơn?", "options_zh": ["只有接受了对方的缺点", "只要每天保持新鲜感", "尽量少见面聊天"], "options_vi": ["Phải chấp nhận khuyết điểm của đối phương", "Chỉ cần ngày nào cũng giữ cảm giác mới lạ", "Cố gắng ít gặp nhau trò chuyện"], "answer_idx": 0},
    ],
    "u1_p1": [
        {"q_zh": "中年人觉得什么是浪漫？", "q_vi": "Người trung niên thấy điều gì là lãng mạn?", "options_zh": ["即使加班到零点，到家时家里也还亮着灯", "她想要月亮时不会给她星星", "每天一起唱歌做菜"], "options_vi": ["Dù tăng ca tới 12 giờ đêm về nhà vẫn còn đèn sáng", "Khi cô ấy muốn mặt trăng thì không đưa ngôi sao", "Ngày nào cũng cùng hát và nấu ăn"], "answer_idx": 0},
    ],
    "u1_p2": [
        {"q_zh": "课文五里的“我丈夫”是个什么样的人？", "q_vi": "Người chồng trong Bài khóa 5 có tính cách thế nào?", "options_zh": ["很幽默，脾气也不错", "经常因为小事红脸", "性格非常严肃"], "options_vi": ["Rất hài hước và tính tình cũng tốt", "Thường đỏ mặt cãi nhau vì chuyện nhỏ", "Tính cách rất nghiêm nghị"], "answer_idx": 0},
    ],
    # Unit 2 (Aligned verbatim to 《HSK标准教程 4上》 Lesson 2)
    "u2_d1": [
        {"q_zh": "马克和他新交的中国朋友是在哪儿认识的？", "q_vi": "Marco và người bạn Trung Quốc mới quen nhau ở đâu?", "options_zh": ["在图书馆认识的", "在足球场认识的", "在地铁站认识的"], "options_vi": ["Ở thư viện", "Ở sân bóng đá", "Ở ga tàu điện ngầm"], "answer_idx": 0},
    ],
    "u2_d_k2": [
        {"q_zh": "小林今天早上在地铁站遇到了谁？", "q_vi": "Sáng nay Tiểu Lâm tình cờ gặp ai ở ga tàu điện ngầm?", "options_zh": ["王静（从上海来旅游）", "张远（从国外飞回来）", "李老师"], "options_vi": ["Vương Tĩnh (từ Thượng Hải ra du lịch)", "Trương Viễn (từ nước ngoài bay về)", "Thầy Lý"], "answer_idx": 0},
    ],
    "u2_d2": [
        {"q_zh": "孙月看到照片后打算一会儿做什么？", "q_vi": "Sau khi xem ảnh, Tôn Nguyệt định lát nữa làm gì?", "options_zh": ["给去南方工作的大学好朋友打个电话", "买一张去南方的机票", "重新拍一张照片"], "options_vi": ["Gọi điện cho bạn thân thời đại học ở miền Nam", "Mua vé máy bay vào miền Nam", "Chụp lại một tấm ảnh mới"], "answer_idx": 0},
    ],
    "u2_p1": [
        {"q_zh": "根据课文四，为什么脾气不好的人很难交朋友？", "q_vi": "Theo Bài khóa 4, vì sao người nóng tính khó kết bạn?", "options_zh": ["没有人喜欢跟总是容易生气的人在一起", "他们不愿意去图书馆", "他们说话太小声"], "options_vi": ["Không ai thích ở cạnh người lúc nào cũng dễ nổi giận", "Họ không chịu đi thư viện", "Họ nói quá nhỏ"], "answer_idx": 0},
    ],
    "u2_p2": [
        {"q_zh": "作者认为“真正的朋友”在遇到困难时会怎么做？", "q_vi": "Tác giả cho rằng bạn chân chính sẽ làm gì khi ta gặp khó khăn?", "options_zh": ["站出来，及时给你帮助", "像陌生人一样不管不问", "只给你发幽默短信"], "options_vi": ["Đứng ra kịp thời giúp đỡ", "Lờ đi như người lạ", "Chỉ gửi tin nhắn hài hước"], "answer_idx": 0},
    ],
    # Unit 3 (Aligned verbatim to 《HSK标准教程 4上》 Lesson 3)
    "u3_d1": [
        {"q_zh": "小雨觉得上午面试的问题怎么样？", "q_vi": "Tiểu Vũ cảm thấy các câu hỏi phỏng vấn sáng nay thế nào?", "options_zh": ["都挺容易的，就是有点儿紧张", "太难了，完全不会回答", "只有一道专业题"], "options_vi": ["Đều khá dễ, chỉ hơi căng thẳng chút", "Khó quá, hoàn toàn không biết trả lời", "Chỉ có 1 câu chuyên môn"], "answer_idx": 0},
    ],
    "u3_d_k2": [
        {"q_zh": "这次来应聘的一共有多少人？马经理看中了几个？", "q_vi": "Đợt này tổng cộng bao nhiêu người ứng tuyển và sếp Mã chọn mấy người?", "options_zh": ["一共有15人，有两个不错", "一共有30人，一个也没选", "一共有5人，全部录用"], "options_vi": ["Tổng cộng 15 người, có 2 người khá ổn", "Tổng cộng 30 người, không chọn ai", "Tổng cộng 5 người, nhận cả 5"], "answer_idx": 0},
    ],
    "u3_d2": [
        {"q_zh": "王静为什么很喜欢现在当律师的工作？", "q_vi": "Vì sao Vương Tĩnh rất thích công việc luật sư hiện tại?", "options_zh": ["学的是法律专业，同事喜欢她，收入也不错", "离家里非常近，不用加班", "不需要经常跟客户见面"], "options_vi": ["Học đúng ngành luật, đồng nghiệp quý, thu nhập tốt", "Rất gần nhà, không phải tăng ca", "Không cần gặp khách hàng nhiều"], "answer_idx": 0},
    ],
    "u3_p1": [
        {"q_zh": "课文四认为面试中最重要的是什么？", "q_vi": "Bài khóa 4 cho rằng điều quan trọng nhất khi phỏng vấn là gì?", "options_zh": ["回答问题要诚实", "说话速度越快越好", "穿最贵的衣服"], "options_vi": ["Trả lời câu hỏi phải trung thực", "Nói càng nhanh càng tốt", "Mặc quần áo đắt nhất"], "answer_idx": 0},
    ],
    "u3_p2": [
        {"q_zh": "第一印象会影响什么？", "q_vi": "Ấn tượng đầu tiên sẽ ảnh hưởng đến điều gì?", "options_zh": ["别人以后对你的感觉和判断", "你大学的专业成绩", "公司的招聘时间"], "options_vi": ["Cảm giác và phán đoán của người khác về bạn sau này", "Điểm chuyên ngành đại học của bạn", "Thời gian tuyển dụng của công ty"], "answer_idx": 0},
    ],
    # Unit 4
    "u4_d1": [
        {"q_zh": "小林为什么劝小李不要频繁换工作？", "q_vi": "Vì sao Tiểu Lâm khuyên Tiểu Lý đừng nhảy việc liên tục?", "options_zh": ["刚工作时积累经验和学习本领比高薪更重要", "换工作需要交很多钱", "别的公司都不招人了"], "options_vi": ["Mới đi làm tích lũy kinh nghiệm và kỹ năng quan trọng hơn lương cao", "Đổi việc tốn nhiều phí", "Các công ty khác không tuyển người nữa"], "answer_idx": 0},
    ],
    "u4_d2": [
        {"q_zh": "王经理提醒加班的小张要注意什么？", "q_vi": "Giám đốc Vương nhắc Tiểu Trương đang tăng ca cần chú ý điều gì?", "options_zh": ["合理安排时间并注意休息，明天才有精神", "每天都留下来加班到十点", "把工作全部推给别人"], "options_vi": ["Sắp xếp thời gian hợp lý và chú ý nghỉ ngơi để mai có sức làm", "Ngày nào cũng ở lại tăng ca đến 10 giờ", "Đẩy hết việc cho người khác"], "answer_idx": 0},
    ],
    "u4_d_k3": [
        {"q_zh": "那份市场调查按照原来的计划需要多久，现在呢？", "q_vi": "Bản khảo sát thị trường theo kế hoạch cũ cần bao lâu và hiện giờ thế nào?", "options_zh": ["原计划两周，现在周末前就能提前完成", "原计划一天，现在要推迟一个月", "因为太难已经放弃了"], "options_vi": ["Kế hoạch cũ 2 tuần, nay có thể xong sớm trước cuối tuần", "Kế hoạch cũ 1 ngày, nay phải hoãn 1 tháng", "Vì khó quá nên đã bỏ dở"], "answer_idx": 0},
    ],
    "u4_p1": [
        {"q_zh": "短文认为工作前两三年最重要的是什么？", "q_vi": "Đoạn văn cho rằng 2–3 năm đầu đi làm điều gì quan trọng nhất?", "options_zh": ["脚踏实地做好眼前事，积累宝贵经验", "只找最轻松的工作", "一不满意马上辞职"], "options_vi": ["Làm chắc chắn từng việc trước mắt, tích lũy kinh nghiệm quý", "Chỉ tìm việc thật nhàn", "Hơi không vừa ý là nghỉ ngay"], "answer_idx": 0},
    ],
    "u4_p2": [
        {"q_zh": "同一家公司里为什么有人进步快、有人没变化？", "q_vi": "Cùng một công ty vì sao có người tiến bộ nhanh, có người không đổi?", "options_zh": ["对待工作的态度不同，是否用心总结方法", "运气好坏完全不同", "年龄相差太大"], "options_vi": ["Khác nhau ở thái độ làm việc và có chịu đúc kết phương pháp không", "May rủi hoàn toàn khác nhau", "Chênh lệch tuổi tác quá lớn"], "answer_idx": 0},
    ],
    # Unit 5
    "u5_d1": [
        {"q_zh": "售货员说“只打价格的折，质量肯定不打折”是什么意思？", "q_vi": "Câu “chỉ giảm giá chứ chất lượng không giảm” của nhân viên có nghĩa gì?", "options_zh": ["虽然降价促销，但沙发质量完全有保证", "沙发有一点小质量问题", "今天商场不打折"], "options_vi": ["Tuy giảm giá khuyến mãi nhưng chất lượng sofa hoàn toàn đảm bảo", "Sofa có chút lỗi nhỏ", "Hôm nay cửa hàng không giảm giá"], "answer_idx": 0},
    ],
    "u5_d_k2": [
        {"q_zh": "李进为什么不同意今天顺便买新冰箱？", "q_vi": "Vì sao Lý Tiến chưa đồng ý tiện thể mua tủ lạnh mới hôm nay?", "options_zh": ["今天买够多了，而且本月花销已超过五千", "商场里的冰箱没有打折", "家里的旧冰箱刚买不久"], "options_vi": ["Hôm nay mua nhiều rồi và chi tiêu tháng này đã vượt 5.000 tệ", "Tủ lạnh ở trung tâm không giảm giá", "Tủ lạnh ở nhà mới mua chưa lâu"], "answer_idx": 0},
    ],
    "u5_d2": [
        {"q_zh": "朋友乙为什么不买那件打五折的衣服？", "q_vi": "Vì sao Người bạn B không mua chiếc áo đang giảm giá 50%?", "options_zh": ["衣柜里的衣服已经够穿了，再买是浪费", "衣服的颜色太难看", "身上忘了带钱包"], "options_vi": ["Quần áo trong tủ đã đủ mặc, mua thêm là lãng phí", "Màu áo xấu quá", "Quên mang ví tiền"], "answer_idx": 0},
    ],
    "u5_p1": [
        {"q_zh": "“只买对的，不买贵的”提倡什么样的消费观？", "q_vi": "“Chỉ mua cái đúng, không mua cái đắt” đề cao lối tiêu dùng nào?", "options_zh": ["冷静考虑质量与实际用途，适合需要才买", "只挑选最便宜的打折货", "越贵的东西越值得买"], "options_vi": ["Cân nhắc kỹ chất lượng và nhu cầu thực tế, hợp mới mua", "Chỉ chọn hàng giảm giá rẻ nhất", "Đồ càng đắt càng đáng mua"], "answer_idx": 0},
    ],
    "u5_p2": [
        {"q_zh": "网上购物下单以前应该注意什么？", "q_vi": "Trước khi đặt mua hàng trên mạng cần chú ý điều gì?", "options_zh": ["仔细看尺寸、颜色、说明和顾客评价", "只看广告图片漂不漂亮", "一次买越多越好"], "options_vi": ["Xem kỹ kích cỡ, màu sắc, mô tả và đánh giá khách hàng", "Chỉ nhìn ảnh quảng cáo có đẹp không", "Mua một lần càng nhiều càng tốt"], "answer_idx": 0},
    ],
    # Unit 6
    "u6_d1": [
        {"q_zh": "李进和妻子去超市本来想买什么，最后却忘了？", "q_vi": "Lý Tiến và vợ đi siêu thị vốn định mua gì nhưng cuối cùng lại quên?", "options_zh": ["果汁", "裤子和袜子", "新手机"], "options_vi": ["Nước ép trái cây", "Quần và tất", "Điện thoại mới"], "answer_idx": 0},
    ],
    "u6_d_k2": [
        {"q_zh": "有机西红柿为什么比普通西红柿贵差不多两倍？", "q_vi": "Vì sao cà chua hữu cơ đắt gần gấp đôi cà chua thường?", "options_zh": ["百分之百不用化肥，新鲜且对健康有好处", "从国外坐飞机运来的", "包装盒子非常贵"], "options_vi": ["100% không dùng phân hóa học, tươi ngọt và tốt cho sức khỏe", "Vận chuyển bằng máy bay từ nước ngoài", "Hộp đóng gói rất đắt"], "answer_idx": 0},
    ],
    "u6_d2": [
        {"q_zh": "顾客最后为什么觉得这款手机值得买？", "q_vi": "Vì sao cuối cùng khách hàng thấy mẫu điện thoại này đáng mua?", "options_zh": ["质量有保证，而且一年内免费修理", "价格是所有商店里最低的", "送了好多超市优惠券"], "options_vi": ["Chất lượng đảm bảo, lại được sửa miễn phí trong 1 năm", "Giá thấp nhất trong mọi cửa hàng", "Tặng rất nhiều phiếu giảm giá siêu thị"], "answer_idx": 0},
    ],
    "u6_p1": [
        {"q_zh": "什么时候能用较低的价格买到高质量的好货？", "q_vi": "Khi nào có thể mua được hàng chất lượng cao với mức giá mềm?", "options_zh": ["季节变化或商场举行节日活动打折时", "随便在路边小摊买的时候", "只看最低价不看材料时"], "options_vi": ["Khi giao mùa hoặc trung tâm thương mại mở lễ hội khuyến mãi", "Khi mua đại ở sạp ven đường", "Khi chỉ nhìn giá thấp nhất không xem chất liệu"], "answer_idx": 0},
    ],
    "u6_p2": [
        {"q_zh": "一家商店要想留住长期顾客，靠的是什么？", "q_vi": "Một cửa hàng muốn giữ chân khách lâu dài phải dựa vào đâu?", "options_zh": ["真诚热情的服务与值得信赖的质量", "每天发大量广告短信", "一年只搞一次降价"], "options_vi": ["Dịch vụ chân thành nhiệt tình và chất lượng đáng tin cậy", "Ngày nào cũng gửi tin nhắn quảng cáo", "Mỗi năm giảm giá một lần"], "answer_idx": 0},
    ],
    # Unit 7
    "u7_d1": [
        {"q_zh": "小夏最近为什么总是头晕、没精神？", "q_vi": "Vì sao gần đây Tiểu Hạ cứ thấy chóng mặt, uể oải?", "options_zh": ["天天看手机熬夜到凌晨两点，睡眠不足", "每天去健身房运动太久", "工作任务太轻松"], "options_vi": ["Ngày nào cũng xem điện thoại thức khuya tới 2 giờ sáng", "Tập ở phòng gym quá lâu mỗi ngày", "Công việc quá nhàn"], "answer_idx": 0},
    ],
    "u7_d_k2": [
        {"q_zh": "李进劝张远戒烟时是怎么说的？", "q_vi": "Lý Tiến đã khuyên Trương Viễn bỏ thuốc lá như thế nào?", "options_zh": ["抽烟既害自己又影响家人，等生大病后悔就来不及了", "每天少抽两根就可以了", "多吃药就不用戒烟"], "options_vi": ["Hút thuốc vừa hại mình vừa hại người nhà, đợi bệnh nặng mới hối thì không kịp", "Mỗi ngày bớt hai điếu là đủ", "Uống nhiều thuốc thì khỏi cần bỏ"], "answer_idx": 0},
    ],
    "u7_d2": [
        {"q_zh": "小李刚才为什么流鼻血了？", "q_vi": "Vì sao vừa nãy Tiểu Lý bị chảy máu cam?", "options_zh": ["刚来北方还不习惯干燥的气候", "打篮球时不小心撞到了", "感冒发烧太严重"], "options_vi": ["Mới tới phương Bắc chưa quen khí hậu hanh khô", "Đánh bóng rổ vô tình va phải", "Cảm sốt quá nặng"], "answer_idx": 0},
    ],
    "u7_p1": [
        {"q_zh": "现代科学认为“真正的健康”包括哪两方面？", "q_vi": "Khoa học hiện đại cho rằng “sức khỏe thật sự” gồm hai mặt nào?", "options_zh": ["身体健康和精神心理健康", "只包括不吃药不打针", "吃得好和穿得贵"], "options_vi": ["Sức khỏe thể chất và sức khỏe tinh thần", "Chỉ cần không uống thuốc tiêm phòng", "Ăn ngon và mặc đồ đắt"], "answer_idx": 0},
    ],
    "u7_p2": [
        {"q_zh": "为什么不吃晚饭减肥不是好办法？", "q_vi": "Vì sao nhịn ăn tối để giảm cân không phải cách hay?", "options_zh": ["容易肚子疼，而且恢复正常饮食后体重马上反弹", "会让睡眠时间变长", "需要花太多钱"], "options_vi": ["Dễ đau bụng/dạ dày, khi ăn bình thường lại cân nặng tăng vọt ngay", "Làm thời gian ngủ dài hơn", "Tốn quá nhiều tiền"], "answer_idx": 0},
    ],
    # Unit 8
    "u8_d1": [
        {"q_zh": "李老师听说伤心或压力大时吃巧克力有什么作用？", "q_vi": "Cô Lý nghe nói lúc buồn hay áp lực ăn sô-cô-la có tác dụng gì?", "options_zh": ["能使人的心情变得愉快", "能让人马上睡着", "能很快减轻体重"], "options_vi": ["Giúp tâm trạng con người trở nên vui vẻ dễ chịu", "Giúp ngủ ngay lập tức", "Giúp giảm cân nhanh"], "answer_idx": 0},
    ],
    "u8_d_k2": [
        {"q_zh": "遇到堵车时，小李建议怎么调整心情？", "q_vi": "Khi gặp tắc đường, Tiểu Lý gợi ý điều chỉnh tâm trạng bằng cách nào?", "options_zh": ["打开广播听轻松的歌、欣赏路边盛开的花", "不停按喇叭催前面的车", "马上调头回家不去上班"], "options_vi": ["Bật đài nghe nhạc nhẹ và ngắm hoa nở rộ bên đường", "Bấm còi liên tục giục xe trước", "Quay đầu về nhà nghỉ làm luôn"], "answer_idx": 0},
    ],
    "u8_d2": [
        {"q_zh": "孙月和小雨决定这周末去做什么？", "q_vi": "Tôn Nguyệt và Tiểu Vũ quyết định cuối tuần này đi làm gì?", "options_zh": ["带上相机去老街和公园散散步放松心情", "待在房间里看一天手机", "去公司加班写报告"], "options_vi": ["Mang máy ảnh dạo phố cổ và công viên thư giãn tâm trạng", "Ở trong phòng xem điện thoại cả ngày", "Đến công ty tăng ca viết báo cáo"], "answer_idx": 0},
    ],
    "u8_p1": [
        {"q_zh": "艺术家罗丹那句名言告诉我们什么道理？", "q_vi": "Câu danh ngôn của nghệ sĩ Rodin nhắn nhủ điều gì?", "options_zh": ["生活并不缺少美，只要换积极乐观的角度就能发现美", "只有著名的风景名胜才有美", "工作太忙就不可能有好心情"], "options_vi": ["Cuộc sống không thiếu cái đẹp, đổi góc nhìn tích cực sẽ thấy cái đẹp quanh mình", "Chỉ danh lam thắng cảnh nổi tiếng mới đẹp", "Bận việc thì không thể có tâm trạng tốt"], "answer_idx": 0},
    ],
    "u8_p2": [
        {"q_zh": "下面哪件事能使房间充满生气、改善心情？", "q_vi": "Việc nhỏ nào dưới đây giúp căn phòng tràn sức sống và cải thiện tâm trạng?", "options_zh": ["在桌上摆一束鲜花、听一首轻音乐", "把窗户全部关紧不透风", "整天抱怨生活枯燥"], "options_vi": ["Cắm một bó hoa tươi trên bàn, nghe một bản nhạc nhẹ", "Đóng kín hết cửa sổ", "Than phiền cả ngày rằng cuộc sống khô khan"], "answer_idx": 0},
    ],
    # Unit 9
    "u9_d1": [
        {"q_zh": "孙月为什么想放弃减肥？王静怎么劝她？", "q_vi": "Vì sao Tôn Nguyệt muốn bỏ giảm cân và Vương Tĩnh khuyên sao?", "options_zh": ["坚持一月只轻一公斤；王静劝她千万别放弃得继续坚持", "完全没有瘦；王静劝她多吃饼干", "运动受伤了；王静让她休息半年"], "options_vi": ["Tập 1 tháng mới giảm 1kg; Vương Tĩnh khuyên tuyệt đối đừng bỏ mà phải kiên trì tiếp", "Chưa giảm gam nào; Vương Tĩnh khuyên ăn thêm bánh", "Chấn thương khi tập; Vương Tĩnh bảo nghỉ nửa năm"], "answer_idx": 0},
    ],
    "u9_d_k2": [
        {"q_zh": "爱迪生怎么看待那一千多次没成功的实验？", "q_vi": "Edison nhìn nhận hơn một nghìn lần thí nghiệm chưa thành công như thế nào?", "options_zh": ["并不是失败，不过是证明了那些材料不适合做灯丝", "觉得非常伤心并放弃了发明", "认为是助手不够努力"], "options_vi": ["Không phải thất bại, chỉ là chứng minh được các vật liệu đó không hợp làm dây tóc", "Rất đau buồn và bỏ cuộc", "Cho rằng trợ lý chưa đủ cố gắng"], "answer_idx": 0},
    ],
    "u9_d2": [
        {"q_zh": "网球教练认为学员怎样才能提高水平？", "q_vi": "Huấn luyện viên quần vợt cho rằng học viên làm sao mới nâng trình độ được?", "options_zh": ["勇敢面对失误，通过反复练习慢慢熟悉", "换一副最贵的网球拍", "只看别人打球自己不练"], "options_vi": ["Dũng cảm đối diện lỗi sai, qua luyện tập lặp lại sẽ quen dần", "Đổi cây vợt đắt nhất", "Chỉ đứng xem người khác đánh"], "answer_idx": 0},
    ],
    "u9_p1": [
        {"q_zh": "短文为什么说“每一次失败都是一次宝贵的经历”？", "q_vi": "Vì sao đoạn văn nói “mỗi lần thất bại đều là trải nghiệm quý báu”?", "options_zh": ["它能帮我们看清不足，变得更成熟，坚持后终见彩虹", "失败以后就不用再努力了", "失败能马上带来很多钱"], "options_vi": ["Giúp ta nhìn rõ thiếu sót, trưởng thành hơn và kiên trì sẽ thấy cầu vồng", "Thất bại rồi thì khỏi cần cố gắng nữa", "Thất bại mang lại nhiều tiền ngay"], "answer_idx": 0},
    ],
    "u9_p2": [
        {"q_zh": "准备 HSK 考试的过程中，什么是最大的收获？", "q_vi": "Trong quá trình ôn thi HSK, điều gì là thu hoạch lớn nhất?", "options_zh": ["每天坚持积累、一天比一天更自信的努力过程本身", "考试前一天熬夜背书", "只猜答案不做练习"], "options_vi": ["Chính quá trình kiên trì tích lũy mỗi ngày và tự tin hơn từng bước", "Thức trắng đêm trước ngày thi", "Chỉ đoán đáp án không luyện tập"], "answer_idx": 0},
    ],
    # Unit 10
    "u10_d1": [
        {"q_zh": "礼拜天有空的时候，孙月最享受做什么事？", "q_vi": "Chủ nhật có thời gian rảnh, Tôn Nguyệt thích làm việc gì nhất?", "options_zh": ["陪母亲买菜做饭、在阳台上喝茶聊天", "一个人在家睡一整天", "去商场买最贵的衣服"], "options_vi": ["Đi chợ nấu cơm cùng mẹ, uống trà trò chuyện ngoài ban công", "Ngủ một mình cả ngày", "Đi mua quần áo đắt nhất"], "answer_idx": 0},
    ],
    "u10_d_k2": [
        {"q_zh": "李进为什么拒绝了那家跨国公司的高薪工作？", "q_vi": "Vì sao Lý Tiến từ chối công việc lương cao ở công ty đa quốc gia?", "options_zh": ["经常出差加班没时间陪家人，他更看重热爱的教育工作与家庭", "他外语水平不够好", "那家公司离学校太近"], "options_vi": ["Hay đi công tác tăng ca không có thời gian cho gia đình; anh trân trọng việc dạy học và gia đình hơn", "Trình độ ngoại ngữ chưa đủ", "Công ty đó quá gần trường"], "answer_idx": 0},
    ],
    "u10_d2": [
        {"q_zh": "王静最近为什么特别兴奋？", "q_vi": "Vì sao dạo này Vương Tĩnh lại phấn khởi đến vậy?", "options_zh": ["申请的中文硕士被录取了，离当优秀翻译的理想更近了", "中了商场的大奖", "准备去国外度长假"], "options_vi": ["Trúng tuyển chương trình thạc sĩ tiếng Trung, tiến gần ước mơ làm phiên dịch giỏi", "Trúng thưởng lớn ở siêu thị", "Sắp đi nghỉ dài ngày ở nước ngoài"], "answer_idx": 0},
    ],
    "u10_p1": [
        {"q_zh": "关于金钱和幸福的关系，短文是怎么说的？", "q_vi": "Về mối quan hệ giữa tiền bạc và hạnh phúc, đoạn văn nói thế nào?", "options_zh": ["生活需要一定经济条件，不过钱并不是衡量幸福的唯一标准", "钱越多就百分之百越幸福", "幸福跟经济条件完全没关系"], "options_vi": ["Cuộc sống cần điều kiện kinh tế nhất định, nhưng tiền không phải thước đo duy nhất của hạnh phúc", "Càng nhiều tiền chắc chắn 100% càng hạnh phúc", "Hạnh phúc không liên quan gì tới kinh tế"], "answer_idx": 0},
    ],
    "u10_p2": [
        {"q_zh": "怎样才能让幸福永远陪伴着自己？", "q_vi": "Làm thế nào để hạnh phúc luôn đồng hành cùng bạn?", "options_zh": ["在平凡日常中感受满足，带着感谢的心面对生活", "一定要等惊天动地的大事发生", "每天和别人比较谁更有钱"], "options_vi": ["Cảm nhận sự đủ đầy trong ngày thường và sống với trái tim biết ơn", "Phải đợi chuyện thật vĩ đại xảy ra", "Mỗi ngày so bì xem ai giàu hơn"], "answer_idx": 0},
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
