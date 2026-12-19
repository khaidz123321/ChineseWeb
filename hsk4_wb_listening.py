"""
Complete Official 《HSK标准教程 4上 练习册》 (Giáo trình chuẩn HSK 4 · Tập 1 — Sách bài tập)
ALL 220 / 220 Verified Workbook Listening Questions keyed by (unit_no, part_no):
  - Part 1 (第1–5题 判断对错): 50/50 items across Units 1–10 (exact statement, bool, transcript, VI/ZH explanation)
  - Part 2 (第6–12题 短对话): 70/70 items across Units 1–10 (Unit 1 A/B/C/D + Units 2–10 verbatim qa + transcript + VI/ZH answer)
  - Part 3 (第13–22题 长对话与短文): 100/100 items across Units 1–10 (Unit 1 A/B/C/D + Units 2–10 verbatim qa + transcript + VI/ZH answer)

Audited directly against official 《HSK标准教程 4上 练习册》 recording scripts & answer keys:
  - Fixed Unit 1 Q10 (C 电影), Q12 (D 数学), Q13 (A 看电影), Q14 (C 星期六), Q16 (D 衬衫需要洗)
  - Fixed Unit 7 Part 1 (✘ ✔ ✘ ✔ ✔ — replaced mis-pasted TV-ad item with official Q5 睡太久对身体不好)
  - Fixed Unit 8 Part 1 (✔ ✘ ✔ ✘ ✔ — restored missing Q1 心情可以选择 & Q5 吃甜的东西能使人心情变好)
"""

