# -*- coding: utf-8 -*-
"""
Verbatim Official Textbook Grammar Exercises (比一比 · 做一做 & 扩展 · 做一做)
and Official End-of-Lesson Culture Notes (文化 CULTURE) for 《HSK标准教程 4上》 (Units 1–10).
Zero invented content: all prompts & answers verified against the scanned textbook PDF & answer key.
"""

TB_COMPARE_DRILLS = {
    1: {
        "pair": ["刚", "刚才"],
        "items": [
            {"no": 1, "prompt": "我________给妈妈打了一个电话。", "valid": ["刚", "刚才"], "is_example": True},
            {"no": 2, "prompt": "我昨天________到，有点儿累，想休息休息。", "valid": ["刚"], "is_example": True},
            {"no": 3, "prompt": "你________不在办公室，我把东西给你同事了。", "valid": ["刚才"]},
            {"no": 4, "prompt": "不好意思，________我太忙了，没时间跟你说话。", "valid": ["刚才"]},
            {"no": 5, "prompt": "我________搬来一个星期，对这儿的环境还不太熟悉。", "valid": ["刚"]},
        ],
    },
    2: {
        "pair": ["差不多", "几乎"],
        "items": [
            {"no": 1, "prompt": "这件事我们班________人人都知道。", "valid": ["差不多", "几乎"], "is_example": True},
            {"no": 2, "prompt": "这次考试他们俩的成绩________。", "valid": ["差不多"], "is_example": True},
            {"no": 3, "prompt": "今天早上起床晚了，上课________迟到了。", "valid": ["几乎"]},
            {"no": 4, "prompt": "我的房间跟这个教室________大。", "valid": ["差不多"]},
            {"no": 5, "prompt": "要不是你给我打电话，我________忘了咱俩见面的事。", "valid": ["几乎"]},
        ],
    },
    3: {
        "pair": ["另外", "另"],
        "items": [
            {"no": 1, "prompt": "他叫马克，________一个同学叫安娜。", "valid": ["另外", "另"], "is_example": True},
            {"no": 2, "prompt": "这次聚会需要买一些水果，________再准备一些啤酒。", "valid": ["另外"], "is_example": True},
            {"no": 3, "prompt": "上个月经理去上海参加了________的一个重要会议。", "valid": ["另外"]},
            {"no": 4, "prompt": "等一会儿吧，我先看看菜单。________，给我来杯绿茶。", "valid": ["另外"]},
            {"no": 5, "prompt": "衬衫没问题，但是裤子颜色不太好，你________换一条吧。", "valid": ["另外", "另"]},
        ],
    },
    4: {
        "pair": ["原来", "本来"],
        "items": [
            {"no": 1, "prompt": "事情总是变化着的，我们需要及时对________的计划做出改变。", "valid": ["原来", "本来"], "is_example": True},
            {"no": 2, "prompt": "________是你啊，我差点儿没认出来。", "valid": ["原来"], "is_example": True},
            {"no": 3, "prompt": "________我大学是学中文专业的，只是后来当了律师。", "valid": ["原来", "本来"]},
            {"no": 4, "prompt": "我________星期二就能回来，但是公司让我再调查一下，所以我就留下继续工作了。", "valid": ["本来"]},
            {"no": 5, "prompt": "我在后面叫她，可她一直没回头。等到了她身边，才发现________我认错人了。", "valid": ["原来"]},
        ],
    },
    5: {
        "pair": ["尤其", "特别"],
        "items": [
            {"no": 1, "prompt": "考试做题前首先要想清楚问题的意思，________是在做数学题的时候。", "valid": ["尤其", "特别"], "is_example": True},
            {"no": 2, "prompt": "她从来没有见过这么大的雪，________高兴，所以在外边玩儿了很长时间。", "valid": ["特别"], "is_example": True},
            {"no": 3, "prompt": "这家饭馆儿的面味道很________，在当地非常受欢迎。", "valid": ["特别"]},
            {"no": 4, "prompt": "她换上了新买的那双鞋，穿了一条裙子，看上去________好看，又说又笑，好像变了一个人。", "valid": ["特别"]},
            {"no": 5, "prompt": "现在对历史感兴趣的人越来越少了，所以我写了几本书，希望能引起人们的注意，________年轻人。", "valid": ["尤其"]},
        ],
    },
    6: {
        "pair": ["值得", "值"],
        "items": [
            {"no": 1, "prompt": "花了两个小时看这么个没意思的电影，你说________吗？", "valid": ["值得", "值"], "is_example": True},
            {"no": 2, "prompt": "这本书________一看。", "valid": ["值得"], "is_example": True},
            {"no": 3, "prompt": "这瓶葡萄酒________一千块。", "valid": ["值"]},
            {"no": 4, "prompt": "这个问题________大家注意。", "valid": ["值得"]},
            {"no": 5, "prompt": "一件毛衣不________花两千块钱。", "valid": ["值得"]},
        ],
    },
    7: {
        "pair": ["估计", "可能"],
        "items": [
            {"no": 1, "prompt": "那个饭馆儿去晚了人特别多，要等很长时间，这会儿去________来不及了。", "valid": ["估计", "可能"], "is_example": True},
            {"no": 2, "prompt": "还有一分钟比赛就结束了，我________他们没机会再进球了。", "valid": ["估计"], "is_example": True},
            {"no": 3, "prompt": "已经这么晚了，老师________休息了，你别打电话了。", "valid": ["估计", "可能"]},
            {"no": 4, "prompt": "我看这是不________的事情，网上的消息可不能全信。", "valid": ["可能"]},
            {"no": 5, "prompt": "你看，那个人最________想做什么？", "valid": ["可能"]},
        ],
    },
    8: {
        "pair": ["往往", "经常"],
        "items": [
            {"no": 1, "prompt": "中国人________会请重要的客人去饭店吃饭。", "valid": ["往往", "经常"], "is_example": True},
            {"no": 2, "prompt": "爷爷________告诉我不管做什么事情都应该认真。", "valid": ["经常"], "is_example": True},
            {"no": 3, "prompt": "那个饭馆的菜不仅好吃，而且价格不贵，以后咱们可以________去。", "valid": ["经常"]},
            {"no": 4, "prompt": "这个工作________要加班，几乎没时间陪孩子，这个让我受不了。", "valid": ["经常"]},
            {"no": 5, "prompt": "很多30岁左右的年轻人，平时工作紧张，他们________是饿了才吃饭，渴了才喝水。", "valid": ["往往", "经常"]},
        ],
    },
    9: {
        "pair": ["通过", "经过"],
        "items": [
            {"no": 1, "prompt": "________调查我们发现，客人住宾馆最关心的是干净不干净。", "valid": ["通过", "经过"], "is_example": True},
            {"no": 2, "prompt": "这是保修卡，遇到什么问题，您可以通过________上的电话联系我们。", "valid": ["通过"], "is_example": True},
            {"no": 3, "prompt": "我不了解这件事情的________，你问问其他人吧。", "valid": ["经过"]},
            {"no": 4, "prompt": "________这段时间的学习，他的汉语水平提高了不少。", "valid": ["通过", "经过"]},
            {"no": 5, "prompt": "有些人________节食的方法来减肥，虽然有效，但是时间长了对身体没有好处。", "valid": ["通过"]},
        ],
    },
    10: {
        "pair": ["不过", "但是"],
        "items": [
            {"no": 1, "prompt": "每天喝一点儿葡萄酒，对身体是有好处的。________不能喝太多。", "valid": ["不过", "但是"], "is_example": True},
            {"no": 2, "prompt": "他结婚的时候________20岁。", "valid": ["不过"], "is_example": True},
            {"no": 3, "prompt": "大部分人每天晚上至少应该睡7个小时，________这个标准并不适合每一个人。", "valid": ["不过", "但是"]},
            {"no": 4, "prompt": "对不起，先生，我们店的刷卡机坏了，只能用现金。________商场附近有家银行，您出了门右转，走到头儿就能看到。", "valid": ["不过"]},
            {"no": 5, "prompt": "这次亲戚来北京________住两三天，就让他来家里住吧，不用住宾馆了。", "valid": ["不过"]},
        ],
    },
}

