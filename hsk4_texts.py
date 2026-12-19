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
                "title_zh": "课文一 · 小林和小李聊换工作的事情",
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
                "title_zh": "课文一 · 小李和小林聊天气和身体情况",
                "title_vi": "Bài khóa 1 · Tiểu Lý và Tiểu Lâm nói chuyện thời tiết và sức khỏe",
                "setting_zh": "小李和小林聊天气和身体情况。",
                "setting_vi": "Tiểu Lâm bị chảy máu cam do khí hậu phương Bắc khô, Tiểu Lý bị cảm nhẹ.",
                "grammar_tags": ["估计", "适应", "注意"],
                "turns": [
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "你的鼻子怎么流血了？快用纸擦擦。", "py": "Nǐ de bízi zěnme liúxiě le? Kuài yòng zhǐ cāca.", "vi": "Sao mũi cậu chảy máu thế? Mau lấy giấy lau đi."},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "我还不习惯北方的气候，估计是天气太干。今天天气不是很冷，你怎么穿这么多？", "py": "Wǒ hái bù xíguàn běifāng de qìhòu, gūjì shì tiānqì tài gān. Jīntiān tiānqì bú shì hěn lěng, nǐ zěnme chuān zhème duō?", "vi": "Mình vẫn chưa quen khí hậu phương Bắc, đoán là do trời khô quá. Hôm nay trời đâu lạnh lắm, sao cậu mặc nhiều thế?"},
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "就是因为昨天穿得太少，我都感冒了。最近感冒的人特别多。", "py": "Jiùshì yīnwèi zuótiān chuān de tài shǎo, wǒ dōu gǎnmào le. Zuìjìn gǎnmào de rén tèbié duō.", "vi": "Cũng tại hôm qua mặc ít quá nên mình bị cảm rồi. Dạo này người bị cảm đông lắm."},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "你去看医生了吗？", "py": "Nǐ qù kàn yīshēng le ma?", "vi": "Cậu đi khám bác sĩ chưa?"},
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "没有，我只是咳嗽，有点儿头疼，不严重，多喝点儿水就好了。", "py": "Méiyǒu, wǒ zhǐshì késou, yǒudiǎnr tóuténg, bù yánzhòng, duō hē diǎnr shuǐ jiù hǎo le.", "vi": "Chưa, mình chỉ ho với hơi đau đầu chút, không nặng đâu, uống thêm nước là khỏi."},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "春天天气时冷时热，特别容易感冒。这时候一定要多注意保暖，另外，最好经常打开窗户换换空气。", "py": "Chūntiān tiānqì shí lěng shí rè, tèbié róngyì gǎnmào. Zhè shíhou yīdìng yào duō zhùyì bǎonuǎn, lìngwài, zuìhǎo jīngcháng dǎkāi chuānghu huànhuan kōngqì.", "vi": "Mùa xuân thời tiết lúc lạnh lúc nóng rất dễ cảm. Lúc này nhất định phải chú ý giữ ấm, ngoài ra tốt nhất thường xuyên mở cửa sổ thay đổi không khí."}
                ]
            },
            {
                "id": "u7_d2",
                "title_zh": "课文三 · 小李和小林聊电脑对身体的影响",
                "title_vi": "Bài khóa 3 · Tiểu Lý và Tiểu Lâm nói về ảnh hưởng của máy tính với sức khỏe",
                "setting_zh": "小李和小林聊电脑对身体的影响。",
                "setting_vi": "Hai đồng nghiệp bàn cách nghỉ ngơi cho mắt và vận động khi ngồi văn phòng lâu.",
                "grammar_tags": ["不仅……而且……", "超过", "散步"],
                "turns": [
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "我最近眼睛总是跳，大夫说是因为我长时间看电脑，眼睛太累。", "py": "Wǒ zuìjìn yǎnjing zǒngshì tiào, dàifu shuō shì yīnwèi wǒ cháng shíjiān kàn diànnǎo, yǎnjing tài lèi.", "vi": "Dạo này mắt mình cứ giật hoài, bác sĩ bảo do nhìn máy tính lâu quá nên mắt mỏi."},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "长时间坐在电脑前面工作，眼睛很容易累。最好是每过一小时就休息休息，然后再开始工作。", "py": "Cháng shíjiān zuò zài diànnǎo qiánmiàn gōngzuò, yǎnjing hěn róngyì lèi. Zuìhǎo shì měi guò yī xiǎoshí jiù xiūxi xiūxi, ránhòu zài kāishǐ gōngzuò.", "vi": "Ngồi làm việc trước máy tính lâu mắt rất dễ mỏi. Tốt nhất cứ mỗi tiếng nghỉ một lát rồi hãy làm tiếp."},
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "医生也这么说，他还告诉我要多向远处看看，尤其是多看看绿色的植物。", "py": "Yīshēng yě zhème shuō, tā hái gàosu wǒ yào duō xiàng yuǎnchù kànkan, yóuqí shì duō kànkan lǜsè de zhíwù.", "vi": "Bác sĩ cũng nói thế, còn dặn mình nhìn ra xa nhiều hơn, đặc biệt là cây xanh."},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "长时间对着电脑不仅对眼睛不好，身体也会不舒服。研究发现，如果人一天静坐超过6小时，就会影响身体健康。", "py": "Cháng shíjiān duìzhe diànnǎo bùjǐn duì yǎnjing bù hǎo, shēntǐ yě huì bù shūfu. Yánjiū fāxiàn, rúguǒ rén yī tiān jìngzuò chāoguò liù xiǎoshí, jiù huì yǐngxiǎng shēntǐ jiànkāng.", "vi": "Ngồi trước máy tính lâu không chỉ hại mắt mà cơ thể cũng khó chịu. Nghiên cứu thấy mỗi ngày ngồi yên quá 6 tiếng sẽ ảnh hưởng sức khỏe."},
                    {"speaker": "Tiểu Lý", "speaker_zh": "小李", "zh": "是啊！像咱们这些久坐办公室的人要注意，有时间应该多站起来活动活动。", "py": "Shì a! Xiàng zánmen zhèxiē jiǔzuò bàngōngshì de rén yào zhùyì, yǒu shíjiān yīnggāi duō zhàn qǐlái huódòng huódòng.", "vi": "Đúng vậy! Dân văn phòng ngồi lâu như tụi mình phải chú ý, rảnh nên đứng dậy vận động."},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "好，咱们午饭后就去附近的公园散散步吧。", "py": "Hǎo, zánmen wǔfàn hòu jiù qù fùjìn de gōngyuán sànsanbù ba.", "vi": "Ừ, ăn trưa xong tụi mình ra công viên gần đây đi dạo nhé."}
                ]
            }
        ],
        "passages": [
            {
                "id": "u7_p1",
                "title_zh": "课文四 · 什么是真正的健康",
                "title_vi": "Bài khóa 4 · Thế nào là sức khỏe thật sự",
                "grammar_tags": ["只有……才……", "不管……也……", "精神"],
                "keywords": ["健康", "精神", "数字", "锻炼"],
                "sentences": [
                    {"zh": "每个人都希望自己健康，那么什么才是健康呢？", "py": "Měi gè rén dōu xīwàng zìjǐ jiànkāng, nàme shénme cái shì jiànkāng ne?", "vi": "Ai cũng mong mình khỏe mạnh, vậy thế nào mới là khỏe mạnh?"},
                    {"zh": "过去，人们认为健康就是指身体不生病。但是，现在人们认识到，健康还指精神上的健康。只有身体和精神都健康，才算是真正的健康。", "py": "Guòqù, rénmen rènwéi jiànkāng jiùshì zhǐ shēntǐ bù shēngbìng. Dànshì, xiànzài rénmen rènshi dào, jiànkāng hái zhǐ jīngshén shàng de jiànkāng. Zhǐyǒu shēntǐ hé jīngshén dōu jiànkāng, cái suànshì zhēnzhèng de jiànkāng.", "vi": "Trước đây người ta cho rằng khỏe mạnh là cơ thể không bệnh. Nhưng nay nhận ra còn gồm cả tinh thần; chỉ khi cả hai đều khỏe mới là khỏe mạnh thật sự."},
                    {"zh": "有一位教授用数字来说明健康有多么重要：要是健康是1，其他都是1后面的0；如果没有1，不管有多少0也没用。", "py": "Yǒu yī wèi jiàoshòu yòng shùzì lái shuōmíng jiànkāng yǒu duōme zhòngyào: yàoshi jiànkāng shì yī, qítā dōu shì yī hòumiàn de líng; rúguǒ méiyǒu yī, bùguǎn yǒu duōshao líng yě méiyòng.", "vi": "Có vị giáo sư dùng con số để ví: nếu sức khỏe là số 1, các thứ khác là số 0 phía sau; không có số 1 thì bao nhiêu số 0 cũng vô ích."},
                    {"zh": "所以我们平时一定要注意锻炼，别等健康出问题了才后悔。", "py": "Suǒyǐ wǒmen píngshí yīdìng yào zhùyì duànliàn, bié děng jiànkāng chū wèntí le cái hòuhuǐ.", "vi": "Vì vậy bình thường nhất định phải chú ý rèn luyện, đừng đợi sức khỏe gặp vấn đề mới hối hận."}
                ],
                "summary_vi": "Sức khỏe thật sự gồm cả thể chất lẫn tinh thần; ví von sức khỏe là số 1 trước mọi số 0 khác.",
                "summary_zh": "真正的健康包括身体和精神两方面，健康是1，其余都是0，平时须注意锻炼。"
            },
            {
                "id": "u7_p2",
                "title_zh": "课文五 · 最好的医生是自己",
                "title_vi": "Bài khóa 5 · Bác sĩ tốt nhất là chính mình",
                "grammar_tags": ["既……又……", "散步", "交流"],
                "keywords": ["医生", "散步", "减肥", "感情"],
                "sentences": [
                    {"zh": "我听一位医生说过一句话：“最好的医生是自己，最好的药是时间，最好的运动是散步。”前两条我理解得不深，最后一条我完全同意。", "py": "Wǒ tīng yī wèi yīshēng shuōguò yī jù huà: “Zuì hǎo de yīshēng shì zìjǐ, zuì hǎo de yào shì shíjiān, zuì hǎo de yùndòng shì sànbù.” Qián liǎng tiáo wǒ lǐjiě de bù shēn, zuìhòu yī tiáo wǒ wánquán tóngyì.", "vi": "Tôi từng nghe một bác sĩ nói: “Bác sĩ tốt nhất là chính mình, thuốc tốt nhất là thời gian, vận động tốt nhất là đi bộ.” Hai câu đầu tôi chưa hiểu sâu, câu cuối thì đồng ý hoàn toàn."},
                    {"zh": "散步是生活中最简单的锻炼方法，既可以活动身体，又可以减肥，而且不会像跑步那样辛苦。", "py": "Sànbù shì shēnghuó zhōng zuì jiǎndān de duànliàn fāngfǎ, jì kěyǐ huódòng shēntǐ, yòu kěyǐ jiǎnféi, érqiě búhuì xiàng pǎobù nàyàng xīnkǔ.", "vi": "Đi bộ là cách rèn luyện đơn giản nhất, vừa vận động cơ thể vừa giảm cân lại không mệt như chạy."},
                    {"zh": "晚饭后，一家人一起出去散散步，是一件很幸福的事情。", "py": "Wǎnfàn hòu, yī jiā rén yīqǐ chūqù sànsanbù, shì yī jiàn hěn xìngfú de shìqing.", "vi": "Sau bữa tối cả nhà cùng ra ngoài đi dạo là điều rất hạnh phúc."},
                    {"zh": "肚子吃饱了需要活动，家人忙了一天需要交流，夫妻说说一天的工作能加深感情，听孩子谈谈学校里有意思的事，一天的烦恼就都跑掉了。", "py": "Dùzi chībǎo le xūyào huódòng, jiārén máng le yī tiān xūyào jiāoliú, fūqī shuōshuo yī tiān de gōngzuò néng jiāshēn gǎnqíng, tīng háizi tántan xuéxiào lǐ yǒu yìsi de shì, yī tiān de fánnǎo jiù dōu pǎodiào le.", "vi": "Ăn no cần vận động, cả nhà bận cả ngày cần trò chuyện: vợ chồng kể chuyện làm việc để gắn bó hơn, nghe con kể chuyện ở trường, bao phiền muộn tan biến hết."}
                ],
                "summary_vi": "Đi bộ sau bữa tối vừa dễ tập, giúp tiêu hóa giảm cân, vừa gắn kết tình cảm gia đình.",
                "summary_zh": "散步是最简单的锻炼方式，晚饭后一家人一起散步能活动身体、加深感情、消除烦恼。"
            }
        ]
    },
    8: {
        "dialogues": [
            {
                "id": "u8_d1",
                "title_zh": "课文一 · 李老师和高老师聊关于巧克力的事情",
                "title_vi": "Bài khóa 1 · Cô Lý và thầy Cao nói chuyện về sô-cô-la",
                "setting_zh": "李老师和高老师聊关于巧克力的事情。",
                "setting_vi": "Thầy Cao mời cô Lý ăn sô-cô-la con gái mang từ nước ngoài về.",
                "grammar_tags": ["使", "愉快", "亲戚"],
                "turns": [
                    {"speaker": "Cô Lý", "speaker_zh": "李老师", "zh": "这种巧克力味道不错，你在哪儿买的？", "py": "Zhè zhǒng qiǎokèlì wèidào búcuò, nǐ zài nǎr mǎi de?", "vi": "Loại sô-cô-la này vị ngon đấy, thầy mua ở đâu vậy?"},
                    {"speaker": "Thầy Cao", "speaker_zh": "高老师", "zh": "不是我买的，是我女儿给我从国外带回来的礼物。", "py": "Búshì wǒ mǎi de, shì wǒ nǚ'ér gěi wǒ cóng guówài dài huílái de lǐwù.", "vi": "Không phải tôi mua đâu, là quà con gái tôi mang từ nước ngoài về cho đấy."},
                    {"speaker": "Cô Lý", "speaker_zh": "李老师", "zh": "很多人出国后常常会买外国的巧克力，回来送给亲戚朋友。", "py": "Hěn duō rén chūguó hòu chángcháng huì mǎi wàiguó de qiǎokèlì, huílái sònggěi qīnqì péngyou.", "vi": "Nhiều người ra nước ngoài hay mua sô-cô-la ngoại về tặng người thân bạn bè."},
                    {"speaker": "Thầy Cao", "speaker_zh": "高老师", "zh": "是啊，因为很多人都爱吃巧克力。尤其是女性。", "py": "Shì a, yīnwèi hěn duō rén dōu ài chī qiǎokèlì. Yóuqí shì nǚxìng.", "vi": "Đúng vậy, vì nhiều người thích ăn sô-cô-la, đặc biệt là phụ nữ."},
                    {"speaker": "Cô Lý", "speaker_zh": "李老师", "zh": "这是为什么呢？", "py": "Zhè shì wèishénme ne?", "vi": "Vì sao thế ạ?"},
                    {"speaker": "Thầy Cao", "speaker_zh": "高老师", "zh": "巧克力大多是甜的，而很多女性都喜欢吃甜的。而且，听说伤心难过的时候，吃块巧克力，还能使人的心情变得愉快。", "py": "Qiǎokèlì dàduō shì tián de, ér hěn duō nǚxìng dōu xǐhuan chī tián de. Érqiě, tīngshuō shāngxīn nánguò de shíhou, chī kuài qiǎokèlì, hái néng shǐ rén de xīnqíng biànde yúkuài.", "vi": "Sô-cô-la phần lớn có vị ngọt, nhiều phụ nữ thích đồ ngọt. Lại nghe nói lúc buồn ăn một miếng còn giúp tâm trạng vui vẻ hơn."}
                ]
            },
            {
                "id": "u8_d2",
                "title_zh": "课文三 · 马克和司机聊关于堵车的事情",
                "title_vi": "Bài khóa 3 · Marco và tài xế nói chuyện về chuyện tắc đường",
                "setting_zh": "马克坐出租车去大使馆，路上遇到堵车。",
                "setting_vi": "Marco thắc mắc sao tài xế vẫn giữ được tâm trạng tốt dù gặp tắc đường.",
                "grammar_tags": ["可不是", "甚至", "耐心"],
                "turns": [
                    {"speaker": "Marco", "speaker_zh": "马克", "zh": "师傅，我去大使馆，你是不是走错了？", "py": "Shīfu, wǒ qù dàshǐguǎn, nǐ shìbushì zǒucuò le?", "vi": "Bác tài ơi, tôi đi đại sứ quán, bác có đi nhầm đường không ạ?"},
                    {"speaker": "Tài xế", "speaker_zh": "师傅", "zh": "现在是上班时间，前面有点儿堵车，我们走另外一条路，距离差不多。", "py": "Xiànzài shì shàngbān shíjiān, qiánmiàn yǒudiǎnr dǔchē, wǒmen zǒu lìngwài yī tiáo lù, jùlí chàbuduō.", "vi": "Giờ đang giờ đi làm, phía trước hơi tắc đường nên mình đi đường khác, khoảng cách gần như nhau."},
                    {"speaker": "Marco", "speaker_zh": "马克", "zh": "那就好，堵车浪费时间，遇到堵车，心情也“堵”。", "py": "Nà jiù hǎo, dǔchē làngfèi shíjiān, yùdào dǔchē, xīnqíng yě “dǔ”.", "vi": "Thế thì tốt, tắc đường tốn thời gian, gặp tắc đường tâm trạng cũng “tắc” theo."},
                    {"speaker": "Tài xế", "speaker_zh": "师傅", "zh": "可不是！上班堵车怕迟到，下班堵车怕回家晚。每天在马路上开车，要想不遇到堵车，还真难。", "py": "Kě búshì! Shàngbān dǔchē pà chídào, xiàbān dǔchē pà huíjiā wǎn. Měitiān zài mǎlù shàng kāichē, yào xiǎng bù yùdào dǔchē, hái zhēn nán.", "vi": "Chứ còn gì! Đi làm tắc sợ muộn, tan làm tắc sợ về trễ. Ngày nào cũng lái xe trên đường, muốn không gặp tắc đường thật khó."},
                    {"speaker": "Marco", "speaker_zh": "马克", "zh": "一遇到堵车，人们就容易变得没有耐心。长期这样，还会影响脾气甚至性格。但是您的心情为什么这么好呢？", "py": "Yī yùdào dǔchē, rénmen jiù róngyì biànde méiyǒu nàixīn. Chángqī zhèyàng, hái huì yǐngxiǎng píqi shènzhì xìnggé. Dànshì nín de xīnqíng wèishénme zhème hǎo ne?", "vi": "Hễ gặp tắc đường là người ta dễ mất kiên nhẫn, lâu dần còn ảnh hưởng tính khí. Nhưng sao tâm trạng bác vẫn tốt thế ạ?"},
                    {"speaker": "Tài xế", "speaker_zh": "师傅", "zh": "我们改变不了堵车，但是可以试着改变自己的心情。堵车时正好可以休息一下，还可以听听自己喜欢的音乐。", "py": "Wǒmen gǎibiàn bù liǎo dǔchē, dànshì kěyǐ shìzhe gǎibiàn zìjǐ de xīnqíng. Dǔchē shí zhènghǎo kěyǐ xiūxi yīxià, hái kěyǐ tīngting zìjǐ xǐhuan de yīnyuè.", "vi": "Ta không đổi được chuyện tắc đường nhưng có thể thử đổi tâm trạng mình. Lúc tắc vừa hay nghỉ ngơi chút, nghe bản nhạc mình thích."}
                ]
            }
        ],
        "passages": [
            {
                "id": "u8_p1",
                "title_zh": "课文四 · 生活中不缺少美",
                "title_vi": "Bài khóa 4 · Cuộc sống không thiếu cái đẹp",
                "grammar_tags": ["只要……就……", "因此", "态度"],
                "keywords": ["缺少", "态度", "烦恼", "窗户"],
                "sentences": [
                    {"zh": "生活中不缺少美，缺少的是发现美的眼睛。", "py": "Shēnghuó zhōng bù quēshǎo měi, quēshǎo de shì fāxiàn měi de yǎnjing.", "vi": "Cuộc sống không thiếu cái đẹp, điều thiếu là đôi mắt phát hiện ra cái đẹp."},
                    {"zh": "只要有心，生活中的美到处都是。", "py": "Zhǐyào yǒuxīn, shēnghuó zhōng de měi dàochù dōu shì.", "vi": "Chỉ cần có lòng, cái đẹp trong cuộc sống ở khắp mọi nơi."},
                    {"zh": "生活的态度要自己选择，因此，遇到烦恼时，你应该想一些办法让自己从不高兴的心情中走出来。", "py": "Shēnghuó de tàidù yào zìjǐ xuǎnzé, yīncǐ, yùdào fánnǎo shí, nǐ yīnggāi xiǎng yīxiē bànfǎ ràng zìjǐ cóng bù gāoxìng de xīnqíng zhōng zǒu chūlái.", "vi": "Thái độ sống phải tự mình chọn, vì vậy khi gặp phiền muộn nên tìm cách thoát khỏi tâm trạng không vui."},
                    {"zh": "窗外是什么样子，我们无法改变，但我们可以选择站在哪个窗户前。选择一个能够带给我们快乐的窗户，这样才能选对心情，选对生活的态度。", "py": "Chuāngwài shì shénme yàngzi, wǒmen wúfǎ gǎibiàn, dàn wǒmen kěyǐ xuǎnzé zhàn zài nǎge chuānghu qián. Xuǎnzé yī gè nénggòu dài gěi wǒmen kuàilè de chuānghu, zhèyàng cái néng xuǎn duì xīnqíng, xuǎn duì shēnghuó de tàidù.", "vi": "Ngoài cửa sổ thế nào ta không đổi được, nhưng có thể chọn đứng trước khung cửa nào. Chọn khung cửa mang lại niềm vui thì mới chọn đúng tâm trạng và thái độ sống."}
                ],
                "summary_vi": "Cuộc sống không thiếu cái đẹp; ta có thể chọn thái độ sống tích cực như chọn đứng trước khung cửa sổ mang lại niềm vui.",
                "summary_zh": "生活中处处有美，选择快乐的“窗户”就能选对好心情与积极的生活态度。"
            },
            {
                "id": "u8_p2",
                "title_zh": "课文五 · 颜色与性格、心情",
                "title_vi": "Bài khóa 5 · Màu sắc với tính cách và tâm trạng",
                "grammar_tags": ["往往", "阳光", "积极"],
                "keywords": ["科学", "证明", "特点", "颜色"],
                "sentences": [
                    {"zh": "科学研究证明，女孩子对衣服颜色的选择往往与她们的性格有关。", "py": "Kēxué yánjiū zhèngmíng, nǚháizi duì yīfu yánsè de xuǎnzé wǎngwǎng yǔ tāmen de xìnggé yǒuguān.", "vi": "Nghiên cứu khoa học chứng minh lựa chọn màu sắc quần áo của các bạn gái thường liên quan tới tính cách."},
                    {"zh": "喜欢穿白色衣服的女孩子性格比较阳光，生活态度积极向上是她们的共同特点；而喜欢穿红色衣服的女孩子性格比较浪漫。", "py": "Xǐhuan chuān báisè yīfu de nǚháizi xìnggé bǐjiào yángguāng, shēnghuó tàidù jījí xiàngshàng shì tāmen de gòngtóng tèdiǎn; ér xǐhuan chuān hóngsè yīfu de nǚháizi xìnggé bǐjiào làngmàn.", "vi": "Bạn gái thích mặc đồ trắng tính cách khá tươi vui, sống tích cực; bạn thích mặc đồ đỏ tính cách khá lãng mạn."},
                    {"zh": "颜色也会影响人的心情，不同的颜色会给我们带来不同的感情变化。", "py": "Yánsè yě huì yǐngxiǎng rén de xīnqíng, bùtóng de yánsè huì gěi wǒmen dài lái bùtóng de gǎnqíng biànhuà.", "vi": "Màu sắc cũng ảnh hưởng tâm trạng con người, mỗi màu mang lại cảm xúc khác nhau."},
                    {"zh": "红色让人变得热情；黄色和白色让人心情愉快；黑色却容易让人感到伤心；人们在看到蓝色时会觉得很舒服，变得安静下来；绿色让我们的眼睛得到休息。", "py": "Hóngsè ràng rén biànde rèqíng; huángsè hé báisè ràng rén xīnqíng yúkuài; hēisè què róngyì ràng rén gǎndào shāngxīn; rénmen zài kàndào lánsè shí huì juéde hěn shūfu, biànde ānjìng xiàlái; lǜsè ràng wǒmen de yǎnjing dédào xiūxi.", "vi": "Màu đỏ giúp nhiệt tình; vàng và trắng giúp vui vẻ; đen dễ khiến buồn; xanh dương tạo cảm giác dễ chịu, yên tĩnh; xanh lá giúp mắt được nghỉ ngơi."}
                ],
                "summary_vi": "Màu quần áo phản ánh phần nào tính cách và từng gam màu tác động khác nhau đến cảm xúc con người.",
                "summary_zh": "研究证明颜色的选择往往反映性格，不同颜色也会带给人不同的心情变化。"
            }
        ]
    },
    9: {
        "dialogues": [
            {
                "id": "u9_d1",
                "title_zh": "课文一 · 王静和孙月聊孙月减肥的事情",
                "title_vi": "Bài khóa 1 · Vương Tĩnh và Tôn Nguyệt nói chuyện giảm cân",
                "setting_zh": "王静和孙月聊孙月减肥的事情。",
                "setting_vi": "Vương Tĩnh thấy Tôn Nguyệt mua nhiều bánh quy và sô-cô-la nên hỏi thăm.",
                "grammar_tags": ["难道", "得", "坚持"],
                "turns": [
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "怎么又买了这么多饼干和巧克力？难道你不减肥了？", "py": "Zěnme yòu mǎi le zhème duō bǐnggān hé qiǎokèlì? Nándào nǐ bù jiǎnféi le?", "vi": "Sao lại mua nhiều bánh quy với sô-cô-la thế? Chẳng lẽ cậu không giảm cân nữa à?"},
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "减了一个月都没瘦下来，我实在没有信心了。", "py": "Jiǎn le yī gè yuè dōu méi shòu xiàlái, wǒ shízài méiyǒu xìnxīn le.", "vi": "Giảm cả tháng rồi mà chẳng gầy đi, mình thật sự hết tự tin rồi."},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "如果你想减肥，就得少吃东西，而且要多运动。", "py": "Rúguǒ nǐ xiǎng jiǎnféi, jiù děi shǎo chī dōngxi, érqiě yào duō yùndòng.", "vi": "Muốn giảm cân thì phải ăn ít đi và tập thể dục nhiều lên."},
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "我就是这么做的，但这一个月下来，我只轻了一公斤。", "py": "Wǒ jiùshì zhème zuò de, dàn zhè yī gè yuè xiàlái, wǒ zhǐ qīng le yī gōngjīn.", "vi": "Mình cũng làm thế đấy, nhưng cả tháng nay chỉ nhẹ đi có 1 ký."},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "一个月太短了。要想减肥成功，只能坚持，才会慢慢有效果。", "py": "Yī gè yuè tài duǎn le. Yào xiǎng jiǎnféi chénggōng, zhǐ néng jiānchí, cái huì mànmàn yǒu xiàoguǒ.", "vi": "Một tháng ngắn quá. Muốn giảm cân thành công chỉ có cách kiên trì thì mới từ từ có hiệu quả."},
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "我本来已经打算放弃了，但是你刚才的话让我改变了主意。这些饼干和巧克力送给你了。", "py": "Wǒ běnlái yǐjīng dǎsuàn fàngqì le, dànshì nǐ gāngcái de huà ràng wǒ gǎibiàn le zhǔyi. Zhèxiē bǐnggān hé qiǎokèlì sònggěi nǐ le.", "vi": "Mình vốn định bỏ cuộc rồi, nhưng lời cậu nói khiến mình đổi ý. Mấy bánh quy và sô-cô-la này tặng cậu hết đấy."}
                ]
            },
            {
                "id": "u9_d2",
                "title_zh": "课文三 · 小林和小夏聊作家王红",
                "title_vi": "Bài khóa 3 · Tiểu Lâm và Tiểu Hạ nói chuyện về nhà văn Vương Hồng",
                "setting_zh": "小林和小夏聊作家王红放弃律师改写小说的经历。",
                "setting_vi": "Hai người rút ra bài học: hiểu rõ mình hợp gì và biết chọn đúng phương pháp.",
                "grammar_tags": ["竟然", "往往", "适合"],
                "turns": [
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "你还记得王红吗？我在报纸上看到一篇关于她的新闻，她现在已经是一个有名的作家了。", "py": "Nǐ hái jìde Wáng Hóng ma? Wǒ zài bàozhǐ shàng kàndào yī piān guānyú tā de xīnwén, tā xiànzài yǐjīng shì yī gè yǒumíng de zuòjiā le.", "vi": "Cậu còn nhớ Vương Hồng không? Mình đọc trên báo thấy bài về cô ấy, giờ đã thành nhà văn nổi tiếng rồi."},
                    {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "听说她毕业后放弃了律师的工作，开始专门写小说，没想到她竟然成功了。", "py": "Tīngshuō tā bìyè hòu fàngqì le lǜshī de gōngzuò, kāishǐ zhuānmén xiě xiǎoshuō, méi xiǎngdào tā jìngrán chénggōng le.", "vi": "Nghe nói tốt nghiệp xong cô ấy bỏ nghề luật sư, chuyển hẳn sang viết tiểu thuyết, không ngờ lại thành công thật."},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "是啊，只有学会放弃，才能把自己的能力用到最该做的事情上，最后获得成功。", "py": "Shì a, zhǐyǒu xuéhuì fàngqì, cái néng bǎ zìjǐ de nénglì yòngdào zuì gāi zuò de shìqing shàng, zuìhòu huòdé chénggōng.", "vi": "Đúng thế, chỉ khi học được cách từ bỏ mới dồn năng lực vào việc nên làm nhất và thành công."},
                    {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "每个人都有自己的特点，应该多了解自己，知道自己适合做什么，不适合做什么。", "py": "Měi gè rén dōu yǒu zìjǐ de tèdiǎn, yīnggāi duō liǎojiě zìjǐ, zhīdào zìjǐ shìhé zuò shénme, bú shìhé zuò shénme.", "vi": "Mỗi người có đặc điểm riêng, nên hiểu rõ bản thân để biết mình hợp làm gì và không hợp làm gì."},
                    {"speaker": "Tiểu Lâm", "speaker_zh": "小林", "zh": "如果找到了正确的方法，再加上自己的努力，人们往往就能更容易地取得成功。", "py": "Rúguǒ zhǎodào le zhèngquè de fāngfǎ, zài jiāshàng zìjǐ de nǔlì, rénmen wǎngwǎng jiù néng gèng róngyì de qǔdé chénggōng.", "vi": "Nếu tìm đúng phương pháp cộng thêm nỗ lực của bản thân, người ta thường dễ thành công hơn."}
                ]
            }
        ],
        "passages": [
            {
                "id": "u9_p1",
                "title_zh": "课文四 · 想做什么就勇敢地去做",
                "title_vi": "Bài khóa 4 · Muốn làm gì thì dũng cảm làm",
                "grammar_tags": ["不管……还是……", "过程", "失败"],
                "keywords": ["勇敢", "结果", "过程", "压力"],
                "sentences": [
                    {"zh": "如果你想做什么事情，那就勇敢地去做，不要担心结果，不要考虑会不会失败。", "py": "Rúguǒ nǐ xiǎng zuò shénme shìqing, nà jiù yǒnggǎn de qù zuò, búyào dānxīn jiéguǒ, búyào kǎolǜ huì bu huì shībài.", "vi": "Nếu bạn muốn làm điều gì thì hãy dũng cảm làm, đừng lo kết quả hay nghĩ xem có thất bại không."},
                    {"zh": "要是太看重结果，往往就会给自己带来很多压力。", "py": "Yàoshi tài kànzhòng jiéguǒ, wǎngwǎng jiù huì gěi zìjǐ dài lái hěn duō yālì.", "vi": "Nếu quá đặt nặng kết quả thường sẽ tự tạo cho mình nhiều áp lực."},
                    {"zh": "其实，只要我们真正努力过了，就不需要太关心结果。", "py": "Qíshí, zhǐyào wǒmen zhēnzhèng nǔlì guò le, jiù bù xūyào tài guānxīn jiéguǒ.", "vi": "Thật ra chỉ cần ta đã thực sự cố gắng rồi thì không cần quá bận tâm kết quả."},
                    {"zh": "因为不管最后是成功还是失败，在努力的过程中，我们已经学到了很多东西。", "py": "Yīnwèi bùguǎn zuìhòu shì chénggōng háishì shībài, zài nǔlì de guòchéng zhōng, wǒmen yǐjīng xuédào le hěn duō dōngxi.", "vi": "Bởi dù cuối cùng thành hay bại, trong quá trình nỗ lực ta cũng đã học được rất nhiều điều."}
                ],
                "summary_vi": "Đừng quá lo kết quả hay thất bại; trong quá trình nỗ lực ta đã thu được nhiều kinh nghiệm quý.",
                "summary_zh": "勇敢去做、别太看重结果；无论成败，努力的过程本身已让人收获满满。"
            },
            {
                "id": "u9_p2",
                "title_zh": "课文五 · 阳光总在风雨后",
                "title_vi": "Bài khóa 5 · Nắng luôn đến sau mưa gió",
                "grammar_tags": ["通过", "面对", "积累"],
                "keywords": ["困难", "态度", "经验", "彩虹"],
                "sentences": [
                    {"zh": "每个人都希望成功，可是很多时候，在成功之前，我们会遇到许多困难。", "py": "Měi gè rén dōu xīwàng chénggōng, kěshì hěn duō shíhou, zài chénggōng zhīqián, wǒmen huì yùdào xǔduō kùnnan.", "vi": "Ai cũng mong thành công, nhưng nhiều lúc trước khi thành công ta sẽ gặp rất nhiều khó khăn."},
                    {"zh": "面对困难，不同的人有不同的态度。普通人遇到困难时，经常选择放弃；而成功的人会想办法解决它。", "py": "Miànduì kùnnan, bùtóng de rén yǒu bùtóng de tàidù. Pǔtōngrén yùdào kùnnan shí, jīngcháng xuǎnzé fàngqì; ér chénggōng de rén huì xiǎng bànfǎ jiějué tā.", "vi": "Đối mặt khó khăn, mỗi người một thái độ: người thường hay chọn bỏ cuộc, người thành công tìm cách giải quyết."},
                    {"zh": "他们知道，暂时的困难并不代表什么。只要勇敢地面对，认真总结失败的经验，从失败中不断积累，成功就会离我们越来越近。", "py": "Tāmen zhīdào, zànshí de kùnnan bìng bù dàibiǎo shénme. Zhǐyào yǒnggǎn de miànduì, rènzhēn zǒngjié shībài de jīngyàn, cóng shībài zhōng bùduàn jīlěi, chénggōng jiù huì lí wǒmen yuèláiyuè jìn.", "vi": "Họ biết khó khăn tạm thời không quyết định gì. Chỉ cần dũng cảm đối diện, đúc kết kinh nghiệm từ thất bại thì thành công sẽ ngày càng gần."},
                    {"zh": "正所谓“阳光总在风雨后”，没有经历过风雨，又怎么能见到美丽的彩虹呢？", "py": "Zhèng suǒwèi “yángguāng zǒng zài fēngyǔ hòu”, méiyǒu jīnglì guò fēngyǔ, yòu zěnme néng jiàndào měilì de cǎihóng ne?", "vi": "Đúng như câu “Nắng luôn đến sau mưa gió”, chưa từng trải mưa gió sao thấy được cầu vồng tươi đẹp?"}
                ],
                "summary_vi": "Khó khăn chỉ là tạm thời; biết giải quyết vấn đề và rút kinh nghiệm từ thất bại thì chắc chắn sẽ gặp thành công.",
                "summary_zh": "阳光总在风雨后：勇敢面对暂时困难并总结失败经验，才能迎来彩虹与成功。"
            }
        ]
    },
    10: {
        "dialogues": [
            {
                "id": "u10_d1",
                "title_zh": "课文一 · 孙月和王静聊生活情况",
                "title_vi": "Bài khóa 1 · Tôn Nguyệt và Vương Tĩnh trò chuyện về cuộc sống",
                "setting_zh": "孙月和王静聊周末逛街与照顾家人的生活情况。",
                "setting_vi": "Tuy vất vả chăm sóc mẹ già và con nhỏ, Vương Tĩnh vẫn thấy rất hạnh phúc.",
                "grammar_tags": ["不过", "永远", "方向"],
                "turns": [
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "礼拜天有空儿吗？陪我去逛街怎么样？我想去给丈夫买个生日礼物。", "py": "Lǐbàitiān yǒu kòngr ma? Péi wǒ qù guàngjiē zěnmeyàng? Wǒ xiǎng qù gěi zhàngfu mǎi gè shēngrì lǐwù.", "vi": "Chủ nhật có rảnh không? Đi dạo phố với mình nhé, mình muốn mua quà sinh nhật cho chồng."},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "我可能去不了，最近事情多。", "py": "Wǒ kěnéng qù bu liǎo, zuìjìn shìqing duō.", "vi": "Mình có thể không đi được rồi, dạo này nhiều việc quá."},
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "你最近是不是工作特别忙？", "py": "Nǐ zuìjìn shìbushì gōngzuò tèbié máng?", "vi": "Dạo này công việc cậu bận lắm à?"},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "我现在上有老，下有小。除了工作以外，家里还有母亲和儿子需要照顾。", "py": "Wǒ xiànzài shàng yǒu lǎo, xià yǒu xiǎo. Chúle gōngzuò yǐwài, jiā lǐ hái yǒu mǔqīn hé érzi xūyào zhàogù.", "vi": "Mình giờ trên có mẹ già, dưới có con nhỏ. Ngoài công việc còn phải chăm sóc mẹ và con trai ở nhà."},
                    {"speaker": "Tôn Nguyệt", "speaker_zh": "孙月", "zh": "真是辛苦啊！你最近脸色不太好，是不是哪儿不舒服？要注意身体啊。", "py": "Zhēn shì xīnkǔ a! Nǐ zuìjìn liǎnsè bú tài hǎo, shìbushì nǎr bù shūfu? Yào zhùyì shēntǐ a.", "vi": "Vất vả thật đấy! Dạo này sắc mặt cậu không tốt lắm, có chỗ nào khó chịu à? Chú ý giữ sức khỏe nhé."},
                    {"speaker": "Vương Tĩnh", "speaker_zh": "王静", "zh": "没事儿，谢谢！不过现在我很幸福，因为在母亲面前我可以做一个永远长不大的孩子；在孩子面前我又是个能照顾他的母亲，这让我有了努力的方向。", "py": "Méishìr, xièxie! Búguò xiànzài wǒ hěn xìngfú, yīnwèi zài mǔqīn miànqián wǒ kěyǐ zuò yī gè yǒngyuǎn zhǎng bu dà de háizi; zài háizi miànqián wǒ yòu shì gè néng zhàogù tā de mǔqīn, zhè ràng wǒ yǒu le nǔlì de fāngxiàng.", "vi": "Không sao đâu, cảm ơn cậu! Nhưng giờ mình thấy rất hạnh phúc, vì trước mặt mẹ mình mãi là đứa trẻ không lớn, còn trước con mình là người mẹ che chở cho nó — điều đó cho mình phương hướng cố gắng."}
                ]
            },
            {
                "id": "u10_d2",
                "title_zh": "课文三 · 小雨和小夏聊职业选择与幸福",
                "title_vi": "Bài khóa 3 · Tiểu Vũ và Tiểu Hạ bàn chuyện chọn nghề và hạnh phúc",
                "setting_zh": "小雨和小夏聊毕业后的职业选择。",
                "setting_vi": "Hai người thảo luận giữa tiền lương và niềm vui trong công việc.",
                "grammar_tags": ["在……看来", "关键", "躺"],
                "turns": [
                    {"speaker": "Tiểu Vũ", "speaker_zh": "小雨", "zh": "时间过得真快，马上就要毕业了。毕业后你打算做什么？", "py": "Shíjiān guò de zhēn kuài, mǎshàng jiù yào bìyè le. Bìyè hòu nǐ dǎsuàn zuò shénme?", "vi": "Thời gian trôi nhanh thật, sắp tốt nghiệp rồi. Ra trường cậu định làm gì?"},
                    {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "我还没想好呢，正想听听你的建议。你觉得在选择职业时，收入重要吗？", "py": "Wǒ hái méi xiǎnghǎo ne, zhèng xiǎng tīngting nǐ de jiànyì. Nǐ juéde zài xuǎnzé zhíyè shí, shōurù zhòngyào ma?", "vi": "Mình chưa nghĩ xong, đang muốn nghe lời khuyên của cậu. Cậu thấy khi chọn nghề thu nhập có quan trọng không?"},
                    {"speaker": "Tiểu Vũ", "speaker_zh": "小雨", "zh": "在我看来，赚钱多少不是最重要的，兴趣才是关键。只有做自己喜欢的事，才会觉得幸福，将来也会有更好的发展。", "py": "Zài wǒ kànlái, zhuànqián duōshao bú shì zuì zhòngyào de, xìngqù cái shì guānjiàn. Zhǐyǒu zuò zìjǐ xǐhuan de shì, cái huì juéde xìngfú, jiānglái yě huì yǒu gèng hǎo de fāzhǎn.", "vi": "Theo mình kiếm được bao nhiêu không phải quan trọng nhất, sở thích mới là then chốt. Chỉ làm việc mình thích mới thấy hạnh phúc và phát triển tốt."},
                    {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "我也这么想。如果我带着热情去做自己喜欢的工作，就不会感到累。不过，现在什么东西都那么贵，生活压力太大了，没有钱也不会过得幸福啊！", "py": "Wǒ yě zhème xiǎng. Rúguǒ wǒ dàizhe rèqíng qù zuò zìjǐ xǐhuan de gōngzuò, jiù búhuì gǎndào lèi. Búguò, xiànzài shénme dōngxi dōu nàme guì, shēnghuó yālì tài dà le, méiyǒu qián yě búhuì guò de xìngfú a!", "vi": "Mình cũng nghĩ thế. Nhưng giờ thứ gì cũng đắt, áp lực cuộc sống lớn quá, không có tiền cũng chẳng hạnh phúc nổi đâu!"},
                    {"speaker": "Tiểu Vũ", "speaker_zh": "小雨", "zh": "幸福其实很简单，它不是只要有钱就能买到的。我觉得工作结束回家后，洗个热水澡，然后躺在床上看看书，听听音乐，困了睡睡觉，就很幸福。", "py": "Xìngfú qíshí hěn jiǎndān, tā bú shì zhǐyào yǒu qián jiù néng mǎidào de. Wǒ juéde gōngzuò jiéshù huíjiā hòu, xǐ gè rèshuǐzǎo, ránhòu tǎng zài chuáng shàng kànkan shū, tīngting yīnyuè, kùn le shuì shuìjiào, jiù hěn xìngfú.", "vi": "Hạnh phúc thật ra đơn giản lắm, đâu phải có tiền là mua được. Tan làm về tắm nước nóng, nằm trên giường đọc sách nghe nhạc, buồn ngủ thì ngủ là hạnh phúc rồi."},
                    {"speaker": "Tiểu Hạ", "speaker_zh": "小夏", "zh": "你说的也对。如果能找到一份自己既感兴趣，收入又不错的工作，那就最好了。", "py": "Nǐ shuō de yě duì. Rúguǒ néng zhǎodào yī fèn zìjǐ jì gǎn xìngqù, shōurù yòu búcuò de gōngzuò, nà jiù zuìhǎo le.", "vi": "Cậu nói cũng đúng. Nếu tìm được việc vừa hợp sở thích vừa thu nhập ổn thì tuyệt nhất."}
                ]
            }
        ],
        "passages": [
            {
                "id": "u10_p1",
                "title_zh": "课文四 · 经济条件与幸福",
                "title_vi": "Bài khóa 4 · Điều kiện kinh tế và hạnh phúc",
                "grammar_tags": ["由于", "例如", "等"],
                "keywords": ["经济", "条件", "富", "穷"],
                "sentences": [
                    {"zh": "有的人希望穿得再好一些，房子再大一些，认为经济条件越好人就越幸福。", "py": "Yǒu de rén xīwàng chuān de zài hǎo yīxiē, fángzi zài dà yīxiē, rènwéi jīngjì tiáojiàn yuè hǎo rén jiù yuè xìngfú.", "vi": "Có người mong mặc đẹp hơn, nhà to hơn, cho rằng điều kiện kinh tế càng tốt càng hạnh phúc."},
                    {"zh": "其实有很多富人过得并不愉快，而有些穷人却过得很快乐。", "py": "Qíshí yǒu hěn duō fùrén guò de bìng bù yúkuài, ér yǒuxiē qióngrén què guò de hěn kuàilè.", "vi": "Thật ra có nhiều người giàu sống chẳng vui vẻ, còn một số người nghèo lại sống rất hạnh phúc."},
                    {"zh": "有钱不一定幸福，因为很多东西都是不能用钱买到的，例如时间、感情、生活经历等。", "py": "Yǒu qián bù yīdìng xìngfú, yīnwèi hěn duō dōngxi dōu shì bù néng yòng qián mǎidào de, lìrú shíjiān, gǎnqíng, shēnghuó jīnglì děng.", "vi": "Có tiền chưa chắc hạnh phúc vì nhiều thứ không mua được bằng tiền như thời gian, tình cảm, trải nghiệm sống..."},
                    {"zh": "但是，从另外一个方面看，如果没钱，也很难过得幸福。当你生病了，如果由于缺钱而不能及时去看医生，你的健康都很难得到保证，就更别说幸福了。", "py": "Dànshì, cóng lìngwài yī gè fāngmiàn kàn, rúguǒ méi qián, yě hěn nán guò de xìngfú. Dāng nǐ shēngbìng le, rúguǒ yóuyú quē qián ér bù néng jíshí qù kàn yīshēng, nǐ de jiànkāng dōu hěn nán dédào bǎozhèng, jiù gèng bié shuō xìngfú le.", "vi": "Nhưng nhìn mặt khác, không có tiền cũng khó hạnh phúc: lúc ốm đau vì thiếu tiền mà không kịp đi khám thì sức khỏe còn khó đảm bảo, nói gì đến hạnh phúc."}
                ],
                "summary_vi": "Có tiền chưa chắc hạnh phúc vì nhiều thứ vô giá, nhưng thiếu tiền quá mức lại ảnh hưởng cả sức khỏe và hạnh phúc.",
                "summary_zh": "有钱不一定幸福，因为时间感情无价；但没钱也难幸福，尤其是健康得不到保障时。"
            },
            {
                "id": "u10_p2",
                "title_zh": "课文五 · 什么是幸福",
                "title_vi": "Bài khóa 5 · Thế nào là hạnh phúc",
                "grammar_tags": ["只要……就……", "标准", "态度"],
                "keywords": ["幸福", "答案", "理解", "态度"],
                "sentences": [
                    {"zh": "什么是幸福？有的人认为，工资高、能赚钱就是幸福；有的人认为，心情放松、身体健康才是幸福；也有人认为，能帮助别人就是一种幸福。", "py": "Shénme shì xìngfú? Yǒu de rén rènwéi, gōngzī gāo, néng zhuànqián jiùshì xìngfú; yǒu de rén rènwéi, xīnqíng fàngsōng, shēntǐ jiànkāng cái shì xìngfú; yě yǒu rén rènwéi, néng bāngzhù biérén jiùshì yī zhǒng xìngfú.", "vi": "Thế nào là hạnh phúc? Người nghĩ lương cao kiếm tiền giỏi; người nghĩ tâm trạng thoải mái, sức khỏe tốt; cũng có người thấy giúp đỡ được người khác là hạnh phúc."},
                    {"zh": "还有人说，小时候幸福是一件东西，比如一块橡皮、一块糖，得到了就很幸福；长大后幸福是一种态度，生活的态度决定了我们幸福感的高低。", "py": "Hái yǒu rén shuō, xiǎoshíhou xìngfú shì yī jiàn dōngxi, bǐrú yī kuài xiàngpí, yī kuài táng, dédào le jiù hěn xìngfú; zhǎngdà hòu xìngfú shì yī zhǒng tàidù, shēnghuó de tàidù juédìng le wǒmen xìngfúgǎn de gāodī.", "vi": "Có người nói nhỏ hạnh phúc là một món đồ như cục tẩy, viên kẹo; lớn lên hạnh phúc là một thái độ sống."},
                    {"zh": "那怎样才算是真正的幸福？其实，幸福并没有一个标准答案，每个人对幸福都有不同的理解。", "py": "Nà zěnyàng cái suànshì zhēnzhèng de xìngfú? Qíshí, xìngfú bìng méiyǒu yī gè biāozhǔn dá'àn, měi gè rén duì xìngfú dōu yǒu bùtóng de lǐjiě.", "vi": "Vậy thế nào mới là hạnh phúc thật sự? Thật ra hạnh phúc không có đáp án chuẩn, mỗi người có cách hiểu riêng."},
                    {"zh": "不管你认为幸福是什么，只要你用心去找，就一定能发现它。", "py": "Bùguǎn nǐ rènwéi xìngfú shì shénme, zhǐyào nǐ yòngxīn qù zhǎo, jiù yīdìng néng fāxiàn tā.", "vi": "Dù bạn nghĩ hạnh phúc là gì, chỉ cần để tâm tìm kiếm nhất định sẽ thấy nó."}
                ],
                "summary_vi": "Hạnh phúc không có đáp án duy nhất; thuở nhỏ là món đồ nhận được, lớn lên là thái độ sống tích cực.",
                "summary_zh": "幸福没有标准答案，小时候是件东西，长大后是种态度，用心就能发现。"
            }
        ]
    }
}

from hsk4_supplements import apply_supplements
apply_supplements(BOOK_UNIT_TEXTS)

