"""
Core Textbook Texts (课文 — Dialogues & Reading Essays) for Giáo trình chuẩn HSK 4 · Tập 1 (Units 1–10).
Every chapter includes:
  - 2 textbook-aligned dialogues (角色对话) faithful to each lesson's scenarios & characters
  - 2 textbook-aligned short reading essays (课文短文阅读) showcasing that chapter's core grammar & vocabulary
Used across:
  1. Unit 'Bài khóa (课文)' reading & synced listening tab
  2. Monologue / Roleplay Read-Aloud Studio with dedicated 4-criterion grading
"""

BOOK_UNIT_TEXTS = {
    1: {
        "dialogues": [
            {
                "id": "u1_d1",
                "title_zh": "课文一 · 孙月和王静聊王静的男朋友",
                "title_vi": "Bài khóa 1 · Tôn Nguyệt và Vương Tĩnh nói chuyện về bạn trai của Vương Tĩnh",
                "setting_zh": "孙月和王静聊王静的男朋友。",
                "setting_vi": "Tôn Nguyệt và Vương Tĩnh trò chuyện về bạn trai Lý Tiến của Vương Tĩnh.",
                "grammar_tags": ["不仅……也……", "印象", "熟悉"],
                "turns": [
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "听说你男朋友李进跟你是一个学校的，是你同学吗？", "py": "Tīngshuō nǐ nánpéngyou Lǐ Jìn gēn nǐ shì yī gè xuéxiào de, shì nǐ tóngxué ma?", "vi": "Nghe nói bạn trai cậu Lý Tiến học cùng trường với cậu, có phải bạn cùng lớp không?"},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "是的，他学的是新闻，我学的是法律，我和他不是一个班。", "py": "Shì de, tā xué de shì xīnwén, wǒ xué de shì fǎlǜ, wǒ hé tā búshì yī gè bān.", "vi": "Đúng vậy, anh ấy học báo chí, còn mình học luật, tụi mình không học cùng lớp."},
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "那你们俩是怎么认识的？", "py": "Nà nǐmen liǎ shì zěnme rènshi de?", "vi": "Thế hai người quen nhau như thế nào?"},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "我们是在一次足球比赛中认识的。我们班跟他们班比赛，他一个人踢进两个球，我对他印象很深，后来就慢慢熟悉了。", "py": "Wǒmen shì zài yī cì zúqiú bǐsài zhōng rènshi de. Wǒmen bān gēn tāmen bān bǐsài, tā yī gè rén tī jìn liǎng gè qiú, wǒ duì tā yìnxiàng hěn shēn, hòulái jiù mànmàn shúxī le.", "vi": "Tụi mình quen nhau trong một trận đấu bóng đá. Lớp mình đấu với lớp anh ấy, một mình anh ấy sút vào 2 bàn, mình ấn tượng về anh ấy rất sâu, sau đó dần quen thân."},
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "你为什么喜欢他？", "py": "Nǐ wèishénme xǐhuan tā?", "vi": "Vì sao cậu lại thích anh ấy?"},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "他不仅足球踢得好，性格也不错。", "py": "Tā bùjǐn zúqiú tī de hǎo, xìnggé yě búcuò.", "vi": "Anh ấy không những đá bóng giỏi mà tính cách cũng rất tốt."}
                ]
            },
            {
                "id": "u1_d2",
                "title_zh": "课文三 · 高老师和李老师聊结婚后的生活",
                "title_vi": "Bài khóa 3 · Cô Cao và thầy Lý trò chuyện về cuộc sống sau hôn nhân",
                "setting_zh": "高老师和李老师聊结婚后的生活。",
                "setting_vi": "Cô Cao và thầy Lý trò chuyện về cuộc sống sau khi kết hôn.",
                "grammar_tags": ["刚", "缺点", "接受"],
                "turns": [
                    {"speaker": "Cô Cao", "speaker_zh": "高老师", "zh": "听说您跟妻子结婚快二十年了？", "py": "Tīngshuō nín gēn qīzi jiéhūn kuài èrshí nián le?", "vi": "Nghe nói thầy với vợ cưới nhau gần 20 năm rồi ạ?"},
                    {"speaker": "Thầy Lý", "speaker_zh": "李老师", "zh": "到6月9号，我们就结婚二十年了。这么多年，我们的生活一直挺幸福的。", "py": "Dào liù yuè jiǔ hào, wǒmen jiù jiéhūn èrshí nián le. Zhème duō nián, wǒmen de shēnghuó yīzhí tǐng xìngfú de.", "vi": "Đến ngày 9 tháng 6 là tụi tôi cưới nhau tròn 20 năm. Bao nhiêu năm nay cuộc sống vẫn khá hạnh phúc."},
                    {"speaker": "Cô Cao", "speaker_zh": "高老师", "zh": "我和丈夫刚结婚的时候，每天都觉得很新鲜，在一起有说不完的话。但是现在……", "py": "Wǒ hé zhàngfu gāng jiéhūn de shíhou, měitiān dōu juéde hěn xīnxiān, zài yīqǐ yǒu shuō bu wán de huà. Dànshì xiànzài……", "vi": "Em và chồng hồi mới cưới ngày nào cũng thấy mới mẻ, ở cạnh nhau có chuyện nói mãi không hết. Nhưng bây giờ……"},
                    {"speaker": "Thầy Lý", "speaker_zh": "李老师", "zh": "两个人共同生活，只有浪漫和新鲜感是不够的。", "py": "Liǎng gè rén gòngtóng shēnghuó, zhǐyǒu làngmàn hé xīnxiāngǎn shì búgòu de.", "vi": "Hai người sống chung với nhau, chỉ có lãng mạn và cảm giác mới mẻ là chưa đủ đâu."},
                    {"speaker": "Cô Cao", "speaker_zh": "高老师", "zh": "您说得对！我现在每天看到的都是他的缺点。", "py": "Nín shuō de duì! Wǒ xiànzài měitiān kàndào de dōu shì tā de quēdiǎn.", "vi": "Thầy nói đúng lắm! Giờ em ngày nào nhìn cũng toàn thấy khuyết điểm của anh ấy."},
                    {"speaker": "Thầy Lý", "speaker_zh": "李老师", "zh": "两个人在一起时间长了，就会有很多问题。只有接受了他的缺点，你们才能更好地一起生活。", "py": "Liǎng gè rén zài yīqǐ shíjiān cháng le, jiù huì yǒu hěn duō wèntí. Zhǐyǒu jiēshòu le tā de quēdiǎn, nǐmen cái néng gèng hǎo de yīqǐ shēnghuó.", "vi": "Hai người ở cạnh nhau lâu thì sẽ nảy sinh nhiều vấn đề. Chỉ khi chấp nhận khuyết điểm của anh ấy thì hai người mới chung sống tốt hơn được."}
                ]
            }
        ],
        "passages": [
            {
                "id": "u1_p1",
                "title_zh": "课文四 · 什么是浪漫",
                "title_vi": "Bài khóa 4 · Lãng mạn là gì?",
                "grammar_tags": ["即使……也……", "加班", "感动"],
                "keywords": ["浪漫", "星星", "加班", "幸福"],
                "sentences": [
                    {"zh": "很多女孩子羡慕浪漫的爱情。", "py": "Hěn duō nǚháizi xiànmù làngmàn de àiqíng.", "vi": "Nhiều cô gái rất ngưỡng mộ tình yêu lãng mạn."},
                    {"zh": "那什么是浪漫呢？", "py": "Nà shénme shì làngmàn ne?", "vi": "Vậy lãng mạn là gì?"},
                    {"zh": "年轻人说：浪漫是她想要月亮时，你不会给她星星；中年人说：浪漫是即使晚上加班到零点，到家时，自己家里也还亮着灯；老年人说：浪漫其实就像歌中唱的那样，“我能想到最浪漫的事，就是和你一起慢慢变老。”", "py": "Niánqīngrén shuō: làngmàn shì tā xiǎngyào yuèliang shí, nǐ búhuì gěi tā xīngxing; zhōngniánrén shuō: làngmàn shì jíshǐ wǎnshang jiābān dào língdiǎn, dào jiā shí, zìjǐ jiā lǐ yě hái liàng zhe dēng; lǎoniánrén shuō: làngmàn qíshí jiù xiàng gē zhōng chàng de nàyàng, “Wǒ néng xiǎngdào zuì làngmàn de shì, jiùshì hé nǐ yīqǐ mànmàn biànlǎo.”", "vi": "Người trẻ nói: lãng mạn là khi cô ấy muốn mặt trăng, bạn sẽ không đưa ngôi sao; người trung niên nói: lãng mạn là dù tối tăng ca đến 12 giờ đêm, về nhà vẫn còn ngọn đèn sáng; người già nói: lãng mạn thật ra giống lời bài hát “Điều lãng mạn nhất tôi nghĩ tới, chính là cùng bạn chậm rãi già đi.”"},
                    {"zh": "其实，让我们感动的，就是生活中简单的爱情。", "py": "Qíshí, ràng wǒmen gǎndòng de, jiùshì shēnghuó zhōng jiǎndān de àiqíng.", "vi": "Thật ra, điều làm chúng ta cảm động chính là tình yêu giản đơn trong cuộc sống."},
                    {"zh": "有时候，简单就是最大的幸福。", "py": "Yǒushíhou, jiǎndān jiùshì zuì dà de xìngfú.", "vi": "Đôi khi, giản đơn chính là hạnh phúc lớn nhất."}
                ],
                "summary_vi": "Cách nhìn về sự lãng mạn ở 3 độ tuổi: trẻ tuổi, trung niên và tuổi già — kết luận giản đơn chính là hạnh phúc lớn nhất.",
                "summary_zh": "年轻人、中年人和老年人对浪漫有不同的理解，其实生活中简单的爱情就是最大的幸福。"
            },
            {
                "id": "u1_p2",
                "title_zh": "课文五 · 爱情与性格",
                "title_vi": "Bài khóa 5 · Tình yêu và tính cách",
                "grammar_tags": ["不仅……更……", "即使……也……", "互相吸引"],
                "keywords": ["幽默", "脾气", "羡慕", "结婚"],
                "sentences": [
                    {"zh": "说到结婚，人们就会很自然地想起爱情。", "py": "Shuōdào jiéhūn, rénmen jiù huì hěn zìrán de xiǎngqǐ àiqíng.", "vi": "Nhắc đến kết hôn, mọi người sẽ rất tự nhiên nghĩ ngay tới tình yêu."},
                    {"zh": "爱情是结婚的重要原因，但两个人共同生活，不仅需要浪漫的爱情，更需要性格上互相吸引。", "py": "Àiqíng shì jiéhūn de zhòngyào yuányīn, dàn liǎng gè rén gòngtóng shēnghuó, bùjǐn xūyào làngmàn de àiqíng, gèng xūyào xìnggé shàng hùxiāng xīyǐn.", "vi": "Tình yêu là lý do quan trọng để kết hôn, nhưng hai người sống chung không chỉ cần tình yêu lãng mạn mà còn càng cần thu hút nhau về tính cách."},
                    {"zh": "我丈夫是个很幽默的人。", "py": "Wǒ zhàngfu shì gè hěn yōumò de rén.", "vi": "Chồng tôi là một người rất hài hước."},
                    {"zh": "即使是很普通的事情，从他嘴里说出来也会变得很有意思。在我难过的时候，他总是有办法让我高兴起来。", "py": "Jíshǐ shì hěn pǔtōng de shìqing, cóng tā zuǐ lǐ shuō chūlái yě huì biànde hěn yǒu yìsi. Zài wǒ nánguò de shíhou, tā zǒngshì yǒu bànfǎ ràng wǒ gāoxìng qǐlái.", "vi": "Cho dù là chuyện rất bình thường, qua miệng anh ấy kể cũng trở nên thú vị. Lúc tôi buồn, anh ấy luôn có cách làm tôi vui lên."},
                    {"zh": "而且他的脾气也不错，结婚快十年了，我们俩几乎没因为什么事红过脸，很多人都特别羡慕我们。", "py": "Érqiě tā de píqi yě búcuò, jiéhūn kuài shí nián le, wǒmen liǎ jīhū méi yīnwèi shénme shì hóngguò liǎn, hěn duō rén dōu tèbié xiànmù wǒmen.", "vi": "Hơn nữa tính anh ấy cũng tốt, cưới nhau gần 10 năm rồi mà hai đứa hầu như chưa từng đỏ mặt cãi nhau vì chuyện gì, nhiều người cực kỳ ngưỡng mộ chúng tôi."}
                ],
                "summary_vi": "Sống chung lâu cần sự thu hút về tính cách; người chồng hài hước, tính tình hiền hòa khiến cuộc hôn nhân gần 10 năm luôn hạnh phúc.",
                "summary_zh": "共同生活不仅需要爱情，更需要性格上互相吸引；幽默好脾气让近十年的婚姻幸福美满。"
            }
        ]
    },
    2: {
        "dialogues": [
            {
                "id": "u2_d1",
                "title_zh": "课文一 · 小夏和马克聊马克的中国朋友",
                "title_vi": "Bài khóa 1 · Tiểu Hạ và Marco nói chuyện về người bạn Trung Quốc của Marco",
                "setting_zh": "小夏和马克聊马克的中国朋友。",
                "setting_vi": "Tiểu Hạ và Marco trò chuyện về người bạn Trung Quốc mới quen.",
                "grammar_tags": ["适应", "平时", "正好"],
                "turns": [
                    {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "来中国快一年了，你适应这儿的生活了吗？", "py": "Lái Zhōngguó kuài yī nián le, nǐ shìyìng zhèr de shēnghuó le ma?", "vi": "Đến Trung Quốc gần một năm rồi, cậu đã thích nghi với cuộc sống ở đây chưa?"},
                    {"speaker": "Marco", "speaker_zh": "马克", "zh": "开始有点儿不习惯，后来就慢慢适应了，最近我还交了一个中国朋友。", "py": "Kāishǐ yǒudiǎnr bù xíguàn, hòulái jiù mànmàn shìyìng le, zuìjìn wǒ hái jiāo le yī gè Zhōngguó péngyou.", "vi": "Lúc đầu hơi chưa quen, sau đó cũng dần thích nghi rồi, dạo này mình còn kết thân với một người bạn Trung Quốc nữa."},
                    {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "那就好，快给我讲讲你新交的中国朋友。", "py": "Nà jiù hǎo, kuài gěi wǒ jiǎngjiang nǐ xīn jiāo de Zhōngguó péngyou.", "vi": "Thế thì tốt quá, mau kể cho mình nghe về người bạn mới quen của cậu đi."},
                    {"speaker": "Marco", "speaker_zh": "马克", "zh": "我们是在图书馆认识的。平时我们常常一起看书、逛街、踢足球。有时候他还给我发一些幽默短信。", "py": "Wǒmen shì zài túshūguǎn rènshi de. Píngshí wǒmen chángcháng yīqǐ kànshū, guàngjiē, tī zúqiú. Yǒushíhou tā hái gěi wǒ fā yīxiē yōumò duǎnxìn.", "vi": "Tụi mình quen nhau ở thư viện. Bình thường hay cùng nhau đọc sách, đi dạo, đá bóng. Thỉnh thoảng cậu ấy còn gửi cho mình mấy tin nhắn hài hước nữa."},
                    {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "你的这个朋友真不错！下次介绍我们认识认识，怎么样？", "py": "Nǐ de zhège péngyou zhēn búcuò! Xià cì jièshào wǒmen rènshi rènshi, zěnmeyàng?", "vi": "Người bạn này của cậu tuyệt thật đấy! Lần sau giới thiệu tụi mình làm quen nhé, được không?"},
                    {"speaker": "Marco", "speaker_zh": "马克", "zh": "没问题！我们下午要去踢足球，正好一起去吧。", "py": "Méi wèntí! Wǒmen xiàwǔ yào qù tī zúqiú, zhènghǎo yīqǐ qù ba.", "vi": "Không thành vấn đề! Chiều nay tụi mình định đi đá bóng, đúng lúc đi cùng luôn nhé."}
                ]
            },
            {
                "id": "u2_d2",
                "title_zh": "课文三 · 孙月和王静聊她们的朋友",
                "title_vi": "Bài khóa 3 · Tôn Nguyệt và Vương Tĩnh trò chuyện về bạn bè của họ",
                "setting_zh": "孙月和王静聊她们的朋友。",
                "setting_vi": "Tôn Nguyệt và Vương Tĩnh trò chuyện về những người bạn thân.",
                "grammar_tags": ["尽管……还是……", "重新", "真正"],
                "turns": [
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "这是什么时候的照片？你真年轻！", "py": "Zhè shì shénme shíhou de zhàopiàn? Nǐ zhēn niánqīng!", "vi": "Đây là ảnh chụp hồi nào thế? Cậu trẻ thật đấy!"},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "这是上大学时的照片。一看到这张照片，我就想起过去那段快乐的日子，好像重新回到了校园。", "py": "Zhè shì shàng dàxué shí de zhàopiàn. Yī kàndào zhè zhāng zhàopiàn, wǒ jiù xiǎngqǐ guòqù nà duàn kuàilè de rìzi, hǎoxiàng chóngxīn huídào le xiàoyuán.", "vi": "Đây là ảnh hồi học đại học. Cứ nhìn tấm ảnh này là mình lại nhớ những ngày vui vẻ trước kia, như thể được quay lại trường học."},
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "旁边这个人一定是你的好朋友吧？你们现在还联系吗？", "py": "Pángbiān zhège rén yīdìng shì nǐ de hǎo péngyou ba? Nǐmen xiànzài hái liánxì ma?", "vi": "Người đứng cạnh chắc là bạn thân của cậu nhỉ? Giờ hai người còn liên lạc không?"},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "当然了，尽管已经毕业这么多年，我们还是经常联系的，每次都有说不完的话。", "py": "Dāngrán le, jǐnguǎn yǐjīng bìyè zhème duō nián, wǒmen háishi jīngcháng liánxì de, měi cì dōu yǒu shuō bu wán de huà.", "vi": "Đương nhiên rồi, mặc dù đã tốt nghiệp bao nhiêu năm nay nhưng tụi mình vẫn hay liên lạc, lần nào cũng có chuyện nói mãi không hết."},
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "真羡慕你！我上大学时最好的朋友去了南方工作，我们俩已经好久没联系了。我一会儿就给她打个电话。", "py": "Zhēn xiànmù nǐ! Wǒ shàng dàxué shí zuì hǎo de péngyou qù le nánfāng gōngzuò, wǒmen liǎ yǐjīng hǎojiǔ méi liánxì le. Wǒ yīhuìr jiù gěi tā dǎ gè diànhuà.", "vi": "Ngưỡng mộ cậu quá! Bạn thân nhất thời đại học của mình vào miền Nam làm việc rồi, hai đứa lâu lắm chưa liên lạc. Lát nữa mình gọi điện cho cậu ấy ngay."},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "对，要知道，能有一个真正的朋友，有一段真正的友谊，是多么不容易！", "py": "Duì, yào zhīdào, néng yǒu yī gè zhēnzhèng de péngyou, yǒu yī duàn zhēnzhèng de yǒuyì, shì duōme bù róngyì!", "vi": "Đúng vậy, nên biết rằng có được một người bạn chân chính, một tình bạn thật sự chẳng hề dễ dàng chút nào!"}
                ]
            }
        ],
        "passages": [
            {
                "id": "u2_p1",
                "title_zh": "课文四 · 怎样交到更多的朋友",
                "title_vi": "Bài khóa 4 · Làm thế nào để kết thêm nhiều bạn bè",
                "grammar_tags": ["却", "交流", "脾气"],
                "keywords": ["丰富", "无聊", "讨厌", "周围"],
                "sentences": [
                    {"zh": "每个人都需要朋友，朋友可以丰富我们的生活。", "py": "Měi gè rén dōu xūyào péngyou, péngyou kěyǐ fēngfù wǒmen de shēnghuó.", "vi": "Mỗi người đều cần bạn bè, bạn bè có thể làm phong phú cuộc sống của chúng ta."},
                    {"zh": "离开朋友，我们的生活一定会非常无聊。", "py": "Líkāi péngyou, wǒmen de shēnghuó yīdìng huì fēicháng wúliáo.", "vi": "Rời xa bạn bè, cuộc sống chắc chắn sẽ vô cùng nhàm chán."},
                    {"zh": "那么，怎样才能交到更多的朋友呢？当然，要有好脾气。", "py": "Nàme, zěnyàng cái néng jiāodào gèng duō de péngyou ne? Dāngrán, yào yǒu hǎo píqi.", "vi": "Vậy làm thế nào mới kết thêm được nhiều bạn? Đương nhiên là phải có tính tình tốt."},
                    {"zh": "一个脾气不好的人虽然不一定让人讨厌，但是却很难跟人交朋友。因为没有人会喜欢跟一个总是容易生气的人在一起。", "py": "Yī gè píqi bù hǎo de rén suīrán bù yīdìng ràng rén tǎoyàn, dànshì què hěn nán gēn rén jiāo péngyou. Yīnwèi méiyǒu rén huì xǐhuan gēn yī gè zǒngshì róngyì shēngqì de rén zài yīqǐ.", "vi": "Một người nóng tính tuy chưa chắc khiến người khác ghét nhưng lại rất khó kết bạn. Vì chẳng ai thích ở cạnh người lúc nào cũng dễ nổi giận."},
                    {"zh": "我们还要经常跟周围的人交流。交流能让人们互相了解，如果有共同的兴趣、爱好或者习惯，就更容易成为朋友了。", "py": "Wǒmen hái yào jīngcháng gēn zhōuwéi de rén jiāoliú. Jiāoliú néng ràng rénmen hùxiāng liǎojiě, rúguǒ yǒu gòngtóng de xìngqù, àihào huòzhě xíguàn, jiù gèng róngyì chéngwéi péngyou le.", "vi": "Chúng ta còn cần thường xuyên giao lưu với mọi người xung quanh. Giao lưu giúp hiểu nhau hơn, nếu có sở thích hay thói quen chung thì càng dễ thành bạn."}
                ],
                "summary_vi": "Để kết thêm nhiều bạn bè: cần có tính tình tốt và thường xuyên giao lưu để tìm điểm chung với mọi người xung quanh.",
                "summary_zh": "好脾气与经常和周围人交流，是交到更多朋友、丰富生活的两个关键。"
            },
            {
                "id": "u2_p2",
                "title_zh": "课文五 · 什么是真正的朋友",
                "title_vi": "Bài khóa 5 · Thế nào là người bạn chân chính",
                "grammar_tags": ["而", "当", "及时"],
                "keywords": ["镜子", "困难", "陪", "幸福"],
                "sentences": [
                    {"zh": "人的一生可以什么都没有，但不能没有朋友，而且必须要有真正的朋友。", "py": "Rén de yīshēng kěyǐ shénme dōu méiyǒu, dàn bù néng méiyǒu péngyou, érqiě bìxū yào yǒu zhēnzhèng de péngyou.", "vi": "Cả đời người có thể không có gì nhưng không thể thiếu bạn bè, hơn nữa nhất định phải có bạn chân chính."},
                    {"zh": "什么是真正的朋友？不同的人会有不同的理解。", "py": "Shénme shì zhēnzhèng de péngyou? Bùtóng de rén huì yǒu bùtóng de lǐjiě.", "vi": "Thế nào là người bạn chân chính? Mỗi người sẽ có cách hiểu khác nhau."},
                    {"zh": "有些人觉得朋友就是能和自己一起快乐的人；有些人觉得朋友应该像镜子，能帮自己看到缺点。", "py": "Yǒuxiē rén juéde péngyou jiùshì néng hé zìjǐ yīqǐ kuàilè de rén; yǒuxiē rén juéde péngyou yīnggāi xiàng jìngzi, néng bāng zìjǐ kàndào quēdiǎn.", "vi": "Có người thấy bạn là người có thể cùng vui với mình; có người thấy bạn nên như tấm gương giúp mình nhìn ra khuyết điểm."},
                    {"zh": "而我的理解是：当你遇到困难的时候，真正的朋友会站出来，及时给你帮助；当你无聊或者难过的时候，真正的朋友会陪在你身边，想办法让你感到幸福。", "py": "Ér wǒ de lǐjiě shì: dāng nǐ yùdào kùnnan de shíhou, zhēnzhèng de péngyou huì zhàn chūlái, jíshí gěi nǐ bāngzhù; dāng nǐ wúliáo huòzhě nánguò de shíhou, zhēnzhèng de péngyou huì péi zài nǐ shēnbiān, xiǎng bànfǎ ràng nǐ gǎndào xìngfú.", "vi": "Còn theo cách hiểu của tôi: khi bạn gặp khó khăn, bạn chân chính sẽ đứng ra kịp thời giúp đỡ; lúc bạn chán nản hay buồn bã, bạn chân chính sẽ ở bên cạnh tìm cách khiến bạn thấy hạnh phúc."}
                ],
                "summary_vi": "Người bạn chân chính giống tấm gương soi khuyết điểm, luôn kịp thời giúp đỡ khi khó khăn và ở bên sẻ chia khi buồn.",
                "summary_zh": "真正的朋友像镜子帮我们发现缺点，在困难时及时伸出援手，在难过时陪在身边。"
            }
        ]
    },
    3: {
        "dialogues": [
            {
                "id": "u3_d1",
                "title_zh": "课文一 · 小夏和小雨聊小雨面试的情况",
                "title_vi": "Bài khóa 1 · Tiểu Hạ và Tiểu Vũ nói chuyện về buổi phỏng vấn",
                "setting_zh": "小夏和小雨聊小雨面试的情况。",
                "setting_vi": "Tiểu Hạ và Tiểu Vũ trò chuyện về tình hình phỏng vấn của Tiểu Vũ.",
                "grammar_tags": ["挺……的", "信心", "能力"],
                "turns": [
                    {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "你上午的面试怎么样？", "py": "Nǐ shàngwǔ de miànshì zěnmeyàng?", "vi": "Buổi phỏng vấn sáng nay của cậu thế nào?"},
                    {"speaker": "Tiểu Vũ", "speaker_zh": "小雨", "zh": "还可以，他们问的问题都挺容易的，就是我有点儿紧张。", "py": "Hái kěyǐ, tāmen wèn de wèntí dōu tǐng róngyì de, jiùshì wǒ yǒudiǎnr jǐnzhāng.", "vi": "Cũng ổn, các câu họ hỏi đều khá dễ, chỉ có điều mình hơi căng thẳng chút."},
                    {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "面试的时候，一定要对自己有信心，要相信自己的能力。", "py": "Miànshì de shíhou, yīdìng yào duì zìjǐ yǒu xìnxīn, yào xiāngxìn zìjǐ de nénglì.", "vi": "Khi phỏng vấn nhất định phải tự tin vào bản thân, phải tin vào năng lực của mình."},
                    {"speaker": "Tiểu Vũ", "speaker_zh": "小雨", "zh": "你说得对！3月15号上午8点在学校体育馆还有一个招聘会，你去吗？", "py": "Nǐ shuō de duì! Sān yuè shíwǔ hào shàngwǔ bā diǎn zài xuéxiào tǐyùguǎn hái yǒu yī gè zhāopìnhuì, nǐ qù ma?", "vi": "Cậu nói đúng! 8 giờ sáng ngày 15 tháng 3 ở nhà thi đấu trường còn có một hội chợ tuyển dụng nữa, cậu có đi không?"},
                    {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "我还没决定呢。", "py": "Wǒ hái méi juédìng ne.", "vi": "Mình vẫn chưa quyết định nữa."},
                    {"speaker": "Tiểu Vũ", "speaker_zh": "小雨", "zh": "听说这次招聘会提供的工作机会很多，我们一起去看看吧。", "py": "Tīngshuō zhè cì zhāopìnhuì tígōng de gōngzuò jīhuì hěn duō, wǒmen yīqǐ qù kànkan ba.", "vi": "Nghe nói đợt tuyển dụng này cung cấp rất nhiều cơ hội việc làm, tụi mình cùng đi xem nhé."}
                ]
            },
            {
                "id": "u3_d2",
                "title_zh": "课文三 · 小林和王静聊王静的工作情况",
                "title_vi": "Bài khóa 3 · Tiểu Lâm và Vương Tĩnh nói chuyện về công việc của Vương Tĩnh",
                "setting_zh": "小林和王静聊王静的工作情况。",
                "setting_vi": "Tiểu Lâm và Vương Tĩnh trò chuyện về công việc và lịch họp lớp.",
                "grammar_tags": ["另外", "专业", "安排"],
                "turns": [
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "王静，好久不见了！大学毕业后就没联系了，你现在在哪儿工作呢？", "py": "Wáng Jìng, hǎojiǔ bújiàn le! Dàxué bìyè hòu jiù méi liánxì le, nǐ xiànzài zài nǎr gōngzuò ne?", "vi": "Vương Tĩnh, lâu quá không gặp! Tốt nghiệp đại học xong không liên lạc nữa, giờ cậu đang làm ở đâu thế?"},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "我一毕业就去上海当律师了。", "py": "Wǒ yī bìyè jiù qù Shànghǎi dāng lǜshī le.", "vi": "Mình vừa tốt nghiệp là vào Thượng Hải làm luật sư rồi."},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "你对现在的工作一定非常满意吧？", "py": "Nǐ duì xiànzài de gōngzuò yīdìng fēicháng mǎnyì ba?", "vi": "Chắc cậu rất hài lòng với công việc hiện tại nhỉ?"},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "我很喜欢现在的工作，因为我学的就是法律专业，而且同事们都很喜欢我。另外，收入也不错。", "py": "Wǒ hěn xǐhuan xiànzài de gōngzuò, yīnwèi wǒ xué de jiùshì fǎlǜ zhuānyè, érqiě tóngshìmen dōu hěn xǐhuan wǒ. Lìngwài, shōurù yě búcuò.", "vi": "Mình rất thích công việc hiện tại vì mình học đúng chuyên ngành luật, đồng nghiệp ai cũng quý mình. Ngoài ra thu nhập cũng ổn."},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "星期天咱们同学聚会，你能来参加吗？", "py": "Xīngqītiān zánmen tóngxué jùhuì, nǐ néng lái cānjiā ma?", "vi": "Chủ nhật này lớp mình họp lớp, cậu tới dự được không?"},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "能来。虽然这次来北京，时间安排得很紧张，但我一定借这次机会去跟大家见见面。", "py": "Néng lái. Suīrán zhè cì lái Běijīng, shíjiān ānpái de hěn jǐnzhāng, dàn wǒ yīdìng jiè zhè cì jīhuì qù gēn dàjiā jiànjian miàn.", "vi": "Đến được chứ. Tuy lần này ra Bắc Kinh lịch trình khá gấp nhưng mình nhất định nhân dịp này tới gặp mọi người."}
                ]
            }
        ],
        "passages": [
            {
                "id": "u3_p1",
                "title_zh": "课文四 · 面试需要注意什么",
                "title_vi": "Bài khóa 4 · Những điều cần chú ý khi phỏng vấn",
                "grammar_tags": ["首先……其次……", "正式", "诚实"],
                "keywords": ["印象", "通知", "应聘", "能力"],
                "sentences": [
                    {"zh": "面试的时候，经理对我印象不错，还通知我明天就可以上班了。真没想到，找工作这么顺利。", "py": "Miànshì de shíhou, jīnglǐ duì wǒ yìnxiàng búcuò, hái tōngzhī wǒ míngtiān jiù kěyǐ shàngbān le. Zhēn méi xiǎngdào, zhǎo gōngzuò zhème shùnlì.", "vi": "Lúc phỏng vấn, giám đốc có ấn tượng tốt về tôi, còn báo ngày mai có thể đi làm luôn. Thật không ngờ tìm việc thuận lợi thế."},
                    {"zh": "你想知道面试需要注意什么吗？", "py": "Nǐ xiǎng zhīdào miànshì xūyào zhùyì shénme ma?", "vi": "Bạn có muốn biết khi phỏng vấn cần chú ý điều gì không?"},
                    {"zh": "首先，要穿正式的衣服，这会给面试者留下一个好的印象，让他觉得你是一个认真的人。", "py": "Shǒuxiān, yào chuān zhèngshì de yīfu, zhè huì gěi miànshìzhě liúxià yī gè hǎo de yìnxiàng, ràng tā juéde nǐ shì yī gè rènzhēn de rén.", "vi": "Trước hết cần mặc trang phục trang trọng, điều này giúp tạo ấn tượng tốt khiến người phỏng vấn thấy bạn là người nghiêm túc."},
                    {"zh": "其次，应聘时不要紧张。回答问题时，说得不要太快，声音也不要太小，要相信自己有能力做好。", "py": "Qícì, yìngpìn shí búyào jǐnzhāng. Huídá wèntí shí, shuō de búyào tài kuài, shēngyīn yě búyào tài xiǎo, yào xiāngxìn zìjǐ yǒu nénglì zuòhǎo.", "vi": "Thứ hai, lúc ứng tuyển đừng căng thẳng. Khi trả lời câu hỏi đừng nói quá nhanh, giọng đừng quá nhỏ, hãy tin mình đủ năng lực làm tốt."},
                    {"zh": "当然，最重要的是回答问题要诚实。", "py": "Dāngrán, zuì zhòngyào de shì huídá wèntí yào chéngshí.", "vi": "Đương nhiên, điều quan trọng nhất là trả lời câu hỏi phải trung thực."}
                ],
                "summary_vi": "3 bí quyết phỏng vấn thành công: ăn mặc trang trọng, bình tĩnh tự tin khi trả lời, và quan trọng nhất là trung thực.",
                "summary_zh": "面试成功三要点：首先穿正式衣服，其次不要紧张并自信回答，最重要的是诚实。"
            },
            {
                "id": "u3_p2",
                "title_zh": "课文五 · 第一印象的重要性",
                "title_vi": "Bài khóa 5 · Tầm quan trọng của ấn tượng đầu tiên",
                "grammar_tags": ["却", "无论 / 不管", "影响"],
                "keywords": ["印象", "改变", "感觉", "判断"],
                "sentences": [
                    {"zh": "第一印象就是在第一次见面时给别人留下的印象。", "py": "Dì yī yìnxiàng jiùshì zài dì yī cì jiànmiàn shí gěi biérén liúxià de yìnxiàng.", "vi": "Ấn tượng đầu tiên chính là ấn tượng để lại cho người khác khi gặp mặt lần đầu."},
                    {"zh": "虽然第一印象不总是对的，但如果想改变却很困难。", "py": "Suīrán dì yī yìnxiàng bù zǒngshì duì de, dànshì rúguǒ xiǎng gǎibiàn què hěn kùnnan.", "vi": "Tuy ấn tượng đầu tiên không phải lúc nào cũng đúng, nhưng nếu muốn thay đổi lại rất khó."},
                    {"zh": "你给别人的第一印象会影响他们以后对你的感觉和判断。", "py": "Nǐ gěi biérén de dì yī yìnxiàng huì yǐngxiǎng tāmen yǐhòu duì nǐ de gǎnjué hé pànduàn.", "vi": "Ấn tượng đầu tiên bạn để lại sẽ ảnh hưởng tới cảm giác và phán đoán của họ về bạn sau này."}
                ],
                "summary_vi": "Ấn tượng đầu tiên rất khó thay đổi và ảnh hưởng lâu dài tới cảm nhận, phán đoán của người khác về bạn.",
                "summary_zh": "第一印象虽然不一定全对，却很难改变，会影响别人今后对你的感觉与判断。"
            }
        ]
    },
    4: {
        "dialogues": [
            {
                "id": "u4_d1",
                "title_zh": "课文一 · 小林和王静聊小林的工作",
                "title_vi": "Bài khóa 1 · Tiểu Lâm và Tiểu Lý nói chuyện về công việc",
                "setting_zh": "小林和小李聊换工作的事情。",
                "setting_vi": "Tiểu Lâm khuyên Tiểu Lý đừng quá sốt ruột đổi việc khi mới đi làm.",
                "grammar_tags": ["以为", "完全", "适应"],
                "turns": [
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "听说你又换工作了？今年已经换了三次工作了吧？", "py": "Tīngshuō nǐ yòu huàn gōngzuò le? Jīnnián yǐjīng huàn le sān cì gōngzuò le ba?", "vi": "Nghe nói cậu lại đổi việc rồi à? Năm nay đã đổi 3 lần rồi nhỉ?"},
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "别提了！我以为新工作比以前的好，没想到还没有以前好呢。", "py": "Bié tí le! Wǒ yǐwéi xīn gōngzuò bǐ yǐqián de hǎo, méi xiǎngdào hái méiyǒu yǐqián hǎo ne.", "vi": "Đừng nhắc nữa! Mình cứ tưởng việc mới tốt hơn việc cũ, không ngờ còn chẳng bằng trước đây."},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "上次那份工作你只做了两个月就离开了。其实，完全适应一个新的工作需要一年时间，所以，经常换工作不一定好。", "py": "Shàng cì nà fèn gōngzuò nǐ zhǐ zuò le liǎng gè yuè jiù líkāi le. Qíshí, wánquán shìyìng yī gè xīn de gōngzuò xūyào yī nián shíjiān, suǒyǐ, jīngcháng huàn gōngzuò bù yīdìng hǎo.", "vi": "Công việc lần trước cậu làm mới có hai tháng đã nghỉ rồi. Thật ra thích nghi hoàn toàn với việc mới cần 1 năm nên thường xuyên đổi việc chưa chắc tốt."},
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "我也明白。但是那份工作的收入太少了！", "py": "Wǒ yě míngbai. Dànshì nà fèn gōngzuò de shōurù tài shǎo le!", "vi": "Mình cũng hiểu. Nhưng thu nhập công việc đó ít quá!"},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "你才到新公司，不要太急着赚钱，多学习才是最重要的。", "py": "Nǐ cái dào xīn gōngsī, búyào tài jízhe zhuànqián, duō xuéxí cái shì zuì zhòngyào de.", "vi": "Cậu mới tới công ty mới, đừng quá vội kiếm tiền, học hỏi nhiều mới là quan trọng nhất."},
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "好。我一定会努力把现在这份工作做好。", "py": "Hǎo. Wǒ yīdìng huì nǔlì bǎ xiànzài zhè fèn gōngzuò zuòhǎo.", "vi": "Ừ. Mình nhất định sẽ cố gắng làm tốt công việc hiện tại."}
                ]
            },
            {
                "id": "u4_d2",
                "title_zh": "课文二 · 王经理和小李在说工作",
                "title_vi": "Bài khóa 2 · Giám đốc Vương và Tiểu Lý trao đổi về công việc",
                "setting_zh": "王经理和小李在说调查工作的安排。",
                "setting_vi": "Giám đốc Vương hỏi thăm tiến độ khảo sát và chia sẻ mẹo lập kế hoạch.",
                "grammar_tags": ["原来", "提前", "保证"],
                "turns": [
                    {"speaker": "Giám đốc Vương", "speaker_zh": "王经理", "zh": "那份调查还要多长时间才能做完？", "py": "Nà fèn diàochá hái yào duō cháng shíjiān cái néng zuòwán?", "vi": "Bản khảo sát đó còn cần bao lâu nữa mới làm xong?"},
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "按原来的计划应该是两周，但是我们可以提前完成，周末保证做完。", "py": "Àn yuánlái de jìhuà yīnggāi shì liǎng zhōu, dànshì wǒmen kěyǐ tíqián wánchéng, zhōumò bǎozhèng zuòwán.", "vi": "Theo kế hoạch ban đầu là 2 tuần, nhưng tụi em có thể xong sớm, đảm bảo cuối tuần là xong."},
                    {"speaker": "Giám đốc Vương", "speaker_zh": "王经理", "zh": "虽然最近工作很忙，但你们也要注意身体啊。", "py": "Suīrán zuìjìn gōngzuò hěn máng, dàn nǐmen yě yào zhùyì shēntǐ a.", "vi": "Tuy dạo này việc bận nhưng các em cũng phải chú ý sức khỏe nhé."},
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "谢谢您！现在有很多事情等着我做，真不知道该先做哪个好。", "py": "Xièxie nín! Xiànzài yǒu hěn duō shìqing děngzhe wǒ zuò, zhēn bù zhīdào gāi xiān zuò nǎge hǎo.", "vi": "Cảm ơn anh! Giờ nhiều việc chờ quá, thật chẳng biết làm cái nào trước."},
                    {"speaker": "Giám đốc Vương", "speaker_zh": "王经理", "zh": "每天早上我都把当天计划要做的事情写在笔记本上，提醒自己安排好时间。你也可以试试这样做。", "py": "Měitiān zǎoshang wǒ dōu bǎ dāngtiān jìhuà yào zuò de shìqing xiě zài bǐjìběn shàng, tíxǐng zìjǐ ānpái hǎo shíjiān. Nǐ yě kěyǐ shìshi zhèyàng zuò.", "vi": "Sáng nào anh cũng ghi việc cần làm trong ngày vào sổ tay để nhắc mình sắp xếp thời gian. Em cũng thử xem."},
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "这个办法真不错！这样我就不会手忙脚乱了。", "py": "Zhège bànfǎ zhēn búcuò! Zhèyàng wǒ jiù búhuì shǒumángjiǎoluàn le.", "vi": "Cách này hay quá! Vậy em sẽ không bị rối tung nữa."}
                ]
            }
        ],
        "passages": [
            {
                "id": "u4_p1",
                "title_zh": "课文四 · 按照计划顺利完成工作",
                "title_vi": "Bài khóa 4 · Hoàn thành công việc đúng kế hoạch",
                "grammar_tags": ["按照", "尽管", "按时"],
                "keywords": ["计划", "成功", "顺利", "奖金"],
                "sentences": [
                    {"zh": "我们今年的工作都已经按照计划完成了。", "py": "Wǒmen jīnnián de gōngzuò dōu yǐjīng ànzhào jìhuà wánchéng le.", "vi": "Công việc năm nay của chúng ta đều đã hoàn thành theo đúng kế hoạch."},
                    {"zh": "这一段时间，尽管工作很紧张，中间也遇到了很多困难，但是因为有大家的努力，我们成功地解决了问题，顺利地完成了工作，非常感谢大家对我的帮助！", "py": "Zhè yī duàn shíjiān, jǐnguǎn gōngzuò hěn jǐnzhāng, zhōngjiān yě yùdào le hěn duō kùnnan, dànshì yīnwèi yǒu dàjiā de nǔlì, wǒmen chénggōng de jiějué le wèntí, shùnlì de wánchéng le gōngzuò, fēicháng gǎnxiè dàjiā duì wǒ de bāngzhù!", "vi": "Thời gian này dù công việc căng thẳng và gặp nhiều khó khăn, nhưng nhờ mọi người nỗ lực nên chúng ta đã hoàn thành thuận lợi, rất cảm ơn sự giúp đỡ của mọi người!"},
                    {"zh": "另外，马经理让我告诉大家一个好消息，因为大家按时完成了工作，公司决定这个月给每人多发三千元奖金。", "py": "Lìngwài, Mǎ jīnglǐ ràng wǒ gàosu dàjiā yī gè hǎo xiāoxi, yīnwèi dàjiā ànshí wánchéng le gōngzuò, gōngsī juédìng zhège yuè gěi měi rén duō fā sānqiān yuán jiǎngjīn.", "vi": "Ngoài ra Giám đốc Mã nhờ báo tin vui: vì xong việc đúng hạn nên công ty thưởng thêm mỗi người 3.000 tệ tháng này."},
                    {"zh": "感谢大家这三个多月的努力工作，希望明年能有更大的成绩！", "py": "Gǎnxiè dàjiā zhè sān gè duō yuè de nǔlì gōngzuò, xīwàng míngnián néng yǒu gèng dà de chéngjì!", "vi": "Cảm ơn mọi người hơn 3 tháng nỗ lực, hy vọng năm sau đạt thành tích lớn hơn!"}
                ],
                "summary_vi": "Lời tổng kết và cảm ơn sau khi cả nhóm vượt khó hoàn thành kế hoạch đúng hạn và được thưởng 3.000 tệ.",
                "summary_zh": "团队按时顺利完成年度计划，公司决定每人多发三千元奖金以表感谢。"
            },
            {
                "id": "u4_p2",
                "title_zh": "课文五 · 年轻人刚开始工作的时候",
                "title_vi": "Bài khóa 5 · Khi người trẻ mới bắt đầu đi làm",
                "grammar_tags": ["不得不", "甚至", "即使……也……"],
                "keywords": ["工资", "奖金", "方法", "知识"],
                "sentences": [
                    {"zh": "年轻人刚开始工作的时候，不要太急着赚钱，不要眼睛里只有工资和奖金。", "py": "Niánqīngrén gāng kāishǐ gōngzuò de shíhou, búyào tài jízhe zhuànqián, búyào yǎnjing lǐ zhǐ yǒu gōngzī hé jiǎngjīn.", "vi": "Người trẻ khi mới đi làm đừng quá vội kiếm tiền, đừng chỉ nhìn vào lương và thưởng."},
                    {"zh": "在工作的前几年，重要的是丰富自己的工作经验，学习与同事交流的方法，积累专业知识，这些比收入重要多了。", "py": "Zài gōngzuò de qián jǐ nián, zhòngyào de shì fēngfù zìjǐ de gōngzuò jīngyàn, xuéxí yǔ tóngshì jiāoliú de fāngfǎ, jīlěi zhuānyè zhīshi, zhèxiē bǐ shōurù zhòngyào duō le.", "vi": "Những năm đầu đi làm, quan trọng là tích lũy kinh nghiệm, học cách giao tiếp với đồng nghiệp và tích lũy kiến thức chuyên môn."},
                    {"zh": "但是很多时候，我们不得不去做一些自己不愿意做甚至是非常不喜欢的工作。这时，我们最需要的就是对工作的责任心。", "py": "Dànshì hěn duō shíhou, wǒmen bùdébù qù zuò yīxiē zìjǐ bú yuànyì zuò shènzhì shì fēicháng bù xǐhuan de gōngzuò. Zhè shí, wǒmen zuì xūyào de jiùshì duì gōngzuò de zérènxīn.", "vi": "Nhưng nhiều lúc ta đành phải làm việc mình không thích. Lúc ấy điều cần nhất là tinh thần trách nhiệm."},
                    {"zh": "一个人即使能力再高，经验再丰富，如果对工作没有责任心，也很难把工作做好。", "py": "Yī gè rén jíshǐ nénglì zài gāo, jīngyàn zài fēngfù, rúguǒ duì gōngzuò méiyǒu zérènxīn, yě hěn nán bǎ gōngzuò zuòhǎo.", "vi": "Dù năng lực cao, kinh nghiệm nhiều đến đâu, thiếu trách nhiệm thì vẫn khó làm tốt công việc."}
                ],
                "summary_vi": "Những năm đầu đi làm cần ưu tiên kinh nghiệm, kỹ năng giao tiếp, kiến thức chuyên môn và tinh thần trách nhiệm.",
                "summary_zh": "工作初期积累经验、学习交流与专业知识比收入更重要，责任心更是做好工作的关键。"
            }
        ]
    },
    5: {
        "dialogues": [
            {
                "id": "u5_d1",
                "title_zh": "课文一 · 王静在家具店买沙发",
                "title_vi": "Bài khóa 1 · Vương Tĩnh mua sofa ở cửa hàng nội thất",
                "setting_zh": "王静在家具店买沙发。",
                "setting_vi": "Vương Tĩnh chọn mua sofa đang giảm giá tại cửa hàng nội thất.",
                "grammar_tags": ["打折", "肯定", "流行"],
                "turns": [
                    {"speaker": "Nhân viên", "speaker_zh": "售货员", "zh": "小姐，您好！您想买什么家具？需要我为您介绍一下吗？", "py": "Xiǎojiě, nínhǎo! Nín xiǎng mǎi shénme jiājù? Xūyào wǒ wèi nín jièshào yīxià ma?", "vi": "Chào chị! Chị muốn mua đồ nội thất gì ạ? Có cần em giới thiệu giúp không?"},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "谢谢。我想买沙发。", "py": "Xièxie. Wǒ xiǎng mǎi shāfā.", "vi": "Cảm ơn. Tôi muốn mua ghế sofa."},
                    {"speaker": "Nhân viên", "speaker_zh": "售货员", "zh": "您看这个沙发怎么样？现在正在打折，比平时便宜了一千块。", "py": "Nín kàn zhège shāfā zěnmeyàng? Xiànzài zhèngzài dǎzhé, bǐ píngshí piányi le yīqiān kuài.", "vi": "Chị xem bộ sofa này thế nào? Hiện đang giảm giá, rẻ hơn ngày thường 1.000 tệ đấy ạ."},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "价格还可以，就是不知道质量有没有保证。", "py": "Jiàgé hái kěyǐ, jiùshì bù zhīdào zhìliàng yǒu méiyǒu bǎozhèng.", "vi": "Giá cũng tạm ổn, chỉ là không biết chất lượng có đảm bảo không."},
                    {"speaker": "Nhân viên", "speaker_zh": "售货员", "zh": "您放心，质量肯定不“打折”，这种沙发是今年最流行的。有很多种颜色可以选择，您可以看一下。", "py": "Nín fàngxīn, zhìliàng kěndìng bù “dǎzhé”, zhè zhǒng shāfā shì jīnnián zuì liúxíng de. Yǒu hěn duō zhǒng yánsè kěyǐ xuǎnzé, nín kěyǐ kàn yīxià.", "vi": "Chị yên tâm, chất lượng chắc chắn không “giảm giá” đâu, mẫu này đang thịnh hành nhất năm nay."},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "这个蓝色的看上去不错，就要这个吧。", "py": "Zhège lánsè de kàn shàngqù búcuò, jiù yào zhège ba.", "vi": "Chiếc màu xanh này trông đẹp đấy, lấy chiếc này đi."}
                ]
            },
            {
                "id": "u5_d2",
                "title_zh": "课文三 · 李进和王静在超市买礼物",
                "title_vi": "Bài khóa 3 · Lý Tiến và Vương Tĩnh mua quà ở siêu thị",
                "setting_zh": "李进和王静在超市选送给李老师的礼物。",
                "setting_vi": "Lý Tiến và Vương Tĩnh bàn xem nên mua rượu vang nào tặng thầy Lý.",
                "grammar_tags": ["邀请", "广告", "实际"],
                "turns": [
                    {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "李老师邀请咱们去他家做客，给他带点儿什么礼物好呢？", "py": "Lǐ lǎoshī yāoqǐng zánmen qù tā jiā zuòkè, gěi tā dài diǎnr shénme lǐwù hǎo ne?", "vi": "Thầy Lý mời hai đứa mình qua nhà chơi, mang quà gì cho thầy thì hay nhỉ?"},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "他很喜欢葡萄酒，我们就给他买两瓶葡萄酒吧。", "py": "Tā hěn xǐhuan pútaojiǔ, wǒmen jiù gěi tā mǎi liǎng píng pútaojiǔ ba.", "vi": "Thầy rất thích rượu vang nho, tụi mình mua tặng thầy hai chai đi."},
                    {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "可是这里有这么多种，你知道哪种好吗？", "py": "Kěshì zhèlǐ yǒu zhème duō zhǒng, nǐ zhīdào nǎ zhǒng hǎo ma?", "vi": "Nhưng ở đây nhiều loại quá, em có biết loại nào ngon không?"},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "我觉得这种不错，你看它酒瓶做得都这么艺术。而且电视上经常有它的广告，我想味道应该不错。", "py": "Wǒ juéde zhè zhǒng búcuò, nǐ kàn tā jiǔpíng zuò de dōu zhème yìshù. Érqiě diànshì shàng jīngcháng yǒu tā de guǎnggào, wǒ xiǎng wèidào yīnggāi búcuò.", "vi": "Em thấy loại này ổn đấy, chai làm nghệ thuật ghê, lại hay quảng cáo trên TV nữa."},
                    {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "广告只会介绍优点，却不会说它的缺点。实际上，很多东西并不像广告上说的那么好，所以不能完全相信广告。", "py": "Guǎnggào zhǐ huì jièshào yōudiǎn, què búhuì shuō tā de quēdiǎn. Shíjì shàng, hěn duō dōngxi bìng bù xiàng guǎnggào shàng shuō de nàme hǎo, suǒyǐ bù néng wánquán xiāngxìn guǎnggào.", "vi": "Quảng cáo chỉ nói ưu điểm chứ chẳng nói nhược điểm. Thực tế nhiều thứ không tốt như quảng cáo nói."},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "你说的也对。", "py": "Nǐ shuō de yě duì.", "vi": "Anh nói cũng đúng."}
                ]
            }
        ],
        "passages": [
            {
                "id": "u5_p1",
                "title_zh": "课文四 · 只买对的，不买贵的",
                "title_vi": "Bài khóa 4 · Chỉ mua cái đúng, không mua cái đắt",
                "grammar_tags": ["对……来说", "考虑", "浪费"],
                "keywords": ["标准", "样子", "年龄", "适合"],
                "sentences": [
                    {"zh": "买衣服只考虑价格当然不好，但是只考虑买好看的也不一定好。", "py": "Mǎi yīfu zhǐ kǎolǜ jiàgé dāngrán bù hǎo, dànshì zhǐ kǎolǜ mǎi hǎokàn de yě bù yīdìng hǎo.", "vi": "Mua quần áo chỉ nghĩ tới giá tất nhiên không tốt, nhưng chỉ chọn cái đẹp cũng chưa chắc hay."},
                    {"zh": "我买衣服的标准是“只买对的，不买贵的”。第一，自己穿着舒服，第二，衣服的质量要好，而且又不能太贵。", "py": "Wǒ mǎi yīfu de biāozhǔn shì “zhǐ mǎi duì de, bù mǎi guì de”. Dì yī, zìjǐ chuānzhe shūfu, dì èr, yīfu de zhìliàng yào hǎo, érqiě yòu bù néng tài guì.", "vi": "Tiêu chuẩn mua quần áo của tôi là “chỉ mua cái đúng, không mua cái đắt”: mặc thoải mái, chất lượng tốt, giá không quá đắt."},
                    {"zh": "对我来说，衣服的样子流行不流行并不是很重要。", "py": "Duì wǒ láishuō, yīfu de yàngzi liúxíng bù liúxíng bìng búshì hěn zhòngyào.", "vi": "Đối với tôi, kiểu dáng có hợp mốt hay không không phải điều quá quan trọng."},
                    {"zh": "很多年龄大的人喜欢在打折的时候买便宜的衣服，但对那些衣服是不是适合自己却考虑得不多。这点是我理解不了的，因为如果不适合自己，即使花钱很少，也是一种浪费。", "py": "Hěn duō niánlíng dà de rén xǐhuan zài dǎzhé de shíhou mǎi piányi de yīfu, dàn duì nàxiē yīfu shìbushì shìhé zìjǐ què kǎolǜ de bù duō. Zhè diǎn shì wǒ lǐjiě bù liǎo de, yīnwèi rúguǒ bú shìhé zìjǐ, jíshǐ huā qián hěn shǎo, yě shì yī zhǒng làngfèi.", "vi": "Nhiều người lớn tuổi hay mua đồ rẻ dịp giảm giá nhưng ít cân nhắc có hợp với mình không — nếu không hợp dù rẻ vẫn là lãng phí."}
                ],
                "summary_vi": "Tiêu chuẩn mua quần áo: mặc thoải mái, chất lượng tốt, giá vừa phải — không hợp mình dù rẻ vẫn là lãng phí.",
                "summary_zh": "“只买对的，不买贵的”：舒服、质量好、价格合理且适合自己，才不会浪费。"
            },
            {
                "id": "u5_p2",
                "title_zh": "课文五 · 网上购物",
                "title_vi": "Bài khóa 5 · Mua sắm trực tuyến",
                "grammar_tags": ["尤其", "受到", "任何"],
                "keywords": ["购物", "尤其", "吸引", "寄"],
                "sentences": [
                    {"zh": "现在网上购物变得越来越流行了，年轻人尤其喜欢在网上买东西。", "py": "Xiànzài wǎngshàng gòuwù biànde yuèláiyuè liúxíng le, niánqīngrén yóuqí xǐhuan zài wǎngshàng mǎi dōngxi.", "vi": "Hiện nay mua sắm online ngày càng thịnh hành, giới trẻ đặc biệt thích mua đồ trên mạng."},
                    {"zh": "在网上几乎什么都可以买到，你可以上网买书、买衣服、买包，还可以买家具、买手机。", "py": "Zài wǎngshàng jīhū shénme dōu kěyǐ mǎidào, nǐ kěyǐ shàngwǎng mǎi shū, mǎi yīfu, mǎi bāo, hái kěyǐ mǎi jiājù, mǎi shǒujī.", "vi": "Trên mạng hầu như thứ gì cũng mua được: sách, quần áo, túi xách, nội thất, điện thoại."},
                    {"zh": "网上购物能够受到人们的喜爱，原因主要有两个：首先，网上的东西很多，而且比去商店买便宜，这是吸引人们购买的主要原因。", "py": "Wǎngshàng gòuwù nénggòu shòudào rénmen de xǐ'ài, yuányīn zhǔyào yǒu liǎng gè: shǒuxiān, wǎngshàng de dōngxi hěn duō, érqiě bǐ qù shāngdiàn mǎi piányi, zhè shì xīyǐn rénmen gòumǎi de zhǔyào yuányīn.", "vi": "Mua sắm online được yêu thích chủ yếu vì hai lý do: trước hết hàng đa dạng lại rẻ hơn ngoài tiệm."},
                    {"zh": "其次，人们可以在任何时间上网购买自己喜欢的东西，卖家可以把你买的东西寄到你办公室或者家里，非常方便。", "py": "Qícì, rénmen kěyǐ zài rènhé shíjiān shàngwǎng gòumǎi zìjǐ xǐhuan de dōngxi, màijiā kěyǐ bǎ nǐ mǎi de dōngxi jì dào nǐ bàngōngshì huòzhě jiā lǐ, fēicháng fāngbiàn.", "vi": "Thứ hai, có thể mua bất cứ lúc nào và người bán gửi tận văn phòng hoặc nhà riêng, rất tiện."}
                ],
                "summary_vi": "2 lý do mua sắm online được yêu thích: nhiều mẫu giá rẻ, và mua bất cứ lúc nào giao hàng tận nơi.",
                "summary_zh": "网购受欢迎的两大原因：商品多且便宜；随时可买并直接寄到家里或办公室。"
            }
        ]
    },
    6: {
        "dialogues": [
            {
                "id": "u6_d1",
                "title_zh": "课文一 · 张远和李进聊昨晚的购物经历",
                "title_vi": "Bài khóa 1 · Trương Viễn và Lý Tiến kể chuyện đi siêu thị tối qua",
                "setting_zh": "张远和李进聊昨晚去超市买东西的经历。",
                "setting_vi": "Trương Viễn hỏi Lý Tiến sao tối qua gọi không nghe máy.",
                "grammar_tags": ["竟然", "打扰", "售货员"],
                "turns": [
                    {"speaker": "Trương Viễn", "speaker_zh": "张远", "zh": "昨天晚上我给你打电话一直没人接，你忙什么呢？", "py": "Zuówǎn wǒ gěi nǐ dǎ diànhuà yīzhí méi rén jiē, nǐ máng shénme ne?", "vi": "Tối qua mình gọi cậu mãi không ai nghe máy, cậu bận gì thế?"},
                    {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "昨天妻子让我陪她去超市买果汁。我把手机忘在家里了。", "py": "Zuótiān qīzi ràng wǒ péi tā qù chāoshì mǎi guǒzhī. Wǒ bǎ shǒujī wàng zài jiā lǐ le.", "vi": "Hôm qua vợ bảo mình đi cùng ra siêu thị mua nước ép. Mình để quên điện thoại ở nhà."},
                    {"speaker": "Trương Viễn", "speaker_zh": "张远", "zh": "买这么点儿东西也用不了那么长时间啊！", "py": "Mǎi zhème diǎnr dōngxi yě yòng bu liǎo nàme cháng shíjiān a!", "vi": "Mua có chút đồ đó cũng đâu cần lâu tới thế!"},
                    {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "我们先去逛了会儿商场。一进门，售货员就热情地为我们介绍这、介绍那，她买了一条裤子、一件衬衫、两双袜子，然后我们就高高兴兴地回家了。买东西时我只看自己想买的，而且喜欢自己看，自己选，不希望被别人打扰。", "py": "Wǒmen xiān qù guàng le huìr shāngchǎng. Yī jìnmén, shòuhuòyuán jiù rèqíng de wèi wǒmen jièshào zhè, jièshào nà, tā mǎi le yī tiáo kùzi, yī jiàn chènshān, liǎng shuāng wàzi, ránhòu wǒmen jiù gāogāoxìngxìng de huíjiā le. Mǎi dōngxi shí wǒ zhǐ kàn zìjǐ xiǎng mǎi de, érqiě xǐhuan zìjǐ kàn, zìjǐ xuǎn, bù xīwàng bèi biérén dǎrǎo.", "vi": "Tụi mình ghé dạo trung tâm thương mại trước. Vợ mình mua quần, áo sơ mi, 2 đôi tất rồi vui vẻ về nhà. Mình thích tự xem tự chọn, không thích bị làm phiền."},
                    {"speaker": "Trương Viễn", "speaker_zh": "张远", "zh": "是啊！回家以后，我才发现，竟然忘了去商场的超市买果汁！", "py": "Shì a! Huíjiā yǐhòu, wǒ cái fāxiàn, jìngrán wàng le qù shāngchǎng de chāoshì mǎi guǒzhī!", "vi": "Về đến nhà mới phát hiện thế mà lại quên ghé siêu thị mua nước ép!"}
                ]
            },
            {
                "id": "u6_d2",
                "title_zh": "课文三 · 李进在商场买行李箱",
                "title_vi": "Bài khóa 3 · Lý Tiến mua vali ở trung tâm thương mại",
                "setting_zh": "李进在商场挑行李箱，售货员介绍保修活动。",
                "setting_vi": "Lý Tiến chọn mua vali nhẹ có khuyến mãi và bảo hành 1 năm.",
                "grammar_tags": ["值得", "免费", "修理"],
                "turns": [
                    {"speaker": "Nhân viên", "speaker_zh": "售货员", "zh": "先生，我们店的行李箱都在这里，请问您要什么样的？", "py": "Xiānsheng, wǒmen diàn de xínglixiāng dōu zài zhèlǐ, qǐngwèn nín yào shénme yàng de?", "vi": "Thưa anh, vali của tiệm đều ở đây hết ạ, anh muốn loại thế nào?"},
                    {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "我想买一个轻一点儿的。", "py": "Wǒ xiǎng mǎi yī gè qīng yīdiǎnr de.", "vi": "Tôi muốn mua một chiếc nhẹ một chút."},
                    {"speaker": "Nhân viên", "speaker_zh": "售货员", "zh": "您看看这个，不管从价格方面看，还是从质量上看，都是值得考虑的。", "py": "Nín kànkan zhège, bùguǎn cóng jiàgé fāngmiàn kàn, háishì cóng zhìliàng shàng kàn, dōu shì zhídé kǎolǜ de.", "vi": "Anh xem chiếc này xem, cả giá lẫn chất lượng đều đáng cân nhắc ạ."},
                    {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "质量是不错，请问这个多少钱？", "py": "Zhìliàng shì búcuò, qǐngwèn zhège duōshao qián?", "vi": "Chất lượng ổn đấy, cho hỏi chiếc này bao nhiêu tiền?"},
                    {"speaker": "Nhân viên", "speaker_zh": "售货员", "zh": "现在我们商场正好有活动，打完折是999。另外，一年内我们都负责免费修理。", "py": "Xiànzài wǒmen shāngchǎng zhènghǎo yǒu huódòng, dǎwán zhé shì jiǔjiǔjiǔ. Lìngwài, yī nián nèi wǒmen dōu fùzé miǎnfèi xiūlǐ.", "vi": "Hiện trung tâm đang khuyến mãi, giảm còn 999 tệ, bảo hành sửa miễn phí 1 năm ạ."},
                    {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "你们的服务不错，价格也可以，就买这个吧。", "py": "Nǐmen de fúwù búcuò, jiàgé yě kěyǐ, jiù mǎi zhège ba.", "vi": "Dịch vụ tốt, giá hợp lý, lấy chiếc này đi."}
                ]
            }
        ],
        "passages": [
            {
                "id": "u6_p1",
                "title_zh": "课文四 · 书店“购书送好礼”活动",
                "title_vi": "Bài khóa 4 · Khuyến mãi “Mua sách tặng quà” của hiệu sách",
                "grammar_tags": ["其中", "满", "免费"],
                "keywords": ["举行", "小说", "会员卡", "获得"],
                "sentences": [
                    {"zh": "顾客朋友们，为了感谢大家的支持，我们书店今天举行“购书送好礼”活动，购书满一百元送一个笔记本，满二百元送一本词典。", "py": "Gùkè péngyoumen, wèile gǎnxiè dàjiā de zhīchí, wǒmen shūdiàn jīntiān jǔxíng “gòushū sòng hǎolǐ” huódòng, gòushū mǎn yībǎi yuán sòng yī gè bǐjìběn, mǎn èrbǎi yuán sòng yī běn cídiǎn.", "vi": "Thưa quý khách, hiệu sách hôm nay tổ chức “Mua sách tặng quà”: đủ 100 tệ tặng sổ tay, đủ 200 tệ tặng từ điển."},
                    {"zh": "另外，一些图书还有打折活动，其中，小说7.5折，地图8折，留学考试用书6折。", "py": "Lìngwài, yīxiē túshū hái yǒu dǎzhé huódòng, qízhōng, xiǎoshuō qī diǎn wǔ zhé, dìtú bā zhé, liúxué kǎoshì yòngshū liù zhé.", "vi": "Ngoài ra giảm giá: tiểu thuyết 7.5折, bản đồ 8折, sách ôn thi du học 6折."},
                    {"zh": "如果购书满五百元可免费办会员卡，以后购书可打8折。", "py": "Rúguǒ gòushū mǎn wǔbǎi yuán kě miǎnfèi bàn huìyuánkǎ, yǐhòu gòushū kě dǎ bā zhé.", "vi": "Mua đủ 500 tệ làm thẻ hội viên miễn phí, về sau mua sách giảm còn 80%."},
                    {"zh": "今天过生日的朋友和所有的小朋友还可以获得一份小礼物。欢迎大家选购。", "py": "Jīntiān guò shēngrì de péngyou hé suǒyǒu de xiǎopéngyou hái kěyǐ huòdé yī fèn xiǎo lǐwù. Huānyíng dàjiā xuǎngòu.", "vi": "Khách sinh nhật hôm nay và tất cả các em nhỏ đều nhận được quà nhỏ."}
                ],
                "summary_vi": "Thông báo ưu đãi tại hiệu sách: tặng sổ/từ điển theo hóa đơn, giảm giá sách theo nhóm, làm thẻ hội viên miễn phí từ 500 tệ.",
                "summary_zh": "书店满额赠礼、分类打折、满500元免费办会员卡，并赠送生日及小朋友小礼物。"
            },
            {
                "id": "u6_p2",
                "title_zh": "课文五 · 一分钱一分货",
                "title_vi": "Bài khóa 5 · Tiền nào của nấy",
                "grammar_tags": ["例如", "举办", "降低"],
                "keywords": ["质量", "情况", "活动", "价格"],
                "sentences": [
                    {"zh": "人们常说“一分钱一分货”，意思是东西的质量和价格有很大的关系，也可以说“便宜没好货，好货不便宜”。", "py": "Rénmen cháng shuō “yī fēn qián yī fēn huò”, yìsi shì dōngxi de zhìliàng hé jiàgé yǒu hěn dà de guānxì, yě kěyǐ shuō “piányi méi hǎo huò, hǎo huò bù piányi”.", "vi": "Người ta thường nói “tiền nào của nấy”, cũng hay nói “của rẻ không ngon, của ngon không rẻ”."},
                    {"zh": "一般情况下，你花的钱越多，买的东西也就越好，其实也不一定都是这样的。", "py": "Yībān qíngkuàng xià, nǐ huā de qián yuè duō, mǎi de dōngxi yě jiù yuè hǎo, qíshí yě bù yīdìng dōu shì zhèyàng de.", "vi": "Thông thường bỏ càng nhiều tiền thì đồ mua càng tốt, nhưng thật ra cũng không hẳn lúc nào cũng thế."},
                    {"zh": "有的时候，质量很好的东西也会很便宜。例如，春天来了，冬天的衣服就会打折，质量很好，还很便宜，花很少的钱就可以买到。", "py": "Yǒu de shíhou, zhìliàng hěn hǎo de dōngxi yě huì hěn piányi. Lìrú, chūntiān lái le, dōngtiān de yīfu jiù huì dǎzhé, zhìliàng hěn hǎo, hái hěn piányi, huā hěn shǎo de qián jiù kěyǐ mǎidào.", "vi": "Đôi khi đồ tốt cũng rất rẻ. Ví dụ xuân đến áo đông giảm giá, vừa tốt vừa rẻ."},
                    {"zh": "一到节日，商场也会举办各种各样的活动，降低价格，这个时候我们也可以买到又便宜又好的东西。", "py": "Yī dào jiérì, shāngchǎng yě huì jǔbàn gèzhǒng gèyàng de huódòng, jiàngdī jiàgé, zhège shíhou wǒmen yě kěyǐ mǎidào yòu piányi yòu hǎo de dōngxi.", "vi": "Cứ đến dịp lễ, trung tâm thương mại tổ chức nhiều hoạt động hạ giá, lúc ấy ta có thể mua đồ vừa rẻ vừa tốt."}
                ],
                "summary_vi": "“Tiền nào của nấy” đúng trong phần lớn trường hợp, nhưng dịp giao mùa và lễ hội vẫn có thể mua đồ tốt giá rẻ.",
                "summary_zh": "通常价高质优，但换季打折和节日促销时也能以低价买到高质量商品。"
            }
        ]
    },
    7: {
        "dialogues": [
            {
                "id": "u7_d1",
                "title_zh": "课文一 · 养成早睡锻炼的好习惯",
                "title_vi": "Bài khóa 1 · Tạo thói quen ngủ sớm và tập thể dục",
                "setting_zh": "小夏最近经常觉得累，小雨建议他多运动少熬夜。",
                "setting_vi": "Tiểu Hạ dạo này hay mệt mỏi, Tiểu Vũ khuyên nên vận động và ngủ sớm.",
                "grammar_tags": ["与其……不如……", "养成习惯", "散步"],
                "turns": [
                    {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "最近总是觉得头晕、没精神，晚上还睡不好，不知道怎么回事。", "py": "Zuìjìn zǒngshì juéde tóuyūn, méi jīngshén, wǎnshang hái shuì bu hǎo, bù zhīdào zěnme huíshì.", "vi": "Dạo này mình cứ thấy chóng mặt, thiếu sức sống, tối còn ngủ không ngon chẳng hiểu sao."},
                    {"speaker": "Tiểu Vũ", "speaker_zh": "小雨", "zh": "你天天晚上看手机看到凌晨两点，能不累吗？与其生病了再去吃药，不如现在就早睡早起。", "py": "Nǐ tiāntiān wǎnshang kàn shǒujī kàn dào língchén liǎng diǎn, néng bú lèi ma? Yǔqí shēngbìng le zài qù chīyào, bùrú xiànzài jiù zǎoshuì zǎoqǐ.", "vi": "Ngày nào cậu cũng lướt điện thoại tới 2 giờ sáng sao mà không mệt? Thay vì ốm rồi mới uống thuốc, chi bằng giờ ngủ sớm dậy sớm đi."},
                    {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "也是，但我工作完都九点了，哪有时间去健身房啊？", "py": "Yěshì, dàn wǒ gōngzuò wán dōu jiǔ diǎn le, nǎ yǒu shíjiān qù jiànshēnfáng a?", "vi": "Cũng phải, nhưng mình làm xong đã 9 giờ rồi, làm gì có thời gian ra phòng tập?"},
                    {"speaker": "Tiểu Vũ", "speaker_zh": "小雨", "zh": "不需要去健身房。每天吃完晚饭下楼散步半小时，周末去公园跑跑步，很快就会舒服很多！", "py": "Bù xūyào qù jiànshēnfáng. Měitiān chīwán wǎnfàn xiàlóu sànbù bàn xiǎoshí, zhōumò qù gōngyuán pǎopǎobù, hěn kuài jiù huì shūfu hěn duō!", "vi": "Đâu cần ra phòng tập. Mỗi ngày ăn tối xong xuống đi bộ nửa tiếng, cuối tuần ra công viên chạy bộ là khỏe khoắn ngay!"}
                ]
            },
            {
                "id": "u7_d2",
                "title_zh": "课文三 · 北方气候与生活调节",
                "title_vi": "Bài khóa 3 · Chăm sóc sức khỏe khi đổi thời tiết",
                "setting_zh": "同事提醒刚来北方的小李多喝水、注意气候干燥。",
                "setting_vi": "Đồng nghiệp nhắc nhở Tiểu Lý mới tới phương Bắc chú ý giữ ẩm cơ thể.",
                "grammar_tags": ["估计", "适应", "适当"],
                "turns": [
                    {"speaker": "Đồng nghiệp", "speaker_zh": "同事", "zh": "你桌子上怎么那么多纸巾？感冒了吗？", "py": "Nǐ zhuōzi shàng zěnme nàme duō zhǐjīn? Gǎnmào le ma?", "vi": "Sao trên bàn cậu nhiều khăn giấy thế? Bị cảm rồi à?"},
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "没有，可能是不太习惯这里的气候，天气太干燥，刚才鼻子流血了。", "py": "Méiyǒu, kěnéng shì bú tài xíguàn zhèlǐ de qìhòu, tiānqì tài gānzào, gāngcái bízi liúxiě le.", "vi": "Không, chắc tại chưa quen khí hậu ở đây, trời khô quá nên vừa nãy chảy máu cam chút."},
                    {"speaker": "Đồng nghiệp", "speaker_zh": "同事", "zh": "刚来都会这样，平时多喝点温水、多吃水果，房间里放个加湿器会舒服很多。", "py": "Gāng lái dōu huì zhèyàng, píngshí duō hē diǎn wēnshuǐ, duō chī shuǐguǒ, fángjiān lǐ fàng gè jiāshīqì huì shūfu hěn duō.", "vi": "Mới tới hay thế lắm, ngày thường chịu khó uống nước ấm, ăn trái cây và để máy tạo ẩm trong phòng sẽ dễ chịu hơn nhiều."}
                ]
            }
        ],
        "passages": [
            {
                "id": "u7_p1",
                "title_zh": "课文四 · 什么是真正的健康",
                "title_vi": "Bài đọc 1 · Thế nào là sức khỏe thật sự?",
                "grammar_tags": ["不仅……而且……", "最好", "减轻压力"],
                "keywords": ["健康", "精神", "锻炼", "睡眠"],
                "sentences": [
                    {"zh": "每个人都希望自己能够健康地生活，但到底什么才算真正的健康呢？", "py": "Měi gè rén dōu xīwàng zìjǐ nénggòu jiànkāng de shēnghuó, dàn dàodǐ shénme cái suàn zhēnzhèng de jiànkāng ne?", "vi": "Ai cũng mong mình sống khỏe mạnh, nhưng rốt cuộc thế nào mới được tính là khỏe mạnh thật sự?"},
                    {"zh": "过去人们常常以为，只要身体不生病，不去看医生吃药，就算是健康。", "py": "Guòqù rénmen chángcháng yǐwéi, zhǐyào shēntǐ bù shēngbìng, bú qù kàn yīshēng chīyào, jiù suàn shì jiànkāng.", "vi": "Trước kia mọi người thường nghĩ chỉ cần cơ thể không ốm đau, không phải uống thuốc khám bác sĩ đã là khỏe."},
                    {"zh": "现在科学家和医生都认识到，真正的健康不仅是指身体没有病，而且还包括精神上的健康。", "py": "Xiànzài kēxuéjiā hé yīshēng dōu rènshi dào, zhēnzhèng de jiànkāng bùjǐn shì zhǐ shēntǐ méiyǒu bìng, érqiě hái bāokuò jīngshén shàng de jiànkāng.", "vi": "Ngày nay các nhà khoa học và bác sĩ đều nhận ra sức khỏe đích thực không chỉ là cơ thể không bệnh mà còn gồm cả sức khỏe tinh thần."},
                    {"zh": "如果平时注意规律睡眠、适当运动、学会放松来减轻压力，你就是自己最好的医生。", "py": "Rúguǒ píngshí zhùyì guīlǜ shuìmián, shìdàng yùndòng, xuéhuì fàngsōng lái jiǎnqīng yālì, nǐ jiùshì zìjǐ zuì hǎo de yīshēng.", "vi": "Nếu biết ngủ nghỉ điều độ, vận động vừa phải và thư giãn giảm áp lực, chính bạn là bác sĩ tốt nhất của bản thân."}
                ],
                "summary_vi": "Sức khỏe toàn diện gồm cả thể chất lẫn tinh thần — thói quen sinh hoạt khoa học quan trọng hơn thuốc thang.",
                "summary_zh": "真正的健康是身心两方面的平衡，规律作息、适量运动与好心情才是最好的良药。"
            },
            {
                "id": "u7_p2",
                "title_zh": "课文五 · 科学减肥，拒绝焦虑",
                "title_vi": "Bài đọc 2 · Giảm cân khoa học, đừng cực đoan",
                "grammar_tags": ["千万不要", "适当", "习惯"],
                "keywords": ["减肥", "饮食", "散步", "健康"],
                "sentences": [
                    {"zh": "到了夏天，身边不少朋友又把“减肥”挂在了嘴边，甚至为了瘦下来干脆不吃晚饭。", "py": "Dào le xiàtiān, shēnbiān bùshǎo péngyou yòu bǎ “jiǎnféi” guà zài le zuǐbiān, shènzhì wèile shòu xiàlái gāncuì bù chī wǎnfàn.", "vi": "Đến mùa hè, nhiều bạn bè lại nhắc chuyện giảm cân, thậm chí nhịn luôn bữa tối để gầy nhanh."},
                    {"zh": "其实，不吃东西不但容易肚子疼，而且一旦恢复正常饮食，体重马上又会升回来。", "py": "Qíshí, bù chī dōngxi búdàn róngyì dùzi téng, érqiě yīdàn huīfù zhèngcháng yǐnshí, tǐzhòng mǎshàng yòu huì shēng huílái.", "vi": "Thật ra nhịn ăn không chỉ dễ đau dạ dày mà hễ ăn lại bình thường là cân nặng tăng vọt lại ngay."},
                    {"zh": "科学的办法是少喝高糖奶茶、少抽烟熬夜，每天坚持适量运动，慢慢养成健康的好习惯。", "py": "Kēxué de bànfǎ shì shǎo hē gāotáng nǎichá, shǎo chōuyān áoyè, měitiān jiānchí shìliàng yùndòng, mànmàn yǎngchéng jiànkāng de hǎo xíguàn.", "vi": "Cách khoa học là giảm trà sữa nhiều đường, bớt thức khuya, tập thể dục vừa sức mỗi ngày để hình thành nếp sống lành mạnh."}
                ],
                "summary_vi": "Nhịn ăn phản khoa học dễ gây hại sức khỏe; cắt giảm đồ ngọt và vận động đều đặn mới bền vững.",
                "summary_zh": "科学减肥需要管住嘴、迈开腿并保持规律作息，切忌盲目节食。"
            }
        ]
    },
    8: {
        "dialogues": [
            {
                "id": "u8_d1",
                "title_zh": "课文一 · 吃巧克力能让心情变好",
                "title_vi": "Bài khóa 1 · Ăn sô-cô-la giúp tâm trạng vui vẻ",
                "setting_zh": "李老师和高老师在办公室一边品尝巧克力一边聊心情调节。",
                "setting_vi": "Cô Lý và thầy Cao nói chuyện về cách cải thiện tâm trạng khi làm việc căng thẳng.",
                "grammar_tags": ["使", "心情", "愉快"],
                "turns": [
                    {"speaker": "Thầy Cao", "speaker_zh": "高老师", "zh": "李老师，这盒巧克力看着很不错，是我亲戚从国外带回来的，您尝一块儿？", "py": "Lǐ lǎoshī, zhè hé qiǎokèlì kànzhe hěn búcuò, shì wǒ qīnqì cóng guówài dài huílái de, nín cháng yī kuàir?", "vi": "Cô Lý ơi, hộp sô-cô-la này người thân tôi mang từ nước ngoài về ngon lắm, cô thử một miếng nhé?"},
                    {"speaker": "Cô Lý", "speaker_zh": "李老师", "zh": "谢谢！我特别喜欢吃巧克力，听说心情不太好或者工作压力大的时候，吃块巧克力还能使人的心情变得愉快呢。", "py": "Xièxie! Wǒ tèbié xǐhuan chī qiǎokèlì, tīngshuō xīnqíng bú tài hǎo huòzhě gōngzuò yālì dà de shíhou, chī kuài qiǎokèlì hái néng shǐ rén de xīnqíng biànde yúkuài ne.", "vi": "Cảm ơn thầy! Tôi cực thích ăn sô-cô-la, nghe nói lúc tâm trạng không vui hay áp lực công việc, ăn một miếng còn giúp vui vẻ hơn nữa đấy."}
                ]
            },
            {
                "id": "u8_d2",
                "title_zh": "课文三 · 周末去郊区欣赏风景",
                "title_vi": "Bài khóa 3 · Cuối tuần ngắm cảnh thư giãn",
                "setting_zh": "小雨邀请孙月周末放慢脚步，去郊外走走看看。",
                "setting_vi": "Tiểu Vũ rủ Tôn Nguyệt cuối tuần ra ngoại ô hít thở không khí trong lành.",
                "grammar_tags": ["往往", "因此", "发现美"],
                "turns": [
                    {"speaker": "Tiểu Vũ", "speaker_zh": "小雨", "zh": "最近大家工作节奏太快，每天低头看手机，很少抬头看看天空和树叶的变化。", "py": "Zuìjìn dàjiā gōngzuò jiézòu tài kuài, měitiān dītóu kàn shǒujī, hěn shǎo táitóu kànkan tiānkōng hé shùyè de biànhuà.", "vi": "Dạo này nhịp làm việc nhanh quá, suốt ngày cúi đầu xem điện thoại, ít khi ngẩng lên ngắm bầu trời và lá cây."},
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "可不是嘛！因此这周末我们别待在房间里了，带上相机去老街和公园散散步、放松一下心情吧！", "py": "Kě búshì ma! Yīncǐ zhè zhōumò wǒmen bié dāi zài fángjiān lǐ le, dài shàng xiàngjī qù lǎojiē hé gōngyuán sànsanbù, fàngsōng yīxià xīnqíng ba!", "vi": "Chứ còn gì nữa! Vì thế cuối tuần này tụi mình đừng ở lì trong phòng nữa, mang máy ảnh dạo phố cổ và công viên cho thư thái nhé!"}
                ]
            }
        ],
        "passages": [
            {
                "id": "u8_p1",
                "title_zh": "课文四 · 生活中不缺少美",
                "title_vi": "Bài đọc 1 · Cuộc sống không thiếu cái đẹp",
                "grammar_tags": ["并不是……而是……", "只要……就……", "换个角度"],
                "keywords": ["缺少", "角度", "风景", "乐观"],
                "sentences": [
                    {"zh": "法国著名艺术家罗丹曾经说过：“生活中并不是缺少美，而是缺少发现美的眼睛。”", "py": "Fǎguó zhùmíng yìshùjiā Luódān céngjīng shuōguò: “Shēnghuó zhōng bìng búshì quēshǎo měi, érshì quēshǎo fāxiàn měi de yǎnjing.”", "vi": "Nghệ sĩ nổi tiếng người Pháp Rodin từng nói: “Cuộc sống vốn không thiếu cái đẹp, chỉ thiếu đôi mắt biết phát hiện cái đẹp.”"},
                    {"zh": "很多时候我们觉得日子又忙又无聊，往往是因为心里只想着赶时间，忘了停下来看看身边的景色。", "py": "Hěn duō shíhou wǒmen juéde rìzi yòu máng yòu wúliáo, wǎngwǎng shì yīnwèi xīn lǐ zhǐ xiǎngzhe gǎn shíjiān, wàng le tíng xiàlái kànkan shēnbiān de jǐngsè.", "vi": "Nhiều lúc ta thấy ngày tháng bận rộn tẻ nhạt là vì chỉ mải chạy đua thời gian mà quên dừng lại ngắm cảnh vật quanh mình."},
                    {"zh": "其实，早晨街道上温暖的阳光、雨后干净的空气、陌生人温柔的微笑，到处都是值得欣赏的美好。", "py": "Qíshí, zǎochen jiēdào shàng wēnnuǎn de yángguāng, yǔ hòu gānjìng de kōngqì, mòshēngrén wēnróu de wēixiào, dàochù dōu shì zhídé xīnshǎng de měihǎo.", "vi": "Thật ra ánh nắng sớm ấm áp trên phố, không khí trong lành sau mưa hay nụ cười hiền hòa của người lạ đều là những vẻ đẹp đáng trân trọng."},
                    {"zh": "只要学会换一个积极乐观的角度看世界，每一天都会充满阳光。", "py": "Zhǐyào xuéhuì huàn yī gè jījí lèguān de jiǎodù kàn shìjiè, měi yī tiān dōu huì chōngmǎn yángguāng.", "vi": "Chỉ cần học cách đổi một góc nhìn tích cực lạc quan, mỗi ngày đều ngập tràn ánh nắng."}
                ],
                "summary_vi": "Cái đẹp nằm ngay trong từng khoảnh khắc bình dị — chậm lại và giữ góc nhìn lạc quan sẽ thấy cuộc đời rất đáng yêu.",
                "summary_zh": "放慢脚步、用积极乐观的态度去感受日常细节，处处都能发现生活的美好。"
            },
            {
                "id": "u8_p2",
                "title_zh": "课文五 · 好心情是可以创造的",
                "title_vi": "Bài đọc 2 · Tâm trạng tốt là thứ có thể tự tạo ra",
                "grammar_tags": ["使", "充满", "耐心"],
                "keywords": ["心情", "音乐", "颜色", "积极"],
                "sentences": [
                    {"zh": "每个人都会遇到不开心或者觉得枯燥的时候，关键是怎么调节自己的心情。", "py": "Měi gè rén dōu huì yùdào bù kāixīn huòzhě juéde kūzào de shíhou, guānjiàn shì zěnme tiáojié zìjǐ de xīnqíng.", "vi": "Ai cũng có lúc buồn bã hay thấy nhàm chán, điều cốt lõi là biết cách điều chỉnh tâm trạng của mình."},
                    {"zh": "在桌子上摆一束新鲜的花、听一首温柔的轻音乐，都能使整个空间充满生气。", "py": "Zài zhuōzi shàng bǎi yī shù xīnxiān de huā, tīng yī shǒu wēnróu de qīngyīnyuè, dōu néng shǐ zhěnggè kōngjiān chōngmǎn shēngqì.", "vi": "Đặt một bó hoa tươi trên bàn, nghe một bản nhạc nhẹ êm dịu đều khiến cả căn phòng tràn đầy sức sống."},
                    {"zh": "当你对生活多一点耐心和热情，生活也会回馈你更多惊喜。", "py": "Dāng nǐ duì shēnghuó duō yīdiǎn nàixīn hé rèqíng, shēnghuó yě huì huíkuì nǐ gèng duō jīngxǐ.", "vi": "Khi bạn dành nhiều kiên nhẫn và nhiệt huyết hơn cho cuộc sống, cuộc sống cũng đáp lại bạn thật nhiều điều bất ngờ."}
                ],
                "summary_vi": "Thay đổi nhỏ như hoa tươi hay âm nhạc nhẹ nhàng giúp làm mới tâm trạng mỗi ngày.",
                "summary_zh": "用心布置生活的小角落，能让我们在忙碌中依然保持愉快积极的心境。"
            }
        ]
    },
    9: {
        "dialogues": [
            {
                "id": "u9_d1",
                "title_zh": "课文一 · 减肥一个月差点放弃",
                "title_vi": "Bài khóa 1 · Giảm cân 1 tháng suýt bỏ cuộc",
                "setting_zh": "王静看到孙月买了好多饼干，问她是不是不打算继续减肥了。",
                "setting_vi": "Vương Tĩnh thấy Tôn Nguyệt mua nhiều bánh quy nên hỏi thăm chuyện giảm cân.",
                "grammar_tags": ["难道", "坚持", "放弃"],
                "turns": [
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "怎么又买了这么多饼干和巧克力？难道你不减肥了？", "py": "Zěnme yòu mǎi le zhème duō bǐnggān hé qiǎokèlì? Nándào nǐ bù jiǎnféi le?", "vi": "Sao lại mua nhiều bánh quy với sô-cô-la thế? Chẳng lẽ cậu không giảm cân nữa à?"},
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "唉，别提了！我每天少吃多运动，坚持了一个月却只轻了一公斤，真想放弃了。", "py": "Ài, bié tí le! Wǒ měitiān shǎo chī duō yùndòng, jiānchí le yī gè yuè què zhǐ qīng le yī gōngjīn, zhēn xiǎng fàngqì le.", "vi": "Ôi, đừng nhắc nữa! Mình ăn ít tập nhiều kiên trì cả tháng mà chỉ giảm được 1 ký, muốn bỏ cuộc quá rồi."},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "才一个月就轻了一公斤已经很不错了！要想真的成功，现在千万不能放弃，得继续坚持下去！", "py": "Cái yī gè yuè jiù qīng le yī gōngjīn yǐjīng hěn búcuò le! Yào xiǎng zhēnde chénggōng, xiànzài qiānwàn bù néng fàngqì, děi jìxù jiānchí xiàqù!", "vi": "Mới một tháng đã nhẹ đi 1 ký là giỏi lắm rồi! Muốn thành công thật sự thì tuyệt đối không được bỏ lúc này, phải kiên trì tiếp đi!"}
                ]
            },
            {
                "id": "u9_d2",
                "title_zh": "课文三 · 通过努力克服困难",
                "title_vi": "Bài khóa 3 · Vượt qua thử thách nhờ nỗ lực",
                "setting_zh": "教练鼓励刚学打网球遇到瓶颈的学员不要气馁。",
                "setting_vi": "Huấn luyện viên động viên học viên mới tập quần vợt đừng nản lòng.",
                "grammar_tags": ["通过", "勇敢面对", "鼓励"],
                "turns": [
                    {"speaker": "Học viên", "speaker_zh": "学员", "zh": "教练，我练了这么久还是经常接不到球，是不是我太笨了？", "py": "Jiàoliàn, wǒ liàn le zhème jiǔ háishì jīngcháng jiē bu dào qiú, shìbushì wǒ tài bèn le?", "vi": "Thầy ơi, em tập mãi vẫn hay đánh hụt bóng, có phải em vụng quá không ạ?"},
                    {"speaker": "Huấn luyện viên", "speaker_zh": "教练", "zh": "别灰心！谁刚开始学都有一个慢慢熟悉的过程。只要勇敢面对失误，通过反复练习，水平一定能上去！", "py": "Bié huīxīn! Shéi gāng kāishǐ xué dōu yǒu yī gè mànmàn shúxī de guòchéng. Zhǐyào yǒnggǎn miànduì shīwù, tōngguò fǎnfù liànxí, shuǐpíng yīdìng néng shàngqù!", "vi": "Đừng nản! Ai mới học cũng phải có quá trình làm quen. Chỉ cần dũng cảm đối diện sai sót và luyện đều đặn thì trình độ chắc chắn lên!"}
                ]
            }
        ],
        "passages": [
            {
                "id": "u9_p1",
                "title_zh": "课文四 · 阳光总在风雨后",
                "title_vi": "Bài đọc 1 · Sau cơn mưa trời lại sáng",
                "grammar_tags": ["无论……都……", "即使……也……", "宝贵"],
                "keywords": ["失败", "经历", "梦想", "彩虹"],
                "sentences": [
                    {"zh": "没有人能够随随便便成功，通往梦想的路上总会遇到这样或那样的困难。", "py": "Méiyǒu rén nénggòu suísuíbiànbiàn chénggōng, tōngwǎng mèngxiǎng de lùshàng zǒng huì yùdào zhèyàng huò nàyàng de kùnnan.", "vi": "Không ai có thể thành công một cách tùy tiện, trên con đường đến ước mơ luôn gặp khó khăn này nọ."},
                    {"zh": "当失败突然出现的时候，很多人容易怀疑自己，甚至选择在离成功只有一步时放弃。", "py": "Dāng shībài tūrán chūxiàn de shíhou, hěn duō rén róngyì huáiyí zìjǐ, shènzhì xuǎnzé zài lí chénggōng zhǐ yǒu yī bù shí fàngqì.", "vi": "Khi thất bại bất ngờ ập tới, nhiều người dễ nghi ngờ bản thân rồi chọn bỏ cuộc ngay khi chỉ cách thành công đúng một bước."},
                    {"zh": "其实，每一次失败都是一次宝贵的经历，它能帮我们看清自己的不足，变得更加成熟。", "py": "Qíshí, měi yī cì shībài dōu shì yī cì bǎoguì de jīnglì, tā néng bāng wǒmen kànqīng zìjǐ de bùzú, biànde gèngjiā chéngshú.", "vi": "Thật ra mỗi lần thất bại đều là một trải nghiệm quý giá giúp ta nhìn rõ thiếu sót và trưởng thành hơn."},
                    {"zh": "无论遇到多大的风雨，只要不放弃、一步一步坚持下去，最后总能看到美丽的阳光和彩虹。", "py": "Wúlùn yùdào duō dà de fēngyǔ, zhǐyào bù fàngqì, yī bù yī bù jiānchí xiàqù, zuìhòu zǒng néng kàndào měilì de yángguāng hé cǎihóng.", "vi": "Bất kể gặp mưa gió lớn đến đâu, chỉ cần không bỏ cuộc và kiên trì từng bước, cuối cùng chắc chắn sẽ thấy nắng ấm và cầu vồng."}
                ],
                "summary_vi": "Thất bại là trải nghiệm quý giá rèn bản lĩnh — kiên trì vượt qua thử thách sẽ gặt hái thành công xứng đáng.",
                "summary_zh": "失败并不可怕，把挫折当作成长的经验，坚持到底就一定能迎来彩虹。"
            },
            {
                "id": "u9_p2",
                "title_zh": "课文五 · 过程往往比结果更重要",
                "title_vi": "Bài đọc 2 · Quá trình nhiều khi quý hơn kết quả",
                "grammar_tags": ["通过", "终于", "收获"],
                "keywords": ["过程", "结果", "自信", "鼓励"],
                "sentences": [
                    {"zh": "准备 HSK 考试的过程就像一次长跑，刚开始可能觉得生词很多、语法很难。", "py": "Zhǔnbèi HSK kǎoshì de guòchéng jiù xiàng yī cì chángpǎo, gāng kāishǐ kěnéng juéde shēngcí hěn duō, yǔfǎ hěn nán.", "vi": "Quá trình ôn thi HSK giống như một cuộc chạy đường dài, ban đầu có thể thấy nhiều từ mới và ngữ pháp khó."},
                    {"zh": "但当你每天坚持听录音、写汉字、跟朋友用汉语聊天，你会发现自己一天比一天更有自信。", "py": "Dàn dāng nǐ měitiān jiānchí tīng lùyīn, xiě hànzì, gēn péngyou yòng Hànyǔ liáotiān, nǐ huì fāxiàn zìjǐ yī tiān bǐ yī tiān gèng yǒu zìxìn.", "vi": "Nhưng khi mỗi ngày bạn kiên trì nghe bài, luyện viết chữ Hán và trò chuyện bằng tiếng Trung, bạn sẽ thấy mình tự tin lên từng ngày."},
                    {"zh": "等终于拿到好成绩那天，你就会明白：认真努力过的过程本身就是最大的收获。", "py": "Děng zhōngyú nádào hǎo chéngjì nà tiān, nǐ jiù huì míngbai: rènzhēn nǔlì guò de guòchéng běnshēn jiùshì zuì dà de shōuhuò.", "vi": "Đến ngày đạt điểm cao, bạn sẽ hiểu chính quá trình nỗ lực nghiêm túc đã là thu hoạch lớn nhất rồi."}
                ],
                "summary_vi": "Ôn HSK 4 như chạy bền: chính sự tiến bộ từng chút mỗi ngày là thành quả đáng tự hào nhất.",
                "summary_zh": "学习语言的每一步坚持都在悄悄累积力量，过程本身就是最宝贵的收获。"
            }
        ]
    },
    10: {
        "dialogues": [
            {
                "id": "u10_d1",
                "title_zh": "课文一 · 周末对幸福的感受",
                "title_vi": "Bài khóa 1 · Cảm nhận hạnh phúc ngày cuối tuần",
                "setting_zh": "孙月在礼拜天抽空陪母亲散步聊天，感受平凡的快乐。",
                "setting_vi": "Tôn Nguyệt dành ngày Chủ nhật đi dạo trò chuyện cùng mẹ.",
                "grammar_tags": ["不过", "永远", "礼拜天"],
                "turns": [
                    {"speaker": "Mẹ", "speaker_zh": "母亲", "zh": "孙月，你平时工作这么忙，今天礼拜天好不容易有点儿空儿，怎么不多睡一会儿？", "py": "Sūn Yuè, nǐ píngshí gōngzuò zhème máng, jīntiān lǐbàitiān hǎobùróngyì yǒudiǎnr kòngr, zěnme bù duō shuì yīhuìr?", "vi": "Tôn Nguyệt, ngày thường con làm bận thế, hôm nay Chủ nhật mãi mới có chút thời gian rảnh sao không ngủ thêm lát nữa?"},
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "平时我虽然挺忙的，不过我特别享受陪您买菜做饭、一起在阳台上喝茶聊天的时间。", "py": "Píngshí wǒ suīrán tǐng máng de, búguò wǒ tèbié xiǎngshòu péi nín mǎi cài zuòfàn, yīqǐ zài yángtái shàng hēchá liáotiān de shíjiān.", "vi": "Ngày thường con tuy bận thật, nhưng con rất tận hưởng khoảng thời gian đi chợ nấu cơm rồi uống trà trò chuyện với mẹ ở ban công."},
                    {"speaker": "Mẹ", "speaker_zh": "母亲", "zh": "一家人平平安安、有说有笑地在一起，比什么都幸福！", "py": "Yī jiā rén píngpíng'ān'ān, yǒushuōyǒuxiào de zài yīqǐ, bǐ shénme dōu xìngfú!", "vi": "Cả nhà bình an, vui vẻ sum vầy bên nhau hạnh phúc hơn bất cứ điều gì!"}
                ]
            },
            {
                "id": "u10_d2",
                "title_zh": "课文三 · 对未来方向的兴奋计划",
                "title_vi": "Bài khóa 3 · Kế hoạch tương lai đầy hứng khởi",
                "setting_zh": "王静和小林聊通过 HSK 4 级后读硕士或做翻译的理想。",
                "setting_vi": "Vương Tĩnh và Tiểu Lâm chia sẻ dự định học thạc sĩ và làm biên phiên dịch.",
                "grammar_tags": ["对……感兴趣", "不过", "兴奋"],
                "turns": [
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "你最近看着特别兴奋，是不是有什么好消息呀？", "py": "Nǐ zuìjìn kànzhe tèbié xīngfèn, shìbushì yǒu shénme hǎo xiāoxi ya?", "vi": "Dạo này trông cậu phấn khởi thế, có tin vui gì à?"},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "我申请的中文硕士项目被录取了！我对汉语和中国文化一直很感兴趣，以后想做一名优秀的翻译。", "py": "Wǒ shēnqǐng de Zhōngwén shuòshì xiàngmù bèi lùqǔ le! Wǒ duì Hànyǔ hé Zhōngguó wénhuà yīzhí hěn gǎn xìngqù, yǐhòu xiǎng zuò yī míng yōuxiù de fānyì.", "vi": "Chương trình thạc sĩ tiếng Trung mình nộp hồ sơ trúng tuyển rồi! Mình luôn thích tiếng Trung và văn hóa Trung Quốc, sau này muốn làm phiên dịch viên giỏi."},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "真为你高兴！只要选对了方向，做自己热爱的事业就是一种幸福。", "py": "Zhēn wèi nǐ gāoxìng! Zhǐyào xuǎn duì le fāngxiàng, zuò zìjǐ rè'ài de shìyè jiù shì yī zhǒng xìngfú.", "vi": "Mừng cho cậu thật sự! Chỉ cần chọn đúng hướng đi, làm công việc mình yêu thích chính là một niềm hạnh phúc."}
                ]
            }
        ],
        "passages": [
            {
                "id": "u10_p1",
                "title_zh": "课文四 · 幸福的标准",
                "title_vi": "Bài đọc 1 · Tiêu chuẩn của hạnh phúc",
                "grammar_tags": ["不过", "与……有关", "往往"],
                "keywords": ["幸福", "标准", "满足", "内心"],
                "sentences": [
                    {"zh": "到底什么是幸福？不同的人心里往往有不同的标准。", "py": "Dàodǐ shénme shì xìngfú? Bùtóng de rén xīn lǐ wǎngwǎng yǒu bùtóng de biāozhǔn.", "vi": "Rốt cuộc thế nào là hạnh phúc? Trong lòng mỗi người thường có một tiêu chuẩn khác nhau."},
                    {"zh": "有的人觉得有花不完的钱、住大房子就是幸福；也有人觉得，身体健康、家人平安才最值得高兴。", "py": "Yǒude rén juéde yǒu huā bu wán de qián, zhù dà fángzi jiùshì xìngfú; yě yǒu rén juéde, shēntǐ jiànkāng, jiārén píng'ān cái zuì zhídé gāoxìng.", "vi": "Có người cho rằng có tiền tiêu không hết, ở nhà to là hạnh phúc; lại có người thấy cơ thể khỏe mạnh, gia đình bình an mới đáng quý nhất."},
                    {"zh": "当然，生活离不开一定的经济条件，不过钱并不是衡量幸福的唯一标准。", "py": "Dāngrán, shēnghuó lí bu kāi yīdìng de jīngjì tiáojiàn, búguò qián bìng búshì héngliáng xìngfú de wéiyī biāozhǔn.", "vi": "Đương nhiên cuộc sống không thể thiếu điều kiện kinh tế nhất định, nhưng tiền không phải thước đo duy nhất của hạnh phúc."},
                    {"zh": "只要学会知足、珍惜眼前拥有的一切，做自己喜欢的事，幸福其实一直就在我们身边。", "py": "Zhǐyào xuéhuì zhīzú, zhēnxī yǎnqián yōngyǒu de yīqiè, zuò zìjǐ xǐhuan de shì, xìngfú qíshí yīzhí jiù zài wǒmen shēnbiān.", "vi": "Chỉ cần biết đủ, trân trọng những gì mình đang có và làm điều mình yêu thích, hạnh phúc thật ra luôn ở ngay bên cạnh."}
                ],
                "summary_vi": "Hạnh phúc không có khuôn mẫu cố định — vật chất cần thiết nhưng sự bình an, biết đủ và làm điều mình thích mới tạo nên hạnh phúc thật sự.",
                "summary_zh": "幸福没有绝对的标准，金钱只是条件之一，知足、热爱生活与家人平安才是长久的快乐。"
            },
            {
                "id": "u10_p2",
                "title_zh": "课文五 · 把每天过得充实而温暖",
                "title_vi": "Bài đọc 2 · Sống trọn vẹn và ấm áp mỗi ngày",
                "grammar_tags": ["永远", "因此", "感谢"],
                "keywords": ["充实", "感谢", "陪伴", "快乐"],
                "sentences": [
                    {"zh": "有时候幸福并不是等发生了惊天动地的大事才会到来，它就藏在平凡的每一天里。", "py": "Yǒushíhou xìngfú bìng búshì děng fāshēng le jīngtiāndòngdì de dàshì cái huì dàolái, tā jiù cáng zài píngfán de měi yī tiān lǐ.", "vi": "Đôi khi hạnh phúc không đợi chuyện gì thật lớn lao xảy ra mới tới, nó ẩn ngay trong từng ngày bình dị."},
                    {"zh": "读完一本喜欢的书、学会了一句地道的汉语、跟朋友分享一块香甜的小饼干，都让人感到满足。", "py": "Dúwán yī běn xǐhuan de shū, xuéhuì le yī jù dìdào de Hànyǔ, gēn péngyou fēnxiǎng yī kuài xiāngtián de xiǎo bǐnggān, dōu ràng rén gǎndào mǎnzú.", "vi": "Đọc xong cuốn sách hay, học thêm được một câu tiếng Trung tự nhiên hay chia sẻ chiếc bánh ngọt với bạn bè đều khiến lòng thấy đủ đầy."},
                    {"zh": "带着一颗感谢的心面对生活，幸福就会永远陪伴着你。", "py": "Dài zhe yī kē gǎnxiè de xīn miànduì shēnghuó, xìngfú jiù huì yǒngyuǎn péibàn zhe nǐ.", "vi": "Mang theo một trái tim biết ơn đối diện cuộc sống, hạnh phúc sẽ luôn đồng hành cùng bạn."}
                ],
                "summary_vi": "Hạnh phúc đến từ những niềm vui nhỏ mỗi ngày và lòng biết ơn với hành trình mình đang đi.",
                "summary_zh": "学会在平凡的日常中感受满足与感恩，就能拥有永远陪伴自己的幸福。"
            }
        ]
    }
}

from hsk4_supplements import apply_supplements
apply_supplements(BOOK_UNIT_TEXTS)