# Fix minor typo in U9 item 2 prompt (copied exact textbook wording: 您可以通过上面的电话联系我们 -> blank before 上面)
TB_COMPARE_DRILLS[9]["items"][1]["prompt"] = "这是保修卡，遇到什么问题，您可以________上面的电话联系我们。"


TB_EXTENSION_DRILLS = {
    1: {
        "char": "感",
        "words": ["感到", "感动", "感冒", "感兴趣"],
        "items": [
            {"no": 1, "prompt": "A：我________了，明天想请一天假。 B：没问题。你最好去医院看一下。", "answer": "感冒"},
            {"no": 2, "prompt": "张老师上课的时候经常讲一些有趣的故事，让这些一年级的学生们对历史越来越________了。", "answer": "感兴趣"},
            {"no": 3, "prompt": "等车的时候，我随便买了张报纸，看了没几页，就看到一个小故事，虽然不长，但是让我很________。", "answer": "感动"},
            {"no": 4, "prompt": "当你帮助别人时，不但会让别人________被关心，你自己也会更快乐。", "answer": "感到"},
        ],
    },
    2: {
        "char": "系",
        "words": ["没关系", "联系", "关系"],
        "items": [
            {"no": 1, "prompt": "A：奇怪，我记得这条街上有一个咖啡馆的。 B：________，我们找个地方坐坐就行。", "answer": "没关系"},
            {"no": 2, "prompt": "A：你好，请问小李在家吗？ B：他不在家，他游泳去了。 A：好的，那我过一会儿再________他吧，谢谢，再见。", "answer": "联系"},
            {"no": 3, "prompt": "A：你们两个的________很不错？ B：是，在我们班里，她是我最好的朋友。", "answer": "关系"},
        ],
    },
    3: {
        "char": "时",
        "words": ["时间", "平时", "时候", "及时", "准时"],
        "items": [
            {"no": 1, "prompt": "午饭后不要马上睡午觉，另外，午睡的________太长也会影响健康。", "answer": "时间"},
            {"no": 2, "prompt": "________我骑自行车上下班，可是今天起晚了，所以就打车来公司了。", "answer": "平时"},
            {"no": 3, "prompt": "当你想发脾气的________，试试在心里数数。从1数到10，之后你会发现自己没有那么生气了。", "answer": "时候"},
            {"no": 4, "prompt": "每个人都有缺点，但我们应该努力发现自己的缺点，________去改。", "answer": "及时"},
            {"no": 5, "prompt": "上个星期去北京，飞机不仅________起飞，而且还早到了十分钟。", "answer": "准时"},
        ],
    },
    4: {
        "char": "法",
        "words": ["法律", "办法", "方法"],
        "items": [
            {"no": 1, "prompt": "如果你在________上有什么问题，我可以给你介绍一位律师。", "answer": "法律"},
            {"no": 2, "prompt": "关于这件事情，你有没有去问问叔叔？可能他有好________。", "answer": "办法"},
            {"no": 3, "prompt": "要了解每个人的脾气、性格、能力，这样才能在他们出错时选择合适的________帮助他们解决问题。", "answer": "方法"},
        ],
    },
    5: {
        "char": "准",
        "words": ["标准", "准时", "准备"],
        "items": [
            {"no": 1, "prompt": "美女的________一直在变，但是不管什么时候，最重要的都是健康。如果没有了健康，也就没有了美。", "answer": "标准"},
            {"no": 2, "prompt": "现在有个通知，十一月七日上午八点在图书馆三楼会议室开会，希望大家________参加。", "answer": "准时"},
            {"no": 3, "prompt": "各位乘客，前方到站是西直门。西直门是换乘车站，换乘车站乘客较多，请下车的乘客提前做好________。", "answer": "准备"},
        ],
    },
    6: {
        "char": "其",
        "words": ["尤其", "其他", "其实", "其次", "其中"],
        "items": [
            {"no": 1, "prompt": "小时候，大家都说我长得像我妈，________是眼睛和鼻子。", "answer": "尤其"},
            {"no": 2, "prompt": "他和弟弟虽然是同一天出生的，但是他们俩除了长得很像外，几乎再找不到________共同点。", "answer": "其他"},
            {"no": 3, "prompt": "为了找到最美丽的地方，有些人总是不停地去找，却从不注意身边的地方。________，如果他能停下来，也许就会发现最美的地方就在身边。", "answer": "其实"},
            {"no": 4, "prompt": "大学毕业前找工作时，首先，要知道自己想干什么；________，还要知道自己能干什么。", "answer": "其次"},
            {"no": 5, "prompt": "8小时内，共有1620个女人经过这面镜子，________1/3的人花很短的时间看镜子里的自己。", "answer": "其中"},
        ],
    },
    7: {
        "char": "气",
        "words": ["空气", "脾气", "气候", "生气"],
        "items": [
            {"no": 1, "prompt": "A：听说你去丽江玩儿了？那儿怎么样？ B：那里特别美，________也很新鲜。", "answer": "空气"},
            {"no": 2, "prompt": "A：为什么有的孩子喜欢发________呢？ B：他们主要是想从爸妈那里得到一些好处。", "answer": "脾气"},
            {"no": 3, "prompt": "A：来北方好几年了吧？你觉得北方和南方的________一样吗？ B：夏天差不多，但是冬天北方比较干。", "answer": "气候"},
            {"no": 4, "prompt": "A：你怎么还没到啊！我已经等了你一个小时了。 B：别________，我马上就到门口了。", "answer": "生气"},
        ],
    },
    8: {
        "char": "要",
        "words": ["主要", "要是", "重要", "只要"],
        "items": [
            {"no": 1, "prompt": "A：我正想找你呢，你说让他学什么专业好？ B：这________还得看孩子自己的想法。", "answer": "主要"},
            {"no": 2, "prompt": "A：上次的事太谢谢你了，________别人，估计就办不成了。 B：你太客气了，以后有什么需要帮忙的尽管告诉我。", "answer": "要是"},
            {"no": 3, "prompt": "A：明天的面试很________，你最好早点儿出门。 B：我知道，你别担心了，我一定会准时到的。", "answer": "重要"},
            {"no": 4, "prompt": "A：真让人羡慕！我本来也想学法律专业的，但是最后没考上。 B：其实做什么工作都一样，________用心，都能做好。", "answer": "只要"},
        ],
    },
    9: {
        "char": "果",
        "words": ["结果", "如果", "效果"],
        "items": [
            {"no": 1, "prompt": "做事情，不要一开始就考虑过多：会不会很难，________会怎么样……这些其实都不重要，关键是要勇敢地去做。", "answer": "结果"},
            {"no": 2, "prompt": "春天天气时冷时热，容易感冒，医生提醒人们要注意室内空气质量。________感冒了，要及时去医院。", "answer": "如果"},
            {"no": 3, "prompt": "水果减肥法是指通过每天只吃水果而不再吃别的东西来减肥的一种方法。这样减肥虽然有一定的________，却很不健康。", "answer": "效果"},
        ],
    },
    10: {
        "char": "经",
        "words": ["经历", "经济", "经验"],
        "items": [
            {"no": 1, "prompt": "取得成功的人都________过很多失败，他们和普通人的区别是，他们坚持了下来，正是这种坚持，使他们从失败走向了成功。", "answer": "经历"},
            {"no": 2, "prompt": "我哥哥今年26岁，现在正在读硕士研究生，学的是________法专业。", "answer": "经济"},
            {"no": 3, "prompt": "我们长大的过程，就是解决一个又一个问题，在失败中慢慢积累________，在成功中慢慢获得信心的过程。", "answer": "经验"},
        ],
    },
}


