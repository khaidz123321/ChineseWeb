/* ============================================================
   HánXuôi — Secret Hidden Achievements & Surprise Study Hints
   100% hidden until unlocked (no progress bars, no spoiler lists).
   Persists locally in `hanxuoi_secrets_v1`.
   ============================================================ */

const SecretHints = {
  KEY: "hanxuoi_secrets_v1",
  _queue: [],
  _showing: false,
  _listening: false,

  // 14 hidden milestones with genuinely useful HSK 4 hints (VI + pure ZH)
  CATALOG: [
    {
      id: "first_spark",
      icon: "✨",
      sticker: "cheer",
      title_vi: "Tia lửa đầu tiên",
      title_zh: "第一道火花",
      msg_vi: "Chúc mừng bạn đã đặt viên gạch đầu tiên cho hành trình HSK 4!",
      msg_zh: "恭喜你迈出 HSK 4 学习旅程的第一步！",
      hint_vi: "Mẹo nhỏ: Sau khi học xong 1 bài, ôn lại đúng Cue Card của bài đó vào ngày hôm sau giúp nhớ lâu gấp đôi.",
      hint_zh: "小贴士：学完一课后，第二天再复习本课抽认卡，记忆效果能翻倍哦。",
    },
    {
      id: "cue_explorer",
      icon: "🃏",
      sticker: "good",
      title_vi: "Người lật thẻ tò mò",
      title_zh: "翻卡探索者",
      msg_vi: "Nhịp ôn thẻ của bạn đang vào guồng rất mượt rồi đó!",
      msg_zh: "你的抽认卡复习节奏非常流畅！",
      hint_vi: "Mẹo Cue Card: Hãy thử chế độ Nghe đoán trước khi nhìn chữ Hán — tai quen âm giúp phản xạ nhanh hẳn khi thi Nghe HSK 4.",
      hint_zh: "抽认卡秘籍：先用“听音辨词”训练耳朵，再看汉字，听力反应会快很多。",
    },
    {
      id: "cue_master_30",
      icon: "🧠",
      sticker: "high",
      title_vi: "Trí nhớ bền bỉ",
      title_zh: "超强记忆达人",
      msg_vi: "Không ngờ bạn đã đi qua một chặng dài các thẻ ôn mà vẫn giữ lửa cực tốt!",
      msg_zh: "不知不觉你已经复习了好多卡片，状态超棒！",
      hint_vi: "Bí kíp 2 giây: Từ nào cứ bấm Quên hoài, hãy mở Bộ thủ & ví dụ rồi tự đặt 1 câu hài hước gắn với chuyện của chính bạn.",
      hint_zh: "两秒记忆法：遇到总忘的词，点开“部件拆解”，用它造一个和自己有关的搞笑句子。",
    },
    {
      id: "radical_detective",
      icon: "🧩",
      sticker: "good",
      title_vi: "Thám tử bộ thủ",
      title_zh: "部首侦探",
      msg_vi: "Bạn rất biết cách nhìn sâu vào cấu tạo chữ Hán — đúng chất người học thông minh!",
      msg_zh: "你很擅长拆解汉字结构，学习方法非常聪明！",
      hint_vi: "Mẹo nhận chữ: Hơn 80% chữ Hán là hình thanh — 1 bên gợi nghĩa (như 氵 nước, 心/⺗ cảm xúc), 1 bên gợi âm đọc.",
      hint_zh: "识字诀窍：80%以上的常用汉字都是形声字，形旁表义（如氵与水有关），声旁提示读音。",
    },
    {
      id: "stroke_craft",
      icon: "✍️",
      sticker: "high",
      title_vi: "Nghệ nhân bút thuận",
      title_zh: "笔顺小匠人",
      msg_vi: "Nét chữ tay của bạn đang ngày càng vững và đều tay hơn rồi!",
      msg_zh: "你的手写笔画越来越稳、越来越工整啦！",
      hint_vi: "Khẩu quyết bút thuận: Ngang trước Sổ sau, Trên trước Dưới sau, Trong trước Đóng cửa sau — nhớ chữ tự nhiên không gượng.",
      hint_zh: "笔顺口诀：先横后竖，先上后下，先里头后封口——写对笔顺，字形自然美观又好记。",
    },
    {
      id: "listener_ear",
      icon: "🎧",
      sticker: "good",
      title_vi: "Đôi tai nhạy bén",
      title_zh: "灵敏双耳",
      msg_vi: "Bạn đã kiên nhẫn luyện tai cực kỳ nghiêm túc!",
      msg_zh: "你的听力训练非常专注认真！",
      hint_vi: "Mẹo phòng thi HSK 4: Khi băng đang đọc phần giới thiệu, hãy đọc lướt nhanh 4 đáp án để đoán trước chủ đề hội thoại.",
      hint_zh: "HSK 4 听力技巧：趁播音读例题时，快速浏览四个选项，提前预判对话场景与问题。",
    },
    {
      id: "text_scholar",
      icon: "📖",
      sticker: "high",
      title_vi: "Mọt sách bài khóa",
      title_zh: "课文小书虫",
      msg_vi: "Đọc kỹ từng câu bài khóa chính là bí quyết nắm trọn ngữ cảnh HSK 4!",
      msg_zh: "精读每一篇课文，正是拿下 HSK 4 语感的秘密武器！",
      hint_vi: "Mẹo đọc hiểu: Khi đọc bài khóa, đánh dấu các cặp liên từ vàng như 不仅……而且……, 即使……也……, 不管……都…….",
      hint_zh: "阅读加分法：读课文时多留意“不仅……而且……”“即使……也……”“不管……都……”等关联词。",
    },
    {
      id: "grammar_whiz",
      icon: "🪄",
      sticker: "high",
      title_vi: "Phù thủy ngữ pháp",
      title_zh: "语法魔法师",
      msg_vi: "Những bẫy ngữ pháp khó nhằn cũng chẳng làm khó được bạn nữa rồi!",
      msg_zh: "那些容易混淆的语法陷阱，越来越难不倒你啦！",
      hint_vi: "Mẹo phân biệt từ gần nghĩa (刚/刚才, 适合/合适): thử đặt từ đó trước chủ ngữ hoặc trước phủ định 不/没 để nhận diện tức thì.",
      hint_zh: "辨析小窍门：遇到近义词（如刚/刚才），试着把它放在主语前或“不/没”前，用法立刻清晰。",
    },
    {
      id: "pure_zh_brave",
      icon: "🐉",
      sticker: "cheer",
      title_vi: "Dũng sĩ thuần Trung",
      title_zh: "纯中文勇士",
      msg_vi: "Thật dũng cảm khi tự mình bước vào không gian 100% tiếng Trung!",
      msg_zh: "真厉害，你已经勇敢地进入纯中文沉浸模式啦！",
      hint_vi: "Mẹo tăng tốc: Ở chế độ 中文, bôi đen bất kỳ cụm từ nào để xem nghĩa tức thì — tập tư duy thẳng không dịch thầm!",
      hint_zh: "沉浸小贴士：在中文模式下划选任意词组即可即时查词，慢慢养成直接用中文思考的习惯！",
    },
    {
      id: "note_keeper",
      icon: "📒",
      sticker: "good",
      title_vi: "Chủ nhân sổ tay vàng",
      title_zh: "金笔记主人",
      msg_vi: "Tự chắt lọc kiến thức của riêng mình là cách học bền nhất!",
      msg_zh: "亲手整理自己的笔记，是最扎实的学习方式！",
      hint_vi: "Bí quyết giữ sổ tay gọn: Chỉ lưu đúng từ bạn hay nhầm hoặc muốn dùng khi nói — bộ thẻ nhẹ sẽ dễ duy trì mỗi ngày.",
      hint_zh: "精简笔记法：只收藏容易混淆或口语常用的词，卡包轻巧更容易每天坚持复习。",
    },
    {
      id: "hot_streak_5",
      icon: "🔥",
      sticker: "high",
      title_vi: "Bàn tay vàng đang cháy",
      title_zh: "手感火热",
      msg_vi: "Chuỗi trả lời đúng liền mạch của bạn đỉnh quá, bé mèo đứng hình ngưỡng mộ luôn!",
      msg_zh: "连续答对的好手感太耀眼了，小猫都为你鼓掌！",
      hint_vi: "Mẹo giữ phong độ: Đừng vội tăng tốc quá nhanh — mỗi lần làm đúng hãy đọc lướt lại câu gốc 1 giây để in sâu hơn.",
      hint_zh: "稳中求进：手感好时别急着抢速度，每答对一题多看一眼原句，记忆更牢固。",
    },
    {
      id: "comeback_heart",
      icon: "💪",
      sticker: "encourage",
      title_vi: "Trái tim bền bỉ",
      title_zh: "越挫越勇",
      msg_vi: "Bạn không bỏ cuộc sau vài câu khó mà còn quay lại chinh phục cực ngọt!",
      msg_zh: "面对难题没有放弃，反而漂亮地扳回一城！",
      hint_vi: "Sự thật thú vị: Bộ não nhớ những câu bạn từng làm sai rồi sửa đúng lâu gấp 3 lần so với câu đoán bừa trúng ngay.",
      hint_zh: "记忆规律：先做错再认真弄懂的题目，大脑留存时间比随手蒙对的题长三倍以上。",
    },
    {
      id: "night_owl",
      icon: "🌙",
      sticker: "companion",
      title_vi: "Cú đêm chăm chỉ",
      title_zh: "深夜小书虫",
      msg_vi: "Khuya rồi mà vẫn miệt mài tiếng Trung — nỗ lực thầm lặng này đáng nể thật sự!",
      msg_zh: "这么晚还在安静坚持学习，这份自律太令人佩服了！",
      hint_vi: "Mẹo khoa học: Ngủ ngon ngay sau 10 phút ôn từ vựng tối giúp não chuyển kiến thức từ trí nhớ ngắn sang dài hạn tốt nhất.",
      hint_zh: "科学记忆：睡前轻轻松松复习10分钟生词，睡眠会帮大脑把新词转存为长期记忆；也别熬太晚哦！",
    },
    {
      id: "early_bird",
      icon: "🌅",
      sticker: "cheer",
      title_vi: "Chim sớm đón nắng",
      title_zh: "早起小鸟",
      msg_vi: "Chào buổi sáng! Bạn bắt đầu ngày mới sớm hơn cả mặt trời luôn rồi!",
      msg_zh: "早安！你比太阳还先开启今天的中文打卡啦！",
      hint_vi: "Mẹo buổi sáng: Đọc to 1 đoạn bài khóa lúc đầu óc còn trong trẻo là khung giờ vàng để luyện thanh điệu và phản xạ nói.",
      hint_zh: "晨读黄金档：早晨头脑最清醒，大声朗读一段课文，对纠正声调和培养语感特别有效。",
    },
    // ===== 10 Harder / Rarer Hidden Milestones & Secret Easter Eggs (v44) =====
    {
      id: "unstoppable_12",
      rarity: "rare",
      icon: "⚡",
      sticker: "high",
      title_vi: "Cơn lốc 12 câu",
      title_zh: "十二连胜风暴",
      msg_vi: "Không thể tin nổi — chuỗi trả lời chuẩn xác liền mạch của bạn quá đẳng cấp!",
      msg_zh: "太惊人了！这一波超长连胜，你的状态简直所向披靡！",
      hint_vi: "Bí mật điểm 250+ HSK 4: Người giỏi không đọc từng chữ lẻ — họ quét theo cụm ý nghĩa (Chủ ngữ + Khung ngữ pháp + Động từ chính).",
      hint_zh: "HSK 4 高分秘诀：高手不逐字翻译，而是按意群扫读（主语 + 关联词框架 + 核心动词）。",
    },
    {
      id: "radical_scholar_20",
      rarity: "rare",
      icon: "🔍",
      sticker: "high",
      title_vi: "Học giả bộ thủ",
      title_zh: "部首小学者",
      msg_vi: "Bạn đã kiên nhẫn giải mã rất nhiều mặt chữ Hán khác nhau — nền tảng cực vững!",
      msg_zh: "你已经耐心拆解了好多不同的汉字，基本功扎实极了！",
      hint_vi: "Quy luật 40 bộ thủ vàng: Chỉ cần thuộc khoảng 40 bộ hay gặp nhất (氵, 亻, 讠, 扌, 心/⺗, 木, 口, 艹, 辶, 女, 钅, 贝), bạn đoán được nghĩa hơn nửa chữ HSK 4!",
      hint_zh: "40个核心部首法则：掌握最常见的约40个偏旁（氵、亻、讠、扌、心、木、口、艹、辶、钅、贝），就能猜出一大半 HSK 4 汉字的大意。",
    },
    {
      id: "calligrapher_10",
      rarity: "rare",
      icon: "🖌️",
      sticker: "high",
      title_vi: "Bút pháp cân đối",
      title_zh: "墨韵小书家",
      msg_vi: "Bạn luyện viết nét tay nghiêm túc thật sự — và đã có chữ đạt điểm cực đẹp!",
      msg_zh: "你认真练了这么多手写汉字，还拿到了超高评分！",
      hint_vi: "Mẹo ô chữ 田字格: Khi chữ có bộ 口 hoặc 日 bên trái (như 吗, 明, 唱), hãy viết nó nhỏ hơn và đặt cao hơn một chút để tổng thể chữ đứng vững như thư pháp!",
      hint_zh: "田字格平衡术：左边是“口”或“日”（如明、唱）时，通常写得偏小、偏上一点，整字立刻端正有神。",
    },
    {
      id: "cue_century",
      rarity: "epic",
      icon: "💯",
      sticker: "high",
      title_vi: "Cột mốc trăm thẻ",
      title_zh: "百卡破壁者",
      msg_vi: "Bạn đã lướt qua cả trăm thẻ ôn tập! Rào cản khó nhất của người học đã ở lại sau lưng!",
      msg_zh: "你已经闯过百张抽认卡大关！最难的起步坡道已经被你甩在身后了！",
      hint_vi: "Đường cong Ebbinghaus: Sau ngưỡng 100 thẻ đầu tiên, não bắt đầu tự tạo mạng lưới liên tưởng giữa từ cũ và từ mới — càng học về sau càng nhanh!",
      hint_zh: "艾宾浩斯拐点：跨过最初100张卡片后，大脑会自动把新词和旧词连成网络，越往后记词越省力。",
    },
    {
      id: "grammar_grandmaster",
      rarity: "epic",
      icon: "👑",
      sticker: "high",
      title_vi: "Bậc thầy khung câu",
      title_zh: "句型大宗师",
      msg_vi: "Một kho bài tập ngữ pháp và phân biệt từ khó nhằn đã bị bạn chinh phục gọn ghẽ!",
      msg_zh: "这么多容易混淆的语法和辨析题，全被你稳稳拿下了！",
      hint_vi: "Bẫy kinh điển đề thi HSK 4: 尽管 luôn nói sự thật đã xảy ra (đi với 但是/还是); 即使 luôn nói giả định (đi với 也). Nhớ đúng 1 cặp này ăn chắc điểm vàng!",
      hint_zh: "HSK 4 经典陷阱：“尽管”引出既定事实，常配“但是/还是”；“即使”引出假设让步，必配“也”。记住这一对稳拿关键分！",
    },
    {
      id: "polymath_4skills",
      rarity: "epic",
      icon: "🧭",
      sticker: "cheer",
      title_vi: "Toàn diện 4 kỹ năng",
      title_zh: "听说读写全能",
      msg_vi: "Hiếm ai rèn đều cả Nghe, Nói, Đọc lẫn Viết như bạn — trình độ lên chắc tay lắm!",
      msg_zh: "很少有人能把听、说、读、写四项都练得这么均衡，进步一定肉眼可见！",
      hint_vi: "Vòng lặp 4 kỹ năng: Nghe nạp âm thanh thật → Đọc nạp khung câu → Viết khóa mặt chữ → Nói biến kiến thức thành phản xạ của chính bạn.",
      hint_zh: "四技能闭环：听输入真实语音 → 读积累句型框架 → 写锁定字形结构 → 说把知识变成自己的肌肉记忆。",
    },
    {
      id: "midnight_witch",
      rarity: "epic",
      icon: "🌌",
      sticker: "companion",
      title_vi: "Tinh linh nửa đêm",
      title_zh: "午夜星光守望者",
      msg_vi: "Cả thành phố ngủ say rồi mà bạn vẫn giữ một ngọn đèn tiếng Trung sáng rực!",
      msg_zh: "整座城市都安静睡着了，你却还点着一盏学中文的小灯！",
      hint_vi: "Câu danh ngôn tiếng Trung dành cho bạn: “成功没有捷径，唯有坚持。” (Thành công không có đường tắt, chỉ có sự kiên trì.) — Xong câu này đi ngủ sớm giữ sức nhé!",
      hint_zh: "送你一句中文座右铭：“成功没有捷径，唯有坚持。”——做完这一题记得早点休息，好梦会帮你巩固记忆哦！",
    },
    {
      id: "brand_boop",
      rarity: "rare",
      icon: "🪭",
      sticker: "cheer",
      title_vi: "Mật mã chữ 顺",
      title_zh: "“顺”字彩蛋",
      msg_vi: "Ôi! Bạn tình cờ tìm thấy bí mật ẩn ngay trên logo của HánXuôi luôn!",
      msg_zh: "哇！你竟然发现了藏在左上角图标里的秘密彩蛋！",
      hint_vi: "Giải mã chữ 顺 (Thuận): bên trái là 川 (dòng sông chảy xuôi), bên phải là 页 (cái đầu) — học đúng phương pháp như nước xuôi dòng, mọi thứ sẽ dần trôi chảy!",
      hint_zh: "“顺”字拆解：左“川”象征顺流之水，右“页”为头首——顺着规律学中文，越学越顺畅，一路通关 HSK 4！",
    },
    {
      id: "unit_perfectionist",
      rarity: "legend",
      icon: "🏆",
      sticker: "high",
      title_vi: "Chinh phục trọn bài",
      title_zh: "整课满星通关",
      msg_vi: "Huyền thoại xuất hiện! Bạn đã hoàn thành trọn vẹn 100% Cue Card của cả một bài học!",
      msg_zh: "传说级成就达成！你已经完整通关了一整课全部抽认卡！",
      hint_vi: "Chân lý ít mà chất: Thuộc sâu 1 bài đến mức phản xạ không cần nghĩ còn mạnh gấp nhiều lần việc đọc lướt 5 bài rồi quên sạch.",
      hint_zh: "少即是多：把一整课练到脱口而出的条件反射，远胜过走马观花刷五课却记不牢。",
    },
    {
      id: "silent_scholar",
      rarity: "legend",
      icon: "💎",
      sticker: "high",
      title_vi: "Cảnh giới thuần Trung",
      title_zh: "纯中文大师",
      msg_vi: "Bạn vừa đạt chuỗi câu đúng liên tiếp ngay trong môi trường 100% tiếng Trung — quá nể!",
      msg_zh: "你居然在纯中文沉浸模式下连续答对五题，真正的语言高手！",
      hint_vi: "Cảnh giới cuối: Khi đọc một câu tiếng Trung mà hình ảnh tự hiện ra trong đầu — không còn phải dịch thầm qua tiếng Việt — bạn đã vượt qua bức tường lớn nhất!",
      hint_zh: "最高境界：当你读到一句中文，脑海里直接浮现画面而不再经过母语翻译时，你已经彻底打破了语言高墙！",
    },
  ],

  _load() {
    try {
      const raw = localStorage.getItem(this.KEY);
      const parsed = raw ? JSON.parse(raw) : {};
      return {
        unlocked: parsed.unlocked && typeof parsed.unlocked === "object" ? parsed.unlocked : {},
        counters: parsed.counters && typeof parsed.counters === "object" ? parsed.counters : {},
        session_streak: 0,
        session_zh_streak: 0,
        session_misses: 0,
      };
    } catch (_) {
      return { unlocked: {}, counters: {}, session_streak: 0, session_zh_streak: 0, session_misses: 0 };
    }
  },

  _state: null,
  _getState() {
    if (!this._state) this._state = this._load();
    return this._state;
  },
  _save() {
    const st = this._getState();
    try {
      localStorage.setItem(this.KEY, JSON.stringify({ unlocked: st.unlocked, counters: st.counters }));
    } catch (_) {}
  },

  _playSparkleChime(rarity = "common") {
    try {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) return;
      const ctx = new Ctx();
      const notes = rarity === "legend"
        ? [523.25, 659.25, 783.99, 1046.5, 1318.5, 1567.98]
        : rarity === "epic"
          ? [493.88, 659.25, 783.99, 987.77, 1318.5]
          : [523.25, 659.25, 783.99, 1046.5];
      notes.forEach((freq, idx) => {
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = rarity === "legend" ? "sine" : "triangle";
        osc.frequency.value = freq;
        const t = ctx.currentTime + idx * (rarity === "legend" ? 0.07 : 0.08);
        gain.gain.setValueAtTime(0.0001, t);
        gain.gain.exponentialRampToValueAtTime(rarity === "legend" ? 0.11 : 0.09, t + 0.02);
        gain.gain.exponentialRampToValueAtTime(0.0001, t + 0.42);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start(t);
        osc.stop(t + 0.45);
      });
    } catch (_) {}
  },

  _boopTimes: [],
  init() {
    if (this._listening || typeof window === "undefined") return;
    this._listening = true;
    window.addEventListener("hanxuoi:saved", () => this.evaluateProgress());
    document.addEventListener("click", (e) => {
      if (e.target && e.target.closest && e.target.closest(".brand-mark")) {
        const now = Date.now();
        this._boopTimes = this._boopTimes.filter((t) => now - t < 4000);
        this._boopTimes.push(now);
        if (this._boopTimes.length >= 7) {
          this._boopTimes = [];
          this.unlock("brand_boop");
        }
      }
    });
  },

  unlock(id, silent = false) {
    const st = this._getState();
    if (st.unlocked[id]) return false;
    const item = this.CATALOG.find((x) => x.id === id);
    if (!item) return false;
    st.unlocked[id] = { at: Date.now() };
    this._save();
    if (!silent) {
      this._queue.push(item);
      this._flushQueue();
    }
    return true;
  },

  _DECK_TOTALS: { 1: 110, 2: 103, 3: 107, 4: 106, 5: 112, 6: 108, 7: 113, 8: 103, 9: 108, 10: 103 },

  _getProgressCounts() {
    let raw = {};
    try {
      raw = JSON.parse(localStorage.getItem("hanxuoi_item_progress_v1") || "{}");
    } catch (_) {}
    const size = (ns) => (raw[ns] && typeof raw[ns] === "object" ? Object.keys(raw[ns]).length : 0);
    const cueKeys = raw.cue_done && typeof raw.cue_done === "object" ? Object.keys(raw.cue_done) : [];
    let fullDeck = false;
    for (let u = 1; u <= 10; u++) {
      const cnt = cueKeys.filter((k) => k.startsWith(`u${u}-`)).length;
      if (cnt >= (this._DECK_TOTALS[u] || 100)) { fullDeck = true; break; }
    }
    return {
      cue_done: cueKeys.length,
      full_deck: fullDeck,
      wbl: size("wbl"),
      reading: size("kewen_qa") + size("wbr"),
      kewen_qa: size("kewen_qa"),
      writing: size("wbw_order") + size("wbw_pic"),
      grammar: size("grammar_qz") + size("cmp") + size("lx2"),
      total_items: cueKeys.length + size("wbl") + size("kewen_qa") + size("grammar_qz") + size("cmp") + size("lx2") + size("ext") + size("wbr") + size("wbw_order") + size("wbw_pic"),
    };
  },

  evaluateProgress() {
    const p = this._getProgressCounts();
    const st = this._getState();
    if (p.total_items >= 1) this.unlock("first_spark");
    if (p.cue_done >= 10) this.unlock("cue_explorer");
    if (p.cue_done >= 30) this.unlock("cue_master_30");
    if (p.cue_done >= 100) this.unlock("cue_century");
    if (p.full_deck) this.unlock("unit_perfectionist");
    if (p.wbl >= 5) this.unlock("listener_ear");
    if (p.kewen_qa >= 5) this.unlock("text_scholar");
    if (p.grammar >= 5) this.unlock("grammar_whiz");
    if (p.grammar >= 25) this.unlock("grammar_grandmaster");
    if (p.wbl >= 1 && p.reading >= 1 && p.writing >= 1 && (st.counters.speaking || 0) >= 1) {
      this.unlock("polymath_4skills");
    }
    this._checkTimeOfDay();
  },

  _checkTimeOfDay() {
    const p = this._getProgressCounts();
    const st = this._getState();
    const hasActivity = p.total_items >= 1 || (st.counters.answers || 0) >= 1;
    if (!hasActivity) return;
    const h = new Date().getHours();
    if (h >= 0 && h <= 2) this.unlock("midnight_witch");
    if (h >= 22 || h <= 4) this.unlock("night_owl");
    else if (h >= 5 && h <= 7) this.unlock("early_bird");
  },

  trackSkill(skill) {
    if (!skill) return;
    const st = this._getState();
    st.counters[skill] = (st.counters[skill] || 0) + 1;
    this._save();
    this.evaluateProgress();
  },

  trackBreakdown(word) {
    const st = this._getState();
    st.counters.breakdowns = (st.counters.breakdowns || 0) + 1;
    if (word) {
      const seen = Array.isArray(st.counters.seen_cb) ? st.counters.seen_cb : [];
      if (!seen.includes(word)) {
        seen.push(word);
        st.counters.seen_cb = seen.slice(-80);
      }
      if (st.counters.seen_cb.length >= 20) this.unlock("radical_scholar_20");
    }
    this._save();
    if (st.counters.breakdowns >= 5) this.unlock("radical_detective");
  },

  trackStroke(score, hanzi) {
    const st = this._getState();
    st.counters.strokes = (st.counters.strokes || 0) + 1;
    if (hanzi) {
      const seen = Array.isArray(st.counters.seen_strokes) ? st.counters.seen_strokes : [];
      if (!seen.includes(hanzi)) {
        seen.push(hanzi);
        st.counters.seen_strokes = seen.slice(-80);
      }
    }
    if (Number(score) >= 90) st.counters.stroke_high = (st.counters.stroke_high || 0) + 1;
    this._save();
    if (st.counters.strokes >= 3 || Number(score) >= 85) this.unlock("stroke_craft");
    if ((st.counters.seen_strokes || []).length >= 10 && (st.counters.stroke_high || 0) >= 1) {
      this.unlock("calligrapher_10");
    }
    this._checkTimeOfDay();
  },

  trackNote() {
    const st = this._getState();
    st.counters.notes = (st.counters.notes || 0) + 1;
    this._save();
    if (st.counters.notes >= 3) this.unlock("note_keeper");
  },

  trackLang(lang) {
    if (lang !== "zh") return;
    const st = this._getState();
    st.counters.zh_switches = (st.counters.zh_switches || 0) + 1;
    this._save();
    if (st.counters.zh_switches >= 1) this.unlock("pure_zh_brave");
  },

  trackAnswer(scoreOrOk) {
    const st = this._getState();
    const ok = typeof scoreOrOk === "boolean" ? scoreOrOk : Number(scoreOrOk) >= 75;
    const isZhMode = typeof I18N !== "undefined" && I18N.isZh();
    st.counters.answers = (st.counters.answers || 0) + 1;
    if (ok) {
      st.session_streak = (st.session_streak || 0) + 1;
      if (isZhMode) {
        st.session_zh_streak = (st.session_zh_streak || 0) + 1;
        if (st.session_zh_streak >= 5) this.unlock("silent_scholar");
      } else {
        st.session_zh_streak = 0;
      }
      if (st.session_misses >= 3) {
        this.unlock("comeback_heart");
        st.session_misses = 0;
      }
      if (st.session_streak >= 5) this.unlock("hot_streak_5");
      if (st.session_streak >= 12) this.unlock("unstoppable_12");
    } else {
      st.session_streak = 0;
      st.session_zh_streak = 0;
      st.session_misses = (st.session_misses || 0) + 1;
    }
    this._save();
    this._checkTimeOfDay();
  },

  getUnlockedList() {
    const st = this._getState();
    return this.CATALOG.filter((item) => st.unlocked[item.id]).map((item) => ({
      ...item,
      at: st.unlocked[item.id].at,
    })).sort((a, b) => (b.at || 0) - (a.at || 0));
  },

  _flushQueue() {
    if (this._showing || !this._queue.length) return;
    const item = this._queue.shift();
    this._showing = true;
    this._playSparkleChime(item.rarity || "common");
    this._showModal(item, this._queue.length > 0);
  },

  _rarityLabel(rarity, isZh) {
    if (rarity === "legend") return isZh ? "👑 传说彩蛋" : "👑 Huyền thoại";
    if (rarity === "epic") return isZh ? "💎 史诗彩蛋" : "💎 Cực hiếm";
    if (rarity === "rare") return isZh ? "✨ 稀有彩蛋" : "✨ Hiếm";
    return "";
  },

  _showModal(item, hasMore = false, isReplay = false) {
    const isZh = typeof I18N !== "undefined" && I18N.isZh();
    const esc = typeof Components !== "undefined" ? Components.esc : (s) => String(s || "");
    const stickerImg = (typeof CatStickers !== "undefined" && CatStickers.IMG && CatStickers.IMG[item.sticker]) || "/static/img/stickers/cat_cheer.png?v=11";
    const rarity = item.rarity || "common";
    const rTag = this._rarityLabel(rarity, isZh);

    let host = document.getElementById("secret-hint-overlay");
    if (!host) {
      host = document.createElement("div");
      host.id = "secret-hint-overlay";
      host.className = "secret-overlay";
      document.body.appendChild(host);
    }

    const sparkCnt = rarity === "legend" ? 18 : rarity === "epic" ? 15 : 12;
    const sparkles = Array.from({ length: sparkCnt }, (_, i) => `<i class="secret-spark s-${(i % 12) + 1}" style="--ang:${Math.round((360 / sparkCnt) * i)}deg"></i>`).join("");
    const banner = isReplay
      ? (isZh ? "✨ 已解锁秘密小贴士" : "✨ Bí mật đã mở khóa")
      : (isZh ? "🎉 恭喜！解锁了一个隐藏彩蛋" : "🎉 Chúc mừng! Bạn vừa mở khóa bí mật");

    host.innerHTML = `
      <div class="secret-card rarity-${rarity}" role="dialog" aria-modal="true">
        <div class="secret-sparkles" aria-hidden="true">${sparkles}</div>
        <div class="secret-banner-row">
          <div class="secret-banner">${esc(banner)}</div>
          ${rTag ? `<span class="secret-rarity-pill r-${rarity}">${esc(rTag)}</span>` : ""}
        </div>
        <div class="secret-stage">
          <div class="secret-glow"></div>
          <img src="${stickerImg}" alt="" class="secret-sticker" />
          <span class="secret-icon-badge">${item.icon}</span>
        </div>
        <h2 class="secret-title">${esc(isZh ? item.title_zh : item.title_vi)}</h2>
        <p class="secret-msg">${esc(isZh ? item.msg_zh : item.msg_vi)}</p>
        <div class="secret-hint-box">
          <div class="secret-hint-label">💡 ${isZh ? "专属学习锦囊" : "Gợi ý học tập dành riêng cho bạn"}</div>
          <div class="secret-hint-text">${esc(isZh ? item.hint_zh : item.hint_vi)}</div>
        </div>
        <div class="secret-actions">
          <button type="button" class="btn btn-primary" id="btn-secret-close">
            ${hasMore ? (isZh ? "查看下一个惊喜 →" : "Xem bất ngờ tiếp theo →") : (isZh ? "收进秘密本" : "Cất vào sổ bí mật")}
          </button>
        </div>
      </div>
    `;

    requestAnimationFrame(() => host.classList.add("is-open"));

    const close = () => {
      host.classList.remove("is-open");
      setTimeout(() => {
        if (!isReplay) {
          this._showing = false;
          this._flushQueue();
        }
      }, 220);
    };

    host.onclick = (e) => { if (e.target === host) close(); };
    document.getElementById("btn-secret-close")?.addEventListener("click", close);
  },

  openUnlockedById(id) {
    const item = this.CATALOG.find((x) => x.id === id);
    if (!item || !this._getState().unlocked[id]) return;
    this._showModal(item, false, true);
  },

  // Zero-spoiler trophy vault: ONLY displays unlocked items (never total/locked hints!)
  renderVaultSection() {
    const isZh = typeof I18N !== "undefined" && I18N.isZh();
    const esc = typeof Components !== "undefined" ? Components.esc : (s) => String(s || "");
    const unlocked = this.getUnlockedList();
    const headPill = unlocked.length
      ? (isZh ? `✨ 已发现 ${unlocked.length} 个彩蛋` : `✨ Đã khám phá ${unlocked.length} bí mật`)
      : (isZh ? "✨ 隐藏彩蛋等待发现" : "✨ Bí mật đang chờ bạn khám phá");

    const gridHtml = unlocked.length
      ? `<div class="secret-vault-grid">
           ${unlocked.map((it) => {
             const dt = it.at ? new Date(it.at).toLocaleDateString(isZh ? "zh-CN" : "vi-VN") : "";
             const rCls = it.rarity ? `r-${it.rarity}` : "r-common";
             const rTag = this._rarityLabel(it.rarity || "common", isZh);
             return `<button type="button" class="secret-vault-item ${rCls}" data-secret-replay="${esc(it.id)}">
               <span class="secret-vault-icon">${it.icon}</span>
               <span class="secret-vault-body">
                 <strong>${esc(isZh ? it.title_zh : it.title_vi)}</strong>
                 <small>${rTag ? `${esc(rTag)} · ` : ""}${esc(dt)}</small>
               </span>
             </button>`;
           }).join("")}
         </div>
         <div class="secret-mystery-note">${isZh ? "继续按自己的节奏学习，更多隐藏惊喜会在不经意间弹出~" : "Cứ học theo nhịp của riêng bạn — còn nhiều bất ngờ thú vị sẽ tự động bật ra khi bạn chạm đúng cột mốc ẩn~"}</div>`
      : `<div class="secret-empty-box">
           <span class="secret-empty-icon">🎁</span>
           <div>${isZh ? "这里藏着许多隐藏小彩蛋与学习锦囊，不会提前剧透条件。继续安心学习，达到某个时刻就会惊喜出现！" : "Nơi đây cất giữ nhiều bất ngờ & mẹo học HSK 4 bí mật (không tiết lộ trước điều kiện). Cứ học tự nhiên, đến đúng khoảnh khắc sẽ tự mở khóa!"}</div>
         </div>`;

    return `
      <section class="card stack-sm secret-vault-section">
        <div class="row-between" style="flex-wrap:wrap; gap:8px">
          <h3 style="margin:0; font-size:16px">🎁 ${isZh ? "秘密彩蛋本" : "Sổ tay bí mật"}</h3>
          <span class="pill pill-primary">${esc(headPill)}</span>
        </div>
        ${gridHtml}
      </section>
    `;
  },

  bindVaultEvents(root) {
    if (!root) return;
    root.querySelectorAll("[data-secret-replay]").forEach((btn) => {
      btn.addEventListener("click", () => this.openUnlockedById(btn.dataset.secretReplay));
    });
  },
};

SecretHints.init();
window.SecretHints = SecretHints;
