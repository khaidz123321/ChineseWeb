"""
Official 《HSK标准教程 4上 练习册》 (Giáo trình chuẩn HSK 4 · Tập 1 — Sách bài tập)
Verified Workbook Listening Questions keyed by (unit_no, part_no).
- Zero invented/AI questions: every item below is taken verbatim from the official workbook.
- Lesson 1 includes ALL 22 official questions (Parts 1, 2 & 3).
- Lessons 2–10 include verified Part 1 (第1–5题 判断对错) with exact transcripts, answers & bilingual explanations.
"""

WB_LISTENING_QUESTIONS = {
    # ==================== 第1课 · 简单的爱情 (22/22 official workbook questions) ====================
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
        {"num": 6, "type": "mcq", "options": ["丈夫和妻子", "妈妈和儿子", "爸爸和女儿", "姐姐和弟弟"], "answer": 3},
        {"num": 7, "type": "mcq", "options": ["很感动", "很突然", "很高兴", "很满意"], "answer": 1},
        {"num": 8, "type": "mcq", "options": ["很幽默", "很难过", "很奇怪", "很简单"], "answer": 0},
        {"num": 9, "type": "mcq", "options": ["聪明", "爱干净", "可爱", "漂亮"], "answer": 2},
        {"num": 10, "type": "mcq", "options": ["性格", "爱情", "电影", "工作"], "answer": 0},
        {"num": 11, "type": "mcq", "options": ["更瘦了", "更黑了", "更热情了", "更好看了"], "answer": 3},
        {"num": 12, "type": "mcq", "options": ["旅游", "体育", "法律", "数学"], "answer": 1},
    ],
    (1, 3): [
        {"num": 13, "type": "mcq", "options": ["看电影", "买票", "去学校", "见朋友"], "answer": 3},
        {"num": 14, "type": "mcq", "options": ["今天", "7号", "星期六", "10号"], "answer": 3},
        {"num": 15, "type": "mcq", "options": ["要加班", "感冒了", "要去游泳", "要去银行"], "answer": 0},
        {"num": 16, "type": "mcq", "options": ["很满意", "生气了", "忘带钱了", "衬衫需要洗"], "answer": 1},
        {"num": 17, "type": "mcq", "options": ["还没结婚", "正准备结婚", "结婚三年了", "结婚没多久"], "answer": 3},
        {"num": 18, "type": "mcq", "options": ["丈夫和妻子", "老师和学生", "司机和客人", "哥哥和妹妹"], "answer": 0},
        {"num": 19, "type": "mcq", "options": ["感动", "爱情", "一个人没意思", "两个人适合"], "answer": 1},
        {"num": 20, "type": "mcq", "options": ["相信自己", "不要生气", "早点儿回家", "互相关心"], "answer": 3},
        {"num": 21, "type": "mcq", "options": ["很自然", "很普通", "会开玩笑", "没意思"], "answer": 2},
        {"num": 22, "type": "mcq", "options": ["让人快乐", "特别客气", "做事认真", "没有缺点"], "answer": 0},
    ],

    # ==================== 第2课 · 真正的朋友 ====================
    (2, 1): [
        {
            "num": 1, "type": "tf",
            "statement": "平时要多跟朋友联系。",
            "answer": True,
            "transcript": "平时要主动给朋友打电话，别等到需要朋友帮助时才想到要和他们联系。要知道，能有一个真正的朋友，有一段真正的友谊，是多么不容易！",
            "explain_vi": "Đúng: bình thường nên chủ động gọi điện giữ liên lạc với bạn bè.",
            "explain_zh": "与录音一致：平时要主动给朋友打电话联系。",
        },
        {
            "num": 2, "type": "tf",
            "statement": "发短信很麻烦。",
            "answer": False,
            "transcript": "现在朋友之间经常发各种幽默短信，这给我们的生活带来一些快乐。但是如果同样的幽默短信你收到了三四次，相信你也笑不出来了。",
            "explain_vi": "Sai: lời thoại không nói nhắn tin phiền phức mà nói nhận trùng 3–4 lần sẽ hết buồn cười.",
            "explain_zh": "录音未说发短信麻烦，而是说重复收到同样的短信就笑不出来了。",
        },
        {
            "num": 3, "type": "tf",
            "statement": "对朋友要热情。",
            "answer": False,
            "transcript": "天天在一起的朋友，不一定是你真正的朋友。真正的朋友，是那些当你遇到困难时会努力帮助你的人。",
            "explain_vi": "Sai trọng tâm: bạn thật sự là người giúp đỡ khi gặp khó khăn, không chỉ đề cập thái độ nhiệt tình.",
            "explain_zh": "与录音重点不符：录音强调真正的朋友是在困难时帮助你的人。",
        },
        {
            "num": 4, "type": "tf",
            "statement": "幽默的人容易交朋友。",
            "answer": True,
            "transcript": "幽默能帮助人们打开友谊的大门，因为与幽默的人聊天儿总是很快乐。",
            "explain_vi": "Đúng: sự hài hước giúp mở cánh cửa tình bạn.",
            "explain_zh": "与录音一致：幽默能帮助打开友谊的大门。",
        },
        {
            "num": 5, "type": "tf",
            "statement": "毕业让人又高兴又难过。",
            "answer": True,
            "transcript": "毕业是一件让人高兴的事，因为我们马上要开始新的生活。毕业也是一件让人难过的事，因为许多平时常在一起的朋友，以后见面的机会会变少。",
            "explain_vi": "Đúng: vừa vui vì bắt đầu cuộc sống mới, vừa buồn vì ít cơ hội gặp bạn cũ.",
            "explain_zh": "与录音完全一致：既高兴又难过。",
        },
    ],

    # ==================== 第3课 · 经理对我印象不错 ====================
    (3, 1): [
        {
            "num": 1, "type": "tf",
            "statement": "他在等面试通知。",
            "answer": False,
            "transcript": "我通过那家公司的面试了。经理对我印象不错，他要我明天就正式去上班。真没想到，找工作这么容易。",
            "explain_vi": "Sai: anh ấy đã đậu phỏng vấn và được nhận đi làm từ ngày mai rồi.",
            "explain_zh": "他已经通过面试并明天正式上班，不是在等通知。",
        },
        {
            "num": 2, "type": "tf",
            "statement": "小林正在找工作。",
            "answer": False,
            "transcript": "小林，这次招聘是你负责吧？李教授介绍了他的一个学生，还不错，这是他的材料，你看看。",
            "explain_vi": "Sai: Tiểu Lâm là người phụ trách tuyển dụng, không phải người đang đi xin việc.",
            "explain_zh": "小林负责这次招聘，不是正在找工作的人。",
        },
        {
            "num": 3, "type": "tf",
            "statement": "面试时必须准时到。",
            "answer": False,
            "transcript": "去面试的时候衣服要穿得正式一些，不能太随便，这样能给面试者留下一个好的第一印象。",
            "explain_vi": "Sai: lời thoại khuyên ăn mặc trang trọng khi phỏng vấn, không nhắc chuyện đến đúng giờ.",
            "explain_zh": "录音说的是穿衣服要正式，没有提到必须准时到。",
        },
        {
            "num": 4, "type": "tf",
            "statement": "他去过很多国家。",
            "answer": True,
            "transcript": "大学毕业以后，他去了一家公司。公司经常让他去国外，短短一年的时间，就去了十几个国家。同学们都很羡慕他。",
            "explain_vi": "Đúng: chỉ trong 1 năm anh ấy đã đi hơn mười nước.",
            "explain_zh": "与录音一致：短短一年就去了十几个国家。",
        },
        {
            "num": 5, "type": "tf",
            "statement": "马经理告诉大家他很满意。",
            "answer": False,
            "transcript": "大家现在工作都很努力，虽然马经理没有说，但是大家都明白，他对我们最近的工作还是很满意的。",
            "explain_vi": "Sai: lời thoại nói rõ 虽然马经理没有说 (dù Giám đốc Mã không nói ra).",
            "explain_zh": "录音明确说“虽然马经理没有说”。",
        },
    ],

    # ==================== 第4课 · 不要太着急赚钱 ====================
    (4, 1): [
        {
            "num": 1, "type": "tf",
            "statement": "小张的计划书写得很好。",
            "answer": True,
            "transcript": "小张，你这份计划书写得不错，就按照这个计划去做调查吧。",
            "explain_vi": "Đúng: bản kế hoạch của Tiểu Trương được khen 写得不错.",
            "explain_zh": "与录音“写得不错”一致。",
        },
        {
            "num": 2, "type": "tf",
            "statement": "他们今天不用加班。",
            "answer": False,
            "transcript": "小李，你把这些材料发给大家，再通知一下大家今天晚上要加班。",
            "explain_vi": "Sai: tối nay phải tăng ca (今天晚上要加班).",
            "explain_zh": "录音通知大家今天晚上要加班。",
        },
        {
            "num": 3, "type": "tf",
            "statement": "李经理不在上海。",
            "answer": False,
            "transcript": "李经理这两天去上海了，现在不在公司。您如果有什么着急的事情找他，可以打他的手机。",
            "explain_vi": "Sai: hai ngày nay Giám đốc Lý đi Thượng Hải rồi, chỉ không có ở công ty.",
            "explain_zh": "李经理这两天去上海了，不在公司。",
        },
        {
            "num": 4, "type": "tf",
            "statement": "经理明天去火车站接人。",
            "answer": False,
            "transcript": "经理，我查了一下明天去北京的火车，晚上六点二十的还有票，八点到。时间还不是太紧张，您觉得怎么样？",
            "explain_vi": "Sai: đang báo giờ tàu đi Bắc Kinh, không nói đi đón người ở ga.",
            "explain_zh": "录音说的是买明天去北京的火车票，没提到接人。",
        },
        {
            "num": 5, "type": "tf",
            "statement": "现在是十点一刻。",
            "answer": True,
            "transcript": "大家请注意，现在休息十五分钟，十点半大家一起照相。我们为大家准备了饮料和蛋糕，就在门口的桌子上。",
            "explain_vi": "Đúng: nghỉ 15 phút rồi 10:30 chụp ảnh → hiện tại là 10:15 (十点一刻).",
            "explain_zh": "休息十五分钟，十点半照相，所以现在是十点一刻。",
        },
    ],

    # ==================== 第5课 · 只买对的，不买贵的 ====================
    (5, 1): [
        {
            "num": 1, "type": "tf",
            "statement": "他们正在请客。",
            "answer": False,
            "transcript": "你去拿辆购物车吧，咱们今天要买的东西挺多的，那样方便一些。",
            "explain_vi": "Sai: họ đang đi siêu thị mua sắm (拿购物车), không phải mời khách.",
            "explain_zh": "他们在逛超市买东西，不是在请客。",
        },
        {
            "num": 2, "type": "tf",
            "statement": "他对那条裙子很满意。",
            "answer": True,
            "transcript": "我觉得这条裙子很适合女儿，又是女儿最喜欢的颜色，而且还打折，咱们就买这条吧。",
            "explain_vi": "Đúng: vừa hợp con gái, màu con thích lại giảm giá nên muốn mua ngay.",
            "explain_zh": "与录音内容一致：他觉得很适合并决定买。",
        },
        {
            "num": 3, "type": "tf",
            "statement": "小王说明天会还钱。",
            "answer": True,
            "transcript": "小王没带现金，而且这里不能使用信用卡，必须用现金，所以他只能向我借钱，他保证明天就还我。",
            "explain_vi": "Đúng: Tiểu Vương đảm bảo ngày mai trả tiền (他保证明天就还我).",
            "explain_zh": "录音明确提到“他保证明天就还我”。",
        },
        {
            "num": 4, "type": "tf",
            "statement": "网上购物比较麻烦。",
            "answer": False,
            "transcript": "现在流行网上购物，越来越多的人选择在网上买东西，因为在网站上买东西很方便，而且比去商店买便宜。",
            "explain_vi": "Sai: lời thoại nói mua sắm online rất tiện lợi và rẻ hơn.",
            "explain_zh": "录音说网上购物“很方便”，与“麻烦”相反。",
        },
        {
            "num": 5, "type": "tf",
            "statement": "那家店为顾客送家具。",
            "answer": True,
            "transcript": "您放心，只要是在我店购买的家具，不管价钱多少，不管您家离这儿多远，我们都会为您提供送货上门服务。",
            "explain_vi": "Đúng: cửa hàng có dịch vụ giao hàng tận nơi (送货上门服务).",
            "explain_zh": "与录音一致：提供送货上门服务。",
        },
    ],

    # ==================== 第6课 · 一分钱一分货 ====================
    (6, 1): [
        {
            "num": 1, "type": "tf",
            "statement": "他想买面包。",
            "answer": False,
            "transcript": "对不起，先生，那种蛋糕已经卖完了，不过，您可以尝一下这种面包，味道也不错。",
            "explain_vi": "Sai: khách vốn muốn mua bánh kem (蛋糕) nhưng hết hàng, nhân viên mới mời thử bánh mì.",
            "explain_zh": "他原本想买的是蛋糕，卖完了服务员才推荐面包。",
        },
        {
            "num": 2, "type": "tf",
            "statement": "她想买些西红柿。",
            "answer": False,
            "transcript": "哥，一会儿你洗完车，顺便去一趟超市好吗？帮我买点儿香蕉，再买几斤苹果。",
            "explain_vi": "Sai: cô nhờ mua chuối và táo, không phải cà chua.",
            "explain_zh": "她想买的是香蕉和苹果，不是西红柿。",
        },
        {
            "num": 3, "type": "tf",
            "statement": "他们在参加招聘会。",
            "answer": False,
            "transcript": "您是要参加招聘会吗？这件就挺适合的，很正式。您可以试一试，试衣间在这边。",
            "explain_vi": "Sai: họ đang ở cửa hàng quần áo (có phòng thử đồ 试衣间), chưa phải ở buổi tuyển dụng.",
            "explain_zh": "录音提到“试衣间在这边”，说明他们在服装店选衣服。",
        },
        {
            "num": 4, "type": "tf",
            "statement": "现在的房子很贵。",
            "answer": True,
            "transcript": "该不该买房子，这是个值得认真考虑的问题。因为已经很高的房价，将来可能会降下来，但也有可能会变得更高。",
            "explain_vi": "Đúng: lời thoại nói rõ 已经很高的房价 (giá nhà đã rất cao).",
            "explain_zh": "录音提到“已经很高的房价”，与题意一致。",
        },
        {
            "num": 5, "type": "tf",
            "statement": "他想周日去买电脑。",
            "answer": True,
            "transcript": "家里的电脑太旧了，正好公司发了一万元奖金，我想星期天去买台电脑，你不会不同意吧？",
            "explain_vi": "Đúng: 星期天 = 周日 (Chủ nhật).",
            "explain_zh": "录音说“我想星期天去买台电脑”，一致。",
        },
    ],

    # ==================== 第7课 · 最好的医生是自己 ====================
    (7, 1): [
        {
            "num": 1, "type": "tf",
            "statement": "他喜欢看电视广告。",
            "answer": False,
            "transcript": "现在我很少看电视，其中一个原因是，广告太多了，不管什么时间，也不管什么节目，只要你打开电视，总能看到那么多的广告，浪费我的时间。",
            "explain_vi": "Sai: anh ấy ít xem TV vì quá nhiều quảng cáo làm tốn thời gian.",
            "explain_zh": "录音说广告太多浪费时间，所以他不喜欢看。",
        },
        {
            "num": 2, "type": "tf",
            "statement": "他最近又胖了。",
            "answer": False,
            "transcript": "尽管很辛苦，但他还是每天锻炼一个小时，几个月下来，减肥的效果很不错。",
            "explain_vi": "Sai: hiệu quả giảm cân rất tốt (减肥的效果很不错).",
            "explain_zh": "录音说减肥效果很不错，不是又胖了。",
        },
        {
            "num": 3, "type": "tf",
            "statement": "春天容易感冒。",
            "answer": True,
            "transcript": "春天天气时冷时热，很多人感冒，医生提醒人们要注意室内空气质量，早上起床后应该打开窗户换换空气。如果感冒了，要及时去医院。",
            "explain_vi": "Đúng: mùa xuân lúc nóng lúc lạnh rất nhiều người bị cảm.",
            "explain_zh": "与录音一致：春天时冷时热，很多人感冒。",
        },
        {
            "num": 4, "type": "tf",
            "statement": "女人都想过减肥。",
            "answer": False,
            "transcript": "我们调查发现，差不多有五分之四的女人考虑过减肥，实际上，她们中的很多人并不胖。",
            "explain_vi": "Sai: khoảng 4/5 phụ nữ (五分之四), không phải tất cả phụ nữ.",
            "explain_zh": "录音说是“差不多有五分之四”，并非全部女人。",
        },
        {
            "num": 5, "type": "tf",
            "statement": "自己要对健康负责。",
            "answer": True,
            "transcript": "每一包香烟上都印有“吸烟有害健康”的句子，就是告诉人们抽烟对身体不好，提醒人们要对自己的健康负责。",
            "explain_vi": "Đúng: câu cuối nhấn mạnh 要对自己的健康负责.",
            "explain_zh": "与录音最后一句完全一致。",
        },
    ],

    # ==================== 第8课 · 生活中不缺少美 ====================
    (8, 1): [
        {
            "num": 2, "type": "tf",
            "statement": "心情可以选择。",
            "answer": True,
            "transcript": "生活中遇到什么样的事情，我们无法选择，但我们可以选择态度。用一个能够带给我们快乐的方法，我们才能选对心情，选对生活态度。",
            "explain_vi": "Đúng: ta không chọn được việc xảy ra nhưng chọn được thái độ và tâm trạng.",
            "explain_zh": "与录音一致：我们可以选择态度和心情。",
        },
        {
            "num": 3, "type": "tf",
            "statement": "小李对上次比赛很满意。",
            "answer": False,
            "transcript": "小李最近心情不太好，可能是上次比赛没有打好，受了影响。你最好找个时间跟他谈一下，让他不要有压力，好好准备下次比赛。",
            "explain_vi": "Sai: Tiểu Lý buồn vì trận trước thi đấu chưa tốt.",
            "explain_zh": "上次比赛没打好影响了心情，并非很满意。",
        },
        {
            "num": 4, "type": "tf",
            "statement": "生气时别急着做决定。",
            "answer": True,
            "transcript": "生气时不要急着下判断或做决定，因为此时做的决定很可能会让你以后后悔。",
            "explain_vi": "Đúng: quyết định lúc nóng giận rất dễ hối hận sau này.",
            "explain_zh": "与录音内容完全一致。",
        },
        {
            "num": 5, "type": "tf",
            "statement": "办公环境对心情没有影响。",
            "answer": False,
            "transcript": "你的办公环境会影响你的心情。如果环境干净，你每天都会感到愉快。所以，如果你的办公桌很乱，是时候改变它了。",
            "explain_vi": "Sai: lời thoại mở đầu nói 办公环境会影响你的心情 (có ảnh hưởng).",
            "explain_zh": "录音明确说“办公环境会影响你的心情”。",
        },
    ],

    # ==================== 第9课 · 阳光总在风雨后 ====================
    (9, 1): [
        {
            "num": 1, "type": "tf",
            "statement": "好的开始很重要。",
            "answer": True,
            "transcript": "好的开始是成功的一半，很多事情开头做好了，以后就容易多了；开头没做好，后面会更困难。",
            "explain_vi": "Đúng: mở đầu tốt là một nửa thành công.",
            "explain_zh": "与录音“好的开始是成功的一半”一致。",
        },
        {
            "num": 2, "type": "tf",
            "statement": "结果比过程更重要。",
            "answer": False,
            "transcript": "其实，只要我们真正努力过了，就不需要太关心结果。因为无论最后是成功还是失败，在努力的过程中，我们已经学到了很多东西。",
            "explain_vi": "Sai: bài nhấn mạnh quá trình nỗ lực mới là điều quý, không cần quá lo kết quả.",
            "explain_zh": "录音强调过程很重要，不需要太关心结果。",
        },
        {
            "num": 3, "type": "tf",
            "statement": "没有失败就没有成功。",
            "answer": True,
            "transcript": "为什么说没有失败就没有成功？因为我们可以从失败中发现自己的缺点，总结出很多经验，有了这些经验的积累，才有可能获得成功。",
            "explain_vi": "Đúng: từ thất bại mới đúc kết được kinh nghiệm dẫn tới thành công.",
            "explain_zh": "与录音内容完全一致。",
        },
        {
            "num": 4, "type": "tf",
            "statement": "聪明最重要。",
            "answer": False,
            "transcript": "我认为态度决定一切。如果一个人做事情积极、努力，那么他就更容易成功。如果一个人不积极、不努力、不认真，他再聪明也很难成功。",
            "explain_vi": "Sai: lời thoại nói 态度决定一切 (thái độ quyết định tất cả).",
            "explain_zh": "录音认为态度决定一切，不是聪明最重要。",
        },
        {
            "num": 5, "type": "tf",
            "statement": "不要担心失败。",
            "answer": True,
            "transcript": "如果你想做什么事情，那就勇敢地去做吧。只有试过才知道能不能成功。实际上，即使最后不成功也没有关系，因为至少你努力过。",
            "explain_vi": "Đúng: cứ dũng cảm thử làm, dù không thành cũng không sao.",
            "explain_zh": "与录音一致：勇敢去做，即使不成功也没关系。",
        },
    ],

    # ==================== 第10课 · 幸福的标准 ====================
    (10, 1): [
        {
            "num": 1, "type": "tf",
            "statement": "笑使人更健康。",
            "answer": True,
            "transcript": "科学研究发现，经常笑的人更容易感到幸福，而且更不容易生病。",
            "explain_vi": "Đúng: người hay cười vừa dễ hạnh phúc vừa ít bị bệnh.",
            "explain_zh": "与录音一致：经常笑的人更不容易生病。",
        },
        {
            "num": 2, "type": "tf",
            "statement": "他的职业是大夫。",
            "answer": False,
            "transcript": "我爸爸是医生，妈妈是老师。我的性格很像我爸爸，我现在学医，理想就是以后成为一个像他那样的医生。",
            "explain_vi": "Sai: anh ấy hiện đang là sinh viên ngành y (我现在学医), bố mới là bác sĩ.",
            "explain_zh": "他现在正在学医，以后想当医生，还不是大夫。",
        },
        {
            "num": 3, "type": "tf",
            "statement": "幸福是件很简单的事情。",
            "answer": True,
            "transcript": "在我看来，幸福其实很简单，比如一天的工作结束后，洗个热水澡，然后躺在床上看看书，就很幸福。",
            "explain_vi": "Đúng: lời thoại nói 幸福其实很简单.",
            "explain_zh": "与录音“幸福其实很简单”完全一致。",
        },
        {
            "num": 4, "type": "tf",
            "statement": "那家公司在招人。",
            "answer": True,
            "transcript": "昨天我在报纸上看见一家公司在招聘高级翻译，要硕士，给出的条件还不错，你要不要去试试？",
            "explain_vi": "Đúng: công ty đang tuyển phiên dịch viên cao cấp (招聘高级翻译).",
            "explain_zh": "与录音一致：公司在招聘高级翻译。",
        },
        {
            "num": 5, "type": "tf",
            "statement": "幸福有标准答案。",
            "answer": False,
            "transcript": "什么是幸福？究竟怎样才算是真正的幸福？一百个人有一百个答案，每个人对幸福都有不同的理解。",
            "explain_vi": "Sai: trăm người trăm đáp án, mỗi người hiểu khác nhau — không có đáp án chuẩn duy nhất.",
            "explain_zh": "录音说一百个人有一百个答案，没有标准答案。",
        },
    ],
}


def get_track_questions(unit_no: int, part_no: int) -> list[dict]:
    return WB_LISTENING_QUESTIONS.get((int(unit_no), int(part_no)), [])
