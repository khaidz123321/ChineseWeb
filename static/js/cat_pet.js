/* ============================================================
   HánXuôi — Interactive 2D Pixel White Cat Pet & Cozy House
   - Enriched MIT oneko.gif pixel sprites (40 frames, 32x32)
   - Strict box-edge walking physics (walks ONLY along UI block top edges + floor)
   - Real parabolic jump solver, gravity, squash & stretch, ledge tracking on scroll
   - Drag & drop into Cozy Cat House ("chuồng") to rest/lock, drag/click out to roam
   - Realistic cat HFSM: idle/blink/tail, walk, zoomies, sit, loaf, groom, yawn,
     stretch, sleep, scratch_edge, pounce, jump, fall, drag, pet, alert
   - Bilingual interactive speech bubbles (VI + pure ZH 中文)
   ============================================================ */

const PixelCat = {
  KEY: "hanxuoi_cat_v1",
  SHEET: "./static/img/cat/white_cat_sheet.png?v=57",
  HOUSE_OPEN: "./static/img/cat/cat_house_open.png?v=57",
  HOUSE_CLOSED: "./static/img/cat/cat_house_closed.png?v=57",
  BOWL_FULL: "./static/img/cat/food_bowl_full.png?v=57",
  BOWL_HALF: "./static/img/cat/food_bowl_half.png?v=57",
  BOWL_EMPTY: "./static/img/cat/food_bowl_empty.png?v=57",

  SIZE: 48,            // rendered CSS px (1.5x crisp 32x32 pixel art)
  TILE: 32,
  GRAVITY: 1280,       // px/s^2
  WALK_SPEED: 58,      // px/s
  RUN_SPEED: 118,      // px/s

  // Real-time hunger & body condition constants (Date.now() clock, persists across sessions!)
  HUNGER_DECAY_AWAKE_PER_HR: 10.0,  // ~10%/hr awake -> ~4.5h full->hungry
  HUNGER_DECAY_REST_PER_HR: 4.5,    // ~4.5%/hr sleeping or tucked in house
  WEIGHT_LOSE_RATE_PER_HR: 0.75,    // gentle slimming when chubby/fat & not overfed
  WEIGHT_STARVE_RATE_PER_HR: 1.2,   // gradual weight loss when starving (hunger <= 20)
  WEIGHT_RECOVER_RATE_PER_HR: 0.65, // gentle recovery when well-fed (hunger > 65)
  OFFLINE_CAP_SEC: 48 * 3600,       // cap single offline catch-up at 48h
  BEG_COOLDOWN_MS: 10 * 60 * 1000,  // max 1 hungry beg every 10 real minutes
  AUTO_EAT_THRESHOLD: 55,           // only walks to food on its own when actually hungry
  OVERFEED_THRESHOLD: 58,           // forced meals while >= 58% full add weight!

  // Tile map [col, row] on 8x8 white_cat_sheet.png
  ANIMS: {
    idle:         [[3, 3]],
    idle_blink:   [[0, 4]],
    idle_tail:    [[3, 4]],
    alert:        [[7, 3]],
    yawn:         [[3, 2]],
    sleep:        [[2, 0], [2, 1]],
    groom:        [[5, 0], [6, 0], [7, 0]],
    scratch_e:    [[2, 2], [2, 3]],
    walk_e:       [[3, 0], [3, 1]],
    walk_w:       [[4, 2], [4, 3]],
    pounce:       [[5, 1]],
    jump_e:       [[3, 0]],
    jump_w:       [[4, 2]],
    fall_e:       [[5, 2]],
    fall_w:       [[6, 1]],
    pet:          [[1, 4], [2, 4]],
    loaf:         [[4, 4]],
    stretch:      [[5, 4]],
    drag:         [[6, 4], [7, 4]],
    dizzy:        [[0, 5], [1, 5], [2, 5]],
    splat:        [[3, 5]],
    sulk:         [[4, 5], [5, 5]],
    headpat:      [[6, 5]],
    headpat_ok:   [[7, 5]],
    sniff:        [[0, 6], [1, 6]],
    eat:          [[2, 6], [3, 6]],
    lick_lips:    [[4, 6]],
    full_happy:   [[5, 6]],
    hungry_beg:   [[6, 6], [7, 6]],
    fat_idle:     [[0, 7]],
    fat_pant:     [[1, 7]],
    fat_roll:     [[2, 7]],
    fat_walk:     [[3, 7], [4, 7]],
    thin_idle:    [[5, 7]],
    thin_slump:   [[6, 7]],
    thin_walk:    [[7, 7]],
  },

  LINES: {
    pet: [
      { vi: "Meow~ Gãi đúng chỗ rồi đó! ♥", zh: "喵~ 挠得真舒服呀！♥" },
      { vi: "Purrrr... Học thêm 1 câu nữa đi sen ơi!", zh: "呼噜噜……再多学一题吧，铲屎官！" },
      { vi: "Hôm nay cậu chăm chỉ ghê, thưởng 1 tim!", zh: "你今天好努力呀，送你一颗小心心！" },
      { vi: "Đừng sờ tai mình hoài, lật thẻ Cue Card đi~", zh: "别老摸我耳朵啦，快去翻抽认卡~" },
      { vi: "Grừ... nhưng mà êm quá nên tha thứ!", zh: "哼……不过摸起来真舒服，原谅你啦！" },
      { vi: "Nhớ uống ngụm nước nha, cổ khô đó!", zh: "记得喝口水哦，别累着啦！" },
    ],
    drag: [
      { vi: "Á á mình đang bay hả?!", zh: "哇哇，我飞起来了吗？！" },
      { vi: "Thả nhẹ thôi nha sen ơi~", zh: "轻点放嘛，铲屎官~" },
      { vi: "Meow! Đưa mình lên viền khung kia đi!", zh: "喵！把我放到那个边框上吧！" },
      { vi: "Kéo về chuồng là mình ngủ liền đó!", zh: "拖回猫窝我就要睡觉啦！" },
    ],
    in_house: [
      { vi: "Chuồng ấm quá, ngủ một giấc nha~ Zzz", zh: "猫窝好暖和，我先睡一觉啦~ Zzz" },
      { vi: "Ok mình ngoan ngoãn ở yên trong này!", zh: "好哒，我乖乖待在窝里不乱跑！" },
      { vi: "Cứ yên tâm học nhé, lúc nào muốn gọi thì bấm chuồng~", zh: "安心学习吧，想放我出来点一下猫窝就行~" },
    ],
    out_house: [
      { vi: "Tự do rồi! Vươn vai đi tuần giao diện thôi!", zh: "自由啦！伸个懒腰去巡逻边框~" },
      { vi: "Meow~ Ngủ đã quá, giờ đi dạo trên các khối!", zh: "喵~ 睡得好香，去卡片顶上散散步！" },
    ],
    cheer: [
      { vi: "Xuất sắc! Meow meow! ✨", zh: "太棒啦！喵呜！✨" },
      { vi: "Đúng rồi! Càng học càng xịn!", zh: "答对啦！越学越厉害！" },
      { vi: "Huyền thoại! Mèo tặng 1 cái ôm ♥", zh: "稳！小猫给你一个拥抱 ♥" },
    ],
    encourage: [
      { vi: "Không sao đâu, sai để nhớ lâu hơn mà~", zh: "没关系呀，错一次反而记得更牢~" },
      { vi: "Cố lên nha, mèo ngồi cạnh cổ vũ nè!", zh: "加油哦，小猫蹲在旁边陪你！" },
    ],
    idle: [
      { vi: "Chữ Hán nào khó cứ bấm xem bộ thủ nhé~", zh: "遇到难字记得点开部首拆解看看哦~" },
      { vi: "Mình đang rình con chuột trên viền khung này...", zh: "我正在卡片边上盯着鼠标呢……" },
      { vi: "Đọc to câu bài khóa thử 1 lần xem!", zh: "试着大声朗读一遍课文吧！" },
      { vi: "Buồn ngủ quá... hay cho mình vô chuồng xíu?", zh: "有点困了……要不要把我放回窝里？" },
      { vi: "Phải bước đúng từng nét bút thuận mới đẹp!", zh: "写汉字按笔顺来才会更好看哦！" },
    ],
    dizzy: [
      { vi: "Ái... sao trước mắt toàn sao thế này?!", zh: "哎呀……眼前怎么全是小星星？！" },
      { vi: "Choáng quá trời ơi, thả cao vậy sen?!", zh: "晕头转向啦，铲屎官怎么放这么高？！" },
      { vi: "Meow... viền khung quay vòng vòng rồi~", zh: "喵……边框都在转圈圈了~" },
    ],
    dizzy_pet: [
      { vi: "Ủa ai đó... đầu vẫn còn lâng lâng sao bay~", zh: "咦？谁在摸我……脑袋还在转圈呢~" },
      { vi: "Từ từ thôi, cho mèo hết chóng mặt đã...", zh: "慢点摸呀，让我先缓一缓头晕……" },
    ],
    thrown: [
      { vi: "Á á á đừng ném mèo mừ~!", zh: "哇哇哇，别扔小猫呀~！" },
      { vi: "Waaa bay vèo như siêu nhân luôn!", zh: "咻——像超人一样飞起来啦！" },
      { vi: "Meowww! Gió thổi rách tai rồi nè!", zh: "喵呜！风吹得耳朵都歪啦！" },
    ],
    wall_bonk: [
      { vi: "Ui da! Cụng tường rồi!", zh: "哎呦！撞到墙啦！" },
      { vi: "Bộp! Tường cứng quá sen ơi!", zh: "咚！墙壁好硬呀铲屎官！" },
    ],
    dunk_house: [
      { vi: "Úi! Bay thẳng vô chuồng luôn, 10 điểm!", zh: "哇！直接飞进猫窝，满分十分！" },
    ],
    sulk_home: [
      { vi: "Hừ!! Thả hoài à, mèo dỗi về chuồng đây!", zh: "哼！！老扔我，本喵生气回窝啦！" },
      { vi: "Giận lắm rồi nha! Đừng hòng gọi mèo ra sớm!", zh: "真的生气啦！别想那么快叫我出来！" },
    ],
    sulk_refuse: [
      { vi: "Hừ! Chưa hết dỗi đâu! Đợi chút rồi xoa đầu đi!", zh: "哼！还没消气呢！过会儿再摸头哄我！" },
      { vi: "Không cho kéo nữa! Xoa đầu mèo đi mới tha!", zh: "不许再抓啦！摸摸头才原谅你！" },
    ],
    sulk_pat_1: [
      { vi: "Hừm... xoa nhẹ vậy cũng tạm được...", zh: "哼……轻点摸头还算可以啦……" },
    ],
    sulk_pat_2: [
      { vi: "Grừ... sắp tha thứ rồi đó, thêm chút nữa~", zh: "呼噜……快原谅你了，再摸一下嘛~" },
    ],
    sulk_forgive: [
      { vi: "Thôi được rồi, hết dỗi rồi nè! Đừng thả cao nữa nha~ ♥", zh: "好吧好吧，原谅你啦！下次别扔这么高哦~ ♥" },
    ],
    sniff_food: [
      { vi: "Khịt khịt... mùi cá nướng thơm quá ta!", zh: "嗅嗅……烤鱼粮好香呀！" },
      { vi: "Ủa hạt mới hả? Ngửi thử xem ngon không~", zh: "咦，新倒的猫粮吗？闻闻香不香~" },
    ],
    eat_food: [
      { vi: "Rộp rộp rộp... ngon xỉu luôn!", zh: "咔滋咔滋……太好吃啦！" },
      { vi: "Măm măm... giòn rụm vị cá!", zh: "吧唧吧唧……脆脆的鱼味儿！" },
    ],
    full_happy: [
      { vi: "No căng bụng rồi! Purrrr... đi rửa mặt ngủ thôi ♥", zh: "吃饱饱啦！呼噜噜……洗个脸睡会儿 ♥" },
      { vi: "Đã quá! Cậu học tiếp đi, mèo nằm ngủ canh bài cho~", zh: "好满足！你继续学习，本喵躺着陪你~" },
    ],
    hungry_beg: [
      { vi: "Đói bụng quá sen ơi... bấm đĩa đổ hạt cá cho mèo nha~", zh: "饿啦铲屎官……点小碗加点鱼粮嘛~" },
      { vi: "Meow~ Bụng kêu ọt ọt rồi nè, cho ăn xíu đi!", zh: "喵~ 肚子咕咕叫啦，喂我一口嘛！" },
    ],
    bowl_refilled: [
      { vi: "Đầy ắp hạt cá thơm lừng! Meow~", zh: "装得满满的小鱼粮！喵~" },
    ],
    sulk_bribe: [
      { vi: "Hừ... cá thơm quá... tha thứ chút xíu đó!", zh: "哼……看在鱼粮香香的份上，原谅你一点点！" },
    ],
    overeat: [
      { vi: "Ưm... hơi no mà vẫn ham ăn quá, sợ béo lên mất~", zh: "唔……其实还挺饱的，再吃要变胖啦~" },
      { vi: "Bụng tròn vo rồi nè sen ơi, đừng cho ăn vặt hoài nha!", zh: "肚子鼓鼓的啦，别老喂我加餐呀！" },
    ],
    chubby_warn: [
      { vi: "Ối... mèo bắt đầu mũm mĩm rồi đó! Đi bộ chút thôi~", zh: "哎呀……本喵好像开始微胖啦！得走两步~" },
      { vi: "Hì hì hơi tròn rồi nè, chờ đói hẳn hẵng cho ăn nhé!", zh: "嘿嘿有点圆润啦，等我真饿了再喂吧！" },
    ],
    fat_gain: [
      { vi: "Á... thành mèo béo ú luôn rồi! Nặng quá lười nhúc nhích~", zh: "啊……变成小胖球啦！好沉不想动弹~" },
      { vi: "Bụng phệ mất rồi sen ơi... giờ chỉ muốn nằm lăn thôi!", zh: "肚子圆成球啦……我现在只想躺平打滚！" },
    ],
    fat_lazy: [
      { vi: "Nặng quá lười đi lắm... cậu học đi, mình nằm phơi bụng đây~", zh: "太胖懒得动啦……你好好学，我躺着晒肚皮~" },
      { vi: "Chạy không nổi nữa đâu, để mình làm cục bông tròn trên khung nhé!", zh: "跑不动啦，让我当一团圆滚滚的毛球吧！" },
    ],
    fat_pant: [
      { vi: "Hộc hộc... bước có mấy bước đã mệt bở hơi tai rồi!", zh: "呼呼……才走两步就累得气喘吁吁啦！" },
      { vi: "Nhảy nặng quá đi... chắc phải giảm cân thiệt rồi~", zh: "跳一下好累呀……真的得减肥啦~" },
    ],
    thin_warn: [
      { vi: "Ủa... sao người nhẹ tênh vậy? Hơi gầy mất rồi nè...", zh: "咦……身体怎么轻飘飘的？好像瘦了一圈……" },
    ],
    thin_tired: [
      { vi: "Mệt mỏi ủ rũ quá... cho mình ăn hạt cá lấy sức nha sen...", zh: "没精神好累呀……喂我点鱼粮恢复体力吧……" },
      { vi: "Đói lâu quá hết cả sức đi tuần rồi... *thở dài*", zh: "饿太久连巡逻的力气都没啦……叹气……" },
    ],
    recover_fit: [
      { vi: "Meow! Vóc dáng cân đối khỏe khoắn lại rồi! ✨", zh: "喵！重新恢复匀称又精神啦！✨" },
    ],
    return_hungry: [
      { vi: "Cậu quay lại rồi hả! Bụng mình hơi đói rồi nè~", zh: "你回来啦！我肚子刚好有点饿了~" },
    ],
    return_thin: [
      { vi: "Cậu đi lâu quá... mình đói đến gầy rộc mệt mỏi luôn nè...", zh: "你好久没来啦……我都饿瘦没力气了……" },
    ],
  },

  _root: null,
  _catEl: null,
  _spriteEl: null,
  _bubbleEl: null,
  _houseEl: null,
  _houseImg: null,

  // Physics & state
  x: 120,
  y: 200,
  vx: 0,
  vy: 0,
  facing: 1,           // 1 = right, -1 = left
  scaleX: 1,
  scaleY: 1,
  state: "idle",       // HFSM state
  stateTimer: 2.5,
  animTime: 0,
  frameIdx: 0,
  inHouse: false,
  ledge: null,         // { el, x1, x2, y, isFloor, isHouse }
  jumpTarget: null,    // { el, x, y }
  fallPeakY: null,     // tracks highest Y during jump/fall for dizzy detection
  dizzyDuration: 2.5,
  highDropCount: 0,    // consecutive high drops / hard throws
  lastHighDropAt: 0,
  isSulking: false,    // grumpy tantrum state after 2-3 consecutive high drops
  sulkLockUntil: 0,    // temporary no-drag cooldown timestamp
  headpatCount: 0,     // click-to-headpat soothing progress (3 pats to forgive!)
  sulkMarchTarget: null,
  // Real-time hunger, body condition (weight) & draggable ceramic food bowl state
  hunger: 72,          // 0 (starving) .. 100 (completely full)
  weight: 50,          // 0 (emaciated) .. 50 (ideal fit) .. 100 (chonk fat!)
  foodLevel: 2,        // 2 = full, 1 = half, 0 = empty
  lastTickAt: 0,       // real wall-clock Date.now() timestamp
  lastBegAt: 0,        // real wall-clock Date.now() timestamp of last hungry beg
  lastSaveAt: 0,
  mealStartHunger: 72,
  eatTimer: 0,
  foodBitesTaken: 0,
  statusFlashTimer: null,
  _statusEl: null,
  bowlEl: null,
  bowlImg: null,
  bowlX: 0,
  bowlY: 0,
  bowlVy: 0,
  bowlLedge: null,
  bowlDragging: false,
  bowlDragMoved: false,
  bowlDragOffX: 0,
  bowlDragOffY: 0,
  bowlFalling: false,
  dragging: false,
  dragMoved: false,
  dragOffX: 0,
  dragOffY: 0,
  dragLastX: 0,
  dragSamples: [],     // recent [{x, y, t}] for mouse-fling throw velocity
  slideVx: 0,          // brief skid velocity after sideways throw landing
  airAngle: 0,         // dynamic tilt while flung through the air
  lastBubbleAt: 0,
  nextIdleChatAt: 0,
  blinkTimer: 2.4,
  blinking: false,
  bubbleHideTimer: null,
  rafId: null,
  lastTs: 0,
  overHouse: false,

  _loadPrefs() {
    try {
      const d = JSON.parse(localStorage.getItem(this.KEY) || "{}");
      const hasRealTime = typeof d.lastTickAt === "number" && d.lastTickAt > 0;
      return {
        inHouse: !!d.inHouse,
        // One-time gentle migration from v49 fast-drain hunger -> calmer real-time default
        hunger: typeof d.hunger === "number"
          ? Math.max(0, Math.min(100, hasRealTime ? d.hunger : Math.max(d.hunger, 72)))
          : 72,
        weight: typeof d.weight === "number" ? Math.max(0, Math.min(100, d.weight)) : 50,
        foodLevel: typeof d.foodLevel === "number" ? Math.max(0, Math.min(2, d.foodLevel)) : 2,
        lastTickAt: hasRealTime ? d.lastTickAt : Date.now(),
        lastBegAt: typeof d.lastBegAt === "number" ? d.lastBegAt : 0,
        migrated: !hasRealTime,
      };
    } catch (_) {
      return { inHouse: false, hunger: 72, weight: 50, foodLevel: 2, lastTickAt: Date.now(), lastBegAt: 0, migrated: true };
    }
  },

  _savePrefs() {
    try {
      const now = Date.now();
      this.lastTickAt = now;
      this.lastSaveAt = now;
      localStorage.setItem(this.KEY, JSON.stringify({
        inHouse: this.inHouse,
        hunger: Math.round(this.hunger * 10) / 10,
        weight: Math.round(this.weight * 10) / 10,
        foodLevel: this.foodLevel,
        lastTickAt: now,
        lastBegAt: this.lastBegAt || 0,
      }));
    } catch (_) {}
  },

  _bodyCond(w = this.weight) {
    if (w < 22) return "underweight";
    if (w < 38) return "thin";
    if (w <= 62) return "fit";
    if (w <= 78) return "chubby";
    return "fat";
  },

  _weightKg(w = this.weight) {
    return (2.4 + (Math.max(0, Math.min(100, w)) / 100) * 5.0).toFixed(1);
  },

  _condLabel(cond = this._bodyCond()) {
    const zh = this._isZh();
    switch (cond) {
      case "underweight": return zh ? "瘦弱" : "Gầy yếu";
      case "thin":        return zh ? "偏瘦" : "Hơi gầy";
      case "chubby":      return zh ? "微胖" : "Mũm mĩm";
      case "fat":         return zh ? "胖嘟嘟" : "Béo ú";
      default:            return zh ? "匀称" : "Cân đối";
    }
  },

  _formatEtaHungry() {
    const zh = this._isZh();
    if (this.hunger <= 25) return zh ? "很饿啦" : "Rất đói";
    if (this.hunger <= this.AUTO_EAT_THRESHOLD) return zh ? "有点饿了" : "Đang đói";
    const rate = (this.inHouse || this.state === "sleep")
      ? this.HUNGER_DECAY_REST_PER_HR
      : this.HUNGER_DECAY_AWAKE_PER_HR;
    const hrs = (this.hunger - this.AUTO_EAT_THRESHOLD) / rate;
    const totalMin = Math.max(1, Math.round(hrs * 60));
    const h = Math.floor(totalMin / 60);
    const m = totalMin % 60;
    if (zh) {
      return h > 0 ? (m > 0 ? `约${h}小时${m}分后饿` : `约${h}小时后饿`) : `约${m}分钟后饿`;
    }
    return h > 0 ? (m > 0 ? `Đói sau ~${h}g${m}p` : `Đói sau ~${h}g`) : `Đói sau ~${m}p`;
  },

  _applyElapsedRealTime(elapsedSec, isResting) {
    const capped = Math.min(this.OFFLINE_CAP_SEC, Math.max(0, elapsedSec));
    if (capped <= 0) return { hungerDrop: 0, weightDelta: 0 };
    const startH = this.hunger;
    const startW = this.weight;
    const decayPerHr = isResting ? this.HUNGER_DECAY_REST_PER_HR : this.HUNGER_DECAY_AWAKE_PER_HR;

    // Step in <= 10-minute chunks so offline hunger & starvation weight drift stay realistic!
    let rem = capped;
    while (rem > 0) {
      const stepSec = Math.min(600, rem);
      const stepHr = stepSec / 3600;
      rem -= stepSec;
      this.hunger = Math.max(0, this.hunger - decayPerHr * stepHr);
      if (this.hunger <= 5) {
        this.weight = Math.max(0, this.weight - this.WEIGHT_STARVE_RATE_PER_HR * 1.25 * stepHr);
      } else if (this.hunger <= 20) {
        this.weight = Math.max(0, this.weight - this.WEIGHT_STARVE_RATE_PER_HR * stepHr);
      } else if (this.hunger < 70 && this.weight > 54) {
        this.weight = Math.max(50, this.weight - this.WEIGHT_LOSE_RATE_PER_HR * stepHr);
      } else if (this.hunger > 65 && this.weight < 46) {
        this.weight = Math.min(50, this.weight + this.WEIGHT_RECOVER_RATE_PER_HR * stepHr);
      }
    }
    return { hungerDrop: startH - this.hunger, weightDelta: this.weight - startW };
  },

  _flashStatus(ms = 3800) {
    this._updateCatStatusTag();
    if (!this._catEl) return;
    this._catEl.classList.add("is-status-flash");
    clearTimeout(this.statusFlashTimer);
    this.statusFlashTimer = setTimeout(() => {
      if (this._catEl) this._catEl.classList.remove("is-status-flash");
    }, ms);
  },

  _updateCatStatusTag() {
    if (!this._statusEl) return;
    const cond = this._bodyCond();
    const kg = this._weightKg();
    const label = this._condLabel(cond);
    const pct = Math.round(this.hunger);
    this._statusEl.className = `pixel-cat-status cond-${cond}`;
    this._statusEl.textContent = `${kg} kg · ${label} · ${this._isZh() ? "饱" : "No"} ${pct}%`;
  },

  init() {
    if (this._root || typeof document === "undefined") return;
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      // Respect reduced motion: still show cozy house & calm cat
    }

    const prefs = this._loadPrefs();
    this.inHouse = prefs.inHouse;
    this.hunger = prefs.hunger;
    this.weight = prefs.weight;
    this.foodLevel = prefs.foodLevel;
    this.lastBegAt = prefs.lastBegAt;
    this.lastTickAt = prefs.lastTickAt;

    // Catch up elapsed real wall-clock time since last visit!
    const now = Date.now();
    const offlineSec = (!prefs.migrated && prefs.lastTickAt) ? Math.max(0, (now - prefs.lastTickAt) / 1000) : 0;
    const prevCond = this._bodyCond();
    if (offlineSec >= 60) {
      this._applyElapsedRealTime(offlineSec, this.inHouse);
    }
    this._savePrefs();

    const root = document.createElement("div");
    root.id = "pixel-cat-layer";
    root.className = "pixel-cat-layer";
    root.innerHTML = `
      <div id="pixel-cat-bowl" class="pixel-cat-bowl" role="button" tabindex="0" aria-label="Đĩa đồ ăn cho mèo">
        <img id="pixel-cat-bowl-img" src="${this._bowlSrc()}" alt="" draggable="false" />
        <span class="pixel-cat-bowl-tag" id="pixel-cat-bowl-tag"></span>
      </div>
      <button type="button" id="pixel-cat-house" class="pixel-cat-house" aria-label="Chuồng mèo">
        <img id="pixel-cat-house-img" src="${this.inHouse ? this.HOUSE_CLOSED : this.HOUSE_OPEN}" alt="" draggable="false" />
        <span class="pixel-cat-house-tag" id="pixel-cat-house-tag"></span>
      </button>
      <div id="pixel-cat-actor" class="pixel-cat-actor" role="button" tabindex="0" aria-label="Mèo trắng học tập">
        <div id="pixel-cat-bubble" class="pixel-cat-bubble hidden" aria-live="polite"></div>
        <div id="pixel-cat-sprite" class="pixel-cat-sprite"></div>
        <span id="pixel-cat-status" class="pixel-cat-status"></span>
      </div>
    `;
    document.body.appendChild(root);

    this._root = root;
    this._catEl = document.getElementById("pixel-cat-actor");
    this._spriteEl = document.getElementById("pixel-cat-sprite");
    this._bubbleEl = document.getElementById("pixel-cat-bubble");
    this._statusEl = document.getElementById("pixel-cat-status");
    this._houseEl = document.getElementById("pixel-cat-house");
    this._houseImg = document.getElementById("pixel-cat-house-img");
    this.bowlEl = document.getElementById("pixel-cat-bowl");
    this.bowlImg = document.getElementById("pixel-cat-bowl-img");
    this._spriteEl.style.backgroundImage = `url('${this.SHEET}')`;

    this._updateHouseVisual();
    this._updateBowlVisual();
    this._updateCatStatusTag();
    this._placeInitially();
    this._placeBowlInitially();
    this._bindEvents();
    this._bindBowlEvents();

    // Gentle real-time welcome-back greeting if user returned after a while!
    if (offlineSec >= 3600 && !this.inHouse) {
      const condNow = this._bodyCond();
      if ((condNow === "thin" || condNow === "underweight") && prevCond !== condNow) {
        setTimeout(() => { this.say(this._pickLine("return_thin"), 4200, true); this._flashStatus(4500); }, 1400);
      } else if (this.hunger <= 45) {
        setTimeout(() => { this.say(this._pickLine("return_hungry"), 3800, true); this._flashStatus(4000); }, 1400);
      }
    }

    // Flush real-time clock on tab hide/show & unload
    document.addEventListener("visibilitychange", () => {
      if (document.hidden) {
        this._savePrefs();
      } else {
        const dtSec = Math.max(0, (Date.now() - this.lastTickAt) / 1000);
        if (dtSec >= 30) {
          this._applyElapsedRealTime(dtSec, this.inHouse || this.state === "sleep");
          this._updateBowlVisual();
          this._updateCatStatusTag();
        }
        this.lastTickAt = Date.now();
        this.lastTs = performance.now();
        this._savePrefs();
      }
    });
    window.addEventListener("beforeunload", () => this._savePrefs());

    this.nextIdleChatAt = performance.now() + 24000 + Math.random() * 18000;
    this.lastTs = performance.now();
    this.rafId = requestAnimationFrame((ts) => this._loop(ts));
  },

  _bowlSrc() {
    if (this.foodLevel >= 2) return this.BOWL_FULL;
    if (this.foodLevel === 1) return this.BOWL_HALF;
    return this.BOWL_EMPTY;
  },

  _updateBowlVisual() {
    if (!this.bowlEl || !this.bowlImg) return;
    this.bowlImg.src = this._bowlSrc();
    this.bowlEl.classList.toggle("is-empty", this.foodLevel === 0);
    const tag = document.getElementById("pixel-cat-bowl-tag");
    if (tag) {
      const pct = Math.round(this.hunger);
      const kg = this._weightKg();
      const condLabel = this._condLabel();
      const eta = this._formatEtaHungry();
      if (this._isZh()) {
        tag.textContent = this.foodLevel === 0
          ? `饱腹 ${pct}% · ${kg}kg(${condLabel}) · 点我加粮`
          : `饱腹 ${pct}% · ${kg}kg(${condLabel}) · ${eta}`;
      } else {
        tag.textContent = this.foodLevel === 0
          ? `No ${pct}% · ${kg}kg (${condLabel}) · Bấm đổ hạt`
          : `No ${pct}% · ${kg}kg (${condLabel}) · ${eta}`;
      }
    }
    this._updateCatStatusTag();
  },

  _placeBowlInitially() {
    const hr = this._getHouseRect();
    const vw = window.innerWidth;
    const vh = window.innerHeight;
    const floorY = vh - (vw <= 840 ? 70 : 6);
    this.bowlX = hr ? Math.max(54, hr.left - 44) : Math.max(60, vw - 150);
    this.bowlY = floorY;
    this.bowlLedge = { el: null, x1: 10, x2: Math.max(60, vw - 10), y: floorY, isFloor: true, isHouse: false };
    this._applyBowlTransform();
  },

  _applyBowlTransform() {
    if (!this.bowlEl) return;
    const tx = Math.round(this.bowlX - 30);
    const ty = Math.round(this.bowlY - 38);
    this.bowlEl.style.transform = `translate3d(${tx}px, ${ty}px, 0)`;
  },

  _bindBowlEvents() {
    if (!this.bowlEl) return;
    this.bowlEl.addEventListener("pointerdown", (e) => {
      if (e.button !== 0 && e.pointerType === "mouse") return;
      e.stopPropagation();
      this.bowlDragging = true;
      this.bowlDragMoved = false;
      this.bowlFalling = false;
      this.bowlVy = 0;
      this.bowlDragOffX = e.clientX - this.bowlX;
      this.bowlDragOffY = e.clientY - (this.bowlY - 18);
      this.bowlEl.setPointerCapture(e.pointerId);
      this.bowlEl.classList.add("is-dragging");
    });

    this.bowlEl.addEventListener("pointermove", (e) => {
      if (!this.bowlDragging) return;
      this.bowlDragMoved = true;
      this.bowlX = Math.max(36, Math.min(window.innerWidth - 36, e.clientX - this.bowlDragOffX));
      this.bowlY = Math.max(44, Math.min(window.innerHeight - 8, e.clientY - this.bowlDragOffY + 18));
      this._applyBowlTransform();
    });

    const endBowlDrag = (e) => {
      if (!this.bowlDragging) return;
      this.bowlDragging = false;
      this.bowlEl.classList.remove("is-dragging");
      try { this.bowlEl.releasePointerCapture(e.pointerId); } catch (_) {}

      if (!this.bowlDragMoved) {
        // Click bowl -> Refill golden fish kibble (or lure cat to snack if already full!)
        this.foodLevel = 2;
        this._savePrefs();
        this._updateBowlVisual();
        this.bowlEl.classList.remove("is-refill-pop");
        void this.bowlEl.offsetWidth;
        this.bowlEl.classList.add("is-refill-pop");
        const cond = this._bodyCond();
        if (!this.inHouse) {
          if (this.hunger >= this.OVERFEED_THRESHOLD) {
            this.say(this._pickLine("overeat"), 2800, true);
            this._flashStatus(3600);
          } else {
            this.say(this._pickLine("bowl_refilled"), 2400, true);
          }
        } else {
          this._toastHouse(this._pickLine("bowl_refilled"));
        }
        // Only lure if not completely bloated (or still allow force-feed snacking if < 99% or underweight)
        if (this.hunger < 99 || cond !== "fat") {
          this._tryLureCatToFood(true);
        }
        return;
      }

      // Drop bowl with gravity onto nearest box top edge below!
      this.bowlLedge = null;
      this.bowlVy = 15;
      this.bowlFalling = true;
    };

    this.bowlEl.addEventListener("pointerup", endBowlDrag);
    this.bowlEl.addEventListener("pointercancel", endBowlDrag);
  },

  _tryLureCatToFood(force = false) {
    if (this.foodLevel <= 0 || this.dragging || this.bowlDragging || this.bowlFalling) return;
    if (this.state === "sniff" || this.state === "eat" || this.state === "to_food" || this.state === "lick_lips" || this.state === "sulk_march") return;
    // Realistic hunger gating: only auto-eat when truly hungry (<= 55%)!
    // Forced clicks by the user lure the cat even when barely hungry -> triggers overfeeding / weight gain!
    const cond = this._bodyCond();
    const hungryEnough = this.hunger <= this.AUTO_EAT_THRESHOLD || force;
    if (!hungryEnough) return;

    // Fresh food melts sulking faster!
    if (this.isSulking && force) {
      this.sulkLockUntil = Math.min(this.sulkLockUntil, performance.now() + 800);
      this.isSulking = false;
      this.highDropCount = 0;
      this.say(this._pickLine("sulk_bribe"), 2800, true);
    }

    if (this.inHouse) {
      if (this.isSulking && performance.now() < this.sulkLockUntil) return;
      this.inHouse = false;
      this._savePrefs();
      this._updateHouseVisual();
      const hr = this._getHouseRect();
      if (hr) {
        this.x = hr.left + hr.width / 2;
        this.y = hr.top + 10;
        this.ledge = { el: this._houseEl, x1: hr.left + 12, x2: hr.right - 12, y: Math.round(hr.top + 10), isHouse: true, isFloor: false };
      }
    }

    const side = this.x <= this.bowlX ? -30 : 30;
    const targetX = Math.max(26, Math.min(window.innerWidth - 26, this.bowlX + side));
    const targetY = this.bowlY;
    this.facing = this.bowlX >= this.x ? 1 : -1;

    // Same ledge -> walk briskly to bowl; different ledge -> leap right beside it!
    const sameLedge = this.ledge && Math.abs(this.ledge.y - targetY) <= 10;
    if (sameLedge) {
      this._setState("to_food", 8);
    } else {
      const grav = this._getGravity();
      const arcBoost = cond === "fat" ? 30 : (cond === "thin" || cond === "underweight" ? 32 : 42);
      const peakY = Math.min(this.y, targetY) - Math.max(36, Math.min(118, Math.abs(targetX - this.x) * 0.30 + arcBoost));
      const hUp = Math.max(18, this.y - peakY);
      const hDown = Math.max(10, targetY - peakY);
      this.vy = -Math.sqrt(2 * grav * hUp);
      const tTotal = (-this.vy / grav) + Math.sqrt(2 * hDown / grav);
      this.vx = (targetX - this.x) / Math.max(0.24, tTotal);
      this.ledge = null;
      this.fallPeakY = this.y;
      this.jumpTarget = { lg: this.bowlLedge, x: targetX, y: targetY, toFood: true };
      this.scaleX = 0.88;
      this.scaleY = 1.14;
      this._setState("jump", 3.5);
    }
  },

  _getGravity() {
    const c = this._bodyCond();
    if (c === "fat") return Math.round(this.GRAVITY * 1.18);
    if (c === "chubby") return Math.round(this.GRAVITY * 1.08);
    return this.GRAVITY;
  },

  _getWalkSpeed() {
    const c = this._bodyCond();
    if (c === "fat") return Math.round(this.WALK_SPEED * 0.58);
    if (c === "chubby") return Math.round(this.WALK_SPEED * 0.78);
    if (c === "underweight") return Math.round(this.WALK_SPEED * 0.58);
    if (c === "thin") return Math.round(this.WALK_SPEED * 0.78);
    return this.WALK_SPEED;
  },

  _getRunSpeed() {
    const c = this._bodyCond();
    if (c === "chubby") return Math.round(this.RUN_SPEED * 0.72);
    if (c === "fat" || c === "thin" || c === "underweight") return 0; // too heavy or tired for zoomies!
    return this.RUN_SPEED;
  },

  _bodyScaleForState() {
    // Dedicated Row 7 sprites are already sculpted fat/thin — avoid double-stretching them!
    if (
      this.state === "fat_idle" || this.state === "fat_pant" || this.state === "fat_roll" ||
      this.state === "thin_idle" || this.state === "thin_slump"
    ) return [1, 1];
    const c = this._bodyCond();
    if ((this.state === "walk" || this.state === "to_food") && (c === "fat" || c === "chubby" || c === "thin" || c === "underweight")) {
      return [1, 1];
    }
    if (c === "fat") return [1.18, 0.94];
    if (c === "chubby") return [1.09, 0.97];
    if (c === "thin") return [0.91, 1.02];
    if (c === "underweight") return [0.84, 1.04];
    return [1, 1];
  },

  _isZh() {
    return typeof I18N !== "undefined" && I18N.isZh();
  },

  _pickLine(bucket) {
    const arr = this.LINES[bucket] || this.LINES.pet;
    const item = arr[Math.floor(Math.random() * arr.length)];
    return this._isZh() ? item.zh : item.vi;
  },

  say(text, duration = 3400, force = false) {
    if (!this._bubbleEl || !text) return;
    const now = performance.now();
    if (!force && now - this.lastBubbleAt < 1800) return;
    this.lastBubbleAt = now;
    this._bubbleEl.textContent = text;
    this._bubbleEl.classList.remove("hidden", "is-hiding");
    clearTimeout(this.bubbleHideTimer);
    this.bubbleHideTimer = setTimeout(() => {
      if (this._bubbleEl) this._bubbleEl.classList.add("is-hiding");
      setTimeout(() => {
        if (this._bubbleEl && this._bubbleEl.classList.contains("is-hiding")) {
          this._bubbleEl.classList.add("hidden");
        }
      }, 220);
    }, duration);
  },

  // React to quiz/answer events (called cleanly from CatStickers.pop)
  reactScore(scoreOrOk) {
    if (!this._root || this.dragging) return;
    const ok = typeof scoreOrOk === "boolean" ? scoreOrOk : Number(scoreOrOk) >= 75;
    if (this.inHouse) {
      if (ok && Math.random() < 0.35) this._housePulse();
      return;
    }
    if (ok) {
      if (Math.random() < 0.45) {
        this._setState("pet", 1.7);
        this.scaleX = 0.9;
        this.scaleY = 1.14;
        this.say(this._pickLine("cheer"), 2800);
      }
    } else if (Math.random() < 0.35) {
      this._setState("alert", 1.0);
      this.say(this._pickLine("encourage"), 2800);
    }
  },

  _housePulse() {
    if (!this._houseEl) return;
    this._houseEl.classList.remove("is-pulse");
    void this._houseEl.offsetWidth;
    this._houseEl.classList.add("is-pulse");
  },

  _updateHouseVisual() {
    if (!this._houseEl || !this._houseImg) return;
    this._houseImg.src = this.inHouse ? this.HOUSE_CLOSED : this.HOUSE_OPEN;
    this._houseEl.classList.toggle("is-occupied", this.inHouse);
    const tag = document.getElementById("pixel-cat-house-tag");
    if (tag) {
      tag.textContent = this.inHouse
        ? (this._isZh() ? "点我放出来" : "Bấm thả mèo")
        : (this._isZh() ? "拖回睡觉" : "Thả vào đây");
    }
    if (this._catEl) {
      this._catEl.classList.toggle("is-hidden-in-house", this.inHouse && !this.dragging);
    }
  },

  _getHouseRect() {
    if (!this._houseEl) return null;
    const r = this._houseEl.getBoundingClientRect();
    return r.width > 0 ? r : null;
  },

  // Scan visible UI card/block TOP edges — the cat walks STRICTLY along these ledges!
  getLedges() {
    const vw = window.innerWidth;
    const vh = window.innerHeight;
    const ledges = [];

    const selector = [
      ".card",
      ".vocab-card",
      ".kpi-card",
      ".cue-card-box",
      ".hero-banner",
      ".sidebar-widget",
      ".book-unit-card",
      ".unit-card",
      ".grammar-card",
      ".reader-toolbar",
      ".wb-card",
      ".secret-vault-section",
      ".stat-card",
      ".panel",
    ].join(",");

    document.querySelectorAll(selector).forEach((el) => {
      if (el.closest(".secret-overlay, #dict-popover, #selection-translator, #pixel-cat-layer, .hidden")) return;
      const r = el.getBoundingClientRect();
      if (r.width < 88 || r.height < 28) return;
      if (r.top < 44 || r.top > vh - 40) return;
      if (r.right < 40 || r.left > vw - 40) return;
      const cs = window.getComputedStyle(el);
      if (cs.display === "none" || cs.visibility === "hidden" || parseFloat(cs.opacity) < 0.2) return;
      // Visible clipped horizontal span
      const x1 = Math.max(8, r.left + 8);
      const x2 = Math.min(vw - 8, r.right - 8);
      if (x2 - x1 < 44) return;
      ledges.push({ el, x1, x2, y: Math.round(r.top), isFloor: false, isHouse: false });
    });

    // Cat house roof ledge
    const hr = this._getHouseRect();
    if (hr) {
      ledges.push({
        el: this._houseEl,
        x1: hr.left + 12,
        x2: hr.right - 12,
        y: Math.round(hr.top + 10),
        isFloor: false,
        isHouse: true,
      });
    }

    // Bottom viewport floor (avoid overlapping mobile bottom nav bar if visible)
    const floorOffset = vw <= 840 ? 70 : 6;
    ledges.push({
      el: null,
      x1: 10,
      x2: Math.max(60, vw - 10),
      y: vh - floorOffset,
      isFloor: true,
      isHouse: false,
    });

    // Deduplicate identical nearly-same-height overlapping ledges (keep widest)
    ledges.sort((a, b) => a.y - b.y || (b.x2 - b.x1) - (a.x2 - a.x1));
    const filtered = [];
    for (const lg of ledges) {
      const dup = filtered.some((ex) => !lg.isFloor && !ex.isFloor && Math.abs(ex.y - lg.y) <= 8 && ex.x1 <= lg.x1 + 10 && ex.x2 >= lg.x2 - 10);
      if (!dup) filtered.push(lg);
    }
    return filtered;
  },

  _placeInitially() {
    const hr = this._getHouseRect();
    if (hr) {
      this.x = hr.left + hr.width / 2;
      this.y = hr.top + 10;
      this.ledge = { el: this._houseEl, x1: hr.left + 12, x2: hr.right - 12, y: Math.round(hr.top + 10), isHouse: true, isFloor: false };
    } else {
      const ledges = this.getLedges();
      const first = ledges[0] || { el: null, x1: 60, x2: 260, y: window.innerHeight - 10, isFloor: true };
      this.ledge = first;
      this.x = (first.x1 + first.x2) / 2;
      this.y = first.y;
    }
    this._applyTransform();
  },

  _bindEvents() {
    // Pet / Drag the cat
    this._catEl.addEventListener("pointerdown", (e) => {
      if (e.button !== 0 && e.pointerType === "mouse") return;
      e.stopPropagation();
      const now = performance.now();
      // If sulking (locked cooldown OR pouting outside house): clicking gives a gentle headpat instead of dragging!
      if (this.isSulking && (this.state === "sulk" || this.state === "sulk_lock" || this.state === "headpat" || now < this.sulkLockUntil)) {
        this._applyHeadpat();
        return;
      }
      this.dragging = true;
      this.dragMoved = false;
      this.dragOffX = e.clientX - this.x;
      this.dragOffY = e.clientY - (this.y - this.SIZE * 0.55);
      this.dragLastX = e.clientX;
      this.vx = 0;
      this.vy = 0;
      this.slideVx = 0;
      this.airAngle = 0;
      this.dragSamples = [{ x: e.clientX, y: e.clientY, t: performance.now() }];
      this._setState("drag", 99);
      this._catEl.setPointerCapture(e.pointerId);
      this._catEl.classList.add("is-dragging");
      if (this.inHouse) {
        this.inHouse = false;
        this._savePrefs();
        this._updateHouseVisual();
      }
      this.say(this._pickLine("drag"), 2600, true);
    });

    this._catEl.addEventListener("pointermove", (e) => {
      if (!this.dragging) return;
      this.dragMoved = true;
      const dx = e.clientX - this.dragLastX;
      this.dragLastX = e.clientX;
      const now = performance.now();
      this.dragSamples.push({ x: e.clientX, y: e.clientY, t: now });
      while (this.dragSamples.length > 2 && now - this.dragSamples[0].t > 120) {
        this.dragSamples.shift();
      }
      this.x = Math.max(20, Math.min(window.innerWidth - 20, e.clientX - this.dragOffX));
      this.y = Math.max(this.SIZE, Math.min(window.innerHeight - 6, e.clientY - this.dragOffY + this.SIZE * 0.55));
      if (Math.abs(dx) > 0.6) this.facing = dx > 0 ? 1 : -1;
      // Check if hovering over the Cozy Cat House!
      const hr = this._getHouseRect();
      this.overHouse = !!(hr && e.clientX >= hr.left - 18 && e.clientX <= hr.right + 18 && e.clientY >= hr.top - 18 && e.clientY <= hr.bottom + 18);
      this._houseEl.classList.toggle("is-drop-target", this.overHouse);
      this._applyTransform();
    });

    const endDrag = (e) => {
      if (!this.dragging) return;
      this.dragging = false;
      this._catEl.classList.remove("is-dragging");
      this._houseEl.classList.remove("is-drop-target");
      try { this._catEl.releasePointerCapture(e.pointerId); } catch (_) {}

      if (!this.dragMoved) {
        if (this.state === "dizzy" || this.state === "splat") {
          this.say(this._pickLine("dizzy_pet"), 2600, true);
          return;
        }
        // Being kind lowers consecutive drop frustration!
        this.highDropCount = Math.max(0, this.highDropCount - 1);
        // Gentle click / pet!
        this._setState("pet", 1.9);
        this.scaleX = 1.15;
        this.scaleY = 0.88;
        this.say(this._pickLine("pet"), 3000, true);
        return;
      }

      if (this.overHouse) {
        // Tucked neatly inside the Cat House!
        this.overHouse = false;
        this.inHouse = true;
        this.ledge = null;
        this._savePrefs();
        this._updateHouseVisual();
        this._housePulse();
        // Brief farewell bubble hovering above house
        const hr = this._getHouseRect();
        if (hr) {
          this.x = hr.left + hr.width / 2;
          this.y = hr.top + 8;
        }
        this._toastHouse(this._pickLine("in_house"));
        return;
      }

      // Compute release throw velocity from recent mouse-fling samples!
      const now = performance.now();
      let throwVx = 0;
      let throwVy = 0;
      const recent = this.dragSamples.filter((s) => now - s.t <= 125);
      if (recent.length >= 2) {
        const first = recent[0];
        const last = recent[recent.length - 1];
        const dtMs = Math.max(12, last.t - first.t);
        if (now - last.t <= 85) {
          throwVx = ((last.x - first.x) / dtMs) * 1000 * 1.08;
          throwVy = ((last.y - first.y) / dtMs) * 1000 * 1.08;
        }
      }
      this.dragSamples = [];
      const speed = Math.hypot(throwVx, throwVy);
      this.ledge = null;
      this.fallPeakY = this.y;

      if (speed >= 190) {
        const maxSpd = 1150;
        if (speed > maxSpd) {
          throwVx = (throwVx / speed) * maxSpd;
          throwVy = (throwVy / speed) * maxSpd;
        }
        this.vx = throwVx;
        this.vy = throwVy;
        this.facing = throwVx >= 0 ? 1 : -1;
        this.scaleX = 0.88;
        this.scaleY = 1.15;
        this._setState("thrown", 8);
        this.say(this._pickLine("thrown"), 2400, true);
      } else {
        // Gentle vertical drop onto nearest box top edge below
        this.vx = 0;
        this.vy = 20;
        this._setState("fall", 5);
      }
    };

    this._catEl.addEventListener("pointerup", endDrag);
    this._catEl.addEventListener("pointercancel", endDrag);

    // Clicking the Cat House releases the cat when inside (or soothes if sulking!)
    this._houseEl.addEventListener("click", () => {
      const hr = this._getHouseRect();
      const now = performance.now();
      if (this.inHouse) {
        if (this.isSulking && now < this.sulkLockUntil) {
          this._houseEl.classList.remove("is-sulking");
          void this._houseEl.offsetWidth;
          this._houseEl.classList.add("is-sulking");
          this._toastHouse(this._pickLine("sulk_refuse"));
          return;
        }
        this.inHouse = false;
        this._savePrefs();
        this._updateHouseVisual();
        if (hr) {
          this.x = hr.left + hr.width / 2;
          this.y = hr.top + 10;
          this.ledge = { el: this._houseEl, x1: hr.left + 12, x2: hr.right - 12, y: Math.round(hr.top + 10), isHouse: true, isFloor: false };
        }
        if (this.isSulking) {
          // Comes out pouting & un-draggable until you click to headpat!
          this._setState("sulk", 9);
          this.say(this._pickLine("sulk_refuse"), 3200, true);
        } else {
          this.scaleX = 0.88;
          this.scaleY = 1.15;
          this._setState("stretch", 2.0);
          this.say(this._pickLine("out_house"), 3200, true);
        }
      } else {
        this._housePulse();
        this._toastHouse(this._isZh() ? "把小白猫拖进来就可以关窝休息哦~" : "Kéo bé mèo trắng thả vào đây để nhốt ngủ nhé~");
      }
    });

    // Re-sync ledge position softly on scroll so cat rides on its exact card border!
    window.addEventListener("scroll", () => {
      if (this.inHouse || this.dragging || !this.ledge || !this.ledge.el || this.ledge.isFloor) return;
      const r = this.ledge.el.getBoundingClientRect();
      if (r.width < 50 || r.top < 36 || r.top > window.innerHeight - 28) {
        // Box scrolled out of view -> gracefully fall onto another visible box!
        this.ledge = null;
        this.vy = 0;
        this.fallPeakY = this.y;
        this._setState("fall", 5);
        return;
      }
      this.ledge.x1 = Math.max(8, r.left + 8);
      this.ledge.x2 = Math.min(window.innerWidth - 8, r.right - 8);
      this.ledge.y = Math.round(r.top);
      this.y = this.ledge.y;
      this.x = Math.max(this.ledge.x1 + 12, Math.min(this.ledge.x2 - 12, this.x));
    }, { passive: true });

    // Also keep draggable food bowl anchored to its box edge on scroll
    window.addEventListener("scroll", () => {
      if (this.bowlDragging || this.bowlFalling || !this.bowlLedge || !this.bowlLedge.el || this.bowlLedge.isFloor) return;
      const r = this.bowlLedge.el.getBoundingClientRect();
      if (r.width < 50 || r.top < 36 || r.top > window.innerHeight - 28) {
        this.bowlLedge = null;
        this.bowlVy = 0;
        this.bowlFalling = true;
        return;
      }
      this.bowlLedge.x1 = Math.max(8, r.left + 8);
      this.bowlLedge.x2 = Math.min(window.innerWidth - 8, r.right - 8);
      this.bowlLedge.y = Math.round(r.top);
      this.bowlY = this.bowlLedge.y;
      this.bowlX = Math.max(this.bowlLedge.x1 + 26, Math.min(this.bowlLedge.x2 - 26, this.bowlX));
      this._applyBowlTransform();
    }, { passive: true });

    window.addEventListener("hashchange", () => {
      if (this.inHouse || this.dragging) return;
      setTimeout(() => {
        if (this.inHouse || this.dragging) return;
        this.ledge = null;
        this.vy = 0;
        this.fallPeakY = this.y;
        this._setState("fall", 5);
      }, 280);
    });

    window.addEventListener("resize", () => {
      this._updateHouseVisual();
      if (!this.inHouse && !this.dragging) {
        const vw = window.innerWidth;
        this.x = Math.max(24, Math.min(vw - 24, this.x));
        if (this.ledge && this.ledge.isFloor) {
          this.ledge.x2 = Math.max(60, vw - 10);
          this.ledge.y = window.innerHeight - (vw <= 840 ? 70 : 6);
          this.y = this.ledge.y;
        }
      }
    });
  },

  _applyHeadpat() {
    this.headpatCount = (this.headpatCount || 0) + 1;
    this.scaleX = 1.14;
    this.scaleY = 0.88;
    const lockExpired = performance.now() >= this.sulkLockUntil;
    if (this.headpatCount >= 3 || (lockExpired && this.headpatCount >= 2)) {
      // Forgiven! Warm happy ^ ^ heart recovery
      this.isSulking = false;
      this.highDropCount = 0;
      this.headpatCount = 0;
      this.sulkLockUntil = 0;
      this._setState("headpat_ok", 2.1);
      this.say(this._pickLine("sulk_forgive"), 3400, true);
    } else {
      this._setState("headpat", 1.2);
      this.say(this._pickLine(this.headpatCount === 1 ? "sulk_pat_1" : "sulk_pat_2"), 2600, true);
    }
  },

  _startSulkStormHome() {
    this.isSulking = true;
    this.headpatCount = 0;
    this.sulkLockUntil = performance.now() + 5500;
    this.say(this._pickLine("sulk_home"), 3200, true);
    const hr = this._getHouseRect();
    if (!hr) {
      this._setState("sulk_lock", 4.5);
      return;
    }
    const tx = hr.left + hr.width / 2;
    const ty = hr.top + 28;
    this.facing = tx >= this.x ? 1 : -1;
    // Dramatic sulky jump straight back into the Cat House!
    const peakY = Math.min(this.y, ty) - 70;
    const hUp = Math.max(20, this.y - peakY);
    const hDown = Math.max(10, ty - peakY);
    this.vy = -Math.sqrt(2 * this.GRAVITY * hUp);
    const tTotal = (-this.vy / this.GRAVITY) + Math.sqrt(2 * hDown / this.GRAVITY);
    this.vx = (tx - this.x) / Math.max(0.25, tTotal);
    this.ledge = null;
    this.sulkMarchTarget = { x: tx, y: ty };
    this._setState("sulk_march", 2.5);
  },

  _toastHouse(msg) {
    let tip = document.getElementById("pixel-cat-house-tip");
    if (!tip) {
      tip = document.createElement("div");
      tip.id = "pixel-cat-house-tip";
      tip.className = "pixel-cat-house-tip";
      this._houseEl.appendChild(tip);
    }
    tip.textContent = msg;
    tip.classList.add("is-show");
    clearTimeout(this._houseTipTimer);
    this._houseTipTimer = setTimeout(() => tip.classList.remove("is-show"), 3200);
  },

  _setState(next, duration) {
    this.state = next;
    this.stateTimer = duration;
    this.animTime = 0;
    this.frameIdx = 0;
  },

  _refreshCurrentLedge() {
    if (!this.ledge) return false;
    if (this.ledge.isFloor) {
      const vw = window.innerWidth;
      this.ledge.x2 = Math.max(60, vw - 10);
      this.ledge.y = window.innerHeight - (vw <= 840 ? 70 : 6);
      this.y = this.ledge.y;
      return true;
    }
    if (!this.ledge.el || !document.body.contains(this.ledge.el)) return false;
    const r = this.ledge.el.getBoundingClientRect();
    if (r.width < 60 || r.height < 24 || r.top < 36 || r.top > window.innerHeight - 28) return false;
    this.ledge.x1 = Math.max(8, r.left + (this.ledge.isHouse ? 12 : 8));
    this.ledge.x2 = Math.min(window.innerWidth - 8, r.right - (this.ledge.isHouse ? 12 : 8));
    this.ledge.y = Math.round(r.top + (this.ledge.isHouse ? 10 : 0));
    this.y = this.ledge.y;
    return true;
  },

  _tryPickJumpTarget() {
    const cond = this._bodyCond();
    // Fat & weak thin cats strongly dislike jumping high!
    const maxUp = cond === "fat" ? 95 : (cond === "chubby" ? 140 : (cond === "underweight" || cond === "thin" ? 100 : 195));
    const maxDx = cond === "fat" ? 175 : (cond === "underweight" ? 170 : 270);
    const ledges = this.getLedges();
    const candidates = [];
    for (const lg of ledges) {
      if (this.ledge && lg.el === this.ledge.el && lg.isFloor === this.ledge.isFloor) continue;
      const dy = this.y - lg.y; // positive = higher box
      if (dy > maxUp || dy < -290) continue;
      // Pick closest comfortable landing x on that box edge
      const pad = 22;
      const minX = lg.x1 + pad;
      const maxX = lg.x2 - pad;
      if (maxX <= minX) continue;
      let tx = Math.max(minX, Math.min(maxX, this.x + (Math.random() - 0.5) * 180));
      const dx = Math.abs(tx - this.x);
      if (dx > maxDx) continue;
      // Avoid jumping to same exact spot
      if (Math.hypot(dx, dy) < 36) continue;
      candidates.push({ lg, tx, ty: lg.y, score: (lg.isFloor ? 0.35 : 1) + (dy > 10 ? 0.4 : 0) });
    }
    if (!candidates.length) return null;
    // Prefer higher / card ledges for playful parkour!
    const total = candidates.reduce((s, c) => s + c.score, 0);
    let pick = Math.random() * total;
    for (const c of candidates) {
      pick -= c.score;
      if (pick <= 0) return c;
    }
    return candidates[0];
  },

  _launchJump(target) {
    const cond = this._bodyCond();
    const grav = this._getGravity();
    const arcBoost = cond === "fat" ? 28 : (cond === "chubby" ? 36 : (cond === "thin" || cond === "underweight" ? 30 : 44));
    const maxArc = cond === "fat" ? 82 : (cond === "underweight" ? 86 : 125);
    this.jumpTarget = { el: target.lg.el, lg: target.lg, x: target.tx, y: target.ty };
    this.facing = target.tx >= this.x ? 1 : -1;
    const peakY = Math.min(this.y, target.ty) - Math.max(32, Math.min(maxArc, Math.abs(target.tx - this.x) * 0.32 + arcBoost));
    const hUp = Math.max(16, this.y - peakY);
    const hDown = Math.max(10, target.ty - peakY);
    this.vy = -Math.sqrt(2 * grav * hUp);
    const tTotal = (-this.vy / grav) + Math.sqrt(2 * hDown / grav);
    this.vx = (target.tx - this.x) / Math.max(0.2, tTotal);
    this.ledge = null;
    this.fallPeakY = this.y;
    this.scaleX = cond === "fat" ? 0.94 : 0.85;
    this.scaleY = cond === "fat" ? 1.08 : 1.18;
    this._setState("jump", 3);
  },

  _chooseNextBehavior() {
    const nowMs = Date.now();
    // Check real-time hunger priority first! (No more constant spamming!)
    if (this.foodLevel > 0 && this.hunger <= this.AUTO_EAT_THRESHOLD) {
      this._tryLureCatToFood(false);
      if (this.state === "to_food" || this.state === "jump") return;
    } else if (this.foodLevel === 0 && this.hunger <= 30 && (nowMs - this.lastBegAt) >= this.BEG_COOLDOWN_MS) {
      this.lastBegAt = nowMs;
      this._savePrefs();
      this._setState("hungry_beg", 3.2);
      this.say(this._pickLine("hungry_beg"), 3800, true);
      this._flashStatus(3800);
      return;
    }

    const cond = this._bodyCond();
    const r = Math.random();
    const width = this.ledge ? (this.ledge.x2 - this.ledge.x1) : 100;

    // 1) FAT / CHUBBY: Lazy, sleepy, rolls around, pants after barely walking, hates jumping!
    if (cond === "fat") {
      if (r < 0.30) {
        this._setState("fat_roll", 5.5 + Math.random() * 4.0);
        if (Math.random() < 0.25) this.say(this._pickLine("fat_lazy"), 3200);
      } else if (r < 0.56) {
        this._setState("fat_idle", 4.5 + Math.random() * 3.0);
      } else if (r < 0.72) {
        this._setState("sleep", 7.0 + Math.random() * 5.0);
      } else if (r < 0.84 && width >= 90) {
        this.facing = Math.random() < 0.5 ? 1 : -1;
        this._setState("walk", 2.0 + Math.random() * 1.8);
      } else if (r < 0.94) {
        this._setState("fat_pant", 2.4);
      } else {
        this._setState("yawn", 1.8);
      }
      return;
    }
    if (cond === "chubby") {
      if (r < 0.14) {
        const jt = this._tryPickJumpTarget();
        if (jt) {
          this.jumpTarget = jt;
          this.facing = jt.tx >= this.x ? 1 : -1;
          this._setState("pounce", 0.52);
          return;
        }
      }
      if (r < 0.36) {
        this._setState("fat_roll", 4.5 + Math.random() * 3.0);
      } else if (r < 0.52) {
        this._setState("loaf", 4.5 + Math.random() * 3.0);
      } else if (r < 0.72 && width >= 90) {
        this.facing = Math.random() < 0.5 ? 1 : -1;
        this._setState("walk", 2.4 + Math.random() * 2.2);
      } else if (r < 0.84) {
        this._setState("groom", 2.8);
      } else if (r < 0.93) {
        this._setState("sleep", 6.5 + Math.random() * 4.0);
      } else {
        this._setState("fat_idle", 3.2);
      }
      return;
    }

    // 2) THIN / UNDERWEIGHT: Sluggish, lethargic, droopy, sighs, slumps often!
    if (cond === "underweight" || cond === "thin") {
      const slumpChance = cond === "underweight" ? 0.38 : 0.24;
      if (r < slumpChance) {
        this._setState("thin_slump", 5.2 + Math.random() * 3.8);
        if (Math.random() < 0.28) this.say(this._pickLine("thin_tired"), 3400);
      } else if (r < slumpChance + 0.26) {
        this._setState("thin_idle", 3.8 + Math.random() * 2.5);
      } else if (r < slumpChance + 0.44) {
        this._setState("sleep", 6.5 + Math.random() * 5.0);
      } else if (r < slumpChance + 0.62 && width >= 90) {
        this.facing = Math.random() < 0.5 ? 1 : -1;
        this._setState("walk", 2.2 + Math.random() * 2.0);
      } else {
        this._setState("yawn", 2.0);
      }
      return;
    }

    // 3) FIT: Healthy, playful, energetic cat!
    if (r < 0.24) {
      const jt = this._tryPickJumpTarget();
      if (jt) {
        this.jumpTarget = jt;
        this.facing = jt.tx >= this.x ? 1 : -1;
        this.scaleX = 1.12;
        this.scaleY = 0.86;
        this._setState("pounce", 0.42);
        return;
      }
    }
    if (r < 0.56 && width >= 90) {
      this.facing = Math.random() < 0.5 ? 1 : -1;
      const isZoomie = width >= 220 && this._getRunSpeed() > 0 && Math.random() < 0.28;
      this._setState(isZoomie ? "run" : "walk", isZoomie ? 1.8 + Math.random() * 1.4 : 2.6 + Math.random() * 3.0);
    } else if (r < 0.67) {
      this._setState("groom", 2.8 + Math.random() * 1.6);
    } else if (r < 0.76) {
      this._setState("loaf", 4.5 + Math.random() * 3.5);
    } else if (r < 0.84) {
      this._setState("stretch", 1.9);
    } else if (r < 0.90) {
      this._setState("yawn", 1.4);
    } else if (r < 0.95) {
      this._setState("sleep", 6.0 + Math.random() * 5.0);
    } else {
      this._setState("idle", 2.0 + Math.random() * 2.0);
    }
  },

  _loop(ts) {
    const dt = Math.min(0.05, Math.max(0.001, (ts - this.lastTs) / 1000));
    this.lastTs = ts;

    // Real-time hunger & gradual body-weight clock (uses realistic hours, NOT seconds!)
    const isResting = this.inHouse || this.state === "sleep" || this.state === "fat_roll" || this.state === "thin_slump";
    if (this.state !== "eat") {
      const prevH = Math.round(this.hunger);
      const prevCond = this._bodyCond();
      const decayPerSec = (isResting ? this.HUNGER_DECAY_REST_PER_HR : this.HUNGER_DECAY_AWAKE_PER_HR) / 3600;
      this.hunger = Math.max(0, this.hunger - decayPerSec * dt);

      // Gradual weight drift in real time
      if (this.hunger <= 5) {
        this.weight = Math.max(0, this.weight - (this.WEIGHT_STARVE_RATE_PER_HR * 1.25 / 3600) * dt);
      } else if (this.hunger <= 20) {
        this.weight = Math.max(0, this.weight - (this.WEIGHT_STARVE_RATE_PER_HR / 3600) * dt);
      } else if (this.hunger < 70 && this.weight > 54) {
        this.weight = Math.max(50, this.weight - (this.WEIGHT_LOSE_RATE_PER_HR / 3600) * dt);
      } else if (this.hunger > 65 && this.weight < 46) {
        this.weight = Math.min(50, this.weight + (this.WEIGHT_RECOVER_RATE_PER_HR / 3600) * dt);
      }

      // Gentle extra calorie burn while walking/zooming around (helps chubby/fat cats slim down!)
      if (!this.inHouse && this.weight > 51 && (this.state === "walk" || this.state === "run" || this.state === "jump")) {
        const burn = this.state === "run" ? 0.045 : (this.state === "jump" ? 0.08 : 0.018);
        this.weight = Math.max(50, this.weight - burn * dt);
      }

      const newCond = this._bodyCond();
      if (newCond !== prevCond) {
        this._updateBowlVisual();
        this._flashStatus(4200);
        if (newCond === "thin" || newCond === "underweight") {
          this.say(this._pickLine("thin_warn"), 3500, true);
        } else if (newCond === "fit" && (prevCond === "chubby" || prevCond === "fat" || prevCond === "thin" || prevCond === "underweight")) {
          this.say(this._pickLine("recover_fit"), 3200, true);
        }
        this._savePrefs();
      } else if (Math.round(this.hunger) !== prevH || Date.now() - this.lastSaveAt > 15000) {
        if (Math.round(this.hunger) !== prevH) this._updateBowlVisual();
        this._savePrefs();
      }
    }

    // Physics for draggable ceramic food bowl falling onto box top edges
    if (this.bowlFalling && !this.bowlDragging) {
      const prevBY = this.bowlY;
      this.bowlVy += this.GRAVITY * dt;
      this.bowlY += this.bowlVy * dt;
      let landed = false;
      for (const lg of this.getLedges()) {
        if (!lg.isHouse && prevBY <= lg.y + 8 && this.bowlY >= lg.y && this.bowlX >= lg.x1 + 14 && this.bowlX <= lg.x2 - 14) {
          this.bowlY = lg.y;
          this.bowlVy = 0;
          this.bowlLedge = lg;
          this.bowlFalling = false;
          landed = true;
          break;
        }
      }
      const floorY = window.innerHeight - (window.innerWidth <= 840 ? 70 : 6);
      if (!landed && this.bowlY >= floorY) {
        this.bowlY = floorY;
        this.bowlVy = 0;
        this.bowlLedge = { el: null, x1: 10, x2: Math.max(60, window.innerWidth - 10), y: floorY, isFloor: true, isHouse: false };
        this.bowlFalling = false;
        landed = true;
      }
      this._applyBowlTransform();
      if (landed) this._tryLureCatToFood(false);
    }

    // Recover squash & stretch smoothly back to (1, 1)
    this.scaleX += (1 - this.scaleX) * Math.min(1, dt * 11);
    this.scaleY += (1 - this.scaleY) * Math.min(1, dt * 11);

    if (!this.inHouse && !this.dragging) {
      this.animTime += dt;
      this.stateTimer -= dt;

      // Occasional idle study-buddy bubble
      if (ts > this.nextIdleChatAt && (this.state === "idle" || this.state === "loaf" || this.state === "groom")) {
        this.say(this._pickLine("idle"), 3600);
        this.nextIdleChatAt = ts + 28000 + Math.random() * 22000;
      }

      if (this.state === "sulk_march") {
        // Determined parabolic hop straight back into the Cat House!
        this.vy += this.GRAVITY * dt;
        this.x += this.vx * dt;
        this.y += this.vy * dt;
        this.facing = this.vx >= 0 ? 1 : -1;
        this.stateTimer -= dt;
        const t = this.sulkMarchTarget;
        if (this.stateTimer <= 0 || (t && this.vy >= 0 && Math.hypot(this.x - t.x, this.y - t.y) < 38)) {
          this.inHouse = true;
          this.ledge = null;
          this.vx = 0;
          this.vy = 0;
          this.sulkMarchTarget = null;
          this._savePrefs();
          this._updateHouseVisual();
          this._houseEl.classList.remove("is-sulking");
          void this._houseEl.offsetWidth;
          this._houseEl.classList.add("is-sulking");
          this._toastHouse(this._pickLine("sulk_refuse"));
        }
      } else if (this.state === "jump" || this.state === "fall" || this.state === "thrown") {
        const prevY = this.y;
        const isThrown = this.state === "thrown";
        const cond = this._bodyCond();
        const grav = this._getGravity();
        this.vy += grav * dt;
        if (isThrown) {
          // Gentle aerodynamic drag while flung
          const drag = Math.pow(cond === "fat" ? 0.985 : 0.988, dt * 60);
          this.vx *= drag;
          this.vy *= drag;
          this.facing = this.vx >= 0 ? 1 : -1;
          this.airAngle = Math.max(-36, Math.min(36, this.vx / 18));
        } else {
          this.airAngle *= Math.pow(0.85, dt * 60);
        }
        this.x += this.vx * dt;
        this.y += this.vy * dt;
        if (this.fallPeakY === null || this.y < this.fallPeakY) this.fallPeakY = this.y;

        // Slam-dunk check: flung straight into the Cozy Cat House!
        if (isThrown && !this.inHouse) {
          const hr = this._getHouseRect();
          if (hr && this.x >= hr.left + 4 && this.x <= hr.right - 4 && this.y >= hr.top + 14 && this.y <= hr.bottom + 4) {
            this.inHouse = true;
            this.ledge = null;
            this.vx = 0;
            this.vy = 0;
            this.airAngle = 0;
            this._savePrefs();
            this._updateHouseVisual();
            this._housePulse();
            this._toastHouse(this._pickLine("dunk_house"));
            this._applyTransform();
            this.rafId = requestAnimationFrame((t) => this._loop(t));
            return;
          }
        }

        // Elastic viewport wall & ceiling bounces! (Heavier fat cats bounce less!)
        const bounce = isThrown ? (cond === "fat" ? 0.42 : (cond === "chubby" ? 0.5 : 0.58)) : 0.38;
        if (this.x < 22) {
          this.x = 22;
          if (isThrown && Math.abs(this.vx) > 220) {
            this.scaleX = 0.72;
            this.scaleY = 1.24;
            this.say(this._pickLine("wall_bonk"), 1900, true);
          }
          this.vx = Math.abs(this.vx) * bounce;
        }
        if (this.x > window.innerWidth - 22) {
          this.x = window.innerWidth - 22;
          if (isThrown && Math.abs(this.vx) > 220) {
            this.scaleX = 0.72;
            this.scaleY = 1.24;
            this.say(this._pickLine("wall_bonk"), 1900, true);
          }
          this.vx = -Math.abs(this.vx) * bounce;
        }
        if (this.y < this.SIZE && this.vy < 0) {
          this.y = this.SIZE;
          this.vy = Math.abs(this.vy) * bounce;
          this.scaleX = 1.22;
          this.scaleY = 0.78;
        }

        const finishLanding = (lg) => {
          const dropDist = this.fallPeakY !== null ? (this.y - this.fallPeakY) : 0;
          const impactSpd = Math.hypot(this.vx, this.vy);
          const carryVx = isThrown ? Math.max(-420, Math.min(420, this.vx * 0.55)) : 0;
          const wasToFood = !!(this.jumpTarget && this.jumpTarget.toFood);
          this.fallPeakY = null;
          this.airAngle = 0;
          this.y = lg.y;
          this.ledge = lg;
          this.vx = 0;
          this.vy = 0;
          this.jumpTarget = null;
          if (wasToFood && this.foodLevel > 0 && Math.abs(this.y - this.bowlY) <= 18 && Math.abs(this.x - this.bowlX) <= 72) {
            this.facing = this.bowlX >= this.x ? 1 : -1;
            this.scaleX = 1.15;
            this.scaleY = 0.86;
            this._setState("sniff", 1.5);
            this.say(this._pickLine("sniff_food"), 2200, true);
          } else if (dropDist >= 200 || (isThrown && impactSpd >= 520)) {
            const now = performance.now();
            if (now - this.lastHighDropAt > 30000) this.highDropCount = 0;
            this.lastHighDropAt = now;
            this.highDropCount++;
            // High fall or hard throw! Hilarious pancake splat -> dizzy spinning stars!
            this.scaleX = 1.38;
            this.scaleY = 0.62;
            this.slideVx = carryVx * 0.5;
            this.dizzyDuration = dropDist >= 340 || impactSpd >= 780 ? 2.6 : 1.9;
            this._setState("splat", 0.28);
            this.say(this._pickLine("dizzy"), 2600, true);
          } else {
            // Normal soft squash & stretch landing (+ heavy thud & panting if fat, slump if thin!)
            const landCond = this._bodyCond();
            this.scaleX = landCond === "fat" ? 1.34 : 1.24;
            this.scaleY = landCond === "fat" ? 0.68 : 0.76;
            this.slideVx = carryVx;
            if (landCond === "fat" && Math.random() < 0.75) {
              this._setState("fat_pant", 2.2);
              this.say(this._pickLine("fat_pant"), 2800);
            } else if ((landCond === "underweight" || landCond === "thin") && Math.random() < 0.55) {
              this._setState("thin_slump", 3.0);
            } else {
              this._setState(Math.random() < 0.35 ? "idle" : "walk", Math.random() < 0.35 ? 1.2 : 2.2);
            }
          }
        };

        // Check swept collision against box top edges ONLY when descending (vy >= 0)
        if (this.vy >= 0) {
          const ledges = this.getLedges();
          for (const lg of ledges) {
            if (prevY <= lg.y + 8 && this.y >= lg.y && this.x >= lg.x1 + 6 && this.x <= lg.x2 - 6) {
              finishLanding(lg);
              break;
            }
          }
          // Safety floor fallback
          const floorY = window.innerHeight - (window.innerWidth <= 840 ? 70 : 6);
          if (!this.ledge && this.y >= floorY) {
            finishLanding({ el: null, x1: 10, x2: Math.max(60, window.innerWidth - 10), y: floorY, isFloor: true, isHouse: false });
          }
        }
      } else {
        // Grounded states: apply landing skid friction safely clamped to current ledge
        if (this.ledge && Math.abs(this.slideVx) > 8) {
          this.x = Math.max(this.ledge.x1 + 14, Math.min(this.ledge.x2 - 14, this.x + this.slideVx * dt));
          this.slideVx *= Math.pow(0.84, dt * 60);
        } else {
          this.slideVx = 0;
        }
        // Verify current box ledge still exists & is visible
        if (!this._refreshCurrentLedge()) {
          this.ledge = null;
          this.vy = 0;
          this.fallPeakY = this.y;
          this._setState("fall", 5);
        } else if (this.state === "splat") {
          if (this.stateTimer <= 0) {
            this.scaleX = 1.08;
            this.scaleY = 0.94;
            this._setState("dizzy", this.dizzyDuration || 2.5);
          }
        } else if (this.state === "dizzy") {
          if (this.stateTimer <= 0) {
            // After 3 consecutive high drops (or 2 if already sulking), storm back to the house pouting!
            if (this.isSulking) {
              this.sulkLockUntil = performance.now() + 4500;
              this._setState("sulk_lock", 4.5);
              this.say(this._pickLine("sulk_refuse"), 3000, true);
            } else if (this.highDropCount >= 3) {
              this._startSulkStormHome();
            } else {
              this._setState("stretch", 1.3);
            }
          }
        } else if (this.state === "sulk" || this.state === "sulk_lock") {
          if (this.state === "sulk_lock" && this.stateTimer <= 0 && !this.isSulking) {
            this._setState("idle", 1.2);
          }
        } else if (this.state === "headpat") {
          if (this.stateTimer <= 0) {
            this._setState(this.isSulking ? "sulk" : "idle", 5);
          }
        } else if (this.state === "headpat_ok") {
          if (this.stateTimer <= 0) {
            this._setState("stretch", 1.2);
          }
        } else if (this.state === "to_food") {
          if (this.foodLevel <= 0 || this.bowlFalling || this.bowlDragging) {
            this._setState("idle", 1.0);
          } else {
            const side = this.x <= this.bowlX ? -30 : 30;
            const targetX = Math.max(this.ledge.x1 + 14, Math.min(this.ledge.x2 - 14, this.bowlX + side));
            const dx = targetX - this.x;
            if (Math.abs(dx) <= 8) {
              this.facing = this.bowlX >= this.x ? 1 : -1;
              this._setState("sniff", 1.4);
              this.say(this._pickLine("sniff_food"), 2200, true);
            } else {
              this.facing = dx >= 0 ? 1 : -1;
              this.x += this.facing * Math.round(this._getWalkSpeed() * 1.45) * dt;
            }
          }
        } else if (this.state === "sniff") {
          this.facing = this.bowlX >= this.x ? 1 : -1;
          if (this.stateTimer <= 0) {
            if (this.foodLevel > 0) {
              this.foodBitesTaken = 0;
              this.eatTimer = 0;
              this.mealStartHunger = this.hunger;
              this._setState("eat", this.foodLevel >= 2 ? 3.4 : 2.2);
              this.say(this._pickLine("eat_food"), 2500, true);
            } else {
              this._setState("hungry_beg", 2.4);
              this.say(this._pickLine("hungry_beg"), 3000, true);
            }
          }
        } else if (this.state === "eat") {
          this.facing = this.bowlX >= this.x ? 1 : -1;
          this.eatTimer += dt;
          this.hunger = Math.min(100, this.hunger + 16 * dt);
          if (this.eatTimer >= 1.5 && this.foodLevel > 0 && !this.bowlDragging) {
            this.eatTimer = 0;
            this.foodLevel = Math.max(0, this.foodLevel - 1);
            this._updateBowlVisual();
            this._savePrefs();
          }
          if (this.stateTimer <= 0 || this.foodLevel <= 0 || this.bowlDragging) {
            const startH = this.mealStartHunger;
            const prevCond = this._bodyCond();
            if (this.foodLevel > 0 && this.stateTimer <= 0) {
              this.foodLevel = Math.max(0, this.foodLevel - 1);
            }
            // Realistic meal satiety + weight effects!
            this.hunger = Math.min(100, Math.max(this.hunger, startH + 34));
            if (startH >= this.OVERFEED_THRESHOLD) {
              // Overfeeding! Even slightly hungry + fed repeatedly -> cat gets chubby -> fat!
              const gain = startH >= 78 ? 11 : 7;
              this.weight = Math.min(100, this.weight + gain);
              this.mealResult = "overfeed";
            } else if (this.weight < 46) {
              // Healthy meal while underweight/thin -> gently regains weight!
              const rec = this.weight < 26 ? 9 : 6;
              this.weight = Math.min(54, this.weight + rec);
              this.mealResult = this._bodyCond() === "fit" && prevCond !== "fit" ? "recover" : "happy";
            } else {
              this.mealResult = "happy";
            }
            this._mealPrevCond = prevCond;
            this._updateBowlVisual();
            this._flashStatus(4200);
            this._savePrefs();
            this._setState("lick_lips", 1.25);
          }
        } else if (this.state === "lick_lips") {
          if (this.stateTimer <= 0) {
            const condNow = this._bodyCond();
            if (this.mealResult === "overfeed") {
              if (condNow === "fat" && this._mealPrevCond !== "fat") {
                this.say(this._pickLine("fat_gain"), 4000, true);
                this._setState("fat_roll", 3.6);
              } else if (condNow === "chubby" && this._mealPrevCond !== "chubby" && this._mealPrevCond !== "fat") {
                this.say(this._pickLine("chubby_warn"), 3800, true);
                this._setState("fat_idle", 2.8);
              } else {
                this.say(this._pickLine("overeat"), 3400, true);
                this._setState(condNow === "fat" ? "fat_pant" : "full_happy", 2.4);
              }
            } else if (this.mealResult === "recover") {
              this.say(this._pickLine("recover_fit"), 3600, true);
              this._setState("full_happy", 2.2);
            } else {
              this.say(this._pickLine("full_happy"), 3200, true);
              this._setState("full_happy", 2.2);
            }
            this.mealResult = null;
          }
        } else if (this.state === "full_happy") {
          if (this.stateTimer <= 0) {
            const c = this._bodyCond();
            if (c === "fat") this._setState("fat_roll", 4.5);
            else if (c === "thin" || c === "underweight") this._setState("thin_idle", 3.0);
            else this._setState(Math.random() < 0.55 ? "groom" : "loaf", 3.6);
          }
        } else if (this.state === "hungry_beg") {
          if (this.stateTimer <= 0) {
            const c = this._bodyCond();
            this._setState(c === "thin" || c === "underweight" ? "thin_slump" : "idle", c === "thin" || c === "underweight" ? 3.5 : 1.5);
          }
        } else if (this.state === "walk" || this.state === "run") {
          const condNow = this._bodyCond();
          const spd = this.state === "run" ? (this._getRunSpeed() || this._getWalkSpeed()) : this._getWalkSpeed();
          this.x += this.facing * spd * dt;
          const minX = this.ledge.x1 + 14;
          const maxX = this.ledge.x2 - 14;
          if (this.x <= minX || this.x >= maxX) {
            this.x = Math.max(minX, Math.min(maxX, this.x));
            if (condNow === "fat") {
              // Fat cat gets winded just reaching the edge of a card!
              this.facing *= -1;
              this._setState("fat_pant", 2.5);
              if (Math.random() < 0.45) this.say(this._pickLine("fat_pant"), 2800);
            } else if (condNow === "underweight" || condNow === "thin") {
              this.facing *= -1;
              this._setState("thin_slump", 3.4);
            } else {
              // Realistic edge hesitation: turn around, scratch edge, or leap to another box!
              const roll = Math.random();
              if (roll < 0.38) {
                const jt = this._tryPickJumpTarget();
                if (jt) {
                  this.jumpTarget = jt;
                  this.facing = jt.tx >= this.x ? 1 : -1;
                  this.scaleX = 1.12;
                  this.scaleY = 0.86;
                  this._setState("pounce", 0.42);
                } else {
                  this.facing *= -1;
                  this._setState("scratch_e", 1.1);
                }
              } else if (roll < 0.58) {
                this._setState("scratch_e", 1.2);
              } else {
                this.facing *= -1;
                this._setState("idle", 0.8);
              }
            }
          }
          if (this.stateTimer <= 0) {
            if (condNow === "fat" && Math.random() < 0.6) {
              this._setState("fat_pant", 2.3);
            } else {
              this._chooseNextBehavior();
            }
          }
        } else if (this.state === "pounce") {
          // Subtle butt-wiggle crouch before jumping!
          this.scaleX = 1.12 + Math.sin(this.animTime * 34) * 0.04;
          this.scaleY = 0.86 - Math.sin(this.animTime * 34) * 0.03;
          if (this.stateTimer <= 0) {
            if (this.jumpTarget) this._launchJump(this.jumpTarget);
            else this._setState("idle", 1.0);
          }
        } else if (this.stateTimer <= 0) {
          this._chooseNextBehavior();
        }
      }

      // Natural blinking timer while idling
      this.blinkTimer -= dt;
      if (this.blinkTimer <= 0) {
        if (this.blinking) {
          this.blinking = false;
          this.blinkTimer = 2.6 + Math.random() * 3.2;
        } else {
          this.blinking = true;
          this.blinkTimer = 0.16;
        }
      }

      this._updateSpriteFrame();
      this._applyTransform();
    } else if (this.dragging) {
      this.animTime += dt;
      this._updateSpriteFrame();
    }

    this.rafId = requestAnimationFrame((t) => this._loop(t));
  },

  _updateSpriteFrame() {
    let seq = this.ANIMS.idle;
    let fps = 4;
    let flip = false;

    const cond = this._bodyCond();
    switch (this.state) {
      case "idle":
        if (cond === "fat") seq = this.ANIMS.fat_idle;
        else if (cond === "thin" || cond === "underweight") seq = this.ANIMS.thin_idle;
        else if (this.blinking) seq = this.ANIMS.idle_blink;
        else if (Math.sin(this.animTime * 2.2) > 0.5) seq = this.ANIMS.idle_tail;
        else seq = this.ANIMS.idle;
        break;
      case "walk":
      case "to_food":
        if (cond === "fat" || cond === "chubby") {
          seq = this.ANIMS.fat_walk;
          fps = cond === "fat" ? 4.5 : 6;
          flip = this.facing < 0;
        } else if (cond === "thin" || cond === "underweight") {
          seq = this.ANIMS.thin_walk;
          fps = 4;
          flip = this.facing < 0;
        } else {
          seq = this.facing >= 0 ? this.ANIMS.walk_e : this.ANIMS.walk_w;
          fps = this.state === "to_food" ? 9 : 7;
        }
        break;
      case "run":
        seq = this.facing >= 0 ? this.ANIMS.walk_e : this.ANIMS.walk_w;
        fps = 12;
        break;
      case "pounce":
        seq = this.ANIMS.pounce;
        flip = this.facing < 0;
        break;
      case "jump":
        seq = this.vy < 0
          ? (this.facing >= 0 ? this.ANIMS.jump_e : this.ANIMS.jump_w)
          : (this.facing >= 0 ? this.ANIMS.fall_e : this.ANIMS.fall_w);
        break;
      case "thrown":
        seq = Math.abs(this.vx) > 420
          ? (this.facing >= 0 ? this.ANIMS.jump_e : this.ANIMS.jump_w)
          : (this.vy < -60 ? this.ANIMS.drag : (this.facing >= 0 ? this.ANIMS.fall_e : this.ANIMS.fall_w));
        fps = 8;
        break;
      case "fall":
        seq = this.facing >= 0 ? this.ANIMS.fall_e : this.ANIMS.fall_w;
        break;
      case "groom":
        seq = this.ANIMS.groom;
        fps = 4;
        flip = this.facing < 0;
        break;
      case "scratch_e":
        seq = this.ANIMS.scratch_e;
        fps = 6;
        flip = this.facing < 0;
        break;
      case "sleep":
        seq = this.ANIMS.sleep;
        fps = 1.6;
        break;
      case "yawn":
        seq = this.ANIMS.yawn;
        break;
      case "loaf":
        seq = this.ANIMS.loaf;
        flip = this.facing < 0;
        break;
      case "stretch":
        seq = this.ANIMS.stretch;
        flip = this.facing < 0;
        break;
      case "pet":
        seq = this.ANIMS.pet;
        fps = 4;
        break;
      case "alert":
        seq = this.ANIMS.alert;
        break;
      case "drag":
        seq = this.ANIMS.drag;
        fps = 5;
        break;
      case "dizzy":
        seq = this.ANIMS.dizzy;
        fps = 5;
        break;
      case "splat":
        seq = this.ANIMS.splat;
        break;
      case "sulk":
      case "sulk_lock":
        seq = this.ANIMS.sulk;
        fps = 3.5;
        break;
      case "sulk_march":
        seq = this.facing >= 0 ? this.ANIMS.walk_e : this.ANIMS.walk_w;
        fps = 11;
        break;
      case "headpat":
        seq = this.ANIMS.headpat;
        break;
      case "headpat_ok":
        seq = this.ANIMS.headpat_ok;
        break;
      case "sniff":
        seq = this.ANIMS.sniff;
        fps = 4;
        flip = this.facing < 0;
        break;
      case "eat":
        seq = this.ANIMS.eat;
        fps = 5;
        flip = this.facing < 0;
        break;
      case "lick_lips":
        seq = this.ANIMS.lick_lips;
        break;
      case "full_happy":
        seq = this.ANIMS.full_happy;
        break;
      case "hungry_beg":
        seq = this.ANIMS.hungry_beg;
        fps = 3;
        break;
      case "fat_idle":
        seq = this.ANIMS.fat_idle;
        break;
      case "fat_pant":
        seq = this.ANIMS.fat_pant;
        break;
      case "fat_roll":
        seq = this.ANIMS.fat_roll;
        flip = this.facing < 0;
        break;
      case "thin_idle":
        seq = this.ANIMS.thin_idle;
        break;
      case "thin_slump":
        seq = this.ANIMS.thin_slump;
        flip = this.facing < 0;
        break;
    }

    const idx = Math.floor(this.animTime * fps) % seq.length;
    const [col, row] = seq[idx];
    const [bsx, bsy] = this._bodyScaleForState();
    const breath = (this.state === "fat_pant")
      ? Math.sin(this.animTime * 11) * 0.04
      : (this.state === "thin_slump" ? Math.sin(this.animTime * 2.4) * 0.02 : 0);
    const wobble = this.state === "dizzy"
      ? Math.sin(this.animTime * 10) * 6
      : (this.state === "sulk_lock"
        ? Math.sin(this.animTime * 18) * 3
        : (this.state === "thrown" ? this.airAngle : 0));
    this._spriteEl.style.backgroundPosition = `${-col * this.SIZE}px ${-row * this.SIZE}px`;
    this._spriteEl.style.transform = `rotate(${wobble.toFixed(1)}deg) scale(${((flip ? -1 : 1) * this.scaleX * bsx * (1 + breath)).toFixed(3)}, ${(this.scaleY * bsy * (1 - breath)).toFixed(3)})`;
  },

  _applyTransform() {
    if (!this._catEl) return;
    // Anchor bottom-center of cat sprite precisely on (this.x, this.y)
    const tx = Math.round(this.x - this.SIZE / 2);
    const ty = Math.round(this.y - this.SIZE + 3);
    this._catEl.style.transform = `translate3d(${tx}px, ${ty}px, 0)`;
  },
};

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", () => PixelCat.init());
} else {
  PixelCat.init();
}
window.PixelCat = PixelCat;
