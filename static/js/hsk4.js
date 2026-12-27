/* HSK 4 Textbook (10 Chapters + Embedded Practice), Personal Vocabulary Notebook,
   3,317-Word SQLite Library & Lively Illustrated 4-Skill Trainer (VI <-> 中文) */

const SKILL_META = {
  listening: {
    key: "nav_listening", subKey: "sk_listening_sub", zh: "听力", cls: "sk-listening", art: "sk_listen",
    svg: `<svg class="ico" style="width:22px;height:22px" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3zM3 19a2 2 0 0 0 2 2h1a2 2 0 0 0 2-2v-3a2 2 0 0 0-2-2H3z"/></svg>`,
  },
  speaking: {
    key: "nav_speaking", subKey: "sk_speaking_sub", zh: "口语", cls: "sk-speaking", art: "sk_speak",
    svg: `<svg class="ico" style="width:22px;height:22px" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" x2="12" y1="19" y2="22"/></svg>`,
  },
  reading: {
    key: "nav_reading", subKey: "sk_reading_sub", zh: "阅读", cls: "sk-reading", art: "sk_read",
    svg: `<svg class="ico" style="width:22px;height:22px" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>`,
  },
  writing: {
    key: "nav_writing", subKey: "sk_writing_sub", zh: "书写", cls: "sk-writing", art: "sk_write",
    svg: `<svg class="ico" style="width:22px;height:22px" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z"/><path d="m15 5 4 4"/></svg>`,
  },
};

const ProgressStore = {
  KEY: "hanxuoi_item_progress_v1",
  _cache: null,
  _listening: false,
  _bind() {
    if (this._listening || typeof window === "undefined") return;
    this._listening = true;
    window.addEventListener("storage", (e) => {
      if (e.key === this.KEY) this._cache = null;
    });
    const flushActive = () => {
      const el = document.activeElement;
      if (!el) return;
      if (el.dataset && el.dataset.gpKey) {
        if (el.value) this.set("grammar_pr", el.dataset.gpKey, el.value);
        else this.del("grammar_pr", el.dataset.gpKey);
      } else if (el.matches && el.matches("[data-pic-input]")) {
        const card = el.closest("[data-wbw-pic]");
        if (card && card.dataset.wbwPic) {
          const prev = this.get("wbw_pic", card.dataset.wbwPic, null);
          const obj = prev && typeof prev === "object" ? { ...prev, text: el.value } : { text: el.value, checked: false, ok: false };
          if (obj.text || obj.checked) this.set("wbw_pic", card.dataset.wbwPic, obj);
          else this.del("wbw_pic", card.dataset.wbwPic);
        }
      }
    };
    window.addEventListener("pagehide", flushActive);
    document.addEventListener("visibilitychange", () => { if (document.visibilityState === "hidden") flushActive(); });
  },
  _load() {
    this._bind();
    if (this._cache) return this._cache;
    try {
      const raw = localStorage.getItem(this.KEY);
      this._cache = raw ? JSON.parse(raw) : {};
    } catch (_) {
      this._cache = {};
    }
    return this._cache;
  },
  _save() {
    try {
      localStorage.setItem(this.KEY, JSON.stringify(this._cache || {}));
      if (typeof window !== "undefined") window.dispatchEvent(new CustomEvent("hanxuoi:saved"));
    } catch (_) {}
  },
  get(ns, key, fallback = null) {
    const db = this._load();
    return db[ns] && Object.prototype.hasOwnProperty.call(db[ns], key) ? db[ns][key] : fallback;
  },
  set(ns, key, val) {
    const db = this._load();
    if (!db[ns]) db[ns] = {};
    db[ns][key] = val;
    this._save();
  },
  del(ns, key) {
    const db = this._load();
    if (db[ns] && Object.prototype.hasOwnProperty.call(db[ns], key)) {
      delete db[ns][key];
      this._save();
    }
  },
  clearPrefix(ns, prefix) {
    const db = this._load();
    if (!db[ns]) return;
    Object.keys(db[ns]).forEach((k) => { if (k.startsWith(prefix)) delete db[ns][k]; });
    this._save();
  },
  countPrefix(ns, prefix) {
    const db = this._load();
    if (!db[ns]) return 0;
    return Object.keys(db[ns]).filter((k) => k.startsWith(prefix)).length;
  },
  // One-time safe lookup helper for legacy trKey (`wbq-u-p-idx`) -> unified (`wbq-u-p`)
  getLegacyWbl(uPartKey, idx, qi) {
    const v = this.get("wbl", `${uPartKey}-${qi}`, null);
    if (v !== null && v !== undefined) return v;
    const old = this.get("wbl", `${uPartKey}-${idx}-${qi}`, null);
    if (old !== null && old !== undefined) {
      this.set("wbl", `${uPartKey}-${qi}`, old);
      return old;
    }
    return null;
  },
};

const HSK4State = {
  activeSkill: "listening",
  skillSubMode: "exam",
  skillUnitFilter: 0, // 0 = all 10 textbook chapters, 1..10 = specific chapter
  itemIdx: 0,
  drillIdx: 0,
  strokeIdx: 0,
  currTab: "chapters", // chapters | vocab | grammar | particles
  unitTab: "texts", // texts | practice | vocab | notes
  textsSubTab: "dialogues", // dialogues | monologue
  activeTextSec: "k0", // warmup | k0..k4 | culture
  activeTextIdx: 0,
  unitVocabSub: "core", // core | grammar | ext
  grammarUnitFilter: 0,
  warmupSelectedWord: null,
  warmupMatched: {},
  monologueTextId: null,
  roleplayRole: null,
  textsShowPy: true,
  textsShowVi: true,
  unitSkill: "listening", // listening | speaking | reading | writing
  unitSubMode: "exam", // exam | vocab_drill | stroke | monologue
  activeUnitNo: 0,
  vocabQuery: "",
  vocabStd: "hsk2",
  vocabLevel: 4,
  vocabUnit: 0,
  vocabPage: 1,
  noteQuery: "",
  noteTag: "",
  noteUnit: "all", // "all" | "0" (unassigned) | "1".."10"
  noteGroupByUnit: true,
  noteUnitsCache: [],
  noteFocusSearch: false,
  cueUnitNo: 0,
  overview: null,
};

const HSK4Views = {
  renderFourSkillStrip(skillsStats = {}) {
    const isZh = I18N.isZh();
    return `
      <section class="skills-bento" aria-label="${Components.esc(I18N.t("sec_skills"))}">
        ${Object.entries(SKILL_META)
          .map(([key, m]) => {
            const st = skillsStats[key] || { pct: 0, completed_items: 0, total_items: 0 };
            return `
              <a href="#skills/${key}" class="skill-tile">
                <div class="row-between">
                  <div class="skill-tile-ico ${m.cls}">${m.svg}</div>
                  <span class="pill ${st.pct >= 50 ? "pill-sage" : ""}">${st.pct}%</span>
                </div>
                <div>
                  <div style="font-size:16px; font-weight:700">
                    ${isZh ? `<span style="font-family:var(--font-zh)">${m.zh}</span>` : `${Components.esc(I18N.t(m.key))} <span style="font-family:var(--font-zh); font-weight:500; color:var(--text-muted); font-size:14px">${m.zh}</span>`}
                  </div>
                  <div style="font-size:12.5px; color:var(--text-muted); margin-top:2px">${st.completed_items}/${st.total_items} ${isZh ? "题" : "bài"}</div>
                </div>
              </a>
            `;
          })
          .join("")}
      </section>
    `;
  },

  /* ============================================================
     1. CURRICULUM PAGE (#curriculum — 10 Textbook Chapters + 3,317 Words)
     ============================================================ */
  async renderCurriculumPage() {
    const main = document.getElementById("main-content");
    main.innerHTML = `<div class="loading-state"><div class="spinner"></div></div>`;
    try {
      const ov = await API.hsk4Overview();
      HSK4State.overview = ov;

      main.innerHTML = `
        <div class="page-wrap stack-lg">
          <div class="row-between">
            <div>
              <h1 style="margin:0; font-size:24px">${Components.esc(I18N.t("book_title"))}</h1>
              <div style="font-size:13.5px; color:var(--text-muted); margin-top:2px">${Components.esc(I18N.t("book_sub"))}</div>
            </div>
            <a href="https://online.anyflip.com/ikudo/bjsy/mobile/index.html" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">
              📖 ${Components.esc(I18N.t("open_textbook"))} ↗
            </a>
          </div>

          <div class="subtabs" role="tablist">
            <button type="button" class="subtab ${HSK4State.currTab === "chapters" ? "active" : ""}" data-curr-tab="chapters">${Components.esc(I18N.t("tab_chapters"))}</button>
            <button type="button" class="subtab ${HSK4State.currTab === "vocab" ? "active" : ""}" data-curr-tab="vocab">${Components.esc(I18N.t("tab_all_vocab"))}</button>
            <button type="button" class="subtab ${HSK4State.currTab === "grammar" ? "active" : ""}" data-curr-tab="grammar">${Components.esc(I18N.t("tab_grammar"))}</button>
            <button type="button" class="subtab ${HSK4State.currTab === "particles" ? "active" : ""}" data-curr-tab="particles">${Components.esc(I18N.t("tab_particles"))}</button>
          </div>

          <section id="curriculum-body"></section>
        </div>
      `;

      main.querySelectorAll("[data-curr-tab]").forEach((b) => {
        b.addEventListener("click", () => { HSK4State.currTab = b.dataset.currTab; this.renderCurriculumPage(); });
      });

      if (HSK4State.currTab === "vocab") await this.renderVocabTab(ov.units);
      else if (HSK4State.currTab === "grammar") await this.renderGrammarTab(ov.units);
      else if (HSK4State.currTab === "particles") await renderParticlesTabIn(document.getElementById("curriculum-body"));
      else this.renderChaptersGrid(ov.units);
    } catch (e) {
      main.innerHTML = `<div class="card"><p style="color:var(--danger)">${Components.esc(e.message)}</p></div>`;
    }
  },

  renderChaptersGrid(units) {
    const body = document.getElementById("curriculum-body");
    const isZh = I18N.isZh();
    const skLabels = [
      { key: "listening", icon: "🎧", vi: "Nghe", zh: "听" },
      { key: "speaking", icon: "🎙️", vi: "Nói", zh: "说" },
      { key: "reading", icon: "📖", vi: "Đọc", zh: "读" },
      { key: "writing", icon: "✍️", vi: "Viết", zh: "写" },
    ];
    body.innerHTML = `
      <div class="chapter-grid">
        ${units
          .map((u) => {
            const sp = u.skill_progress || {};
            const totItems = u.total_items || 12;
            const doneItems = u.completed_items || 0;
            const media = Illustrations.chapterMedia(u.unit_no);
            return `
            <article class="chapter-card has-photo">
              <a href="#unit/${u.unit_no}" class="chapter-photo-cover" aria-label="${Components.esc(u.title_zh)}">
                <img src="${media.img}" alt="${Components.esc(u.title_zh)}" loading="lazy" />
                <div class="chapter-photo-badges">
                  <span class="photo-badge primary">${isZh ? `第${u.unit_no}课` : `Bài ${u.unit_no}`}</span>
                  <span class="photo-badge ${doneItems > 0 ? "sage" : ""}">${doneItems}/${totItems}</span>
                </div>
              </a>

              <div class="chapter-card-body">
                <a href="#unit/${u.unit_no}" style="text-decoration:none; color:inherit">
                  <div style="font-family:var(--font-zh); font-size:19px; font-weight:700; line-height:1.3">${Components.esc(u.title_zh)}</div>
                  <div style="font-size:13.5px; color:var(--text-muted); margin-top:2px">${Components.esc(isZh ? u.pinyin : u.title_vi)}</div>
                </a>

                <div class="chapter-meme-strip">
                  🎭 ${Components.esc(isZh ? media.meme_zh : media.meme_vi)}
                </div>

                <div class="chapter-skill-chips">
                  ${skLabels
                    .map((sk) => {
                      const p = sp[sk.key] || { done: 0, total: 3 };
                      const isDone = p.total > 0 && p.done >= p.total;
                      return `<a href="#unit/${u.unit_no}/${sk.key}" class="chapter-skill-chip ${isDone ? "done" : ""}">${sk.icon} ${isZh ? sk.zh : sk.vi} ${p.done}/${p.total}</a>`;
                    })
                    .join("")}
                </div>

                <div class="row-between" style="padding-top:8px; margin-top:auto; border-top:1px solid var(--border)">
                  <span class="pill">${u.core_word_count || 33} ${isZh ? "生词" : "từ mới"} · ${u.texts_count || 5} ${isZh ? "篇课文" : "bài khóa"}</span>
                  <a href="#unit/${u.unit_no}" style="font-size:13.5px; font-weight:700; color:var(--primary); text-decoration:none">${Components.esc(I18N.t("practice_now"))} →</a>
                </div>
              </div>
            </article>`;
          })
          .join("")}
      </div>
    `;
  },

  /* ============================================================
     2. CHAPTER WORKSPACE (#unit/<1..10>[/<skill>] — Unified 4 Skills + Vocab + Notes)
     ============================================================ */
  async renderUnitWorkspace(unitNo, skillParam = null) {
    if (HSK4State.activeUnitNo !== unitNo) {
      HSK4State.activeUnitNo = unitNo;
      HSK4State.itemIdx = 0;
      HSK4State.drillIdx = 0;
      HSK4State.strokeIdx = 0;
      HSK4State.unitSubMode = "exam";
      HSK4State.activeTextSec = "k0";
      HSK4State.activeTextIdx = 0;
      HSK4State.unitVocabSub = "core";
      HSK4State.warmupSelectedWord = null;
      HSK4State.warmupMatched = {};
      HSK4State.monologueTextId = null;
      HSK4State.roleplayRole = null;
      if (!skillParam) {
        HSK4State.unitTab = "texts";
        HSK4State.textsSubTab = "dialogues";
      }
    }
    if (skillParam && SKILL_META[skillParam]) {
      HSK4State.unitTab = "practice";
      HSK4State.unitSkill = skillParam;
      HSK4State.unitSubMode = "exam";
      HSK4State.itemIdx = 0;
    }

    const main = document.getElementById("main-content");
    main.innerHTML = `<div class="loading-state"><div class="spinner"></div></div>`;
    try {
      const data = await API.bookUnit(unitNo);
      const u = data.unit;
      const isZh = I18N.isZh();
      const stAll = data.skill_stats || {};
      const totalEx = Object.values(stAll).reduce((a, s) => a + (s.total_items || 0), 0);
      const doneEx = Object.values(stAll).reduce((a, s) => a + (s.completed_items || 0), 0);
      const textsCount = (data.texts?.dialogues?.length || 0) + (data.texts?.passages?.length || 0);
      const coreVocabCount = (data.vocab || []).filter((w) => w.is_core).length || data.vocab.length;
      const media = Illustrations.chapterMedia(u.unit_no);

      main.innerHTML = `
        <div class="page-wrap stack-md">
          ${isZh ? `<div class="zh-immersion-bar"><span>💡 ${Components.esc(I18N.t("zh_immersion_tip"))}</span></div>` : ""}
          <div class="unit-topbar">
            <a href="#curriculum" class="link-quiet">${Components.esc(I18N.t("back_to_book"))}</a>
            <div class="row" style="gap:4px">
              ${u.unit_no > 1 ? `<a href="#unit/${u.unit_no - 1}" class="link-quiet">‹ ${isZh ? `第${u.unit_no - 1}课` : `Bài ${u.unit_no - 1}`}</a>` : ""}
              ${u.unit_no < 10 ? `<a href="#unit/${u.unit_no + 1}" class="link-quiet">${isZh ? `第${u.unit_no + 1}课` : `Bài ${u.unit_no + 1}`} ›</a>` : ""}
              <a href="${Components.esc(u.textbook_url)}" target="_blank" rel="noopener noreferrer" class="link-quiet">${Components.esc(I18N.t("open_textbook"))} ↗</a>
            </div>
          </div>

          <section class="unit-header-clean">
            <img src="${media.img}" alt="${Components.esc(u.title_zh)}" class="unit-thumb-sm" />
            <div style="min-width:0; flex:1">
              <div class="unit-meta-inline">
                ${isZh ? `第 ${u.unit_no}/10 课 · ${coreVocabCount} 生词 · ${textsCount} 篇课文 · ${data.grammar.length} 个注释 · 练习 ${doneEx}/${totalEx}` : `Bài ${u.unit_no}/10 · ${coreVocabCount} từ mới sách · ${textsCount} bài khóa · ${data.grammar.length} ngữ pháp · ${doneEx}/${totalEx} bài tập`}
              </div>
              <h1 style="margin:0 0 3px; font-size:21px; line-height:1.3">
                <span style="font-family:var(--font-zh)">${Components.esc(u.title_zh)}</span>
                ${!isZh ? `<span style="font-size:16px; font-weight:600; color:var(--text-muted); margin-left:8px">${Components.esc(u.title_vi)}</span>` : `<span style="font-size:14.5px; font-weight:500; color:var(--text-muted); margin-left:8px">${Components.esc(u.pinyin)}</span>`}
              </h1>
              <div style="font-size:13.5px; color:var(--text-muted); line-height:1.45">${Components.esc(isZh ? u.summary_zh : u.summary_vi)}</div>
            </div>
          </section>

          <div class="unit-tabs-underline" role="tablist">
            <button type="button" class="unit-tab-btn ${HSK4State.unitTab === "texts" ? "active" : ""}" data-utab="texts">${Components.esc(I18N.t("unit_tab_texts"))} (${textsCount})</button>
            <button type="button" class="unit-tab-btn ${HSK4State.unitTab === "practice" ? "active" : ""}" data-utab="practice">${Components.esc(I18N.t("unit_tab_practice"))} (${totalEx})</button>
            <button type="button" class="unit-tab-btn ${HSK4State.unitTab === "vocab" ? "active" : ""}" data-utab="vocab">${Components.esc(I18N.t("unit_tab_vocab"))}</button>
            <button type="button" class="unit-tab-btn ${HSK4State.unitTab === "cue" ? "active" : ""}" data-utab="cue">${isZh ? "抽认卡" : "Cue Card"}</button>
            <button type="button" class="unit-tab-btn ${HSK4State.unitTab === "notes" ? "active" : ""}" data-utab="notes">${Components.esc(I18N.t("unit_tab_notes"))} (${data.notes.length})</button>
          </div>

          <section id="unit-tab-body"></section>
        </div>
      `;

      main.querySelectorAll("[data-utab]").forEach((b) => {
        b.addEventListener("click", () => {
          HSK4State.unitTab = b.dataset.utab;
          this.renderUnitWorkspace(unitNo);
        });
      });

      const body = document.getElementById("unit-tab-body");
      if (HSK4State.unitTab === "texts") this.renderUnitTextsTab(body, data);
      else if (HSK4State.unitTab === "vocab") this.renderUnitVocabTab(body, data);
      else if (HSK4State.unitTab === "cue") this.renderCueCardStudio(body, { unitNo: data.unit.unit_no, showUnitPicker: false });
      else if (HSK4State.unitTab === "notes") this.renderUnitNotesTab(body, data);
      else this.renderUnitPracticeTab(body, data);
    } catch (e) {
      main.innerHTML = `<div class="card"><p style="color:var(--danger)">${Components.esc(e.message)}</p></div>`;
    }
  },

  makeClickableZh(text) {
    return Array.from(text || "")
      .map((ch) => (/[\u4e00-\u9fff]/.test(ch) ? `<span class="tap-char" data-lookup-zh="${ch}">${ch}</span>` : Components.esc(ch)))
      .join("");
  },

  _buildUnitTextDrills(data) {
    const uno = data?.unit?.unit_no || 1;
    const t = data?.texts || {};
    return [
      ...(t.dialogues || []).map((dl) => ({ kind: "dialogue", unit_no: uno, ...dl })),
      ...(t.passages || []).map((ps) => ({ kind: "passage", unit_no: uno, ...ps })),
    ];
  },

  renderUnitTextsTab(body, data) {
    const isZh = I18N.isZh();
    const allTexts = this._buildUnitTextDrills(data);
    if (!allTexts.length) {
      body.innerHTML = `<div class="card"><p style="color:var(--text-muted)">${isZh ? "暂无课文内容" : "Chưa có bài khóa cho bài này."}</p></div>`;
      return;
    }

    if (HSK4State.textsSubTab === "monologue") {
      body.innerHTML = `
        <div class="stack-md">
          <div class="reader-toolbar">
            <button type="button" class="link-quiet" id="btn-back-reader">← ${isZh ? "返回课文阅读" : "Quay lại bài khóa"}</button>
          </div>
          <div id="unit-texts-stage"></div>
        </div>
      `;
      document.getElementById("btn-back-reader")?.addEventListener("click", () => {
        AudioEngine.stop();
        HSK4State.textsSubTab = "dialogues";
        this.renderUnitTextsTab(body, data);
      });
      this.renderMonologueStudio(document.getElementById("unit-texts-stage"), allTexts, data.unit.unit_no);
      return;
    }

    const showPy = HSK4State.textsShowPy;
    const showVi = !isZh && HSK4State.textsShowVi;
    const txObj = data.texts || {};
    const warmup = txObj.warmup || null;
    const collocations = txObj.collocations || [];
    const culture = txObj.culture || null;
    const zhNums = ["一", "二", "三", "四", "五", "六"];
    const sec = HSK4State.activeTextSec || "k0";

    const segButtons = [
      ...(warmup ? [{ key: "warmup", label: isZh ? "热身" : "Khởi động" }] : []),
      ...allTexts.map((_, k) => ({ key: `k${k}`, label: isZh ? `课文${zhNums[k] || k + 1}` : `Bài khóa ${k + 1}` })),
      ...(txObj.tb_lianxi2 || txObj.tb_compare || txObj.tb_extension
        ? [{ key: "exercises", label: isZh ? "课后练习" : "Bài tập (练习)" }]
        : []),
      ...(collocations.length || culture ? [{ key: "culture", label: isZh ? "搭配与文化" : "Từ ghép & Văn hóa" }] : []),
    ];

    const toolbarHtml = `
      <div class="reader-toolbar">
        <div class="reader-seg" role="tablist">
          ${segButtons
            .map((sb) => `<button type="button" class="reader-seg-btn ${sb.key === sec ? "active" : ""}" data-tx-sec="${sb.key}">${Components.esc(sb.label)}</button>`)
            .join("")}
        </div>
        <div class="reader-toggles">
          <button type="button" class="reader-toggle ${showPy ? "on" : ""}" id="btn-tx-py">${isZh ? "拼音" : "Pinyin"}</button>
          ${!isZh ? `<button type="button" class="reader-toggle ${showVi ? "on" : ""}" id="btn-tx-vi">Dịch Việt</button>` : ""}
        </div>
      </div>
    `;

    // ---- Mode A: Warm-up (热身) ----
    if (sec === "warmup" && warmup) {
      const pairs = warmup.pairs || [];
      const orderRight = pairs.map((_, i) => (i * 3 + 2) % Math.max(1, pairs.length));
      // Ensure permutation is bijective for length 4 ([2, 1, 0, 3])
      const perm = pairs.length === 4 ? [2, 0, 3, 1] : pairs.map((_, i) => (i + 1) % pairs.length);
      const savedWm = ProgressStore.get("warmup", String(data.unit.unit_no), null);
      if (savedWm && typeof savedWm === "object") HSK4State.warmupMatched = { ...savedWm };
      const matched = HSK4State.warmupMatched || {};
      const selIdx = HSK4State.warmupSelectedWord;
      const doneCount = Object.keys(matched).length;

      body.innerHTML = `
        <div class="stack-md">
          ${toolbarHtml}
          <article class="textbook-card">
            <div class="reader-sheet-head">
              <div>
                <h3 style="margin:0; font-size:20px">${isZh ? "热身 · 词语与语境配对" : "Khởi động (热身) · Ghép từ mới với tình huống"}</h3>
                <div style="font-size:13px; color:var(--text-muted); margin-top:4px">
                  ${isZh ? `点击左侧生词，再点击右侧对应语境（已完成 ${doneCount}/${pairs.length}）` : `Chạm từ tiếng Trung bên trái rồi chọn ngữ cảnh tương ứng bên phải (${doneCount}/${pairs.length})`}
                </div>
              </div>
              <button type="button" class="btn btn-soft btn-sm" id="btn-warmup-reset">${isZh ? "重新配对" : "Ghép lại"}</button>
            </div>

            <div class="warmup-match-grid">
              <div class="warmup-col">
                ${pairs
                  .map(
                    (p, wi) => `
                    <button type="button" class="warmup-item ${matched[wi] ? "matched" : selIdx === wi ? "selected" : ""}" data-wm-word="${wi}">
                      <div class="row-between">
                        <span style="font-family:var(--font-zh); font-size:20px; font-weight:700">${Components.esc(p.zh)}</span>
                        <span style="font-size:13px; color:var(--sage); font-weight:700">${matched[wi] ? "✓" : "🔊"}</span>
                      </div>
                      ${showPy ? `<div class="py-text" style="font-size:13px; margin-top:2px">${Components.esc(p.py)}</div>` : ""}
                    </button>`
                  )
                  .join("")}
              </div>
              <div class="warmup-col">
                ${perm
                  .map((origIdx) => {
                    const p = pairs[origIdx];
                    const isDone = !!matched[origIdx];
                    return `
                    <button type="button" class="warmup-item ${isDone ? "matched" : ""}" data-wm-ctx="${origIdx}">
                      <div style="font-family:var(--font-zh); font-size:15.5px; font-weight:600; line-height:1.5">${this.makeClickableZh(p.ctx_zh)}</div>
                      ${showVi && p.ctx_vi ? `<div style="font-size:13px; color:var(--text-muted); margin-top:3px">${Components.esc(p.ctx_vi)}</div>` : ""}
                    </button>`;
                  })
                  .join("")}
              </div>
            </div>

            ${
              (warmup.discuss_zh || []).length
                ? `<div class="kewen-qa-block">
                     <div class="kewen-qa-kicker">${isZh ? "热身讨论话题" : "Câu hỏi mở đầu bài học (热身话题)"}</div>
                     ${(warmup.discuss_zh || [])
                       .map(
                         (dq, di) => `
                         <div class="passage-sentence" style="padding:10px 6px">
                           <div class="row-between" style="gap:10px">
                             <div style="flex:1">
                               <div class="zh-sentence" style="font-size:18.5px">${this.makeClickableZh(dq)}</div>
                               ${showVi && (warmup.discuss_vi || [])[di] ? `<div style="font-size:13px; color:var(--text-muted); margin-top:2px">${Components.esc(warmup.discuss_vi[di])}</div>` : ""}
                             </div>
                             <button type="button" class="btn-ghost-audio" data-speak-text="${Components.esc(dq)}">${Icons.speaker}</button>
                           </div>
                         </div>`
                       )
                       .join("")}
                   </div>`
                : ""
            }

            <div class="reader-sheet-foot">
              <span>${isZh ? "完成热身后进入课文一阅读" : "Hoàn thành khởi động để vào Bài khóa 1"}</span>
              <button type="button" class="link-quiet" data-tx-sec="k0">${isZh ? "进入课文一 ›" : "Vào Bài khóa 1 ›"}</button>
            </div>
          </article>
        </div>
      `;

      this._bindReaderCommonEvents(body, data, allTexts);
    AudioEngine.bindRealAudioPlayers(body);
      document.getElementById("btn-warmup-reset")?.addEventListener("click", () => {
        HSK4State.warmupSelectedWord = null;
        HSK4State.warmupMatched = {};
        ProgressStore.del("warmup", String(data.unit.unit_no));
        this.renderUnitTextsTab(body, data);
      });
      body.querySelectorAll("[data-wm-word]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const wi = Number(btn.dataset.wmWord);
          AudioEngine.speak(pairs[wi].zh, 0.92);
          if (HSK4State.warmupMatched[wi]) return;
          HSK4State.warmupSelectedWord = wi;
          this.renderUnitTextsTab(body, data);
        });
      });
      body.querySelectorAll("[data-wm-ctx]").forEach((btn) => {
        btn.addEventListener("click", (e) => {
          if (e.target.closest("[data-lookup-zh]")) return;
          const ci = Number(btn.dataset.wmCtx);
          if (HSK4State.warmupMatched[ci]) return;
          if (HSK4State.warmupSelectedWord === null) {
            toast(isZh ? "请先点击左侧的一个生词" : "Hãy chọn 1 từ mới ở cột bên trái trước nhé!");
            return;
          }
          if (HSK4State.warmupSelectedWord === ci) {
            HSK4State.warmupMatched[ci] = true;
            HSK4State.warmupSelectedWord = null;
            ProgressStore.set("warmup", String(data.unit.unit_no), { ...HSK4State.warmupMatched });
            AudioEngine.chime("ok");
            this.renderUnitTextsTab(body, data);
          } else {
            btn.classList.add("is-wrong");
            AudioEngine.chime("retry");
            setTimeout(() => btn.classList.remove("is-wrong"), 450);
          }
        });
      });
      return;
    }

    // ---- Mode B2: Official Post-Lesson Exercises (练习 2 · 比一比 · 扩展做一做) ----
    if (sec === "exercises" && (txObj.tb_lianxi2 || txObj.tb_compare || txObj.tb_extension)) {
      body.innerHTML = `
        <div class="stack-md">
          ${toolbarHtml}
          <article class="textbook-card">
            <div class="reader-sheet-head" style="padding-bottom:12px">
              <div>
                <h3 style="margin:0; font-size:20px">${isZh ? `第${data.unit.unit_no}课 · 课后练习（练习 2 / 比一比 / 扩展）` : `Bài ${data.unit.unit_no} · Bài tập giáo trình (练习 2 / 比一比 / 扩展)`}</h3>
                <div style="font-size:13px; color:var(--text-muted); margin-top:3px">${isZh ? "100% 源自《HSK标准教程 4上》课本原题" : "100% nguyên văn bài tập trong sách 《HSK标准教程 4上》"}</div>
              </div>
            </div>
            <div id="unit-texts-exercises-mount" class="stack-md"></div>
            <div class="reader-sheet-foot">
              <button type="button" class="link-quiet" data-tx-sec="k${allTexts.length - 1}">${isZh ? `‹ 返回课文${zhNums[allTexts.length - 1] || allTexts.length}` : `‹ Về Bài khóa ${allTexts.length}`}</button>
              ${collocations.length || culture ? `<button type="button" class="link-quiet" data-tx-sec="culture">${isZh ? "搭配与文化 ›" : "Từ ghép & Văn hóa ›"}</button>` : ""}
            </div>
          </article>
        </div>
      `;
      this._bindReaderCommonEvents(body, data, allTexts);
      const exMount = document.getElementById("unit-texts-exercises-mount");
      if (exMount) this.renderOfficialTextbookDrills(exMount, txObj, data.unit.unit_no);
      return;
    }

    // ---- Mode B: Collocations & Chinese Culture (扩展 · 词语搭配 & 文化) ----
    if (sec === "culture" && (collocations.length || culture)) {
      const cSents = (culture && culture.sentences) || [];
      body.innerHTML = `
        <div class="stack-md">
          ${toolbarHtml}

          ${
            collocations.length
              ? `<article class="textbook-card">
                   <div class="reader-sheet-head" style="padding-bottom:12px">
                     <div>
                       <h3 style="margin:0; font-size:19.5px">${isZh ? "扩展 · 词语搭配" : "Mở rộng · Cụm từ ghép cố định (词语搭配)"}</h3>
                       <div style="font-size:13px; color:var(--text-muted); margin-top:3px">${isZh ? "掌握本课高频固定搭配，地道表达不出错" : "Nắm vững các cụm từ đi cặp cố định trong sách giáo khoa"}</div>
                     </div>
                   </div>
                   <div class="colloc-grid">
                     ${collocations
                       .map(
                         (col) => `
                         <div class="colloc-card">
                           <div class="colloc-head">${this.makeClickableZh(col.head)}</div>
                           ${(col.phrases || [])
                             .map(
                               (ph) => `
                               <div class="colloc-row">
                                 <div style="min-width:0; flex:1">
                                   <div style="font-family:var(--font-zh); font-size:17px; font-weight:600">${this.makeClickableZh(ph.zh)}</div>
                                   ${showPy && ph.py ? `<div class="py-text" style="font-size:12.5px">${Components.esc(ph.py)}</div>` : ""}
                                   ${showVi && ph.vi ? `<div style="font-size:12.5px; color:var(--text-muted)">${Components.esc(ph.vi)}</div>` : ""}
                                 </div>
                                 <button type="button" class="btn-ghost-audio" data-speak-text="${Components.esc(ph.zh)}">${Icons.speaker}</button>
                               </div>`
                             )
                             .join("")}
                         </div>`
                       )
                       .join("")}
                   </div>
                 </article>`
              : ""
          }

          ${
            culture
              ? `<article class="textbook-card">
                   <div class="reader-sheet-head">
                     <div style="min-width:0; flex:1">
                       <h3 style="margin:0; font-size:20px; font-family:var(--font-zh)">${Components.esc(culture.title_zh)}</h3>
                       ${!isZh && culture.title_vi ? `<div style="font-size:14.5px; font-weight:600; color:var(--text-muted); margin-top:2px">${Components.esc(culture.title_vi)}</div>` : ""}
                     </div>
                     <button type="button" class="btn btn-secondary btn-sm" id="btn-culture-play">▶ ${isZh ? "朗读文化短文" : "Nghe bài văn hóa"}</button>
                   </div>
                   <div>
                     ${cSents
                       .map(
                         (s, si) => `
                         <div class="passage-sentence" data-cult-line="${si}">
                           <div class="row-between" style="align-items:flex-start; gap:10px">
                             <div style="flex:1; min-width:0">
                               <div class="zh-sentence" style="font-size:20.5px; line-height:1.75">${this.makeClickableZh(s.zh)}</div>
                               ${showPy && s.py ? `<div class="py-text" style="font-size:13.5px; margin-top:3px">${Components.esc(s.py)}</div>` : ""}
                               ${showVi && s.vi ? `<div style="font-size:13.5px; color:var(--text-muted); margin-top:3px; line-height:1.5">${Components.esc(s.vi)}</div>` : ""}
                             </div>
                             <button type="button" class="btn-ghost-audio" data-speak-text="${Components.esc(s.zh)}">${Icons.speaker}</button>
                           </div>
                         </div>`
                       )
                       .join("")}
                   </div>
                   <div class="reader-sheet-foot">
                     <span>${isZh ? "点击任意汉字即可查词翻译" : "Chạm chữ Hán bất kỳ để tra nghĩa"}</span>
                     <button type="button" class="link-quiet" data-tx-sec="k${allTexts.length - 1}">${isZh ? `‹ 返回课文${zhNums[allTexts.length - 1] || allTexts.length}` : `‹ Về Bài khóa ${allTexts.length}`}</button>
                   </div>
                 </article>`
              : ""
          }
        </div>
      `;

      this._bindReaderCommonEvents(body, data, allTexts);
    AudioEngine.bindRealAudioPlayers(body);
      document.getElementById("btn-culture-play")?.addEventListener("click", () => {
        body.querySelectorAll("[data-cult-line].active-read").forEach((el) => el.classList.remove("active-read"));
        AudioEngine.speakChunks(
          cSents.map((x) => ({ text: x.zh })),
          0.9,
          (activeIdx) => body.querySelectorAll("[data-cult-line]").forEach((el, k) => el.classList.toggle("active-read", k === activeIdx)),
          () => body.querySelectorAll("[data-cult-line]").forEach((el) => el.classList.remove("active-read"))
        );
      });
      return;
    }

    // ---- Mode C: Official 5 课文 (课文一 .. 课文五) + Comprehension Questions ----
    const parsedK = sec.startsWith("k") ? Number(sec.slice(1)) : HSK4State.activeTextIdx || 0;
    const idx = ((Number.isFinite(parsedK) ? parsedK : 0) % allTexts.length + allTexts.length) % allTexts.length;
    HSK4State.activeTextIdx = idx;
    HSK4State.activeTextSec = `k${idx}`;
    const cur = allTexts[idx];
    const isDialogue = cur.kind === "dialogue";

    const metaParts = [];
    if (isDialogue) {
      const ctx = isZh ? cur.setting_zh : cur.setting_vi;
      if (ctx) metaParts.push(ctx);
    } else if ((cur.keywords || []).length) {
      metaParts.push(`${isZh ? "关键词" : "Từ khóa"}: ${(cur.keywords || []).map((k) => I18N.stripParenVi(k)).join(", ")}`);
    }
    if ((cur.grammar_tags || []).length) {
      metaParts.push(`${isZh ? "重点" : "Trọng tâm"}: ${(cur.grammar_tags || []).join(", ")}`);
    }

    const turns = cur.turns || [];
    const sents = cur.sentences || [];
    const questions = cur.questions || [];
    const bodyLinesHtml = isDialogue
      ? `<div class="dialogue-list">
           ${turns
             .map((t, ti) => {
               const spk = isZh ? (t.speaker_zh || t.speaker) : (t.speaker || t.speaker_zh);
               return `
                 <div class="dialogue-turn" data-tx-line="${ti}">
                   <span class="speaker-badge">${Components.esc(spk)}</span>
                   <div style="flex:1; min-width:0">
                     <div class="zh-sentence" style="font-size:21px; line-height:1.7">${this.makeClickableZh(t.zh)}</div>
                     ${showPy && t.py ? `<div class="py-text" style="font-size:13.5px; margin-top:3px">${Components.esc(t.py)}</div>` : ""}
                     ${showVi && t.vi ? `<div style="font-size:13.5px; color:var(--text-muted); margin-top:3px; line-height:1.5">${Components.esc(t.vi)}</div>` : ""}
                   </div>
                   <button type="button" class="btn-ghost-audio" data-speak-text="${Components.esc(t.zh)}" title="${Components.esc(I18N.t("listen_btn"))}">${Icons.speaker}</button>
                 </div>`;
             })
             .join("")}
         </div>`
      : `<div>
           ${sents
             .map(
               (s, si) => `
               <div class="passage-sentence" data-tx-line="${si}">
                 <div class="row-between" style="align-items:flex-start; gap:10px">
                   <div style="flex:1; min-width:0">
                     <div class="zh-sentence" style="font-size:21px; line-height:1.75">${this.makeClickableZh(s.zh)}</div>
                     ${showPy && s.py ? `<div class="py-text" style="font-size:13.5px; margin-top:3px">${Components.esc(s.py)}</div>` : ""}
                     ${showVi && s.vi ? `<div style="font-size:13.5px; color:var(--text-muted); margin-top:3px; line-height:1.5">${Components.esc(s.vi)}</div>` : ""}
                   </div>
                   <button type="button" class="btn-ghost-audio" data-speak-text="${Components.esc(s.zh)}" title="${Components.esc(I18N.t("listen_btn"))}">${Icons.speaker}</button>
                 </div>
               </div>`
             )
             .join("")}
           ${
             (isZh ? cur.summary_zh : cur.summary_vi)
               ? `<div style="margin-top:14px; padding:12px 14px; border-radius:10px; background:var(--bg-canvas); font-size:13.5px; color:var(--text-muted); line-height:1.5">
                    <strong style="color:var(--text-main)">${isZh ? "段落大意：" : "Ý chính:"}</strong> ${Components.esc(isZh ? cur.summary_zh : cur.summary_vi)}
                  </div>`
               : ""
           }
         </div>`;

    const qaHtml = questions.length
      ? `<div class="kewen-qa-block">
           <div class="kewen-qa-kicker">${isZh ? "根据课文内容回答问题" : "Câu hỏi theo bài khóa (根据课文内容回答问题)"}</div>
           ${questions
             .map((q, qi) => {
               const opts = q.options_zh || [];
               return `
               <div class="stack-sm" data-kqa-box="${qi}" data-kqa-ans="${q.answer_idx}">
                 <div class="row-between" style="gap:8px">
                   <div>
                     <div style="font-family:var(--font-zh); font-size:16.5px; font-weight:700">${this.makeClickableZh(q.q_zh)}</div>
                     ${!isZh && q.q_vi ? `<div style="font-size:13px; color:var(--text-muted)">${Components.esc(q.q_vi)}</div>` : ""}
                   </div>
                   <button type="button" class="btn-ghost-audio" data-speak-text="${Components.esc(q.q_zh)}">${Icons.speaker}</button>
                 </div>
                 <div class="kewen-qa-opts">
                   ${opts
                     .map((opt, oi) => `<button type="button" class="kewen-qa-opt" data-kqa-opt="${oi}" style="font-family:var(--font-zh)">${String.fromCharCode(65 + oi)}. ${Components.esc(opt)}</button>`)
                     .join("")}
                 </div>
                 <div class="kqa-msg" style="font-size:13px; font-weight:600; display:none"></div>
               </div>`;
             })
             .join("")}
         </div>`
      : "";

    body.innerHTML = `
      <div class="stack-md">
        ${toolbarHtml}

        <article class="textbook-card">
          <div class="reader-sheet-head">
            <div style="min-width:0; flex:1">
              <h3 style="margin:0; font-size:20px; line-height:1.35">
                <span style="font-family:var(--font-zh)">${Components.esc(cur.title_zh)}</span>
              </h3>
              ${!isZh && cur.title_vi ? `<div style="font-size:14.5px; font-weight:600; color:var(--text-muted); margin-top:2px">${Components.esc(cur.title_vi)}</div>` : ""}
              ${metaParts.length ? `<div style="font-size:13px; color:var(--text-soft); margin-top:5px">${Components.esc(metaParts.join(" · "))}</div>` : ""}
            </div>
            <div class="row" style="gap:8px; flex-shrink:0">
              <button type="button" class="btn btn-primary btn-sm" id="btn-tx-practice">🎙️ ${isZh ? "跟读练习" : "Luyện đọc"}</button>
            </div>
          </div>

          ${
            cur.audio_url
              ? AudioEngine.renderRealAudioPlayer(cur.audio_url, {
                  id: `kewen-audio-${data.unit.unit_no}-${idx}`,
                  badge: isZh ? `课本原版真人录音 · 课文${zhNums[idx] || idx + 1}` : `Bản thu gốc Sách giáo khoa · Bài khóa ${idx + 1} (Không dùng AI)`,
                })
              : ""
          }

          ${bodyLinesHtml}
          ${qaHtml}

          <div class="reader-sheet-foot">
            <span>${isZh ? "点击任意汉字查词或加入复习卡 · 划选词句可整段翻译" : "Chạm chữ Hán để tra & thêm vào Ôn tập (Card) · Bôi đen từ/cụm từ để dịch"}</span>
            <div class="row" style="gap:4px">
              <button type="button" class="link-quiet" id="btn-tx-prev">${Components.esc(I18N.t("prev_btn"))}</button>
              <button type="button" class="link-quiet" id="btn-tx-next">${Components.esc(I18N.t("next_btn"))}</button>
            </div>
          </div>
        </article>
      </div>
    `;

    this._bindReaderCommonEvents(body, data, allTexts);
    AudioEngine.bindRealAudioPlayers(body);

    body.querySelectorAll("[data-kqa-box]").forEach((box) => {
      const qi = Number(box.dataset.kqaBox);
      const ansIdx = Number(box.dataset.kqaAns);
      const qObj = questions[qi] || {};
      const msg = box.querySelector(".kqa-msg");
      const kqaKey = `${data.unit.unit_no}-${idx}-${qi}`;

      const paintKqa = (picked, silent = false) => {
        box.querySelectorAll("[data-kqa-opt]").forEach((b) => {
          b.classList.remove("is-right", "is-wrong");
          const bi = Number(b.dataset.kqaOpt);
          if (bi === ansIdx) b.classList.add("is-right");
          else if (bi === picked && picked !== ansIdx) b.classList.add("is-wrong");
        });
        const ok = picked === ansIdx;
        if (!silent) AudioEngine.chime(ok ? "ok" : "retry");
        if (msg) {
          msg.style.display = "block";
          msg.className = `kqa-msg exp-detail-box ${ok ? "is-ok" : "is-bad"}`;
          const ansZh = (qObj.options_zh || [])[ansIdx] || "";
          const pickedZh = (qObj.options_zh || [])[picked] || "";
          const ansVi = !isZh && (qObj.options_vi || [])[ansIdx] ? ` — ${qObj.options_vi[ansIdx]}` : "";
          const pickedVi = !isZh && (qObj.options_vi || [])[picked] ? ` (${qObj.options_vi[picked]})` : "";
          const letter = String.fromCharCode(65 + ansIdx);
          const pLetter = String.fromCharCode(65 + picked);
          const renderBox = (expData) => {
            const info = (expData && expData.kewen_qa && expData.kewen_qa[kqaKey]) || null;
            const clueZh = info && info.clue_zh ? info.clue_zh : "";
            const clueVi = !isZh && info && info.clue_vi ? info.clue_vi : "";
            msg.innerHTML = ok
              ? `<div><strong>${isZh ? `✓ 回答正确：${letter}. ${Components.esc(ansZh)}` : `✓ Chính xác: ${letter}. ${Components.esc(ansZh)}${Components.esc(ansVi)}`}</strong></div>
                 ${clueZh ? `<div class="exp-sub">${isZh ? `原文依据：“${Components.esc(clueZh)}”` : `<strong>Dẫn chứng bài khóa:</strong> “${Components.esc(clueZh)}”${clueVi ? ` <em>(${Components.esc(clueVi)})</em>` : ""}`}</div>` : ""}`
              : `<div><strong>${isZh ? `✕ 你选了 ${pLetter}. ${Components.esc(pickedZh)} — 与课文内容不符。` : `✕ Bạn chọn ${pLetter}. ${Components.esc(pickedZh)}${Components.esc(pickedVi)} — không khớp với nội dung bài khóa.`}</strong></div>
                 <div class="exp-sub">${isZh ? `<strong>✓ 正确答案：</strong>${letter}. ${Components.esc(ansZh)}` : `<strong>✓ Đáp án đúng:</strong> ${letter}. ${Components.esc(ansZh)}${Components.esc(ansVi)}`}</div>
                 ${clueZh ? `<div class="exp-sub">${isZh ? `原文依据：“${Components.esc(clueZh)}”` : `<strong>Dẫn chứng gốc:</strong> “${Components.esc(clueZh)}”${clueVi ? ` <em>(${Components.esc(clueVi)})</em>` : ""}`}</div>` : ""}`;
          };
          renderBox(this._expCache);
          if (!this._expCache) this.loadExplanations().then((ex) => { if (ex && msg.isConnected) renderBox(ex); });
        }
      };

      const savedPick = ProgressStore.get("kewen_qa", kqaKey, null);
      if (savedPick !== null && savedPick !== undefined) paintKqa(Number(savedPick), true);

      box.querySelectorAll("[data-kqa-opt]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const picked = Number(btn.dataset.kqaOpt);
          ProgressStore.set("kewen_qa", kqaKey, picked);
          paintKqa(picked, false);
        });
      });
    });

    document.getElementById("btn-tx-playall")?.addEventListener("click", () => {
      if (cur.audio_url) {
        AudioEngine.playRealTrack(cur.audio_url, AudioEngine.rate);
        return;
      }
      const list = isDialogue ? turns : sents;
      body.querySelectorAll("[data-tx-line].active-read").forEach((el) => el.classList.remove("active-read"));
      AudioEngine.speakChunks(
        list.map((x) => ({ text: x.zh })),
        0.9,
        (activeIdx) => {
          body.querySelectorAll("[data-tx-line]").forEach((el, k) => el.classList.toggle("active-read", k === activeIdx));
        },
        () => body.querySelectorAll("[data-tx-line]").forEach((el) => el.classList.remove("active-read"))
      );
    });

    document.getElementById("btn-tx-practice")?.addEventListener("click", () => {
      AudioEngine.stop();
      HSK4State.monologueTextId = cur.id || null;
      HSK4State.roleplayRole = null;
      HSK4State.textsSubTab = "monologue";
      this.renderUnitTextsTab(body, data);
    });

    document.getElementById("btn-tx-prev")?.addEventListener("click", () => {
      AudioEngine.stop();
      if (idx === 0 && warmup) HSK4State.activeTextSec = "warmup";
      else {
        HSK4State.activeTextIdx = (idx - 1 + allTexts.length) % allTexts.length;
        HSK4State.activeTextSec = `k${HSK4State.activeTextIdx}`;
      }
      this.renderUnitTextsTab(body, data);
    });
    document.getElementById("btn-tx-next")?.addEventListener("click", () => {
      AudioEngine.stop();
      if (idx === allTexts.length - 1 && (txObj.tb_lianxi2 || txObj.tb_compare || txObj.tb_extension)) {
        HSK4State.activeTextSec = "exercises";
      } else if (idx === allTexts.length - 1 && (collocations.length || culture)) {
        HSK4State.activeTextSec = "culture";
      } else {
        HSK4State.activeTextIdx = (idx + 1) % allTexts.length;
        HSK4State.activeTextSec = `k${HSK4State.activeTextIdx}`;
      }
      this.renderUnitTextsTab(body, data);
    });
  },

  _bindReaderCommonEvents(body, data, allTexts) {
    body.querySelectorAll("[data-tx-sec]").forEach((b) => {
      b.addEventListener("click", () => {
        AudioEngine.stop();
        const s = b.dataset.txSec;
        HSK4State.activeTextSec = s;
        if (s.startsWith("k")) HSK4State.activeTextIdx = Number(s.slice(1)) || 0;
        this.renderUnitTextsTab(body, data);
      });
    });
    document.getElementById("btn-tx-py")?.addEventListener("click", () => {
      HSK4State.textsShowPy = !HSK4State.textsShowPy;
      this.renderUnitTextsTab(body, data);
    });
    document.getElementById("btn-tx-vi")?.addEventListener("click", () => {
      HSK4State.textsShowVi = !HSK4State.textsShowVi;
      this.renderUnitTextsTab(body, data);
    });
    body.querySelectorAll("[data-lookup-zh]").forEach((el) => {
      el.addEventListener("click", (e) => {
        e.stopPropagation();
        Components.openDictPopover(el.dataset.lookupZh, el);
      });
    });
  },

  renderMonologueStudio(stage, drills, unitNo = 0) {
    const isZh = I18N.isZh();
    if (!drills || !drills.length) {
      stage.innerHTML = `<div class="card center"><p style="color:var(--text-muted)">${isZh ? "暂无课文朗读材料" : "Chưa có bài hội thoại / đoạn văn cho lựa chọn này."}</p></div>`;
      return;
    }

    if (HSK4State.monologueTextId) {
      const found = drills.findIndex((d) => d.id === HSK4State.monologueTextId);
      if (found >= 0) HSK4State.drillIdx = found;
      HSK4State.monologueTextId = null;
    }

    let speechRes = null;
    let recSecs = 0;
    let recTimer = null;

    const draw = () => {
      const curIdx = HSK4State.drillIdx % drills.length;
      const cur = drills[curIdx];
      const isDialogue = cur.kind === "dialogue" || Array.isArray(cur.turns);
      const turns = cur.turns || [];
      const sents = cur.sentences || [];
      const speakers = isDialogue
        ? [...new Set(turns.map((t) => (isZh ? t.speaker_zh || t.speaker : t.speaker || t.speaker_zh)).filter(Boolean))]
        : [];
      const activeRole = isDialogue && HSK4State.roleplayRole && speakers.includes(HSK4State.roleplayRole) ? HSK4State.roleplayRole : null;
      const showPy = HSK4State.textsShowPy;
      const showVi = !isZh && HSK4State.textsShowVi;

      const activeChunks = isDialogue
        ? turns.filter((t) => !activeRole || (isZh ? t.speaker_zh || t.speaker : t.speaker || t.speaker_zh) === activeRole).map((t) => ({ text: t.zh, py: t.py || "" }))
        : sents.map((s) => ({ text: s.zh, py: s.py || "" }));

      const targetZh = activeChunks.map((c) => c.text).join("");
      const targetPy = activeChunks.map((c) => c.py).join(" ");
      const uBadge = cur.unit_no || unitNo || 1;

      const charChipsHtml = speechRes && (speechRes.char_scores || []).length
        ? `<div class="stack-sm">
             <div style="font-size:12px; color:var(--text-muted)">${isZh ? "点击任意汉字听发音（绿=清晰 · 黄=接近 · 红=漏读）：" : "Chạm chữ để nghe lại (Xanh = rõ · Vàng = tạm ổn · Đỏ = thiếu/lướt):"}</div>
             <div class="row">${speechRes.char_scores.slice(0, 28).map((c) => `<button type="button" class="char-score-chip ${c.status}" data-speak-text="${Components.esc(c.char)}" title="${Components.esc(c.pinyin || "")}"><span style="font-family:var(--font-zh); font-size:18px">${Components.esc(c.char)}</span><span style="font-size:10px">${c.score}</span></button>`).join("")}</div>
           </div>`
        : "";

      stage.innerHTML = `
        <article class="speak-studio" data-unit-no="${Number(cur.unit_no || 0)}">
          <!-- Row 1: Compact dropdown picker + prev/next + Pinyin/Dịch toggles -->
          <div class="speak-topbar">
            <div class="speak-select-wrap">
              <button type="button" class="speak-nav-btn" id="btn-mono-prev" title="${Components.esc(I18N.t("prev_btn"))}">‹</button>
              <select class="speak-select" id="sel-mono-drill" aria-label="${isZh ? "选择课文" : "Chọn bài khóa"}">
                ${drills
                  .map((dr, idx) => {
                    const bNo = dr.unit_no || unitNo || 1;
                    const prefix = isZh ? `第${bNo}课` : `B${bNo}`;
                    const label = isZh ? `${prefix} · ${dr.title_zh}` : `${prefix} · ${dr.title_zh}${dr.title_vi ? " — " + dr.title_vi : ""}`;
                    return `<option value="${idx}" ${idx === curIdx ? "selected" : ""}>${Components.esc(label)}</option>`;
                  })
                  .join("")}
              </select>
              <button type="button" class="speak-nav-btn" id="btn-mono-next" title="${Components.esc(I18N.t("next_btn"))}">›</button>
            </div>
            <div class="reader-toggles">
              <button type="button" class="reader-toggle ${showPy ? "on" : ""}" id="btn-mono-py">${isZh ? "拼音" : "Pinyin"}</button>
              ${!isZh ? `<button type="button" class="reader-toggle ${showVi ? "on" : ""}" id="btn-mono-vi">Dịch Việt</button>` : ""}
            </div>
          </div>

          <!-- Row 2: Clean title + compact single-line Role Segmented Control -->
          <div class="speak-head-row">
            <div style="min-width:0; flex:1">
              <h3 style="margin:0; font-size:19.5px; line-height:1.35">
                <span style="font-family:var(--font-zh)">${Components.esc(cur.title_zh)}</span>
              </h3>
              ${!isZh && cur.title_vi ? `<div style="font-size:13.5px; color:var(--text-muted); margin-top:2px">${Components.esc(cur.title_vi)}</div>` : ""}
            </div>
            ${
              isDialogue && speakers.length >= 2
                ? `<div class="reader-seg" role="group">
                     <button type="button" class="reader-seg-btn ${!activeRole ? "active" : ""}" data-role-pick="">${isZh ? "全读" : "Cả bài"}</button>
                     ${speakers.map((sp) => `<button type="button" class="reader-seg-btn ${activeRole === sp ? "active" : ""}" data-role-pick="${Components.esc(sp)}">${Components.esc(sp)}</button>`).join("")}
                   </div>`
                : ""
            }
          </div>

          <!-- Row 3: ONE unified official studio MP3 player -->
          ${
            cur.audio_url
              ? AudioEngine.renderRealAudioPlayer(cur.audio_url, {
                  id: `mono-audio-${uBadge}-${curIdx}`,
                  badge: isZh ? "课本原版真人录音" : "Audio gốc Sách giáo khoa",
                })
              : ""
          }

          <!-- Row 4: Calm editorial hairline transcript -->
          <div class="speak-transcript">
            ${
              isDialogue
                ? turns
                    .map((t, ti) => {
                      const spk = isZh ? (t.speaker_zh || t.speaker) : (t.speaker || t.speaker_zh);
                      const isMine = activeRole && spk === activeRole;
                      const isDim = activeRole && spk !== activeRole;
                      return `
                        <div class="speak-line ${isMine ? "is-role-mine" : ""} ${isDim ? "is-dimmed" : ""}" data-mono-chunk="${ti}">
                          <span class="speaker-badge">${Components.esc(spk)}</span>
                          <div style="flex:1; min-width:0">
                            <div class="zh-sentence" style="font-size:20px; line-height:1.6">${this.makeClickableZh(t.zh)}</div>
                            ${showPy && t.py ? `<div class="py-text" style="font-size:13px; margin-top:2px">${Components.esc(t.py)}</div>` : ""}
                            ${showVi && t.vi ? `<div style="font-size:13px; color:var(--text-muted); margin-top:2px">${Components.esc(t.vi)}</div>` : ""}
                          </div>
                        </div>`;
                    })
                    .join("")
                : sents
                    .map(
                      (s, si) => `
                        <div class="speak-line" data-mono-chunk="${si}">
                          <div style="flex:1; min-width:0">
                            <div class="zh-sentence" style="font-size:20px; line-height:1.7">${this.makeClickableZh(s.zh)}</div>
                            ${showPy && s.py ? `<div class="py-text" style="font-size:13px; margin-top:2px">${Components.esc(s.py)}</div>` : ""}
                            ${showVi && s.vi ? `<div style="font-size:13px; color:var(--text-muted); margin-top:2px">${Components.esc(s.vi)}</div>` : ""}
                          </div>
                        </div>`
                    )
                    .join("")
            }
          </div>

          <!-- Row 5: Centered ELSA-style Record Dock -->
          <div class="speak-dock">
            <div class="speak-dock-hint">
              ${
                SpeechRecorder.isRecording
                  ? `🔴 ${isZh ? `录音中 (${recSecs}s / 45s) — 点击停止评分` : `Đang thu âm (${recSecs}s / 45s) — bấm nút đỏ để dừng & chấm`}`
                  : activeRole
                    ? (isZh ? `点击麦克风，朗读标绿的「${activeRole}」台词` : `Bấm Micro và đọc phần tô xanh của ${activeRole}`)
                    : (isZh ? "听完原声后，点击麦克风跟读整篇课文" : "Nghe audio mẫu xong, bấm Micro để đọc theo bài")
              }
            </div>
            <button type="button" class="mic-btn ${SpeechRecorder.isRecording ? "recording" : ""}" id="btn-mono-mic" aria-label="Ghi âm đọc bài">${SpeechRecorder.isRecording ? Icons.stop : Icons.mic}</button>
            <div class="speak-vu-slim"><div class="vu-fill" id="vu-fill"></div></div>
          </div>

          ${
            speechRes
              ? this.renderRubricCard(speechRes, {
                  headerActionsHtml: `<button type="button" class="btn btn-sm btn-secondary" id="btn-mono-play-mine">▶ ${isZh ? "听我的录音" : "Nghe lại giọng bạn"}</button>`,
                  extraHtml: charChipsHtml,
                })
              : ""
          }

          <details class="clean-details" style="width:100%; text-align:left">
            <summary>${isZh ? "查看语调曲线与评分说明" : "Xem biểu đồ ngữ điệu & tiêu chí chấm điểm"}</summary>
            <div class="stack-sm" style="margin-top:10px">
              <canvas id="pitch-canvas" class="pitch-canvas" width="540" height="96"></canvas>
              <div style="font-size:12.5px; color:var(--text-muted); line-height:1.5">
                ${
                  isZh
                    ? "四大维度：正音准确度 (30%) · 朗读完整度 (25%) · 停顿与语调 (25%) · 流畅与节奏 (20%)。自动宽容常见同音字。"
                    : "4 tiêu chí: Phát âm chính xác (30%) · Độ đầy đủ (25%) · Ngắt nghỉ & ngữ điệu (25%) · Nhịp trôi chảy (20%). Tự khoan dung chữ đồng âm (的/得, 在/再)."
                }
              </div>
            </div>
          </details>
        </article>
      `;

      Components.drawPitchComparison(document.getElementById("pitch-canvas"), SpeechRecorder.pitchPoints, [1, 2, 3, 4, 2, 3]);
      AudioEngine.bindRealAudioPlayers(stage);
      stage.querySelectorAll("[data-lookup-zh]").forEach((el) => el.addEventListener("click", (e) => { e.stopPropagation(); Components.openDictPopover(el.dataset.lookupZh, el); }));

      document.getElementById("sel-mono-drill")?.addEventListener("change", (e) => {
        AudioEngine.stop();
        HSK4State.drillIdx = Number(e.target.value) || 0;
        HSK4State.roleplayRole = null;
        speechRes = null;
        SpeechRecorder.pitchPoints = [];
        draw();
      });

      document.getElementById("btn-mono-py")?.addEventListener("click", () => {
        HSK4State.textsShowPy = !HSK4State.textsShowPy;
        draw();
      });
      document.getElementById("btn-mono-vi")?.addEventListener("click", () => {
        HSK4State.textsShowVi = !HSK4State.textsShowVi;
        draw();
      });

      stage.querySelectorAll("[data-role-pick]").forEach((b) => {
        b.addEventListener("click", () => {
          AudioEngine.stop();
          HSK4State.roleplayRole = b.dataset.rolePick || null;
          speechRes = null;
          draw();
        });
      });

      document.getElementById("btn-mono-play-mine")?.addEventListener("click", () => {
        if (!SpeechRecorder.playUserAudio()) toast(isZh ? "暂无录音。" : "Chưa có bản ghi âm.");
      });

      const onDone = async (rec) => {
        if (recTimer) { clearInterval(recTimer); recTimer = null; }
        recSecs = 0;
        try {
          speechRes = await API.scoreSpeech({
            target_hanzi: targetZh,
            target_pinyin: targetPy,
            recognized_text: rec.recognizedText,
            pitch_score: rec.pitchScore,
            duration_ms: rec.durationMs,
            mode: "monologue",
            keywords,
          });
          AudioEngine.chime(speechRes.passed ? "ok" : "retry");
          CatStickers.pop(speechRes.total_score);
          if (typeof SecretHints !== "undefined" && SecretHints.trackSkill) SecretHints.trackSkill("speaking");
          API.logSkillAttempt({ skill: "speaking", score: speechRes.total_score, is_correct: speechRes.passed }).catch(() => {});
        } catch (err) {
          toast(err.message);
        }
        draw();
      };

      document.getElementById("btn-mono-mic")?.addEventListener("click", async () => {
        if (SpeechRecorder.isRecording) {
          SpeechRecorder.stop(onDone);
          return;
        }
        try {
          recSecs = 0;
          await SpeechRecorder.start({
            maxDurationMs: 45000,
            silenceMs: 2600,
            onVolume: (pct) => { const el = document.getElementById("vu-fill"); if (el) el.style.width = `${pct}%`; },
            onPitchUpdate: (pts) => Components.drawPitchComparison(document.getElementById("pitch-canvas"), pts, [1, 2, 3, 4, 2, 3]),
            onStop: onDone,
          });
          recTimer = setInterval(() => { recSecs++; }, 1000);
          draw();
        } catch (_) {
          toast(isZh ? "请先允许浏览器使用麦克风！" : "Chưa cấp quyền micro!");
        }
      });

      document.getElementById("btn-mono-prev")?.addEventListener("click", () => {
        AudioEngine.stop();
        HSK4State.drillIdx = (HSK4State.drillIdx - 1 + drills.length) % drills.length;
        HSK4State.roleplayRole = null;
        speechRes = null;
        SpeechRecorder.pitchPoints = [];
        draw();
      });
      document.getElementById("btn-mono-next")?.addEventListener("click", () => {
        AudioEngine.stop();
        HSK4State.drillIdx = (HSK4State.drillIdx + 1) % drills.length;
        HSK4State.roleplayRole = null;
        speechRes = null;
        SpeechRecorder.pitchPoints = [];
        draw();
      });
    };

    draw();
  },

  renderWorkbookListeningStudio(stage, tracks, unitNo = 0) {
    const isZh = I18N.isZh();
    if (!tracks || !tracks.length) {
      stage.innerHTML = `<div class="card center"><p style="color:var(--text-muted)">${isZh ? "暂无练习册原版录音" : "Chưa có bản thu âm Sách bài tập cho bài này."}</p></div>`;
      return;
    }
    const letters = ["A", "B", "C", "D"];
    stage.innerHTML = `
      <div class="stack-md">
        <div class="align-note-bar">
          ${
            isZh
              ? "🎧 严格遵循《HSK标准教程4上》练习册原版听力录音与原题。点击下方任一部分标题即可展开录音与题目。"
              : "🎧 Bám sát <strong>《HSK标准教程 4上 练习册》</strong> — bấm vào tên từng bài bên dưới để mở <strong>MP3 gốc người thật + câu hỏi tương tác</strong>."
          }
        </div>
        ${tracks
          .map((tr, idx) => {
            const qs = tr.questions || [];
            const trKey = `wbq-${tr.unit_no || unitNo}-${tr.part}`;
            const countBadge = qs.length
              ? `<span class="wb-acc-badge is-ready">${isZh ? `${qs.length}道原题` : `${qs.length} câu gốc`}</span>`
              : `<span class="wb-acc-badge">${isZh ? "仅原声MP3" : "MP3 gốc"}</span>`;
            const quizHtml = qs.length
              ? `
                <div class="wb-quiz" data-wb-quiz="${trKey}" data-wb-legacy-idx="${idx}">
                  <div class="wb-quiz-head">
                    <span class="wb-quiz-title">${isZh ? `练习册原题（${qs.length}题）` : `Câu hỏi gốc Sách bài tập (${qs.length} câu)`}</span>
                    <div class="row-gap" style="gap:8px; flex-wrap:wrap">
                      <span class="wb-quiz-score" id="${trKey}-score">0/${qs.length}</span>
                      <button type="button" class="btn-ghost-sm" data-wb-reveal="${trKey}">${isZh ? "显示答案" : "Xem đáp án"}</button>
                      <button type="button" class="btn-ghost-sm" data-wb-reset="${trKey}">${isZh ? "重做" : "Làm lại"}</button>
                    </div>
                  </div>
                  <div class="wb-quiz-list">
                    ${qs
                      .map((q, qi) => {
                        if (q.type === "tf") {
                          return `
                            <div class="wb-q-item" data-qi="${qi}" data-type="tf" data-ans="${q.answer ? "1" : "0"}">
                              <div class="wb-q-top">
                                <span class="wb-q-num">${q.num}.</span>
                                <span class="wb-q-stmt">☆ ${Components.esc(q.statement)}</span>
                                <div class="wb-tf-btns">
                                  <button type="button" class="wb-opt-btn" data-val="1">√</button>
                                  <button type="button" class="wb-opt-btn" data-val="0">×</button>
                                </div>
                              </div>
                              <div class="wb-q-meta" hidden>
                                <div class="wb-q-exp">${Components.esc(isZh ? q.explain_zh || "" : q.explain_vi || "")}</div>
                                ${
                                  q.transcript
                                    ? `<details class="wb-q-tr"><summary>${isZh ? "听力原文" : "Lời thoại gốc (transcript)"}</summary><p>${Components.esc(q.transcript)}</p></details>`
                                    : ""
                                }
                              </div>
                            </div>`;
                        }
                        if (q.type === "qa") {
                          return `
                            <div class="wb-q-item" data-qi="${qi}" data-type="qa">
                              <div class="wb-q-top">
                                <span class="wb-q-num">${q.num}.</span>
                                <span class="wb-q-stmt">${Components.esc(isZh ? `问：${q.question}` : `Câu hỏi: ${q.question}`)}</span>
                                <button type="button" class="wb-opt-btn wb-qa-toggle">${isZh ? "看答案与原文" : "Xem đáp án"}</button>
                              </div>
                              <div class="wb-q-meta" hidden>
                                <div class="wb-q-exp" style="color:#1E6B3D; font-weight:600">${isZh ? `参考答案：${Components.esc(q.answer_zh || "")}` : `Đáp án: ${Components.esc(q.answer_vi || q.answer_zh || "")}`}</div>
                                ${
                                  q.transcript
                                    ? `<details class="wb-q-tr" open><summary>${isZh ? "听力原文" : "Lời thoại gốc (transcript)"}</summary><p style="white-space:pre-line">${Components.esc(q.transcript)}</p></details>`
                                    : ""
                                }
                              </div>
                            </div>`;
                        }
                        return `
                          <div class="wb-q-item" data-qi="${qi}" data-type="mcq" data-ans="${q.answer}">
                            <div class="wb-q-top" style="align-items:flex-start; flex-direction:column; gap:8px">
                              <div class="row-gap" style="gap:8px; width:100%">
                                <span class="wb-q-num">${q.num}.</span>
                                ${q.question ? `<span class="wb-q-stmt">${Components.esc(isZh ? `问：${q.question}` : `Câu hỏi: ${q.question}`)}</span>` : ""}
                              </div>
                              <div class="wb-mcq-grid" style="width:100%">
                                ${(q.options || [])
                                  .map(
                                    (opt, oi) =>
                                      `<button type="button" class="wb-opt-btn wb-mcq-btn" data-val="${oi}"><strong>${letters[oi]}.</strong> ${Components.esc(opt)}</button>`
                                  )
                                  .join("")}
                              </div>
                            </div>
                            ${
                              q.explain_vi || q.explain_zh || q.transcript
                                ? `<div class="wb-q-meta" hidden>
                                     ${q.explain_vi || q.explain_zh ? `<div class="wb-q-exp">${Components.esc(isZh ? q.explain_zh || "" : q.explain_vi || "")}</div>` : ""}
                                     ${q.transcript ? `<details class="wb-q-tr"><summary>${isZh ? "听力原文" : "Lời thoại gốc (transcript)"}</summary><p style="white-space:pre-line">${Components.esc(q.transcript)}</p></details>` : ""}
                                   </div>`
                                : ""
                            }
                          </div>`;
                      })
                      .join("")}
                  </div>
                </div>`
              : `<div class="wb-quiz-empty">${isZh ? "本部分请对照纸质练习册音频作答（暂未录入原版选择题选项）。" : "Phần này nghe trực tiếp trên MP3 gốc và đối chiếu Sách bài tập giấy (chưa nhập đủ lựa chọn A/B/C/D gốc, không tự bịa câu hỏi)."}</div>`;

            return `
            <details class="wb-acc" data-unit-no="${Number(tr.unit_no || unitNo || 0)}" ${idx === 0 ? "open" : ""}>
              <summary class="wb-acc-sum">
                <div class="wb-acc-left">
                  <div class="wb-acc-kicker">${isZh ? `第${tr.unit_no || unitNo}课 · 第${tr.part}部分` : `Bài ${tr.unit_no || unitNo} · Phần ${tr.part}`}</div>
                  <div class="wb-acc-title">${Components.esc(isZh ? tr.title_zh : tr.title_vi)}</div>
                </div>
                <div class="wb-acc-right">
                  ${countBadge}
                  <span class="wb-acc-chev" aria-hidden="true">▾</span>
                </div>
              </summary>
              <div class="wb-acc-body">
                <div class="row-between" style="flex-wrap:wrap; gap:8px; margin-bottom:8px">
                  <div style="font-size:13px; color:var(--text-muted)">${Components.esc(isZh ? tr.desc_zh : tr.desc_vi)}</div>
                  <a href="${Components.esc(tr.audio_url)}" target="_blank" rel="noopener noreferrer" class="link-quiet" style="font-size:12.5px">${isZh ? "打开MP3 ↗" : "Mở MP3 gốc ↗"}</a>
                </div>
                ${AudioEngine.renderRealAudioPlayer(tr.audio_url, {
                  id: `wb-audio-${tr.unit_no || unitNo}-${tr.part}-${idx}`,
                  badge: isZh ? "练习册原版真人录音" : "Thu âm gốc Sách bài tập (MP3 chuẩn)",
                })}
                ${quizHtml}
              </div>
            </details>`;
          })
          .join("")}
      </div>
    `;
    AudioEngine.bindRealAudioPlayers(stage);

    stage.querySelectorAll("[data-wb-quiz]").forEach((quizEl) => {
      const trKey = quizEl.dataset.wbQuiz;
      const items = [...quizEl.querySelectorAll(".wb-q-item")];
      const scoreEl = document.getElementById(`${trKey}-score`);

      const updateScore = () => {
        const gradable = items.filter((it) => it.dataset.type !== "qa");
        if (!gradable.length) {
          if (scoreEl) scoreEl.textContent = isZh ? `${items.length} 道原题` : `${items.length} câu gốc`;
          return;
        }
        let correct = 0;
        gradable.forEach((it) => {
          if (it.dataset.picked !== undefined && it.dataset.picked === it.dataset.ans) correct++;
        });
        if (scoreEl) {
          scoreEl.textContent = isZh ? `${correct}/${gradable.length} 正确` : `${correct}/${gradable.length} đúng`;
        }
      };

      const paintItem = (it, picked) => {
        it.dataset.picked = String(picked);
        const ans = it.dataset.ans;
        it.querySelectorAll(".wb-opt-btn").forEach((b) => {
          b.classList.remove("is-correct", "is-wrong");
          if (b.dataset.val === ans) b.classList.add("is-correct");
          else if (b.dataset.val === String(picked) && String(picked) !== ans) b.classList.add("is-wrong");
        });
        const meta = it.querySelector(".wb-q-meta");
        if (meta) meta.hidden = false;
      };

      const legacyIdx = quizEl.dataset.wbLegacyIdx ?? "0";
      items.forEach((it) => {
        if (it.dataset.type === "qa") {
          const qaKey = `${trKey}-qa-${it.dataset.qi}`;
          const meta = it.querySelector(".wb-q-meta");
          const togBtn = it.querySelector(".wb-qa-toggle");
          if (ProgressStore.get("wbl_qa", qaKey, false) && meta) {
            meta.hidden = false;
            if (togBtn) togBtn.textContent = isZh ? "收起" : "Ẩn đáp án";
          }
          togBtn?.addEventListener("click", (e) => {
            if (!meta) return;
            meta.hidden = !meta.hidden;
            ProgressStore.set("wbl_qa", qaKey, !meta.hidden);
            e.currentTarget.textContent = meta.hidden
              ? isZh ? "看答案与原文" : "Xem đáp án"
              : isZh ? "收起" : "Ẩn đáp án";
          });
          return;
        }
        const qKey = `${trKey}-${it.dataset.qi}`;
        const saved = ProgressStore.getLegacyWbl(trKey, legacyIdx, it.dataset.qi);
        if (saved !== null && saved !== undefined) paintItem(it, saved);
        it.querySelectorAll(".wb-opt-btn").forEach((btn) => {
          btn.addEventListener("click", () => {
            const val = btn.dataset.val;
            ProgressStore.set("wbl", qKey, val);
            paintItem(it, val);
            updateScore();
            const ok = val === it.dataset.ans;
            API.logSkillAttempt({ skill: "listening", item_id: qKey, score: ok ? 100 : 40, is_correct: ok }).catch(() => {});
          });
        });
      });

      quizEl.querySelector(`[data-wb-reveal="${trKey}"]`)?.addEventListener("click", () => {
        items.forEach((it) => {
          const ans = it.dataset.ans;
          it.querySelectorAll(".wb-opt-btn").forEach((b) => {
            if (b.dataset.val === ans) b.classList.add("is-correct");
          });
          const meta = it.querySelector(".wb-q-meta");
          if (meta) meta.hidden = false;
        });
      });

      quizEl.querySelector(`[data-wb-reset="${trKey}"]`)?.addEventListener("click", () => {
        ProgressStore.clearPrefix("wbl", `${trKey}-`);
        ProgressStore.clearPrefix("wbl_qa", `${trKey}-`);
        items.forEach((it) => {
          delete it.dataset.picked;
          it.querySelectorAll(".wb-opt-btn").forEach((b) => b.classList.remove("is-correct", "is-wrong"));
          const meta = it.querySelector(".wb-q-meta");
          if (meta) meta.hidden = true;
        });
        updateScore();
      });

      updateScore();
    });
  },

  renderUnitPracticeTab(body, data) {
    const isZh = I18N.isZh();
    const activeSk = HSK4State.unitSkill || "listening";
    const itemsMap = data.skills_items || {};
    const statsMap = data.skill_stats || {};
    const curItems = itemsMap[activeSk] || [];
    const wbAudio = (data.texts && data.texts.workbook_audio) || [];
    const unitDrills = this._buildUnitTextDrills(data);
    const subMode = activeSk === "listening" ? "wb_audio" : activeSk === "speaking" ? "monologue" : (HSK4State.unitSubMode || "exam");

    const wbRdObj = (data.texts && data.texts.workbook_reading) || {};
    const wbWrObj = (data.texts && data.texts.workbook_writing) || {};
    const rdCount = wbRdObj.p1_sent ? (wbRdObj.p1_sent.items.length + wbRdObj.p1_dial.items.length + wbRdObj.p2_order.items.length + wbRdObj.p3_mcq.items.length) : 21;
    const wrCount = wbWrObj.p1_order ? (wbWrObj.p1_order.items.length + wbWrObj.p2_pic.items.length) : 7;
    const skillCounts = {
      listening: { done: 22, total: 22, unit: isZh ? "题（3段原声）" : "câu (3 MP3)" },
      speaking: { done: unitDrills.length, total: unitDrills.length, unit: isZh ? "篇课文" : "bài khóa" },
      reading: { done: rdCount, total: rdCount, unit: isZh ? "题练习册" : "câu sách BT" },
      writing: { done: wrCount, total: wrCount, unit: isZh ? `题 + ${(data.stroke_chars || []).length}字` : `câu + ${(data.stroke_chars || []).length} chữ` },
    };

    body.innerHTML = `
      <div class="stack-md">
        <!-- Unified 4-Skill Selector aligned strictly with Giáo trình chuẩn HSK 4 · Tập 1 -->
        <div class="unit-skill-bar" role="tablist">
          ${Object.entries(SKILL_META)
            .map(([k, m]) => {
              const sc = skillCounts[k];
              return `
                <button type="button" class="unit-skill-btn ${k === activeSk ? "active" : ""}" data-unit-sk="${k}">
                  <div class="skill-tile-ico ${m.cls}" style="width:38px; height:38px; border-radius:11px">${m.svg}</div>
                  <div style="min-width:0">
                    <div style="font-size:15px; font-weight:700; line-height:1.25">
                      ${isZh ? `<span style="font-family:var(--font-zh)">${m.zh}</span>` : `${Components.esc(I18N.t(m.key))} <span style="font-family:var(--font-zh); font-weight:500; color:var(--text-muted); font-size:13px">${m.zh}</span>`}
                    </div>
                    <div style="font-size:12px; color:var(--text-muted); font-weight:600; margin-top:2px">
                      ${sc.total} ${sc.unit}
                    </div>
                  </div>
                </button>`;
            })
            .join("")}
        </div>

        ${
          activeSk === "speaking"
            ? `<div class="align-note-bar">${isZh ? "ℹ️ 《HSK标准教程4上》本身没有独立的HSKK口语考试题，本课口语训练严格对应课本5篇原声课文跟读与回答问题。" : "ℹ️ <strong>Lưu ý bám sát sách:</strong> Giáo trình chuẩn HSK 4 Tập 1 không có mục thi HSKK riêng. Phần luyện Nói đã được đưa về đúng <strong>5 bài khóa gốc có MP3 chuẩn của sách</strong> (đọc theo & đóng vai)."}</div>`
            : ""
        }

        <div class="row-between" style="flex-wrap:wrap; gap:10px">
          <div></div>
          ${
            activeSk === "writing"
              ? `<div class="subtabs">
                   <button type="button" class="subtab ${subMode === "exam" ? "active" : ""}" data-u-submode="exam">${isZh ? "练习册 · 三、书写 (第44–50题)" : "Sách bài tập · Viết (Q44–50)"}</button>
                   <button type="button" class="subtab ${subMode === "stroke" ? "active" : ""}" data-u-submode="stroke">${isZh ? `本课生词笔顺 (${(data.stroke_chars || []).length}字)` : `Tập viết từ mới bài học (${(data.stroke_chars || []).length} chữ)`}</button>
                 </div>`
              : ""
          }
        </div>

        <div id="up-stage" class="focus-wrap" style="width:100%"></div>
      </div>
    `;

    body.querySelectorAll("[data-unit-sk]").forEach((b) => {
      b.addEventListener("click", () => {
        AudioEngine.stop();
        HSK4State.unitSkill = b.dataset.unitSk;
        HSK4State.unitSubMode = b.dataset.unitSk === "speaking" ? "monologue" : "exam";
        HSK4State.itemIdx = 0;
        this.renderUnitPracticeTab(body, data);
      });
    });

    body.querySelectorAll("[data-u-submode]").forEach((b) => {
      b.addEventListener("click", () => {
        HSK4State.unitSubMode = b.dataset.uSubmode;
        this.renderUnitPracticeTab(body, data);
      });
    });

    body.querySelectorAll("[data-up-idx]").forEach((b) => {
      b.addEventListener("click", () => {
        HSK4State.itemIdx = Number(b.dataset.upIdx);
        this.renderUnitPracticeTab(body, data);
      });
    });

    const stage = document.getElementById("up-stage");
    const txObj = data.texts || {};
    if (activeSk === "listening") {
      this.renderWorkbookListeningStudio(stage, wbAudio, data.unit.unit_no);
    } else if (activeSk === "speaking") {
      this.renderMonologueStudio(stage, unitDrills, data.unit.unit_no);
    } else if (activeSk === "reading") {
      const wbRd = txObj.workbook_reading
        ? [{ unit_no: data.unit.unit_no, unit_title_zh: data.unit.title_zh, unit_title_vi: data.unit.title_vi, ...txObj.workbook_reading }]
        : [];
      this.renderWorkbookReadingStudio(stage, wbRd, data.unit.unit_no);
    } else if (activeSk === "writing") {
      if (subMode === "stroke") {
        this.renderStrokePractice(stage, data.stroke_chars || []);
      } else {
        const wbWr = txObj.workbook_writing
          ? [{ unit_no: data.unit.unit_no, unit_title_zh: data.unit.title_zh, unit_title_vi: data.unit.title_vi, ...txObj.workbook_writing }]
          : [];
        this.renderWorkbookWritingStudio(stage, wbWr, data.unit.unit_no);
      }
    }
  },

  _renderGrammarListHtml(grammarList, isZh, showUnitBadge = false) {
    return grammarList
      .map((g, gi) => {
        const catText = isZh ? (g.category_zh || "语法注释") : g.category;
        const unitLabel = showUnitBadge ? (isZh ? `第${g.unit_no}课 · ` : `Bài ${g.unit_no} · `) : "";
        const expText = isZh ? (g.explanation_zh || "") : g.explanation_vi;
        const formText = isZh ? (g.formula_zh || "") : g.formula;
        const qz = g.quiz && g.quiz.q_zh ? g.quiz : null;
        const pr = g.quiz && g.quiz.practise && (g.quiz.practise.items || []).length ? g.quiz.practise : null;
        return `
          <article class="grammar-clean-card" data-unit-no="${Number(g.unit_no || 0)}">
            <div class="row-between" style="align-items:flex-start; gap:10px">
              <div>
                <div style="font-size:12px; font-weight:700; color:var(--primary)">${Components.esc(unitLabel + catText)}</div>
                <h3 style="margin:3px 0 0; font-family:var(--font-zh); font-size:22px; line-height:1.35">
                  ${Components.esc(g.pattern)}
                  <span style="font-family:var(--font-ui); font-size:13.5px; font-weight:500; color:var(--text-muted); margin-left:6px">${Components.esc(g.pinyin)}</span>
                </h3>
              </div>
              <button type="button" class="btn-ghost-audio" data-speak-text="${Components.esc(g.example_zh)}" title="${Components.esc(I18N.t("listen_btn"))}">${Icons.speaker}</button>
            </div>

            ${expText ? `<div style="font-size:14.5px; line-height:1.6; color:var(--text-main)">${Components.esc(expText)}</div>` : ""}
            ${formText ? `<div class="grammar-formula-line">${Components.esc(formText)}</div>` : ""}

            <div style="padding:11px 14px; border-radius:12px; background:var(--bg-canvas); border:1px solid #ECE7DD">
              <div class="zh-sentence" style="font-size:19.5px; line-height:1.65">${this.makeClickableZh(g.example_zh)}</div>
              <div class="py-text" style="font-size:13px; margin-top:2px">${Components.esc(g.example_py)}</div>
              ${!isZh && g.example_vi ? `<div style="font-size:13.5px; color:var(--text-muted); margin-top:2px">${Components.esc(g.example_vi)}</div>` : ""}
            </div>

            ${!isZh && g.vi_trap ? `<div style="font-size:13px; color:#8A391E; background:#FFF7F2; border:1px solid #F3D5C3; padding:8px 12px; border-radius:10px">💡 <strong>Lưu ý tránh nhầm:</strong> ${Components.esc(g.vi_trap)}</div>` : ""}

            ${
              pr
                ? `<div class="gp-practise-box" data-gp-box="${gi}">
                     <div class="row-between" style="gap:8px; margin-bottom:4px">
                       <div class="kewen-qa-kicker" style="margin:0">${isZh ? `练一练 · ${Components.esc(pr.mode || "完成句子")}` : `Luyện tập SGK (练一练 · ${Components.esc(pr.mode || "完成句子")})`}</div>
                       <span class="pill" style="font-size:11px">${pr.items.length} ${isZh ? "题" : "câu"}</span>
                     </div>
                     <div class="stack-sm">
                       ${pr.items
                         .map(
                           (it, ii) => `
                           <div class="gp-practise-item" data-gp-item="${ii}">
                             <div style="font-family:var(--font-zh); font-size:16px; line-height:1.65">
                               <strong>(${it.no})</strong> ${this.makeClickableZh(it.prompt)}
                               <span class="gp-cue">（${Components.esc(it.cue)}）</span>
                             </div>
                             <div class="gp-input-row">
                               <input type="text" class="gp-input" data-gp-key="${Components.esc(`${g.unit_no || 0}-${g.pattern}-${ii}`)}" placeholder="${isZh ? "在此输入你的句子…" : "Tự viết câu hoàn chỉnh tại đây…"}" />
                               <button type="button" class="btn btn-soft btn-sm" data-gp-toggle="${gi}-${ii}">${isZh ? "参考答案" : "Gợi ý"}</button>
                             </div>
                             <div class="gp-sample" id="gp-sample-${gi}-${ii}" style="display:none">
                               <div class="row-between" style="gap:8px; align-items:flex-start">
                                 <div><span style="font-size:11.5px; font-weight:700; color:var(--primary)">${isZh ? "参考：" : "Câu mẫu tham khảo: "}</span><span style="font-family:var(--font-zh); font-size:15.5px">${Components.esc(it.sample)}</span></div>
                                 <button type="button" class="btn-ghost-audio" data-speak-text="${Components.esc(it.sample)}" style="width:30px;height:30px;min-height:30px">${Icons.speaker}</button>
                               </div>
                             </div>
                           </div>`
                         )
                         .join("")}
                     </div>
                   </div>`
                : ""
            }

            ${
              qz
                ? `<div class="kewen-qa-block" data-gquiz-idx="${gi}">
                     <div class="kewen-qa-kicker">${isZh ? "随堂小测" : "Trắc nghiệm nhanh"}</div>
                     <div style="font-family:var(--font-zh); font-size:16.5px; font-weight:600">${this.makeClickableZh(qz.q_zh)}</div>
                     <div class="kewen-qa-opts">
                       ${(qz.options || [])
                         .map((opt, oi) => `<button type="button" class="kewen-qa-opt" data-gq-opt="${oi}">${String.fromCharCode(65 + oi)}. ${Components.esc(opt)}</button>`)
                         .join("")}
                     </div>
                     <div class="gq-feedback" style="font-size:13px; font-weight:600; display:none"></div>
                   </div>`
                : ""
            }
          </article>`;
      })
      .join("");
  },

  _bindGrammarListEvents(container, grammarList, isZh) {
    container.querySelectorAll("[data-lookup-zh]").forEach((el) => {
      el.addEventListener("click", (e) => {
        e.stopPropagation();
        Components.openDictPopover(el.dataset.lookupZh, el);
      });
    });
    container.querySelectorAll("[data-gp-toggle]").forEach((btn) => {
      const k = btn.dataset.gpToggle;
      const inp = btn.closest(".gp-practise-item")?.querySelector("[data-gp-key]");
      const revKey = inp ? inp.dataset.gpKey : k;
      const panel = document.getElementById(`gp-sample-${k}`);
      if (ProgressStore.get("grammar_pr_rev", revKey, false) && panel) {
        panel.style.display = "block";
        btn.textContent = isZh ? "收起" : "Ẩn gợi ý";
      }
      btn.addEventListener("click", () => {
        if (!panel) return;
        const show = panel.style.display === "none";
        panel.style.display = show ? "block" : "none";
        ProgressStore.set("grammar_pr_rev", revKey, show);
        btn.textContent = show ? (isZh ? "收起" : "Ẩn gợi ý") : (isZh ? "参考答案" : "Gợi ý");
      });
    });
    container.querySelectorAll("[data-gp-key]").forEach((inp) => {
      const k = inp.dataset.gpKey;
      const saved = ProgressStore.get("grammar_pr", k, "");
      if (saved) inp.value = saved;
      const saveVal = () => {
        if (inp.value) ProgressStore.set("grammar_pr", k, inp.value);
        else ProgressStore.del("grammar_pr", k);
      };
      ["input", "compositionend", "change", "blur"].forEach((ev) => inp.addEventListener(ev, saveVal));
    });
    container.querySelectorAll("[data-gquiz-idx]").forEach((box) => {
      const g = grammarList[Number(box.dataset.gquizIdx)];
      if (!g || !g.quiz) return;
      const qz = g.quiz;
      const fb = box.querySelector(".gq-feedback");
      const qKey = `${g.unit_no || 0}-${g.pattern}`;
      const paintGq = (picked, silent = false) => {
        const ansIdx = Number(qz.answer_idx);
        const ok = picked === ansIdx;
        box.querySelectorAll("[data-gq-opt]").forEach((b) => {
          b.classList.remove("is-right", "is-wrong");
          const bi = Number(b.dataset.gqOpt);
          if (bi === ansIdx) b.classList.add("is-right");
          else if (bi === picked && !ok) b.classList.add("is-wrong");
        });
        if (!silent) AudioEngine.chime(ok ? "ok" : "retry");
        if (fb) {
          fb.style.display = "block";
          fb.className = `gq-feedback exp-detail-box ${ok ? "is-ok" : "is-bad"}`;
          const exp = isZh ? (qz.explain_zh || "") : (qz.explain_vi || "");
          const pOpt = (qz.options || [])[picked] || "";
          const aOpt = (qz.options || [])[ansIdx] || "";
          fb.innerHTML = ok
            ? `<div><strong>✓ ${isZh ? `回答正确：${Components.esc(aOpt)}` : `Chính xác: ${Components.esc(aOpt)}`}</strong></div>${exp ? `<div class="exp-sub">${Components.esc(exp)}</div>` : ""}`
            : `<div><strong>✕ ${isZh ? `你选了“${Components.esc(pOpt)}”，不符合本语法结构。` : `Bạn chọn “${Components.esc(pOpt)}” — chưa đúng với cấu trúc ${Components.esc(g.pattern)}.`}</strong></div>
               <div class="exp-sub">${isZh ? `<strong>✓ 正确答案：</strong>${Components.esc(aOpt)}。${Components.esc(exp)}` : `<strong>✓ Đáp án đúng:</strong> ${Components.esc(aOpt)}. ${Components.esc(exp)}`}</div>`;
        }
      };
      const savedGq = ProgressStore.get("grammar_qz", qKey, null);
      if (savedGq !== null && savedGq !== undefined) paintGq(Number(savedGq), true);
      box.querySelectorAll("[data-gq-opt]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const picked = Number(btn.dataset.gqOpt);
          ProgressStore.set("grammar_qz", qKey, picked);
          paintGq(picked, false);
        });
      });
    });
  },

  renderUnitVocabTab(body, data) {
    const isZh = I18N.isZh();
    const coreWords = (data.vocab || []).filter((w) => w.is_core);
    const sub = HSK4State.unitVocabSub === "grammar" ? "grammar" : "core";
    const shownWords = coreWords;

    const renderWordCards = (words) => `
      <div class="vocab-grid">
        ${words
          .map(
            (w) => `
            <article class="vocab-card vocab-card-clean">
              <div>
                <div class="row-between">
                  <button type="button" class="vocab-zh-btn" data-open-cb="${Components.esc(w.hanzi)}" data-cb-py="${Components.esc(w.pinyin || "")}" data-cb-vi="${Components.esc(w.meaning_vi || "")}" title="${isZh ? "点击查看部件拆解" : "Nhấn xem giải thích bộ thủ"}">${Components.esc(w.hanzi)}</button>
                  <button type="button" class="btn btn-soft btn-icon" style="width:36px;height:36px;min-height:36px" data-speak-text="${Components.esc(w.hanzi)}">${Icons.speaker}</button>
                </div>
                <div class="py-text" style="font-size:15px">${Components.renderTonePinyin(w.pinyin, w.tone_numbers)}</div>
                <div class="row" style="margin:6px 0">
                  ${!isZh && w.han_viet ? `<span class="pill">${Components.esc(w.han_viet)}</span>` : ""}
                  <span class="pill">${Components.esc(I18N.pos(w.pos))}</span>
                  ${isZh && w.radical ? `<span class="pill">部首 ${Components.esc(w.radical)}</span>` : ""}
                </div>
                ${!isZh ? `<div style="font-size:14px; font-weight:600; line-height:1.45">${Components.esc(w.meaning_vi)}</div>` : `<div style="font-size:12.5px; color:var(--text-soft)">点击汉字查看拆解 · 划选翻译</div>`}
                <button type="button" class="cb-open-btn" data-open-cb="${Components.esc(w.hanzi)}" data-cb-py="${Components.esc(w.pinyin || "")}" data-cb-vi="${Components.esc(w.meaning_vi || "")}">
                  ${isZh ? "🧩 部件拆解 & 速记" : "🧩 Giải thích bộ thủ & từ liên quan"}
                </button>
              </div>
              <div class="row-between" style="padding-top:8px; border-top:1px solid var(--border)">
                <button type="button" class="btn btn-soft btn-sm" data-quick-note="${Components.esc(w.hanzi)}" data-qn-py="${Components.esc(w.pinyin)}" data-qn-hv="${Components.esc(w.han_viet)}" data-qn-vi="${Components.esc(w.meaning_vi)}" style="min-height:32px; padding:4px 10px; font-size:12px">
                  ${Components.esc(I18N.t("add_to_note"))}
                </button>
                <button type="button" class="btn btn-sm ${w.in_srs ? "btn-sage" : "btn-secondary"}" data-add-hsk-srs="${w.id}" ${w.in_srs ? "disabled" : ""} style="min-height:32px; padding:4px 10px; font-size:12px">
                  ${w.in_srs ? Components.esc(I18N.t("in_srs")) : Components.esc(I18N.t("add_to_srs"))}
                </button>
              </div>
            </article>`
          )
          .join("")}
      </div>`;

    body.innerHTML = `
      <div class="stack-md">
        <div class="reader-toolbar">
          <div class="reader-seg" role="tablist">
            <button type="button" class="reader-seg-btn ${sub === "core" ? "active" : ""}" data-uv-sub="core">
              ${isZh ? `本课生词 (${coreWords.length || data.vocab.length})` : `Từ mới bài học · 生词 (${coreWords.length || data.vocab.length})`}
            </button>
            <button type="button" class="reader-seg-btn ${sub === "grammar" ? "active" : ""}" data-uv-sub="grammar">
              ${isZh ? `注释与比一比 (${data.grammar.length})` : `Ngữ pháp & Phân biệt từ (${data.grammar.length})`}
            </button>
          </div>
        </div>

        ${
          sub === "grammar"
            ? `<div class="stack-md">
                 ${this._renderGrammarListHtml(data.grammar, isZh, false)}
                 <div id="tb-official-drills-mount" class="stack-md"></div>
               </div>`
            : renderWordCards(shownWords)
        }
      </div>
    `;

    body.querySelectorAll("[data-uv-sub]").forEach((b) => {
      b.addEventListener("click", () => {
        HSK4State.unitVocabSub = b.dataset.uvSub;
        this.renderUnitVocabTab(body, data);
      });
    });

    if (sub === "grammar") {
      this._bindGrammarListEvents(body, data.grammar, isZh);
      const dm = document.getElementById("tb-official-drills-mount");
      if (dm) this.renderOfficialTextbookDrills(dm, data.texts || {}, data.unit.unit_no);
      return;
    }

    body.querySelectorAll("[data-open-cb]").forEach((btn) => {
      btn.addEventListener("click", () => {
        this.openCharBreakdownModal(btn.dataset.openCb, {
          pinyin: btn.dataset.cbPy || "",
          meaning_vi: btn.dataset.cbVi || "",
        });
      });
    });

    body.querySelectorAll("[data-add-hsk-srs]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const res = await API.hsk4AddSrs(Number(btn.dataset.addHskSrs));
        btn.disabled = true; btn.classList.remove("btn-secondary"); btn.classList.add("btn-sage");
        btn.textContent = I18N.t("in_srs");
        toast(`${res.hanzi} → ${I18N.t("nav_review")}!`);
      });
    });

    body.querySelectorAll("[data-quick-note]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        await API.createNote({
          hanzi: btn.dataset.quickNote,
          pinyin: btn.dataset.qnPy,
          han_viet: btn.dataset.qnHv,
          meaning_vi: btn.dataset.qnVi,
          tag: `Bài ${data.unit.unit_no}`,
          unit_no: data.unit.unit_no,
          note_text: `${data.unit.title_zh} (${data.unit.title_vi})`,
        });
        btn.disabled = true;
        btn.textContent = "✓";
        toast(isZh ? `已保存“${btn.dataset.quickNote}”到生词本！` : `Đã lưu "${btn.dataset.quickNote}" vào Sổ ghi chú!`);
      });
    });
  },

  async renderUnitNotesTab(body, data) {
    let unitsList = HSK4State.noteUnitsCache || [];
    if (!unitsList.length) {
      try {
        const ov = await API.hsk4Overview();
        unitsList = (ov.units || []).map((u) => ({ unit_no: u.unit_no, title_zh: u.title_zh, title_vi: u.title_vi }));
        HSK4State.noteUnitsCache = unitsList;
      } catch (_) {}
    }
    this.renderNotesWidget(body, {
      unitNo: data.unit.unit_no,
      defaultTag: I18N.isZh() ? `第${data.unit.unit_no}课` : `Bài ${data.unit.unit_no}`,
      initialNotes: data.notes,
      units: unitsList,
      onSaved: () => this.renderUnitWorkspace(data.unit.unit_no),
    });
  },

  /* ============================================================
     3. PERSONAL VOCABULARY NOTEBOOK (#notes — Sổ ghi chú / 生词本)
     ============================================================ */
  async renderNotesPage() {
    const main = document.getElementById("main-content");
    main.innerHTML = `<div class="loading-state"><div class="spinner"></div></div>`;
    try {
      const res = await API.notes(HSK4State.noteQuery, HSK4State.noteTag, HSK4State.noteUnit);
      if (res.units && res.units.length) HSK4State.noteUnitsCache = res.units;
      main.innerHTML = `
        <div class="page-wrap stack-lg">
          <div class="exercise-art-banner">
            <div class="art-thumb">${Illustrations.get("sk_write")}</div>
            <div>
              <h1 style="margin:0; font-size:23px">${Components.esc(I18N.t("notes_title"))}</h1>
              <div style="font-size:13.5px; color:var(--text-muted); margin-top:2px">${Components.esc(I18N.t("notes_sub"))}</div>
            </div>
          </div>
          <div id="notes-workspace"></div>
        </div>
      `;
      this.renderNotesWidget(document.getElementById("notes-workspace"), {
        unitNo: HSK4State.noteUnit !== "all" && Number(HSK4State.noteUnit) > 0 ? Number(HSK4State.noteUnit) : 0,
        defaultTag: I18N.lang === "zh" ? "易忘" : "Cần nhớ",
        initialNotes: res.notes,
        tags: res.tags,
        units: res.units || HSK4State.noteUnitsCache || [],
        unitCounts: res.unit_counts || {},
        showFilters: true,
        onSaved: () => this.renderNotesPage(),
      });
    } catch (e) {
      main.innerHTML = `<div class="card"><p style="color:var(--danger)">${Components.esc(e.message)}</p></div>`;
    }
  },

  renderNotesWidget(container, { unitNo = 0, defaultTag = "Cần nhớ", initialNotes = [], tags = [], units = [], unitCounts = {}, showFilters = false, onSaved = () => {} }) {
    const isZh = I18N.isZh();
    const uList = units && units.length ? units : (HSK4State.noteUnitsCache || []);
    const unitName = (uno) => {
      const num = Number(uno || 0);
      if (num <= 0) return I18N.t("unassigned_lesson");
      const found = uList.find((x) => Number(x.unit_no) === num);
      if (isZh) return found ? `第${num}课 · ${found.title_zh}` : `第${num}课`;
      return found ? `Bài ${num} · ${found.title_vi}` : `Bài ${num}`;
    };
    const unitShort = (uno) => {
      const num = Number(uno || 0);
      if (num <= 0) return I18N.t("unassigned_lesson");
      return isZh ? `第${num}课` : `Bài ${num}`;
    };
    const totalAllCount = Object.values(unitCounts).reduce((a, b) => a + Number(b || 0), 0);

    const renderNoteCard = (n) => `
      <article class="note-card">
        <div>
          <div class="row-between">
            <span class="vocab-zh" style="font-size:30px">${Components.esc(n.hanzi)}</span>
            <div class="row" style="gap:6px">
              <button type="button" class="btn btn-soft btn-icon" style="width:34px;height:34px;min-height:34px" data-speak-text="${Components.esc(n.hanzi)}">${Icons.speaker}</button>
              <button type="button" class="btn btn-soft btn-icon" style="width:34px;height:34px;min-height:34px" data-del-note="${n.id}" title="${isZh ? "删除" : "Xóa"}">✕</button>
            </div>
          </div>
          ${n.pinyin ? `<div class="py-text" style="font-size:15px">${Components.renderTonePinyin(n.pinyin)}</div>` : ""}
          <div class="row" style="margin:6px 0; gap:6px; flex-wrap:wrap; align-items:center">
            <select class="note-unit-select" data-note-move-unit="${n.id}" aria-label="${Components.esc(I18N.t("note_unit_lbl"))}">
              <option value="0" ${!Number(n.unit_no) ? "selected" : ""}>📂 ${Components.esc(I18N.t("unassigned_lesson"))}</option>
              ${uList.map((u) => `<option value="${u.unit_no}" ${Number(n.unit_no) === Number(u.unit_no) ? "selected" : ""}>📘 ${Components.esc(unitShort(u.unit_no))}</option>`).join("")}
            </select>
            ${n.han_viet ? `<span class="pill">${Components.esc(n.han_viet)}</span>` : ""}
            <span class="pill pill-primary">${Components.esc(n.tag)}</span>
          </div>
          ${n.meaning_vi ? `<div style="font-size:14.5px; font-weight:700">${Components.esc(n.meaning_vi)}</div>` : ""}
          ${n.note_text ? `<div class="mnemonic-chip" style="margin-top:8px; font-size:13px; padding:7px 11px">📝 ${Components.esc(n.note_text)}</div>` : ""}
        </div>
        <div class="row-between" style="padding-top:8px; border-top:1px solid var(--border)">
          <span style="font-size:11.5px; color:var(--text-soft)">${(n.updated_at || "").slice(0, 10)}</span>
          <button type="button" class="btn btn-sm ${n.in_srs ? "btn-sage" : "btn-secondary"}" data-note-srs="${n.id}" ${n.in_srs ? "disabled" : ""} style="min-height:30px; padding:4px 10px; font-size:12px">
            ${n.in_srs ? Components.esc(I18N.t("in_srs")) : Components.esc(I18N.t("add_to_srs"))}
          </button>
        </div>
      </article>`;

    let listHtml = "";
    if (!initialNotes.length) {
      listHtml = `<div class="card center" style="padding:36px; color:var(--text-muted)">${Components.esc(I18N.t("note_empty"))}</div>`;
    } else if (showFilters && HSK4State.noteGroupByUnit && HSK4State.noteUnit === "all") {
      // Group saved words cleanly by lesson (1..10, then Unassigned)
      const buckets = new Map();
      initialNotes.forEach((n) => {
        const k = Number(n.unit_no || 0);
        if (!buckets.has(k)) buckets.set(k, []);
        buckets.get(k).push(n);
      });
      const orderedKeys = [...buckets.keys()].sort((a, b) => {
        if (a === 0) return 1;
        if (b === 0) return -1;
        return a - b;
      });
      listHtml = `<div class="stack-lg">
        ${orderedKeys
          .map((k) => {
            const groupNotes = buckets.get(k) || [];
            return `
              <section class="note-unit-group">
                <div class="note-unit-head">
                  <div class="row" style="gap:8px; align-items:center">
                    <span class="note-unit-title">${k > 0 ? "📘" : "📂"} ${Components.esc(unitName(k))}</span>
                    <span class="pill pill-primary">${groupNotes.length} ${isZh ? "词" : "từ"}</span>
                  </div>
                  ${k > 0 ? `<a href="#unit/${k}" class="link-quiet">${isZh ? "进入本课 →" : "Mở bài →"}</a>` : ""}
                </div>
                <div class="notes-grid">
                  ${groupNotes.map(renderNoteCard).join("")}
                </div>
              </section>
            `;
          })
          .join("")}
      </div>`;
    } else {
      listHtml = `<div class="notes-grid">${initialNotes.map(renderNoteCard).join("")}</div>`;
    }

    container.innerHTML = `
      <div class="stack-lg">
        <!-- Quick-Add Personal Chinese Word Note with Lesson Selector -->
        <section class="card stack-sm" style="padding:20px">
          <div class="row" style="flex-wrap:nowrap">
            <input class="input" id="note-hanzi" placeholder="${Components.esc(I18N.t("note_hanzi_ph"))}" />
            <button type="button" class="btn btn-secondary btn-sm" id="btn-note-autofill" style="white-space:nowrap">✨ ${Components.esc(I18N.t("note_auto_fill"))}</button>
          </div>
          <div class="form-grid" style="grid-template-columns: 1fr 1fr 1.4fr">
            <input class="input" id="note-pinyin" placeholder="${Components.esc(I18N.t("note_pinyin_ph"))}" />
            <input class="input" id="note-hv" placeholder="${Components.esc(I18N.t("note_hv_ph"))}" />
            <input class="input" id="note-meaning" placeholder="${Components.esc(I18N.t("note_meaning_ph"))}" />
          </div>
          <div class="form-grid" style="grid-template-columns: 1.6fr 1.1fr 0.9fr">
            <input class="input" id="note-text" placeholder="${Components.esc(I18N.t("note_text_ph"))}" />
            <select class="input" id="note-unit" aria-label="${Components.esc(I18N.t("note_unit_lbl"))}">
              <option value="0" ${!unitNo ? "selected" : ""}>📂 ${Components.esc(I18N.t("unassigned_lesson"))}</option>
              ${uList.map((u) => `<option value="${u.unit_no}" ${Number(unitNo) === Number(u.unit_no) ? "selected" : ""}>${Components.esc(unitName(u.unit_no))}</option>`).join("")}
            </select>
            <input class="input" id="note-tag" placeholder="${Components.esc(I18N.t("note_tag_ph"))}" value="${Components.esc(defaultTag)}" />
          </div>
          <div class="row-between">
            <label class="row" style="font-size:14px; cursor:pointer">
              <input type="checkbox" id="note-add-srs" checked />
              <span>${Components.esc(I18N.t("note_add_srs"))}</span>
            </label>
            <button type="button" class="btn btn-primary" id="btn-note-save">${Components.esc(I18N.t("note_save_btn"))}</button>
          </div>
        </section>

        ${
          showFilters
            ? `<div class="notes-toolbar">
                 <div class="row" style="gap:8px; flex:1; flex-wrap:wrap; align-items:center">
                   <input class="input" id="note-search" style="max-width:250px" placeholder="${Components.esc(I18N.t("note_search_ph"))}" value="${Components.esc(HSK4State.noteQuery)}" />
                   <select class="input" id="note-filter-unit" style="max-width:260px" aria-label="${Components.esc(I18N.t("note_unit_lbl"))}">
                     <option value="all" ${HSK4State.noteUnit === "all" ? "selected" : ""}>${Components.esc(I18N.t("all_lessons"))} (${totalAllCount})</option>
                     ${uList.map((u) => `<option value="${u.unit_no}" ${HSK4State.noteUnit === String(u.unit_no) ? "selected" : ""}>${Components.esc(unitName(u.unit_no))} (${unitCounts[String(u.unit_no)] || 0})</option>`).join("")}
                     <option value="0" ${HSK4State.noteUnit === "0" ? "selected" : ""}>📂 ${Components.esc(I18N.t("unassigned_lesson"))} (${unitCounts["0"] || 0})</option>
                   </select>
                   <div class="reader-seg" role="group">
                     <button type="button" class="reader-seg-btn ${HSK4State.noteGroupByUnit ? "active" : ""}" data-note-group="1">${Components.esc(I18N.t("note_group_by_lesson"))}</button>
                     <button type="button" class="reader-seg-btn ${!HSK4State.noteGroupByUnit ? "active" : ""}" data-note-group="0">${Components.esc(I18N.t("note_view_all"))}</button>
                   </div>
                 </div>
                 <div class="row" style="flex-wrap:wrap; gap:6px">
                   <button type="button" class="level-pill ${!HSK4State.noteTag ? "active" : ""}" data-ntag="">${Components.esc(I18N.t("all_tags"))}</button>
                   ${tags.map((tg) => `<button type="button" class="level-pill ${HSK4State.noteTag === tg ? "active" : ""}" data-ntag="${Components.esc(tg)}">${Components.esc(tg)}</button>`).join("")}
                 </div>
               </div>`
            : ""
        }

        ${listHtml}
      </div>
    `;

    // Helper: auto-fill dictionary details + detect lesson unit_no
    const autofillHanzi = async (silentIfMiss = false) => {
      const hz = (document.getElementById("note-hanzi").value || "").trim();
      if (!hz) {
        if (!silentIfMiss) toast(I18N.t("note_hanzi_ph"));
        return;
      }
      const res = await API.dict(hz);
      const m = (res.matches || [])[0];
      if (m) {
        if (!silentIfMiss || !document.getElementById("note-pinyin").value) {
          document.getElementById("note-pinyin").value = m.pinyin || "";
        }
        if (!silentIfMiss || !document.getElementById("note-hv").value) {
          document.getElementById("note-hv").value = m.han_viet || "";
        }
        if (!silentIfMiss || !document.getElementById("note-meaning").value) {
          document.getElementById("note-meaning").value = m.meaning_vi || "";
        }
        const unitSel = document.getElementById("note-unit");
        if (unitSel && Number(m.unit_no) >= 1 && Number(m.unit_no) <= 10 && (!silentIfMiss || Number(unitSel.value) === 0)) {
          unitSel.value = String(m.unit_no);
        }
        if (!silentIfMiss) {
          AudioEngine.speak(hz);
          const uHint = Number(m.unit_no) > 0 ? ` · ${I18N.t("note_auto_unit_msg")} ${unitShort(m.unit_no)}` : "";
          toast(isZh ? `✓ 已自动填充词典释义${uHint}` : `✓ Đã tự điền từ kho từ điển${uHint}!`);
        }
      } else if (!silentIfMiss) {
        toast(isZh ? "词库中暂无此词，请手动填写。" : "Không có sẵn trong từ điển — bạn tự nhập nghĩa nhé!");
      }
    };

    document.getElementById("btn-note-autofill")?.addEventListener("click", () => autofillHanzi(false));
    document.getElementById("note-hanzi")?.addEventListener("blur", () => {
      const unitSel = document.getElementById("note-unit");
      if (unitSel && Number(unitSel.value) === 0) autofillHanzi(true);
    });

    document.getElementById("btn-note-save")?.addEventListener("click", async () => {
      const hz = (document.getElementById("note-hanzi").value || "").trim();
      if (!hz) return toast(I18N.t("note_hanzi_ph"));
      const selUnit = Number(document.getElementById("note-unit")?.value || unitNo || 0);
      try {
        const res = await API.createNote({
          hanzi: hz,
          pinyin: document.getElementById("note-pinyin").value,
          han_viet: document.getElementById("note-hv").value,
          meaning_vi: document.getElementById("note-meaning").value,
          note_text: document.getElementById("note-text").value,
          tag: document.getElementById("note-tag").value,
          unit_no: selUnit,
          add_to_srs: document.getElementById("note-add-srs").checked,
        });
        AudioEngine.chime("ok");
        const savedUnit = Number((res.note && res.note.unit_no) || 0);
        const uInfo = savedUnit > 0 ? ` (${unitShort(savedUnit)})` : "";
        toast(isZh ? `✓ 已保存“${hz}”${uInfo}` : `✓ Đã lưu "${hz}"${uInfo}!`);
        onSaved();
      } catch (e) { toast(e.message); }
    });

    let t = null;
    const searchEl = document.getElementById("note-search");
    if (searchEl && HSK4State.noteFocusSearch) {
      HSK4State.noteFocusSearch = false;
      searchEl.focus();
      const len = searchEl.value.length;
      try { searchEl.setSelectionRange(len, len); } catch (_) {}
    }
    searchEl?.addEventListener("input", (e) => {
      clearTimeout(t);
      t = setTimeout(() => {
        HSK4State.noteQuery = e.target.value;
        HSK4State.noteFocusSearch = true;
        onSaved();
      }, 280);
    });

    document.getElementById("note-filter-unit")?.addEventListener("change", (e) => {
      HSK4State.noteUnit = e.target.value;
      onSaved();
    });

    container.querySelectorAll("[data-note-group]").forEach((b) => {
      b.addEventListener("click", () => {
        HSK4State.noteGroupByUnit = b.dataset.noteGroup === "1";
        onSaved();
      });
    });

    container.querySelectorAll("[data-ntag]").forEach((b) => {
      b.addEventListener("click", () => { HSK4State.noteTag = b.dataset.ntag; onSaved(); });
    });

    container.querySelectorAll("[data-note-move-unit]").forEach((sel) => {
      sel.addEventListener("change", async (e) => {
        const nid = Number(sel.dataset.noteMoveUnit);
        const newU = Number(e.target.value || 0);
        try {
          await API.updateNote(nid, { unit_no: newU });
          toast(`✓ ${I18N.t("note_moved_msg")} ${unitShort(newU)}`);
          onSaved();
        } catch (err) { toast(err.message); }
      });
    });

    container.querySelectorAll("[data-del-note]").forEach((b) => {
      b.addEventListener("click", async () => {
        await API.deleteNote(Number(b.dataset.delNote));
        toast(isZh ? "已删除笔记。" : "Đã xóa ghi chú.");
        onSaved();
      });
    });

    container.querySelectorAll("[data-note-srs]").forEach((b) => {
      b.addEventListener("click", async () => {
        await API.noteAddSrs(Number(b.dataset.noteSrs));
        b.disabled = true; b.classList.remove("btn-secondary"); b.classList.add("btn-sage");
        b.textContent = I18N.t("in_srs");
        toast(isZh ? "已加入智能复习！" : "Đã thêm vào hàng Ôn tập!");
      });
    });
  },

  /* ============================================================
     4. 4-SKILL HSK 4 TRAINING HUB (#skills/<skill>) — With Lively Artwork
     ============================================================ */
  async renderSkillsHub(skillParam) {
    if (skillParam && SKILL_META[skillParam]) {
      if (HSK4State.activeSkill !== skillParam) {
        HSK4State.activeSkill = skillParam;
        HSK4State.itemIdx = 0;
        HSK4State.drillIdx = 0;
        HSK4State.skillSubMode = "exam";
      }
    }
    const skill = HSK4State.activeSkill;
    const main = document.getElementById("main-content");
    main.innerHTML = `<div class="loading-state"><div class="spinner"></div></div>`;

    try {
      const data = await API.getSkill(skill, HSK4State.skillUnitFilter);
      const meta = SKILL_META[skill];
      const isZh = I18N.isZh();
      const units = data.units || [];
      const uFilter = HSK4State.skillUnitFilter || 0;
      const skillTabs = Object.entries(SKILL_META)
        .map(
          ([k, m]) => `
          <a href="#skills/${k}" class="subtab ${k === skill ? "active" : ""}" style="text-decoration:none">
            ${isZh ? m.zh : `${Components.esc(I18N.t(m.key))} · ${m.zh}`}
          </a>`
        )
        .join("");

      const bannerPhoto = uFilter > 0
        ? Illustrations.chapterMedia(uFilter).img
        : (skill === "speaking" ? Illustrations.MEMES.speaking : skill === "reading" ? Illustrations.MEMES.eureka : skill === "writing" ? Illustrations.MEMES.victory : Illustrations.chapterMedia(2).img);

      main.innerHTML = `
        <div class="page-wrap stack-lg">
          ${isZh ? `<div class="zh-immersion-bar"><span>💡 ${Components.esc(I18N.t("zh_immersion_tip"))}</span></div>` : ""}
          <section class="exercise-art-banner">
            <img src="${bannerPhoto}" alt="" class="exercise-scene-photo" />
            <div style="flex:1">
              <div class="row-between">
                <h1 style="margin:0; font-size:23px">${isZh ? `<span style="font-family:var(--font-zh)">${meta.zh}</span>` : `${Components.esc(I18N.t(meta.key))} <span style="font-family:var(--font-zh); color:var(--text-muted); font-size:18px">${meta.zh}</span>`}</h1>
                <span class="pill pill-sage">${Components.esc(I18N.t("completed_lbl"))}: ${data.stats.completed_items}/${data.stats.total_items} (${data.stats.pct}%)</span>
              </div>
              <div style="font-size:13.5px; color:var(--text-muted); margin-top:4px">${Components.esc(I18N.t(meta.subKey))}</div>
            </div>
          </section>

          <div class="skill-chapter-bar">
            <div class="row" style="flex:1; min-width:240px">
              <span style="font-size:13.5px; font-weight:700; white-space:nowrap">📚 ${isZh ? "按教材筛选：" : "Lọc theo giáo trình:"}</span>
              <select class="select" id="sk-unit-filter" style="max-width:340px; min-height:38px; padding:6px 12px">
                <option value="0" ${uFilter === 0 ? "selected" : ""}>${Components.esc(I18N.t("all_chapters_filter"))} (${skill === "reading" ? (isZh ? "210题" : "210 câu") : skill === "writing" ? (isZh ? "70题" : "70 câu") : skill === "listening" ? (isZh ? "220题" : "220 câu") : (isZh ? "50篇" : "50 bài")})</option>
                ${units
                  .map(
                    (un) =>
                      `<option value="${un.unit_no}" ${uFilter === un.unit_no ? "selected" : ""}>${isZh ? `第${un.unit_no}课：${un.title_zh}` : `Bài ${un.unit_no}: ${un.title_zh} — ${un.title_vi}`}</option>`
                  )
                  .join("")}
              </select>
            </div>
            ${
              uFilter > 0
                ? `<a href="#unit/${uFilter}/${skill}" class="btn btn-soft btn-sm">${Components.esc(I18N.t("open_in_book"))} →</a>`
                : `<a href="#curriculum" class="btn btn-soft btn-sm">📖 ${Components.esc(I18N.t("tab_chapters"))} →</a>`
            }
          </div>

          <div class="row-between">
            <div class="subtabs" role="tablist">${skillTabs}</div>
            ${
              skill === "writing"
                ? `<div class="subtabs">
                     <button type="button" class="subtab ${HSK4State.skillSubMode === "exam" ? "active" : ""}" data-submode="exam">${isZh ? `练习册 · 书写 (${data.stats.total_items}题)` : `Sách bài tập · Viết (${data.stats.total_items} câu)`}</button>
                     <button type="button" class="subtab ${HSK4State.skillSubMode === "stroke" ? "active" : ""}" data-submode="stroke">${isZh ? `生词笔顺 (${data.dynamic_drills.length}字)` : `Tập viết từ mới (${data.dynamic_drills.length} chữ)`}</button>
                   </div>`
                : ""
            }
          </div>

          <div id="skill-stage" class="focus-wrap" style="width:100%"></div>
        </div>
      `;

      document.getElementById("sk-unit-filter")?.addEventListener("change", (e) => {
        HSK4State.skillUnitFilter = Number(e.target.value);
        HSK4State.itemIdx = 0;
        HSK4State.drillIdx = 0;
        HSK4State.strokeIdx = 0;
        this.renderSkillsHub(skill);
      });

      main.querySelectorAll("[data-submode]").forEach((btn) => {
        btn.addEventListener("click", () => {
          HSK4State.skillSubMode = btn.dataset.submode;
          this.renderSkillsHub(skill);
        });
      });

      const stage = document.getElementById("skill-stage");
      if (skill === "listening") {
        this.renderWorkbookListeningStudio(stage, data.workbook_audio || [], HSK4State.skillUnitFilter);
      } else if (skill === "speaking") {
        this.renderMonologueStudio(stage, data.dynamic_drills || [], HSK4State.skillUnitFilter);
      } else if (skill === "reading") {
        this.renderWorkbookReadingStudio(stage, data.workbook_reading || [], HSK4State.skillUnitFilter);
      } else if (skill === "writing") {
        if (HSK4State.skillSubMode === "stroke") this.renderStrokePractice(stage, data.dynamic_drills);
        else this.renderWorkbookWritingStudio(stage, data.workbook_writing || [], HSK4State.skillUnitFilter);
      }
    } catch (e) {
      main.innerHTML = `<div class="card"><p style="color:var(--danger)">${Components.esc(e.message)}</p></div>`;
    }
  },

  renderListeningExam(stage, items, onNav = null) {
    if (!items.length) return;
    const item = items[HSK4State.itemIdx % items.length];
    const d = item.data;
    let answered = false;
    const uNo = Math.min(10, Math.max(1, item.unit_no || 1));
    const unitArt = `u${uNo}_${["","love","friends","interview","career","shopping","market","health","beauty","rainbow","happiness"][uNo]}`;

    const isZh = I18N.isZh();
    const draw = () => {
      const isTf = item.subtype === "tf";
      stage.innerHTML = `
        <div class="card stack-md">
          <div class="row-between">
            <div class="row" style="gap:6px">
              <span class="pill">${isZh ? `第${uNo}课` : `Bài ${uNo}`}</span>
              <span class="pill pill-primary">${Components.esc(I18N.cleanTitle(item.title))} (${(HSK4State.itemIdx % items.length) + 1}/${items.length})</span>
            </div>
            <div class="row">${Components.renderSpeedControls(AudioEngine.rate)}</div>
          </div>

          <div class="center stack-sm" style="padding:8px 0">
            <img src="${Illustrations.chapterMedia(uNo).img}" alt="" class="exercise-scene-photo-lg" loading="lazy" />
            <button type="button" class="btn-play-circle" id="btn-sk-listen" title="${I18N.t("listen_btn")}">${Icons.speaker}</button>
          </div>

          ${
            isTf
              ? `<div class="card-soft center stack-sm">
                   <div class="zh-sentence" style="font-size:24px">${Components.esc(d.statement_zh)}</div>
                   ${!isZh ? `<div style="font-size:13.5px; color:var(--text-muted)">${Components.esc(d.statement_vi)}</div>` : ""}
                 </div>
                 <div class="row center">
                   <button type="button" class="btn btn-secondary btn-lg" data-tf-ans="true">${isZh ? "✓ 对" : "✓ Đúng · 对"}</button>
                   <button type="button" class="btn btn-secondary btn-lg" data-tf-ans="false">${isZh ? "✕ 错" : "✕ Sai · 错"}</button>
                 </div>`
              : `<div class="card-soft">
                   <div style="font-family:var(--font-zh); font-size:22px; font-weight:700">${Components.esc(d.question_zh)}</div>
                   ${!isZh ? `<div style="font-size:13.5px; color:var(--text-muted)">${Components.esc(d.question_vi)}</div>` : ""}
                 </div>
                 <div class="stack-sm">
                   ${d.options.map((opt, i) => `<button type="button" class="btn btn-secondary" style="justify-content:flex-start; text-align:left" data-mcq-ans="${i}">${Components.esc(I18N.stripParenVi(opt))}</button>`).join("")}
                 </div>`
          }

          <div id="sk-fb"></div>

          <div class="row-between" style="padding-top:6px">
            <button type="button" class="btn btn-soft btn-sm" id="btn-sk-prev">${Components.esc(I18N.t("prev_btn"))}</button>
            <button type="button" class="btn btn-primary btn-sm" id="btn-sk-next">${Components.esc(I18N.t("next_btn"))}</button>
          </div>
        </div>
      `;

      document.getElementById("btn-sk-listen")?.addEventListener("click", () => {
        if (isTf) AudioEngine.speak(d.audio_zh, AudioEngine.rate);
        else AudioEngine.speak(d.turns.map((t) => t.zh).join(" 。 ") + " 。 " + d.question_zh, AudioEngine.rate);
      });
      stage.querySelectorAll("[data-speed]").forEach((b) => {
        b.addEventListener("click", () => { AudioEngine.rate = Number(b.dataset.speed); draw(); });
      });

      const showResult = (ok) => {
        answered = true;
        if (ok) item.completed = true;
        AudioEngine.chime(ok ? "ok" : "retry");
        CatStickers.pop(ok);
        API.logSkillAttempt({ skill: "listening", item_id: item.id, score: ok ? 100 : 40, is_correct: ok }).catch(() => {});
        const expText = isZh ? (d.explain_zh || "") : (d.explain_vi || "");
        const scriptHtml = isTf
          ? `<div><strong style="font-family:var(--font-zh); font-size:19px">${Components.esc(d.audio_zh)}</strong></div>${!isZh ? `<div style="color:var(--text-muted); font-size:13.5px">${Components.esc(d.audio_vi)}</div>` : `<div style="color:var(--text-muted); font-size:13.5px">${Components.esc(d.audio_py)}</div>`}`
          : d.turns.map((t) => `<div><strong>${isZh ? (t.speaker === "Nữ" ? "女" : "男") : Components.esc(t.speaker)}:</strong> <span style="font-family:var(--font-zh); font-size:18px">${Components.esc(t.zh)}</span> ${!isZh ? `<span style="color:var(--text-muted); font-size:13px">(${Components.esc(t.vi)})</span>` : ""}</div>`).join("");
        document.getElementById("sk-fb").innerHTML = `
          <div class="stack-sm">
            ${Illustrations.renderFeedbackMeme(ok, expText)}
            <div class="card-soft stack-sm">${scriptHtml}</div>
          </div>
        `;
      };

      stage.querySelectorAll("[data-tf-ans]").forEach((btn) => {
        btn.addEventListener("click", () => {
          if (answered) return;
          const ok = (btn.dataset.tfAns === "true") === d.is_true;
          btn.classList.add(ok ? "btn-sage" : "shake");
          showResult(ok);
        });
      });
      stage.querySelectorAll("[data-mcq-ans]").forEach((btn) => {
        btn.addEventListener("click", () => {
          if (answered) return;
          const ok = Number(btn.dataset.mcqAns) === d.correct_idx;
          btn.classList.add(ok ? "btn-sage" : "shake");
          showResult(ok);
        });
      });

      document.getElementById("btn-sk-prev")?.addEventListener("click", () => {
        HSK4State.itemIdx = (HSK4State.itemIdx - 1 + items.length) % items.length;
        if (onNav) onNav(); else this.renderListeningExam(stage, items);
      });
      document.getElementById("btn-sk-next")?.addEventListener("click", () => {
        HSK4State.itemIdx = (HSK4State.itemIdx + 1) % items.length;
        if (onNav) onNav(); else this.renderListeningExam(stage, items);
      });
    };
    draw();
  },

  renderListeningVocabDrill(stage, drills, onRefresh = null) {
    if (!drills.length) return;
    const isZh = I18N.isZh();
    const d = drills[HSK4State.drillIdx % drills.length];
    let done = false;

    stage.innerHTML = `
      <div class="card center stack-md">
        <div class="row-between" style="width:100%">
          <span class="pill pill-primary">${Components.esc(I18N.t("mode_vocab_listen"))} (${(HSK4State.drillIdx % drills.length) + 1}/${drills.length})</span>
          <button type="button" class="btn btn-soft btn-sm" id="btn-new-batch">↻ ${Components.esc(I18N.t("reset_btn"))}</button>
        </div>
        <button type="button" class="btn-play-circle" id="btn-drill-play">${Icons.speaker}</button>
        <div class="stack-sm" style="width:100%">
          ${d.options.map((o, i) => `<button type="button" class="btn btn-secondary" style="justify-content:flex-start; text-align:left" data-ld-opt="${i}">${i + 1}. ${isZh ? `<span style="font-family:var(--font-zh); font-size:21px; font-weight:700">${Components.esc(o.hanzi)}</span>` : Components.esc(o.meaning_vi)}</button>`).join("")}
        </div>
        <div id="ld-fb" style="width:100%"></div>
      </div>
    `;

    AudioEngine.speak(d.target_zh, AudioEngine.rate);
    document.getElementById("btn-drill-play")?.addEventListener("click", () => AudioEngine.speak(d.target_zh, AudioEngine.rate));
    document.getElementById("btn-new-batch")?.addEventListener("click", () => (onRefresh ? onRefresh() : this.renderSkillsHub("listening")));

    stage.querySelectorAll("[data-ld-opt]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (done) return;
        if (Number(btn.dataset.ldOpt) === d.correct_idx) {
          done = true; AudioEngine.chime("ok"); btn.classList.add("btn-sage");
          CatStickers.pop(true);
          API.logSkillAttempt({ skill: "listening", score: 100, is_correct: true }).catch(() => {});
          document.getElementById("ld-fb").innerHTML = `
            <div class="feedback-banner ok row-between">
              <span>✓ <strong style="font-family:var(--font-zh); font-size:20px">${Components.esc(d.target_zh)}</strong> (${Components.esc(d.target_py)}${!isZh && d.target_hv ? ` · ${Components.esc(d.target_hv)}` : ""})</span>
              <button type="button" class="btn btn-sage btn-sm" id="btn-ld-next">${Components.esc(I18N.t("next_btn"))}</button>
            </div>`;
          document.getElementById("btn-ld-next")?.addEventListener("click", () => { HSK4State.drillIdx++; this.renderListeningVocabDrill(stage, drills, onRefresh); });
        } else {
          AudioEngine.chime("retry"); btn.classList.add("shake"); CatStickers.pop(false); AudioEngine.speak(d.target_zh, 0.8);
        }
      });
    });
  },

  renderRubricCard(res, { headerActionsHtml = "", extraHtml = "" } = {}) {
    const isZh = I18N.isZh();
    const score = Number(res.total_score || 0);
    const grade = res.grade || { code: score >= 80 ? "A" : "B", label_vi: "Đạt", label_zh: "达标" };
    const tierCls = score >= 85 ? "high" : score >= 70 ? "good" : "retry";
    const advice = isZh ? (res.advice_zh || res.advice_vi || "") : (res.advice_vi || "");
    const strengths = isZh ? (res.strengths_zh || []) : (res.strengths_vi || []);
    const tips = isZh
      ? [...(res.tips_zh || []), ...(res.improvements_zh || [])]
      : [...(res.tips_vi || []), ...(res.improvements_vi || [])];
    const patterns = res.detected_patterns || [];
    const rubric = res.rubric || [];

    return `
      <div class="rubric-card">
        <div class="row-between">
          <div class="row" style="gap:10px">
            <strong style="font-size:28px; line-height:1; color:${score >= 70 ? "var(--sage)" : "var(--primary)"}">${score}<span style="font-size:14px; color:var(--text-muted); font-weight:600">/100</span></strong>
            <span class="grade-badge ${tierCls}">${Components.esc(grade.code)} · ${Components.esc(isZh ? grade.label_zh : grade.label_vi)}</span>
            ${res.pace_cps ? `<span class="pill" style="font-size:11.5px">${res.pace_cps} ${isZh ? "字/秒" : "chữ/giây"}</span>` : ""}
          </div>
          ${headerActionsHtml}
        </div>

        ${CatStickers.renderInlineBadge(score, advice)}

        ${
          rubric.length
            ? `<div class="rubric-grid">
                 ${rubric
                   .map((r) => {
                     const fillCls = r.score >= 82 ? "high" : r.score >= 68 ? "mid" : "low";
                     return `
                       <div class="rubric-item">
                         <div class="rubric-head">
                           <span>${Components.esc(isZh ? r.label_zh : r.label_vi)} <span style="opacity:0.65">(${r.weight}%)</span></span>
                           <strong style="color:var(--text-main)">${r.score}</strong>
                         </div>
                         <div class="rubric-track"><div class="rubric-fill ${fillCls}" style="width:${Math.max(4, Math.min(100, r.score))}%"></div></div>
                       </div>`;
                   })
                   .join("")}
               </div>`
            : ""
        }

        ${
          patterns.length
            ? `<div class="row" style="gap:6px">
                 <span style="font-size:12px; font-weight:700; color:var(--sage)">✨ ${isZh ? "识别到 HSK 4 句式：" : "Cấu trúc HSK 4 cộng điểm:"}</span>
                 ${patterns.map((p) => `<span class="pill pill-sage" style="font-size:12px">${Components.esc(p)}</span>`).join("")}
               </div>`
            : ""
        }

        ${extraHtml}

        ${
          strengths.length || tips.length
            ? `<div class="rubric-tips">
                 ${strengths.map((s) => `<div style="color:var(--sage); font-weight:600">✓ ${Components.esc(s)}</div>`).join("")}
                 ${tips.map((t) => `<div>💡 ${Components.esc(t)}</div>`).join("")}
               </div>`
            : ""
        }
      </div>
    `;
  },

  analyzeTianzigeCanvas(canvas, hanzi) {
    const N = 60;
    const scale = N / 240;

    // 1. Render clean reference Hanzi onto a 240x240 offscreen canvas matching .tianzige-guide
    const refCanvas = document.createElement("canvas");
    refCanvas.width = 240;
    refCanvas.height = 240;
    const rctx = refCanvas.getContext("2d");
    rctx.clearRect(0, 0, 240, 240);
    rctx.fillStyle = "#000000";
    rctx.font = '500 184px "Noto Sans SC", "Microsoft YaHei", sans-serif';
    rctx.textAlign = "center";
    rctx.textBaseline = "middle";
    rctx.fillText(hanzi, 120, 124);

    // 2. Downsample both user canvas and reference canvas to 60x60 binary masks
    const toMask = (srcCanvas) => {
      const small = document.createElement("canvas");
      small.width = N;
      small.height = N;
      const sctx = small.getContext("2d");
      sctx.drawImage(srcCanvas, 0, 0, N, N);
      const img = sctx.getImageData(0, 0, N, N).data;
      const mask = new Uint8Array(N * N);
      let count = 0, sumX = 0, sumY = 0, minX = N, maxX = -1, minY = N, maxY = -1;
      for (let y = 0; y < N; y++) {
        for (let x = 0; x < N; x++) {
          const a = img[(y * N + x) * 4 + 3];
          if (a > 28) {
            mask[y * N + x] = 1;
            count++;
            sumX += x; sumY += y;
            if (x < minX) minX = x;
            if (x > maxX) maxX = x;
            if (y < minY) minY = y;
            if (y > maxY) maxY = y;
          }
        }
      }
      const cx = count ? sumX / count : N / 2;
      const cy = count ? sumY / count : N / 2;
      const area = maxX >= minX && maxY >= minY ? (maxX - minX + 1) * (maxY - minY + 1) : 0;
      return { mask, count, cx, cy, area };
    };

    const user = toMask(canvas);
    const ref = toMask(refCanvas);
    if (user.count === 0 || ref.count === 0) {
      return { user_ink_pixels: 0, coverage_ratio: 0, precision_ratio: 0, center_offset_ratio: 1, size_ratio: 0, quadrant_hits: [0, 0, 0, 0] };
    }

    // Generous tolerance radius R=3 grid cells (= 12px on 240px canvas) so mouse/touch writing is fair!
    const R = 3;
    const hasNear = (mask, x, y) => {
      const y0 = Math.max(0, y - R), y1 = Math.min(N - 1, y + R);
      const x0 = Math.max(0, x - R), x1 = Math.min(N - 1, x + R);
      for (let yy = y0; yy <= y1; yy++) {
        const row = yy * N;
        for (let xx = x0; xx <= x1; xx++) {
          if (mask[row + xx]) return true;
        }
      }
      return false;
    };

    let coveredRef = 0;
    const qRef = [0, 0, 0, 0];
    const qHit = [0, 0, 0, 0];
    for (let y = 0; y < N; y++) {
      for (let x = 0; x < N; x++) {
        if (ref.mask[y * N + x]) {
          const qi = (y >= N / 2 ? 2 : 0) + (x >= N / 2 ? 1 : 0);
          qRef[qi]++;
          if (hasNear(user.mask, x, y)) {
            coveredRef++;
            qHit[qi]++;
          }
        }
      }
    }

    let preciseUser = 0;
    for (let y = 0; y < N; y++) {
      for (let x = 0; x < N; x++) {
        if (user.mask[y * N + x] && hasNear(ref.mask, x, y)) {
          preciseUser++;
        }
      }
    }

    const dx = (user.cx - ref.cx) / N;
    const dy = (user.cy - ref.cy) / N;
    const centerOffset = Math.min(1, Math.hypot(dx, dy));
    const sizeRatio = ref.area > 0 ? user.area / ref.area : 1;
    const quadrantHits = qRef.map((tot, i) => (tot >= 8 ? Number((qHit[i] / tot).toFixed(2)) : -1));

    return {
      user_ink_pixels: Math.round(user.count / (scale * scale)),
      coverage_ratio: Number((coveredRef / ref.count).toFixed(3)),
      precision_ratio: Number((preciseUser / user.count).toFixed(3)),
      center_offset_ratio: Number(centerOffset.toFixed(3)),
      size_ratio: Number(sizeRatio.toFixed(3)),
      quadrant_hits: quadrantHits,
    };
  },

  renderSpeakingSkill(stage, items, onNav = null) {
    if (!items.length) return;
    const item = items[HSK4State.itemIdx % items.length];
    const d = item.data;
    const uNo = Math.min(10, Math.max(1, item.unit_no || 1));
    const isRepeat = item.subtype === "repeat";
    let speechRes = null;
    const targetZh = isRepeat ? d.hanzi : d.sample_zh;
    const targetPy = isRepeat ? d.pinyin : d.sample_py;
    const tones = isRepeat ? String(d.tone_numbers || "1").split(",").map((x) => Number(x) || 5) : [1, 2, 3, 4];

    const isZh = I18N.isZh();
    const draw = () => {
      const charChipsHtml = speechRes && (speechRes.char_scores || []).length
        ? `<div class="stack-sm">
             <div style="font-size:12px; color:var(--text-muted)">${isZh ? "点击任意汉字听标准读音（绿=准确 · 黄=接近/微调声调 · 红=漏读/需重练）：" : "Chạm từng chữ để nghe mẫu (Xanh = chuẩn · Vàng = gần đúng/lệch nhẹ thanh · Đỏ = cần đọc rõ hơn):"}</div>
             <div class="row">${speechRes.char_scores.slice(0, 18).map((c) => `<button type="button" class="char-score-chip ${c.status}" data-speak-text="${Components.esc(c.char)}" title="${Components.esc(c.pinyin || "")}"><span style="font-family:var(--font-zh); font-size:20px">${Components.esc(c.char)}</span><span style="font-size:10.5px">${c.score}</span></button>`).join("")}</div>
           </div>`
        : "";

      stage.innerHTML = `
        <div class="card center stack-md">
          <div class="row-between" style="width:100%">
            <div class="row" style="gap:6px">
              <span class="pill">${isZh ? `第${uNo}课` : `Bài ${uNo}`}</span>
              <span class="pill pill-primary">${Components.esc(I18N.cleanTitle(item.title))} (${(HSK4State.itemIdx % items.length) + 1}/${items.length})</span>
            </div>
            <button type="button" class="btn btn-soft btn-sm" data-speak-text="${Components.esc(isRepeat ? d.hanzi : d.question_zh)}">${Icons.speaker} ${Components.esc(I18N.t("listen_btn"))}</button>
          </div>

          ${Illustrations.renderSpeakingMeme(uNo)}

          ${
            isRepeat
              ? `<div class="stack-sm center">
                   <div class="zh-sentence" style="font-size:30px; font-weight:700">${Components.esc(d.hanzi)}</div>
                   <div class="py-text">${Components.renderTonePinyin(d.pinyin, d.tone_numbers)}</div>
                   ${!isZh ? `<div style="font-size:14.5px; color:var(--text-muted)">${Components.esc(d.natural_vi)}</div><span class="pill">💡 ${Components.esc(d.tip_vi)}</span>` : `<span class="pill">💡 注意声调起伏与自然停顿</span>`}
                 </div>`
              : `<div class="card-soft stack-sm" style="width:100%; text-align:left">
                   <div class="zh-sentence" style="font-size:24px; font-weight:700">${Components.esc(d.question_zh)}</div>
                   <div class="py-text" style="font-size:15px">${Components.renderTonePinyin(d.question_py)}</div>
                   ${!isZh ? `<div style="font-size:14px; color:var(--text-muted)">${Components.esc(d.question_vi)}</div>` : ""}
                   <div class="row" style="margin-top:4px">${(d.keywords || []).map((kw) => `<span class="pill pill-primary">${Components.esc(I18N.stripParenVi(kw))}</span>`).join("")}</div>
                 </div>`
          }

          <button type="button" class="mic-btn ${SpeechRecorder.isRecording ? "recording" : ""}" id="btn-sk-mic" aria-label="Ghi âm">${SpeechRecorder.isRecording ? Icons.stop : Icons.mic}</button>
          <div class="vu-track"><div class="vu-fill" id="vu-fill"></div></div>
          <canvas id="pitch-canvas" class="pitch-canvas" width="540" height="120"></canvas>

          ${
            speechRes
              ? this.renderRubricCard(speechRes, {
                  headerActionsHtml: `<div class="row">
                    <button type="button" class="btn btn-sm btn-secondary" id="btn-sk-play-mine">▶ ${isZh ? "我的录音" : "Giọng bạn"}</button>
                    <button type="button" class="btn btn-sm btn-soft" data-speak-text="${Components.esc(targetZh)}">${Icons.speaker}</button>
                  </div>`,
                  extraHtml: charChipsHtml,
                })
              : ""
          }

          <details class="clean-details" style="width:100%; text-align:left">
            <summary>📏 ${isZh ? "查看口语公平评分标准" : "Xem bộ luật chấm điểm Nói (công bằng & chuẩn HSKK)"}</summary>
            <div class="card-soft stack-sm" style="margin-top:8px; font-size:13px; color:var(--text-muted)">
              ${
                isZh
                  ? `<div>• <strong>四大维度：</strong>${isRepeat ? "发音准确度 (35%) · 声调音高 (25%) · 完整度 (20%) · 流利语速 (20%)" : "主题关键词与关联词 (35%) · 表达展开度 (25%) · 声调语调 (20%) · 流利度 (20%)"}</div>
                     <div>• <strong>宽容机制：</strong>自动宽容同音字（如 他/她、的/得、在/再）及自然语气词；回答开放题时支持自由表达，不要求死背范例。</div>`
                  : `<div>• <strong>4 tiêu chí:</strong> ${isRepeat ? "Phát âm & Khớp âm (35%) · Thanh điệu (25%) · Độ đầy đủ (20%) · Trôi chảy & Nhịp (20%)" : "Từ khóa & Liên từ HSK 4 (35%) · Độ phát triển ý (25%) · Thanh điệu (20%) · Trôi chảy (20%)"}</div>
                     <div>• <strong>Chấm mở & không gò bó:</strong> Tự động khoan dung chữ đồng âm (他/她, 的/得, 在/再), cho điểm trung gian (màu vàng) khi lệch nhẹ thanh điệu, và không bắt học thuộc lòng câu mẫu ở phần Hỏi–Đáp mở!</div>`
              }
            </div>
          </details>

          ${
            !isRepeat
              ? `<details class="clean-details" style="width:100%">
                   <summary>▸ ${isZh ? "查看参考范例" : "Xem câu trả lời mẫu"}</summary>
                   <div class="card-soft stack-sm" style="margin-top:10px">
                     <div class="row-between">
                       <strong style="font-family:var(--font-zh); font-size:20px">${Components.esc(d.sample_zh)}</strong>
                       <button type="button" class="btn btn-sm btn-soft" data-speak-text="${Components.esc(d.sample_zh)}">${Icons.speaker}</button>
                     </div>
                     <div style="font-size:13.5px; color:var(--text-muted)">${Components.esc(isZh ? d.sample_py : d.sample_vi)}</div>
                   </div>
                 </details>`
              : ""
          }

          ${
            items.length > 1
              ? `<div class="row-between" style="width:100%">
                   <button type="button" class="btn btn-soft btn-sm" id="btn-sk-prev">${Components.esc(I18N.t("prev_btn"))}</button>
                   <button type="button" class="btn btn-primary btn-sm" id="btn-sk-next">${Components.esc(I18N.t("next_btn"))}</button>
                 </div>`
              : ""
          }
        </div>
      `;

      Components.drawPitchComparison(document.getElementById("pitch-canvas"), SpeechRecorder.pitchPoints, tones);
      document.getElementById("btn-sk-play-mine")?.addEventListener("click", () => { if (!SpeechRecorder.playUserAudio()) toast(isZh ? "暂无录音。" : "Chưa có bản ghi tạm."); });

      const onDone = async (rec) => {
        try {
          speechRes = await API.scoreSpeech({
            target_hanzi: targetZh,
            target_pinyin: targetPy,
            recognized_text: rec.recognizedText,
            pitch_score: rec.pitchScore,
            duration_ms: rec.durationMs,
            mode: isRepeat ? "repeat" : "qa",
            keywords: d.keywords || [],
          });
          if (speechRes.passed) item.completed = true;
          CatStickers.pop(speechRes.total_score);
          if (typeof SecretHints !== "undefined" && SecretHints.trackSkill) SecretHints.trackSkill("speaking");
          API.logSkillAttempt({ skill: "speaking", item_id: item.id, score: speechRes.total_score, is_correct: speechRes.passed }).catch(() => {});
        } catch (_) {}
        draw();
      };

      document.getElementById("btn-sk-mic")?.addEventListener("click", async () => {
        if (SpeechRecorder.isRecording) { SpeechRecorder.stop(onDone); return; }
        try {
          await SpeechRecorder.start({
            onVolume: (pct) => { const el = document.getElementById("vu-fill"); if (el) el.style.width = `${pct}%`; },
            onPitchUpdate: (pts) => Components.drawPitchComparison(document.getElementById("pitch-canvas"), pts, tones),
            onStop: onDone,
          });
          draw();
        } catch (_) { toast(isZh ? "请先允许浏览器使用麦克风！" : "Chưa cấp quyền micro!"); }
      });

      document.getElementById("btn-sk-prev")?.addEventListener("click", () => {
        SpeechRecorder.pitchPoints = []; HSK4State.itemIdx = (HSK4State.itemIdx - 1 + items.length) % items.length;
        if (onNav) onNav(); else this.renderSpeakingSkill(stage, items);
      });
      document.getElementById("btn-sk-next")?.addEventListener("click", () => {
        SpeechRecorder.pitchPoints = []; HSK4State.itemIdx = (HSK4State.itemIdx + 1) % items.length;
        if (onNav) onNav(); else this.renderSpeakingSkill(stage, items);
      });
    };
    draw();
  },

  renderReadingSkill(stage, items, onNav = null) {
    if (!items.length) return;
    const item = items[HSK4State.itemIdx % items.length];
    const d = item.data;
    let pickedOrder = [];
    let answered = false;
    const uNo = Math.min(10, Math.max(1, item.unit_no || 1));
    const unitArt = `u${uNo}_${["","love","friends","interview","career","shopping","market","health","beauty","rainbow","happiness"][uNo]}`;

    const makeClickableZh = (text) =>
      Array.from(text || "").map((ch) => (/[\u4e00-\u9fff]/.test(ch) ? `<span class="tap-char" data-lookup-zh="${ch}">${ch}</span>` : Components.esc(ch))).join("");

    const isZh = I18N.isZh();
    const draw = () => {
      let bodyHtml = "";
      if (item.subtype === "fill_blank") {
        bodyHtml = `
          <div class="exercise-art-banner">
            <img src="${Illustrations.chapterMedia(uNo).img}" alt="" class="exercise-scene-photo" loading="lazy" />
            <div>
              <div class="zh-sentence" style="font-size:24px">${makeClickableZh(d.sentence_zh)}</div>
              ${!isZh ? `<div style="font-size:13.5px; color:var(--text-muted)">${Components.esc(d.sentence_vi)}</div>` : ""}
            </div>
          </div>
          <div class="pic-options">
            ${d.options.map((o, i) => `<button type="button" class="pic-option" data-rd-opt="${i}" style="padding:14px"><span style="font-family:var(--font-zh); font-size:26px; font-weight:700">${Components.esc(o.zh)}</span><span style="font-size:13.5px; font-weight:600; color:var(--text-muted)">${Components.esc(o.py)}${!isZh ? ` · ${Components.esc(o.hv)}` : ""}</span></button>`).join("")}
          </div>
        `;
      } else if (item.subtype === "order_abc") {
        bodyHtml = `
          <div class="row-between">
            <span style="font-size:14px; font-weight:600">${isZh ? "按逻辑顺序依次点击 A / B / C：" : "Chạm lần lượt 3 câu theo thứ tự logic:"}</span>
            <span class="pill pill-primary">${pickedOrder.join(" → ") || "—"}</span>
          </div>
          <div class="stack-sm">
            ${["A", "B", "C"].map((k) => {
              const s = d.sentences[k];
              const isPicked = pickedOrder.includes(k);
              return `<button type="button" class="abc-card ${isPicked ? "picked" : ""}" data-abc-pick="${k}" ${isPicked || answered ? "disabled" : ""}><span class="abc-badge">${k}</span><div><div style="font-family:var(--font-zh); font-size:20px; font-weight:600">${Components.esc(s.zh)}</div><div style="font-size:13px; color:var(--text-muted)">${Components.esc(s.py)}</div></div></button>`;
            }).join("")}
          </div>
          <div><button type="button" class="btn btn-soft btn-sm" id="btn-abc-reset">${Components.esc(I18N.t("reset_btn"))}</button></div>
        `;
      } else {
        bodyHtml = `
          <div class="exercise-art-banner">
            <img src="${Illustrations.chapterMedia(uNo).img}" alt="" class="exercise-scene-photo" loading="lazy" />
            <div>
              <div style="font-size:12px; color:var(--primary); font-weight:700">💡 ${isZh ? "选中任意汉字即可弹出翻译" : "Chạm bất kỳ chữ Hán nào để tra từ ngay"}</div>
              <div class="zh-sentence" style="font-size:22px; line-height:1.7">${makeClickableZh(d.passage_zh)}</div>
            </div>
          </div>
          <div style="font-family:var(--font-zh); font-size:20px; font-weight:700">${Components.esc(d.question_zh)}</div>
          <div class="stack-sm">${d.options.map((o, i) => `<button type="button" class="btn btn-secondary" style="justify-content:flex-start; text-align:left" data-rd-opt="${i}">${Components.esc(I18N.stripParenVi(o))}</button>`).join("")}</div>
        `;
      }

      stage.innerHTML = `
        <div class="card stack-md">
          <div class="row-between">
            <div class="row" style="gap:6px">
              <span class="pill">${isZh ? `第${uNo}课` : `Bài ${uNo}`}</span>
              <span class="pill pill-primary">${Components.esc(I18N.cleanTitle(item.title))} (${(HSK4State.itemIdx % items.length) + 1}/${items.length})</span>
            </div>
            ${item.completed ? `<span class="pill pill-sage">✓</span>` : ""}
          </div>
          ${bodyHtml}
          <div id="rd-fb"></div>
          <div class="row-between">
            <button type="button" class="btn btn-soft btn-sm" id="btn-sk-prev">${Components.esc(I18N.t("prev_btn"))}</button>
            <button type="button" class="btn btn-primary btn-sm" id="btn-sk-next">${Components.esc(I18N.t("next_btn"))}</button>
          </div>
        </div>
      `;

      stage.querySelectorAll("[data-lookup-zh]").forEach((el) => el.addEventListener("click", (e) => { e.stopPropagation(); Components.openDictPopover(el.dataset.lookupZh, el); }));

      stage.querySelectorAll("[data-rd-opt]").forEach((btn) => {
        btn.addEventListener("click", () => {
          if (answered) return;
          answered = true;
          const ok = Number(btn.dataset.rdOpt) === d.correct_idx;
          if (ok) item.completed = true;
          AudioEngine.chime(ok ? "ok" : "retry");
          CatStickers.pop(ok);
          btn.classList.add(ok ? "correct" : "wrong", ok ? "btn-sage" : "shake");
          API.logSkillAttempt({ skill: "reading", item_id: item.id, score: ok ? 100 : 40, is_correct: ok }).catch(() => {});
          const expText = isZh ? (d.explain_zh || "") : (d.explain_vi || "");
          document.getElementById("rd-fb").innerHTML = `
            ${Illustrations.renderFeedbackMeme(ok, expText)}
            ${!isZh && d.passage_vi ? `<div class="card-soft" style="margin-top:8px; font-size:14px">${Components.esc(d.passage_vi)}</div>` : ""}
          `;
        });
      });

      stage.querySelectorAll("[data-abc-pick]").forEach((btn) => {
        btn.addEventListener("click", () => {
          if (answered) return;
          pickedOrder.push(btn.dataset.abcPick);
          if (pickedOrder.length === 3) {
            answered = true;
            const joined = pickedOrder.join("");
            const ok = joined === d.correct_order;
            if (ok) item.completed = true;
            AudioEngine.chime(ok ? "ok" : "retry");
            CatStickers.pop(ok);
            API.logSkillAttempt({ skill: "reading", item_id: item.id, score: ok ? 100 : 40, is_correct: ok }).catch(() => {});
            const expText = isZh ? (d.explain_zh || "") : (d.explain_vi || "");
            draw();
            document.getElementById("rd-fb").innerHTML = Illustrations.renderFeedbackMeme(ok, `${ok ? "" : `${d.correct_order} · `}${expText}`);
          } else draw();
        });
      });

      document.getElementById("btn-abc-reset")?.addEventListener("click", () => { pickedOrder = []; answered = false; draw(); });
      document.getElementById("btn-sk-prev")?.addEventListener("click", () => {
        HSK4State.itemIdx = (HSK4State.itemIdx - 1 + items.length) % items.length;
        if (onNav) onNav(); else this.renderReadingSkill(stage, items);
      });
      document.getElementById("btn-sk-next")?.addEventListener("click", () => {
        HSK4State.itemIdx = (HSK4State.itemIdx + 1) % items.length;
        if (onNav) onNav(); else this.renderReadingSkill(stage, items);
      });
    };
    draw();
  },

  renderWritingExam(stage, items, onNav = null) {
    if (!items.length) return;
    const isZh = I18N.isZh();
    const item = items[HSK4State.itemIdx % items.length];
    const d = item.data;
    const uNo = Math.min(10, Math.max(1, item.unit_no || 1));

    if (item.subtype === "unscramble") {
      const slots = d.slots || [];
      const bank = slots.map((s, i) => ({ ...s, origIdx: i })).sort((a, b) => a.expected_zh.localeCompare(b.expected_zh));
      const placed = new Array(slots.length).fill(null);
      let solved = false, errIdx = -1, hint = "";

      const draw = () => {
        const used = new Set(placed.filter(Boolean).map((x) => x.origIdx));
        stage.innerHTML = `
          <div class="card stack-md center">
            <div class="row-between" style="width:100%">
              <div class="row" style="gap:6px">
                <span class="pill">${isZh ? `第${uNo}课` : `Bài ${uNo}`}</span>
                <span class="pill pill-primary">${Components.esc(I18N.cleanTitle(item.title))} (${(HSK4State.itemIdx % items.length) + 1}/${items.length})</span>
              </div>
              <button type="button" class="btn btn-soft btn-sm" id="btn-w-reset">${Components.esc(I18N.t("reset_btn"))}</button>
            </div>
            ${!isZh ? `<h3 style="margin:4px 0">"${Components.esc(d.prompt_vi)}"</h3>` : `<h3 style="margin:4px 0">请将下面的词语按正确语序连成句子</h3>`}
            <div class="slots-row">
              ${slots.map((sl, idx) => {
                const p = placed[idx];
                return `<button type="button" class="order-slot role-${sl.role} ${p ? "filled" : ""} ${errIdx === idx ? "shake" : ""}" data-w-clear="${idx}"><span class="chunk-role-tag">${Components.esc(I18N.role(sl.role, sl.label))}</span>${p ? `<span class="chunk-zh" style="font-size:22px">${Components.esc(p.expected_zh)}</span>` : `<span style="color:var(--text-soft)">+</span>`}</button>`;
              }).join("")}
            </div>
            <div class="row center">${bank.map((b) => `<button type="button" class="btn btn-secondary" data-w-pick="${b.origIdx}" ${used.has(b.origIdx) ? "disabled" : ""}><span style="font-family:var(--font-zh); font-size:20px">${Components.esc(b.expected_zh)}</span></button>`).join("")}</div>
            ${hint ? Illustrations.renderFeedbackMeme(false, hint) : ""}
            ${solved ? Illustrations.renderFeedbackMeme(true, "") : `<button type="button" class="btn btn-primary" id="btn-w-check" ${placed.some((x) => !x) ? "disabled" : ""}>${Components.esc(I18N.t("check_btn"))}</button>`}
            ${
              items.length > 1
                ? `<div class="row-between" style="width:100%"><button type="button" class="btn btn-soft btn-sm" id="btn-sk-prev">${Components.esc(I18N.t("prev_btn"))}</button><button type="button" class="btn btn-primary btn-sm" id="btn-sk-next">${Components.esc(I18N.t("next_btn"))}</button></div>`
                : ""
            }
          </div>
        `;
        stage.querySelectorAll("[data-w-pick]").forEach((btn) => btn.addEventListener("click", () => {
          const b = bank.find((x) => x.origIdx === Number(btn.dataset.wPick));
          const empty = placed.findIndex((x) => x === null);
          if (empty !== -1 && b) { placed[empty] = b; errIdx = -1; AudioEngine.speak(b.expected_zh); draw(); }
        }));
        stage.querySelectorAll("[data-w-clear]").forEach((btn) => btn.addEventListener("click", () => { if (!solved) { placed[Number(btn.dataset.wClear)] = null; errIdx = -1; draw(); } }));
        document.getElementById("btn-w-reset")?.addEventListener("click", () => { placed.fill(null); hint = ""; errIdx = -1; draw(); });
        document.getElementById("btn-w-check")?.addEventListener("click", () => {
          const bad = slots.findIndex((sl, i) => !placed[i] || placed[i].expected_zh !== sl.expected_zh);
          if (bad === -1) { solved = true; item.completed = true; hint = ""; AudioEngine.chime("ok"); CatStickers.pop(true); AudioEngine.speak(slots.map((s) => s.expected_zh).join("")); API.logSkillAttempt({ skill: "writing", item_id: item.id, score: 100, is_correct: true }).catch(() => {}); }
          else { AudioEngine.chime("retry"); CatStickers.pop(false); errIdx = bad; hint = isZh ? (d.rule_hint_zh || "请检查词语语序与语法结构。") : d.rule_hint; }
          draw();
        });
        document.getElementById("btn-sk-prev")?.addEventListener("click", () => {
          HSK4State.itemIdx = (HSK4State.itemIdx - 1 + items.length) % items.length;
          if (onNav) onNav(); else this.renderWritingExam(stage, items);
        });
        document.getElementById("btn-sk-next")?.addEventListener("click", () => {
          HSK4State.itemIdx = (HSK4State.itemIdx + 1) % items.length;
          if (onNav) onNav(); else this.renderWritingExam(stage, items);
        });
      };
      draw();
      return;
    }

    stage.innerHTML = `
      <div class="card stack-md">
        <div class="row-between">
          <div class="row" style="gap:6px">
            <span class="pill">${isZh ? `第${uNo}课` : `Bài ${uNo}`}</span>
            <span class="pill pill-primary">${Components.esc(I18N.cleanTitle(item.title))} (${(HSK4State.itemIdx % items.length) + 1}/${items.length})</span>
          </div>
          ${!isZh ? `<span class="pill">${Components.esc(d.han_viet)}</span>` : `<span class="pill">HSK 4</span>`}
        </div>
        <div class="exercise-art-banner">
          <img src="${Illustrations.chapterMedia(uNo).img}" alt="" class="exercise-scene-photo" loading="lazy" />
          <div style="flex:1">
            <span class="zh-sentence" style="font-size:34px; font-weight:700">${Components.esc(d.keyword)}</span>
            <span class="py-text" style="margin-left:8px">${Components.renderTonePinyin(d.pinyin)}</span>
            ${!isZh ? `<div style="font-size:14px; color:var(--text-muted); margin-top:2px">${Components.esc(d.meaning_vi)}</div>` : ""}
          </div>
          <button type="button" class="btn btn-soft btn-icon" data-speak-text="${Components.esc(d.keyword)}">${Icons.speaker}</button>
        </div>
        ${!isZh ? `<div style="font-size:14px; color:var(--text-muted)">${Components.esc(d.context_vi)}</div>` : `<div style="font-size:14px; color:var(--text-muted)">${Components.esc(d.context_zh || "请使用上面的重点词语造一个完整通顺的句子。")}</div>`}
        <textarea class="textarea" id="w-sentence-input" rows="2" placeholder="${isZh ? `用“${d.keyword}”造一个完整的句子...` : `Gõ câu tiếng Trung có chứa từ '${d.keyword}'...`}"></textarea>
        <div class="row-between">
          <button type="button" class="btn btn-primary" id="btn-w-eval">✨ ${isZh ? "智能批改打分" : "Chấm điểm câu viết"}</button>
          <span style="font-size:12px; color:var(--text-soft)">${isZh ? "支持自由造句 · 识别离合词与 HSK 4 句式" : "Chấm mở 4 tiêu chí · Không gò bó theo câu mẫu"}</span>
        </div>
        <div id="w-eval-fb"></div>
        <details class="clean-details" style="width:100%">
          <summary>📏 ${isZh ? "查看造句评分标准" : "Xem bộ luật chấm điểm Đặt câu HSK 4"}</summary>
          <div class="card-soft stack-sm" style="margin-top:8px; font-size:13px; color:var(--text-muted)">
            ${
              isZh
                ? `<div>• <strong>四大维度：</strong>重点词语 (30%，支持离合词) · 语法与 HSK 4 句式 (30%) · 词汇丰富度 (25%) · 标点书写 (15%，轻微漏标点不扣重分)。</div>`
                : `<div>• <strong>4 tiêu chí:</strong> Từ khóa trọng tâm (30%, nhận diện cả ly hợp từ 离合词) · Cấu trúc & Ngữ pháp HSK 4 (30%) · Độ phong phú từ vựng (25%) · Dấu câu & trình bày (15%, quên dấu chấm chỉ nhắc nhẹ không trừ nặng).</div>`
            }
          </div>
        </details>
        <div class="row-between">
          <button type="button" class="btn btn-soft btn-sm" id="btn-sk-prev">${Components.esc(I18N.t("prev_btn"))}</button>
          <button type="button" class="btn btn-primary btn-sm" id="btn-sk-next">${Components.esc(I18N.t("next_btn"))}</button>
        </div>
      </div>
    `;

    document.getElementById("btn-w-eval")?.addEventListener("click", async () => {
      const val = (document.getElementById("w-sentence-input").value || "").trim();
      const btn = document.getElementById("btn-w-eval");
      btn.disabled = true;
      try {
        const res = await API.scoreWriting({
          kind: "sentence",
          item_id: item.id,
          text: val,
          keyword: d.keyword,
          samples: d.samples || [],
        });
        AudioEngine.chime(res.passed ? "ok" : "retry");
        CatStickers.pop(res.total_score);
        if (typeof SecretHints !== "undefined" && SecretHints.trackStroke) SecretHints.trackStroke(res.total_score, ch.hanzi);
        if (res.passed) item.completed = true;
        const samplesHtml = (d.samples || []).map((s) => `<div class="row-between"><div><strong style="font-family:var(--font-zh); font-size:19px">${Components.esc(s.zh)}</strong><div style="font-size:13px; color:var(--text-muted)">${Components.esc(isZh ? s.py : s.vi)}</div></div><button type="button" class="btn btn-soft btn-sm" data-speak-text="${Components.esc(s.zh)}">${Icons.speaker}</button></div>`).join("");
        document.getElementById("w-eval-fb").innerHTML = `
          <div class="stack-sm">
            ${this.renderRubricCard(res)}
            <details class="clean-details" open>
              <summary>▸ ${isZh ? "参考范例" : "Câu mẫu tham khảo"}</summary>
              <div class="card-soft stack-sm" style="margin-top:8px">${samplesHtml}</div>
            </details>
          </div>`;
      } catch (e) {
        toast(e.message);
      } finally {
        btn.disabled = false;
      }
    });
    document.getElementById("btn-sk-prev")?.addEventListener("click", () => {
      HSK4State.itemIdx = (HSK4State.itemIdx - 1 + items.length) % items.length;
      if (onNav) onNav(); else this.renderWritingExam(stage, items);
    });
    document.getElementById("btn-sk-next")?.addEventListener("click", () => {
      HSK4State.itemIdx = (HSK4State.itemIdx + 1) % items.length;
      if (onNav) onNav(); else this.renderWritingExam(stage, items);
    });
  },

  _strokeCache: null,
  _extraRuleChar: null,

  async loadStrokeData() {
    if (this._strokeCache) return this._strokeCache;
    try {
      const res = await fetch("/static/data/strokes.json");
      if (res.ok) {
        this._strokeCache = await res.json();
        return this._strokeCache;
      }
    } catch (_) {}
    this._strokeCache = {};
    return this._strokeCache;
  },

  _strokeRulesList() {
    return [
      { id: "r1", sample: "十", py: "shí", zhTitle: "1. 先横后竖", viTitle: "1. Ngang trước, sổ sau", zhDesc: "交叉笔画先写横（一）再写竖（丨）", viDesc: "Khi nét ngang và nét sổ cắt nhau: viết nét ngang (一) trước, nét sổ (丨) sau." },
      { id: "r2", sample: "人", py: "rén", zhTitle: "2. 先撇后捺", viTitle: "2. Phẩy trước, mác sau", zhDesc: "先写向左下的撇（丿），再写向右下的捺（㇏）", viDesc: "Viết nét phẩy (丿) xuống trái trước, rồi mới kéo nét mác (㇏) xuống phải." },
      { id: "r3", sample: "三", py: "sān", zhTitle: "3. 从上到下", viTitle: "3. Từ trên xuống dưới", zhDesc: "上下结构汉字按从顶到底依次书写", viDesc: "Các nét xếp tầng từ trên xuống viết tuần tự từ cao xuống thấp." },
      { id: "r4", sample: "好", py: "hǎo", zhTitle: "4. 从左到右", viTitle: "4. Từ trái sang phải", zhDesc: "左右结构先写左边偏旁（女）再写右边（子）", viDesc: "Chữ ghép trái–phải viết bộ bên trái (女) xong rồi mới qua bộ phải (子)." },
      { id: "r5", sample: "问", py: "wèn", zhTitle: "5. 先外后内", viTitle: "5. Ngoài trước, trong sau", zhDesc: "半包围结构先写外框（门）再写里面（口）", viDesc: "Chữ bao nửa: viết khung bên ngoài (门) trước rồi mới điền phần lõi (口)." },
      { id: "r6", sample: "国", py: "guó", zhTitle: "6. 先外后内再封口", viTitle: "6. Vào nhà rồi mới đóng cửa", zhDesc: "全包围先写外框三边，写完内部（玉）再封底横", viDesc: "Khung kín: viết 3 mặt ngoài, viết xong phần ruột (玉) mới đóng nét đáy!" },
      { id: "r7", sample: "小", py: "xiǎo", zhTitle: "7. 先中间后两边", viTitle: "7. Giữa trước, hai bên sau", zhDesc: "对称汉字先写中间竖钩，再写左右两点", viDesc: "Chữ đối xứng: viết trục giữa trước rồi mới viết 2 nét cánh trái–phải." },
    ];
  },

  _describeMedianStroke(pts) {
    if (!pts || pts.length < 2) {
      return { vi: "Chấm / Nét ngắn", zh: "点画", dirVi: "chạm nhẹ xuống", dirZh: "向右下顿笔" };
    }
    const p0 = pts[0], p1 = pts[pts.length - 1];
    const dx = p1[0] - p0[0];
    const dy = p1[1] - p0[1]; // NOTE: Make Me a Hanzi Y points UPWARD (+dy = up, -dy = down)
    const len = Math.hypot(dx, dy) || 1;
    let bent = false;
    if (pts.length >= 3) {
      const mid = pts[Math.floor(pts.length / 2)];
      const vx1 = mid[0] - p0[0], vy1 = mid[1] - p0[1];
      const vx2 = p1[0] - mid[0], vy2 = p1[1] - mid[1];
      const d1 = Math.hypot(vx1, vy1) || 1, d2 = Math.hypot(vx2, vy2) || 1;
      const cosTurn = (vx1 * vx2 + vy1 * vy2) / (d1 * d2);
      if (cosTurn < 0.35 && d1 > 55 && d2 > 55) bent = true;
    }
    if (bent) {
      return {
        vi: dx >= 0 && dy < 0 ? "Nét Gập / Móc (折 / 钩)" : "Nét Cong / Móc (弯钩)",
        zh: "折笔 / 钩画（一笔连写不抬笔）",
        dirVi: "kéo liền 1 mạch không nhấc bút",
        dirZh: "一笔连写不抬笔",
      };
    }
    const absX = Math.abs(dx), absY = Math.abs(dy);
    if (absX > absY * 2.1 && dx > 0) {
      return { vi: "Nét Ngang (横 一)", zh: "横（一）", dirVi: "trái → phải", dirZh: "从左到右" };
    }
    if (absY > absX * 2.1 && dy < 0) {
      return { vi: "Nét Sổ (竖 丨)", zh: "竖（丨）", dirVi: "trên → dưới", dirZh: "从上到下" };
    }
    if (dx < -15 && dy < -15) {
      return { vi: "Nét Phẩy (撇 丿)", zh: "撇（丿）", dirVi: "trên phải ↙ dưới trái", dirZh: "从右上撇向左下" };
    }
    if (dx > 15 && dy < -15) {
      return len < 190
        ? { vi: "Nét Chấm (点 丶)", zh: "点（丶）", dirVi: "trên trái ↘ dưới phải", dirZh: "从左上轻顿向右下" }
        : { vi: "Nét Mác (捺 ㇏)", zh: "捺（㇏）", dirVi: "trên trái ↘ dưới phải", dirZh: "从左上行笔至右下" };
    }
    if (dx > 15 && dy >= 0) {
      return { vi: "Nét Hất (提 ㇀)", zh: "提（㇀）", dirVi: "dưới trái ↗ trên phải", dirZh: "从左下挑向右上" };
    }
    return { vi: "Nét cơ bản", zh: "基本笔画", dirVi: "theo nét mẫu", dirZh: "按示范方向书写" };
  },

  async renderStrokePractice(stage, chars) {
    if (!chars || !chars.length) return;
    const isZh = I18N.isZh();
    const strokeDb = await this.loadStrokeData();
    const baseCh = chars[HSK4State.strokeIdx % chars.length];
    const ch = this._extraRuleChar || baseCh;
    const sd = strokeDb[ch.hanzi] || null;
    const hasStrokeData = Boolean(sd && Array.isArray(sd.s) && sd.s.length > 0);
    const rules = this._strokeRulesList();

    // Scale constants for 320x320 田字格: Make Me a Hanzi X:[0..1024], Y:[-124..900] (top=900 -> 0px, bottom=-124 -> 320px)
    const PAD_SZ = 320;
    const S = PAD_SZ / 1024; // 0.3125
    const TOP_PX = 900 * S; // 281.25

    const totalStrokes = hasStrokeData ? sd.s.length : 0;
    const userStrokes = []; // Freehand strokes kept on canvas: [{ pts: [{x,y}], gPts: [{x,y}] }]
    let showGuide = true;
    let hintUses = 0;
    let isAnimating = false;
    let animRaf = null;
    let animPauseTimer = null;

    const renderRulesDetails = () => `
      <details class="clean-details" style="width:100%; text-align:left">
        <summary>📐 ${Components.esc(I18N.t("mode_stroke_rules"))} (${isZh ? "点击示例汉字直接练习" : "Bấm chữ mẫu để viết thử ngay"})</summary>
        <div class="stroke-rules-grid">
          ${rules
            .map(
              (r) => `
              <div class="stroke-rule-item">
                <div class="row-between">
                  <span class="stroke-rule-title">${Components.esc(isZh ? r.zhTitle : r.viTitle)}</span>
                  <button type="button" class="stroke-char-pill" data-rule-char="${Components.esc(r.sample)}" data-rule-py="${Components.esc(r.py)}">${Components.esc(r.sample)}</button>
                </div>
                <div style="font-size:12.5px; color:var(--text-muted)">${Components.esc(isZh ? r.zhDesc : r.viDesc)}</div>
              </div>`
            )
            .join("")}
        </div>
      </details>
    `;

    const buildIdleGuide = (actx, pathObjs) => {
      actx.setTransform(1, 0, 0, 1, 0, 0);
      actx.clearRect(0, 0, PAD_SZ, PAD_SZ);
      if (!hasStrokeData || !showGuide) return;
      actx.save();
      actx.setTransform(S, 0, 0, -S, 0, TOP_PX);
      actx.fillStyle = "rgba(148, 163, 184, 0.20)";
      for (const p2d of pathObjs) actx.fill(p2d);
      actx.restore();
    };

    const defaultHint = hasStrokeData
      ? (isZh
          ? `自由手写模式：请自己一笔一画写完 ${totalStrokes} 笔（不会自动补全笔画；点“看笔顺动画”可慢速看书写过程）`
          : `Chế độ Viết tự do (không tự điền nét): hãy tự tay viết đủ ${totalStrokes} nét, hoặc bấm “Xem mẫu viết từng nét”`)
      : (isZh ? "请在田字格内自由写完整个汉字，再点击评分。" : "Hãy viết hoàn chỉnh chữ Hán vào khung 田字格 rồi bấm Chấm điểm.");

    stage.innerHTML = `
      <div class="card center stack-md">
        <div class="row-between" style="width:100%; flex-wrap:wrap; gap:6px">
          <div class="row" style="gap:6px">
            <span class="pill pill-primary">${Components.esc(I18N.t("mode_stroke_write"))} (${this._extraRuleChar ? (isZh ? "规则示例" : "Mẫu quy tắc") : `${(HSK4State.strokeIdx % chars.length) + 1}/${chars.length}`})</span>
            ${hasStrokeData ? `<span class="pill pill-sage" id="tz-stroke-counter">0 / ${totalStrokes} ${isZh ? "笔" : "nét đã viết"}</span>` : ""}
          </div>
          ${ch.radical ? `<span class="pill">${!isZh && ch.han_viet ? `${Components.esc(ch.han_viet)} · ` : ""}部首 ${Components.esc(ch.radical)}</span>` : ""}
        </div>

        <div class="row center" style="gap:10px">
          <span style="display:inline-grid; place-items:center; width:40px; height:40px; border-radius:10px; border:1px solid var(--border); background:var(--bg-canvas); font-family:var(--font-zh); font-size:25px; font-weight:700">${Components.esc(ch.hanzi)}</span>
          <strong style="font-size:21px">${Components.renderTonePinyin(ch.pinyin || "", ch.tone_numbers)}</strong>
          ${!isZh && ch.meaning_vi ? `<span style="color:var(--text-muted)">· ${Components.esc(ch.meaning_vi)}</span>` : ""}
          <button type="button" class="btn btn-soft btn-sm" data-speak-text="${Components.esc(ch.hanzi)}">${Icons.speaker}</button>
        </div>

        <div id="tz-live-hint" class="stroke-live-hint">${Components.esc(defaultHint)}</div>

        <div class="tianzige-wrap">
          <div class="tianzige-grid"></div>
          ${
            hasStrokeData
              ? `<canvas id="tz-anim-canvas" class="tz-anim-canvas" width="${PAD_SZ}" height="${PAD_SZ}" aria-hidden="true"></canvas>`
              : `<div class="tianzige-guide" id="tz-fallback-guide">${Components.esc(ch.hanzi)}</div>`
          }
          <canvas id="tianzige-canvas" class="tianzige-canvas" width="${PAD_SZ}" height="${PAD_SZ}"></canvas>
        </div>

        <div class="row center" style="flex-wrap:wrap; gap:8px">
          ${hasStrokeData ? `<button type="button" class="btn btn-secondary btn-sm" id="btn-tz-anim">▶ ${isZh ? "慢速看书写示范" : "Xem mẫu viết từng nét"}</button>` : ""}
          <button type="button" class="btn btn-soft btn-sm" id="btn-tz-guide">${isZh ? "隐藏底字" : "Ẩn bóng chữ mờ"}</button>
          <button type="button" class="btn btn-soft btn-sm" id="btn-tz-undo">↩ ${isZh ? "撤销一笔" : "Hoàn tác"}</button>
          <button type="button" class="btn btn-soft btn-sm" id="btn-tz-clear">↺ ${Components.esc(I18N.t("reset_btn"))}</button>
          <button type="button" class="btn btn-primary btn-sm" id="btn-tz-score">✨ ${isZh ? "给书写评分" : "Chấm điểm chữ viết"}</button>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-tz-done">${Components.esc(I18N.t("next_btn"))}</button>
        </div>

        <div id="tz-score-fb" style="width:100%"></div>

        ${
          ch.source_word
            ? `<div class="row-between" style="width:100%; padding:8px 12px; border-radius:12px; background:var(--bg-canvas); border:1px solid var(--border); gap:8px; flex-wrap:wrap">
                 <div style="font-size:12.5px; color:var(--text-muted)">${isZh ? `所属生词：<strong style="font-family:var(--font-zh); font-size:15px">${Components.esc(ch.source_word)}</strong>` : `Từ mới bài học: <strong style="font-family:var(--font-zh); font-size:15px">${Components.esc(ch.source_word)}</strong>${ch.source_meaning ? ` · ${Components.esc(ch.source_meaning)}` : ""}`}</div>
                 <button type="button" class="btn btn-soft btn-sm" id="btn-stroke-open-cb" style="min-height:30px; padding:3px 10px; font-size:12px">${isZh ? "🧩 部件拆解" : "🧩 Giải thích bộ thủ"}</button>
               </div>`
            : ""
        }

        <details class="clean-details" style="width:100%; text-align:left">
          <summary>📏 ${isZh ? "查看严格笔顺评分标准" : "Xem bộ luật chấm điểm viết chữ (nghiêm túc & chính xác)"}</summary>
          <div class="card-soft stack-sm" style="margin-top:8px; font-size:13px; color:var(--text-muted)">
            ${
              isZh
                ? `<div>• <strong>四大维度：</strong>笔顺准确 (35%) · 运笔方向 (30%) · 字形贴合与到位 (20%) · 完整写完所有笔画 (15%)。</div>
                   <div>• <strong>100% 自由手写：</strong>绝不自动帮您补全笔画；少写笔画、只画短头、写错顺序或反向运笔都会严格扣分。</div>`
                : `<div>• <strong>4 tiêu chí:</strong> Đúng thứ tự nét (35%) · Đúng hướng viết (30%) · Khớp hình & kéo hết nét (20%) · Viết đủ cả chữ (15%).</div>
                   <div>• <strong>100% Viết tay tự do:</strong> Không tự điền nét thay bạn — gạch thiếu nét, gạch ngắn ở đầu, sai thứ tự hay viết ngược hướng đều bị trừ điểm chặt!</div>`
            }
          </div>
        </details>

        ${renderRulesDetails()}

        <div style="width:100%; text-align:left; font-size:12.5px; font-weight:700; color:var(--text-muted)">
          ${isZh ? `点击本课生词练习对应汉字笔顺（共 ${chars.length} 个不重复生字）：` : `Chọn chữ thuộc danh sách từ mới chính thức của bài (${chars.length} chữ Hán đơn không trùng):`}
        </div>
        <div class="stroke-chars-wrap">${chars.map((c, i) => `<button type="button" class="p-pill ${!this._extraRuleChar && i === HSK4State.strokeIdx % chars.length ? "active" : ""}" data-tz-pick="${i}" title="${Components.esc((c.source_word || "") + (c.source_meaning ? " · " + c.source_meaning : ""))}" style="min-height:42px; padding:4px 10px; gap:2px"><span class="p-zh" style="font-size:20px">${Components.esc(c.hanzi)}</span>${c.source_word ? `<span style="font-size:10px; color:var(--text-muted); line-height:1">${Components.esc(c.source_word)}</span>` : ""}</button>`).join("")}</div>
      </div>
    `;

    const canvas = document.getElementById("tianzige-canvas");
    document.getElementById("btn-stroke-open-cb")?.addEventListener("click", () => {
      if (ch.source_word) this.openCharBreakdownModal(ch.source_word, { meaning_vi: ch.source_meaning || "" });
    });
    const ctx = canvas.getContext("2d");
    const animCanvas = document.getElementById("tz-anim-canvas");
    const actx = animCanvas ? animCanvas.getContext("2d") : null;
    const pathObjs = hasStrokeData ? sd.s.map((d) => new Path2D(d)) : [];
    const guideFallbackEl = document.getElementById("tz-fallback-guide");
    const hintEl = document.getElementById("tz-live-hint");
    const counterEl = document.getElementById("tz-stroke-counter");
    const animBtn = document.getElementById("btn-tz-anim");
    const guideBtn = document.getElementById("btn-tz-guide");

    if (actx) buildIdleGuide(actx, pathObjs);

    const initCtxStyle = () => {
      ctx.strokeStyle = "#1C1B19";
      ctx.lineWidth = 10;
      ctx.lineCap = "round";
      ctx.lineJoin = "round";
    };
    initCtxStyle();

    const updateCounter = () => {
      if (counterEl && hasStrokeData) {
        counterEl.textContent = `${userStrokes.length} / ${totalStrokes} ${isZh ? "笔" : "nét đã viết"}`;
      }
    };

    const setHint = (msg, warn = false) => {
      if (!hintEl) return;
      hintEl.textContent = msg;
      hintEl.classList.toggle("warn", warn);
    };

    const redrawUserCanvas = () => {
      ctx.clearRect(0, 0, PAD_SZ, PAD_SZ);
      initCtxStyle();
      for (const st of userStrokes) {
        if (!st.pts.length) continue;
        ctx.beginPath();
        ctx.moveTo(st.pts[0].x, st.pts[0].y);
        for (let k = 1; k < st.pts.length; k++) ctx.lineTo(st.pts[k].x, st.pts[k].y);
        if (st.pts.length === 1) ctx.lineTo(st.pts[0].x + 0.1, st.pts[0].y + 0.1);
        ctx.stroke();
      }
      updateCounter();
    };

    // Build dense median polyline extended slightly past both brush tips so progressive butt-cap sweep goes cleanly 0% -> 100%
    const buildDenseMedian = (mRaw) => {
      if (!mRaw || mRaw.length < 2) return [{ x: 460, y: 460 }, { x: 540, y: 420 }];
      const pts = mRaw.map((p) => ({ x: p[0], y: p[1] }));
      const v0x = pts[1].x - pts[0].x, v0y = pts[1].y - pts[0].y;
      const L0 = Math.hypot(v0x, v0y) || 1;
      const vn = pts.length - 1;
      const v1x = pts[vn].x - pts[vn - 1].x, v1y = pts[vn].y - pts[vn - 1].y;
      const L1 = Math.hypot(v1x, v1y) || 1;

      const ext = [
        { x: pts[0].x - (v0x / L0) * 42, y: pts[0].y - (v0y / L0) * 42 },
        ...pts,
        { x: pts[vn].x + (v1x / L1) * 48, y: pts[vn].y + (v1y / L1) * 48 },
      ];
      const dense = [ext[0]];
      const STEP_G = 6; // 6 glyph units (~1.8px) per sample -> ultra-smooth progressive motion
      for (let i = 1; i < ext.length; i++) {
        const dx = ext[i].x - ext[i - 1].x, dy = ext[i].y - ext[i - 1].y;
        const segLen = Math.hypot(dx, dy);
        const steps = Math.max(1, Math.ceil(segLen / STEP_G));
        for (let s = 1; s <= steps; s++) {
          const f = s / steps;
          dense.push({ x: ext[i - 1].x + dx * f, y: ext[i - 1].y + dy * f });
        }
      }
      return dense;
    };

    const stopBrushAnimation = () => {
      isAnimating = false;
      if (animRaf) { cancelAnimationFrame(animRaf); animRaf = null; }
      if (animPauseTimer) { clearTimeout(animPauseTimer); animPauseTimer = null; }
      canvas.style.opacity = "1";
      if (actx) buildIdleGuide(actx, pathObjs);
      if (animBtn) animBtn.textContent = `▶ ${isZh ? "慢速看书写示范" : "Xem mẫu viết từng nét"}`;
      setHint(defaultHint, false);
    };

    const drawAnimationFrame = (stepIdx, progress, densePts) => {
      if (!actx) return;
      actx.setTransform(1, 0, 0, 1, 0, 0);
      actx.clearRect(0, 0, PAD_SZ, PAD_SZ);

      actx.save();
      actx.setTransform(S, 0, 0, -S, 0, TOP_PX);

      // 1. Faint background silhouette of full character
      actx.fillStyle = "rgba(148, 163, 184, 0.18)";
      for (const p2d of pathObjs) actx.fill(p2d);

      // 2. Previously finished strokes in rich calligraphy ink
      actx.fillStyle = "#1C1B19";
      for (let j = 0; j < stepIdx; j++) actx.fill(pathObjs[j]);

      // 3. Active stroke progressively revealed from 0% -> 100% strictly inside its brush silhouette!
      let penPt = densePts[0];
      if (stepIdx < totalStrokes && progress > 0) {
        if (progress >= 0.995) {
          actx.fillStyle = "#1C1B19";
          actx.fill(pathObjs[stepIdx]);
          penPt = densePts[densePts.length - 1];
        } else {
          const maxK = Math.max(1, Math.min(densePts.length - 1, Math.round(progress * (densePts.length - 1))));
          penPt = densePts[maxK];
          actx.save();
          actx.clip(pathObjs[stepIdx]);
          actx.beginPath();
          actx.moveTo(densePts[0].x, densePts[0].y);
          for (let k = 1; k <= maxK; k++) actx.lineTo(densePts[k].x, densePts[k].y);
          actx.strokeStyle = "#1C1B19";
          actx.lineWidth = 118;
          actx.lineCap = "butt";
          actx.lineJoin = "round";
          actx.stroke();
          actx.restore();
        }
      }
      actx.restore();

      // 4. Visible moving pen/brush tip nib gliding along the stroke in screen coordinates
      if (stepIdx < totalStrokes && progress > 0 && progress < 0.995 && penPt) {
        const sx = penPt.x * S;
        const sy = TOP_PX - penPt.y * S;
        actx.save();
        actx.setTransform(1, 0, 0, 1, 0, 0);
        actx.beginPath();
        actx.arc(sx, sy, 6.5, 0, Math.PI * 2);
        actx.fillStyle = "#C94A2E";
        actx.shadowColor = "rgba(201, 74, 46, 0.45)";
        actx.shadowBlur = 6;
        actx.fill();
        actx.beginPath();
        actx.arc(sx, sy, 2.3, 0, Math.PI * 2);
        actx.fillStyle = "#FFFFFF";
        actx.fill();
        actx.restore();
      }
    };

    const runBrushAnimation = () => {
      if (!hasStrokeData || !actx) return;
      if (isAnimating) { stopBrushAnimation(); return; }
      if (userStrokes.length > 0 && userStrokes.length < totalStrokes) hintUses++;
      isAnimating = true;
      canvas.style.opacity = "0.10";
      if (animBtn) animBtn.textContent = `⏸ ${isZh ? "停止演示" : "Dừng mẫu"}`;

      let step = 0;
      const playStep = () => {
        if (!isAnimating) return;
        if (step >= totalStrokes) {
          drawAnimationFrame(totalStrokes, 1, [{ x: 0, y: 0 }]);
          animPauseTimer = setTimeout(() => { stopBrushAnimation(); }, 800);
          return;
        }
        const mRaw = sd.m[step] || [];
        const info = this._describeMedianStroke(mRaw);
        setHint(
          isZh
            ? `正在书写第 ${step + 1}/${totalStrokes} 笔：${info.zh} · ${info.dirZh}`
            : `Đang viết mẫu nét ${step + 1}/${totalStrokes}: ${info.vi} — ${info.dirVi}`,
          false
        );

        const dense = buildDenseMedian(mRaw);
        let arcLen = 0;
        for (let i = 1; i < dense.length; i++) arcLen += Math.hypot(dense[i].x - dense[i - 1].x, dense[i].y - dense[i - 1].y);
        // Calm, realistic human handwriting speed (~700ms for short dots, ~1050-1450ms for normal/long strokes)
        const dur = Math.max(700, Math.min(1480, Math.round(arcLen * 1.45)));

        drawAnimationFrame(step, 0.001, dense);
        let t0 = null;
        const tick = (ts) => {
          if (!isAnimating) return;
          if (!t0) t0 = ts;
          const p = Math.min(1, (ts - t0) / dur);
          // Natural human pen acceleration & gentle deceleration at end of stroke
          const eased = 1 - Math.pow(1 - p, 1.45);
          drawAnimationFrame(step, eased, dense);
          // Expose live progress attribute on animCanvas for deterministic inspection
          animCanvas.dataset.animStep = String(step + 1);
          animCanvas.dataset.animProgress = eased.toFixed(2);
          if (p < 1) {
            animRaf = requestAnimationFrame(tick);
          } else {
            step++;
            animPauseTimer = setTimeout(playStep, 280);
          }
        };
        animRaf = requestAnimationFrame(tick);
      };
      playStep();
    };

    const toGlyph = (pt) => ({ x: pt.x / S, y: 900 - pt.y / S });
    const polyLen = (pts) => {
      let sum = 0;
      for (let i = 1; i < pts.length; i++) sum += Math.hypot(pts[i].x - pts[i - 1].x, pts[i].y - pts[i - 1].y);
      return sum;
    };
    const resample5 = (pts) => {
      if (!pts || !pts.length) return [];
      const arr = pts.map((p) => (Array.isArray(p) ? { x: p[0], y: p[1] } : p));
      if (arr.length === 1) return [arr[0], arr[0], arr[0], arr[0], arr[0]];
      const tot = polyLen(arr);
      if (tot < 1) return [arr[0], arr[0], arr[0], arr[0], arr[0]];
      const out = [];
      for (let t = 0; t <= 4; t++) {
        const targetD = (tot * t) / 4;
        let acc = 0;
        let picked = arr[arr.length - 1];
        for (let i = 1; i < arr.length; i++) {
          const seg = Math.hypot(arr[i].x - arr[i - 1].x, arr[i].y - arr[i - 1].y);
          if (acc + seg >= targetD) {
            const frac = seg > 0 ? (targetD - acc) / seg : 0;
            picked = { x: arr[i - 1].x + frac * (arr[i].x - arr[i - 1].x), y: arr[i - 1].y + frac * (arr[i].y - arr[i - 1].y) };
            break;
          }
          acc += seg;
        }
        out.push(picked);
      }
      return out;
    };
    const meanDist5 = (a5, b5) => {
      let sum = 0;
      for (let i = 0; i < 5; i++) sum += Math.hypot(a5[i].x - b5[i].x, a5[i].y - b5[i].y);
      return sum / 5;
    };

    const analyzeFreehandStrokes = () => {
      if (!userStrokes.length) {
        return {
          completed_strokes: 0,
          order_errors: 0,
          direction_errors: 0,
          shape_accuracy: 0,
          extra_strokes: 0,
          short_strokes: 0,
        };
      }
      const expResampled = sd.m.map((m) => resample5(m));
      const expLens = sd.m.map((m) => polyLen((m || []).map((p) => ({ x: p[0], y: p[1] }))));

      const usedExp = new Set();
      const matchedSeq = [];
      const perStrokeShape = new Array(totalStrokes).fill(0);
      let directionErrors = 0;
      let shortStrokes = 0;
      let strayStrokes = 0;

      for (const ust of userStrokes) {
        const u5 = resample5(ust.gPts);
        const uLen = polyLen(ust.gPts);

        // Find best matching unused expected stroke (or any expected stroke if all used)
        let bestJ = -1;
        let bestD = Infinity;
        for (let j = 0; j < totalStrokes; j++) {
          if (usedExp.has(j)) continue;
          const d = meanDist5(u5, expResampled[j]);
          if (d < bestD) { bestD = d; bestJ = j; }
        }
        if (bestJ === -1 || bestD > 360) {
          strayStrokes++;
          continue;
        }

        const eLen = Math.max(40, expLens[bestJ]);
        const lenRatio = uLen / eLen;
        const e5 = expResampled[bestJ];

        // Check direction alignment via full chord & initial half-stroke vector
        const udx = u5[4].x - u5[0].x, udy = u5[4].y - u5[0].y;
        const edx = e5[4].x - e5[0].x, edy = e5[4].y - e5[0].y;
        const uMag = Math.hypot(udx, udy) || 1, eMag = Math.hypot(edx, edy) || 1;
        const cosChord = (udx * edx + udy * edy) / (uMag * eMag);

        const uix = u5[2].x - u5[0].x, uiy = u5[2].y - u5[0].y;
        const eix = e5[2].x - e5[0].x, eiy = e5[2].y - e5[0].y;
        const cosInit = (uix * eix + uiy * eiy) / ((Math.hypot(uix, uiy) || 1) * (Math.hypot(eix, eiy) || 1));

        const isDot = eLen < 170;
        const dirOk = isDot ? bestD < 300 : (cosChord >= 0.24 || cosInit >= 0.30);
        if (!dirOk) directionErrors++;

        if (lenRatio < 0.45 && eLen >= 160) {
          shortStrokes++;
          // Short stub only earns tiny partial credit & does NOT mark stroke complete!
          perStrokeShape[bestJ] = Math.max(perStrokeShape[bestJ], Math.max(0.15, lenRatio * 0.6));
          continue;
        }

        usedExp.add(bestJ);
        matchedSeq.push(bestJ);
        const geoAcc = Math.max(0.25, Math.min(1.0, 1.0 - bestD / 520));
        const lenPenalty = lenRatio < 0.72 ? lenRatio / 0.72 : (lenRatio > 1.45 ? 1.45 / lenRatio : 1.0);
        perStrokeShape[bestJ] = Math.min(1.0, geoAcc * lenPenalty);
      }

      // Count out-of-order strokes strictly via adjacent & global sequence comparison
      let orderErrors = 0;
      for (let a = 0; a < matchedSeq.length; a++) {
        let inverted = false;
        for (let b = a + 1; b < matchedSeq.length; b++) {
          if (matchedSeq[a] > matchedSeq[b]) { inverted = true; break; }
        }
        if (inverted) orderErrors++;
      }

      const avgShape = perStrokeShape.reduce((a, b) => a + b, 0) / Math.max(1, totalStrokes);
      return {
        completed_strokes: usedExp.size,
        order_errors: orderErrors,
        direction_errors: directionErrors,
        shape_accuracy: Number(avgShape.toFixed(3)),
        extra_strokes: strayStrokes + Math.max(0, userStrokes.length - totalStrokes),
        short_strokes: shortStrokes,
      };
    };

    const submitStrokeScore = async () => {
      if (isAnimating) stopBrushAnimation();
      const btn = document.getElementById("btn-tz-score");
      if (btn) btn.disabled = true;
      try {
        let res;
        let extraHtml = "";
        if (hasStrokeData) {
          const analysis = this._analyzeStrokeAttempt(userStrokes, sd);
          res = await API.scoreWriting({
            kind: "stroke_order",
            hanzi: ch.hanzi,
            total_strokes: totalStrokes,
            hint_uses: hintUses,
            completed_strokes: analysis.completed_strokes,
            order_errors: analysis.order_errors,
            direction_errors: analysis.direction_errors,
            shape_accuracy: analysis.shape_accuracy,
            extra_strokes: analysis.extra_strokes,
            short_strokes: analysis.short_strokes,
          });
          // Re-paint drawn strokes color-coded so user sees EXACTLY which stroke passed/failed!
          ctx.clearRect(0, 0, PAD_SZ, PAD_SZ);
          ctx.lineCap = "round";
          ctx.lineJoin = "round";
          ctx.lineWidth = 10;
          userStrokes.forEach((ust, ui) => {
            if (!ust.pts || !ust.pts.length) return;
            const stTag = analysis.userStrokeStatus[ui] || "bad";
            ctx.strokeStyle = stTag === "ok" ? "#2D7A52" : (stTag === "warn" ? "#D97706" : "#C2415B");
            ctx.beginPath();
            ctx.moveTo(ust.pts[0].x, ust.pts[0].y);
            for (let k = 1; k < ust.pts.length; k++) ctx.lineTo(ust.pts[k].x, ust.pts[k].y);
            ctx.stroke();
          });
          extraHtml = this._renderStrokeDetailHtml(analysis, totalStrokes);
        } else {
          const metrics = this.analyzeTianzigeCanvas(canvas, ch.hanzi);
          res = await API.scoreWriting({ kind: "handwriting", hanzi: ch.hanzi, stroke_count: userStrokes.length, ...metrics });
        }
        AudioEngine.chime(res.passed ? "ok" : "retry");
        CatStickers.pop(res.total_score);
        if (typeof SecretHints !== "undefined" && SecretHints.trackStroke) SecretHints.trackStroke(res.total_score, ch.hanzi);
        setHint(isZh ? (res.advice_zh || defaultHint) : (res.advice_vi || defaultHint), !res.passed && res.total_score > 0);
        const fbEl = document.getElementById("tz-score-fb");
        if (fbEl) fbEl.innerHTML = this.renderRubricCard(res, { extraHtml });
      } catch (e) {
        toast(e.message);
      } finally {
        if (btn) btn.disabled = false;
      }
    };

    let drawing = false;
    let curPts = [];
    const getPos = (e) => {
      const r = canvas.getBoundingClientRect();
      return { x: ((e.clientX - r.left) / r.width) * PAD_SZ, y: ((e.clientY - r.top) / r.height) * PAD_SZ };
    };

    canvas.addEventListener("pointerdown", (e) => {
      e.preventDefault();
      if (isAnimating) stopBrushAnimation();
      canvas.setPointerCapture(e.pointerId);
      drawing = true;
      const p = getPos(e);
      curPts = [p];
      initCtxStyle();
      ctx.beginPath();
      ctx.moveTo(p.x, p.y);
    });

    canvas.addEventListener("pointermove", (e) => {
      if (!drawing) return;
      e.preventDefault();
      const p = getPos(e);
      curPts.push(p);
      ctx.lineTo(p.x, p.y);
      ctx.stroke();
    });

    const finishPointerStroke = () => {
      if (!drawing) return;
      drawing = false;
      if (!curPts.length) return;
      const pxLen = polyLen(curPts);
      if (pxLen < 5 && curPts.length < 3) {
        // Ignore accidental tap without polluting stroke count
        redrawUserCanvas();
        return;
      }
      userStrokes.push({ pts: curPts, gPts: curPts.map(toGlyph) });
      updateCounter();
    };

    canvas.addEventListener("pointerup", finishPointerStroke);
    canvas.addEventListener("pointercancel", finishPointerStroke);

    animBtn?.addEventListener("click", runBrushAnimation);

    guideBtn?.addEventListener("click", () => {
      showGuide = !showGuide;
      guideBtn.textContent = showGuide ? (isZh ? "隐藏底字" : "Ẩn bóng chữ mờ") : (isZh ? "显示底字" : "Hiện bóng chữ mờ");
      if (actx && !isAnimating) buildIdleGuide(actx, pathObjs);
      if (guideFallbackEl) guideFallbackEl.style.opacity = showGuide ? "1" : "0";
    });

    document.getElementById("btn-tz-undo")?.addEventListener("click", () => {
      if (isAnimating) stopBrushAnimation();
      if (!userStrokes.length) return;
      userStrokes.pop();
      redrawUserCanvas();
      setHint(defaultHint, false);
    });

    document.getElementById("btn-tz-clear")?.addEventListener("click", () => {
      if (isAnimating) stopBrushAnimation();
      userStrokes.length = 0;
      ctx.clearRect(0, 0, PAD_SZ, PAD_SZ);
      updateCounter();
      setHint(defaultHint, false);
      const fb = document.getElementById("tz-score-fb");
      if (fb) fb.innerHTML = "";
    });

    document.getElementById("btn-tz-score")?.addEventListener("click", submitStrokeScore);

    document.getElementById("btn-tz-done")?.addEventListener("click", () => {
      if (isAnimating) stopBrushAnimation();
      this._extraRuleChar = null;
      HSK4State.strokeIdx = (HSK4State.strokeIdx + 1) % chars.length;
      this.renderStrokePractice(stage, chars);
    });

    stage.querySelectorAll("[data-tz-pick]").forEach((b) => {
      b.addEventListener("click", () => {
        if (isAnimating) stopBrushAnimation();
        this._extraRuleChar = null;
        HSK4State.strokeIdx = Number(b.dataset.tzPick);
        this.renderStrokePractice(stage, chars);
      });
    });

    stage.querySelectorAll("[data-rule-char]").forEach((b) => {
      b.addEventListener("click", () => {
        if (isAnimating) stopBrushAnimation();
        this._extraRuleChar = { hanzi: b.dataset.ruleChar, pinyin: b.dataset.rulePy || "", radical: "", meaning_vi: isZh ? "" : "Chữ mẫu quy tắc bút thuận" };
        this.renderStrokePractice(stage, chars);
      });
    });
  },

  async renderVocabTab(units) {
    const body = document.getElementById("curriculum-body");
    const res = await API.hsk4Vocab({ q: HSK4State.vocabQuery, std: HSK4State.vocabStd, level: HSK4State.vocabLevel, unit: HSK4State.vocabUnit, page: HSK4State.vocabPage, limit: 24 });
    const totalPages = Math.max(1, Math.ceil(res.total / res.limit));
    const isZh = I18N.lang === "zh";

    body.innerHTML = `
      <div class="stack-md">
        <div class="card stack-sm" style="padding:18px">
          <div class="form-grid" style="grid-template-columns: 1.6fr 1fr 1fr">
            <input class="input" id="hsk-search" placeholder="${Components.esc(I18N.t("search_vocab_ph"))}" value="${Components.esc(HSK4State.vocabQuery)}" />
            <select class="select" id="hsk-unit-sel">
              <option value="0" ${HSK4State.vocabUnit === 0 ? "selected" : ""}>${Components.esc(I18N.t("all_units_opt"))}</option>
              ${units.map((u) => `<option value="${u.unit_no}" ${HSK4State.vocabUnit === u.unit_no ? "selected" : ""}>${isZh ? `第${u.unit_no}课: ${u.title_zh}` : `Bài ${u.unit_no}: ${u.title_vi}`} (${u.word_count})</option>`).join("")}
            </select>
            <select class="select" id="hsk-std-sel">
              <option value="hsk2:4" ${HSK4State.vocabStd === "hsk2" && HSK4State.vocabLevel === 4 ? "selected" : ""}>HSK 4 (2.0 · 598)</option>
              <option value="hsk3:4" ${HSK4State.vocabStd === "hsk3" && HSK4State.vocabLevel === 4 ? "selected" : ""}>HSK 4 (3.0 · 972)</option>
              <option value="hsk2:3" ${HSK4State.vocabStd === "hsk2" && HSK4State.vocabLevel === 3 ? "selected" : ""}>HSK 3</option>
              <option value="hsk2:2" ${HSK4State.vocabStd === "hsk2" && HSK4State.vocabLevel === 2 ? "selected" : ""}>HSK 2</option>
              <option value="hsk2:1" ${HSK4State.vocabStd === "hsk2" && HSK4State.vocabLevel === 1 ? "selected" : ""}>HSK 1</option>
            </select>
          </div>
          <div style="font-size:13px; color:var(--text-muted)"><strong>${res.total}</strong> ${Components.esc(I18N.t("words_count"))} · ${Components.esc(I18N.t("page_lbl"))} ${res.page}/${totalPages}</div>
        </div>

        <div class="vocab-grid">
          ${res.items.map((w) => `
            <article class="vocab-card vocab-card-clean">
              <div>
                <div class="row-between">
                  <button type="button" class="vocab-zh-btn" data-open-cb="${Components.esc(w.hanzi)}" data-cb-py="${Components.esc(w.pinyin || "")}" data-cb-vi="${Components.esc(w.meaning_vi || "")}" title="${isZh ? "点击查看部件拆解" : "Nhấn xem giải thích bộ thủ"}">${Components.esc(w.hanzi)}</button>
                  <button type="button" class="btn btn-soft btn-icon" style="width:36px;height:36px;min-height:36px" data-speak-text="${Components.esc(w.hanzi)}">${Icons.speaker}</button>
                </div>
                <div class="py-text" style="font-size:15px">${Components.renderTonePinyin(w.pinyin, w.tone_numbers)}</div>
                <div class="row" style="margin:6px 0">
                  ${!isZh && w.han_viet ? `<span class="pill">${Components.esc(w.han_viet)}</span>` : ""}
                  <span class="pill">${Components.esc(I18N.pos(w.pos))}</span>
                  ${isZh && w.radical ? `<span class="pill">部首 ${Components.esc(w.radical)}</span>` : ""}
                </div>
                ${!isZh ? `<div style="font-size:14.5px; font-weight:600; line-height:1.45">${Components.esc(w.meaning_vi)}</div>` : `<div style="font-size:12.5px; color:var(--text-soft)">点击汉字查看拆解 · 划选翻译</div>`}
                <button type="button" class="cb-open-btn" data-open-cb="${Components.esc(w.hanzi)}" data-cb-py="${Components.esc(w.pinyin || "")}" data-cb-vi="${Components.esc(w.meaning_vi || "")}">
                  ${isZh ? "🧩 部件拆解 & 速记" : "🧩 Giải thích bộ thủ & từ liên quan"}
                </button>
              </div>
              <div class="row-between" style="padding-top:6px; border-top:1px solid var(--border)">
                <button type="button" class="btn btn-soft btn-sm" data-quick-note="${Components.esc(w.hanzi)}" data-qn-py="${Components.esc(w.pinyin)}" data-qn-hv="${Components.esc(w.han_viet)}" data-qn-vi="${Components.esc(w.meaning_vi)}" style="min-height:30px; padding:4px 10px; font-size:12px">${Components.esc(I18N.t("add_to_note"))}</button>
                <button type="button" class="btn btn-sm ${w.in_srs ? "btn-sage" : "btn-secondary"}" data-add-hsk-srs="${w.id}" ${w.in_srs ? "disabled" : ""} style="min-height:30px; padding:4px 10px; font-size:12px">${w.in_srs ? Components.esc(I18N.t("in_srs")) : Components.esc(I18N.t("add_to_srs"))}</button>
              </div>
            </article>`).join("")}
        </div>

        <div class="row-between">
          <button type="button" class="btn btn-soft btn-sm" id="btn-vp-prev" ${res.page <= 1 ? "disabled" : ""}>${Components.esc(I18N.t("prev_page"))}</button>
          <span style="font-size:13.5px; color:var(--text-muted)">${res.page} / ${totalPages}</span>
          <button type="button" class="btn btn-soft btn-sm" id="btn-vp-next" ${res.page >= totalPages ? "disabled" : ""}>${Components.esc(I18N.t("next_page"))}</button>
        </div>
      </div>
    `;

    let st = null;
    document.getElementById("hsk-search")?.addEventListener("input", (e) => { clearTimeout(st); st = setTimeout(() => { HSK4State.vocabQuery = e.target.value; HSK4State.vocabPage = 1; this.renderVocabTab(units); }, 250); });
    document.getElementById("hsk-unit-sel")?.addEventListener("change", (e) => { HSK4State.vocabUnit = Number(e.target.value); HSK4State.vocabPage = 1; this.renderVocabTab(units); });
    document.getElementById("hsk-std-sel")?.addEventListener("change", (e) => { const [std, lv] = e.target.value.split(":"); HSK4State.vocabStd = std; HSK4State.vocabLevel = Number(lv); HSK4State.vocabUnit = 0; HSK4State.vocabPage = 1; this.renderVocabTab(units); });
    body.querySelectorAll("[data-open-cb]").forEach((btn) => btn.addEventListener("click", () => this.openCharBreakdownModal(btn.dataset.openCb, { pinyin: btn.dataset.cbPy || "", meaning_vi: btn.dataset.cbVi || "" })));
    body.querySelectorAll("[data-add-hsk-srs]").forEach((btn) => btn.addEventListener("click", async () => { const r = await API.hsk4AddSrs(Number(btn.dataset.addHskSrs)); btn.disabled = true; btn.classList.remove("btn-secondary"); btn.classList.add("btn-sage"); btn.textContent = I18N.t("in_srs"); toast(`✓ ${r.hanzi}`); }));
    body.querySelectorAll("[data-quick-note]").forEach((btn) => btn.addEventListener("click", async () => { await API.createNote({ hanzi: btn.dataset.quickNote, pinyin: btn.dataset.qnPy, han_viet: btn.dataset.qnHv, meaning_vi: btn.dataset.qnVi, tag: "HSK 4" }); btn.disabled = true; btn.textContent = "✓"; toast(`✓ ${btn.dataset.quickNote}`); }));
    document.getElementById("btn-vp-prev")?.addEventListener("click", () => { if (HSK4State.vocabPage > 1) { HSK4State.vocabPage--; this.renderVocabTab(units); } });
    document.getElementById("btn-vp-next")?.addEventListener("click", () => { if (HSK4State.vocabPage < totalPages) { HSK4State.vocabPage++; this.renderVocabTab(units); } });
  },

  async renderGrammarTab(units = []) {
    const body = document.getElementById("curriculum-body");
    const uFilter = HSK4State.grammarUnitFilter || 0;
    const { grammar } = await API.hsk4Grammar(uFilter);
    const isZh = I18N.isZh();
    const unitList = units.length ? units : (HSK4State.overview?.units || []);

    body.innerHTML = `
      <div class="stack-md">
        <div class="reader-toolbar">
          <div class="row" style="gap:10px; flex-wrap:wrap">
            <select class="select" id="gram-unit-sel" style="max-width:340px; min-height:38px; padding:6px 12px">
              <option value="0" ${uFilter === 0 ? "selected" : ""}>${isZh ? "全部 10 课注释与比一比 (50)" : "Tất cả 10 bài · 50 Ngữ pháp & Từ cận nghĩa"}</option>
              ${unitList
                .map(
                  (u) => `<option value="${u.unit_no}" ${uFilter === u.unit_no ? "selected" : ""}>${isZh ? `第${u.unit_no}课：${u.title_zh} (5)` : `Bài ${u.unit_no}: ${u.title_zh} — ${u.title_vi} (5)`}</option>`
                )
                .join("")}
            </select>
            <span style="font-size:13px; color:var(--text-muted)">${isZh ? `共 ${grammar.length} 个语言点（含“练一练”）` : `Đang hiển thị ${grammar.length} điểm chú thích & phân biệt từ (kèm 练一练)`}</span>
          </div>
        </div>

        <div class="stack-md">
          ${this._renderGrammarListHtml(grammar, isZh, true)}
        </div>
      </div>
    `;

    document.getElementById("gram-unit-sel")?.addEventListener("change", (e) => {
      HSK4State.grammarUnitFilter = Number(e.target.value);
      this.renderGrammarTab(unitList);
    });
    this._bindGrammarListEvents(body, grammar, isZh);
  },

  /* ============================================================
     OFFICIAL TEXTBOOK DRILLS (比一比 · 做一做 & 扩展 · 同字词 · 做一做)
     ============================================================ */
  renderOfficialTextbookDrills(container, txObj, unitNo) {
    const isZh = I18N.isZh();
    const lx2 = txObj.tb_lianxi2 || null;
    const cmp = txObj.tb_compare || null;
    const ext = txObj.tb_extension || null;
    if (!lx2 && !cmp && !ext) { container.innerHTML = ""; return; }

    let html = "";
    if (lx2 && lx2.groups && lx2.groups.length) {
      const totalLx = lx2.groups.reduce((s, g) => s + (g.items || []).length, 0);
      const doneLx = ProgressStore.countPrefix("lx2", `${unitNo}-`);
      html += `
        <details class="wb-acc" open>
          <summary class="wb-acc-sum">
            <div class="row" style="gap:10px; min-width:0">
              <span class="pill pill-primary">${isZh ? `第${unitNo}课` : `Bài ${unitNo}`}</span>
              <strong>${isZh ? `练习 2 · 选择合适的词语填空 (${totalLx}题)` : `Bài tập SGK · 练习 2 · Điền từ vào chỗ trống (${totalLx} câu)`}</strong>
            </div>
            <div class="row" style="gap:8px; flex-shrink:0">
              <span class="wb-acc-badge ${doneLx >= totalLx && totalLx > 0 ? "is-ready" : ""}" id="lx2-prog-${unitNo}">${doneLx}/${totalLx}</span>
              <span class="wb-acc-chev">▾</span>
            </div>
          </summary>
          <div class="wb-acc-body stack-md">
            <div class="row-between" style="gap:8px; flex-wrap:wrap">
              <div style="font-size:13px; color:var(--text-muted)">${isZh ? "作答自动保存，下次打开自动恢复：" : "Tự động lưu ngay từng câu — mở lại làm tiếp không mất bài:"}</div>
              <button type="button" class="btn-ghost-sm" data-reset-drill="lx2">${isZh ? "重置本项" : "Làm lại"}</button>
            </div>
            ${lx2.groups
              .map(
                (gr, gIdx) => `
                <div class="stack-sm">
                  <div class="lx2-group-head">${isZh ? `组 ${Components.esc(gr.label)}` : `Nhóm ${Components.esc(gr.label)}`}</div>
                  <div class="wb-wordbank">
                    ${(gr.words || []).map((w) => `<span class="wb-bank-pill">${Components.esc(w)}</span>`).join("")}
                  </div>
                  ${(gr.items || [])
                    .map(
                      (it, idx) => `
                      <div class="tb-drill-block" data-lx2-row="${gIdx}-${idx}" data-ans="${Components.esc(it.answer)}">
                        <div class="row-between" style="gap:8px; align-items:flex-start">
                          <div style="font-family:var(--font-zh); font-size:17px; line-height:1.65">
                            <strong>(${it.no})</strong> ${Components.esc(it.prompt)}
                          </div>
                          <button type="button" class="btn-ghost-audio" data-speak-text="${Components.esc(it.prompt.replace(/________/g, it.answer.replace(/\s*\(.*?\)/g, "")))}" title="${isZh ? "听完整句子" : "Nghe câu hoàn chỉnh"}" style="width:32px;height:32px;min-height:32px">${Icons.speaker}</button>
                        </div>
                        <div class="wb-choice-row">
                          ${(gr.words || []).map((opt) => `<button type="button" class="wb-choice-btn" data-lx2-pick="${Components.esc(opt)}">${Components.esc(opt)}</button>`).join("")}
                          <span class="wb-lx2-fb" style="font-size:13px; font-weight:700; align-self:center; margin-left:6px"></span>
                        </div>
                      </div>`
                    )
                    .join("")}
                </div>`
              )
              .join("")}
          </div>
        </details>`;
    }

    if (cmp && cmp.items && cmp.items.length) {
      const [w1, w2] = cmp.pair || [];
      const doneCmp = ProgressStore.countPrefix("cmp", `${unitNo}-`);
      html += `
        <details class="wb-acc" ${!lx2 ? "open" : ""}>
          <summary class="wb-acc-sum">
            <div class="row" style="gap:10px; min-width:0">
              <span class="pill pill-primary">${isZh ? `第${unitNo}课` : `Bài ${unitNo}`}</span>
              <strong>${isZh ? `比一比 · 做一做：${w1} vs ${w2} (${cmp.items.length}题)` : `Bài tập SGK · 比一比 (${w1} vs ${w2}) — ${cmp.items.length} câu`}</strong>
            </div>
            <div class="row" style="gap:8px; flex-shrink:0">
              <span class="wb-acc-badge ${doneCmp >= cmp.items.length ? "is-ready" : ""}" id="cmp-prog-${unitNo}">${doneCmp}/${cmp.items.length}</span>
              <span class="wb-acc-chev">▾</span>
            </div>
          </summary>
          <div class="wb-acc-body stack-sm">
            <div class="row-between" style="gap:8px; flex-wrap:wrap">
              <div style="font-size:13px; color:var(--text-muted)">${isZh ? "作答自动保存，点击后显示具体正误解析：" : "Tự lưu từng câu — nhấn chọn để xem giải thích chi tiết tại sao đúng / sai:"}</div>
              <button type="button" class="btn-ghost-sm" data-reset-drill="cmp">${isZh ? "重置本项" : "Làm lại"}</button>
            </div>
            ${cmp.items
              .map(
                (it, idx) => `
                <div class="tb-drill-block" data-cmp-row="${idx}" data-valid="${Components.esc((it.valid || []).join("|"))}">
                  <div style="font-family:var(--font-zh); font-size:17px; line-height:1.65">
                    <strong>(${it.no})</strong> ${Components.esc(it.prompt)} ${it.is_example ? `<span class="pill" style="font-size:11px; margin-left:6px">${isZh ? "例题" : "Ví dụ sách"}</span>` : ""}
                  </div>
                  <div class="wb-choice-row">
                    ${(cmp.pair || []).map((opt) => `<button type="button" class="wb-choice-btn" data-cmp-pick="${Components.esc(opt)}">${Components.esc(opt)}</button>`).join("")}
                    <span class="wb-cmp-fb" style="font-size:13px; font-weight:700; align-self:center; margin-left:6px"></span>
                  </div>
                </div>`
              )
              .join("")}
          </div>
        </details>`;
    }

    if (ext && ext.items && ext.items.length) {
      const doneExt = ProgressStore.countPrefix("ext", `${unitNo}-`);
      html += `
        <details class="wb-acc">
          <summary class="wb-acc-sum">
            <div class="row" style="gap:10px; min-width:0">
              <span class="pill">${isZh ? `同字词“${ext.char}”` : `Mở rộng chữ “${ext.char}”`}</span>
              <strong>${isZh ? `扩展 · 做一做：选词填空 (${ext.items.length}题)` : `Bài tập SGK · 扩展 · 做一做 (${ext.items.length} câu)`}</strong>
            </div>
            <div class="row" style="gap:8px; flex-shrink:0">
              <span class="wb-acc-badge ${doneExt >= ext.items.length ? "is-ready" : ""}" id="ext-prog-${unitNo}">${doneExt}/${ext.items.length}</span>
              <span class="wb-acc-chev">▾</span>
            </div>
          </summary>
          <div class="wb-acc-body stack-sm">
            <div class="row-between" style="gap:8px; flex-wrap:wrap">
              <div class="wb-wordbank">
                ${(ext.words || []).map((w) => `<span class="wb-bank-pill">${Components.esc(w)}</span>`).join("")}
              </div>
              <button type="button" class="btn-ghost-sm" data-reset-drill="ext">${isZh ? "重置本项" : "Làm lại"}</button>
            </div>
            ${ext.items
              .map(
                (it, idx) => `
                <div class="tb-drill-block" data-ext-row="${idx}" data-ans="${Components.esc(it.answer)}">
                  <div style="font-family:var(--font-zh); font-size:17px; line-height:1.65">
                    <strong>(${it.no})</strong> ${Components.esc(it.prompt)}
                  </div>
                  <div class="wb-choice-row">
                    ${(ext.words || []).map((opt) => `<button type="button" class="wb-choice-btn" data-ext-pick="${Components.esc(opt)}">${Components.esc(opt)}</button>`).join("")}
                    <span class="wb-ext-fb" style="font-size:13px; font-weight:700; align-self:center; margin-left:6px"></span>
                  </div>
                </div>`
              )
              .join("")}
          </div>
        </details>`;
    }

    container.innerHTML = html;

    container.querySelectorAll("[data-lx2-row]").forEach((row) => {
      const ans = row.dataset.ans;
      const fb = row.querySelector(".wb-lx2-fb");
      const rKey = `${unitNo}-${row.dataset.lx2Row}`;
      const updateLxBadge = () => {
        const total = container.querySelectorAll("[data-lx2-row]").length;
        const done = ProgressStore.countPrefix("lx2", `${unitNo}-`);
        const b = document.getElementById(`lx2-prog-${unitNo}`);
        if (b) { b.textContent = `${done}/${total}`; b.classList.toggle("is-ready", done >= total && total > 0); }
      };
      const paintLx = (val, silent = false) => {
        const ok = val === ans;
        row.querySelectorAll("[data-lx2-pick]").forEach((b) => {
          b.classList.remove("is-right", "is-wrong");
          if (b.dataset.lx2Pick === ans) b.classList.add("is-right");
          else if (b.dataset.lx2Pick === val && !ok) b.classList.add("is-wrong");
        });
        if (!silent) AudioEngine.chime(ok ? "ok" : "retry");
        if (fb) {
          fb.className = `wb-lx2-fb exp-detail-box ${ok ? "is-ok" : "is-bad"}`;
          const renderLx = (ex) => {
            const gMap = (ex && ex.lx2_gloss) || {};
            const aI = gMap[ans] || {};
            const pI = gMap[val] || {};
            const fmt = (w, info) => `“${Components.esc(w)}”${info.py ? ` (${Components.esc(info.py)})` : ""}${!isZh && info.vi ? ` — ${Components.esc(info.vi)}` : ""}`;
            fb.innerHTML = ok
              ? `<div><strong>✓ ${isZh ? `正确：${fmt(ans, aI)}` : `Chính xác: ${fmt(ans, aI)}`}</strong></div>`
              : `<div><strong>✕ ${isZh ? `你选了 ${fmt(val, pI)}，不符合本句语境。` : `Bạn chọn ${fmt(val, pI)} — chưa hợp ngữ nghĩa / ngữ pháp của câu này.`}</strong></div>
                 <div class="exp-sub"><strong>✓ ${isZh ? "应填：" : "Đáp án đúng: "}</strong>${fmt(ans, aI)}</div>`;
          };
          renderLx(this._expCache);
          if (!this._expCache) this.loadExplanations().then((ex) => { if (ex && fb.isConnected) renderLx(ex); });
        }
      };
      const savedLx = ProgressStore.get("lx2", rKey, null);
      if (savedLx !== null) paintLx(savedLx, true);
      row.querySelectorAll("[data-lx2-pick]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const val = btn.dataset.lx2Pick;
          ProgressStore.set("lx2", rKey, val);
          paintLx(val, false);
          updateLxBadge();
        });
      });
    });

    container.querySelector('[data-reset-drill="lx2"]')?.addEventListener("click", () => {
      ProgressStore.clearPrefix("lx2", `${unitNo}-`);
      this.renderOfficialTextbookDrills(container, txObj, unitNo);
    });

    const CMP_EXPLAIN = {
      "刚|刚才": {
        vi: "“刚” là phó từ (đứng sau chủ ngữ, trước động từ; không đi với phủ định); “刚才” là danh từ thời gian (đứng trước hoặc sau chủ ngữ, dùng được với 的 và 没/不).",
        zh: "“刚”是副词，只能放主语后动词前；“刚才”是时间名词，可放主语前/后，可接否定词或“的”。",
      },
      "差不多|几乎": {
        vi: "“差不多” làm vị ngữ hoặc đứng trực tiếp trước tính từ đơn âm (差不多高); “几乎” nhấn mức độ sát ngưỡng, sau tính từ phải thêm 一样/了.",
        zh: "“差不多”可做谓语或直接修饰单音节形容词；“几乎”后面形容词需加“一样/了”等。",
      },
      "另外|另": {
        vi: "“另外” đứng độc lập làm liên từ (Ngoài ra, …) và đi được với 的; “另” bắt buộc đi trực tiếp với số từ/động từ (không thêm 的).",
        zh: "“另外”可单用做连词、可加“的”；“另”不能加“的”，需紧接数量词或动词。",
      },
      "原来|本来": {
        vi: "“原来” nhấn sự thật mới phát hiện (hóa ra là…); “本来” nhấn dự định/lẽ ra vốn phải thế (vốn dĩ/ban đầu…).",
        zh: "“原来”可表发现新情况；“本来”强调按道理应该这样。",
      },
      "尤其|特别": {
        vi: "“尤其” nhấn phần nổi bật nhất trong một tổng thể đã nêu trước; “特别” chỉ mức độ rất cao hoặc nghĩa “đặc biệt/riêng biệt”.",
        zh: "“尤其”用于整体中突出某一项；“特别”表程度高或“与众不同”。",
      },
      "值得|值": {
        vi: "“值” đi trực tiếp với giá tiền (值一千块); “值得” dùng cho hành động/sự việc đáng làm (值得一看/注意).",
        zh: "“值”后可接价格数量；“值得”常接动词短语表“有意义”。",
      },
      "估计|可能": {
        vi: "“估计” là động từ phán đoán (tôi ước chừng/đoán); “可能” là năng nguyện từ chỉ khả năng (có thể, dùng với 不可能/最可能).",
        zh: "“估计”是动词，表推测；“可能”是能愿动词，可用于“不可能/最可能”。",
      },
      "往往|经常": {
        vi: "“往往” tổng kết quy luật đã xảy ra nhiều lần; “经常” chỉ tần suất lặp lại (dùng được cả cho dự định/mong muốn tương lai).",
        zh: "“往往”总结已发生的规律；“经常”表频率，也可用于主观意愿或将来。",
      },
      "通过|经过": {
        vi: "“通过” nhấn phương tiện/cách thức để đạt mục đích (và làm động từ: thi đỗ/đi qua); “经过” còn là danh từ chỉ quá trình sự việc (事情的经过).",
        zh: "“通过”侧重借某种手段达目的；“经过”还可作名词（事情的经过）。",
      },
      "不过|但是": {
        vi: "“不过” nhẹ nhàng hơn, hay dùng khẩu ngữ và có nghĩa “chỉ có/chỉ là” trước số từ (不过20岁); “但是” nhấn tương phản mạnh hơn.",
        zh: "“不过”语气较委婉，还可作副词表“仅仅”（不过20岁）；“但是”转折语气较强。",
      },
    };
    const cmpKey = (cmp && cmp.pair ? cmp.pair.join("|") : "");
    const cmpTip = CMP_EXPLAIN[cmpKey] ? (isZh ? CMP_EXPLAIN[cmpKey].zh : CMP_EXPLAIN[cmpKey].vi) : "";

    container.querySelectorAll("[data-cmp-row]").forEach((row) => {
      const valid = (row.dataset.valid || "").split("|").filter(Boolean);
      const fb = row.querySelector(".wb-cmp-fb");
      const rIdx = row.dataset.cmpRow;
      const rKey = `${unitNo}-${rIdx}`;
      const updateCmpBadge = () => {
        const total = container.querySelectorAll("[data-cmp-row]").length;
        const done = ProgressStore.countPrefix("cmp", `${unitNo}-`);
        const b = document.getElementById(`cmp-prog-${unitNo}`);
        if (b) { b.textContent = `${done}/${total}`; b.classList.toggle("is-ready", done >= total && total > 0); }
      };
      const paintCmp = (val, silent = false) => {
        const ok = valid.includes(val);
        row.querySelectorAll("[data-cmp-pick]").forEach((b) => {
          b.classList.remove("is-right", "is-wrong");
          if (valid.includes(b.dataset.cmpPick)) b.classList.add("is-right");
          else if (b.dataset.cmpPick === val && !ok) b.classList.add("is-wrong");
        });
        if (!silent) AudioEngine.chime(ok ? "ok" : "retry");
        if (fb) {
          fb.className = `wb-cmp-fb exp-detail-box ${ok ? "is-ok" : "is-bad"}`;
          const renderCmp = (ex) => {
            const specific = ex && ex.cmp && ex.cmp[rKey] ? (isZh ? ex.cmp[rKey].zh : ex.cmp[rKey].vi) : cmpTip;
            fb.innerHTML = ok
              ? `<div><strong>✓ ${isZh ? `正确（可填：${valid.join(" / ")}）` : `Chính xác! (Đáp án SGK: ${valid.join(" / ")})`}</strong></div>
                 ${specific ? `<div class="exp-sub">${Components.esc(specific)}</div>` : ""}`
              : `<div><strong>✕ ${isZh ? `你选了“${Components.esc(val)}” — 此处应填“${valid.join(" / ")}”。` : `Bạn chọn “${Components.esc(val)}” — chưa phù hợp ở câu này! Đáp án đúng: “${valid.join(" / ")}”.`}</strong></div>
                 ${specific ? `<div class="exp-sub"><strong>${isZh ? "具体原因：" : "Giải thích cụ thể: "}</strong>${Components.esc(specific)}</div>` : ""}`;
          };
          renderCmp(this._expCache);
          if (!this._expCache) this.loadExplanations().then((ex) => { if (ex && fb.isConnected) renderCmp(ex); });
        }
      };
      const savedCmp = ProgressStore.get("cmp", rKey, null);
      if (savedCmp !== null) paintCmp(savedCmp, true);
      row.querySelectorAll("[data-cmp-pick]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const val = btn.dataset.cmpPick;
          ProgressStore.set("cmp", rKey, val);
          paintCmp(val, false);
          updateCmpBadge();
        });
      });
    });

    container.querySelector('[data-reset-drill="cmp"]')?.addEventListener("click", () => {
      ProgressStore.clearPrefix("cmp", `${unitNo}-`);
      this.renderOfficialTextbookDrills(container, txObj, unitNo);
    });

    container.querySelectorAll("[data-ext-row]").forEach((row) => {
      const ans = row.dataset.ans;
      const fb = row.querySelector(".wb-ext-fb");
      const rKey = `${unitNo}-${row.dataset.extRow}`;
      const updateExtBadge = () => {
        const total = container.querySelectorAll("[data-ext-row]").length;
        const done = ProgressStore.countPrefix("ext", `${unitNo}-`);
        const b = document.getElementById(`ext-prog-${unitNo}`);
        if (b) { b.textContent = `${done}/${total}`; b.classList.toggle("is-ready", done >= total && total > 0); }
      };
      const paintExt = (val, silent = false) => {
        const ok = val === ans;
        row.querySelectorAll("[data-ext-pick]").forEach((b) => {
          b.classList.remove("is-right", "is-wrong");
          if (b.dataset.extPick === ans) b.classList.add("is-right");
          else if (b.dataset.extPick === val && !ok) b.classList.add("is-wrong");
        });
        if (!silent) AudioEngine.chime(ok ? "ok" : "retry");
        if (fb) {
          fb.className = `wb-ext-fb exp-detail-box ${ok ? "is-ok" : "is-bad"}`;
          const renderExt = (ex) => {
            const gMap = (ex && ex.ext_gloss) || {};
            const aI = gMap[ans] || {};
            const pI = gMap[val] || {};
            const fmt = (w, info) => `“${Components.esc(w)}”${info.py ? ` (${Components.esc(info.py)})` : ""}${!isZh && info.vi ? ` — ${Components.esc(info.vi)}` : ""}`;
            fb.innerHTML = ok
              ? `<div><strong>✓ ${isZh ? `正确：${fmt(ans, aI)}` : `Chính xác: ${fmt(ans, aI)}`}</strong></div>`
              : `<div><strong>✕ ${isZh ? `你选了 ${fmt(val, pI)}，词义与空缺处不符。` : `Bạn chọn ${fmt(val, pI)} — khác nghĩa với chỗ trống cần điền.`}</strong></div>
                 <div class="exp-sub"><strong>✓ ${isZh ? "应填：" : "Đáp án đúng: "}</strong>${fmt(ans, aI)}</div>`;
          };
          renderExt(this._expCache);
          if (!this._expCache) this.loadExplanations().then((ex) => { if (ex && fb.isConnected) renderExt(ex); });
        }
      };
      const savedExt = ProgressStore.get("ext", rKey, null);
      if (savedExt !== null) paintExt(savedExt, true);
      row.querySelectorAll("[data-ext-pick]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const val = btn.dataset.extPick;
          ProgressStore.set("ext", rKey, val);
          paintExt(val, false);
          updateExtBadge();
        });
      });
    });

    container.querySelector('[data-reset-drill="ext"]')?.addEventListener("click", () => {
      ProgressStore.clearPrefix("ext", `${unitNo}-`);
      this.renderOfficialTextbookDrills(container, txObj, unitNo);
    });
  },

  /* ============================================================
     OFFICIAL WORKBOOK READING STUDIO (二、阅读 · 第23–43题, ALL 10 UNITS)
     ============================================================ */
  renderWorkbookReadingStudio(stage, wbReadings, unitNoFilter = 0) {
    const isZh = I18N.isZh();
    if (!wbReadings || !wbReadings.length) {
      stage.innerHTML = `<div class="card center" style="padding:28px; color:var(--text-muted)">${isZh ? "暂无本课阅读原题。" : "Chưa có đề Đọc cho bài này."}</div>`;
      return;
    }

    const renderBank = (opts) => `
      <div class="wb-wordbank">
        ${Object.entries(opts || {}).map(([k, v]) => `<span class="wb-bank-pill"><strong>${k}</strong>${Components.esc(v)}</span>`).join("")}
      </div>`;

    const buildUnitHtml = (u, uIdx) => {
      const p1s = u.p1_sent || { options: {}, items: [] };
      const p1d = u.p1_dial || { options: {}, items: [] };
      const p2 = u.p2_order || { items: [] };
      const p3 = u.p3_mcq || { items: [] };
      const openFirst = unitNoFilter > 0 || uIdx === 0;
      const letters = ["A", "B", "C", "D", "E"];
      const orders = ["ABC", "ACB", "BAC", "BCA", "CAB", "CBA"];

      const headBanner = unitNoFilter === 0
        ? `<div style="font-size:13px; font-weight:800; color:#8A3D4C; margin:10px 0 4px">${isZh ? `第${u.unit_no}课 · ${Components.esc(u.unit_title_zh)}` : `Bài ${u.unit_no} · ${Components.esc(u.unit_title_zh)} — ${Components.esc(u.unit_title_vi)}`}</div>`
        : "";

      return `
        ${headBanner}
        <details class="wb-acc" ${openFirst ? "open" : ""}>
          <summary class="wb-acc-sum">
            <div class="row" style="gap:10px">
              <span class="pill pill-primary">${isZh ? `第${u.unit_no}课` : `Bài ${u.unit_no}`}</span>
              <strong>${isZh ? `阅读 · 第一部分（选词填空 · 第${p1s.range || "23–26"}题）` : `Phần 1A · Chọn từ điền câu (Q${p1s.range || "23–26"})`}</strong>
            </div>
            <span class="wb-acc-chev">▾</span>
          </summary>
          <div class="wb-acc-body stack-sm">
            ${renderBank(p1s.options)}
            ${p1s.example ? `<div style="font-size:13.5px; color:var(--text-muted); padding:6px 10px; background:var(--bg-canvas); border-radius:10px">${isZh ? "例如：" : "Ví dụ sách: "}<span style="font-family:var(--font-zh)">${Components.esc(p1s.example.prompt)}</span></div>` : ""}
            ${(p1s.items || []).map((it) => `
              <div class="tb-drill-block" data-wbr-q="${u.unit_no}-${it.no}" data-ans="${it.answer}">
                <div style="font-family:var(--font-zh); font-size:17px; line-height:1.65"><strong>${it.no}.</strong> ${Components.esc(it.prompt)}</div>
                <div class="wb-choice-row">
                  ${Object.keys(p1s.options || {}).map((k) => `<button type="button" class="wb-choice-btn" data-wbr-pick="${k}">${k} ${Components.esc(p1s.options[k])}</button>`).join("")}
                  <span class="wb-r-fb" style="font-size:13px; font-weight:700; align-self:center; margin-left:6px"></span>
                </div>
              </div>`).join("")}
          </div>
        </details>

        <details class="wb-acc">
          <summary class="wb-acc-sum">
            <div class="row" style="gap:10px">
              <span class="pill pill-primary">${isZh ? `第${u.unit_no}课` : `Bài ${u.unit_no}`}</span>
              <strong>${isZh ? `阅读 · 第一部分（对话填空 · 第${p1d.range || "27–30"}题）` : `Phần 1B · Chọn từ điền hội thoại (Q${p1d.range || "27–30"})`}</strong>
            </div>
            <span class="wb-acc-chev">▾</span>
          </summary>
          <div class="wb-acc-body stack-sm">
            ${renderBank(p1d.options)}
            ${p1d.example ? `<div style="font-size:13.5px; color:var(--text-muted); padding:6px 10px; background:var(--bg-canvas); border-radius:10px">${isZh ? "例如：" : "Ví dụ sách: "}<span style="font-family:var(--font-zh)">A: ${Components.esc(p1d.example.a)} / B: ${Components.esc(p1d.example.b)}</span></div>` : ""}
            ${(p1d.items || []).map((it) => `
              <div class="tb-drill-block" data-wbr-q="${u.unit_no}-${it.no}" data-ans="${it.answer}">
                <div style="font-family:var(--font-zh); font-size:17px; line-height:1.65">
                  <div><strong>${it.no}.</strong> A：${Components.esc(it.a)}</div>
                  <div style="padding-left:22px">B：${Components.esc(it.b)}</div>
                </div>
                <div class="wb-choice-row">
                  ${Object.keys(p1d.options || {}).map((k) => `<button type="button" class="wb-choice-btn" data-wbr-pick="${k}">${k} ${Components.esc(p1d.options[k])}</button>`).join("")}
                  <span class="wb-r-fb" style="font-size:13px; font-weight:700; align-self:center; margin-left:6px"></span>
                </div>
              </div>`).join("")}
          </div>
        </details>

        <details class="wb-acc">
          <summary class="wb-acc-sum">
            <div class="row" style="gap:10px">
              <span class="pill pill-primary">${isZh ? `第${u.unit_no}课` : `Bài ${u.unit_no}`}</span>
              <strong>${isZh ? `阅读 · 第二部分（排列顺序 · 第${p2.range || "31–34"}题）` : `Phần 2 · Sắp xếp thứ tự câu ABC (Q${p2.range || "31–34"})`}</strong>
            </div>
            <span class="wb-acc-chev">▾</span>
          </summary>
          <div class="wb-acc-body stack-sm">
            ${(p2.items || []).map((it) => `
              <div class="tb-drill-block" data-wbr-q="${u.unit_no}-${it.no}" data-ans="${it.answer}">
                <div style="font-family:var(--font-zh); font-size:16.5px; line-height:1.7">
                  <div><strong>${it.no}.</strong></div>
                  <div><strong>A</strong> ${Components.esc(it.A)}</div>
                  <div><strong>B</strong> ${Components.esc(it.B)}</div>
                  <div><strong>C</strong> ${Components.esc(it.C)}</div>
                </div>
                <div class="wb-choice-row">
                  ${orders.map((ord) => `<button type="button" class="wb-choice-btn" data-wbr-pick="${ord}">${ord}</button>`).join("")}
                  <span class="wb-r-fb" style="font-size:13px; font-weight:700; align-self:center; margin-left:6px"></span>
                </div>
              </div>`).join("")}
          </div>
        </details>

        <details class="wb-acc">
          <summary class="wb-acc-sum">
            <div class="row" style="gap:10px">
              <span class="pill pill-primary">${isZh ? `第${u.unit_no}课` : `Bài ${u.unit_no}`}</span>
              <strong>${isZh ? `阅读 · 第三部分（短文理解 · 第${p3.range || "35–43"}题）` : `Phần 3 · Đọc hiểu chọn đáp án A/B/C/D (Q${p3.range || "35–43"})`}</strong>
            </div>
            <span class="wb-acc-chev">▾</span>
          </summary>
          <div class="wb-acc-body stack-sm">
            ${(p3.items || []).map((it) => `
              <div class="tb-drill-block" data-wbr-q="${u.unit_no}-${it.no}" data-ans="${it.answer}">
                ${it.passage ? `<div class="wb-passage-box">${it.group ? `<span class="pill" style="font-size:11px; margin-right:6px">Q${Components.esc(it.group)}</span>` : ""}${this.makeClickableZh(it.passage)}</div>` : ""}
                <div style="font-family:var(--font-zh); font-size:16.5px; font-weight:700"><strong>${it.no}.</strong> ★ ${Components.esc(it.q)}</div>
                <div class="wb-mcq-grid" style="margin-top:8px">
                  ${(it.options || []).map((opt, oi) => `<button type="button" class="wb-opt-btn wb-mcq-btn" data-wbr-pick="${letters[oi]}">${Components.esc(opt)}</button>`).join("")}
                </div>
                <div class="wb-r-fb" style="font-size:13px; font-weight:700; margin-top:6px"></div>
              </div>`).join("")}
          </div>
        </details>
      `;
    };

    stage.innerHTML = `
      <div class="stack-md">
        <div class="align-note-bar">
          📖 ${isZh ? "严格依据《HSK标准教程4上 练习册》二、阅读原题（第23–43题，无自编题）。点击任意汉字可即时查词。" : "Bám sát <strong>100% nguyên văn Sách bài tập Giáo trình chuẩn HSK 4 · Tập 1</strong> (Mục 二、阅读 · Q23–43, <strong>không tự bịa thêm đề ngoài</strong>). Chạm bất kỳ chữ Hán nào trong đoạn văn để tra nhanh."}
        </div>
        ${wbReadings.map(buildUnitHtml).join("")}
      </div>
    `;

    stage.querySelectorAll("[data-lookup-zh]").forEach((el) => {
      el.addEventListener("click", (e) => { e.stopPropagation(); Components.openDictPopover(el.dataset.lookupZh, el); });
    });

    stage.querySelectorAll("[data-wbr-q]").forEach((block) => {
      const qKey = block.dataset.wbrQ;
      const ans = block.dataset.ans;
      const fb = block.querySelector(".wb-r-fb");
      const paintR = (val, silent = false) => {
        const ok = val === ans;
        let ansLabel = "";
        let pickedLabel = "";
        block.querySelectorAll("[data-wbr-pick]").forEach((b) => {
          b.classList.remove("is-right", "is-wrong", "picked");
          if (b.dataset.wbrPick === val) {
            b.classList.add(ok ? "is-right" : "is-wrong");
            pickedLabel = b.textContent.trim();
          }
          if (b.dataset.wbrPick === ans) {
            b.classList.add("is-right");
            ansLabel = b.textContent.trim();
          }
        });
        if (!silent) { AudioEngine.chime(ok ? "ok" : "retry"); CatStickers.pop(ok); }
        if (fb) {
          fb.className = `wb-r-fb exp-detail-box ${ok ? "is-ok" : "is-bad"}`;
          const renderR = (ex) => {
            const info = (ex && ex.wbr && ex.wbr[qKey]) || null;
            const gMap = (ex && ex.wbr_gloss) || {};
            if (info && info.type === "fill") {
              const pWord = (pickedLabel || "").replace(/^[A-F]\s*/, "").trim();
              const aWord = info.ans_word || (ansLabel || "").replace(/^[A-F]\s*/, "").trim();
              const pInfo = gMap[pWord] || {};
              const aInfo = gMap[aWord] || info;
              const fmt = (lbl, w, inf) => `${Components.esc(lbl || w)}${inf.py ? ` (${Components.esc(inf.py)})` : ""}${!isZh && inf.vi ? ` — ${Components.esc(inf.vi)}` : ""}`;
              fb.innerHTML = ok
                ? `<div><strong>✓ ${isZh ? `回答正确：${fmt(ansLabel, aWord, aInfo)}` : `Chính xác: ${fmt(ansLabel, aWord, aInfo)}`}</strong></div>`
                : `<div><strong>✕ ${isZh ? `你选了 ${fmt(pickedLabel, pWord, pInfo)}，词义或搭配不符合本题。` : `Bạn chọn ${fmt(pickedLabel, pWord, pInfo)} — chưa phù hợp ngữ cảnh / từ loại ở chỗ trống này.`}</strong></div>
                   <div class="exp-sub"><strong>✓ ${isZh ? "正确答案：" : "Đáp án đúng: "}</strong>${fmt(ansLabel, aWord, aInfo)}</div>`;
            } else if (info && info.type === "order") {
              fb.innerHTML = ok
                ? `<div><strong>✓ ${isZh ? `顺序正确：${Components.esc(info.order)}` : `Đúng thứ tự: ${Components.esc(info.order)}`}</strong></div>`
                : `<div><strong>✕ ${isZh ? `你选了 ${Components.esc(val)} — 正确顺序为 ${Components.esc(info.order)}。` : `Bạn chọn ${Components.esc(val)} — chưa logic. Thứ tự đúng: ${Components.esc(info.order)}.`}</strong></div>
                   ${info.first_zh ? `<div class="exp-sub">${isZh ? `首句引出：“${Components.esc(info.first_zh)}”` : `Câu mở đầu: “${Components.esc(info.first_zh)}”`}</div>` : ""}`;
            } else if (info && info.type === "mcq") {
              fb.innerHTML = ok
                ? `<div><strong>✓ ${isZh ? `回答正确：${Components.esc(ansLabel || ans)}` : `Chính xác: ${Components.esc(ansLabel || ans)}`}</strong></div>
                   ${info.clue_zh ? `<div class="exp-sub">${isZh ? `原文依据：“${Components.esc(info.clue_zh)}”` : `<strong>Dẫn chứng đoạn văn:</strong> “${Components.esc(info.clue_zh)}”`}</div>` : ""}`
                : `<div><strong>✕ ${isZh ? `你选了“${Components.esc(pickedLabel)}” — 与短文信息不符。` : `Bạn chọn “${Components.esc(pickedLabel)}” — chưa khớp ý trong đoạn văn.`}</strong></div>
                   <div class="exp-sub"><strong>✓ ${isZh ? "正确答案：" : "Đáp án đúng: "}</strong>${Components.esc(ansLabel || ans)}</div>
                   ${info.clue_zh ? `<div class="exp-sub">${isZh ? `原文依据：“${Components.esc(info.clue_zh)}”` : `<strong>Dẫn chứng gốc:</strong> “${Components.esc(info.clue_zh)}”`}</div>` : ""}`;
            } else {
              fb.innerHTML = ok
                ? `<div><strong>✓ ${Components.esc(ansLabel || ans)}</strong></div>`
                : `<div><strong>✕ ${isZh ? `你选了 ${Components.esc(val)}，正确答案：${Components.esc(ansLabel || ans)}` : `Bạn chọn ${Components.esc(val)} — Đáp án đúng: ${Components.esc(ansLabel || ans)}`}</strong></div>`;
            }
          };
          renderR(this._expCache);
          if (!this._expCache) this.loadExplanations().then((ex) => { if (ex && fb.isConnected) renderR(ex); });
        }
      };
      const savedR = ProgressStore.get("wbr", qKey, null);
      if (savedR !== null) paintR(savedR, true);
      block.querySelectorAll("[data-wbr-pick]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const val = btn.dataset.wbrPick;
          ProgressStore.set("wbr", qKey, val);
          paintR(val, false);
          const ok = val === ans;
          API.logSkillAttempt({ skill: "reading", item_id: `wbr-${qKey}`, score: ok ? 100 : 40, is_correct: ok }).catch(() => {});
        });
      });
    });
  },

  /* ============================================================
     OFFICIAL WORKBOOK WRITING STUDIO (三、书写 · 第44–50题, ALL 10 UNITS)
     ============================================================ */
  renderWorkbookWritingStudio(stage, wbWritings, unitNoFilter = 0) {
    const isZh = I18N.isZh();
    if (!wbWritings || !wbWritings.length) {
      stage.innerHTML = `<div class="card center" style="padding:28px; color:var(--text-muted)">${isZh ? "暂无本课书写原题。" : "Chưa có đề Viết cho bài này."}</div>`;
      return;
    }

    const buildUnitHtml = (u, uIdx) => {
      const p1 = u.p1_order || { items: [] };
      const p2 = u.p2_pic || { items: [] };
      const openFirst = unitNoFilter > 0 || uIdx === 0;
      const headBanner = unitNoFilter === 0
        ? `<div style="font-size:13px; font-weight:800; color:#8A3D4C; margin:10px 0 4px">${isZh ? `第${u.unit_no}课 · ${Components.esc(u.unit_title_zh)}` : `Bài ${u.unit_no} · ${Components.esc(u.unit_title_zh)} — ${Components.esc(u.unit_title_vi)}`}</div>`
        : "";

      return `
        ${headBanner}
        <details class="wb-acc" ${openFirst ? "open" : ""}>
          <summary class="wb-acc-sum">
            <div class="row" style="gap:10px">
              <span class="pill pill-primary">${isZh ? `第${u.unit_no}课` : `Bài ${u.unit_no}`}</span>
              <strong>${isZh ? `书写 · 第一部分（连词成句 · 第${p1.range || "44–48"}题）` : `Phần 1 · Sắp xếp từ thành câu hoàn chỉnh (Q${p1.range || "44–48"})`}</strong>
            </div>
            <span class="wb-acc-chev">▾</span>
          </summary>
          <div class="wb-acc-body stack-sm">
            ${(p1.items || []).map((it) => `
              <div class="tb-drill-block" data-wbw-order="${u.unit_no}-${it.no}" data-ans="${Components.esc(it.answer)}">
                <div style="font-size:14px; font-weight:700; color:var(--text-muted)">${it.no}. ${isZh ? "点击词语卡片组句：" : "Chạm lần lượt các mảnh từ để ghép câu:"}</div>
                <div class="wb-order-tiles">
                  ${(it.tokens || []).map((tok, ti) => `<button type="button" class="wb-tile-btn" data-tok-idx="${ti}" data-tok="${Components.esc(tok)}">${Components.esc(tok)}</button>`).join("")}
                </div>
                <div class="wb-order-answer" data-ans-box><span style="font-size:13px; color:var(--text-soft); font-family:var(--font-ui)">${isZh ? "（点击上方词语）" : "(chọn các từ phía trên)"}</span></div>
                <div class="wb-choice-row">
                  <button type="button" class="btn btn-primary btn-sm" data-wbw-check>${Components.esc(I18N.t("check_btn"))}</button>
                  <button type="button" class="btn btn-soft btn-sm" data-wbw-reset>${Components.esc(I18N.t("reset_btn"))}</button>
                  <span class="wb-w-fb" style="font-size:13px; font-weight:700; align-self:center; margin-left:6px"></span>
                </div>
              </div>`).join("")}
          </div>
        </details>

        <details class="wb-acc">
          <summary class="wb-acc-sum">
            <div class="row" style="gap:10px">
              <span class="pill pill-primary">${isZh ? `第${u.unit_no}课` : `Bài ${u.unit_no}`}</span>
              <strong>${isZh ? `书写 · 第二部分（看图造句 · 第${p2.range || "49–50"}题）` : `Phần 2 · Nhìn tranh đặt câu với từ cho sẵn (Q${p2.range || "49–50"})`}</strong>
            </div>
            <span class="wb-acc-chev">▾</span>
          </summary>
          <div class="wb-acc-body stack-md">
            ${(p2.items || []).map((it) => `
              <div class="wb-pic-card" data-wbw-pic="${u.unit_no}-${it.no}" data-kw="${Components.esc(it.keyword)}" data-sample="${Components.esc(it.sample)}">
                <img src="${Components.esc(it.img_url)}" alt="${Components.esc(it.keyword)}" loading="lazy" />
                <div class="stack-sm">
                  <div class="row" style="gap:8px; align-items:center">
                    <strong>${it.no}.</strong>
                    <span class="pill pill-primary" style="font-family:var(--font-zh); font-size:17px">${Components.esc(it.keyword)}</span>
                    <button type="button" class="btn btn-soft btn-sm" data-speak-text="${Components.esc(it.keyword)}" style="min-height:28px; padding:2px 8px">${Icons.speaker}</button>
                  </div>
                  <input class="input" data-pic-input placeholder="${isZh ? `请用“${it.keyword}”写一个完整句子…` : `Nhập câu tiếng Trung có chứa từ “${it.keyword}”…`}" />
                  <div class="wb-choice-row" style="margin-top:2px">
                    <button type="button" class="btn btn-primary btn-sm" data-pic-check>${isZh ? "检查关键词" : "Chấm & Xem câu mẫu"}</button>
                    <span class="wb-p-fb" style="font-size:13px; font-weight:700; align-self:center; margin-left:6px"></span>
                  </div>
                  <div class="wb-pic-sample" style="display:none; padding:8px 10px; border-radius:10px; background:var(--bg-surface); border:1px solid var(--border); font-size:15px">
                    <span style="font-size:12px; color:var(--text-muted); font-weight:700">${isZh ? "参考答案：" : "Câu mẫu sách BT: "}</span>
                    <strong style="font-family:var(--font-zh); font-size:17px">${Components.esc(it.sample)}</strong>
                  </div>
                </div>
              </div>`).join("")}
          </div>
        </details>
      `;
    };

    stage.innerHTML = `
      <div class="stack-md">
        <div class="align-note-bar">
          ✍️ ${isZh ? "严格依据《HSK标准教程4上 练习册》三、书写原题（第44–50题，含原书插图，无自编题）。" : "Bám sát <strong>100% nguyên văn Sách bài tập HSK 4 · Tập 1</strong> (Mục 三、书写 · Q44–50, <strong>kèm ảnh cắt gốc từ sách</strong> cho câu 49–50)."}
        </div>
        ${wbWritings.map(buildUnitHtml).join("")}
      </div>
    `;

    // Wire Q44–48 word ordering (auto-saved tokens + checked result per item)
    stage.querySelectorAll("[data-wbw-order]").forEach((block) => {
      const qKey = block.dataset.wbwOrder;
      const targetClean = (block.dataset.ans || "").replace(/[。？！，、,.?!\s]/g, "");
      const box = block.querySelector("[data-ans-box]");
      const fb = block.querySelector(".wb-w-fb");
      const rawSaved = ProgressStore.get("wbw_order", qKey, null);
      let picked = Array.isArray(rawSaved) ? rawSaved : ((rawSaved && rawSaved.picked) || []);
      let wasChecked = !Array.isArray(rawSaved) && !!(rawSaved && rawSaved.checked);

      const renderPicked = () => {
        if (!picked.length) {
          box.innerHTML = `<span style="font-size:13px; color:var(--text-soft); font-family:var(--font-ui)">${isZh ? "（点击上方词语）" : "(chọn các từ phía trên)"}</span>`;
        } else {
          box.textContent = picked.map((p) => p.tok).join("");
        }
        const usedIdx = new Set(picked.map((p) => String(p.idx)));
        block.querySelectorAll("[data-tok-idx]").forEach((b) => { b.disabled = usedIdx.has(String(b.dataset.tokIdx)); });
      };
      const showCheck = (silent = false) => {
        const userStr = picked.map((p) => p.tok).join("").replace(/[。？！，、,.?!\s]/g, "");
        const ok = userStr === targetClean;
        if (!silent) { AudioEngine.chime(ok ? "ok" : "retry"); CatStickers.pop(ok); }
        if (fb) {
          fb.className = `wb-w-fb exp-detail-box ${ok ? "is-ok" : "is-bad"}`;
          fb.innerHTML = ok
            ? `<div><strong>✓ ${isZh ? "语序完全正确：" : "Chính xác! Câu chuẩn: "}${Components.esc(block.dataset.ans)}</strong></div>`
            : `<div><strong>✕ ${isZh ? `你排的是：“${Components.esc(picked.map((p) => p.tok).join(""))}” — 语序有误。` : `Bạn xếp: “${Components.esc(picked.map((p) => p.tok).join(""))}” — chưa đúng trật tự tiếng Trung.`}</strong></div>
               <div class="exp-sub"><strong>✓ ${isZh ? "正确语序：" : "Câu chuẩn: "}</strong>${Components.esc(block.dataset.ans)}</div>`;
        }
        return ok;
      };
      renderPicked();
      if (wasChecked && picked.length) showCheck(true);

      block.querySelectorAll("[data-tok-idx]").forEach((btn) => {
        btn.addEventListener("click", () => {
          picked.push({ idx: btn.dataset.tokIdx, tok: btn.dataset.tok });
          wasChecked = false;
          ProgressStore.set("wbw_order", qKey, { picked, checked: false, ok: false });
          renderPicked();
        });
      });

      block.querySelector("[data-wbw-reset]")?.addEventListener("click", () => {
        picked = [];
        wasChecked = false;
        ProgressStore.del("wbw_order", qKey);
        if (fb) { fb.innerHTML = ""; fb.className = "wb-w-fb"; }
        renderPicked();
      });

      block.querySelector("[data-wbw-check]")?.addEventListener("click", () => {
        wasChecked = true;
        const ok = showCheck(false);
        ProgressStore.set("wbw_order", qKey, { picked, checked: true, ok });
        API.logSkillAttempt({ skill: "writing", item_id: `wbw-${qKey}`, score: ok ? 100 : 40, is_correct: ok }).catch(() => {});
      });
    });

    // Wire Q49–50 picture sentence builder (auto-saved draft + checked state + IME flush)
    stage.querySelectorAll("[data-wbw-pic]").forEach((card) => {
      const qKey = card.dataset.wbwPic;
      const kw = card.dataset.kw || "";
      const input = card.querySelector("[data-pic-input]");
      const fb = card.querySelector(".wb-p-fb");
      const sampleEl = card.querySelector(".wb-pic-sample");

      const rawPic = ProgressStore.get("wbw_pic", qKey, null);
      const picState = typeof rawPic === "string" ? { text: rawPic, checked: false, ok: false } : (rawPic || { text: "", checked: false, ok: false });
      if (picState.text && input) input.value = picState.text;

      const renderPicCheck = (val, silent = false) => {
        const hasKw = val.includes(kw);
        const longEnough = val.replace(/[^\u4e00-\u9fff]/g, "").length >= 4;
        const ok = hasKw && longEnough;
        if (sampleEl) sampleEl.style.display = "block";
        if (!silent) { AudioEngine.chime(ok ? "ok" : "retry"); if (ok) CatStickers.pop(true); }
        if (fb) {
          fb.className = `wb-p-fb exp-detail-box ${ok ? "is-ok" : "is-bad"}`;
          fb.innerHTML = ok
            ? `<div><strong>✓ ${isZh ? "包含关键词，句子完整！" : `Đạt yêu cầu (đã dùng từ “${Components.esc(kw)}” và đủ ≥4 chữ Hán)!`}</strong></div>`
            : `<div><strong>✕ ${!hasKw ? (isZh ? `缺少关键词“${Components.esc(kw)}”。` : `Thiếu từ khóa bắt buộc “${Components.esc(kw)}”.`) : (isZh ? "句子太短（至少 4 个汉字）。" : "Câu còn quá ngắn (cần ≥4 chữ Hán hoàn chỉnh).")}</strong></div>`;
        }
        return ok;
      };
      if (picState.checked && picState.text) renderPicCheck(picState.text.trim(), true);

      const savePicDraft = () => {
        const txt = input ? input.value : "";
        picState.text = txt;
        if (txt || picState.checked) ProgressStore.set("wbw_pic", qKey, { ...picState });
        else ProgressStore.del("wbw_pic", qKey);
      };
      ["input", "compositionend", "change", "blur"].forEach((ev) => input?.addEventListener(ev, savePicDraft));

      card.querySelector("[data-pic-check]")?.addEventListener("click", () => {
        const val = (input.value || "").trim();
        picState.text = input.value || "";
        picState.checked = true;
        picState.ok = renderPicCheck(val, false);
        ProgressStore.set("wbw_pic", qKey, { ...picState });
        API.logSkillAttempt({ skill: "writing", item_id: `wbwp-${qKey}`, score: picState.ok ? 100 : 40, is_correct: picState.ok }).catch(() => {});
      });
    });
  },

  /* ============================================================
     SHARED DETAILED PER-STROKE ANALYZER & DIAGNOSTIC UI (v58)
     Used by BOTH Viết -> Tập viết 田字格 AND Cue Card / Thẻ đã lưu inline pad
     ============================================================ */
  _analyzeStrokeAttempt(userStrokes, sd) {
    const totalStrokes = (sd && Array.isArray(sd.m)) ? sd.m.length : 0;
    const polyLen = (pts) => {
      let sum = 0;
      for (let i = 1; i < pts.length; i++) sum += Math.hypot(pts[i].x - pts[i - 1].x, pts[i].y - pts[i - 1].y);
      return sum;
    };
    const resample5 = (pts) => {
      if (!pts || !pts.length) return [];
      const arr = pts.map((p) => (Array.isArray(p) ? { x: p[0], y: p[1] } : p));
      if (arr.length === 1) return [arr[0], arr[0], arr[0], arr[0], arr[0]];
      const tot = polyLen(arr);
      if (tot < 1) return [arr[0], arr[0], arr[0], arr[0], arr[0]];
      const out = [];
      for (let t = 0; t <= 4; t++) {
        const targetD = (tot * t) / 4;
        let acc = 0;
        let picked = arr[arr.length - 1];
        for (let i = 1; i < arr.length; i++) {
          const seg = Math.hypot(arr[i].x - arr[i - 1].x, arr[i].y - arr[i - 1].y);
          if (acc + seg >= targetD) {
            const frac = seg > 0 ? (targetD - acc) / seg : 0;
            picked = { x: arr[i - 1].x + frac * (arr[i].x - arr[i - 1].x), y: arr[i - 1].y + frac * (arr[i].y - arr[i - 1].y) };
            break;
          }
          acc += seg;
        }
        out.push(picked);
      }
      return out;
    };
    const meanDist5 = (a5, b5) => {
      let sum = 0;
      for (let i = 0; i < 5; i++) sum += Math.hypot(a5[i].x - b5[i].x, a5[i].y - b5[i].y);
      return sum / 5;
    };

    const userStrokeStatus = new Array(userStrokes.length).fill("bad");
    const strokeDetails = Array.from({ length: totalStrokes }, (_, j) => ({
      expectedIdx: j + 1,
      actualOrder: -1,
      status: "miss",
      accuracy: 0,
      lenPct: 0,
      dirOk: false,
      orderOk: false,
    }));

    if (!userStrokes.length || !totalStrokes) {
      return {
        completed_strokes: 0,
        order_errors: 0,
        direction_errors: 0,
        shape_accuracy: 0,
        extra_strokes: 0,
        short_strokes: 0,
        stray_strokes: 0,
        userStrokeStatus,
        strokeDetails,
      };
    }

    const expResampled = sd.m.map((m) => resample5(m));
    const expLens = sd.m.map((m) => polyLen((m || []).map((p) => ({ x: p[0], y: p[1] }))));

    const usedExp = new Set();
    const matchedSeq = []; // [{ expJ, userI }]
    const perStrokeShape = new Array(totalStrokes).fill(0);
    let directionErrors = 0;
    let shortStrokes = 0;
    let strayStrokes = 0;

    userStrokes.forEach((ust, ui) => {
      const gPts = ust.gPts || [];
      if (!gPts.length) return;
      const u5 = resample5(gPts);
      const uLen = polyLen(gPts);

      let bestJ = -1;
      let bestD = Infinity;
      for (let j = 0; j < totalStrokes; j++) {
        if (usedExp.has(j)) continue;
        const d = meanDist5(u5, expResampled[j]);
        if (d < bestD) { bestD = d; bestJ = j; }
      }
      if (bestJ === -1 || bestD > 360) {
        strayStrokes++;
        userStrokeStatus[ui] = "bad";
        return;
      }

      const eLen = Math.max(40, expLens[bestJ]);
      const lenRatio = uLen / eLen;
      const lenPct = Math.round(lenRatio * 100);
      const e5 = expResampled[bestJ];

      const udx = u5[4].x - u5[0].x, udy = u5[4].y - u5[0].y;
      const edx = e5[4].x - e5[0].x, edy = e5[4].y - e5[0].y;
      const cosChord = (udx * edx + udy * edy) / ((Math.hypot(udx, udy) || 1) * (Math.hypot(edx, edy) || 1));

      const uix = u5[2].x - u5[0].x, uiy = u5[2].y - u5[0].y;
      const eix = e5[2].x - e5[0].x, eiy = e5[2].y - e5[0].y;
      const cosInit = (uix * eix + uiy * eiy) / ((Math.hypot(uix, uiy) || 1) * (Math.hypot(eix, eiy) || 1));

      const isDot = eLen < 170;
      const dirOk = isDot ? bestD < 300 : (cosChord >= 0.24 || cosInit >= 0.30);
      if (!dirOk) directionErrors++;

      if (lenRatio < 0.45 && eLen >= 160) {
        shortStrokes++;
        const partial = Math.max(0.15, lenRatio * 0.6);
        perStrokeShape[bestJ] = Math.max(perStrokeShape[bestJ], partial);
        strokeDetails[bestJ] = {
          expectedIdx: bestJ + 1,
          actualOrder: ui + 1,
          status: "short",
          accuracy: Math.round(partial * 100),
          lenPct,
          dirOk,
          orderOk: true,
        };
        userStrokeStatus[ui] = "bad";
        return;
      }

      usedExp.add(bestJ);
      matchedSeq.push({ expJ: bestJ, userI: ui });
      const geoAcc = Math.max(0.25, Math.min(1.0, 1.0 - bestD / 520));
      const lenPenalty = lenRatio < 0.72 ? lenRatio / 0.72 : (lenRatio > 1.45 ? 1.45 / lenRatio : 1.0);
      const finalAcc = Math.min(1.0, geoAcc * lenPenalty);
      perStrokeShape[bestJ] = finalAcc;

      strokeDetails[bestJ] = {
        expectedIdx: bestJ + 1,
        actualOrder: ui + 1,
        status: !dirOk ? "warn_dir" : (finalAcc < 0.5 ? "weak_pos" : "ok"),
        accuracy: Math.round(finalAcc * 100),
        lenPct,
        dirOk,
        orderOk: true,
      };
      userStrokeStatus[ui] = !dirOk ? "warn" : (finalAcc < 0.5 ? "bad" : "ok");
    });

    let orderErrors = 0;
    for (let a = 0; a < matchedSeq.length; a++) {
      let inverted = false;
      for (let b = a + 1; b < matchedSeq.length; b++) {
        if (matchedSeq[a].expJ > matchedSeq[b].expJ) { inverted = true; break; }
      }
      if (inverted) {
        orderErrors++;
        const { expJ, userI } = matchedSeq[a];
        const det = strokeDetails[expJ];
        det.orderOk = false;
        det.status = !det.dirOk ? "warn_both" : "warn_order";
        if (userStrokeStatus[userI] === "ok") userStrokeStatus[userI] = "warn";
      }
    }

    const avgShape = perStrokeShape.reduce((a, b) => a + b, 0) / Math.max(1, totalStrokes);
    return {
      completed_strokes: usedExp.size,
      order_errors: orderErrors,
      direction_errors: directionErrors,
      shape_accuracy: Number(avgShape.toFixed(3)),
      extra_strokes: strayStrokes + Math.max(0, userStrokes.length - totalStrokes),
      short_strokes: shortStrokes,
      stray_strokes: strayStrokes,
      userStrokeStatus,
      strokeDetails,
    };
  },

  _renderStrokeDetailHtml(analysis, totalStrokes) {
    const isZh = I18N.isZh();
    const okCount = analysis.strokeDetails.filter((d) => d.status === "ok").length;
    const pills = analysis.strokeDetails.map((d) => {
      let cls = "ok";
      let msg = "";
      if (d.status === "ok") {
        cls = "ok";
        msg = isZh ? `✓ 准确 · ${d.accuracy}%` : `✓ Chuẩn · ${d.accuracy}%`;
      } else if (d.status === "warn_dir") {
        cls = "warn";
        msg = isZh ? `⇄ 方向反 · 长${d.lenPct}%` : `⇄ Ngược hướng · ${d.lenPct}%`;
      } else if (d.status === "warn_order") {
        cls = "warn";
        msg = isZh ? `↕ 笔顺错 (第${d.actualOrder}笔)` : `↕ Sai thứ tự (vẽ #${d.actualOrder})`;
      } else if (d.status === "warn_both") {
        cls = "bad";
        msg = isZh ? `⇄↕ 顺向皆错 (#${d.actualOrder})` : `⇄↕ Sai thứ tự & hướng`;
      } else if (d.status === "short") {
        cls = "bad";
        msg = isZh ? `✂ 过短未写满 (${d.lenPct}%)` : `✂ Quá ngắn (${d.lenPct}%)`;
      } else if (d.status === "weak_pos") {
        cls = "bad";
        msg = isZh ? `↔ 偏位 · ${d.accuracy}%` : `↔ Lệch vị trí · ${d.accuracy}%`;
      } else {
        cls = "bad";
        msg = isZh ? `✕ 漏写此笔` : `✕ Còn thiếu nét này`;
      }
      return `<div class="st-pill ${cls}"><strong>${isZh ? `第${d.expectedIdx}笔` : `Nét ${d.expectedIdx}`}</strong><span>${msg}</span></div>`;
    }).join("");

    return `
      <div class="stroke-detail-box">
        <div style="font-size:12.5px; font-weight:700; color:var(--text-main)">
          ${isZh ? `逐笔诊断详情（${okCount}/${totalStrokes} 笔标准）` : `Chi tiết từng nét (${okCount}/${totalStrokes} nét chuẩn)`}
        </div>
        <div class="stroke-detail-summary">
          <span>${isZh ? `完整：${analysis.completed_strokes}/${totalStrokes}` : `Đủ nét: ${analysis.completed_strokes}/${totalStrokes}`}</span>
          <span>· ${isZh ? `笔顺错：${analysis.order_errors}` : `Sai thứ tự: ${analysis.order_errors}`}</span>
          <span>· ${isZh ? `方向反：${analysis.direction_errors}` : `Ngược hướng: ${analysis.direction_errors}`}</span>
          ${analysis.short_strokes ? `<span>· ${isZh ? `过短：${analysis.short_strokes}` : `Quá ngắn: ${analysis.short_strokes}`}</span>` : ""}
          ${analysis.extra_strokes ? `<span>· ${isZh ? `多余/偏离：${analysis.extra_strokes}` : `Thừa/lệch: ${analysis.extra_strokes}`}</span>` : ""}
        </div>
        <div class="stroke-detail-grid">${pills}</div>
        <div class="st-legend">
          <span><span class="st-dot" style="background:#2D7A52"></span>${isZh ? "标准" : "Chuẩn"}</span>
          <span><span class="st-dot" style="background:#D97706"></span>${isZh ? "顺序/方向待改" : "Sai thứ tự / hướng"}</span>
          <span><span class="st-dot" style="background:#C2415B"></span>${isZh ? "漏写/过短/偏位" : "Thiếu / ngắn / lệch"}</span>
        </div>
      </div>
    `;
  },

  /* ============================================================
     REUSABLE INLINE STROKE-ORDER WRITER (mounted inside Ôn tập SRS & Cue Cards)
     ============================================================ */
  async mountInlineStrokePad(container, wordHanzi, meta = {}) {
    const isZh = I18N.isZh();
    const chars = Array.from(String(wordHanzi || "")).filter((c) => /[\u4e00-\u9fff]/.test(c));
    if (!chars.length) {
      container.innerHTML = "";
      return;
    }
    const strokeDb = await this.loadStrokeData();
    let activeIdx = 0;
    let animRaf = null;
    let animTimer = null;

    const PAD = 248;
    const S = PAD / 1024;
    const TOP_PX = 900 * S;

    const stopAnim = () => {
      if (animRaf) { cancelAnimationFrame(animRaf); animRaf = null; }
      if (animTimer) { clearTimeout(animTimer); animTimer = null; }
    };

    const renderCharPad = () => {
      stopAnim();
      const ch = chars[activeIdx];
      const sd = strokeDb[ch] || null;
      const hasData = Boolean(sd && Array.isArray(sd.s) && sd.s.length > 0);
      const userStrokes = []; // [{ pts, gPts }]
      let strokeColors = null;
      let showGuide = true;
      let hintUses = 0;

      container.innerHTML = `
        <div class="srs-stroke-box">
          ${
            chars.length > 1
              ? `<div class="srs-char-tabs">
                   ${chars.map((c, i) => `<button type="button" class="srs-char-tab ${i === activeIdx ? "active" : ""}" data-srs-ch="${i}">${Components.esc(c)}</button>`).join("")}
                 </div>`
              : ""
          }
          <div style="font-size:12.5px; color:var(--text-muted); font-weight:600">
            <strong style="font-family:var(--font-zh); font-size:17px; color:var(--text-main)">${Components.esc(ch)}</strong>
            · ${hasData ? `${sd.s.length} ${isZh ? "笔" : "nét chuẩn"}` : (isZh ? "自由书写" : "Viết tự do")}
            · <span id="srs-tz-cnt">0/${hasData ? sd.s.length : "?"}</span>
          </div>

          <div class="srs-tz-wrap">
            <div class="tianzige-grid"></div>
            ${hasData ? `<canvas id="srs-anim-cv" width="${PAD}" height="${PAD}"></canvas>` : `<div class="tianzige-guide" id="srs-fb-guide" style="font-size:172px">${Components.esc(ch)}</div>`}
            <canvas id="srs-draw-cv" class="srs-draw-cv" width="${PAD}" height="${PAD}"></canvas>
          </div>

          <div class="row center" style="flex-wrap:wrap; gap:6px">
            ${hasData ? `<button type="button" class="btn btn-secondary btn-sm" id="srs-btn-anim" style="min-height:32px; padding:4px 10px; font-size:12px">▶ ${isZh ? "看笔顺" : "Xem nét mẫu"}</button>` : ""}
            <button type="button" class="btn btn-soft btn-sm" id="srs-btn-guide" style="min-height:32px; padding:4px 10px; font-size:12px">${isZh ? "隐藏底字" : "Ẩn bóng chữ"}</button>
            <button type="button" class="btn btn-soft btn-sm" id="srs-btn-undo" style="min-height:32px; padding:4px 10px; font-size:12px">↩</button>
            <button type="button" class="btn btn-soft btn-sm" id="srs-btn-clear" style="min-height:32px; padding:4px 10px; font-size:12px">↺ ${Components.esc(I18N.t("reset_btn"))}</button>
            <button type="button" class="btn btn-primary btn-sm" id="srs-btn-score" style="min-height:32px; padding:4px 12px; font-size:12px">✨ ${isZh ? "给书写评分" : "Chấm điểm chữ viết"}</button>
          </div>

          <div id="srs-score-fb" style="width:100%"></div>
        </div>
      `;

      container.querySelectorAll("[data-srs-ch]").forEach((b) => {
        b.addEventListener("click", () => { activeIdx = Number(b.dataset.srsCh); renderCharPad(); });
      });

      const drawCv = document.getElementById("srs-draw-cv");
      const ctx = drawCv.getContext("2d");
      const animCv = document.getElementById("srs-anim-cv");
      const actx = animCv ? animCv.getContext("2d") : null;
      const pathObjs = hasData ? sd.s.map((d) => new Path2D(d)) : [];
      const cntEl = document.getElementById("srs-tz-cnt");
      const fbEl = document.getElementById("srs-score-fb");
      const toGlyph = (pt) => ({ x: pt.x / S, y: 900 - pt.y / S });

      const drawGuide = () => {
        if (!actx) return;
        actx.setTransform(1, 0, 0, 1, 0, 0);
        actx.clearRect(0, 0, PAD, PAD);
        if (!showGuide || !hasData) return;
        actx.save();
        actx.setTransform(S, 0, 0, -S, 0, TOP_PX);
        actx.fillStyle = "rgba(163, 82, 98, 0.16)";
        for (const p of pathObjs) actx.fill(p);
        actx.restore();
      };

      const redrawUser = () => {
        ctx.clearRect(0, 0, PAD, PAD);
        ctx.lineWidth = 8.5;
        ctx.lineCap = "round";
        ctx.lineJoin = "round";
        userStrokes.forEach((ust, i) => {
          const st = ust.pts;
          if (!st || !st.length) return;
          const tag = strokeColors && strokeColors[i];
          ctx.strokeStyle = tag === "ok" ? "#2D7A52" : (tag === "warn" ? "#D97706" : (tag === "bad" ? "#C2415B" : "#2B2326"));
          ctx.beginPath();
          ctx.moveTo(st[0].x, st[0].y);
          for (let k = 1; k < st.length; k++) ctx.lineTo(st[k].x, st[k].y);
          ctx.stroke();
        });
        if (cntEl) cntEl.textContent = `${userStrokes.length}/${hasData ? sd.s.length : "?"}`;
      };

      drawGuide();
      redrawUser();

      // Freehand drawing events
      let drawing = false;
      let curPts = [];
      const getPos = (e) => {
        const r = drawCv.getBoundingClientRect();
        const pt = e.touches ? e.touches[0] : e;
        return { x: ((pt.clientX - r.left) / r.width) * PAD, y: ((pt.clientY - r.top) / r.height) * PAD };
      };
      const start = (e) => {
        e.preventDefault();
        stopAnim();
        drawGuide();
        strokeColors = null;
        drawing = true;
        curPts = [getPos(e)];
        userStrokes.push({ pts: curPts, gPts: [] });
        redrawUser();
      };
      const move = (e) => {
        if (!drawing) return;
        e.preventDefault();
        curPts.push(getPos(e));
        redrawUser();
      };
      const end = () => {
        if (!drawing) return;
        drawing = false;
        const last = userStrokes[userStrokes.length - 1];
        if (!last) return;
        if (last.pts.length < 3) {
          userStrokes.pop();
        } else {
          last.gPts = last.pts.map(toGlyph);
        }
        redrawUser();
      };
      drawCv.addEventListener("pointerdown", start);
      drawCv.addEventListener("pointermove", move);
      window.addEventListener("pointerup", end);
      drawCv.addEventListener("pointercancel", end);

      document.getElementById("srs-btn-guide")?.addEventListener("click", (e) => {
        showGuide = !showGuide;
        if (showGuide) hintUses++;
        e.currentTarget.textContent = showGuide ? (isZh ? "隐藏底字" : "Ẩn bóng chữ") : (isZh ? "显示底字" : "Hiện bóng chữ");
        if (actx) drawGuide();
        else { const g = document.getElementById("srs-fb-guide"); if (g) g.style.opacity = showGuide ? "0.22" : "0"; }
      });
      document.getElementById("srs-btn-undo")?.addEventListener("click", () => {
        userStrokes.pop();
        strokeColors = null;
        if (fbEl) fbEl.innerHTML = "";
        redrawUser();
      });
      document.getElementById("srs-btn-clear")?.addEventListener("click", () => {
        userStrokes.length = 0;
        strokeColors = null;
        if (fbEl) fbEl.innerHTML = "";
        stopAnim();
        drawGuide();
        redrawUser();
      });

      // Detailed stroke-order grading right inside Cue Card & Thẻ đã lưu!
      document.getElementById("srs-btn-score")?.addEventListener("click", async () => {
        stopAnim();
        const btn = document.getElementById("srs-btn-score");
        if (btn) btn.disabled = true;
        try {
          let res;
          let extraHtml = "";
          if (hasData) {
            const analysis = this._analyzeStrokeAttempt(userStrokes, sd);
            res = await API.scoreWriting({
              kind: "stroke_order",
              hanzi: ch,
              total_strokes: sd.s.length,
              hint_uses: hintUses,
              completed_strokes: analysis.completed_strokes,
              order_errors: analysis.order_errors,
              direction_errors: analysis.direction_errors,
              shape_accuracy: analysis.shape_accuracy,
              extra_strokes: analysis.extra_strokes,
              short_strokes: analysis.short_strokes,
            });
            strokeColors = analysis.userStrokeStatus;
            redrawUser();
            extraHtml = this._renderStrokeDetailHtml(analysis, sd.s.length);
          } else {
            const metrics = this.analyzeTianzigeCanvas(drawCv, ch);
            res = await API.scoreWriting({ kind: "handwriting", hanzi: ch, stroke_count: userStrokes.length, ...metrics });
          }
          AudioEngine.chime(res.passed ? "ok" : "retry");
          CatStickers.pop(res.total_score);
          if (typeof SecretHints !== "undefined" && SecretHints.trackStroke) SecretHints.trackStroke(res.total_score, ch);
          if (fbEl) fbEl.innerHTML = this.renderRubricCard(res, { extraHtml });
        } catch (err) {
          toast(err.message);
        } finally {
          if (btn) btn.disabled = false;
        }
      });

      document.getElementById("srs-btn-anim")?.addEventListener("click", () => {
        if (!hasData || !actx) return;
        hintUses++;
        stopAnim();
        const buildDense = (mRaw) => {
          if (!mRaw || mRaw.length < 2) return [{ x: 460, y: 460 }, { x: 540, y: 420 }];
          const d = [];
          for (let i = 0; i < mRaw.length - 1; i++) {
            const p0 = mRaw[i], p1 = mRaw[i + 1];
            const steps = Math.max(1, Math.ceil(Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) / 8));
            for (let k = 0; k < steps; k++) d.push({ x: p0[0] + (p1[0] - p0[0]) * (k / steps), y: p0[1] + (p1[1] - p0[1]) * (k / steps) });
          }
          d.push({ x: mRaw[mRaw.length - 1][0], y: mRaw[mRaw.length - 1][1] });
          return d;
        };
        let step = 0;
        const runStep = () => {
          if (step >= sd.s.length) {
            animTimer = setTimeout(() => drawGuide(), 900);
            return;
          }
          const dense = buildDense(sd.m[step]);
          const dur = Math.max(380, Math.min(900, dense.length * 10));
          const t0 = performance.now();
          const tick = (now) => {
            const prog = Math.min(1, (now - t0) / dur);
            actx.setTransform(1, 0, 0, 1, 0, 0);
            actx.clearRect(0, 0, PAD, PAD);
            actx.save();
            actx.setTransform(S, 0, 0, -S, 0, TOP_PX);
            actx.fillStyle = "rgba(163, 82, 98, 0.14)";
            for (const p of pathObjs) actx.fill(p);
            actx.fillStyle = "#2B2326";
            for (let j = 0; j < step; j++) actx.fill(pathObjs[j]);
            if (prog >= 0.995) {
              actx.fill(pathObjs[step]);
            } else {
              const maxK = Math.max(1, Math.round(prog * (dense.length - 1)));
              actx.save();
              actx.clip(pathObjs[step]);
              actx.beginPath();
              actx.moveTo(dense[0].x, dense[0].y);
              for (let k = 1; k <= maxK; k++) actx.lineTo(dense[k].x, dense[k].y);
              actx.strokeStyle = "#A35262";
              actx.lineWidth = 122;
              actx.lineCap = "butt";
              actx.lineJoin = "round";
              actx.stroke();
              actx.restore();
            }
            actx.restore();
            if (prog < 1) animRaf = requestAnimationFrame(tick);
            else { step++; animTimer = setTimeout(runStep, 180); }
          };
          animRaf = requestAnimationFrame(tick);
        };
        runStep();
      });
    };

    renderCharPad();
  },

  _cueCache: null,
  async loadCueCards() {
    if (this._cueCache) return this._cueCache;
    try {
      const res = await fetch("/static/data/cue_cards.json?v=58");
      if (!res.ok) return null;
      this._cueCache = await res.json();
      return this._cueCache;
    } catch (_) {
      return null;
    }
  },

  async renderCueCardStudio(container, opts = {}) {
    if (!container) return;
    const isZh = I18N.isZh();
    container.innerHTML = `<div class="loading-state"><div class="spinner"></div></div>`;
    const db = await this.loadCueCards();
    if (!db || !db.decks) {
      container.innerHTML = `<div class="card center" style="padding:28px; color:var(--text-muted)">${isZh ? "暂时无法加载抽认卡数据。" : "Không thể tải bộ Cue Card lúc này."}</div>`;
      return;
    }

    const showUnitPicker = opts.showUnitPicker !== false;
    let unitNo = Number(opts.unitNo || ProgressStore.get("cue_cursor", "unit", 1)) || 1;
    if (unitNo < 1 || unitNo > 10) unitNo = 1;
    let activeType = ProgressStore.get("cue_cursor", `type_u${unitNo}`, "all") || "all";
    let shuffleMode = false;
    let queue = [];
    let cursor = 0;
    let flipped = false;
    let pickedOpt = null;
    let hintShown = false;

    const TYPE_META = {
      all: { vi: "Tất cả", zh: "全部" },
      cloze: { vi: "Điền từ", zh: "选词填空" },
      audio: { vi: "Nghe đoán", zh: "听音辨词" },
      meaning: { vi: "Nhìn nghĩa", zh: "看义选字" },
      grammar: { vi: "Ngữ pháp", zh: "语法句型" },
      compare: { vi: "Phân biệt", zh: "词语辨析" },
      vocab: { vi: "Nhận diện", zh: "识字卡片" },
    };

    const buildQueue = (resetCursor = false) => {
      const deck = db.decks[String(unitNo)] || { cards: [] };
      let list = activeType === "all" ? [...(deck.cards || [])] : (deck.cards || []).filter((c) => c.type === activeType);
      if (shuffleMode) {
        for (let i = list.length - 1; i > 0; i--) {
          const j = Math.floor(Math.random() * (i + 1));
          [list[i], list[j]] = [list[j], list[i]];
        }
      } else if (activeType === "all") {
        // Interleave card formats nicely so each session mixes cloze/audio/meaning/vocab/grammar/compare!
        const buckets = {};
        list.forEach((c) => { (buckets[c.type] = buckets[c.type] || []).push(c); });
        const order = ["cloze", "audio", "grammar", "meaning", "compare", "vocab"];
        const mixed = [];
        let more = true;
        while (more) {
          more = false;
          for (const k of order) {
            if (buckets[k] && buckets[k].length) {
              mixed.push(buckets[k].shift());
              more = true;
            }
          }
        }
        list = mixed;
      }
      queue = list;
      const savedIdx = resetCursor ? 0 : Number(ProgressStore.get("cue_cursor", `idx_u${unitNo}_${activeType}`, 0)) || 0;
      cursor = Math.max(0, Math.min(Math.max(0, queue.length - 1), savedIdx));
      flipped = false;
      pickedOpt = null;
      hintShown = false;
    };

    const getDoneCount = (uNo) => {
      const dk = db.decks[String(uNo)];
      if (!dk) return { done: 0, total: 0 };
      let done = 0;
      for (const c of dk.cards || []) {
        if (ProgressStore.get("cue_done", c.id, null)) done++;
      }
      return { done, total: dk.total || (dk.cards || []).length };
    };

    const render = () => {
      const deck = db.decks[String(unitNo)] || { cards: [], counts: {} };
      const counts = deck.counts || {};
      const card = queue[cursor] || null;
      HSK4State.cueUnitNo = unitNo;
      const uStats = getDoneCount(unitNo);
      const qDone = queue.filter((c) => ProgressStore.get("cue_done", c.id, null)).length;
      const qPct = queue.length ? Math.round((qDone / queue.length) * 100) : 0;

      const unitPickerHtml = showUnitPicker
        ? `<div class="cue-unit-strip">
             ${Array.from({ length: 10 }, (_, i) => i + 1)
               .map((u) => {
                 const st = getDoneCount(u);
                 return `<button type="button" class="cue-unit-pill ${u === unitNo ? "active" : ""}" data-cue-unit="${u}">
                   <span>${isZh ? `第${u}课` : `Bài ${u}`}</span>
                   <small>${st.done}/${st.total}</small>
                 </button>`;
               })
               .join("")}
           </div>`
        : "";

      const typeTabsHtml = `
        <div class="cue-type-strip">
          ${["all", "cloze", "audio", "meaning", "grammar", "compare", "vocab"]
            .map((t) => {
              const cnt = t === "all" ? (deck.total || 0) : (counts[t] || 0);
              return `<button type="button" class="cue-type-pill ${activeType === t ? "active" : ""}" data-cue-type="${t}">
                ${isZh ? TYPE_META[t].zh : TYPE_META[t].vi} <span>(${cnt})</span>
              </button>`;
            })
            .join("")}
        </div>
      `;

      let cardBodyHtml = "";
      if (!card) {
        cardBodyHtml = `<div class="card center" style="padding:36px 20px"><p style="color:var(--text-muted)">${isZh ? "该分类暂无卡片" : "Chưa có thẻ trong mục này."}</p></div>`;
      } else {
        const tm = TYPE_META[card.type] || TYPE_META.vocab;
        const doneObj = ProgressStore.get("cue_done", card.id, null);
        const typeLabel = isZh ? tm.zh : (card.type === "compare" && card.label_vi ? card.label_vi : tm.vi);

        // Front content per card format
        let frontHtml = "";
        if (card.type === "vocab") {
          frontHtml = `
            <div class="zh-hero">${Components.esc(card.hanzi)}</div>
            <div class="row center" style="gap:8px">
              <button type="button" class="btn btn-soft btn-sm" data-speak-text="${Components.esc(card.hanzi)}">${Icons.speaker} ${isZh ? "朗读" : "Nghe phát âm"}</button>
              <button type="button" class="btn btn-soft btn-sm" id="btn-cue-hint">${isZh ? "💡 提示" : "💡 Gợi ý"}</button>
            </div>
            ${hintShown ? `<div class="cue-hint-line">${isZh ? (card.radical ? `部首：${Components.esc(card.radical)}` : "") : `${card.han_viet ? `Hán Việt: <strong>${Components.esc(card.han_viet)}</strong> · ` : ""}${Components.esc(card.pos || "")}`}</div>` : ""}
          `;
        } else if (card.type === "audio") {
          frontHtml = `
            <div class="cue-audio-stage">
              <div style="font-size:13.5px; color:var(--text-muted); margin-bottom:10px">${isZh ? "先听发音，选出正确的词语（汉字已隐藏）" : "Nghe phát âm trước, chọn đúng từ Hán (đã ẩn chữ & Pinyin)"}</div>
              <div class="row center" style="gap:8px">
                <button type="button" class="btn btn-primary" data-speak-text="${Components.esc(card.hanzi)}">${Icons.speaker} ${isZh ? "播放 1.0x" : "Nghe 1.0x"}</button>
                <button type="button" class="btn btn-soft" id="btn-cue-slow">🐢 0.75x</button>
              </div>
            </div>
          `;
        } else if (card.type === "meaning") {
          frontHtml = `
            <div class="cue-meaning-stage">
              ${
                isZh
                  ? `<div style="font-size:13px; color:var(--text-muted); margin-bottom:6px">根据语境选出正确的生词</div>
                     <div class="cue-prompt-zh">${Components.esc(card.cue_zh || "")}</div>`
                  : `<div style="font-size:12.5px; font-weight:700; color:var(--primary); margin-bottom:4px">${Components.esc(card.pos || "từ vựng")}</div>
                     <div class="cue-meaning-hero">${Components.esc(card.meaning_vi || "")}</div>
                     ${card.han_viet ? `<span class="pill" style="margin-top:6px">${Components.esc(card.han_viet)}</span>` : ""}`
              }
            </div>
          `;
        } else if (card.type === "cloze") {
          frontHtml = `
            <div class="cue-prompt-zh">${Components.esc(card.prompt_zh || "")}</div>
            <div class="row center" style="gap:8px">
              <button type="button" class="btn btn-soft btn-sm" id="btn-cue-hint">${isZh ? "💡 提示" : "💡 Gợi ý"}</button>
              <button type="button" class="btn btn-soft btn-sm" data-speak-text="${Components.esc(card.full_zh || "")}">${Icons.speaker} ${isZh ? "听整句" : "Nghe câu"}</button>
            </div>
            ${hintShown ? `<div class="cue-hint-line">${isZh ? Components.esc(card.hint_zh || "") : `Nghĩa từ cần điền: <strong>${Components.esc(card.meaning_vi || "")}</strong>${card.hint_vi ? ` · ${Components.esc(card.hint_vi)}` : ""}`}</div>` : ""}
          `;
        } else if (card.type === "grammar") {
          frontHtml = `
            <div class="pill pill-primary" style="font-family:var(--font-zh); font-size:13.5px">${Components.esc(card.pattern || "")}</div>
            <div class="cue-prompt-zh">${Components.esc(card.prompt_zh || "")}</div>
          `;
        } else if (card.type === "compare") {
          frontHtml = `
            <div class="pill" style="font-size:12.5px">${Components.esc(isZh ? card.label_zh : card.label_vi)}</div>
            <div class="cue-prompt-zh">${Components.esc(card.prompt_zh || "")}</div>
          `;
        }

        // Interactive multiple-choice options for cloze / audio / meaning / grammar / compare
        const opts = card.options || [];
        const validSet = new Set(card.valid || [card.answer]);
        const optsHtml = opts.length
          ? `<div class="cue-opts-grid">
               ${opts
                 .map((opt) => {
                   let cls = "cue-opt-btn";
                   if (pickedOpt !== null || flipped) {
                     if (validSet.has(opt)) cls += " is-right";
                     else if (pickedOpt === opt) cls += " is-wrong";
                   }
                   return `<button type="button" class="${cls}" data-cue-opt="${Components.esc(opt)}">${Components.esc(opt)}</button>`;
                 })
                 .join("")}
             </div>`
          : "";

        // Feedback / Explanation box when option picked
        let pickedExpHtml = "";
        if (pickedOpt !== null) {
          const ok = validSet.has(pickedOpt);
          const om = card.opt_meta || {};
          const pInfo = om[pickedOpt] || {};
          const aInfo = om[card.answer] || {};
          const fmtW = (w, info) => `“${Components.esc(w)}”${info.py ? ` (${Components.esc(info.py)})` : ""}${!isZh && info.vi ? ` — ${Components.esc(info.vi)}` : ""}`;
          const extraExp = isZh ? (card.explain_zh || "") : (card.explain_vi || "");
          pickedExpHtml = `
            <div class="exp-detail-box ${ok ? "is-ok" : "is-bad"}" style="text-align:left">
              ${
                ok
                  ? `<div><strong>✓ ${isZh ? `回答正确：${fmtW(pickedOpt, pInfo)}` : `Chính xác: ${fmtW(pickedOpt, pInfo)}`}</strong></div>`
                  : `<div><strong>✕ ${isZh ? `你选了 ${fmtW(pickedOpt, pInfo)} — 不符合本题。` : `Bạn chọn ${fmtW(pickedOpt, pInfo)} — chưa phù hợp ở câu này.`}</strong></div>
                     <div class="exp-sub"><strong>✓ ${isZh ? "正确答案：" : "Đáp án đúng: "}</strong>${fmtW(card.answer, aInfo)}</div>`
              }
              ${extraExp ? `<div class="exp-sub">${Components.esc(extraExp)}</div>` : ""}
            </div>
          `;
        }

        // Back reveal panel
        const backWord = card.hanzi || card.answer || "";
        const backHtml = flipped
          ? `<div class="cue-back-panel stack-sm">
               ${card.type !== "compare" && card.type !== "grammar" ? `
                 <div class="row center" style="gap:10px; flex-wrap:wrap">
                   <span style="font-family:var(--font-zh); font-size:28px; font-weight:800">${Components.esc(card.hanzi || "")}</span>
                   <span class="py-text" style="font-size:17px">${Components.renderTonePinyin(card.pinyin || "", card.tone_numbers || "")}</span>
                   <button type="button" class="btn-ghost-audio" data-speak-text="${Components.esc(card.hanzi || "")}">${Icons.speaker}</button>
                 </div>
                 ${!isZh && card.meaning_vi ? `<div style="font-size:17px; font-weight:700; text-align:center">${Components.esc(card.meaning_vi)}</div>` : ""}
                 ${!isZh && card.han_viet ? `<div class="center"><span class="pill">${Components.esc(card.han_viet)}</span></div>` : ""}
               ` : ""}
               ${card.type === "grammar" ? `
                 <div style="font-size:14px; font-weight:700; color:var(--primary)">${Components.esc(isZh ? card.formula_zh : card.formula_vi)}</div>
                 <div style="font-size:13.5px; line-height:1.5">${Components.esc(isZh ? card.explain_zh : card.explain_vi)}</div>
                 ${!isZh && card.vi_trap ? `<div style="font-size:12.5px; color:#8A391E; background:#FFF7F2; border:1px solid #F3D5C3; padding:6px 10px; border-radius:8px">💡 ${Components.esc(card.vi_trap)}</div>` : ""}
               ` : ""}
               ${(card.full_zh || card.example_zh) ? `
                 <div class="cue-example-box">
                   <div class="row-between" style="gap:8px; align-items:flex-start">
                     <div style="flex:1; min-width:0">
                       <div style="font-family:var(--font-zh); font-size:16px; font-weight:600; line-height:1.55">${Components.esc(card.full_zh || card.example_zh)}</div>
                       ${(card.full_py || card.example_py) ? `<div class="py-text" style="font-size:12.5px">${Components.esc(card.full_py || card.example_py)}</div>` : ""}
                       ${!isZh && (card.full_vi || card.example_vi) ? `<div style="font-size:12.5px; color:var(--text-muted)">${Components.esc(card.full_vi || card.example_vi)}</div>` : ""}
                     </div>
                     <button type="button" class="btn-ghost-audio" data-speak-text="${Components.esc(card.full_zh || card.example_zh)}" style="width:28px;height:28px;min-height:28px">${Icons.speaker}</button>
                   </div>
                 </div>
               ` : ""}

               <div class="row center" style="gap:6px; flex-wrap:wrap; padding-top:4px">
                 ${card.hanzi ? `<button type="button" class="btn btn-soft btn-sm" id="btn-cue-cb">🧩 ${isZh ? "部件拆解" : "Bộ thủ & ví dụ"}</button>` : ""}
                 ${card.hanzi ? `<button type="button" class="btn btn-soft btn-sm" id="btn-cue-stroke">✍️ ${isZh ? "练笔顺" : "Tập viết nét"}</button>` : ""}
                 ${card.hanzi ? `<button type="button" class="btn btn-soft btn-sm" id="btn-cue-save-srs">+ ${isZh ? "存入我的卡包" : "Lưu Card cá nhân"}</button>` : ""}
               </div>
               <div id="cue-inline-stroke" style="display:none; width:100%"></div>
             </div>`
          : "";

        cardBodyHtml = `
          <div class="card cue-card-box stack-md">
            <div class="row-between" style="width:100%; gap:8px; flex-wrap:wrap">
              <div class="row" style="gap:6px">
                <span class="pill pill-primary">${Components.esc(typeLabel)}</span>
                <span class="pill">${cursor + 1} / ${queue.length}</span>
                ${doneObj ? `<span class="pill pill-sage">✓ ${isZh ? "已复习" : "Đã ôn"}</span>` : ""}
              </div>
              <div class="row" style="gap:6px">
                <button type="button" class="btn-ghost-sm" id="btn-cue-shuffle">🔀 ${isZh ? "随机" : "Trộn"}</button>
                <button type="button" class="btn-ghost-sm" id="btn-cue-reset">↺ ${isZh ? "重置本课" : "Làm lại"}</button>
              </div>
            </div>

            <div class="cue-prog-track"><div class="cue-prog-fill" style="width:${qPct}%"></div></div>

            <div class="cue-front-stage stack-md center">
              ${frontHtml}
              ${optsHtml}
              ${pickedExpHtml}
            </div>

            ${
              !flipped
                ? `<div class="center"><button type="button" class="btn btn-primary" id="btn-cue-flip">${Components.esc(I18N.t("flip_card"))}</button></div>`
                : backHtml
            }

            <div class="row-between" style="width:100%; padding-top:8px; border-top:1px solid var(--border)">
              <button type="button" class="btn btn-soft btn-sm" id="btn-cue-prev" ${cursor <= 0 ? "disabled" : ""}>‹ ${isZh ? "上一张" : "Trước"}</button>
              <span style="font-size:12.5px; color:var(--text-muted)">${isZh ? `本课已复习 ${uStats.done}/${uStats.total}` : `Tiến độ Bài ${unitNo}: ${uStats.done}/${uStats.total} thẻ`}</span>
              <button type="button" class="btn btn-soft btn-sm" id="btn-cue-next" ${cursor >= queue.length - 1 ? "disabled" : ""}>${isZh ? "下一张" : "Tiếp"} ›</button>
            </div>
          </div>
        `;
      }

      container.innerHTML = `
        <div class="stack-md">
          ${unitPickerHtml}
          <div class="cue-deck-head">
            <div>
              <h2 style="margin:0; font-size:18.5px">
                ${isZh ? `第${unitNo}课 · ${Components.esc(deck.title_zh || "")}` : `Bài ${unitNo}: ${Components.esc(deck.title_zh || "")} — ${Components.esc(deck.title_vi || "")}`}
              </h2>
              <div style="font-size:12.5px; color:var(--text-muted); margin-top:2px">
                ${isZh ? `围绕本课生词、注释与比一比生成的 ${deck.total || 0} 张多题型抽认卡` : `${deck.total || 0} cue card đa dạng sinh từ từ mới, ngữ pháp & bài tập của riêng Bài ${unitNo}`}
              </div>
            </div>
          </div>
          ${typeTabsHtml}
          ${cardBodyHtml}
        </div>
      `;

      // Bind events
      container.querySelectorAll("[data-cue-unit]").forEach((b) => {
        b.addEventListener("click", () => {
          unitNo = Number(b.dataset.cueUnit);
          ProgressStore.set("cue_cursor", "unit", unitNo);
          activeType = ProgressStore.get("cue_cursor", `type_u${unitNo}`, "all") || "all";
          buildQueue(false);
          render();
        });
      });
      container.querySelectorAll("[data-cue-type]").forEach((b) => {
        b.addEventListener("click", () => {
          activeType = b.dataset.cueType;
          ProgressStore.set("cue_cursor", `type_u${unitNo}`, activeType);
          buildQueue(false);
          render();
        });
      });
      document.getElementById("btn-cue-hint")?.addEventListener("click", () => { hintShown = !hintShown; render(); });
      document.getElementById("btn-cue-slow")?.addEventListener("click", () => { if (card && card.hanzi) AudioEngine.speak(card.hanzi, 0.72); });
      document.getElementById("btn-cue-flip")?.addEventListener("click", () => {
        flipped = true;
        if (card) {
          if (!ProgressStore.get("cue_done", card.id, null)) {
            ProgressStore.set("cue_done", card.id, { ok: true, at: Date.now() });
          }
          if (card.hanzi || card.full_zh) AudioEngine.speak(card.hanzi || card.full_zh);
        }
        render();
      });
      document.getElementById("btn-cue-shuffle")?.addEventListener("click", () => {
        shuffleMode = true;
        buildQueue(true);
        render();
      });
      document.getElementById("btn-cue-reset")?.addEventListener("click", () => {
        (deck.cards || []).forEach((c) => ProgressStore.del("cue_done", c.id));
        buildQueue(true);
        render();
      });
      document.getElementById("btn-cue-prev")?.addEventListener("click", () => {
        if (cursor > 0) {
          cursor--;
          ProgressStore.set("cue_cursor", `idx_u${unitNo}_${activeType}`, cursor);
          flipped = false; pickedOpt = null; hintShown = false; render();
        }
      });
      document.getElementById("btn-cue-next")?.addEventListener("click", () => {
        if (cursor < queue.length - 1) {
          cursor++;
          ProgressStore.set("cue_cursor", `idx_u${unitNo}_${activeType}`, cursor);
          flipped = false; pickedOpt = null; hintShown = false; render();
        }
      });
      container.querySelectorAll("[data-cue-opt]").forEach((b) => {
        b.addEventListener("click", () => {
          if (!card) return;
          pickedOpt = b.dataset.cueOpt;
          const valid = card.valid || [card.answer];
          const ok = valid.includes(pickedOpt);
          AudioEngine.chime(ok ? "ok" : "retry");
          flipped = true;
          ProgressStore.set("cue_done", card.id, { ok, at: Date.now() });
          render();
        });
      });
      document.getElementById("btn-cue-cb")?.addEventListener("click", () => {
        if (card && card.hanzi) this.openCharBreakdownModal(card.hanzi, { pinyin: card.pinyin || "", meaning_vi: card.meaning_vi || "" });
      });
      document.getElementById("btn-cue-stroke")?.addEventListener("click", async () => {
        const mount = document.getElementById("cue-inline-stroke");
        if (!mount || !card || !card.hanzi) return;
        const open = mount.style.display === "none";
        mount.style.display = open ? "block" : "none";
        if (open && !mount.dataset.mounted) {
          mount.dataset.mounted = "1";
          await this.mountInlineStrokePad(mount, card.hanzi, {});
        }
      });
      document.getElementById("btn-cue-save-srs")?.addEventListener("click", async (e) => {
        if (!card || !card.hanzi) return;
        const btn = e.currentTarget;
        btn.disabled = true;
        const out = await API.createNote({
          hanzi: card.hanzi, pinyin: card.pinyin || "", han_viet: card.han_viet || "",
          meaning_vi: card.meaning_vi || "", tag: `Bài ${unitNo}`, unit_no: unitNo, add_to_srs: true,
        });
        btn.textContent = out.already_in_srs ? (isZh ? "✓ 已在卡包" : "✓ Đã có Card") : (isZh ? "✓ 已存入" : "✓ Đã lưu Card");
        if (typeof SecretHints !== "undefined" && SecretHints.trackNote) SecretHints.trackNote();
        toast(isZh ? `✓ 已存入 “${card.hanzi}”` : `✓ Đã lưu “${card.hanzi}” vào Thẻ cá nhân!`);
      });
    };

    buildQueue(false);
    render();
  },

  _expCache: null,
  async loadExplanations() {
    if (this._expCache) return this._expCache;
    try {
      const res = await fetch("/static/data/explanations.json?v=58");
      if (!res.ok) return null;
      this._expCache = await res.json();
      return this._expCache;
    } catch (_) {
      return null;
    }
  },

  _cbCache: null,
  async loadCharBreakdowns() {
    if (this._cbCache) return this._cbCache;
    try {
      const res = await fetch("/static/data/char_breakdowns.json?v=58");
      if (!res.ok) return null;
      this._cbCache = await res.json();
      return this._cbCache;
    } catch (_) {
      return null;
    }
  },

  async renderCharBreakdownHtml(word, meta = {}) {
    const db = await this.loadCharBreakdowns();
    if (!db) return "";
    const isZh = I18N.isZh();
    const chars = Array.from(String(word || "")).filter((c) => /[\u4e00-\u9fff]/.test(c));
    if (!chars.length) return "";
    const wInfo = (db.words && db.words[word]) || null;

    // 1. Word Meaning + 2 Real Examples
    const wMeaning = (!isZh && ((wInfo && wInfo.meaning_vi) || meta.meaning_vi)) || "";
    const exList = (wInfo && wInfo.examples) || [];
    const introHtml = (wMeaning || exList.length)
      ? `<div class="cb-intro-box">
           ${wMeaning ? `<div style="font-size:14.5px; line-height:1.55">${isZh ? "" : `Từ <strong style="font-family:var(--font-zh); font-size:16.5px">${Components.esc(word)}</strong>${meta.pinyin ? ` (<strong>${Components.esc(meta.pinyin)}</strong>)` : ""} có nghĩa là <strong>${Components.esc(wMeaning)}</strong>.`}</div>` : ""}
           ${
             exList.length
               ? `<div class="cb-ex-wrap">
                    <div class="cb-sec-label">${isZh ? "例句" : "Ví dụ:"}</div>
                    ${exList
                      .map(
                        (ex) => `
                        <div class="cb-ex-row">
                          <div style="flex:1; min-width:0">
                            <div style="font-family:var(--font-zh); font-size:15.5px; font-weight:600; line-height:1.55">${Components.esc(ex.zh)}</div>
                            ${ex.py ? `<div class="py-text" style="font-size:12.5px">${Components.esc(ex.py)}</div>` : ""}
                            ${!isZh && ex.vi ? `<div style="font-size:12.5px; color:var(--text-muted)">${Components.esc(ex.vi)}</div>` : ""}
                          </div>
                          <button type="button" class="btn-ghost-audio" data-speak-text="${Components.esc(ex.zh)}" style="width:28px;height:28px;min-height:28px">${Icons.speaker}</button>
                        </div>`
                      )
                      .join("")}
                  </div>`
               : ""
           }
         </div>`
      : "";

    // 2. Detailed per-character breakdown (exact 《羡慕》 structure!)
    const charCards = chars
      .map((ch) => {
        const d = db.chars && db.chars[ch];
        if (!d) return "";
        const toneTxt = isZh ? `第${d.tone}声` : `thanh ${d.tone}`;
        const radTxt = isZh ? d.rad_zh : d.rad;
        const layoutTxt = isZh ? d.layout_zh : d.layout_vi;
        const storyTxt = isZh ? d.story_zh : d.story_vi;
        const noteTxt = isZh ? d.note_zh : d.note_vi;
        const etyTxt = isZh ? d.ety_zh : d.ety_vi;
        const assoc = d.assoc || [];

        const partsListHtml = (d.parts || [])
          .map(
            (pt) => `<li><strong style="font-family:var(--font-zh); font-size:14.5px">${Components.esc(pt.p)}</strong>${pt.py ? ` (<em>${Components.esc(pt.py)}</em>)` : ""}: ${Components.esc(isZh ? pt.zh : pt.vi)}</li>`
          )
          .join("");

        const assocHtml = assoc.length
          ? `<div class="cb-subblock">
               <div class="cb-sec-label">${isZh ? "联想词语：" : "Từ liên tưởng:"}</div>
               <ul class="cb-clean-ul">
                 ${assoc
                   .map(
                     (a) => `<li><strong style="font-family:var(--font-zh); font-size:14.5px">${Components.esc(a.hz)}</strong>${a.py ? ` (${Components.esc(a.py)})` : ""}${!isZh && a.vi ? `: ${Components.esc(a.vi)}` : ""}</li>`
                   )
                   .join("")}
               </ul>
             </div>`
          : "";

        return `
          <div class="cb-char-card">
            <div class="row-between" style="gap:8px; align-items:flex-start; border-bottom:1px solid #ECE2E4; padding-bottom:8px">
              <div class="row" style="gap:12px; align-items:center">
                <span class="cb-big-char">${Components.esc(ch)}</span>
                <div>
                  <div style="font-size:16px; font-weight:800">
                    ${Components.esc(ch)} <span class="py-text" style="font-size:14.5px">(${Components.esc(d.py || "")})</span>
                    ${!isZh && d.vi ? `<span style="font-weight:600; color:var(--text-muted)"> – ${Components.esc(d.vi)}</span>` : ""}
                  </div>
                  <div class="cb-meta-lines">
                    <span><strong>Pinyin:</strong> ${Components.esc(d.py || "")} (${toneTxt})</span>
                    <span><strong>${isZh ? "部首：" : "Bộ thủ: "}</strong>${Components.esc(radTxt)}</span>
                    ${d.strokes ? `<span><strong>${isZh ? "笔画：" : "Số nét: "}</strong>${d.strokes} ${isZh ? "画" : "nét"}</span>` : ""}
                    <span><strong>${isZh ? "结构：" : "Cấu tạo: "}</strong>${Components.esc(d.comp)} (${Components.esc(layoutTxt)})</span>
                  </div>
                </div>
              </div>
              <button type="button" class="btn-ghost-audio" data-speak-text="${Components.esc(ch)}" style="width:30px;height:30px;min-height:30px">${Icons.speaker}</button>
            </div>

            ${
              partsListHtml
                ? `<div class="cb-subblock">
                     <div class="cb-sec-label">${isZh ? "部件拆解：" : "Phân tích các bộ phận:"}</div>
                     <ul class="cb-clean-ul">${partsListHtml}</ul>
                   </div>`
                : ""
            }

            ${
              storyTxt
                ? `<div class="cb-tip-line">
                     <div class="cb-sec-label" style="color:var(--primary)">${isZh ? "记忆联想：" : "Mẹo nhớ mặt chữ:"}</div>
                     <div>${Components.esc(storyTxt)}</div>
                   </div>`
                : ""
            }

            ${etyTxt ? `<div class="cb-ety-line">📖 ${Components.esc(etyTxt)}</div>` : ""}
            ${noteTxt ? `<div class="cb-note-line">${Components.esc(noteTxt)}</div>` : ""}
            ${assocHtml}
          </div>`;
      })
      .filter(Boolean)
      .join("");

    if (!charCards) return "";

    // 3. Combine whole word to remember long-term
    const combList = (wInfo && wInfo.combine_vi) || [];
    const combConcl = wInfo ? (isZh ? wInfo.combine_zh : wInfo.combine_conclusion_vi) : (isZh ? meta.mnemonic_zh : meta.mnemonic_vi) || "";
    const combineHtml = (!isZh && combList.length) || combConcl
      ? `<div class="cb-combine-box">
           <div style="font-size:14px; font-weight:800; color:var(--primary); margin-bottom:4px">
             ${isZh ? `合记 “${Components.esc(word)}”` : `Ghép từ “${Components.esc(word)}” để nhớ lâu`}
           </div>
           ${!isZh && combList.length ? `<ul class="cb-clean-ul" style="margin-bottom:6px">${combList.map((b) => `<li><strong style="font-family:var(--font-zh)">${Components.esc(b.label)}</strong>: ${Components.esc(b.desc)}</li>`).join("")}</ul>` : ""}
           ${combConcl ? `<div style="font-size:13.5px; line-height:1.55"><strong>→</strong> ${Components.esc(combConcl)}</div>` : ""}
         </div>`
      : "";

    // 4. Related words table (Từ vựng | Pinyin | Nghĩa)
    const relList = (wInfo && wInfo.related) || [];
    const relHtml = relList.length
      ? `<div class="cb-related-box">
           <div style="font-size:13.5px; font-weight:800; color:var(--text-main); margin-bottom:6px">
             ${isZh ? "相关词语拓展" : "Một số từ liên quan để mở rộng vốn từ"}
           </div>
           <table class="cb-rel-table">
             <thead>
               <tr>
                 <th>${isZh ? "词语" : "Từ vựng"}</th>
                 <th>Pinyin</th>
                 ${!isZh ? "<th>Nghĩa</th>" : ""}
                 <th style="width:32px"></th>
               </tr>
             </thead>
             <tbody>
               ${relList
                 .map(
                   (r) => `
                   <tr>
                     <td style="font-family:var(--font-zh); font-size:15.5px; font-weight:700">${Components.esc(r.hz)}</td>
                     <td class="py-text" style="font-size:12.5px">${Components.esc(r.py || "")}</td>
                     ${!isZh ? `<td style="font-size:13px; color:var(--text-muted)">${Components.esc(r.vi || "")}</td>` : ""}
                     <td><button type="button" class="btn-ghost-audio" data-speak-text="${Components.esc(r.hz)}" style="width:26px;height:26px;min-height:26px;padding:0">${Icons.speaker}</button></td>
                   </tr>`
                 )
                 .join("")}
             </tbody>
           </table>
         </div>`
      : "";

    return `<div class="cb-wrap stack-sm">${introHtml}<div class="cb-sec-heading">${isZh ? "逐字拆解" : "Phân tích từng chữ để dễ nhớ"}</div>${charCards}${combineHtml}${relHtml}</div>`;
  },

  async openCharBreakdownModal(word, meta = {}) {
    if (typeof SecretHints !== "undefined" && SecretHints.trackBreakdown) SecretHints.trackBreakdown(word);
    const isZh = I18N.isZh();
    document.getElementById("cb-modal-backdrop")?.remove();
    const wrap = document.createElement("div");
    wrap.id = "cb-modal-backdrop";
    wrap.className = "cb-modal-backdrop";
    wrap.innerHTML = `
      <div class="cb-modal" role="dialog" aria-modal="true">
        <div class="row-between" style="gap:10px; padding-bottom:10px; border-bottom:1px solid var(--border)">
          <div>
            <div style="font-size:11.5px; font-weight:800; color:var(--primary); text-transform:uppercase">
              ${isZh ? "逐字部件拆解 · 速记" : "Phân tích bộ thủ & mẹo nhớ chi tiết"}
            </div>
            <div class="row" style="gap:8px; align-items:baseline; margin-top:2px; flex-wrap:wrap">
              <span style="font-family:var(--font-zh); font-size:28px; font-weight:800">${Components.esc(word)}</span>
              ${meta.pinyin ? `<span class="py-text" style="font-size:15px">${Components.esc(meta.pinyin)}</span>` : ""}
              ${!isZh && meta.meaning_vi ? `<span style="font-size:14px; font-weight:700; color:var(--text-muted)">· ${Components.esc(meta.meaning_vi)}</span>` : ""}
            </div>
          </div>
          <div class="row" style="gap:6px; flex-shrink:0">
            <button type="button" class="btn btn-soft btn-icon" style="width:34px;height:34px;min-height:34px" data-speak-text="${Components.esc(word)}">${Icons.speaker}</button>
            <button type="button" class="btn btn-soft btn-icon" style="width:34px;height:34px;min-height:34px" id="cb-modal-close">✕</button>
          </div>
        </div>
        <div id="cb-modal-body" style="padding-top:12px">
          <div style="font-size:13px; color:var(--text-muted)">${isZh ? "正在加载拆解…" : "Đang tải phân tích…"}</div>
        </div>
      </div>
    `;
    document.body.appendChild(wrap);
    const close = () => wrap.remove();
    wrap.addEventListener("click", (e) => { if (e.target === wrap) close(); });
    wrap.querySelector("#cb-modal-close")?.addEventListener("click", close);
    const bodyEl = wrap.querySelector("#cb-modal-body");
    const html = await this.renderCharBreakdownHtml(word, meta);
    if (bodyEl) {
      bodyEl.innerHTML = html || `<div style="font-size:13.5px; color:var(--text-muted)">${isZh ? "暂无该词的详细拆解数据。" : "Từ này chưa có dữ liệu phân tích chi tiết."}</div>`;
    }
  },
};

// Global alias so app.js & components.js can always access HSK4.* cleanly
const HSK4 = HSK4Views;
if (typeof window !== "undefined") window.HSK4 = HSK4Views;