# 10/10 Verbatim Official 《HSK标准教程 4上》 End-of-Lesson Culture (文化 CULTURE)
TB_CULTURE = {
    1: {
        "title_zh": "文化 · 中国的情人节——七夕节",
        "title_vi": "Văn hóa · Lễ Tình nhân Trung Quốc — Tết Thất Tịch (七夕节)",
        "sentences": [
            {
                "zh": "每年农历七月初七这一天是中国汉族的传统节日“七夕节”。",
                "py": "Měinián nónglì qī yuè chū qī zhè yī tiān shì Zhōngguó Hànzú de chuántǒng jiérì “Qīxījié”.",
                "vi": "Ngày mùng 7 tháng 7 âm lịch hằng năm là ngày lễ truyền thống “Tết Thất Tịch” của dân tộc Hán Trung Quốc.",
            },
            {
                "zh": "因为当天活动的主要参加者是少女，而节日活动的内容又是以“乞巧（穿针引线、做些小物品、摆上些瓜果）”为主，所以人们称这天为“乞巧节”或“少女节”、“女儿节”。",
                "py": "Yīnwèi dàngtiān huódòng de zhǔyào cānjiāzhě shì shàonǚ, ér jiérì huódòng de nèiróng yòu shì yǐ “qǐqiǎo (chuānzhēn-yǐnxiàn, zuò xiē xiǎo wùpǐn, bǎishàng xiē guāguǒ)” wéi zhǔ, suǒyǐ rénmen chēng zhè tiān wéi “Qǐqiǎojié” huò “Shàonǚjié”, “Nǚ'érjié”.",
                "vi": "Vì người tham gia hoạt động chủ yếu là các thiếu nữ, và nội dung chính là “khất xảo” (xỏ kim luồn chỉ, làm đồ thủ công nhỏ, bày hoa quả dâng cúng), nên mọi người gọi ngày này là “Lễ Khất Xảo”, “Lễ Thiếu Nữ” hay “Lễ Nữ Nhi”.",
            },
            {
                "zh": "“七夕节”来源于牛郎和织女的爱情故事，是中国传统节日中最具浪漫色彩的节日，也被认为是“中国的情人节”。",
                "py": "“Qīxījié” láiyuán yú Niúláng hé Zhīnǚ de àiqíng gùshi, shì Zhōngguó chuántǒng jiérì zhōng zuì jù làngmàn sècǎi de jiérì, yě bèi rènwéi shì “Zhōngguó de qíngrénjié”.",
                "vi": "“Tết Thất Tịch” bắt nguồn từ câu chuyện tình Ngưu Lang – Chức Nữ, là ngày lễ giàu sắc màu lãng mạn nhất trong các lễ hội truyền thống Trung Quốc và cũng được xem là “Lễ Tình nhân của Trung Quốc”.",
            },
        ],
    },
    2: {
        "title_zh": "文化 · 在家靠父母，出门靠朋友",
        "title_vi": "Văn hóa · Ở nhà nhờ cha mẹ, ra ngoài nhờ bạn bè",
        "sentences": [
            {
                "zh": "中国有句俗话叫“在家靠父母，出门靠朋友”。朋友在我们的生活中非常重要。交朋友是一种文化，也是一种学问。",
                "py": "Zhōngguó yǒu jù súhuà jiào “zài jiā kào fùmǔ, chūmén kào péngyou”. Péngyou zài wǒmen de shēnghuó zhōng fēicháng zhòngyào. Jiāo péngyou shì yī zhǒng wénhuà, yě shì yī zhǒng xuéwèn.",
                "vi": "Trung Quốc có câu tục ngữ “Ở nhà nhờ cha mẹ, ra ngoài nhờ bạn bè”. Bạn bè vô cùng quan trọng trong cuộc sống. Kết bạn vừa là một nét văn hóa, vừa là một môn nghệ thuật sống.",
            },
            {
                "zh": "中国人的交友观可以用八个字来形容，那就是“有福同享，有难同当”，你有什么高兴或者好的事情，说出来与朋友分享；你有什么难处，说出来与朋友一起想解决的办法。",
                "py": "Zhōngguórén de jiāoyǒuguān kěyǐ yòng bā gè zì lái xíngróng, nà jiùshì “yǒu fú tóng xiǎng, yǒu nàn tóng dāng”, nǐ yǒu shénme gāoxìng huòzhě hǎo de shìqing, shuō chūlái yǔ péngyou fēnxiǎng; nǐ yǒu shénme nánchu, shuō chūlái yǔ péngyou yīqǐ xiǎng jiějué de bànfǎ.",
                "vi": "Quan niệm kết bạn của người Trung Quốc có thể gói gọn trong tám chữ: “Có phúc cùng hưởng, có họa cùng chia” — có chuyện vui thì chia sẻ với bạn, có khó khăn thì cùng bạn tìm cách giải quyết.",
            },
            {
                "zh": "多为他人想想，站在别人的立场上想问题更容易获得一份友谊。",
                "py": "Duō wèi tārén xiǎngxiang, zhàn zài biérén de lìchǎng shàng xiǎng wèntí gèng róngyì huòdé yī fèn yǒuyì.",
                "vi": "Nghĩ nhiều hơn cho người khác, đặt mình vào vị trí đối phương thì sẽ càng dễ dàng có được một tình bạn chân thành.",
            },
        ],
    },
    3: {
        "title_zh": "文化 · 中山装和旗袍",
        "title_vi": "Văn hóa · Âu phục Trung Sơn và Sườn xám (中山装和旗袍)",
        "sentences": [
            {
                "zh": "中山装和旗袍分别是中国男士和女士的传统正式服装。",
                "py": "Zhōngshānzhuāng hé qípáo fēnbié shì Zhōngguó nánshì hé nǚshì de chuántǒng zhèngshì fúzhuāng.",
                "vi": "Âu phục Trung Sơn và sườn xám lần lượt là trang phục trang trọng truyền thống của nam giới và nữ giới Trung Quốc.",
            },
            {
                "zh": "“中山装”是中国民主革命的开拓者孙中山先生综合了西式服装与中式服装的特点设计出来的。它的直翻领代表孙中山严谨的治国理念，四个口袋代表中国四种传统的道德思想，即礼、义、廉、耻。",
                "py": "“Zhōngshānzhuāng” shì Zhōngguó mínzhǔ gémìng de kāituòzhě Sūn Zhōngshān xiānsheng zōnghé le Xīshì fúzhuāng yǔ Zhōngshì fúzhuāng de tèdiǎn shèjì chūlái de. Tā de zhífānlǐng dàibiǎo Sūn Zhōngshān yánjǐn de zhìguó lǐniàn, sì gè kǒudài dàibiǎo Zhōngguó sì zhǒng chuántǒng de dàodé sīxiǎng, jí lǐ, yì, lián, chǐ.",
                "vi": "“Trung Sơn trang” do ông Tôn Trung Sơn kết hợp ưu điểm trang phục phương Tây và Trung Hoa thiết kế nên. Cổ áo đứng tượng trưng cho tư tưởng trị quốc nghiêm cẩn; bốn túi áo tượng trưng cho bốn đức tính truyền thống: Lễ, Nghĩa, Liêm, Sỉ.",
            },
            {
                "zh": "旗袍，被当代国际服装界誉为“东方女装”的代表，旗袍的造型与妇女的体态相适合，线条简单，优美大方。在电影、电视、时装展中经常会看到，现在女人穿旗袍已经成了一种时尚。",
                "py": "Qípáo, bèi dāngdài guójì fúzhuāngjiè yùwéi “Dōngfāng nǚzhuāng” de dàibiǎo, qípáo de zàoxíng yǔ fùnǚ de tǐtài xiāng shìhé, xiàntiáo jiǎndān, yōuměi dàfāng. Zài diànyǐng, diànshì, shízhuāngzhǎn zhōng jīngcháng huì kàndào, xiànzài nǚrén chuān qípáo yǐjīng chéng le yī zhǒng shíshàng.",
                "vi": "Sườn xám được giới thời trang quốc tế tôn vinh là đại diện của “nữ phục phương Đông”, kiểu dáng ôm hợp vóc dáng phụ nữ, đường nét giản dị mà thanh lịch, duyên dáng. Hiện nay mặc sườn xám đã trở thành một phong cách thời trang.",
            },
        ],
    },
    4: {
        "title_zh": "文化 · 授人以鱼不如授人以渔",
        "title_vi": "Văn hóa · Trao con cá không bằng dạy cách câu cá",
        "sentences": [
            {
                "zh": "中国有句话叫“授人以鱼不如授人以渔（shòu rén yǐ yú bùrú shòu rén yǐ yú）”，意思是说传授给人既有知识或财富等，不如传授给人学习知识或获得财富的方法。",
                "py": "Zhōngguó yǒu jù huà jiào “shòu rén yǐ yú bùrú shòu rén yǐ yú”, yìsi shì shuō chuánshòu gěi rén jìyǒu zhīshi huò cáifù děng, bùrú chuánshòu gěi rén xuéxí zhīshi huò huòdé cáifù de fāngfǎ.",
                "vi": "Trung Quốc có câu “Thụ nhân dĩ ngư bất như thụ nhân dĩ ngư” (cho người con cá không bằng dạy cách câu cá), nghĩa là trao sẵn kiến thức hay tài sản không bằng trao phương pháp học hỏi và tạo ra tài sản.",
            },
            {
                "zh": "这句话道理其实很简单，“鱼”是目的，“渔（钓鱼）”是方法，如果想永远有鱼吃，那就要学会钓鱼的方法。",
                "py": "Zhè jù huà dàolǐ qíshí hěn jiǎndān, “yú” shì mùdì, “yú (diàoyú)” shì fāngfǎ, rúguǒ xiǎng yǒngyuǎn yǒu yú chī, nà jiù yào xuéhuì diàoyú de fāngfǎ.",
                "vi": "Đạo lý câu này rất giản dị: “cá” là mục đích, “câu cá” là phương pháp; muốn mãi mãi có cá ăn thì phải học được cách câu cá.",
            },
            {
                "zh": "在工作中也是这样，如果别人遇到困难，最好的办法不是替他完成工作，而是教给他解决问题、克服困难的方法。",
                "py": "Zài gōngzuò zhōng yě shì zhèyàng, rúguǒ biérén yùdào kùnnan, zuì hǎo de bànfǎ búshì tì tā wánchéng gōngzuò, érshì jiāo gěi tā jiějué wèntí, kèfú kùnnan de fāngfǎ.",
                "vi": "Trong công việc cũng vậy: khi người khác gặp khó khăn, cách tốt nhất không phải làm thay họ mà là hướng dẫn họ phương pháp giải quyết vấn đề và vượt qua thử thách.",
            },
        ],
    },
    5: {
        "title_zh": "文化 · 中国人的购物习惯",
        "title_vi": "Văn hóa · Thói quen mua sắm của người Trung Quốc",
        "sentences": [
            {
                "zh": "购物是我们生活中几乎每天都要发生的事情。目前很多商场集购物、休闲、娱乐、餐饮等多种功能于一体，可以满足一个家庭所有成员的需求。逛商场已经成为人们家庭生活的一部分。",
                "py": "Gòuwù shì wǒmen shēnghuó zhōng jīhū měitiān dōu yào fāshēng de shìqing. Mùqián hěn duō shāngchǎng jí gòuwù, xiūxián, yúlè, cānyǐn děng duō zhǒng gōngnéng yú yītǐ, kěyǐ mǎnzú yī gè jiātíng suǒyǒu chéngyuán de xūqiú. Guàng shāngchǎng yǐjīng chéngwéi rénmen jiātíng shēnghuó de yī bùfen.",
                "vi": "Mua sắm gần như diễn ra hằng ngày trong cuộc sống. Hiện nay nhiều trung tâm thương mại tích hợp mua sắm, nghỉ ngơi, giải trí và ẩm thực, đáp ứng nhu cầu của cả gia đình và trở thành một phần đời sống thường nhật.",
            },
            {
                "zh": "在一些小店里买东西还可以砍价，如果掌握一些砍价的方法，你就可以用更低的价格买到你想要的东西。",
                "py": "Zài yīxiē xiǎodiàn lǐ mǎi dōngxi hái kěyǐ kǎnjià, rúguǒ zhǎngwò yīxiē kǎnjià de fāngfǎ, nǐ jiù kěyǐ yòng gèng dī de jiàgé mǎidào nǐ xiǎngyào de dōngxi.",
                "vi": "Khi mua đồ ở một số cửa hàng nhỏ còn có thể mặc cả; nếu nắm được vài mẹo trả giá, bạn có thể mua được món đồ mình thích với giá thấp hơn.",
            },
            {
                "zh": "另外，现在网上购物也越来越流行了。总之，人们购物的方式越来越丰富了。",
                "py": "Lìngwài, xiànzài wǎngshàng gòuwù yě yuèláiyuè liúxíng le. Zǒngzhī, rénmen gòuwù de fāngshì yuèláiyuè fēngfù le.",
                "vi": "Ngoài ra, mua sắm trực tuyến ngày càng thịnh hành. Tóm lại, hình thức mua sắm của mọi người ngày một phong phú hơn.",
            },
        ],
    },
    6: {
        "title_zh": "文化 · 绿色食品",
        "title_vi": "Văn hóa · Thực phẩm xanh (绿色食品)",
        "sentences": [
            {
                "zh": "绿色食品主要是指那种在整个生产过程中都没有污染的、食用安全的食品。",
                "py": "Lǜsè shípǐn zhǔyào shì zhǐ nà zhǒng zài zhěnggè shēngchǎn guòchéng zhōng dōu méiyǒu wūrǎn de, shíyòng ānquán de shípǐn.",
                "vi": "Thực phẩm xanh chủ yếu chỉ loại thực phẩm không bị ô nhiễm trong suốt quá trình sản xuất và an toàn khi sử dụng.",
            },
            {
                "zh": "中国的第一批绿色食品是在1990年北京亚运会期间上市的。它一出现就受到了广大市民的欢迎。",
                "py": "Zhōngguó de dì yī pī lǜsè shípǐn shì zài yījiǔjiǔlíng nián Běijīng Yàyùnhuì qījiān shàngshì de. Tā yī chūxiàn jiù shòudào le guǎngdà shìmín de huānyíng.",
                "vi": "Lô thực phẩm xanh đầu tiên của Trung Quốc ra mắt thị trường vào dịp Á vận hội Bắc Kinh năm 1990 và vừa xuất hiện đã được đông đảo người dân đón nhận.",
            },
            {
                "zh": "绿色食品的价格一般高于普通食品，但是绿色食品对身体有好处，而且对于保护环境有着巨大的意义。",
                "py": "Lǜsè shípǐn de jiàgé yībān gāoyú pǔtōng shípǐn, dànshì lǜsè shípǐn duì shēntǐ yǒu hǎochu, érqiě duìyú bǎohù huánjìng yǒuzhe jùdà de yìyì.",
                "vi": "Giá thực phẩm xanh nhìn chung cao hơn thực phẩm thường, nhưng rất tốt cho sức khỏe và có ý nghĩa to lớn đối với việc bảo vệ môi trường.",
            },
        ],
    },
    7: {
        "title_zh": "文化 · 太极和太极拳",
        "title_vi": "Văn hóa · Thái Cực và Thái Cực Quyền (太极和太极拳)",
        "sentences": [
            {
                "zh": "太极是中国古代哲学思想中重要的基本概念，指宇宙的本原。太极拳是一种以太极阴阳为基本理念，结合艺术、中医等理论的一种武术拳法。",
                "py": "Tàijí shì Zhōngguó gǔdài zhéxué sīxiǎng zhōng zhòngyào de jīběn gàiniàn, zhǐ yǔzhòu de běnyuán. Tàijíquán shì yī zhǒng yǐ Tàijí yīnyáng wéi jīběn lǐniàn, jiéhé yìshù, Zhōngyī děng lǐlùn de yī zhǒng wǔshù quánfǎ.",
                "vi": "Thái Cực là khái niệm cơ bản quan trọng trong triết học cổ đại Trung Hoa, chỉ cội nguồn vũ trụ. Thái Cực Quyền là môn võ lấy lý niệm âm dương Thái Cực làm gốc, kết hợp nghệ thuật và y học cổ truyền.",
            },
            {
                "zh": "太极拳动作柔和，速度比较慢，而且学起来也不难，尤其适合中老年人练习。每个人可以根据自己的身体情况，选择合适的运动量。",
                "py": "Tàijíquán dòngzuò róuhé, sùdù bǐjiào màn, érqiě xué qǐlái yě bù nán, yóuqí shìhé zhōnglǎoniánrén liànxí. Měi gè rén kěyǐ gēnjù zìjǐ de shēntǐ qíngkuàng, xuǎnzé héshì de yùndòngliàng.",
                "vi": "Động tác Thái Cực Quyền mềm mại, tốc độ chậm và không khó học, đặc biệt thích hợp với người trung niên và cao tuổi. Ai cũng có thể chọn lượng vận động phù hợp thể trạng.",
            },
            {
                "zh": "经常练习太极拳，不仅可以保持身体健康，而且还能提高人的修养。",
                "py": "Jīngcháng liànxí Tàijíquán, bùjǐn kěyǐ bǎochí shēntǐ jiànkāng, érqiě hái néng tígāo rén de xiūyǎng.",
                "vi": "Thường xuyên luyện Thái Cực Quyền không chỉ giúp giữ gìn sức khỏe mà còn nâng cao tu dưỡng tinh thần.",
            },
        ],
    },
    8: {
        "title_zh": "文化 · 中国人眼中的“红”与“白”",
        "title_vi": "Văn hóa · Màu “Đỏ” và màu “Trắng” trong mắt người Trung Quốc",
        "sentences": [
            {
                "zh": "红色和白色在中西方文化中有不同的意义。",
                "py": "Hóngsè hé báisè zài Zhōng-Xīfāng wénhuà zhōng yǒu bùtóng de yìyì.",
                "vi": "Màu đỏ và màu trắng mang ý nghĩa khác nhau trong văn hóa Trung Quốc và phương Tây.",
            },
            {
                "zh": "中国人喜欢红色，因为它象征着吉祥、喜庆，代表生活红红火火，特别是人们结婚时，家里到处都是红色，所以结婚又称为“红事儿”；",
                "py": "Zhōngguórén xǐhuan hóngsè, yīnwèi tā xiàngzhēngzhe jíxiáng, xǐqìng, dàibiǎo shēnghuó hónghóng-huǒhuǒ, tèbié shì rénmen jiéhūn shí, jiā lǐ dàochù dōu shì hóngsè, suǒyǐ jiéhūn yòu chēngwéi “hóngshìr”;",
                "vi": "Người Trung Quốc thích màu đỏ vì tượng trưng cho may mắn, hỷ sự và cuộc sống rực rỡ phát đạt; nhất là dịp cưới hỏi đâu đâu cũng đỏ nên việc cưới còn gọi là “hồng sự” (红事儿).",
            },
            {
                "zh": "白色在中国除了表示干净、纯洁的意思以外，还象征着悲伤、死亡。要是你看到有人家里到处是白色的花和布时，这说明他们家有“白事儿”，家里一定是有人去世了。",
                "py": "Báisè zài Zhōngguó chúle biǎoshì gānjìng, chúnjié de yìsi yǐwài, hái xiàngzhēngzhe bēishāng, sǐwáng. Yàoshi nǐ kàndào yǒurén jiā lǐ dàochù shì báisè de huā hé bù shí, zhè shuōmíng tāmen jiā yǒu “báishìr”, jiā lǐ yīdìng shì yǒurén qùshì le.",
                "vi": "Màu trắng ở Trung Quốc ngoài ý nghĩa sạch sẽ, thuần khiết còn tượng trưng cho tang thương và cái chết. Nếu thấy nhà ai treo khắp nơi hoa trắng vải trắng thì tức là nhà đó có “bạch sự” (白事儿 — tang lễ).",
            },
        ],
    },
    9: {
        "title_zh": "文化 · 成功的秘诀",
        "title_vi": "Văn hóa · Bí quyết thành công (成功的秘诀)",
        "sentences": [
            {
                "zh": "中国有句俗话，叫作“千里之行，始于足下”。它告诉我们，要想成功必须从小事做起，并且懂得坚持。",
                "py": "Zhōngguó yǒu jù súhuà, jiàozuò “qiān lǐ zhī xíng, shǐ yú zú xià”. Tā gàosu wǒmen, yào xiǎng chénggōng bìxū cóng xiǎoshì zuòqǐ, bìngqiě dǒngde jiānchí.",
                "vi": "Trung Quốc có câu tục ngữ “Thiên lý chi hành, thủy ư túc hạ” (hành trình ngàn dặm bắt đầu từ một bước chân). Câu nói nhắn nhủ rằng muốn thành công phải bắt đầu từ việc nhỏ và biết kiên trì.",
            },
            {
                "zh": "世间最容易的事是坚持，最难的事也是坚持。说它容易，是因为只要愿意做，人人能做到；说它难，是因为真正能做到的，终究只是少数人。",
                "py": "Shìjiān zuì róngyì de shì shì jiānchí, zuì nán de shì yě shì jiānchí. Shuō tā róngyì, shì yīnwèi zhǐyào yuànyì zuò, rénrén néng zuòdào; shuō tā nán, shì yīnwèi zhēnzhèng néng zuòdào de, zhōngjiū zhǐshì shǎoshùrén.",
                "vi": "Chuyện dễ nhất thế gian là kiên trì, khó nhất cũng là kiên trì. Dễ vì chỉ cần muốn thì ai cũng làm được; khó vì người thực sự giữ được đến cùng rốt cuộc chỉ là thiểu số.",
            },
            {
                "zh": "成功在于坚持，这是一个并不神秘的秘诀。如果在努力的过程中遇到困难，也不要放弃。",
                "py": "Chénggōng zàiyú jiānchí, zhè shì yī gè bìng bù shénmì de mìjué. Rúguǒ zài nǔlì de guòchéng zhōng yùdào kùnnan, yě búyào fàngqì.",
                "vi": "Thành công nằm ở sự kiên trì — đó là bí quyết không hề thần bí chút nào. Nếu trong quá trình nỗ lực gặp khó khăn, cũng đừng bỏ cuộc nhé.",
            },
        ],
    },
    10: {
        "title_zh": "文化 · 知足常乐",
        "title_vi": "Văn hóa · Tri túc thường lạc (知足常乐)",
        "sentences": [
            {
                "zh": "中国有个成语叫“知足常乐”。简单地说就是知道满足，才会快乐。",
                "py": "Zhōngguó yǒu gè chéngyǔ jiào “zhīzú chánglè”. Jiǎndān de shuō jiùshì zhīdào mǎnzú, cái huì kuàilè.",
                "vi": "Trung Quốc có thành ngữ “Tri túc thường lạc”. Nói giản dị là biết đủ thì mới luôn vui vẻ, hạnh phúc.",
            },
            {
                "zh": "人生的最高境界是心情愉快，金钱并不是唯一追求的目标，还有其他更重要的东西。比如，你有一个健康的身体、一个知心的爱人、一个温暖幸福的家庭、一份自己喜爱的工作，这些都不是用金钱能买到的。",
                "py": "Rénshēng de zuìgāo jìngjiè shì xīnqíng yúkuài, jīnqián bìng búshì wéiyī zhuīqiú de mùbiāo, hái yǒu qítā gèng zhòngyào de dōngxi. Bǐrú, nǐ yǒu yī gè jiànkāng de shēntǐ, yī gè zhīxīn de àirén, yī gè wēnnuǎn xìngfú de jiātíng, yī fèn zìjǐ xǐ'ài de gōngzuò, zhèxiē dōu búshì yòng jīnqián néng mǎidào de.",
                "vi": "Cảnh giới cao nhất của đời người là tâm trạng vui tươi; tiền bạc không phải mục tiêu duy nhất. Sức khỏe, người bạn đời tri kỷ, gia đình ấm áp và công việc mình yêu thích đều là những điều tiền không mua được.",
            },
            {
                "zh": "知足常乐，可以使你的生活每天都阳光灿烂，春暖花开。",
                "py": "Zhīzú chánglè, kěyǐ shǐ nǐ de shēnghuó měitiān dōu yángguāng cànlàn, chūnnuǎn-huākāi.",
                "vi": "Biết đủ thường vui sẽ khiến cuộc sống của bạn ngày nào cũng rực rỡ nắng ấm, xuân nở hoa tươi.",
            },
        ],
    },
}