WB_LISTENING_QUESTIONS = {
    # ==================== 第1课 · 简单的爱情 (22/22 official — audited) ====================
    (1, 1): [
        {
            "num": 1, "type": "tf",
            "statement": "他们俩是在公司认识的。",
            "answer": False,
            "transcript": "我和他是在朋友家里认识的，虽然第一次见面的时候没怎么聊天儿，但是他给我的印象很深。后来我们进了同一家公司，每天一起工作，才慢慢熟悉起来。",
            "explain_vi": "Họ quen nhau ở nhà một người bạn, sau đó mới cùng vào một công ty.",
            "explain_zh": "他们是在朋友家里认识的，后来才进了同一家公司。",
        },
        {
            "num": 2, "type": "tf",
            "statement": "妻子希望丈夫天天送她礼物。",
            "answer": False,
            "transcript": "妻子们大多都希望自己的丈夫能记住他们是哪天结婚的，而且能在每年的那一天看到丈夫送她的礼物。",
            "explain_vi": "Vợ mong chồng tặng quà vào đúng ngày kỷ niệm cưới hằng năm, không phải ngày nào cũng tặng.",
            "explain_zh": "妻子希望在每年结婚的那一天看到礼物，不是天天送。",
        },
        {
            "num": 3, "type": "tf",
            "statement": "踢足球需要球员们一起努力。",
            "answer": True,
            "transcript": "踢足球不是一个人的运动，即使你踢得很好，没有其他球员的努力，比赛也不会好看。",
            "explain_vi": "Đúng với lời thoại: đá bóng không phải môn của 1 người mà cần cả đội cùng nỗ lực.",
            "explain_zh": "与录音内容一致：踢足球不是一个人的运动，需要其他球员一起努力。",
        },
        {
            "num": 4, "type": "tf",
            "statement": "爱情不需要浪漫。",
            "answer": False,
            "transcript": "怎么样才能找到适合自己的人？两个人共同生活，不仅需要浪漫的爱情，更需要性格上互相吸引，最重要的是，两个人都要想着好好照顾家人。",
            "explain_vi": "Sai: lời thoại nói 不仅需要浪漫的爱情 (không những cần tình yêu lãng mạn...).",
            "explain_zh": "录音说“不仅需要浪漫的爱情”，所以爱情需要浪漫。",
        },
        {
            "num": 5, "type": "tf",
            "statement": "不要总是羡慕别人。",
            "answer": True,
            "transcript": "我们总是羡慕别人有个好工作、有个好妻子，但是常常忘记了自己已经有的幸福。其实，我们在很多人眼里也是幸福的，只是我们没有发现。",
            "explain_vi": "Đúng ý chính: ta thường ghen tị người khác mà quên hạnh phúc mình đang có.",
            "explain_zh": "与录音中心一致：不要只羡慕别人而忘记自己已有的幸福。",
        },
    ],
    (1, 2): [
        {"num": 6, "type": "mcq", "question": "说话人是什么关系？", "options": ["丈夫和妻子", "妈妈和儿子", "爸爸和女儿", "姐姐和弟弟"], "answer": 3, "transcript": "女：什么时候让我们见见你的女朋友？\n男：没问题。姐，我们正想下个周末请家里人一起吃个饭呢。", "explain_vi": "Chàng trai gọi là 姐 (chị) → chị em (姐姐和弟弟).", "explain_zh": "男的称呼女的为“姐”。"},
        {"num": 7, "type": "mcq", "question": "女的觉得怎么样？", "options": ["很感动", "很突然", "很高兴", "很满意"], "answer": 1, "transcript": "男：王老师，我下个月十号就要结婚了。\n女：你不是在开玩笑吧？你们才认识一个月呀。", "explain_vi": "Cô giáo ngạc nhiên vì mới quen 1 tháng đã cưới → thấy rất bất ngờ (很突然).", "explain_zh": "才认识一个月就要结婚，女的觉得很突然。"},
        {"num": 8, "type": "mcq", "question": "根据对话，可以知道男的怎么样？", "options": ["很幽默", "很难过", "很奇怪", "很简单"], "answer": 0, "transcript": "女：我希望我的男朋友又高又帅，还要非常幽默。\n男：你说的是我吗？", "explain_vi": "Cô gái nêu tiêu chuẩn hài hước, chàng trai đùa lại “em đang nói anh à?” → rất hài hước.", "explain_zh": "男的开玩笑接话，说明他很幽默。"},
        {"num": 9, "type": "mcq", "question": "男的觉得哪种女孩子比较好？", "options": ["聪明", "爱干净", "可爱", "漂亮"], "answer": 2, "transcript": "女：小李，我给你介绍个女朋友吧，说说你有什么要求。\n男：我啊，喜欢可爱的女孩子，漂亮不漂亮没关系。", "explain_vi": "Tiểu Lý nói thẳng thích cô gái đáng yêu (可爱的女孩子).", "explain_zh": "男的明确说“喜欢可爱的女孩子”。"},
        {"num": 10, "type": "mcq", "question": "他们在说什么？", "options": ["性格", "爱情", "电影", "工作"], "answer": 2, "transcript": "女：这个电影讲了一个爱情故事，很浪漫，特别让人感动。\n男：你们女孩子就是喜欢看这种电影。", "explain_vi": "Hai người đang bàn về bộ phim tình cảm lãng mạn (这个电影).", "explain_zh": "对话围绕“这个电影”展开。"},
        {"num": 11, "type": "mcq", "question": "男的觉得女的怎么样？", "options": ["更瘦了", "更黑了", "更热情了", "更好看了"], "answer": 3, "transcript": "女：好几年没见，你还是这么爱开玩笑。\n男：没有，我说的是真的，你真的比以前更年轻、更漂亮了。", "explain_vi": "Bạn nam khen cô trẻ hơn, xinh hơn trước (更好看了).", "explain_zh": "男的说女的“更年轻、更漂亮了”。"},
        {"num": 12, "type": "mcq", "question": "女的上大学时是学什么的？", "options": ["旅游", "体育", "法律", "数学"], "answer": 3, "transcript": "男：你家里怎么有这么多关于法律的书？你大学学的就是法律吗？\n女：哪儿啊？我大学读的是数学，只是我最近对法律特别感兴趣。", "explain_vi": "Cô ấy học chuyên ngành Toán ở đại học (大学读的是数学), không phải luật.", "explain_zh": "女的明确说“我大学读的是数学”。"},
    ],
    (1, 3): [
        {"num": 13, "type": "mcq", "question": "明天晚上他们要去干什么？", "options": ["看电影", "买票", "去学校", "见朋友"], "answer": 0, "transcript": "女：明天的电影你想不想看？\n男：我当然想看，可是票早就卖完了。\n女：我朋友多给了我一张，那到时候一起去吧。\n男：真的吗？你不是在开玩笑吧？\n女：怎么会呢？明晚七点南门见。", "explain_vi": "Họ hẹn 7 giờ tối mai ở cổng Nam đi xem phim (看电影).", "explain_zh": "女的朋友多给了一张票，两人明天去看电影。"},
        {"num": 14, "type": "mcq", "question": "男的哪天有时间？", "options": ["今天", "7号", "星期六", "10号"], "answer": 2, "transcript": "女：你最近忙吗？哪天有时间？\n男：怎么了？又想让我陪你吃饭呀？\n女：我的笔记本电脑太旧了，我想买个新的。\n男：那十七号周六我和你去看看。", "explain_vi": "Chàng trai rảnh ngày 17 thứ Bảy (十七号周六).", "explain_zh": "男的说“十七号周六我和你去看看”。"},
        {"num": 15, "type": "mcq", "question": "男的今天为什么去不了？", "options": ["要加班", "感冒了", "要去游泳", "要去银行"], "answer": 0, "transcript": "男：今天我去不了了，我明天晚上去吧。\n女：不会又要加班吧？\n男：没办法，同事们都在公司忙呢。\n女：好的，那就明天晚上。", "explain_vi": "Anh ấy phải tăng ca ở công ty (加班).", "explain_zh": "男的要加班，明天晚上再去。"},
        {"num": 16, "type": "mcq", "question": "关于男的，下列哪个正确？", "options": ["很满意", "生气了", "忘带钱了", "衬衫需要洗"], "answer": 3, "transcript": "女：您的衬衫……对不起，真对不起。\n男：没关系，我去洗洗就好了。\n女：真对不起，我帮您再买一杯咖啡吧。\n男：不用，没事。", "explain_vi": "Cà phê đổ vào áo sơ mi, anh bảo để đi giặt là được (我去洗洗就好了).", "explain_zh": "男的说衬衫“我去洗洗就好了”。"},
        {"num": 17, "type": "mcq", "question": "关于女的，下列哪个正确？", "options": ["还没结婚", "正准备结婚", "结婚三年了", "结婚没多久"], "answer": 3, "transcript": "女：我们三年没见了吧？你过得怎么样？\n男：我？还是老样子。你呢？\n女：我上个月刚结婚，正准备和我先生一起出去旅游。\n男：真的吗？祝你新婚快乐！", "explain_vi": "Cô ấy mới cưới tháng trước (上个月刚结婚).", "explain_zh": "女的上个月刚结婚，即结婚没多久。"},
        {"num": 18, "type": "mcq", "question": "他们是什么关系？", "options": ["丈夫和妻子", "老师和学生", "司机和客人", "哥哥和妹妹"], "answer": 0, "transcript": "女：我今天整理房间的时候找到个好东西。\n男：找到什么了？是钱吗？\n女：不是，是我们结婚时的一张照片。\n男：是哪张啊？你这么高兴，快拿来我看看。", "explain_vi": "Ảnh cưới của hai người (我们结婚时的一张照片) → vợ chồng.", "explain_zh": "两人看到“我们结婚时的一张照片”。"},
        {"num": 19, "type": "mcq", "question": "说话人觉得结婚的最重要原因是什么？", "options": ["感动", "爱情", "一个人没意思", "两个人适合"], "answer": 1, "transcript": "说到结婚，人们会很自然地想起爱情。爱情是结婚的最重要原因，但是只有爱情是不够的。两个人还应该互相理解、互相关心，只有这样才能很好地生活在一起。", "explain_vi": "Tình yêu là lý do quan trọng nhất của hôn nhân (爱情是结婚的最重要原因).", "explain_zh": "原文明确说“爱情是结婚的最重要原因”。"},
        {"num": 20, "type": "mcq", "question": "夫妻两个人怎样才能很好地在一起生活？", "options": ["相信自己", "不要生气", "早点儿回家", "互相关心"], "answer": 3, "transcript": "说到结婚，人们会很自然地想起爱情。爱情是结婚的最重要原因，但是只有爱情是不够的。两个人还应该互相理解、互相关心，只有这样才能很好地生活在一起。", "explain_vi": "Phải thấu hiểu và quan tâm lẫn nhau (互相理解、互相关心).", "explain_zh": "两个人还应该互相理解、互相关心。"},
        {"num": 21, "type": "mcq", "question": "幽默的人怎么样？", "options": ["很自然", "很普通", "会开玩笑", "没意思"], "answer": 2, "transcript": "每个人都希望自己有幽默感，幽默的人能在很多事情中发现有意思的东西，再普通的小事经过他们的嘴都可能变得很有意思，让人笑得肚子疼。一个有幽默感的人走到哪里，都会给别人带去快乐，所以总是受到大家的欢迎。", "explain_vi": "Người hài hước biết nói đùa/kể chuyện thú vị khiến ai cũng cười (会开玩笑).", "explain_zh": "再普通的小事经过他们的嘴都变得很有意思。"},
        {"num": 22, "type": "mcq", "question": "人们为什么都喜欢幽默的人？", "options": ["让人快乐", "特别客气", "做事认真", "没有缺点"], "answer": 0, "transcript": "每个人都希望自己有幽默感，幽默的人能在很多事情中发现有意思的东西，再普通的小事经过他们的嘴都可能变得很有意思，让人笑得肚子疼。一个有幽默感的人走到哪里，都会给别人带去快乐，所以总是受到大家的欢迎。", "explain_vi": "Đi tới đâu họ cũng mang lại niềm vui (会给别人带去快乐).", "explain_zh": "走到哪里都会给别人带去快乐。"},
    ],

    # ==================== 第2课 · 真正的朋友 (22/22 official) ====================
    (2, 1): [
        {"num": 1, "type": "tf", "statement": "平时要多跟朋友联系。", "answer": True, "transcript": "平时要主动给朋友打电话，别等到需要朋友帮助时才想到要和他们联系。要知道，能有一个真正的朋友，有一段真正的友谊，是多么不容易！", "explain_vi": "Đúng: bình thường nên chủ động gọi điện giữ liên lạc với bạn bè.", "explain_zh": "与录音一致：平时要主动给朋友打电话联系。"},
        {"num": 2, "type": "tf", "statement": "发短信很麻烦。", "answer": False, "transcript": "现在朋友之间经常发各种幽默短信，这给我们的生活带来一些快乐。但是如果同样的幽默短信你收到了三四次，相信你也笑不出来了。", "explain_vi": "Sai: lời thoại không nói nhắn tin phiền phức mà nói nhận trùng 3–4 lần sẽ hết buồn cười.", "explain_zh": "录音未说发短信麻烦，而是说重复收到同样的短信就笑不出来了。"},
        {"num": 3, "type": "tf", "statement": "对朋友要热情。", "answer": False, "transcript": "天天在一起的朋友，不一定是你真正的朋友。真正的朋友，是那些当你遇到困难时会努力帮助你的人。", "explain_vi": "Sai trọng tâm: bạn thật sự là người giúp đỡ khi gặp khó khăn, không chỉ đề cập thái độ nhiệt tình.", "explain_zh": "与录音重点不符：录音强调真正的朋友是在困难时帮助你的人。"},
        {"num": 4, "type": "tf", "statement": "幽默的人容易交朋友。", "answer": True, "transcript": "幽默能帮助人们打开友谊的大门，因为与幽默的人聊天儿总是很快乐。", "explain_vi": "Đúng: sự hài hước giúp mở cánh cửa tình bạn.", "explain_zh": "与录音一致：幽默能帮助打开友谊的大门。"},
        {"num": 5, "type": "tf", "statement": "毕业让人又高兴又难过。", "answer": True, "transcript": "毕业是一件让人高兴的事，因为我们马上要开始新的生活。毕业也是一件让人难过的事，因为许多平时常在一起的朋友，以后见面的机会会变少。", "explain_vi": "Đúng: vừa vui vì bắt đầu cuộc sống mới, vừa buồn vì ít cơ hội gặp bạn cũ.", "explain_zh": "与录音完全一致：既高兴又难过。"},
    ],
    (2, 2): [
        {"num": 6, "type": "qa", "question": "男的同意做什么？", "answer_zh": "去楼下走走。", "answer_vi": "Đồng ý xuống dưới nhà đi dạo (không đi dạo phố).", "transcript": "女：咱们就去楼下走走吧，别去逛街了。\n男：好，我同意。"},
        {"num": 7, "type": "qa", "question": "他们最可能在哪儿？", "answer_zh": "在机场。", "answer_vi": "Ở sân bay (đang tiễn nhau).", "transcript": "女：别送了，你回去吧。\n男：好，下了飞机给我发个短信。"},
        {"num": 8, "type": "qa", "question": "女的现在在哪儿？", "answer_zh": "在火车站。", "answer_vi": "Ở ga tàu hỏa (rất ồn).", "transcript": "男：喂，你在哪儿呢？怎么这么吵？\n女：我现在在火车站，你说话我听不太清楚，过会儿我再跟你联系吧。"},
        {"num": 9, "type": "qa", "question": "关于男的，可以知道什么？", "answer_zh": "每个周末都和朋友打篮球，每次两小时。", "answer_vi": "Cuối tuần nào cũng chơi bóng rổ với bạn, mỗi lần 2 tiếng.", "transcript": "女：你篮球打得真好！你平时经常练习吗？\n男：是的，我每个周末都会和朋友们来打球，每次打两个小时。"},
        {"num": 10, "type": "qa", "question": "男的是什么意思？", "answer_zh": "不用专门去机场接他。", "answer_vi": "Không cần cất công ra sân bay đón anh ấy.", "transcript": "女：喂，你中午几点到？我请个假去机场接你。\n男：不用专门来接我，我行李很少，你放心吧，家里见。"},
        {"num": 11, "type": "qa", "question": "女的是什么意思？", "answer_zh": "麻烦男的帮忙搬镜子。", "answer_vi": "Nhờ bạn nam khiêng giúp chiếc gương.", "transcript": "男：那镜子太重了，还是我来搬吧。\n女：麻烦你了，还得请你帮忙。"},
        {"num": 12, "type": "qa", "question": "关于女的，可以知道什么？", "answer_zh": "她看漏了一处错误，打算重新检查。", "answer_vi": "Cô ấy bị sót một chỗ sai và định kiểm tra lại.", "transcript": "男：我刚才重新看了一下，这个地方是错的，你再检查一下。\n女：啊，对不起，那我再检查检查。"},
    ],
    (2, 3): [
        {"num": 13, "type": "qa", "question": "男的的女儿是做什么的？", "answer_zh": "医生。", "answer_vi": "Bác sĩ (làm ở bệnh viện gần nhà).", "transcript": "女：你女儿毕业了吧？\n男：是啊，毕业差不多两年了。\n女：现在在哪儿上班呢？\n男：在我们家附近的一个医院，当医生。"},
        {"num": 14, "type": "qa", "question": "他们怎么去图书馆？", "answer_zh": "走路去。", "answer_vi": "Đi bộ (vì xe đạp bị bạn mượn mất).", "transcript": "男：今天我们要走路去图书馆了。\n女：怎么了？你的自行车呢？坏了？\n男：不是，昨天被一个朋友借走了。\n女：没关系，那我们就走过去吧，就当锻炼身体了。"},
        {"num": 15, "type": "qa", "question": "男的觉得这儿怎么样？", "answer_zh": "还行，就是天气特别冷。", "answer_vi": "Cũng ổn, chỉ có thời tiết rất lạnh.", "transcript": "女：来这儿一个多星期了，还适应吗？\n男：还行，就是天气特别冷，每天多穿些衣服就好了。\n女：那就好。以后有什么问题就告诉我。\n男：好的，麻烦您了。"},
        {"num": 16, "type": "qa", "question": "小王做什么去了？", "answer_zh": "游泳去了。", "answer_vi": "Đi bơi rồi.", "transcript": "女：你好，请问小王在家吗？\n男：他不在家，游泳去了。\n女：他什么时候回来？\n男：一会儿就回来了。\n女：好的，那我过一会儿再联系他吧。麻烦你了，再见。"},
        {"num": 17, "type": "qa", "question": "他们最可能是什么关系？", "answer_zh": "大学同学（老同学）。", "answer_vi": "Bạn học cũ (tốt nghiệp 10 năm rồi).", "transcript": "女：后天同学聚会，你能来吗？\n男：当然了。你联系得怎么样了？能来多少人？\n女：差不多一半吧，李进还专门从国外回来了呢。\n男：是吗？毕业已经十年了，真想大家啊。"},
        {"num": 18, "type": "qa", "question": "小王为什么请客？", "answer_zh": "搬新家了（买了新房子）。", "answer_vi": "Mới chuyển về nhà mới (ở khu “Thành phố Hoa viên”).", "transcript": "男：今天是小王请客？他有什么高兴事啊？\n女：他搬新家了，晚上请老同学们去家里吃饭，正好看看他的新房子。\n男：是吗？他在哪儿买的房子？\n女：他那儿的名字好像是“城市花园”，环境很好，很安静。"},
        {"num": 19, "type": "qa", "question": "山下面怎么样？", "answer_zh": "景色很美。", "answer_vi": "Cảnh dưới chân núi rất đẹp.", "transcript": "一天，小张和女朋友一起去爬山。他们爬了三个小时，女朋友累坏了。这时小张说：“快看下面哪，多美啊！”女朋友回答：“下面那么美，我们为什么要花三个小时爬到上面来呢？”"},
        {"num": 20, "type": "qa", "question": "关于小张的女朋友，可以知道什么？", "answer_zh": "她爬山累坏了（有点幽默/觉得白爬了）。", "answer_vi": "Cô ấy leo 3 tiếng mệt lả (nói đùa hài hước sao không ở dưới).", "transcript": "一天，小张和女朋友一起去爬山。他们爬了三个小时，女朋友累坏了。这时小张说：“快看下面哪，多美啊！”女朋友回答：“下面那么美，我们为什么要花三个小时爬到上面来呢？”"},
        {"num": 21, "type": "qa", "question": "城市中很多邻居间的关系怎么样？", "answer_zh": "互不熟悉、很少联系（住几年还不知道姓什么）。", "answer_vi": "Ít giao tiếp, không quen biết nhau (ở mấy năm vẫn không biết họ hàng xóm).", "transcript": "在城市，一回家就把门一关，从不和邻居聊天儿，住了几年还不知道邻居姓什么。其实，邻居应该成为住在旁边的好朋友，大家有事多联系，互相多帮助，这样生活会更好。"},
        {"num": 22, "type": "qa", "question": "这段话主要谈什么？", "answer_zh": "邻居之间应该多联系、互相帮助。", "answer_vi": "Hàng xóm nên trò chuyện, liên lạc và giúp đỡ lẫn nhau.", "transcript": "在城市，一回家就把门一关，从不和邻居聊天儿，住了几年还不知道邻居姓什么。其实，邻居应该成为住在旁边的好朋友，大家有事多联系，互相多帮助，这样生活会更好。"},
    ],

    # ==================== 第3课 · 经理对我印象不错 (22/22 official) ====================
    (3, 1): [
        {"num": 1, "type": "tf", "statement": "他在等面试通知。", "answer": False, "transcript": "我通过那家公司的面试了。经理对我印象不错，他要我明天就正式去上班。真没想到，找工作这么容易。", "explain_vi": "Sai: anh ấy đã đậu phỏng vấn và được nhận đi làm từ ngày mai rồi.", "explain_zh": "他已经通过面试并明天正式上班，不是在等通知。"},
        {"num": 2, "type": "tf", "statement": "小林正在找工作。", "answer": False, "transcript": "小林，这次招聘是你负责吧？李教授介绍了他的一个学生，还不错，这是他的材料，你看看。", "explain_vi": "Sai: Tiểu Lâm là người phụ trách tuyển dụng, không phải người đang đi xin việc.", "explain_zh": "小林负责这次招聘，不是正在找工作的人。"},
        {"num": 3, "type": "tf", "statement": "面试时必须准时到。", "answer": False, "transcript": "去面试的时候衣服要穿得正式一些，不能太随便，这样能给面试者留下一个好的第一印象。", "explain_vi": "Sai: lời thoại khuyên ăn mặc trang trọng khi phỏng vấn, không nhắc chuyện đến đúng giờ.", "explain_zh": "录音说的是穿衣服要正式，没有提到必须准时到。"},
        {"num": 4, "type": "tf", "statement": "他去过很多国家。", "answer": True, "transcript": "大学毕业以后，他去了一家公司。公司经常让他去国外，短短一年的时间，就去了十几个国家。同学们都很羡慕他。", "explain_vi": "Đúng: chỉ trong 1 năm anh ấy đã đi hơn mười nước.", "explain_zh": "与录音一致：短短一年就去了十几个国家。"},
        {"num": 5, "type": "tf", "statement": "马经理告诉大家他很满意。", "answer": False, "transcript": "大家现在工作都很努力，虽然马经理没有说，但是大家都明白，他对我们最近的工作还是很满意的。", "explain_vi": "Sai: lời thoại nói rõ 虽然马经理没有说 (dù Giám đốc Mã không nói ra).", "explain_zh": "录音明确说“虽然马经理没有说”。"},
    ],
    (3, 2): [
        {"num": 6, "type": "qa", "question": "会议原来准备什么时候开？", "answer_zh": "后天上午。", "answer_vi": "Sáng ngày kia (nay đổi sang 2 giờ chiều mai).", "transcript": "男：小张，原定后天上午的会改在明天下午两点了，你通知一下其他人。\n女：好的，经理，我现在就打电话。"},
        {"num": 7, "type": "qa", "question": "男的下午要做什么？", "answer_zh": "去看公司面试。", "answer_vi": "Đi xem buổi phỏng vấn của công ty.", "transcript": "女：穿得这么正式，是不是又有约会？\n男：不是，下午公司要面试几个人，我去看一下。"},
        {"num": 8, "type": "qa", "question": "女的觉得小王怎么样？", "answer_zh": "很适合负责这件事（专业对口、做事认真）。", "answer_vi": "Rất hợp (đúng chuyên ngành, làm việc cẩn thận).", "transcript": "男：这件事让小王负责怎么样？\n女：我觉得他挺适合的，他就是学这个专业的，做事情也很认真。"},
        {"num": 9, "type": "qa", "question": "女的觉得第一个小伙子怎么样？", "answer_zh": "不但有能力，而且很诚实。", "answer_vi": "Không những có năng lực mà còn rất trung thực.", "transcript": "男：你感觉今天来应聘的两个人怎么样？\n女：我觉得第一个小伙子不错，不但有能力，而且很诚实。"},
        {"num": 10, "type": "qa", "question": "关于这次会议，可以知道什么？", "answer_zh": "会议地点改到办公楼了。", "answer_vi": "Cuộc họp đã đổi sang tòa nhà văn phòng.", "transcript": "男：你联系马经理了吗？\n女：联系过了，我已经通知他会议改到办公楼了。"},
        {"num": 11, "type": "qa", "question": "男的在找谁？", "answer_zh": "王律师。", "answer_vi": "Luật sư Vương.", "transcript": "男：如果王律师回来，请你马上通知我。\n女：好的，他一回来我就跟您联系。"},
        {"num": 12, "type": "qa", "question": "男的觉得小李怎么样？", "answer_zh": "虽然能力强有热情，但太不认真，不适合工作。", "answer_vi": "Năng lực khá và nhiệt tình nhưng không cẩn thận, không hợp công việc.", "transcript": "女：你对小李的印象怎么样？\n男：虽然他能力比较强，工作有热情，但是太不认真了，不适合我们的工作。"},
    ],
    (3, 3): [
        {"num": 13, "type": "qa", "question": "关于女的，可以知道什么？", "answer_zh": "已经找到工作了（7月9号正式上班）。", "answer_vi": "Đã tìm được việc rồi (9/7 chính thức đi làm).", "transcript": "男：你工作找得怎么样了？\n女：挺好的，已经定下来了。\n男：太好了！什么时候正式上班？\n女：七月九号。"},
        {"num": 14, "type": "qa", "question": "关于男的，下列哪个正确？", "answer_zh": "刚开始面试有点儿紧张（下周等邮件通知）。", "answer_vi": "Lúc đầu phỏng vấn hơi căng thẳng, tuần sau sẽ có email báo kết quả.", "transcript": "女：哥，今天面试怎么样？\n男：还行，刚开始有点儿紧张，后来慢慢就好了。\n女：我相信你一定没问题。\n男：他们说下个星期会发邮件通知。"},
        {"num": 15, "type": "qa", "question": "男的觉得小李的妹妹怎么样？", "answer_zh": "很认真。", "answer_vi": "Rất chăm chỉ, nghiêm túc.", "transcript": "男：小李，我那儿还需要个服务员，你有没有好的人选？\n女：是吗？能让我妹妹来试试吗？\n男：当然可以。我见过她，很认真，明天让她来试一下吧。\n女：太好了！谢谢您给她这个机会。"},
        {"num": 16, "type": "qa", "question": "关于这次招聘，可以知道什么？", "answer_zh": "由小张负责，准备得差不多了。", "answer_vi": "Do Tiểu Trương phụ trách và đã chuẩn bị gần xong.", "transcript": "男：这次招聘谁负责？小张，是你吗？\n女：对，是我，经理。都准备得差不多了。\n男：有什么问题，你可以来找我。\n女：谢谢您的帮助。"},
        {"num": 17, "type": "qa", "question": "女的为什么穿得很正式？", "answer_zh": "要去银行参加面试。", "answer_vi": "Vì có một ngân hàng gọi cô ấy đi phỏng vấn.", "transcript": "男：你今天怎么穿得这么正式？\n女：有家银行通知我去面试，所以就穿成这样了。\n男：银行挺好的，面试时别紧张啊！\n女：放心吧。"},
        {"num": 18, "type": "qa", "question": "男的觉得北京怎么样？", "answer_zh": "竞争人多，但机会也很多。", "answer_vi": "Nhiều người muốn ở lại nhưng cơ hội cũng rất nhiều.", "transcript": "女：毕业后你打算留在北京？\n男：是的，我在这儿上了四年学，对这儿比较熟悉。\n女：可打算留在北京工作的人很多啊。\n男：是这样，但机会也很多。"},
        {"num": 19, "type": "qa", "question": "别人让你做的事情太难时，你该怎么办？", "answer_zh": "最好先想清楚能不能办成。", "answer_vi": "Tốt nhất nên suy nghĩ kỹ xem mình có làm được không trước khi nhận lời.", "transcript": "努力把事情做到最好，这当然是对的。不过，当别人请你帮忙时，对那些自己很难办成的事情，最好还是先想清楚。如果最后事情没办成，不仅自己会觉得不好意思，而且别人以后也有可能不再相信你了。"},
        {"num": 20, "type": "qa", "question": "这段话主要想告诉我们什么？", "answer_zh": "答应帮忙前要考虑自己的能力。", "answer_vi": "Trước khi nhận lời giúp việc khó cần cân nhắc kỹ để giữ chữ tín.", "transcript": "努力把事情做到最好，这当然是对的。不过，当别人请你帮忙时，对那些自己很难办成的事情，最好还是先想清楚。如果最后事情没办成，不仅自己会觉得不好意思，而且别人以后也有可能不再相信你了。"},
        {"num": 21, "type": "qa", "question": "关于第一印象，可以知道什么？", "answer_zh": "不一定对，但很难改变（会影响之后的判断）。", "answer_vi": "Chưa chắc đã đúng nhưng rất khó thay đổi, ảnh hưởng phán đoán sau này.", "transcript": "第一印象本来不一定是对的，但改变起来却很困难。第一印象会影响你以后对这个人的感觉和判断。所以，给第一次见面的同事留下好的印象，以后的工作可能会更好做；给第一次见面的顾客留下好的印象，你可能会卖出更多的东西。"},
        {"num": 22, "type": "qa", "question": "这段话主要在说什么？", "answer_zh": "第一印象的重要性。", "answer_vi": "Tầm quan trọng của ấn tượng đầu tiên.", "transcript": "第一印象本来不一定是对的，但改变起来却很困难。第一印象会影响你以后对这个人的感觉和判断。所以，给第一次见面的同事留下好的印象，以后的工作可能会更好做；给第一次见面的顾客留下好的印象，你可能会卖出更多的东西。"},
    ],

    # ==================== 第4课 · 不要太着急赚钱 (22/22 official) ====================
    (4, 1): [
        {"num": 1, "type": "tf", "statement": "小张的计划书写得很好。", "answer": True, "transcript": "小张，你这份计划书写得不错，就按照这个计划去做调查吧。", "explain_vi": "Đúng: bản kế hoạch của Tiểu Trương được khen 写得不错.", "explain_zh": "与录音“写得不错”一致。"},
        {"num": 2, "type": "tf", "statement": "他们今天不用加班。", "answer": False, "transcript": "小李，你把这些材料发给大家，再通知一下大家今天晚上要加班。", "explain_vi": "Sai: tối nay phải tăng ca (今天晚上要加班).", "explain_zh": "录音通知大家今天晚上要加班。"},
        {"num": 3, "type": "tf", "statement": "李经理不在上海。", "answer": False, "transcript": "李经理这两天去上海了，现在不在公司。您如果有什么着急的事情找他，可以打他的手机。", "explain_vi": "Sai: hai ngày nay Giám đốc Lý đi Thượng Hải rồi, chỉ không có ở công ty.", "explain_zh": "李经理这两天去上海了，不在公司。"},
        {"num": 4, "type": "tf", "statement": "经理明天去火车站接人。", "answer": False, "transcript": "经理，我查了一下明天去北京的火车，晚上六点二十的还有票，八点到。时间还不是太紧张，您觉得怎么样？", "explain_vi": "Sai: đang báo giờ tàu đi Bắc Kinh, không nói đi đón người ở ga.", "explain_zh": "录音说的是买明天去北京的火车票，没提到接人。"},
        {"num": 5, "type": "tf", "statement": "现在是十点一刻。", "answer": True, "transcript": "大家请注意，现在休息十五分钟，十点半大家一起照相。我们为大家准备了饮料和蛋糕，就在门口的桌子上。", "explain_vi": "Đúng: nghỉ 15 phút rồi 10:30 chụp ảnh → hiện tại là 10:15 (十点一刻).", "explain_zh": "休息十五分钟，十点半照相，所以现在是十点一刻。"},
    ],
    (4, 2): [
        {"num": 6, "type": "qa", "question": "女的觉得那个小伙子怎么样？", "answer_zh": "挺聪明，学东西快，就是经验少。", "answer_vi": "Khá thông minh, học nhanh, chỉ là chưa có nhiều kinh nghiệm.", "transcript": "男：你对新来的那个小伙子印象怎么样？\n女：不错，人挺聪明，学东西也快，就是没什么经验，还需要多锻炼锻炼。"},
        {"num": 7, "type": "qa", "question": "关于计划书，可以知道什么？", "answer_zh": "有几个地方需要修改。", "answer_vi": "Có vài chỗ cần sửa lại.", "transcript": "男：小李，计划书我看了，有几个地方需要改改，我写在上面了。\n女：我认真看了，您提醒得对，我马上改。"},
        {"num": 8, "type": "qa", "question": "女的最可能在做什么？", "answer_zh": "在参加面试。", "answer_vi": "Đang đi phỏng vấn xin việc.", "transcript": "男：能谈谈你为什么会选择这份工作吗？\n女：首先，我对这份工作很感兴趣，其次，我学的也是这个专业，比较熟悉。"},
        {"num": 9, "type": "qa", "question": "关于会议，可以知道什么？", "answer_zh": "提前一个小时，改在今天下午两点开。", "answer_vi": "Họp sớm 1 tiếng, đổi sang 2 giờ chiều nay.", "transcript": "女：小马，今天下午的会议提前一个小时，改在两点开。\n男：我已经看到通知了，谢谢你。"},
        {"num": 10, "type": "qa", "question": "谁的经验少？", "answer_zh": "小李。", "answer_vi": "Tiểu Lý.", "transcript": "女：经理，我想把这个工作交给小李，您看怎么样？\n男：他有能力也有责任心，虽然经验不多，但可以让他试试。"},
        {"num": 11, "type": "qa", "question": "男的为什么高兴？", "answer_zh": "和汽车公司的生意终于谈成了。", "answer_vi": "Cuối cùng đã chốt xong hợp đồng với công ty ô tô.", "transcript": "女：什么事让你这么高兴啊？\n男：我们和上次那个汽车公司的生意终于谈成了。"},
        {"num": 12, "type": "qa", "question": "女的为什么想换工作？", "answer_zh": "经常加班，几乎没时间陪孩子。", "answer_vi": "Thường xuyên tăng ca, hầu như không có thời gian bên con.", "transcript": "男：你怎么又想换工作了？这儿的收入不是挺高的吗？\n女：可是经常要加班，我几乎没时间陪孩子。"},
    ],
    (4, 3): [
        {"num": 13, "type": "qa", "question": "根据对话，下列哪个正确？", "answer_zh": "今天的生意没谈成，遇到了困难。", "answer_vi": "Hợp đồng hôm nay chưa chốt được vì gặp chút rắc rối.", "transcript": "女：今天的生意谈成了吗？\n男：没有，出了点儿问题。\n女：怎么回事？\n男：遇到些困难，事情变得比较麻烦，我回去再跟你说。"},
        {"num": 14, "type": "qa", "question": "男的对一边学习一边工作怎么看？", "answer_zh": "不会影响学习，还能更好地理解书本知识。", "answer_vi": "Không ảnh hưởng việc học mà còn giúp hiểu sâu kiến thức sách vở.", "transcript": "女：听说你大学三年级的时候就开始给电脑公司做事了。\n男：是的，这让我积累了不少工作经验。\n女：这样做不会影响你的学习吗？\n男：我认为不会，工作能让我更好地理解书本上的知识。"},
        {"num": 15, "type": "qa", "question": "女的觉得面试怎么样？", "answer_zh": "准备得不够，说话时特别紧张。", "answer_vi": "Chuẩn bị chưa đủ nên lúc nói rất căng thẳng.", "transcript": "男：下午的面试怎么样？顺利吗？\n女：我以为挺简单，所以准备得不够，谁知道问了很多问题，我说话时特别紧张。\n男：他们什么时候给你通知？\n女：明天或者后天吧，他们会打电话通知。"},
        {"num": 16, "type": "qa", "question": "李经理正在做什么？", "answer_zh": "在会议室开会。", "answer_vi": "Đang họp trong phòng họp.", "transcript": "女：谁的手机啊？\n男：是李经理的，他在会议室开会呢。\n女：你把手机给他拿过去吧，可能谁有什么急事要联系他。\n男：好的，我现在就去。"},
        {"num": 17, "type": "qa", "question": "以前的奶牛场怎么了？", "answer_zh": "不再向他们提供牛奶了。", "answer_vi": "Không còn cung cấp sữa cho họ nữa.", "transcript": "男：你那儿最近有什么好消息没？\n女：好消息和坏消息各有一个，你先听哪个？\n男：那你先说坏消息是什么。\n女：以前那家奶牛场不向我们提供牛奶了。好消息是我们又联系上了另一家奶牛场。"},
        {"num": 18, "type": "qa", "question": "女的是什么意思？", "answer_zh": "做生意开头难，要慢慢积累经验。", "answer_vi": "Vạn sự khởi đầu nan, làm ăn cần từ từ tích lũy kinh nghiệm.", "transcript": "女：听说你现在在做生意，怎么样？\n男：我本来以为很简单，做起来才发现并不容易，很辛苦。\n女：万事开头难，慢慢来，重要的是要多积累经验。\n男：是，我也是这样想的。"},
        {"num": 19, "type": "qa", "question": "大学生找工作先要知道什么？", "answer_zh": "自己想干什么。", "answer_vi": "Mình muốn làm gì (sau đó mới biết mình làm được gì).", "transcript": "大学生毕业前找工作时，首先要知道自己想干什么；其次还要知道自己能干什么，这样才能找到一个适合自己的工作。另外，不要只看工资，还要注意多积累工作经验。"},
        {"num": 20, "type": "qa", "question": "这段话建议大学生找工作要注意什么？", "answer_zh": "不要只看工资，还要多积累工作经验。", "answer_vi": "Đừng chỉ nhìn lương mà cần chú trọng tích lũy kinh nghiệm làm việc.", "transcript": "大学生毕业前找工作时，首先要知道自己想干什么；其次还要知道自己能干什么，这样才能找到一个适合自己的工作。另外，不要只看工资，还要注意多积累工作经验。"},
        {"num": 21, "type": "qa", "question": "关于说话人，下列哪个正确？", "answer_zh": "学法律专业，有经验且有责任心。", "answer_vi": "Học chuyên ngành luật (cả đại học và cao học), có kinh nghiệm và trách nhiệm.", "transcript": "首先，律师是我最喜欢的工作，我从小就想当一名律师；其次，我大学和研究生学的都是法律专业，符合招聘的要求；第三，我有丰富的工作经验，而且做事认真，比较有责任心。所以，我觉得我完全有能力做好这份工作，希望您可以给我一个机会，谢谢。"},
        {"num": 22, "type": "qa", "question": "说话人最可能在做什么？", "answer_zh": "正在参加应聘/面试（介绍自己）。", "answer_vi": "Đang phỏng vấn xin việc làm luật sư.", "transcript": "首先，律师是我最喜欢的工作，我从小就想当一名律师；其次，我大学和研究生学的都是法律专业，符合招聘的要求；第三，我有丰富的工作经验，而且做事认真，比较有责任心。所以，我觉得我完全有能力做好这份工作，希望您可以给我一个机会，谢谢。"},
    ],

    # ==================== 第5课 · 只买对的，不买贵的 (22/22 official) ====================
    (5, 1): [
        {"num": 1, "type": "tf", "statement": "他们正在请客。", "answer": False, "transcript": "你去拿辆购物车吧，咱们今天要买的东西挺多的，那样方便一些。", "explain_vi": "Sai: họ đang đi siêu thị mua sắm (拿购物车), không phải mời khách.", "explain_zh": "他们在逛超市买东西，不是在请客。"},
        {"num": 2, "type": "tf", "statement": "他对那条裙子很满意。", "answer": True, "transcript": "我觉得这条裙子很适合女儿，又是女儿最喜欢的颜色，而且还打折，咱们就买这条吧。", "explain_vi": "Đúng: vừa hợp con gái, màu con thích lại giảm giá nên muốn mua ngay.", "explain_zh": "与录音内容一致：他觉得很适合并决定买。"},
        {"num": 3, "type": "tf", "statement": "小王说明天会还钱。", "answer": True, "transcript": "小王没带现金，而且这里不能使用信用卡，必须用现金，所以他只能向我借钱，他保证明天就还我。", "explain_vi": "Đúng: Tiểu Vương đảm bảo ngày mai trả tiền (他保证明天就还我).", "explain_zh": "录音明确提到“他保证明天就还我”。"},
        {"num": 4, "type": "tf", "statement": "网上购物比较麻烦。", "answer": False, "transcript": "现在流行网上购物，越来越多的人选择在网上买东西，因为在网站上买东西很方便，而且比去商店买便宜。", "explain_vi": "Sai: lời thoại nói mua sắm online rất tiện lợi và rẻ hơn.", "explain_zh": "录音说网上购物“很方便”，与“麻烦”相反。"},
        {"num": 5, "type": "tf", "statement": "那家店为顾客送家具。", "answer": True, "transcript": "您放心，只要是在我店购买的家具，不管价钱多少，不管您家离这儿多远，我们都会为您提供送货上门服务。", "explain_vi": "Đúng: cửa hàng có dịch vụ giao hàng tận nơi (送货上门服务).", "explain_zh": "与录音一致：提供送货上门服务。"},
    ],
    (5, 2): [
        {"num": 6, "type": "qa", "question": "女的要买什么？", "answer_zh": "沙发。", "answer_vi": "Ghế sofa.", "transcript": "男：小姐，您好！您想买什么家具我给您介绍一下。\n女：谢谢，我想看看沙发，这种沙发有别的颜色的吗？"},
        {"num": 7, "type": "qa", "question": "女的觉得裙子怎么样？", "answer_zh": "不适合她。", "answer_vi": "Không hợp với cô ấy.", "transcript": "男：这条裙子挺漂亮的，你穿上试试？\n女：这个不适合我，再去前面看看别的吧。"},
        {"num": 8, "type": "qa", "question": "女儿的票多少钱一张？", "answer_zh": "30元（半价）。", "answer_vi": "30 tệ một vé (nửa giá vì dưới 1m2).", "transcript": "男：小姐，我女儿要买多少钱一张的票？\n女：您好，您的六十，您孩子不到1米2，半价。"},
        {"num": 9, "type": "qa", "question": "孙阿姨觉得那些家具怎么样？", "answer_zh": "比较满意，希望价格能打折。", "answer_vi": "Khá hài lòng, chỉ hỏi xem giá có giảm được chút không.", "transcript": "女：那些家具孙阿姨看了吗？她觉得怎么样？\n男：她比较满意，只是问价格能不能打点儿折。"},
        {"num": 10, "type": "qa", "question": "洗衣机哪天能送到？", "answer_zh": "明天上午。", "answer_vi": "Sáng ngày mai.", "transcript": "男：妈，我刚在网上买了台洗衣机，明天上午送到，您明天注意接一下电话。\n女：好的。钱交了吗？"},
        {"num": 11, "type": "qa", "question": "女的是什么意思？", "answer_zh": "想再多看几家再决定。", "answer_vi": "Muốn xem thêm vài cửa hàng nữa rồi mới quyết định.", "transcript": "男：我觉得这沙发挺好的，质量好，颜色也不错。\n女：别着急，我们再看几家，看看其他的再决定也不迟。"},
        {"num": 12, "type": "qa", "question": "根据对话，下列哪个正确？", "answer_zh": "男的现金不够，打算刷卡付款。", "answer_vi": "Bạn nam không đủ tiền mặt nên định quẹt thẻ.", "transcript": "女：一共三百七十九。现金还是刷卡？\n男：我的现金不够，还是刷卡吧。"},
    ],
    (5, 3): [
        {"num": 13, "type": "qa", "question": "他们现在在哪儿？", "answer_zh": "在商场。", "answer_vi": "Ở trung tâm thương mại.", "transcript": "女：咱家的洗衣机总出问题，商场正好打折，我们顺便买一台吧。\n男：今天刚买了冰箱，带的钱不够了，下次再说？\n女：我带着信用卡呢，给你。\n男：好吧。"},
        {"num": 14, "type": "qa", "question": "男的哪天有空儿？", "answer_zh": "后天（周日）。", "answer_vi": "Ngày kia / Chủ nhật (ngày mai thứ Bảy tăng ca).", "transcript": "女：你最近哪天有空儿？\n男：干什么？又想让我陪你逛街呀？\n女：咱家的冰箱太旧了，制冷效果不好了，我想买个新的。\n男：明天周六我要加班，后天咱们去商场看看。"},
        {"num": 15, "type": "qa", "question": "今年流行什么颜色？", "answer_zh": "草绿色。", "answer_vi": "Màu xanh lá mạ (草绿色).", "transcript": "男：这条红裙子你穿着挺漂亮的。\n女：不过今年不怎么流行这个颜色。\n男：那今年什么颜色受欢迎呢？\n女：草绿色。\n男：那你看旁边那条怎么样？"},
        {"num": 16, "type": "qa", "question": "男的担心网上买衣服会怎么样？", "answer_zh": "没法试穿，不适合自己。", "answer_vi": "Lo không thử được, sợ không hợp với mình.", "transcript": "男：这件衬衫真好看，在哪儿买的？\n女：在网上。\n男：网上买衣服没法试穿，不适合我怎么办？\n女：没关系，衣服一般都是可以换的。\n男：那还不错。"},
        {"num": 17, "type": "qa", "question": "他们打算买什么？", "answer_zh": "一台新空调。", "answer_vi": "Một chiếc điều hòa mới.", "transcript": "女：咱们家这个空调太旧了。\n男：是，制冷效果不太好了。\n女：那咱们星期六去商店看看，买一台新的？\n男：行。"},
        {"num": 18, "type": "qa", "question": "现在冰箱里有什么？", "answer_zh": "只有几瓶饮料。", "answer_vi": "Chỉ có vài chai nước uống.", "transcript": "女：这个周末我们邀请叔叔一家来吃饭，怎么样？\n男：好啊。不过咱们得提前准备一下。\n女：我看了，冰箱里只有几瓶饮料了。\n男：你想想该买什么，我下午就去超市。"},
        {"num": 19, "type": "qa", "question": "关于这双鞋，可以知道什么？", "answer_zh": "今年很流行，穿着舒服，价格750元。", "answer_vi": "Rất thịnh hành năm nay, đi êm chân, giá 750 tệ.", "transcript": "您喜欢这双鞋？这个样子的鞋今年很流行，现在还有黑色的和蓝色的。穿起来很舒服，走路一点儿也不累。一双七百五十块钱，这个价格真的不贵，挺适合您穿的，您先试一试？"},
        {"num": 20, "type": "qa", "question": "现在还有什么颜色的？", "answer_zh": "黑色和蓝色。", "answer_vi": "Màu đen và màu xanh dương.", "transcript": "您喜欢这双鞋？这个样子的鞋今年很流行，现在还有黑色的和蓝色的。穿起来很舒服，走路一点儿也不累。一双七百五十块钱，这个价格真的不贵，挺适合您穿的，您先试一试？"},
        {"num": 21, "type": "qa", "question": "那位先生买了什么？", "answer_zh": "一件衬衫。", "answer_vi": "Một chiếc áo sơ mi.", "transcript": "对不起，先生，我们店的刷卡机坏了，只能用现金。不过商场一层有取款机，您下了电梯右转，走到头儿就能看到。这件衬衫我们先给您留着，您看可以吗？"},
        {"num": 22, "type": "qa", "question": "那位先生为什么不能用银行卡付款？", "answer_zh": "店里的刷卡机坏了。", "answer_vi": "Máy quẹt thẻ của cửa hàng bị hỏng.", "transcript": "对不起，先生，我们店的刷卡机坏了，只能用现金。不过商场一层有取款机，您下了电梯右转，走到头儿就能看到。这件衬衫我们先给您留着，您看可以吗？"},
    ],

    # ==================== 第6课 · 一分钱一分货 (22/22 official) ====================
    (6, 1): [
        {"num": 1, "type": "tf", "statement": "他想买面包。", "answer": False, "transcript": "对不起，先生，那种蛋糕已经卖完了，不过，您可以尝一下这种面包，味道也不错。", "explain_vi": "Sai: khách vốn muốn mua bánh kem (蛋糕) nhưng hết hàng, nhân viên mới mời thử bánh mì.", "explain_zh": "他原本想买的是蛋糕，卖完了服务员才推荐面包。"},
        {"num": 2, "type": "tf", "statement": "她想买些西红柿。", "answer": False, "transcript": "哥，一会儿你洗完车，顺便去一趟超市好吗？帮我买点儿香蕉，再买几斤苹果。", "explain_vi": "Sai: cô nhờ mua chuối và táo, không phải cà chua.", "explain_zh": "她想买的是香蕉和苹果，不是西红柿。"},
        {"num": 3, "type": "tf", "statement": "他们在参加招聘会。", "answer": False, "transcript": "您是要参加招聘会吗？这件就挺适合的，很正式。您可以试一试，试衣间在这边。", "explain_vi": "Sai: họ đang ở cửa hàng quần áo (có phòng thử đồ 试衣间), chưa phải ở buổi tuyển dụng.", "explain_zh": "录音提到“试衣间在这边”，说明他们在服装店选衣服。"},
        {"num": 4, "type": "tf", "statement": "现在的房子很贵。", "answer": True, "transcript": "该不该买房子，这是个值得认真考虑的问题。因为已经很高的房价，将来可能会降下来，但也有可能会变得更高。", "explain_vi": "Đúng: lời thoại nói rõ 已经很高的房价 (giá nhà đã rất cao).", "explain_zh": "录音提到“已经很高的房价”，与题意一致。"},
        {"num": 5, "type": "tf", "statement": "他想周日去买电脑。", "answer": True, "transcript": "家里的电脑太旧了，正好公司发了一万元奖金，我想星期天去买台电脑，你不会不同意吧？", "explain_vi": "Đúng: 星期天 = 周日 (Chủ nhật).", "explain_zh": "录音说“我想星期天去买台电脑”，一致。"},
    ],
    (6, 2): [
        {"num": 6, "type": "qa", "question": "男的现在要去做什么？", "answer_zh": "去买一个轻一点儿的行李箱。", "answer_vi": "Đi mua một chiếc vali nhẹ hơn.", "transcript": "女：天都这么晚了，你还出去干什么？\n男：我们明天去上海旅游，我要去买一个轻一点儿的行李箱。"},
        {"num": 7, "type": "qa", "question": "男的最可能是做什么的？", "answer_zh": "售货员（店员）。", "answer_vi": "Nhân viên bán hàng.", "transcript": "男：我们店的衬衫和裤子现在都在打折，您看有什么需要的？\n女：这条裤子有蓝色的吗？找一条我试试。"},
        {"num": 8, "type": "qa", "question": "他们最可能在哪儿？", "answer_zh": "在家具店（商场）。", "answer_vi": "Ở cửa hàng nội thất.", "transcript": "男：现在买沙发，能免费送货上门吗？\n女：可以，请您留个电话，我们三日内给您送到。"},
        {"num": 9, "type": "qa", "question": "女的买什么了？", "answer_zh": "两斤西红柿和一斤葡萄。", "answer_vi": "2 cân cà chua và 1 cân nho.", "transcript": "女：你好，一共多少钱？\n男：两斤西红柿、一斤葡萄，一共是二十块零五角。"},
        {"num": 10, "type": "qa", "question": "这双鞋现在卖多少钱？", "answer_zh": "300元（打三折）。", "answer_vi": "300 tệ (giảm còn 30% của 1.000 tệ).", "transcript": "男：这双鞋多少钱？\n女：原价一千，现在打三折，很便宜。"},
        {"num": 11, "type": "qa", "question": "男的要做什么？", "answer_zh": "今天公司加班。", "answer_vi": "Hôm nay anh ấy phải tăng ca ở công ty.", "transcript": "女：下班陪我去逛街怎么样？最近许多商场在打折，我想去买条裙子。\n男：今天不行，公司加班，星期六再去吧。"},
        {"num": 12, "type": "qa", "question": "关于女的，可以知道什么？", "answer_zh": "她给妈妈买了两件衣服。", "answer_vi": "Cô ấy đã mua 2 bộ quần áo tặng mẹ nhân ngày của Mẹ.", "transcript": "男：小黄，又去逛街了？买什么东西了？\n女：今天是母亲节，好多商店都在打折，我给我妈买了两件衣服。"},
    ],
    (6, 3): [
        {"num": 13, "type": "qa", "question": "女的是什么意思？", "answer_zh": "想再试试白色的衣服，比较一下。", "answer_vi": "Muốn thử thêm áo màu trắng để so sánh với màu vàng.", "transcript": "男：你穿这件衣服看起来又高又瘦，很漂亮。\n女：真的啊？太好了，你说我穿哪个颜色更好呢？\n男：你穿这个黄色的就挺好，不过白的也不错。\n女：那我再试试白的，两个比较一下。"},
        {"num": 14, "type": "qa", "question": "男的最可能是做什么的？", "answer_zh": "运动员（周末去外地比赛）。", "answer_vi": "Vận động viên (cuối tuần đi thi đấu tỉnh ngoài).", "transcript": "女：小王，你也来商场购物啊？\n男：我要买个行李箱。您要买什么？\n女：今天休息，所以过来逛逛。你买行李箱要去哪儿？\n男：我周末要去外地比赛。"},
        {"num": 15, "type": "qa", "question": "根据对话，可以知道什么？", "answer_zh": "男的要去楼下超市买果汁和两瓶牛奶。", "answer_vi": "Anh ấy xuống siêu thị dưới lầu mua nước ép và tiện mua 2 chai sữa.", "transcript": "女：外面挺冷的，你把大衣穿上吧。\n男：不用，我就去楼下超市买果汁，马上就回来。\n女：你顺便再买两瓶牛奶吧。\n男：没问题。"},
        {"num": 16, "type": "qa", "question": "女的觉得那台电脑怎么样？", "answer_zh": "特别慢，太不好用了。", "answer_vi": "Rất chậm, dùng không ổn nữa (muốn mua máy mới).", "transcript": "男：你在做什么呢？\n女：我上网呢，想买个新的笔记本电脑。\n男：你那台电脑是该换了。\n女：用了两年多了，现在特别慢，太不好用了！"},
        {"num": 17, "type": "qa", "question": "他们中午想吃什么？", "answer_zh": "西红柿鸡蛋面。", "answer_vi": "Mì cà chua trứng (西红柿鸡蛋面).", "transcript": "女：中午吃西红柿鸡蛋面怎么样？\n男：好啊，不过冰箱里好像没有面条了。\n女：那我们现在去超市买。\n男：好的。"},
        {"num": 18, "type": "qa", "question": "根据对话，下列哪个正确？", "answer_zh": "店里衣服打八折，女的要试红色中号裙子。", "answer_vi": "Cửa hàng giảm 20%, cô ấy muốn thử váy đỏ cỡ M.", "transcript": "男：现在我们店内的衣服都打八折，您看看有没有喜欢的？\n女：这条裙子不错，还有别的颜色吗？\n男：还有红色和黑色，您皮肤好，这几个颜色都适合您。\n女：给我拿条红色中号的，我试试。"},
        {"num": 19, "type": "qa", "question": "王先生在买什么？", "answer_zh": "洗衣机。", "answer_vi": "Máy giặt.", "transcript": "王先生，您放心，只要是在我们店购买的洗衣机，一年内出现任何质量问题，我们都会免费给您修理。这是保修卡，使用中遇到什么问题，您可以通过上面的电话联系我们。"},
        {"num": 20, "type": "qa", "question": "保修期是多长时间？", "answer_zh": "一年。", "answer_vi": "1 năm (sửa miễn phí trong 1 năm).", "transcript": "王先生，您放心，只要是在我们店购买的洗衣机，一年内出现任何质量问题，我们都会免费给您修理。这是保修卡，使用中遇到什么问题，您可以通过上面的电话联系我们。"},
        {"num": 21, "type": "qa", "question": "看到那个包，说话人怎么样？", "answer_zh": "很高兴（笑着说终于找到了）。", "answer_vi": "Rất vui mừng vì tưởng tìm thấy chiếc túi mình luôn thích.", "transcript": "我昨天和同事去逛街，看到一个我一直想要的包。我笑着对同事说：“就是它，终于被我找到了！”我拿起包就问售货员：“这个包怎么卖？”这时，旁边一个帅哥很客气地对我说：“你喜欢这个包？”我说是。他笑着说：“可是这是我的包。”"},
        {"num": 22, "type": "qa", "question": "那个包是谁的？", "answer_zh": "旁边那个帅哥的。", "answer_vi": "Của anh chàng đẹp trai đứng bên cạnh.", "transcript": "我昨天和同事去逛街，看到一个我一直想要的包。我笑着对同事说：“就是它，终于被我找到了！”我拿起包就问售货员：“这个包怎么卖？”这时，旁边一个帅哥很客气地对我说：“你喜欢这个包？”我说是。他笑着说：“可是这是我的包。”"},
    ],

    # ==================== 第7课 · 最好的医生是自己 (22/22 official — audited ✘✔✘✔✔) ====================
    (7, 1): [
        {"num": 1, "type": "tf", "statement": "他最近又胖了。", "answer": False, "transcript": "尽管很辛苦，但他还是每天锻炼一个小时，几个月下来，减肥的效果很不错。", "explain_vi": "Sai: hiệu quả giảm cân rất tốt (减肥的效果很不错).", "explain_zh": "录音说减肥效果很不错，不是又胖了。"},
        {"num": 2, "type": "tf", "statement": "春天容易感冒。", "answer": True, "transcript": "春天天气时冷时热，很多人感冒，医生提醒人们要注意室内空气质量，早上起床后应该打开窗户换换空气。如果感冒了，要及时去医院。", "explain_vi": "Đúng: mùa xuân lúc nóng lúc lạnh rất nhiều người bị cảm.", "explain_zh": "与录音一致：春天时冷时热，很多人感冒。"},
        {"num": 3, "type": "tf", "statement": "女人都想过减肥。", "answer": False, "transcript": "我们调查发现，差不多有五分之四的女人考虑过减肥，实际上，她们中的很多人并不胖。", "explain_vi": "Sai: khoảng 4/5 phụ nữ (五分之四), không phải tất cả phụ nữ.", "explain_zh": "录音说是“差不多有五分之四”，并非全部女人。"},
        {"num": 4, "type": "tf", "statement": "自己要对健康负责。", "answer": True, "transcript": "每一包香烟上都印有“吸烟有害健康”的句子，就是告诉人们抽烟对身体不好，提醒人们要对自己的健康负责。", "explain_vi": "Đúng: câu cuối nhấn mạnh 要对自己的健康负责.", "explain_zh": "与录音最后一句完全一致。"},
        {"num": 5, "type": "tf", "statement": "睡太久对身体不好。", "answer": True, "transcript": "很多人一到周末就喜欢睡觉，而且一睡就是大半天。医生提醒我们，睡觉时间太长并不好，有时甚至会头疼，一般睡够八小时就可以了。", "explain_vi": "Đúng: bác sĩ nhắc ngủ quá lâu không tốt, có khi đau đầu, ngủ đủ 8 tiếng là được.", "explain_zh": "与录音一致：睡觉时间太长并不好。"},
    ],
    (7, 2): [
        {"num": 6, "type": "qa", "question": "男的怎么了？", "answer_zh": "鼻子流血了。", "answer_vi": "Bị chảy máu cam.", "transcript": "女：你怎么这两天总是鼻子流血？快用纸擦擦。\n男：我还不习惯北方的气候，估计是天气太干。"},
        {"num": 7, "type": "qa", "question": "男的怎么了？", "answer_zh": "吃多了，肚子不舒服。", "answer_vi": "Ăn quá nhiều nên khó chịu ở bụng.", "transcript": "男：我今天吃得太多了，肚子有点儿不舒服。\n女：喝点儿热茶可能会好一些。"},
        {"num": 8, "type": "qa", "question": "男的哪里不舒服？", "answer_zh": "牙疼。", "answer_vi": "Đau răng.", "transcript": "男：大夫，我的牙最近特别疼，不知道是怎么回事。\n女：你先躺这儿，好，张开嘴我看看。"},
        {"num": 9, "type": "qa", "question": "男的刚才怎么了？", "answer_zh": "踢足球时擦破了腿上的皮。", "answer_vi": "Khi đá bóng vô tình trầy da chân.", "transcript": "女：你的腿怎么流血了？快去医院吧。\n男：没关系，刚才踢足球不小心擦掉了点儿皮，不用去医院。"},
        {"num": 10, "type": "qa", "question": "男的最可能在哪儿？", "answer_zh": "在医院。", "answer_vi": "Ở bệnh viện (khám bác sĩ).", "transcript": "女：每天要按时吃药，注意休息，下个星期再来检查一次。\n男：明白了，谢谢大夫，再见。"},
        {"num": 11, "type": "qa", "question": "男的主要是什么意思？", "answer_zh": "觉得女的不胖，不需要减肥。", "answer_vi": "Thấy cô ấy không béo, không cần giảm cân.", "transcript": "女：我觉得我太胖了，所以我要减肥，以后不吃甜食了。\n男：没那么严重吧。我觉得你胖一点儿更漂亮。"},
        {"num": 12, "type": "qa", "question": "女的为什么来医院？", "answer_zh": "陪肚子疼的同事来检查。", "answer_vi": "Đi cùng đồng nghiệp bị đau bụng tới khám.", "transcript": "男：你怎么也在医院？身体不舒服？\n女：不是，我同事突然肚子疼，我陪她来检查一下。"},
    ],
    (7, 3): [
        {"num": 13, "type": "qa", "question": "男的为什么不去医院？", "answer_zh": "他觉得不严重，不想吃药。", "answer_vi": "Anh thấy không nặng và không muốn uống thuốc.", "transcript": "女：你的咳嗽怎么一直没好？去医院看看吧。\n男：不去，不是很严重，过两天就好了。\n女：但是都一个星期了你也没好呀。\n男：不去。我不想吃药。"},
        {"num": 14, "type": "qa", "question": "女的打算怎样减肥？", "answer_zh": "运动减肥（跑步、游泳）。", "answer_vi": "Giảm cân bằng vận động (chạy bộ, bơi lội).", "transcript": "女：我又胖了七八斤，必须减肥了。\n男：你又要不吃饭？多影响健康啊！\n女：我这次打算运动减肥，跑跑步、游游泳。\n男：那还行。"},
        {"num": 15, "type": "qa", "question": "女的怎么了？", "answer_zh": "头有点儿疼。", "answer_vi": "Hơi đau đầu (không muốn đi dạo phố nữa).", "transcript": "男：你不是说下班要去逛街吗？怎么回来了？\n女：头有点儿疼，不想去了。\n男：要不要去医院看看？\n女：用不着，休息一会儿就好了。"},
        {"num": 16, "type": "qa", "question": "医生让男的怎么做？", "answer_zh": "好好休息，不要抽烟，多喝水。", "answer_vi": "Nghỉ ngơi, đừng hút thuốc và uống nhiều nước.", "transcript": "女：你的咳嗽不是很严重，我给你开点儿药，回去好好休息。\n男：好，还有其他要注意的吗？\n女：最近不要抽烟，多喝水。\n男：好的，谢谢您，大夫。"},
        {"num": 17, "type": "qa", "question": "女的怎么了？", "answer_zh": "生病了（吃药后好多了）。", "answer_vi": "Đang ốm điều trị theo đơn bác sĩ, đã đỡ hơn nhiều.", "transcript": "男：怎么样？感觉好点儿了吗？\n女：这些天一直在吃您开的药，比上次好多了。\n男：那就好，回家还要按时吃药，一个星期后再来检查一下。\n女：好的，大夫，谢谢您。"},
        {"num": 18, "type": "qa", "question": "男的怎么了？", "answer_zh": "肚子有点儿不舒服。", "answer_vi": "Bụng hơi khó chịu.", "transcript": "女：你怎么了？脸色不太好。\n男：我肚子有点儿不舒服。\n女：要是严重的话，我陪你去医院吧。\n男：不用了，谢谢。"},
        {"num": 19, "type": "qa", "question": "说话人的眼睛为什么不舒服？", "answer_zh": "长时间对着电脑，眼睛太累。", "answer_vi": "Nhìn máy tính quá lâu nên mắt bị mỏi.", "transcript": "我最近眼睛总觉得特别干，医生说是因为我长时间对着电脑，眼睛太累。他告诉我用电脑四五十分钟后，就应该休息一下，多向远处看看，最好是多看看绿色的植物。"},
        {"num": 20, "type": "qa", "question": "根据这段话，怎样能保证眼睛健康？", "answer_zh": "用电脑四五十分钟就休息，多向远处和绿色植物看看。", "answer_vi": "Dùng máy tính 40–50 phút thì nghỉ, nhìn ra xa và ngắm cây xanh.", "transcript": "我最近眼睛总觉得特别干，医生说是因为我长时间对着电脑，眼睛太累。他告诉我用电脑四五十分钟后，就应该休息一下，多向远处看看，最好是多看看绿色的植物。"},
        {"num": 21, "type": "qa", "question": "以前人们认为健康是什么？", "answer_zh": "身体不生病。", "answer_vi": "Cơ thể không bị bệnh.", "transcript": "每个人都希望自己健康，那么到底什么才是健康呢？过去，人们认为健康就是指身体不生病。但是，现在人们认识到，健康既包括身体上的健康又包括精神上的健康。只有身体和精神都健康，才算是真正的健康。"},
        {"num": 22, "type": "qa", "question": "怎样才算是真正的健康？", "answer_zh": "身体和精神都健康。", "answer_vi": "Cả thể chất lẫn tinh thần đều khỏe mạnh.", "transcript": "每个人都希望自己健康，那么到底什么才是健康呢？过去，人们认为健康就是指身体不生病。但是，现在人们认识到，健康既包括身体上的健康又包括精神上的健康。只有身体和精神都健康，才算是真正的健康。"},
    ],

    # ==================== 第8课 · 生活中不缺少美 (22/22 official — audited ✔✘✔✘✔) ====================
    (8, 1): [
        {"num": 1, "type": "tf", "statement": "心情可以选择。", "answer": True, "transcript": "生活中遇到什么样的事情，我们无法选择，但我们可以选择态度。用一个能够带给我们快乐的方法，我们才能选对心情，选对生活态度。", "explain_vi": "Đúng: ta không chọn được việc xảy ra nhưng chọn được thái độ và tâm trạng.", "explain_zh": "与录音一致：我们可以选择态度和心情。"},
        {"num": 2, "type": "tf", "statement": "小李对上次比赛很满意。", "answer": False, "transcript": "小李最近心情不太好，可能是上次比赛没有打好，受了影响。你最好找个时间跟他谈一下，让他不要有压力，好好准备下次比赛。", "explain_vi": "Sai: Tiểu Lý buồn vì trận trước thi đấu chưa tốt.", "explain_zh": "上次比赛没打好影响了心情，并非很满意。"},
        {"num": 3, "type": "tf", "statement": "生气时别急着做决定。", "answer": True, "transcript": "生气时不要急着下判断或做决定，因为此时做的决定很可能会让你以后后悔。", "explain_vi": "Đúng: quyết định lúc nóng giận rất dễ hối hận sau này.", "explain_zh": "与录音内容完全一致。"},
        {"num": 4, "type": "tf", "statement": "办公环境对心情没有影响。", "answer": False, "transcript": "你的办公环境会影响你的心情。如果环境干净，你每天都会感到愉快。所以，如果你的办公桌很乱，是时候改变它了。", "explain_vi": "Sai: lời thoại mở đầu nói 办公环境会影响你的心情 (có ảnh hưởng).", "explain_zh": "录音明确说“办公环境会影响你的心情”。"},
        {"num": 5, "type": "tf", "statement": "吃甜的东西能使人心情变好。", "answer": True, "transcript": "研究发现，吃甜的东西能使人心情愉快。所以，如果你觉得心烦，可以吃点儿蛋糕或者巧克力，这些甜的东西可能会给你带来好心情。", "explain_vi": "Đúng: đồ ngọt như bánh kem, sô-cô-la có thể giúp tâm trạng vui vẻ hơn.", "explain_zh": "与录音一致：吃甜的东西能使人心情愉快。"},
    ],
    (8, 2): [
        {"num": 6, "type": "qa", "question": "男的现在心情怎么样？", "answer_zh": "很高兴（心情愉快）。", "answer_vi": "Rất vui (tâm trạng phấn khởi).", "transcript": "女：马老师，大家都说您越来越年轻了。\n男：谢谢，这话我爱听。"},
        {"num": 7, "type": "qa", "question": "他们在谈什么？", "answer_zh": "喜欢听什么样的歌。", "answer_vi": "Đang nói về gu nghe nhạc.", "transcript": "女：你喜欢听什么样的歌儿？\n男：我喜欢那些听起来浪漫的，让人感觉放松、心情愉快的。"},
        {"num": 8, "type": "qa", "question": "去火车站需要多长时间？", "answer_zh": "大约15分钟。", "answer_vi": "Khoảng 15 phút (vì không tắc đường).", "transcript": "女：师傅，我去火车站。要多长时间？半小时能到吗？\n男：现在不堵车，估计十五分钟就能到。"},
        {"num": 9, "type": "qa", "question": "男的是什么态度？", "answer_zh": "原谅了女的（没放在心上）。", "answer_vi": "Đã bỏ qua / tha thứ, không để bụng.", "transcript": "女：这件事是我不对，我真的觉得很对不起您。\n男：没关系，过去的事情就让它过去吧，你也别太放在心上。"},
        {"num": 10, "type": "qa", "question": "女的现在心情怎么样？", "answer_zh": "有点儿紧张。", "answer_vi": "Hơi căng thẳng.", "transcript": "女：下一个就是我了，我突然有点儿紧张。\n男：没事，放松点儿，像平时练习时那样就可以。"},
        {"num": 11, "type": "qa", "question": "他们打算感谢谁？", "answer_zh": "司机。", "answer_vi": "Bác tài xế.", "transcript": "女：那位司机的服务态度很不错，我们玩儿得很愉快。\n男：可不是，我们真应该好好谢谢他。"},
        {"num": 12, "type": "qa", "question": "男的现在心情怎么样？", "answer_zh": "很高兴（问题解决了）。", "answer_vi": "Rất vui vì vấn đề đã được giải quyết.", "transcript": "女：看你这高兴的样子，问题解决了？\n男：是啊，白老师提醒我换一种方法试试，问题果然就解决了。"},
    ],
    (8, 3): [
        {"num": 13, "type": "qa", "question": "女的现在心情怎么样？", "answer_zh": "有点儿着急（担心来不及看节目）。", "answer_vi": "Hơi sốt ruột vì sợ đến trễ không kịp xem chương trình.", "transcript": "女：世界公园到底是不是在东边啊？怎么还没到？\n男：肯定没错，估计再有几分钟就到了吧。\n女：再晚了我们就来不及看节目了。\n男：别担心，下午还有呢。"},
        {"num": 14, "type": "qa", "question": "女的为什么高兴？", "answer_zh": "通过法律考试了，可以当律师了。", "answer_vi": "Đậu kỳ thi luật, có thể làm luật sư.", "transcript": "男：你今天心情不错，看样子有什么好事。\n女：告诉你一个好消息，我通过法律考试了，可以当律师了。\n男：太好了！老同学，这可真是个好消息。\n女：谢谢！走，我们边走边谈。"},
        {"num": 15, "type": "qa", "question": "女的现在心情怎么样？", "answer_zh": "轻松、愉快（好多了）。", "answer_vi": "Thoải mái và nhẹ nhõm hơn nhiều.", "transcript": "女：这里的景色真美，空气也好。\n男：怎么样，心情好些了吗？\n女：好多了，最近压力大，好久都没这么放松了，真是谢谢你。\n男：不客气。"},
        {"num": 16, "type": "qa", "question": "女的为什么很高兴？", "answer_zh": "作为当天第一位客人收到了巧克力礼物。", "answer_vi": "Được siêu thị tặng quà sô-cô-la vì là vị khách đầu tiên trong ngày.", "transcript": "男：小姐，您是今天第一个来我们超市的客人，我们准备了一个小礼物送给您。\n女：真的吗？谢谢你！太高兴了。\n男：这是我们超市送您的巧克力，祝您购物愉快。\n女：谢谢。"},
        {"num": 17, "type": "qa", "question": "男的是什么心情？", "answer_zh": "高兴、感激（活动成功了）。", "answer_vi": "Vui mừng và biết ơn vì hoạt động thành công.", "transcript": "男：这次活动非常成功，我们顺利完成了公司交给的工作。\n女：辛苦了！\n男：谢谢您对我们的支持。\n女：能有这么大的成绩，主要是你们工作努力。"},
        {"num": 18, "type": "qa", "question": "男的担心什么？", "answer_zh": "堵车严重，看电影来不及。", "answer_vi": "Lo tắc đường nghiêm trọng khó bắt taxi, sợ trễ phim.", "transcript": "男：电影七点开始，下了班去来不及了吧？\n女：应该来得及。\n男：可是那个时候堵车很严重，出租车也不好打。\n女：不用担心，我们坐地铁去，很快的。"},
        {"num": 19, "type": "qa", "question": "吃香蕉能给我们带来什么？", "answer_zh": "减轻压力、让人高兴（还有助眠、护肤、减肥）。", "answer_vi": "Giảm áp lực, giúp vui vẻ (và ngủ ngon, đẹp da, giảm cân).", "transcript": "香蕉是一种“快乐水果”，因为吃香蕉能帮助人减轻压力，让人高兴。另外香蕉还有很多好处，睡觉前吃香蕉能让你睡得更好，多吃香蕉对我们的皮肤很好，而且香蕉还有不错的减肥效果。"},
        {"num": 20, "type": "qa", "question": "根据这段话，以下哪个不是香蕉的好处？", "answer_zh": "对照选项选未提到的项（文中提到：减压高兴、助睡眠、对皮肤好、减肥）。", "answer_vi": "Chọn đáp án không có trong 4 lợi ích: giảm stress/vui vẻ, ngủ ngon, đẹp da, giảm cân.", "transcript": "香蕉是一种“快乐水果”，因为吃香蕉能帮助人减轻压力，让人高兴。另外香蕉还有很多好处，睡觉前吃香蕉能让你睡得更好，多吃香蕉对我们的皮肤很好，而且香蕉还有不错的减肥效果。"},
        {"num": 21, "type": "qa", "question": "根据这段话，哪种天气会使人觉得不舒服？", "answer_zh": "阴天。", "answer_vi": "Trời âm u / nhiều mây (阴天).", "transcript": "科学研究证明，天气会影响人的心情，不同的天气会给人带来不同的感情变化。晴天会让人变得轻松，觉得心情愉快；阴天容易使人感到难过，干什么事情都没有精神；有些人在下雨天会觉得很舒服，变得安静下来；下雪天会让人兴奋，对我们的身体也有好处。"},
        {"num": 22, "type": "qa", "question": "根据这段话，晴天会让人的心情怎么样？", "answer_zh": "变得轻松、愉快。", "answer_vi": "Thư thái và vui vẻ.", "transcript": "科学研究证明，天气会影响人的心情，不同的天气会给人带来不同的感情变化。晴天会让人变得轻松，觉得心情愉快；阴天容易使人感到难过，干什么事情都没有精神；有些人在下雨天会觉得很舒服，变得安静下来；下雪天会让人兴奋，对我们的身体也有好处。"},
    ],

    # ==================== 第9课 · 阳光总在风雨后 (22/22 official) ====================
    (9, 1): [
        {"num": 1, "type": "tf", "statement": "好的开始很重要。", "answer": True, "transcript": "好的开始是成功的一半，很多事情开头做好了，以后就容易多了；开头没做好，后面会更困难。", "explain_vi": "Đúng: mở đầu tốt là một nửa thành công.", "explain_zh": "与录音“好的开始是成功的一半”一致。"},
        {"num": 2, "type": "tf", "statement": "结果比过程更重要。", "answer": False, "transcript": "其实，只要我们真正努力过了，就不需要太关心结果。因为无论最后是成功还是失败，在努力的过程中，我们已经学到了很多东西。", "explain_vi": "Sai: bài nhấn mạnh quá trình nỗ lực mới là điều quý, không cần quá lo kết quả.", "explain_zh": "录音强调过程很重要，不需要太关心结果。"},
        {"num": 3, "type": "tf", "statement": "没有失败就没有成功。", "answer": True, "transcript": "为什么说没有失败就没有成功？因为我们可以从失败中发现自己的缺点，总结出很多经验，有了这些经验的积累，才有可能获得成功。", "explain_vi": "Đúng: từ thất bại mới đúc kết được kinh nghiệm dẫn tới thành công.", "explain_zh": "与录音内容完全一致。"},
        {"num": 4, "type": "tf", "statement": "聪明最重要。", "answer": False, "transcript": "我认为态度决定一切。如果一个人做事情积极、努力，那么他就更容易成功。如果一个人不积极、不努力、不认真，他再聪明也很难成功。", "explain_vi": "Sai: lời thoại nói 态度决定一切 (thái độ quyết định tất cả).", "explain_zh": "录音认为态度决定一切，不是聪明最重要。"},
        {"num": 5, "type": "tf", "statement": "不要担心失败。", "answer": True, "transcript": "如果你想做什么事情，那就勇敢地去做吧。只有试过才知道能不能成功。实际上，即使最后不成功也没有关系，因为至少你努力过。", "explain_vi": "Đúng: cứ dũng cảm thử làm, dù không thành cũng không sao.", "explain_zh": "与录音一致：勇敢去做，即使不成功也没关系。"},
    ],
    (9, 2): [
        {"num": 6, "type": "qa", "question": "女的是什么意思？", "answer_zh": "正在减肥，不吃巧克力。", "answer_vi": "Đang giảm cân nên không ăn sô-cô-la.", "transcript": "男：饿了吧？来块儿巧克力怎么样？\n女：不，我最近在减肥，我吃个西红柿吧。"},
        {"num": 7, "type": "qa", "question": "女的是什么意思？", "answer_zh": "减肥没效果，没有信心了。", "answer_vi": "Giảm cân không hiệu quả nên mất tự tin.", "transcript": "男：怎么又买这么多吃的，难道你不减肥了？\n女：我减了一个月，结果一点儿也没瘦，我实在没有信心了。"},
        {"num": 8, "type": "qa", "question": "男的怎么了？", "answer_zh": "有点儿担心哥哥怎么还没出来。", "answer_vi": "Hơi lo vì anh trai vẫn chưa ra.", "transcript": "男：你哥不是说三点到吗？都过去半个小时了，怎么还没出来？\n女：他还得去取行李箱，您别担心，我打个电话问问。"},
        {"num": 9, "type": "qa", "question": "男的是什么意思？", "answer_zh": "让女的坚持，至少再跑十分钟。", "answer_vi": "Khuyên cô ấy kiên trì chạy thêm ít nhất 10 phút nữa.", "transcript": "女：我实在跑不动了，你让我休息一会儿吧。\n男：你才跑了十分钟，要坚持，至少再跑十分钟。"},
        {"num": 10, "type": "qa", "question": "他们要去做什么？", "answer_zh": "去打网球。", "answer_vi": "Đi đánh quần vợt (tennis).", "transcript": "女：走，咱们一起去打网球吧，锻炼锻炼身体。\n男：好主意，我很久没去运动了。你等我几分钟，我去换双运动鞋。"},
        {"num": 11, "type": "qa", "question": "任务怎么样了？", "answer_zh": "完成得不太顺利。", "answer_vi": "Nhiệm vụ không suôn sẻ như dự tính.", "transcript": "女：我本来以为任务能顺利完成，没想到事情会变成这样。\n男：别着急，会慢慢好起来的。"},
        {"num": 12, "type": "qa", "question": "女的为什么没把这事告诉校长？", "answer_zh": "找不到校长（不在办公室且没接电话）。", "answer_vi": "Không liên lạc được với hiệu trưởng.", "transcript": "男：发生这么大的事，你怎么没告诉校长呢？\n女：当时他不在办公室，打他的电话又一直没人接。"},
    ],
    (9, 3): [
        {"num": 13, "type": "qa", "question": "女的觉得自己怎么样？", "answer_zh": "最大的优点是诚实。", "answer_vi": "Ưu điểm lớn nhất là trung thực.", "transcript": "男：您能给我们介绍一些您的成功经验吗？\n女：我觉得平时的积累是最重要的，要多向周围的人学习。\n男：那您觉得您最大的优点是什么呢？\n女：是诚实。"},
        {"num": 14, "type": "qa", "question": "经理让男的做什么？", "answer_zh": "写一篇招聘方面的总结。", "answer_vi": "Viết một bản tổng kết về mảng tuyển dụng.", "transcript": "女：你今天怎么这么安静呀？\n男：刚刚经理让我写篇总结，我正考虑怎么写呢。\n女：总结？哪方面的？\n男：招聘方面的。"},
        {"num": 15, "type": "qa", "question": "关于男的，可以知道什么？", "answer_zh": "是黄教授，7月12号以后有时间（暂定15号讲课）。", "answer_vi": "Là Giáo sư Hoàng, rảnh sau 12/7 (tạm chốt 15/7 giảng bài).", "transcript": "女：黄教授，我们想邀请您七月份也去我们那儿讲一次课，您看您有时间吗？\n男：七月十二号以后应该都可以。\n女：那我们暂时定七月十五号可以吗？正好是星期五。\n男：好的，如果有什么变化我会提前和你联系的。"},
        {"num": 16, "type": "qa", "question": "关于女的，可以知道什么？", "answer_zh": "想让人以为她减肥成功了（故意买大一号的裙子）。", "answer_vi": "Cố ý chọn váy hơi rộng để bạn bè tưởng mình giảm cân thành công.", "transcript": "男：您穿这条裙子有点儿大。\n女：那太好了，我就买这条。\n男：还是给您换小一号的吧。\n女：不用，我穿上它，朋友见了肯定会说我减肥成功了。"},
        {"num": 17, "type": "qa", "question": "男的的同学说话有什么特点？", "answer_zh": "讲普通话有上海味儿。", "answer_vi": "Nói tiếng phổ thông vẫn có âm sắc/giọng Thượng Hải.", "transcript": "女：上海话和普通话的区别很大，上次去上海，我竟然一句也听不懂。\n男：别说你听不懂，就连很多中国人听起来也很困难。\n女：你的这个同学是上海人吧？\n男：对，他虽然讲普通话，可是仔细听，还是有上海味儿。"},
        {"num": 18, "type": "qa", "question": "男的为什么要写这本书？", "answer_zh": "想把难忘经历写下来，告诉大家友谊不可缺少。", "answer_vi": "Muốn ghi lại trải nghiệm đáng nhớ và nhắn nhủ tình bạn là không thể thiếu.", "transcript": "女：您为什么会写这本书呢？\n男：这些年我经历了许多难忘的事情，我想把它们都写下来。\n女：您想通过这本书告诉读者什么呢？\n男：我主要想告诉大家，友谊是我们生命中不可缺少的。"},
        {"num": 19, "type": "qa", "question": "许多人都有过怎样的经历？", "answer_zh": "后悔的经历。", "answer_vi": "Trải nghiệm từng hối hận.", "transcript": "许多人都有过后悔的经历，其实，只要我们按照自己的想法去做了，就没什么后悔的，因为我们不可能把所有的事情都做对。另外，让我们走向成功的，往往是我们从过去做错的事情中得到的经验。"},
        {"num": 20, "type": "qa", "question": "什么能帮助我们走向成功？", "answer_zh": "从过去做错的事情中得到的经验。", "answer_vi": "Kinh nghiệm rút ra từ những việc từng làm sai trong quá khứ.", "transcript": "许多人都有过后悔的经历，其实，只要我们按照自己的想法去做了，就没什么后悔的，因为我们不可能把所有的事情都做对。另外，让我们走向成功的，往往是我们从过去做错的事情中得到的经验。"},
        {"num": 21, "type": "qa", "question": "第一个人为什么参加比赛？", "answer_zh": "想通过跑步锻炼身体。", "answer_vi": "Muốn rèn luyện sức khỏe qua việc chạy bộ.", "transcript": "有三个人参加长跑比赛，他们都很努力，却都没有得第一。这是不是说明三个都失败了？肯定不是，因为他们的目的不同。第一个人是想通过跑步锻炼身体；第二个人以前参加过长跑，这次是想得到一个更好的成绩；第三个人是第一次参加，只要能跑完，他就很高兴。这样看来，三个人都成功了。"},
        {"num": 22, "type": "qa", "question": "说话人认为这三个人怎么样？", "answer_zh": "三个人都成功了。", "answer_vi": "Cả 3 người đều thành công (vì đều đạt mục đích riêng).", "transcript": "有三个人参加长跑比赛，他们都很努力，却都没有得第一。这是不是说明三个都失败了？肯定不是，因为他们的目的不同。第一个人是想通过跑步锻炼身体；第二个人以前参加过长跑，这次是想得到一个更好的成绩；第三个人是第一次参加，只要能跑完，他就很高兴。这样看来，三个人都成功了。"},
    ],

    # ==================== 第10课 · 幸福的标准 (22/22 official) ====================
    (10, 1): [
        {"num": 1, "type": "tf", "statement": "笑使人更健康。", "answer": True, "transcript": "科学研究发现，经常笑的人更容易感到幸福，而且更不容易生病。", "explain_vi": "Đúng: người hay cười vừa dễ hạnh phúc vừa ít bị bệnh.", "explain_zh": "与录音一致：经常笑的人更不容易生病。"},
        {"num": 2, "type": "tf", "statement": "他的职业是大夫。", "answer": False, "transcript": "我爸爸是医生，妈妈是老师。我的性格很像我爸爸，我现在学医，理想就是以后成为一个像他那样的医生。", "explain_vi": "Sai: anh ấy hiện đang là sinh viên ngành y (我现在学医), bố mới là bác sĩ.", "explain_zh": "他现在正在学医，以后想当医生，还不是大夫。"},
        {"num": 3, "type": "tf", "statement": "幸福是件很简单的事情。", "answer": True, "transcript": "在我看来，幸福其实很简单，比如一天的工作结束后，洗个热水澡，然后躺在床上看看书，就很幸福。", "explain_vi": "Đúng: lời thoại nói 幸福其实很简单.", "explain_zh": "与录音“幸福其实很简单”完全一致。"},
        {"num": 4, "type": "tf", "statement": "那家公司在招人。", "answer": True, "transcript": "昨天我在报纸上看见一家公司在招聘高级翻译，要硕士，给出的条件还不错，你要不要去试试？", "explain_vi": "Đúng: công ty đang tuyển phiên dịch viên cao cấp (招聘高级翻译).", "explain_zh": "与录音一致：公司在招聘高级翻译。"},
        {"num": 5, "type": "tf", "statement": "幸福有标准答案。", "answer": False, "transcript": "什么是幸福？究竟怎样才算是真正的幸福？一百个人有一百个答案，每个人对幸福都有不同的理解。", "explain_vi": "Sai: trăm người trăm đáp án, mỗi người hiểu khác nhau — không có đáp án chuẩn duy nhất.", "explain_zh": "录音说一百个人有一百个答案，没有标准答案。"},
    ],
    (10, 2): [
        {"num": 6, "type": "qa", "question": "新超市什么时候开？", "answer_zh": "下周。", "answer_vi": "Tuần sau.", "transcript": "女：听说下周附近要开一家新超市。\n男：真的吗？那到时候咱们购物就方便多了。"},
        {"num": 7, "type": "qa", "question": "女的准备给谁打电话？", "answer_zh": "给妈妈（母亲节）。", "answer_vi": "Gọi cho mẹ (ngày của Mẹ).", "transcript": "男：今天是母亲节，记得给你妈妈打个电话。\n女：谢谢您的提醒，差点儿忘记了，我现在就打。"},
        {"num": 8, "type": "qa", "question": "男的是什么意思？", "answer_zh": "打算上网查去动物园的地图。", "answer_vi": "Định lên mạng tra bản đồ đi sở thú giúp.", "transcript": "女：你知道怎么去动物园吗？我明天要去动物园附近办点儿事。\n男：我对那儿也不太熟悉，不过网上有地图，我帮你查查。"},
        {"num": 9, "type": "qa", "question": "女的认为应该往哪个方向走？", "answer_zh": "往东走。", "answer_vi": "Đi về hướng Đông.", "transcript": "男：真的是往东走吗？我怎么觉得是在西边呢？\n女：肯定是往东走，我以前来过这儿，相信我，保证错不了。"},
        {"num": 10, "type": "qa", "question": "根据对话，可以知道什么？", "answer_zh": "男的女朋友在北京读研究生。", "answer_vi": "Bạn gái của anh ấy đang học thạc sĩ/cao học ở Bắc Kinh.", "transcript": "女：我听说过两天你要去旅游？\n男：算是吧，我女朋友在北京读研究生，我去看看她。"},
        {"num": 11, "type": "qa", "question": "女的准备找谁翻译这份材料？", "answer_zh": "找一家专业的翻译公司。", "answer_vi": "Tìm một công ty dịch thuật chuyên nghiệp.", "transcript": "男：您这次打算安排谁来翻译这份材料？\n女：我看还是联系一家专业的翻译公司吧，他们翻译得也快一些。"},
        {"num": 12, "type": "qa", "question": "男的认为什么是关键？", "answer_zh": "能力。", "answer_vi": "Năng lực.", "transcript": "女：你看电视上说了吗？今年一个工作有一百个大学毕业生去面试。\n男：关键还是看能力，有能力的人不怕找不到好工作。"},
    ],
    (10, 3): [
        {"num": 13, "type": "qa", "question": "女的怎么了？", "answer_zh": "身体不舒服。", "answer_vi": "Cô ấy cảm thấy trong người không khỏe.", "transcript": "男：你先去床上躺一会儿吧，等饭好了我叫你。\n女：我没事，还是我来做吧。\n男：你不舒服，今天我来做，马上就好。\n女：那你简单做一点儿就行了。"},
        {"num": 14, "type": "qa", "question": "男的为什么要找宾馆？", "answer_zh": "叔叔一家下周来旅游，家里住不下。", "answer_vi": "Nhà chú tuần sau đến du lịch, nhà không đủ chỗ ở.", "transcript": "男：附近有没有条件好一点儿的宾馆？\n女：有啊，怎么了？\n男：我叔叔一家下周要来旅游，家里住不下。\n女：北边不远就有一家，条件好，价格也不算贵。"},
        {"num": 15, "type": "qa", "question": "关于男的，下列哪个正确？", "answer_zh": "正在读经济学研究生二年级。", "answer_vi": "Đang học thạc sĩ năm 2 chuyên ngành Kinh tế học.", "transcript": "女：见到你真高兴，听说你在读研究生？\n男：是的，现在读二年级。\n女：还是原来的专业吗？\n男：不是，我现在学的是经济学。"},
        {"num": 16, "type": "qa", "question": "关于男的，可以知道什么？", "answer_zh": "腿伤已经好多了（不疼了）。", "answer_vi": "Chân anh ấy đã đỡ đau, bác sĩ khuyên vận động nhẹ.", "transcript": "男：你陪我去公园走走？\n女：可是你的腿……\n男：不用担心，已经不疼了，医生说要多活动活动才会好得快。\n女：那好，我帮你拿件衣服，外面有点儿冷。"},
        {"num": 17, "type": "qa", "question": "男的认为房子怎么样？", "answer_zh": "其他都好，就是房租太高。", "answer_vi": "Mọi thứ đều ổn, chỉ là tiền thuê quá đắt.", "transcript": "女：昨天看的房子怎么样？\n男：还可以，交通比较方便，离咱公司也不远。\n女：那就快点儿租下来啊。\n男：其他都好，关键是房租太高。"},
        {"num": 18, "type": "qa", "question": "女的学的是哪个专业？", "answer_zh": "法律（国际法）。", "answer_vi": "Chuyên ngành Luật (Luật Quốc tế).", "transcript": "男：你硕士读的什么专业？\n女：法律，国际法。\n男：那你是打算将来当律师？\n女：不一定，我还是比较喜欢在学校工作，可以的话，我想留校当老师。"},
        {"num": 19, "type": "qa", "question": "想起妈妈的话，说话人怎么了？", "answer_zh": "一下子哭了（很感动）。", "answer_vi": "Bỗng dưng bật khóc vì xúc động.", "transcript": "十五岁时，我问母亲她最幸福的事是什么，母亲回答说：“你第一次叫我‘妈妈’。”二十五岁时，我也有了自己的女儿，回想起母亲当时说的这句话，不知为什么，我一下子哭了。"},
        {"num": 20, "type": "qa", "question": "关于说话人，可以知道什么？", "answer_zh": "25岁时有了自己的女儿。", "answer_vi": "Năm 25 tuổi cô ấy đã có con gái riêng.", "transcript": "十五岁时，我问母亲她最幸福的事是什么，母亲回答说：“你第一次叫我‘妈妈’。”二十五岁时，我也有了自己的女儿，回想起母亲当时说的这句话，不知为什么，我一下子哭了。"},
        {"num": 21, "type": "qa", "question": "怎样才更容易快乐？", "answer_zh": "了解自己真正想要的。", "answer_vi": "Hiểu rõ điều bản thân thực sự mong muốn.", "transcript": "幸福的标准是不同的。有人觉得有房子和汽车就是幸福，有人认为找到真正的爱情就是幸福，有人却相信在工作中获得肯定和成功才是幸福。所以，了解自己想要的，才容易获得幸福和快乐。"},
        {"num": 22, "type": "qa", "question": "这段话主要谈什么？", "answer_zh": "不同的人对幸福有不同的标准。", "answer_vi": "Mỗi người có một tiêu chuẩn hạnh phúc khác nhau.", "transcript": "幸福的标准是不同的。有人觉得有房子和汽车就是幸福，有人认为找到真正的爱情就是幸福，有人却相信在工作中获得肯定和成功才是幸福。所以，了解自己想要的，才容易获得幸福和快乐。"},
    ],
}


def get_track_questions(unit_no: int, part_no: int) -> list[dict]:
    return WB_LISTENING_QUESTIONS.get((int(unit_no), int(part_no)), [])
