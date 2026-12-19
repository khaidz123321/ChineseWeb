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
                "title_zh": "课文一 · 不要经常换工作",
                "title_vi": "Bài khóa 1 · Đừng nhảy việc liên tục",
                "setting_zh": "小林劝刚工作不久、抱怨工资少的小李不要太着急赚钱。",
                "setting_vi": "Tiểu Lâm khuyên Tiểu Lý đừng quá sốt ruột kiếm tiền khi mới đi làm.",
                "grammar_tags": ["不要太……", "积累经验", "其实"],
                "turns": [
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "我今年已经换了三份工作了，现在的收入还是不高，真想再找一家高薪的公司。", "py": "Wǒ jīnnián yǐjīng huàn le sān fèn gōngzuò le, xiànzài de shōurù háishì bù gāo, zhēn xiǎng zài zhǎo yī jiā gāoxīn de gōngsī.", "vi": "Năm nay mình đổi tới 3 việc rồi mà thu nhập hiện giờ vẫn chưa cao, thật muốn tìm công ty khác lương cao hơn."},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "你不要太着急赚钱。刚到一个新公司，适应环境、学习本领比工资更重要。", "py": "Nǐ búyào tài zháojí zhuànqián. Gāng dào yī gè xīn gōngsī, shìyìng huánjìng, xuéxí běnlǐng bǐ gōngzī gèng zhòngyào.", "vi": "Cậu đừng quá vội kiếm tiền. Mới vào công ty mới, thích nghi môi trường và học kỹ năng quan trọng hơn tiền lương."},
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "可是我每天工作这么辛苦，当然希望工资高一点儿啊。", "py": "Kěshì wǒ měitiān gōngzuò zhème xīnkǔ, dāngrán xīwàng gōngzī gāo yīdiǎnr a.", "vi": "Nhưng ngày nào mình cũng làm vất vả thế, tất nhiên mong lương cao hơn chút chứ."},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "经常换工作不一定好。先在一个地方坚持两三年，等工作经验丰富了，收入自然会提高的。", "py": "Jīngcháng huàn gōngzuò bù yīdìng hǎo. Xiān zài yī gè dìfang jiānchí liǎng sān nián, děng gōngzuò jīngyàn fēngfù le, shōurù zìrán huì tígāo de.", "vi": "Thường xuyên đổi việc chưa chắc tốt. Cứ kiên trì ở một chỗ 2–3 năm, đợi kinh nghiệm dày dặn rồi thu nhập tự nhiên sẽ tăng."}
                ]
            },
            {
                "id": "u4_d2",
                "title_zh": "课文二 · 加班与时间安排",
                "title_vi": "Bài khóa 2 · Tăng ca và sắp xếp thời gian",
                "setting_zh": "王经理提醒小张学会合理安排工作与休息时间。",
                "setting_vi": "Giám đốc Vương nhắc Tiểu Trương biết sắp xếp thời gian làm việc hợp lý.",
                "grammar_tags": ["把", "提前", "安排"],
                "turns": [
                    {"speaker": "Giám đốc Vương", "speaker_zh": "王经理", "zh": "小张，都晚上八点了，你怎么还在公司加班？", "py": "Xiǎo Zhāng, dōu wǎnshang bā diǎn le, nǐ zěnme hái zài gōngsī jiābān?", "vi": "Tiểu Trương, 8 giờ tối rồi sao cậu vẫn còn ở công ty tăng ca thế?"},
                    {"speaker": "Tiểu Trương", "speaker_zh": "小张", "zh": "我今天任务有点多，想把明天的材料顺便提前准备好。", "py": "Wǒ jīntiān rènwu yǒudiǎn duō, xiǎng bǎ míngtiān de cáiliào shùnbiàn tíqián zhǔnbèi hǎo.", "vi": "Hôm nay việc của em hơi nhiều, em muốn tiện thể chuẩn bị trước tài liệu ngày mai luôn."},
                    {"speaker": "Giám đốc Vương", "speaker_zh": "王经理", "zh": "工作努力是好事，不过也要把时间安排好，注意休息，明天才有精神继续工作。", "py": "Gōngzuò nǔlì shì hǎoshì, búguò yě yào bǎ shíjiān ānpái hǎo, zhùyì xiūxi, míngtiān cái yǒu jīngshén jìxù gōngzuò.", "vi": "Chăm chỉ là tốt, nhưng cũng phải sắp xếp thời gian hợp lý và nghỉ ngơi, ngày mai mới có tinh thần làm tiếp."}
                ]
            }
        ],
        "passages": [
            {
                "id": "u4_p1",
                "title_zh": "课文四 · 经验是慢慢积累出来的",
                "title_vi": "Bài đọc 1 · Kinh nghiệm được tích lũy từng ngày",
                "grammar_tags": ["既然", "只要……就……", "积累"],
                "keywords": ["赚钱", "经验", "成功", "坚持"],
                "sentences": [
                    {"zh": "许多刚毕业的年轻人找工作时，最关心的问题往往是工资有多少。", "py": "Xǔduō gāng bìyè de niánqīngrén zhǎo gōngzuò shí, zuì guānxīn de wèntí wǎngwǎng shì gōngzī yǒu duōshao.", "vi": "Nhiều bạn trẻ mới tốt nghiệp khi tìm việc thường quan tâm nhất là lương bao nhiêu."},
                    {"zh": "其实，工作前两三年最重要的不是马上有很高的收入，而是积累宝贵的经验。", "py": "Qíshí, gōngzuò qián liǎng sān nián zuì zhòngyào de búshì mǎshàng yǒu hěn gāo de shōurù, érshì jīlěi bǎoguì de jīngyàn.", "vi": "Thật ra, 2–3 năm đầu đi làm điều quan trọng nhất không phải thu nhập cao ngay lập tức mà là tích lũy kinh nghiệm quý giá."},
                    {"zh": "在工作中遇到难题不要害怕，每一次解决问题的过程，都是你提高能力的好机会。", "py": "Zài gōngzuò zhōng yùdào nántí búyào hàipà, měi yī cì jiějué wèntí de guòchéng, dōu shì nǐ tígāo nénglì de hǎo jīhuì.", "vi": "Gặp vấn đề khó trong công việc đừng sợ, mỗi lần giải quyết xong đều là cơ hội tốt để bạn nâng cao năng lực."},
                    {"zh": "只要你脚踏实地做好眼前的每一件事，以后自然不用担心赚不到钱。", "py": "Zhǐyào nǐ jiǎotàshídì zuòhǎo yǎnqián de měi yī jiàn shì, yǐhòu zìrán búyòng dānxīn zhuàn bu dào qián.", "vi": "Chỉ cần bạn làm chắc chắn từng việc trước mắt, sau này tự nhiên không lo không kiếm được tiền."}
                ],
                "summary_vi": "Đừng quá nôn nóng thu nhập ở vạch xuất phát — kinh nghiệm và năng lực thật sự mới là nền tảng vững nhất.",
                "summary_zh": "职业初期不要太着急赚钱，把每一次挑战变成成长的机会，未来自然收获更多。"
            },
            {
                "id": "u4_p2",
                "title_zh": "课文五 · 工作态度决定成长速度",
                "title_vi": "Bài đọc 2 · Thái độ làm việc quyết định tốc độ trưởng thành",
                "grammar_tags": ["尽管", "往往", "态度"],
                "keywords": ["职业", "认真", "方法", "收获"],
                "sentences": [
                    {"zh": "同样在一家公司工作，有的人进步很快，有的人却几年都没有变化。", "py": "Tóngyàng zài yī jiā gōngsī gōngzuò, yǒude rén jìnbù hěn kuài, yǒude rén què jǐ nián dōu méiyǒu biànhuà.", "vi": "Cùng làm một công ty, có người tiến bộ rất nhanh, có người mấy năm vẫn chẳng thay đổi."},
                    {"zh": "这往往跟每个人对待工作的态度有很大关系。", "py": "Zhè wǎngwǎng gēn měi gè rén duìdài gōngzuò de tàidù yǒu hěn dà guānxì.", "vi": "Điều này thường liên quan rất lớn đến thái độ làm việc của mỗi người."},
                    {"zh": "用心总结经验的人，能从平时的小事里找到更好的方法，工作起来也越来越轻松。", "py": "Yòngxīn zǒngjié jīngyàn de rén, néng cóng píngshí de xiǎoshì lǐ zhǎodào gèng hǎo de fāngfǎ, gōngzuò qǐlái yě yuèláiyuè qīngsōng.", "vi": "Người chịu khó đúc kết kinh nghiệm sẽ tìm ra cách làm hay hơn từ những việc nhỏ hằng ngày."}
                ],
                "summary_vi": "Chủ động tổng kết kinh nghiệm từ những việc nhỏ giúp công việc ngày càng hiệu quả và nhàn hơn.",
                "summary_zh": "认真对待每一件小事并及时总结方法，是职场快速成长的秘诀。"
            }
        ]
    },
    5: {
        "dialogues": [
            {
                "id": "u5_d1",
                "title_zh": "课文一 · 买打折沙发的学问",
                "title_vi": "Bài khóa 1 · Chọn mua sofa giảm giá",
                "setting_zh": "王静在家具店选沙发，售货员向她推荐打折款。",
                "setting_vi": "Vương Tĩnh đi chọn mua sofa ở cửa hàng nội thất.",
                "grammar_tags": ["打折", "质量", "只买对的"],
                "turns": [
                    {"speaker": "Nhân viên", "speaker_zh": "售货员", "zh": "您好！这几款沙发是今年最流行的样式，今天刚好在打折，比平时便宜一千块呢。", "py": "Nínhǎo! Zhè jǐ kuǎn shāfā shì jīnnián zuì liúxíng de yàngshì, jīntiān gānghǎo zài dǎzhé, bǐ píngshí piányi yīqiān kuài ne.", "vi": "Chào chị! Mấy mẫu sofa này đang thịnh hành nhất năm nay, hôm nay đúng dịp giảm giá, rẻ hơn ngày thường 1.000 tệ đấy ạ."},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "价格倒是挺合适，就是不知道打折以后质量怎么样？", "py": "Jiàgé dàoshì tǐng héshì, jiùshì bù zhīdào dǎzhé yǐhòu zhìliàng zěnmeyàng?", "vi": "Giá thì khá hợp lý, chỉ là không biết sau khi giảm giá chất lượng thế nào?"},
                    {"speaker": "Nhân viên", "speaker_zh": "售货员", "zh": "您完全可以放心，我们只打价格的折，质量肯定不打折！", "py": "Nín wánquán kěyǐ fàngxīn, wǒmen zhǐ dǎ jiàgé de zhé, zhìliàng kěndìng bù dǎzhé!", "vi": "Chị cứ yên tâm tuyệt đối, bên em chỉ giảm giá chứ chất lượng chắc chắn không giảm!"},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "好，不过我还得看看颜色是不是适合我家客厅。", "py": "Hǎo, búguò wǒ hái děi kànkan yánsè shìbushì shìhé wǒ jiā kètīng.", "vi": "Vâng, nhưng em còn phải xem màu sắc có hợp phòng khách nhà mình không đã."}
                ]
            },
            {
                "id": "u5_d2",
                "title_zh": "课文三 · 不要因为便宜而浪费",
                "title_vi": "Bài khóa 3 · Đừng mua chỉ vì thấy rẻ",
                "setting_zh": "两个朋友逛商场讨论要不要买一件打五折的衣服。",
                "setting_vi": "Hai người bạn bàn xem có nên mua chiếc áo giảm giá 50% không.",
                "grammar_tags": ["虽然……但是……", "浪费", "实际需要"],
                "turns": [
                    {"speaker": "Bạn A", "speaker_zh": "朋友甲", "zh": "你看这件衣服现在打五折，真的太划算了，快买一件吧！", "py": "Nǐ kàn zhè jiàn yīfu xiànzài dǎ wǔ zhé, zhēnde tài huásuàn le, kuài mǎi yī jiàn ba!", "vi": "Cậu xem áo này đang giảm 50% kìa, hời quá trời, mua ngay một chiếc đi!"},
                    {"speaker": "Bạn B", "speaker_zh": "朋友乙", "zh": "虽然它比平时便宜了一半，但是我衣柜里衣服已经够穿了，再买也是浪费钱。", "py": "Suīrán tā bǐ píngshí piányi le yībàn, dànshì wǒ yīguì lǐ yīfu yǐjīng gòu chuān le, zài mǎi yě shì làngfèi qián.", "vi": "Tuy rẻ hơn ngày thường một nửa, nhưng tủ mình đủ áo mặc rồi, mua nữa cũng lãng phí tiền thôi."}
                ]
            }
        ],
        "passages": [
            {
                "id": "u5_p1",
                "title_zh": "课文四 · 只买对的，不买贵的",
                "title_vi": "Bài đọc 1 · Chỉ mua cái đúng, không mua cái đắt",
                "grammar_tags": ["并", "考虑", "只买对的"],
                "keywords": ["打折", "需要", "质量", "合适"],
                "sentences": [
                    {"zh": "现在商场和网上经常有各种打折活动，很多东西看着非常便宜。", "py": "Xiànzài shāngchǎng hé wǎngshàng jīngcháng yǒu gèzhǒng dǎzhé huódòng, hěn duō dōngxi kànzhe fēicháng piányi.", "vi": "Hiện nay trung tâm thương mại và trên mạng thường có nhiều đợt giảm giá, nhiều món nhìn rất rẻ."},
                    {"zh": "但是，买东西的时候如果只看价格便宜，买回家以后却一次也不用，其实反而是最大的浪费。", "py": "Dànshì, mǎi dōngxi de shíhou rúguǒ zhǐ kàn jiàgé piányi, mǎi huíjiā yǐhòu què yī cì yě bú yòng, qíshí fǎn'ér shì zuì dà de làngfèi.", "vi": "Nhưng lúc mua đồ nếu chỉ nhìn giá rẻ, mua về rồi chẳng dùng lần nào thì thật ra lại là sự lãng phí lớn nhất."},
                    {"zh": "另一方面，东西也并不是越贵就越好，贵重的不一定真的适合自己的生活需要。", "py": "Lìng yī fāngmiàn, dōngxi yě bìng búshì yuè guì jiù yuè hǎo, guìzhòng de bù yīdìng zhēnde shìhé zìjǐ de shēnghuó xūyào.", "vi": "Mặt khác, đồ cũng không phải cứ càng đắt càng tốt, món đắt tiền chưa chắc hợp với nhu cầu sống của mình."},
                    {"zh": "聪明的消费者在花钱前都会先冷静考虑质量与实际用途，做到“只买对的，不买贵的”。", "py": "Cōngmíng de xiāofèizhě zài huāqián qián dōu huì xiān lěngjìng kǎolǜ zhìliàng yǔ shíjì yòngtú, zuòdào “zhǐ mǎi duì de, bù mǎi guì de”.", "vi": "Người tiêu dùng thông minh trước khi tiêu tiền sẽ cân nhắc bình tĩnh chất lượng và công dụng thực tế: “chỉ mua cái đúng, không mua cái đắt”."}
                ],
                "summary_vi": "Tiêu dùng thông minh không chạy theo hàng giảm giá cũng chẳng sính đồ đắt, mà chọn đúng thứ mình cần.",
                "summary_zh": "理性消费的核心是根据实际需要与质量来做决定，不盲目贪便宜也不攀比高价。"
            },
            {
                "id": "u5_p2",
                "title_zh": "课文五 · 网上购物的优点与提醒",
                "title_vi": "Bài đọc 2 · Ưu điểm và lưu ý khi mua hàng online",
                "grammar_tags": ["不仅……而且……", "仔细"],
                "keywords": ["网上", "选择", "比较", "符合"],
                "sentences": [
                    {"zh": "如今越来越多人喜欢在网上买书、买日用品甚至买水果。", "py": "Rújīn yuèláiyuè duō rén xǐhuan zài wǎngshàng mǎi shū, mǎi rìyòngpǐn shènzhì mǎi shuǐguǒ.", "vi": "Ngày nay càng nhiều người thích mua sách, đồ dùng hằng ngày thậm chí cả hoa quả trên mạng."},
                    {"zh": "网上购物不仅选择多、不用出门排队，而且能很快比较不同商店的价格和顾客评价。", "py": "Wǎngshàng gòuwù bùjǐn xuǎnzé duō, búyòng chūmén páiduì, érqiě néng hěn kuài bǐjiào bùtóng shāngdiàn de jiàgé hé gùkè píngjià.", "vi": "Mua sắm online không chỉ nhiều lựa chọn, khỏi phải ra ngoài xếp hàng mà còn dễ so sánh giá cả và đánh giá của khách hàng."},
                    {"zh": "不过下单前还是要仔细看看尺寸、颜色和说明，这样收到的东西才更符合期待。", "py": "Búguò xiàdān qián háishì yào zǐxì kànkan chǐcùn, yánsè hé shuōmíng, zhèyàng shōudào de dōngxi cái gèng fúhé qīdài.", "vi": "Tuy vậy trước khi đặt đơn vẫn nên xem kỹ kích cỡ, màu sắc và mô tả để đồ nhận được đúng như mong đợi."}
                ],
                "summary_vi": "Mua sắm trực tuyến tiện lợi và dễ so sánh, nhưng vẫn cần đọc kỹ thông số và đánh giá trước khi chốt đơn.",
                "summary_zh": "网购省时方便，下单前仔细核对规格和评价，才能买到真正满意的商品。"
            }
        ]
    },
    6: {
        "dialogues": [
            {
                "id": "u6_d1",
                "title_zh": "课文一 · 去超市忘了买果汁",
                "title_vi": "Bài khóa 1 · Đi siêu thị quên mua nước ép",
                "setting_zh": "张远昨晚打不通李进的电话，今天问起原因。",
                "setting_vi": "Trương Viễn tối qua gọi cho Lý Tiến không được, hôm nay hỏi thăm lý do.",
                "grammar_tags": ["竟然", "一分钱一分货", "售货员"],
                "turns": [
                    {"speaker": "Trương Viễn", "speaker_zh": "张远", "zh": "昨晚我给你打了三次电话，怎么一直没人接？", "py": "Zuówǎn wǒ gěi nǐ dǎ le sān cì diànhuà, zěnme yīzhí méi rén jiē?", "vi": "Tối qua mình gọi cho cậu 3 cuộc mà sao không thấy ai nghe máy thế?"},
                    {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "真不好意思！我陪妻子去超市买葡萄和果汁，把手机忘在家里了。", "py": "Zhēn bù hǎoyìsi! Wǒ péi qīzi qù chāoshì mǎi pútao hé guǒzhī, bǎ shǒujī wàng zài jiā lǐ le.", "vi": "Ngại quá! Tối qua mình đi siêu thị cùng vợ mua nho với nước ép, để quên điện thoại ở nhà mất."},
                    {"speaker": "Trương Viễn", "speaker_zh": "张远", "zh": "买到满意的东西了吗？", "py": "Mǎidào mǎnyì de dōngxi le ma?", "vi": "Hai vợ chồng mua được đồ ưng ý chưa?"},
                    {"speaker": "Lý Tiến", "speaker_zh": "李进", "zh": "售货员特别热情，妻子高高兴兴地买了一条裤子和两双袜子，回到家才发现竟然把果汁忘了！", "py": "Shòuhuòyuán tèbié rèqíng, qīzi gāogāoxìngxìng de mǎi le yī tiáo kùzi hé liǎng shuāng wàzi, huídào jiā cái fāxiàn jìngrán bǎ guǒzhī wàng le!", "vi": "Nhân viên bán hàng nhiệt tình quá, vợ mình vui vẻ mua một cái quần và hai đôi tất, về tới nhà mới phát hiện thế mà lại quên mua nước ép!"}
                ]
            },
            {
                "id": "u6_d2",
                "title_zh": "课文三 · 保证质量与免费修理",
                "title_vi": "Bài khóa 3 · Đảm bảo chất lượng và bảo hành",
                "setting_zh": "顾客向商店咨询手机售后服务。",
                "setting_vi": "Khách hàng hỏi nhân viên cửa hàng về chất lượng và bảo hành điện thoại.",
                "grammar_tags": ["虽然……但是……", "确实", "值得"],
                "turns": [
                    {"speaker": "Khách hàng", "speaker_zh": "顾客", "zh": "这款手机的价格好像比另一家店稍微贵一点儿？", "py": "Zhè kuǎn shǒujī de jiàgé hǎoxiàng bǐ lìng yī jiā diàn shāowēi guì yīdiǎnr?", "vi": "Mẫu điện thoại này hình như giá đắt hơn tiệm bên kia một chút nhỉ?"},
                    {"speaker": "Nhân viên", "speaker_zh": "售货员", "zh": "价格虽然高一点，但是质量确实有保证，而且一年内出现任何问题都可以免费修理。", "py": "Jiàgé suīrán gāo yīdiǎn, dànshì zhìliàng quèshí yǒu bǎozhèng, érqiě yī nián nèi chūxiàn rènhé wèntí dōu kěyǐ miǎnfèi xiūlǐ.", "vi": "Giá tuy nhỉnh hơn chút nhưng chất lượng thật sự đảm bảo, lại còn được sửa miễn phí trong vòng một năm nếu gặp bất kỳ lỗi nào."},
                    {"speaker": "Khách hàng", "speaker_zh": "顾客", "zh": "一分钱一分货，售后服务这么好确实值得买。", "py": "Yī fēn qián yī fēn huò, shòuhòu fúwù zhème hǎo quèshí zhídé mǎi.", "vi": "Tiền nào của nấy thật, dịch vụ hậu mãi tốt thế này đúng là rất đáng mua."}
                ]
            }
        ],
        "passages": [
            {
                "id": "u6_p1",
                "title_zh": "课文四 · 一分钱一分货与换季打折",
                "title_vi": "Bài đọc 1 · Tiền nào của nấy và mẹo săn đồ giao mùa",
                "grammar_tags": ["确实", "值得", "不过"],
                "keywords": ["一分钱一分货", "材料", "免费", "修理"],
                "sentences": [
                    {"zh": "中国有句俗话说“一分钱一分货”，意思是东西的价格往往和它的质量成正比。", "py": "Zhōngguó yǒu jù súhuà shuō “yī fēn qián yī fēn huò”, yìsi shì dōngxi de jiàgé wǎngwǎng hé tā de zhìliàng chéng zhèngbǐ.", "vi": "Trung Quốc có câu tục ngữ “tiền nào của nấy”, nghĩa là giá cả thường tỷ lệ thuận với chất lượng món đồ."},
                    {"zh": "如果买一件衣服材料很差，穿两次就坏了，看起来便宜，其实用不了多久。", "py": "Rúguǒ mǎi yī jiàn yīfu cáiliào hěn chà, chuān liǎng cì jiù huài le, kàn qǐlái piányi, qíshí yòng bu liǎo duōjiǔ.", "vi": "Nếu mua chiếc áo chất liệu kém, mặc hai lần đã hỏng thì trông có vẻ rẻ nhưng chẳng dùng được bao lâu."},
                    {"zh": "相反，正规商店的产品虽然贵些，但不仅用得久，还提供贴心的保修服务，让人很放心。", "py": "Xiāngfǎn, zhèngguī shāngdiàn de chǎnpǐn suīrán guì xiē, dàn bùjǐn yòng de jiǔ, hái tígōng tiēxīn de bǎoxiū fúwù, ràng rén hěn fàngxīn.", "vi": "Ngược lại, sản phẩm ở cửa hàng uy tín tuy đắt hơn chút nhưng dùng bền lâu và có dịch vụ bảo hành chu đáo."},
                    {"zh": "不过，在季节变化或者商场举行节日活动时，你也能用很低的价格买到又好看又耐用的好货。", "py": "Búguò, zài jìjié biànhuà huòzhě shāngchǎng jǔxíng jiérì huódòng shí, nǐ yě néng yòng hěn dī de jiàgé mǎidào yòu hǎokàn yòu nàiyòng de hǎo huò.", "vi": "Tuy nhiên, vào dịp giao mùa hoặc lễ hội khuyến mãi, bạn vẫn có thể mua được hàng vừa đẹp vừa bền với giá rất mềm."}
                ],
                "summary_vi": "Chất lượng đi đôi với giá tiền, nhưng nếu biết canh dịp chuyển mùa hay ưu đãi, bạn vẫn mua được đồ tốt giá hời.",
                "summary_zh": "好货往往用料实在、服务有保证；遇到换季促销时也是购买高质量商品的好时机。"
            },
            {
                "id": "u6_p2",
                "title_zh": "课文五 · 好服务留下好口碑",
                "title_vi": "Bài đọc 2 · Dịch vụ tốt giữ chân khách hàng",
                "grammar_tags": ["不仅……而且……", "支持"],
                "keywords": ["顾客", "服务", "信任", "活动"],
                "sentences": [
                    {"zh": "一家商店要想让顾客长期支持，光靠搞一次两次降价活动是不够的。", "py": "Yī jiā shāngdiàn yào xiǎng ràng gùkè chángqī zhīchí, guāng kào gǎo yī cì liǎng cì jiàngjià huódòng shì búgòu de.", "vi": "Một cửa hàng muốn khách hàng ủng hộ lâu dài thì chỉ dựa vào vài đợt giảm giá là chưa đủ."},
                    {"zh": "真诚热情的服务、对产品问题的及时解决，往往比广告更容易赢得顾客的心。", "py": "Zhēnchéng rèqíng de fúwù, duì chǎnpǐn wèntí de jíshí jiějué, wǎngwǎng bǐ guǎnggào gèng róngyì yíngdé gùkè de xīn.", "vi": "Dịch vụ chân thành nhiệt tình và xử lý kịp thời vấn đề sản phẩm thường dễ chiếm cảm tình của khách hơn quảng cáo."},
                    {"zh": "只要让顾客觉得钱花得值得，他们自然会介绍身边的朋友一起来。", "py": "Zhǐyào ràng gùkè juéde qián huā de zhídé, tāmen zìrán huì jièshào shēnbiān de péngyou yīqǐ lái.", "vi": "Chỉ cần khách thấy đồng tiền bỏ ra xứng đáng, họ tự nhiên sẽ giới thiệu thêm bạn bè đến cùng."}
                ],
                "summary_vi": "Sự tận tâm và bảo đảm chất lượng thật sự tạo nên uy tín bền vững hơn mọi lời quảng cáo.",
                "summary_zh": "真诚的服务与值得信赖的质量，才是一家好店留住回头客的根本。"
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

