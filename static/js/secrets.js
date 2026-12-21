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
  ],

  _load() {
    try {
      const raw = localStorage.getItem(this.KEY);
      const parsed = raw ? JSON.parse(raw) : {};
      return {
        unlocked: parsed.unlocked && typeof parsed.unlocked === "object" ? parsed.unlocked : {},
        counters: parsed.counters && typeof parsed.counters === "object" ? parsed.counters : {},
        session_streak: 0,
        session_misses: 0,
      };
    } catch (_) {
      return { unlocked: {}, counters: {}, session_streak: 0, session_misses: 0 };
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

  _playSparkleChime() {
    try {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) return;
      const ctx = new Ctx();
      const notes = [523.25, 659.25, 783.99, 1046.5];
      notes.forEach((freq, idx) => {
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = "triangle";
        osc.frequency.value = freq;
        const t = ctx.currentTime + idx * 0.08;
        gain.gain.setValueAtTime(0.0001, t);
        gain.gain.exponentialRampToValueAtTime(0.09, t + 0.02);
        gain.gain.exponentialRampToValueAtTime(0.0001, t + 0.34);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start(t);
        osc.stop(t + 0.36);
      });
    } catch (_) {}
  },

  init() {
    if (this._listening || typeof window === "undefined") return;
    this._listening = true;
    window.addEventListener("hanxuoi:saved", () => this.evaluateProgress());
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

  _getProgressCounts() {
    let raw = {};
    try {
      raw = JSON.parse(localStorage.getItem("hanxuoi_item_progress_v1") || "{}");
    } catch (_) {}
    const size = (ns) => (raw[ns] && typeof raw[ns] === "object" ? Object.keys(raw[ns]).length : 0);
    return {
      cue_done: size("cue_done"),
      wbl: size("wbl"),
      kewen_qa: size("kewen_qa"),
      grammar: size("grammar_qz") + size("cmp") + size("lx2"),
      total_items: size("cue_done") + size("wbl") + size("kewen_qa") + size("grammar_qz") + size("cmp") + size("lx2") + size("ext") + size("wbr") + size("wbw_order") + size("wbw_pic"),
    };
  },

  evaluateProgress() {
    const p = this._getProgressCounts();
    if (p.total_items >= 1) this.unlock("first_spark");
    if (p.cue_done >= 10) this.unlock("cue_explorer");
    if (p.cue_done >= 30) this.unlock("cue_master_30");
    if (p.wbl >= 5) this.unlock("listener_ear");
    if (p.kewen_qa >= 5) this.unlock("text_scholar");
    if (p.grammar >= 5) this.unlock("grammar_whiz");
    this._checkTimeOfDay();
  },

  _checkTimeOfDay() {
    const p = this._getProgressCounts();
    const st = this._getState();
    const hasActivity = p.total_items >= 1 || (st.counters.answers || 0) >= 1;
    if (!hasActivity) return;
    const h = new Date().getHours();
    if (h >= 22 || h <= 4) this.unlock("night_owl");
    else if (h >= 5 && h <= 7) this.unlock("early_bird");
  },

  trackBreakdown() {
    const st = this._getState();
    st.counters.breakdowns = (st.counters.breakdowns || 0) + 1;
    this._save();
    if (st.counters.breakdowns >= 5) this.unlock("radical_detective");
  },

  trackStroke(score) {
    const st = this._getState();
    st.counters.strokes = (st.counters.strokes || 0) + 1;
    this._save();
    if (st.counters.strokes >= 3 || Number(score) >= 85) this.unlock("stroke_craft");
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
    st.counters.answers = (st.counters.answers || 0) + 1;
    if (ok) {
      st.session_streak = (st.session_streak || 0) + 1;
      if (st.session_misses >= 3) {
        this.unlock("comeback_heart");
        st.session_misses = 0;
      }
      if (st.session_streak >= 5) this.unlock("hot_streak_5");
    } else {
      st.session_streak = 0;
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
    this._playSparkleChime();
    this._showModal(item, this._queue.length > 0);
  },

  _showModal(item, hasMore = false, isReplay = false) {
    const isZh = typeof I18N !== "undefined" && I18N.isZh();
    const esc = typeof Components !== "undefined" ? Components.esc : (s) => String(s || "");
    const stickerImg = (typeof CatStickers !== "undefined" && CatStickers.IMG && CatStickers.IMG[item.sticker]) || "/static/img/stickers/cat_cheer.png?v=11";

    let host = document.getElementById("secret-hint-overlay");
    if (!host) {
      host = document.createElement("div");
      host.id = "secret-hint-overlay";
      host.className = "secret-overlay";
      document.body.appendChild(host);
    }

    const sparkles = Array.from({ length: 12 }, (_, i) => `<i class="secret-spark s-${i + 1}"></i>`).join("");
    const banner = isReplay
      ? (isZh ? "✨ 已解锁秘密小贴士" : "✨ Bí mật đã mở khóa")
      : (isZh ? "🎉 恭喜！解锁了一个隐藏彩蛋" : "🎉 Chúc mừng! Bạn vừa mở khóa bí mật");

    host.innerHTML = `
      <div class="secret-card" role="dialog" aria-modal="true">
        <div class="secret-sparkles" aria-hidden="true">${sparkles}</div>
        <div class="secret-banner">${esc(banner)}</div>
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
             return `<button type="button" class="secret-vault-item" data-secret-replay="${esc(it.id)}">
               <span class="secret-vault-icon">${it.icon}</span>
               <span class="secret-vault-body">
                 <strong>${esc(isZh ? it.title_zh : it.title_vi)}</strong>
                 <small>${esc(dt)}</small>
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
