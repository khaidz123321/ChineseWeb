# -*- coding: utf-8 -*-
"""
Câu ví dụ ngắn soạn thêm cho những từ mà giáo trình không có đủ hai câu dễ đọc kèm pinyin và bản dịch.
tools/build_char_breakdowns.py ưu tiên câu trong giáo trình, chỉ lấy câu ở đây để bù cho đủ.
"""

# Những từ mà câu trong giáo trình dùng nghĩa khác (等 = đợi) hoặc dễ nhầm (刚 đứng cạnh 刚才): dùng câu ở đây trước
PREFER_THESE = {"刚", "等", "随便"}

# từ → các câu: (tiếng Trung, pinyin viết liền theo từ, tiếng Việt)
WORD_EXAMPLES = {
    "深": [
        ("这条河很深，别下去。", "Zhè tiáo hé hěn shēn, bié xiàqu.", "Con sông này sâu lắm, đừng xuống."),
    ],
    "熟悉": [
        ("我对这儿很熟悉。", "Wǒ duì zhèr hěn shúxī.", "Tôi rất quen thuộc chỗ này."),
    ],
    "开玩笑": [
        ("别生气，我是跟你开玩笑的。", "Bié shēngqì, wǒ shì gēn nǐ kāi wánxiào de.", "Đừng giận, tôi đùa bạn thôi."),
    ],
    "刚": [
        ("他刚下班，还没吃饭。", "Tā gāng xiàbān, hái méi chī fàn.", "Anh ấy vừa mới tan làm, chưa ăn cơm."),
        ("我刚到家，外面就下雨了。", "Wǒ gāng dào jiā, wàimiàn jiù xià yǔ le.", "Tôi vừa về đến nhà thì trời mưa."),
    ],
    "够": [
        ("我的钱不够，只能买一本。", "Wǒ de qián bú gòu, zhǐ néng mǎi yì běn.", "Tiền của tôi không đủ, chỉ mua được một quyển."),
        ("这些菜够吃吗？", "Zhèxiē cài gòu chī ma?", "Chỗ thức ăn này có đủ ăn không?"),
    ],
    "接受": [
        ("我不能接受这么贵的礼物。", "Wǒ bù néng jiēshòu zhème guì de lǐwù.", "Tôi không thể nhận món quà đắt thế này."),
    ],
    "羡慕": [
        ("我很羡慕你。", "Wǒ hěn xiànmù nǐ.", "Tôi rất ngưỡng mộ bạn."),
        ("我羡慕你的生活。", "Wǒ xiànmù nǐ de shēnghuó.", "Tôi ngưỡng mộ cuộc sống của bạn."),
    ],
    "星星": [
        ("今天晚上的星星真多！", "Jīntiān wǎnshang de xīngxing zhēn duō!", "Tối nay nhiều sao thật!"),
        ("孩子们坐在外面看星星。", "Háizimen zuò zài wàimiàn kàn xīngxing.", "Bọn trẻ ngồi ngoài trời ngắm sao."),
    ],
    "加班": [
        ("他今天又要加班。", "Tā jīntiān yòu yào jiābān.", "Hôm nay anh ấy lại phải tăng ca."),
    ],
    "亮": [
        ("房间里的灯还亮着。", "Fángjiān lǐ de dēng hái liàng zhe.", "Đèn trong phòng vẫn còn sáng."),
        ("天亮了，快起床吧。", "Tiān liàng le, kuài qǐchuáng ba.", "Trời sáng rồi, mau dậy đi."),
    ],
    "自然": [
        ("你多练习，自然会说得好。", "Nǐ duō liànxí, zìrán huì shuō de hǎo.", "Bạn luyện nhiều thì tự nhiên sẽ nói tốt."),
    ],
    "原因": [
        ("他没说迟到的原因。", "Tā méi shuō chídào de yuányīn.", "Anh ấy không nói lý do đi muộn."),
    ],
    "逛": [
        ("周末我想去逛商店。", "Zhōumò wǒ xiǎng qù guàng shāngdiàn.", "Cuối tuần tôi muốn đi dạo cửa hàng."),
        ("我们逛了一下午，什么也没买。", "Wǒmen guàng le yí xiàwǔ, shénme yě méi mǎi.", "Chúng tôi đi dạo cả buổi chiều mà chẳng mua gì."),
    ],
    "短信": [
        ("到家以后给我发个短信。", "Dào jiā yǐhòu gěi wǒ fā gè duǎnxìn.", "Về đến nhà thì nhắn tin cho tôi nhé."),
    ],
    "麻烦": [
        ("麻烦你帮我开一下门。", "Máfan nǐ bāng wǒ kāi yíxià mén.", "Phiền bạn mở cửa giúp tôi."),
    ],
    "好像": [
        ("他好像不太高兴。", "Tā hǎoxiàng bú tài gāoxìng.", "Hình như anh ấy không vui lắm."),
    ],
    "无聊": [
        ("一个人在家很无聊。", "Yí gè rén zài jiā hěn wúliáo.", "Ở nhà một mình rất chán."),
    ],
    "讨厌": [
        ("我最讨厌下雨天。", "Wǒ zuì tǎoyàn xià yǔ tiān.", "Tôi ghét nhất trời mưa."),
    ],
    "镜子": [
        ("她每天出门前都照镜子。", "Tā měi tiān chū mén qián dōu zhào jìngzi.", "Ngày nào trước khi ra ngoài cô ấy cũng soi gương."),
    ],
    "及时": [
        ("谢谢你及时告诉我。", "Xièxie nǐ jíshí gàosu wǒ.", "Cảm ơn bạn đã báo cho tôi kịp thời."),
        ("有问题要及时解决。", "Yǒu wèntí yào jíshí jiějué.", "Có vấn đề thì phải giải quyết kịp thời."),
    ],
    "提供": [
        ("宾馆提供免费的早饭。", "Bīnguǎn tígōng miǎnfèi de zǎofàn.", "Khách sạn phục vụ bữa sáng miễn phí."),
    ],
    "符合": [
        ("他符合我们公司的要求。", "Tā fúhé wǒmen gōngsī de yāoqiú.", "Anh ấy đáp ứng yêu cầu của công ty chúng tôi."),
    ],
    "留": [
        ("你能留下来吃晚饭吗？", "Nǐ néng liú xiàlai chī wǎnfàn ma?", "Bạn ở lại ăn tối được không?"),
        ("他给我留了一个电话号码。", "Tā gěi wǒ liú le yí gè diànhuà hàomǎ.", "Anh ấy để lại cho tôi một số điện thoại."),
    ],
    "判断": [
        ("你怎么判断他说的是真的？", "Nǐ zěnme pànduàn tā shuō de shì zhēn de?", "Làm sao bạn xác định được lời anh ấy là thật?"),
    ],
    "顾客": [
        ("这家商店的顾客很多。", "Zhè jiā shāngdiàn de gùkè hěn duō.", "Cửa hàng này rất đông khách."),
        ("她对每位顾客都很热情。", "Tā duì měi wèi gùkè dōu hěn rèqíng.", "Cô ấy nhiệt tình với mọi khách hàng."),
    ],
    "约会": [
        ("周末我和男朋友有个约会。", "Zhōumò wǒ hé nánpéngyou yǒu gè yuēhuì.", "Cuối tuần tôi có buổi hẹn với bạn trai."),
        ("他每次约会都会提前十分钟到。", "Tā měi cì yuēhuì dōu huì tíqián shí fēnzhōng dào.", "Lần nào hẹn hò anh ấy cũng đến sớm 10 phút."),
    ],
    "提": [
        ("他提了一个很好的问题。", "Tā tí le yí gè hěn hǎo de wèntí.", "Anh ấy nêu một câu hỏi rất hay."),
    ],
    "赚": [
        ("他每个月赚多少钱？", "Tā měi gè yuè zhuàn duōshao qián?", "Mỗi tháng anh ấy kiếm được bao nhiêu tiền?"),
        ("做这个生意很难赚到钱。", "Zuò zhège shēngyi hěn nán zhuàn dào qián.", "Việc buôn bán này rất khó kiếm ra tiền."),
    ],
    "提醒": [
        ("请提醒我明天带护照。", "Qǐng tíxǐng wǒ míngtiān dài hùzhào.", "Nhắc tôi mai mang hộ chiếu nhé."),
    ],
    "乱": [
        ("你的房间太乱了，快打扫一下。", "Nǐ de fángjiān tài luàn le, kuài dǎsǎo yíxià.", "Phòng con bừa quá, mau dọn đi."),
        ("别乱说，他不是那样的人。", "Bié luàn shuō, tā bú shì nàyàng de rén.", "Đừng nói lung tung, anh ấy không phải người như vậy."),
    ],
    "谈": [
        ("我想跟你谈一件事。", "Wǒ xiǎng gēn nǐ tán yí jiàn shì.", "Tôi muốn nói với bạn một chuyện."),
        ("经理正在跟客人谈生意。", "Jīnglǐ zhèngzài gēn kèrén tán shēngyi.", "Giám đốc đang bàn chuyện làm ăn với khách."),
    ],
    "一切": [
        ("别担心，一切都会好的。", "Bié dānxīn, yíqiè dōu huì hǎo de.", "Đừng lo, mọi thứ rồi sẽ ổn."),
    ],
    "顺利": [
        ("祝你工作顺利！", "Zhù nǐ gōngzuò shùnlì!", "Chúc bạn công việc thuận lợi!"),
    ],
    "感谢": [
        ("非常感谢您的帮助。", "Fēicháng gǎnxiè nín de bāngzhù.", "Rất cảm ơn sự giúp đỡ của ông/bà."),
    ],
    "消息": [
        ("我告诉你一个好消息。", "Wǒ gàosu nǐ yí gè hǎo xiāoxi.", "Tôi báo cho bạn một tin vui."),
    ],
    "工资": [
        ("这家公司的工资很高。", "Zhè jiā gōngsī de gōngzī hěn gāo.", "Lương của công ty này rất cao."),
    ],
    "知识": [
        ("看书可以学到很多知识。", "Kàn shū kěyǐ xuédào hěn duō zhīshi.", "Đọc sách có thể học được nhiều kiến thức."),
    ],
    "不得不": [
        ("雨太大，我们不得不坐出租车。", "Yǔ tài dà, wǒmen bù dé bù zuò chūzūchē.", "Mưa to quá, chúng tôi đành phải đi taxi."),
    ],
    "顺便": [
        ("你去超市的时候，顺便买点儿水果。", "Nǐ qù chāoshì de shíhou, shùnbiàn mǎi diǎnr shuǐguǒ.", "Bạn đi siêu thị thì tiện mua ít trái cây nhé."),
    ],
    "台": [
        ("我想买一台新电脑。", "Wǒ xiǎng mǎi yì tái xīn diànnǎo.", "Tôi muốn mua một chiếc máy tính mới."),
    ],
    "光": [
        ("别光说话，快吃饭吧。", "Bié guāng shuō huà, kuài chī fàn ba.", "Đừng chỉ nói chuyện, mau ăn cơm đi."),
    ],
    "制冷": [
        ("这个空调制冷很快。", "Zhège kōngtiáo zhìlěng hěn kuài.", "Cái điều hòa này làm lạnh rất nhanh."),
    ],
    "现金": [
        ("对不起，我没带现金。", "Duìbuqǐ, wǒ méi dài xiànjīn.", "Xin lỗi, tôi không mang tiền mặt."),
    ],
    "信用卡": [
        ("这里可以用信用卡吗？", "Zhèlǐ kěyǐ yòng xìnyòngkǎ ma?", "Ở đây dùng thẻ tín dụng được không?"),
    ],
    "邀请": [
        ("他邀请我参加他的生日会。", "Tā yāoqǐng wǒ cānjiā tā de shēngrì huì.", "Anh ấy mời tôi dự tiệc sinh nhật."),
    ],
    "葡萄": [
        ("这些葡萄又大又甜。", "Zhèxiē pútao yòu dà yòu tián.", "Chỗ nho này vừa to vừa ngọt."),
        ("我买了一斤葡萄。", "Wǒ mǎi le yì jīn pútao.", "Tôi đã mua nửa cân nho."),
    ],
    "艺术": [
        ("她从小就喜欢艺术。", "Tā cóngxiǎo jiù xǐhuan yìshù.", "Cô ấy thích nghệ thuật từ nhỏ."),
    ],
    "优点": [
        ("每个人都有优点和缺点。", "Měi gè rén dōu yǒu yōudiǎn hé quēdiǎn.", "Ai cũng có ưu điểm và khuyết điểm."),
    ],
    "年龄": [
        ("他们俩的年龄差不多。", "Tāmen liǎ de niánlíng chàbuduō.", "Tuổi của hai người họ gần bằng nhau."),
        ("不同年龄的人有不同的爱好。", "Bùtóng niánlíng de rén yǒu bùtóng de àihào.", "Người ở độ tuổi khác nhau có sở thích khác nhau."),
    ],
    "浪费": [
        ("不要浪费时间。", "Bú yào làngfèi shíjiān.", "Đừng lãng phí thời gian."),
    ],
    "受到": [
        ("他的歌受到很多人的欢迎。", "Tā de gē shòudào hěn duō rén de huānyíng.", "Bài hát của anh ấy được nhiều người yêu thích."),
    ],
    "寄": [
        ("我想给妈妈寄一封信。", "Wǒ xiǎng gěi māma jì yì fēng xìn.", "Tôi muốn gửi cho mẹ một bức thư."),
    ],
    "售货员": [
        ("那位售货员很热情。", "Nà wèi shòuhuòyuán hěn rèqíng.", "Người bán hàng đó rất nhiệt tình."),
        ("你去问问售货员吧。", "Nǐ qù wènwen shòuhuòyuán ba.", "Bạn đi hỏi nhân viên bán hàng xem."),
    ],
    "袜子": [
        ("我买了两双袜子。", "Wǒ mǎi le liǎng shuāng wàzi.", "Tôi đã mua hai đôi tất."),
        ("天冷了，多穿一双袜子。", "Tiān lěng le, duō chuān yì shuāng wàzi.", "Trời lạnh rồi, mang thêm một đôi tất đi."),
    ],
    "打扰": [
        ("对不起，打扰一下。", "Duìbuqǐ, dǎrǎo yíxià.", "Xin lỗi, làm phiền một chút."),
        ("他在休息，别打扰他。", "Tā zài xiūxi, bié dǎrǎo tā.", "Anh ấy đang nghỉ, đừng làm phiền anh ấy."),
    ],
    "百分之": [
        ("我们班百分之六十是女生。", "Wǒmen bān bǎi fēn zhī liùshí shì nǚshēng.", "Lớp tôi 60% là nữ."),
    ],
    "皮肤": [
        ("她的皮肤很白。", "Tā de pífū hěn bái.", "Da cô ấy rất trắng."),
    ],
    "尝": [
        ("你尝一下这个菜。", "Nǐ cháng yíxià zhège cài.", "Bạn nếm thử món này xem."),
        ("我尝了一口，味道很好。", "Wǒ cháng le yì kǒu, wèidao hěn hǎo.", "Tôi nếm một miếng, vị rất ngon."),
    ],
    "方面": [
        ("他在学习方面很努力。", "Tā zài xuéxí fāngmiàn hěn nǔlì.", "Về mặt học tập, anh ấy rất cố gắng."),
    ],
    "内": [
        ("请在三天内回答我。", "Qǐng zài sān tiān nèi huídá wǒ.", "Hãy trả lời tôi trong vòng ba ngày."),
    ],
    "修理": [
        ("我的自行车坏了，要修理一下。", "Wǒ de zìxíngchē huài le, yào xiūlǐ yíxià.", "Xe đạp của tôi hỏng rồi, phải sửa lại."),
    ],
    "支持": [
        ("谢谢大家对我的支持。", "Xièxie dàjiā duì wǒ de zhīchí.", "Cảm ơn mọi người đã ủng hộ tôi."),
        ("爸爸支持我学汉语。", "Bàba zhīchí wǒ xué Hànyǔ.", "Bố ủng hộ tôi học tiếng Trung."),
    ],
    "举行": [
        ("明天学校举行足球比赛。", "Míngtiān xuéxiào jǔxíng zúqiú bǐsài.", "Ngày mai trường tổ chức thi đấu bóng đá."),
        ("会议在三楼举行。", "Huìyì zài sān lóu jǔxíng.", "Cuộc họp diễn ra ở tầng ba."),
    ],
    "满": [
        ("杯子已经满了，别倒了。", "Bēizi yǐjīng mǎn le, bié dào le.", "Cốc đầy rồi, đừng rót nữa."),
    ],
    "会员卡": [
        ("有会员卡可以打九折。", "Yǒu huìyuánkǎ kěyǐ dǎ jiǔ zhé.", "Có thẻ thành viên được giảm 10%."),
    ],
    "情况": [
        ("你能介绍一下公司的情况吗？", "Nǐ néng jièshào yíxià gōngsī de qíngkuàng ma?", "Bạn giới thiệu tình hình công ty một chút được không?"),
    ],
    "例如": [
        ("我喜欢运动，例如跑步、游泳。", "Wǒ xǐhuan yùndòng, lìrú pǎobù, yóuyǒng.", "Tôi thích thể thao, ví dụ như chạy bộ, bơi."),
    ],
    "举办": [
        ("学校下个月举办汉语比赛。", "Xuéxiào xià gè yuè jǔbàn Hànyǔ bǐsài.", "Tháng sau trường tổ chức cuộc thi tiếng Trung."),
    ],
    "各": [
        ("各位同学，大家好！", "Gè wèi tóngxué, dàjiā hǎo!", "Chào tất cả các bạn!"),
        ("超市里有各种水果。", "Chāoshì lǐ yǒu gè zhǒng shuǐguǒ.", "Trong siêu thị có các loại trái cây."),
    ],
    "降低": [
        ("公司决定降低手机的价格。", "Gōngsī juédìng jiàngdī shǒujī de jiàgé.", "Công ty quyết định giảm giá điện thoại."),
    ],
    "流血": [
        ("你的手流血了，快去医院。", "Nǐ de shǒu liúxiě le, kuài qù yīyuàn.", "Tay bạn chảy máu rồi, mau đi bệnh viện."),
    ],
    "擦": [
        ("请把桌子擦干净。", "Qǐng bǎ zhuōzi cā gānjìng.", "Hãy lau sạch bàn."),
        ("他擦了擦脸上的汗。", "Tā cā le cā liǎn shang de hàn.", "Anh ấy lau mồ hôi trên mặt."),
    ],
    "气候": [
        ("昆明的气候很好，不冷也不热。", "Kūnmíng de qìhòu hěn hǎo, bù lěng yě bú rè.", "Khí hậu Côn Minh rất tốt, không lạnh cũng không nóng."),
    ],
    "严重": [
        ("他的感冒很严重。", "Tā de gǎnmào hěn yánzhòng.", "Anh ấy bị cảm rất nặng."),
    ],
    "窗户": [
        ("外面冷，把窗户关上吧。", "Wàimiàn lěng, bǎ chuānghu guān shang ba.", "Ngoài trời lạnh, đóng cửa sổ lại đi."),
    ],
    "动作": [
        ("请跟着我做这个动作。", "Qǐng gēn zhe wǒ zuò zhège dòngzuò.", "Hãy làm động tác này theo tôi."),
    ],
    "帅": [
        ("你穿这件衬衫真帅！", "Nǐ chuān zhè jiàn chènshān zhēn shuài!", "Bạn mặc áo sơ mi này đẹp trai thật!"),
    ],
    "来不及": [
        ("快点儿，要来不及了！", "Kuài diǎnr, yào láibují le!", "Nhanh lên, sắp không kịp rồi!"),
    ],
    "反对": [
        ("爸爸反对我一个人去旅游。", "Bàba fǎnduì wǒ yí gè rén qù lǚyóu.", "Bố phản đối việc tôi đi du lịch một mình."),
    ],
    "大夫": [
        ("大夫，我嗓子疼。", "Dàifu, wǒ sǎngzi téng.", "Bác sĩ ơi, tôi đau họng."),
    ],
    "植物": [
        ("他家里有很多植物。", "Tā jiā lǐ yǒu hěn duō zhíwù.", "Trong nhà anh ấy có rất nhiều cây."),
    ],
    "超过": [
        ("今天的气温超过了三十五度。", "Jīntiān de qìwēn chāoguò le sānshíwǔ dù.", "Nhiệt độ hôm nay vượt quá 35 độ."),
    ],
    "指": [
        ("他指着地图告诉我怎么走。", "Tā zhǐ zhe dìtú gàosu wǒ zěnme zǒu.", "Anh ấy chỉ vào bản đồ bảo tôi đi thế nào."),
    ],
    "精神": [
        ("他今天精神很好。", "Tā jīntiān jīngshén hěn hǎo.", "Hôm nay tinh thần anh ấy rất tốt."),
        ("她虽然病了，可是精神还不错。", "Tā suīrán bìng le, kěshì jīngshén hái búcuò.", "Tuy ốm nhưng tinh thần cô ấy vẫn khá tốt."),
    ],
    "数字": [
        ("八是中国人喜欢的数字。", "Bā shì Zhōngguórén xǐhuan de shùzì.", "Số tám là con số người Trung Quốc thích."),
    ],
    "说明": [
        ("请你说明一下为什么没来。", "Qǐng nǐ shuōmíng yíxià wèi shénme méi lái.", "Hãy giải thích vì sao bạn không đến."),
    ],
    "肚子": [
        ("我肚子有点儿疼。", "Wǒ dùzi yǒudiǎnr téng.", "Tôi hơi đau bụng."),
        ("肚子饿了，我们去吃饭吧。", "Dùzi è le, wǒmen qù chī fàn ba.", "Đói bụng rồi, chúng ta đi ăn đi."),
    ],
    "烦恼": [
        ("别为小事烦恼。", "Bié wèi xiǎoshì fánnǎo.", "Đừng phiền não vì chuyện nhỏ."),
    ],
    "掉": [
        ("你的手机掉在地上了。", "Nǐ de shǒujī diào zài dìshang le.", "Điện thoại của bạn rơi xuống đất rồi."),
        ("他把蛋糕都吃掉了。", "Tā bǎ dàngāo dōu chī diào le.", "Anh ấy ăn hết cái bánh kem rồi."),
    ],
    "亲戚": [
        ("过年时亲戚们都来我家。", "Guònián shí qīnqi men dōu lái wǒ jiā.", "Tết đến, họ hàng đều tới nhà tôi."),
    ],
    "伤心": [
        ("她伤心得哭了。", "Tā shāngxīn de kū le.", "Cô ấy buồn đến phát khóc."),
    ],
    "景色": [
        ("这里的景色真美！", "Zhèlǐ de jǐngsè zhēn měi!", "Phong cảnh ở đây đẹp thật!"),
    ],
    "放松": [
        ("听音乐可以让人放松。", "Tīng yīnyuè kěyǐ ràng rén fàngsōng.", "Nghe nhạc giúp người ta thư giãn."),
    ],
    "回忆": [
        ("这些照片都是美好的回忆。", "Zhèxiē zhàopiàn dōu shì měihǎo de huíyì.", "Những bức ảnh này đều là kỷ niệm đẹp."),
    ],
    "发生": [
        ("昨天发生了什么事？", "Zuótiān fāshēng le shénme shì?", "Hôm qua đã xảy ra chuyện gì?"),
    ],
    "师傅": [
        ("师傅，请去火车站。", "Shīfu, qǐng qù huǒchēzhàn.", "Bác tài ơi, cho cháu ra ga tàu."),
    ],
    "大使馆": [
        ("我要去大使馆办签证。", "Wǒ yào qù dàshǐguǎn bàn qiānzhèng.", "Tôi phải đến đại sứ quán làm visa."),
    ],
    "距离": [
        ("两个城市的距离不远。", "Liǎng gè chéngshì de jùlí bù yuǎn.", "Khoảng cách giữa hai thành phố không xa."),
    ],
    "耐心": [
        ("王老师对学生很有耐心。", "Wáng lǎoshī duì xuésheng hěn yǒu nàixīn.", "Thầy Vương rất kiên nhẫn với học sinh."),
    ],
    "生命": [
        ("生命中最重要的东西往往就在我们身边。", "Shēngmìng zhōng zuì zhòngyào de dōngxi wǎngwǎng jiù zài wǒmen shēnbiān.", "Điều quan trọng nhất trong cuộc sống thường ở ngay bên cạnh chúng ta."),
        ("我们要珍惜生命，坚持锻炼身体。", "Wǒmen yào zhēnxī shēngmìng, jiānchí duànliàn shēntǐ.", "Chúng ta cần trân trọng sự sống và kiên trì tập thể dục."),
    ],
    "到处": [
        ("公园里到处都是人。", "Gōngyuán lǐ dàochù dōu shì rén.", "Trong công viên chỗ nào cũng có người."),
    ],
    "科学": [
        ("这种方法很科学。", "Zhè zhǒng fāngfǎ hěn kēxué.", "Phương pháp này rất khoa học."),
    ],
    "证明": [
        ("他想证明自己是对的。", "Tā xiǎng zhèngmíng zìjǐ shì duì de.", "Anh ấy muốn chứng minh mình đúng."),
    ],
    "积极": [
        ("他上课很积极。", "Tā shàngkè hěn jījí.", "Anh ấy rất hăng hái trong giờ học."),
    ],
    "得": [
        ("时间不早了，我得走了。", "Shíjiān bù zǎo le, wǒ děi zǒu le.", "Muộn rồi, tôi phải đi đây."),
    ],
    "主意": [
        ("这个主意不错！", "Zhège zhǔyi búcuò!", "Ý này hay đấy!"),
    ],
    "国际": [
        ("这是一次国际比赛。", "Zhè shì yí cì guójì bǐsài.", "Đây là một cuộc thi quốc tế."),
    ],
    "赢": [
        ("昨天的比赛谁赢了？", "Zuótiān de bǐsài shéi yíng le?", "Trận đấu hôm qua ai thắng?"),
    ],
    "随便": [
        ("这些水果你随便吃。", "Zhèxiē shuǐguǒ nǐ suíbiàn chī.", "Chỗ trái cây này bạn cứ ăn thoải mái."),
        ("别客气，随便坐。", "Bié kèqi, suíbiàn zuò.", "Đừng khách sáo, cứ ngồi tự nhiên."),
    ],
    "汗": [
        ("天太热，我出了很多汗。", "Tiān tài rè, wǒ chū le hěn duō hàn.", "Trời nóng quá, tôi ra nhiều mồ hôi."),
        ("跑完步，他脸上都是汗。", "Pǎo wán bù, tā liǎn shang dōu shì hàn.", "Chạy bộ xong, mặt anh ấy đầy mồ hôi."),
    ],
    "作家": [
        ("她是一位有名的作家。", "Tā shì yí wèi yǒumíng de zuòjiā.", "Cô ấy là một nhà văn nổi tiếng."),
    ],
    "当时": [
        ("当时他刚毕业，还没有什么工作经验。", "Dāngshí tā gāng bìyè, hái méiyǒu shénme gōngzuò jīngyàn.", "Lúc đó anh ấy vừa mới tốt nghiệp, chưa có nhiều kinh nghiệm làm việc."),
        ("这件事发生得太突然，当时大家都没想到。", "Zhè jiàn shì fāshēng de tài tūrán, dāngshí dàjiā dōu méi xiǎngdào.", "Chuyện này xảy ra quá đột ngột, lúc đó ai cũng không ngờ tới."),
    ],
    "正确": [
        ("你的回答完全正确。", "Nǐ de huídá wánquán zhèngquè.", "Câu trả lời của bạn hoàn toàn đúng."),
    ],
    "理想": [
        ("我的理想是当一名老师。", "Wǒ de lǐxiǎng shì dāng yì míng lǎoshī.", "Ước mơ của tôi là làm giáo viên."),
        ("他找到了理想的工作。", "Tā zhǎodào le lǐxiǎng de gōngzuò.", "Anh ấy đã tìm được công việc lý tưởng."),
    ],
    "取得": [
        ("他取得了很好的成绩。", "Tā qǔdé le hěn hǎo de chéngjì.", "Anh ấy đạt được thành tích rất tốt."),
    ],
    "至少": [
        ("每天至少要喝八杯水。", "Měi tiān zhìshǎo yào hē bā bēi shuǐ.", "Mỗi ngày phải uống ít nhất tám cốc nước."),
        ("从这儿到机场至少要一个小时。", "Cóng zhèr dào jīchǎng zhìshǎo yào yí gè xiǎoshí.", "Từ đây ra sân bay mất ít nhất một tiếng."),
    ],
    "总结": [
        ("我们来总结一下今天的内容。", "Wǒmen lái zǒngjié yíxià jīntiān de nèiróng.", "Chúng ta cùng tổng kết nội dung hôm nay."),
        ("他很会总结经验。", "Tā hěn huì zǒngjié jīngyàn.", "Anh ấy rất biết đúc kết kinh nghiệm."),
    ],
    "许多": [
        ("我在这儿认识了许多朋友。", "Wǒ zài zhèr rènshi le xǔduō péngyou.", "Tôi quen được rất nhiều bạn ở đây."),
    ],
    "区别": [
        ("这两个词有什么区别？", "Zhè liǎng gè cí yǒu shénme qūbié?", "Hai từ này khác nhau thế nào?"),
        ("这两件衣服的区别不大。", "Zhè liǎng jiàn yīfu de qūbié bú dà.", "Hai cái áo này không khác nhau mấy."),
    ],
    "暂时": [
        ("我暂时住在朋友家。", "Wǒ zànshí zhù zài péngyou jiā.", "Tôi tạm thời ở nhà bạn."),
        ("困难只是暂时的。", "Kùnnan zhǐshì zànshí de.", "Khó khăn chỉ là tạm thời."),
    ],
    "面对": [
        ("我们要勇敢面对问题。", "Wǒmen yào yǒnggǎn miànduì wèntí.", "Chúng ta phải dũng cảm đối mặt với vấn đề."),
    ],
    "勇敢": [
        ("他是一个勇敢的孩子。", "Tā shì yí gè yǒnggǎn de háizi.", "Nó là một đứa trẻ dũng cảm."),
    ],
    "取": [
        ("我要去银行取钱。", "Wǒ yào qù yínháng qǔ qián.", "Tôi phải ra ngân hàng rút tiền."),
        ("他去机场取行李了。", "Tā qù jīchǎng qǔ xíngli le.", "Anh ấy ra sân bay lấy hành lý rồi."),
    ],
    "礼拜天": [
        ("这个礼拜天你有空儿吗？", "Zhège lǐbàitiān nǐ yǒu kòngr ma?", "Chủ nhật này bạn rảnh không?"),
    ],
    "空儿": [
        ("有空儿来我家玩儿吧。", "Yǒu kòngr lái wǒ jiā wánr ba.", "Rảnh thì đến nhà tôi chơi nhé."),
    ],
    "母亲": [
        ("他的母亲是一位医生。", "Tā de mǔqīn shì yí wèi yīshēng.", "Mẹ của anh ấy là bác sĩ."),
    ],
    "永远": [
        ("我永远不会忘记你。", "Wǒ yǒngyuǎn bú huì wàngjì nǐ.", "Tôi sẽ mãi mãi không quên bạn."),
    ],
    "方向": [
        ("你走错方向了。", "Nǐ zǒu cuò fāngxiàng le.", "Bạn đi nhầm hướng rồi."),
        ("地铁站在哪个方向？", "Dìtiězhàn zài nǎge fāngxiàng?", "Ga tàu điện ngầm ở hướng nào?"),
    ],
    "优秀": [
        ("她是一个优秀的学生。", "Tā shì yí gè yōuxiù de xuésheng.", "Cô ấy là một học sinh xuất sắc."),
    ],
    "硕士": [
        ("我姐姐正在读硕士。", "Wǒ jiějie zhèngzài dú shuòshì.", "Chị tôi đang học thạc sĩ."),
    ],
    "翻译": [
        ("请帮我翻译一下这个句子。", "Qǐng bāng wǒ fānyì yíxià zhège jùzi.", "Dịch giúp tôi câu này với."),
    ],
    "确实": [
        ("这家饭馆的菜确实好吃。", "Zhè jiā fànguǎn de cài quèshí hǎochī.", "Món ăn của quán này đúng là ngon."),
    ],
    "兴奋": [
        ("听到这个消息，她兴奋极了。", "Tīngdào zhège xiāoxi, tā xīngfèn jí le.", "Nghe tin này, cô ấy phấn khích vô cùng."),
        ("明天去旅游，孩子们很兴奋。", "Míngtiān qù lǚyóu, háizimen hěn xīngfèn.", "Mai được đi du lịch, bọn trẻ rất háo hức."),
    ],
    "拉": [
        ("这个门要拉，不要推。", "Zhège mén yào lā, bú yào tuī.", "Cửa này phải kéo, đừng đẩy."),
        ("妈妈拉着孩子的手过马路。", "Māma lā zhe háizi de shǒu guò mǎlù.", "Mẹ nắm tay con qua đường."),
    ],
    "建议": [
        ("医生建议我多休息。", "Yīshēng jiànyì wǒ duō xiūxi.", "Bác sĩ khuyên tôi nghỉ ngơi nhiều hơn."),
    ],
    "职业": [
        ("你父亲的职业是什么？", "Nǐ fùqīn de zhíyè shì shénme?", "Bố bạn làm nghề gì?"),
    ],
    "将来": [
        ("你将来想做什么工作？", "Nǐ jiānglái xiǎng zuò shénme gōngzuò?", "Sau này bạn muốn làm nghề gì?"),
    ],
    "发展": [
        ("这个城市发展得很快。", "Zhège chéngshì fāzhǎn de hěn kuài.", "Thành phố này phát triển rất nhanh."),
    ],
    "躺": [
        ("他躺在床上看书。", "Tā tǎng zài chuáng shang kàn shū.", "Anh ấy nằm trên giường đọc sách."),
        ("你不舒服就躺一会儿吧。", "Nǐ bù shūfu jiù tǎng yíhuìr ba.", "Không khỏe thì nằm nghỉ một lát đi."),
    ],
    "困": [
        ("我昨天睡得很晚，现在很困。", "Wǒ zuótiān shuì de hěn wǎn, xiànzài hěn kùn.", "Hôm qua tôi ngủ muộn, giờ buồn ngủ lắm."),
        ("你困了就去睡吧。", "Nǐ kùn le jiù qù shuì ba.", "Buồn ngủ thì đi ngủ đi."),
    ],
    "经济": [
        ("这几年那里的经济很好。", "Zhè jǐ nián nàlǐ de jīngjì hěn hǎo.", "Mấy năm nay kinh tế ở đó rất tốt."),
    ],
    "条件": [
        ("那个学校的条件很好。", "Nàge xuéxiào de tiáojiàn hěn hǎo.", "Điều kiện của trường đó rất tốt."),
    ],
    "富": [
        ("他家以前不富，现在好多了。", "Tā jiā yǐqián bú fù, xiànzài hǎo duō le.", "Nhà anh ấy trước không giàu, giờ khá hơn nhiều rồi."),
        ("富人不一定都快乐。", "Fù rén bù yídìng dōu kuàilè.", "Người giàu chưa chắc đã vui."),
    ],
    "穷": [
        ("他小时候家里很穷。", "Tā xiǎoshíhou jiā lǐ hěn qióng.", "Hồi nhỏ nhà anh ấy rất nghèo."),
        ("虽然穷，但他们过得很快乐。", "Suīrán qióng, dàn tāmen guò de hěn kuàilè.", "Tuy nghèo nhưng họ sống rất vui."),
    ],
    "等": [
        ("超市里有水果、牛奶、面包等。", "Chāoshì lǐ yǒu shuǐguǒ, niúnǎi, miànbāo děng.", "Trong siêu thị có trái cây, sữa, bánh mì, v.v."),
        ("我喜欢跑步、游泳等运动。", "Wǒ xǐhuan pǎobù, yóuyǒng děng yùndòng.", "Tôi thích các môn như chạy bộ, bơi lội, v.v."),
    ],
    "由于": [
        ("由于下雨，比赛取消了。", "Yóuyú xià yǔ, bǐsài qǔxiāo le.", "Do trời mưa, trận đấu bị hủy."),
    ],
    "比如": [
        ("我喜欢吃水果，比如苹果、香蕉。", "Wǒ xǐhuan chī shuǐguǒ, bǐrú píngguǒ, xiāngjiāo.", "Tôi thích ăn trái cây, ví dụ như táo, chuối."),
    ],
    "橡皮": [
        ("能借我用一下橡皮吗？", "Néng jiè wǒ yòng yíxià xiàngpí ma?", "Cho mình mượn cục tẩy được không?"),
        ("写错了没关系，可以用橡皮擦掉。", "Xiě cuò le méi guānxi, kěyǐ yòng xiàngpí cā diào.", "Viết sai không sao, có thể dùng tẩy xóa đi."),
    ],
    "糖": [
        ("咖啡里要放糖吗？", "Kāfēi lǐ yào fàng táng ma?", "Cà phê có cho đường không?"),
        ("小孩子不能吃太多糖。", "Xiǎo háizi bù néng chī tài duō táng.", "Trẻ nhỏ không được ăn nhiều kẹo quá."),
    ],
    "低": [
        ("今天的气温很低。", "Jīntiān de qìwēn hěn dī.", "Nhiệt độ hôm nay rất thấp."),
    ],
    "答案": [
        ("你知道这个问题的答案吗？", "Nǐ zhīdào zhège wèntí de dá'àn ma?", "Bạn có biết đáp án của câu này không?"),
    ],
}
