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

const HSK4State = {
  activeSkill: "listening",
  skillSubMode: "exam",
  skillUnitFilter: 0, // 0 = all 10 textbook chapters, 1..10 = specific chapter
  itemIdx: 0,
  drillIdx: 0,
  strokeIdx: 0,
  currTab: "chapters", // chapters | vocab | grammar | particles
  unitTab: "practice", // practice | vocab | notes
  unitSkill: "listening", // listening | speaking | reading | writing
  unitSubMode: "exam", // exam | vocab_drill | stroke
  activeUnitNo: 0,
  vocabQuery: "",
  vocabStd: "hsk2",
  vocabLevel: 4,
  vocabUnit: 0,
  vocabPage: 1,
  noteQuery: "",
  noteTag: "",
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
      else if (HSK4State.currTab === "grammar") await this.renderGrammarTab();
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
                  <span class="pill">${u.word_count} ${Components.esc(I18N.t("words_count"))} · ${totItems} ${isZh ? "题" : "bài"}</span>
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
      const media = Illustrations.chapterMedia(u.unit_no);

      main.innerHTML = `
        <div class="page-wrap stack-lg">
          ${isZh ? `<div class="zh-immersion-bar"><span>💡 ${Components.esc(I18N.t("zh_immersion_tip"))}</span></div>` : ""}
          <div class="row-between">
            <a href="#curriculum" class="btn btn-soft btn-sm">${Components.esc(I18N.t("back_to_book"))}</a>
            <div class="row" style="gap:8px">
              ${u.unit_no > 1 ? `<a href="#unit/${u.unit_no - 1}" class="btn btn-soft btn-sm">‹ ${isZh ? `第${u.unit_no - 1}课` : `Bài ${u.unit_no - 1}`}</a>` : ""}
              ${u.unit_no < 10 ? `<a href="#unit/${u.unit_no + 1}" class="btn btn-soft btn-sm">${isZh ? `第${u.unit_no + 1}课` : `Bài ${u.unit_no + 1}`} ›</a>` : ""}
              <a href="${Components.esc(u.textbook_url)}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">📖 ${Components.esc(I18N.t("open_textbook"))} ↗</a>
            </div>
          </div>

          <section class="unit-hero-card">
            <img src="${media.img}" alt="${Components.esc(u.title_zh)}" class="unit-hero-photo" />
            <div style="min-width:0">
              <div class="row">
                <span class="pill pill-primary">${isZh ? `第${u.unit_no}课 / 10` : `Bài ${u.unit_no} / 10`}</span>
                <span class="pill">${data.vocab.length} ${Components.esc(I18N.t("words_count"))}</span>
                <span class="pill ${doneEx > 0 ? "pill-sage" : ""}">🎯 ${doneEx}/${totalEx} ${isZh ? "听说读写题" : "bài 4 kỹ năng"}</span>
              </div>
              <h1 style="margin:6px 0 2px; font-size:23px">
                <span style="font-family:var(--font-zh)">${Components.esc(u.title_zh)}</span>
                ${!isZh ? `<span style="font-size:17px; font-weight:600; color:var(--text-muted); margin-left:8px">${Components.esc(u.title_vi)}</span>` : `<span style="font-size:15px; font-weight:500; color:var(--text-muted); margin-left:8px">${Components.esc(u.pinyin)}</span>`}
              </h1>
              <div style="font-size:13.5px; color:var(--text-muted)">${Components.esc(isZh ? u.summary_zh : u.summary_vi)}</div>
              <div class="unit-meme-bubble">
                <span>🎭 ${Components.esc(isZh ? media.meme_zh : media.meme_vi)}</span>
                <button type="button" class="btn btn-soft btn-icon" style="width:32px;height:32px;min-height:32px;flex-shrink:0" data-speak-text="${Components.esc(media.meme_zh.replace(/[“”]/g, ""))}" title="${Components.esc(I18N.t("listen_btn"))}">${Icons.speaker}</button>
              </div>
            </div>
          </section>

          <div class="subtabs" role="tablist">
            <button type="button" class="subtab ${HSK4State.unitTab === "practice" ? "active" : ""}" data-utab="practice">🎯 ${Components.esc(I18N.t("unit_tab_practice"))} (${totalEx})</button>
            <button type="button" class="subtab ${HSK4State.unitTab === "vocab" ? "active" : ""}" data-utab="vocab">📖 ${Components.esc(I18N.t("unit_tab_vocab"))}</button>
            <button type="button" class="subtab ${HSK4State.unitTab === "notes" ? "active" : ""}" data-utab="notes">📝 ${Components.esc(I18N.t("unit_tab_notes"))} (${data.notes.length})</button>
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
      if (HSK4State.unitTab === "vocab") this.renderUnitVocabTab(body, data);
      else if (HSK4State.unitTab === "notes") this.renderUnitNotesTab(body, data);
      else this.renderUnitPracticeTab(body, data);
    } catch (e) {
      main.innerHTML = `<div class="card"><p style="color:var(--danger)">${Components.esc(e.message)}</p></div>`;
    }
  },

  renderUnitPracticeTab(body, data) {
    const isZh = I18N.isZh();
    const activeSk = HSK4State.unitSkill || "listening";
    const itemsMap = data.skills_items || {};
    const statsMap = data.skill_stats || {};
    const curItems = itemsMap[activeSk] || [];
    const subMode = HSK4State.unitSubMode || "exam";

    body.innerHTML = `
      <div class="stack-md">
        <!-- Unified 4-Skill Selector directly inside this textbook chapter -->
        <div class="unit-skill-bar" role="tablist">
          ${Object.entries(SKILL_META)
            .map(([k, m]) => {
              const st = statsMap[k] || { completed_items: 0, total_items: (itemsMap[k] || []).length };
              return `
                <button type="button" class="unit-skill-btn ${k === activeSk ? "active" : ""}" data-unit-sk="${k}">
                  <div class="skill-tile-ico ${m.cls}" style="width:38px; height:38px; border-radius:11px">${m.svg}</div>
                  <div style="min-width:0">
                    <div style="font-size:15px; font-weight:700; line-height:1.25">
                      ${isZh ? `<span style="font-family:var(--font-zh)">${m.zh}</span>` : `${Components.esc(I18N.t(m.key))} <span style="font-family:var(--font-zh); font-weight:500; color:var(--text-muted); font-size:13px">${m.zh}</span>`}
                    </div>
                    <div style="font-size:12px; color:${st.completed_items >= st.total_items && st.total_items > 0 ? "var(--sage)" : "var(--text-muted)"}; font-weight:600; margin-top:2px">
                      ${st.completed_items}/${st.total_items} ${isZh ? "题" : "bài"}
                    </div>
                  </div>
                </button>`;
            })
            .join("")}
        </div>

        <div class="row-between" style="flex-wrap:wrap; gap:10px">
          ${
            subMode === "exam" && curItems.length > 0
              ? `<div class="item-pager">
                   ${curItems
                     .map((it, idx) => {
                       const isAct = idx === HSK4State.itemIdx % curItems.length;
                       return `<button type="button" class="item-dot-btn ${isAct ? "active" : ""} ${it.completed ? "done" : ""}" data-up-idx="${idx}">${it.completed ? "✓ " : ""}${isZh ? `第${idx + 1}题` : `Bài ${idx + 1}`}</button>`;
                     })
                     .join("")}
                 </div>`
              : `<div></div>`
          }

          ${
            activeSk === "listening"
              ? `<div class="subtabs">
                   <button type="button" class="subtab ${subMode === "exam" ? "active" : ""}" data-u-submode="exam">${Components.esc(I18N.t("mode_exam_listen"))} (${curItems.length})</button>
                   <button type="button" class="subtab ${subMode === "vocab_drill" ? "active" : ""}" data-u-submode="vocab_drill">${Components.esc(I18N.t("mode_unit_vocab_listen"))}</button>
                 </div>`
              : activeSk === "writing"
                ? `<div class="subtabs">
                     <button type="button" class="subtab ${subMode === "exam" ? "active" : ""}" data-u-submode="exam">${Components.esc(I18N.t("mode_exam_write"))} (${curItems.length})</button>
                     <button type="button" class="subtab ${subMode === "stroke" ? "active" : ""}" data-u-submode="stroke">${Components.esc(I18N.t("mode_unit_stroke_write"))}</button>
                   </div>`
                : ""
          }
        </div>

        <div id="up-stage" class="focus-wrap" style="width:100%"></div>
      </div>
    `;

    body.querySelectorAll("[data-unit-sk]").forEach((b) => {
      b.addEventListener("click", () => {
        HSK4State.unitSkill = b.dataset.unitSk;
        HSK4State.unitSubMode = "exam";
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
    const onIndexChange = () => this.renderUnitPracticeTab(body, data);
    if (activeSk === "listening") {
      if (subMode === "vocab_drill") {
        this.renderListeningVocabDrill(stage, data.dynamic_listening || [], () => this.renderUnitWorkspace(data.unit.unit_no, "listening"));
      } else {
        this.renderListeningExam(stage, curItems, onIndexChange);
      }
    } else if (activeSk === "speaking") {
      this.renderSpeakingSkill(stage, curItems, onIndexChange);
    } else if (activeSk === "reading") {
      this.renderReadingSkill(stage, curItems, onIndexChange);
    } else if (activeSk === "writing") {
      if (subMode === "stroke") {
        this.renderStrokePractice(stage, data.stroke_chars || []);
      } else {
        this.renderWritingExam(stage, curItems, onIndexChange);
      }
    }
  },

  renderUnitVocabTab(body, data) {
    const isZh = I18N.lang === "zh";
    body.innerHTML = `
      <div class="stack-lg">
        <div class="vocab-grid">
          ${data.vocab
            .map(
              (w) => `
              <article class="vocab-card">
                <div>
                  <div class="row-between">
                    <span class="vocab-zh">${Components.esc(w.hanzi)}</span>
                    <button type="button" class="btn btn-soft btn-icon" style="width:36px;height:36px;min-height:36px" data-speak-text="${Components.esc(w.hanzi)}">${Icons.speaker}</button>
                  </div>
                  <div class="py-text" style="font-size:15px">${Components.renderTonePinyin(w.pinyin, w.tone_numbers)}</div>
                  <div class="row" style="margin:6px 0">
                    ${!isZh && w.han_viet ? `<span class="pill">${Components.esc(w.han_viet)}</span>` : ""}
                    <span class="pill">${Components.esc(I18N.pos(w.pos))}</span>
                    ${isZh && w.radical ? `<span class="pill">部首 ${Components.esc(w.radical)}</span>` : ""}
                  </div>
                  ${!isZh ? `<div style="font-size:14px; font-weight:600">${Components.esc(w.meaning_vi)}</div>` : `<div style="font-size:12.5px; color:var(--text-soft)">选中汉字可翻译</div>`}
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
        </div>

        ${
          data.grammar.length
            ? `<div class="stack-md">
                 <h3 style="margin:0">${isZh ? "本课核心语法" : "Ngữ pháp trọng tâm bài này"}</h3>
                 ${data.grammar
                   .map(
                     (g) => `
                     <div class="card stack-sm" style="padding:20px">
                       <div class="row-between">
                         <strong style="font-family:var(--font-zh); font-size:22px">${Components.esc(g.pattern)}</strong>
                         <button type="button" class="btn btn-soft btn-sm" data-speak-text="${Components.esc(g.example_zh)}">${Icons.speaker}</button>
                       </div>
                       ${!isZh ? `<div style="font-size:14.5px">${Components.esc(g.explanation_vi)}</div>` : `<div style="font-size:13.5px; color:var(--text-muted)">${Components.esc(g.pinyin)} · ${Components.esc(g.formula)}</div>`}
                       <div class="card-soft" style="font-size:14px">
                         <strong style="font-family:var(--font-zh); font-size:19px">${Components.esc(g.example_zh)}</strong>
                         ${!isZh ? ` — ${Components.esc(g.example_vi)}` : `<div style="font-size:13px; color:var(--text-muted); margin-top:2px">${Components.esc(g.example_py)}</div>`}
                       </div>
                     </div>`
                   )
                   .join("")}
               </div>`
            : ""
        }
      </div>
    `;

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
        toast(`Đã lưu "${btn.dataset.quickNote}" vào Sổ ghi chú!`);
      });
    });
  },

  renderUnitNotesTab(body, data) {
    this.renderNotesWidget(body, { unitNo: data.unit.unit_no, defaultTag: `Bài ${data.unit.unit_no}`, initialNotes: data.notes, onSaved: () => this.renderUnitWorkspace(data.unit.unit_no) });
  },

  /* ============================================================
     3. PERSONAL VOCABULARY NOTEBOOK (#notes — Sổ ghi chú / 生词本)
     ============================================================ */
  async renderNotesPage() {
    const main = document.getElementById("main-content");
    main.innerHTML = `<div class="loading-state"><div class="spinner"></div></div>`;
    try {
      const res = await API.notes(HSK4State.noteQuery, HSK4State.noteTag);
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
        unitNo: 0,
        defaultTag: I18N.lang === "zh" ? "易忘" : "Cần nhớ",
        initialNotes: res.notes,
        tags: res.tags,
        showFilters: true,
        onSaved: () => this.renderNotesPage(),
      });
    } catch (e) {
      main.innerHTML = `<div class="card"><p style="color:var(--danger)">${Components.esc(e.message)}</p></div>`;
    }
  },

  renderNotesWidget(container, { unitNo = 0, defaultTag = "Cần nhớ", initialNotes = [], tags = [], showFilters = false, onSaved = () => {} }) {
    container.innerHTML = `
      <div class="stack-lg">
        <!-- Quick-Add Personal Chinese Word Note -->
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
          <div class="form-grid" style="grid-template-columns: 2fr 1fr">
            <input class="input" id="note-text" placeholder="${Components.esc(I18N.t("note_text_ph"))}" />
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
            ? `<div class="row-between">
                 <input class="input" id="note-search" style="max-width:320px" placeholder="${Components.esc(I18N.t("note_search_ph"))}" value="${Components.esc(HSK4State.noteQuery)}" />
                 <div class="row">
                   <button type="button" class="level-pill ${!HSK4State.noteTag ? "active" : ""}" data-ntag="">${Components.esc(I18N.t("all_tags"))}</button>
                   ${tags.map((tg) => `<button type="button" class="level-pill ${HSK4State.noteTag === tg ? "active" : ""}" data-ntag="${Components.esc(tg)}">${Components.esc(tg)}</button>`).join("")}
                 </div>
               </div>`
            : ""
        }

        ${
          initialNotes.length
            ? `<div class="notes-grid">
                ${initialNotes
                  .map(
                    (n) => `
                    <article class="note-card">
                      <div>
                        <div class="row-between">
                          <span class="vocab-zh" style="font-size:30px">${Components.esc(n.hanzi)}</span>
                          <div class="row" style="gap:6px">
                            <button type="button" class="btn btn-soft btn-icon" style="width:34px;height:34px;min-height:34px" data-speak-text="${Components.esc(n.hanzi)}">${Icons.speaker}</button>
                            <button type="button" class="btn btn-soft btn-icon" style="width:34px;height:34px;min-height:34px" data-del-note="${n.id}" title="Xóa">✕</button>
                          </div>
                        </div>
                        ${n.pinyin ? `<div class="py-text" style="font-size:15px">${Components.renderTonePinyin(n.pinyin)}</div>` : ""}
                        <div class="row" style="margin:5px 0">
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
                    </article>`
                  )
                  .join("")}
               </div>`
            : `<div class="card center" style="padding:36px; color:var(--text-muted)">${Components.esc(I18N.t("note_empty"))}</div>`
        }
      </div>
    `;

    // Auto-fill from 3,317-word SQLite DB
    document.getElementById("btn-note-autofill")?.addEventListener("click", async () => {
      const hz = (document.getElementById("note-hanzi").value || "").trim();
      if (!hz) return toast(I18N.t("note_hanzi_ph"));
      const res = await API.dict(hz);
      const m = (res.matches || [])[0];
      if (m) {
        document.getElementById("note-pinyin").value = m.pinyin || "";
        document.getElementById("note-hv").value = m.han_viet || "";
        document.getElementById("note-meaning").value = m.meaning_vi || "";
        AudioEngine.speak(hz);
        toast("✓ Đã tự điền từ kho 3.317 từ HSK!");
      } else {
        toast("Không có sẵn trong từ điển — bạn tự nhập nghĩa nhé!");
      }
    });

    document.getElementById("btn-note-save")?.addEventListener("click", async () => {
      const hz = (document.getElementById("note-hanzi").value || "").trim();
      if (!hz) return toast(I18N.t("note_hanzi_ph"));
      try {
        await API.createNote({
          hanzi: hz,
          pinyin: document.getElementById("note-pinyin").value,
          han_viet: document.getElementById("note-hv").value,
          meaning_vi: document.getElementById("note-meaning").value,
          note_text: document.getElementById("note-text").value,
          tag: document.getElementById("note-tag").value,
          unit_no: unitNo,
          add_to_srs: document.getElementById("note-add-srs").checked,
        });
        AudioEngine.chime("ok");
        toast(`✓ Đã lưu "${hz}"!`);
        onSaved();
      } catch (e) { toast(e.message); }
    });

    let t = null;
    document.getElementById("note-search")?.addEventListener("input", (e) => {
      clearTimeout(t);
      t = setTimeout(() => { HSK4State.noteQuery = e.target.value; onSaved(); }, 250);
    });

    container.querySelectorAll("[data-ntag]").forEach((b) => {
      b.addEventListener("click", () => { HSK4State.noteTag = b.dataset.ntag; onSaved(); });
    });

    container.querySelectorAll("[data-del-note]").forEach((b) => {
      b.addEventListener("click", async () => {
        await API.deleteNote(Number(b.dataset.delNote));
        toast("Đã xóa ghi chú.");
        onSaved();
      });
    });

    container.querySelectorAll("[data-note-srs]").forEach((b) => {
      b.addEventListener("click", async () => {
        await API.noteAddSrs(Number(b.dataset.noteSrs));
        b.disabled = true; b.classList.remove("btn-secondary"); b.classList.add("btn-sage");
        b.textContent = I18N.t("in_srs");
        toast("Đã thêm vào hàng Ôn tập!");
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
                <option value="0" ${uFilter === 0 ? "selected" : ""}>${Components.esc(I18N.t("all_chapters_filter"))} (30 ${isZh ? "题" : "bài"})</option>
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
              skill === "listening"
                ? `<div class="subtabs">
                     <button type="button" class="subtab ${HSK4State.skillSubMode === "exam" ? "active" : ""}" data-submode="exam">${Components.esc(I18N.t("mode_exam_listen"))} (${data.items.length})</button>
                     <button type="button" class="subtab ${HSK4State.skillSubMode === "vocab_drill" ? "active" : ""}" data-submode="vocab_drill">${Components.esc(I18N.t("mode_vocab_listen"))}</button>
                   </div>`
                : skill === "writing"
                  ? `<div class="subtabs">
                       <button type="button" class="subtab ${HSK4State.skillSubMode === "exam" ? "active" : ""}" data-submode="exam">${Components.esc(I18N.t("mode_exam_write"))} (${data.items.length})</button>
                       <button type="button" class="subtab ${HSK4State.skillSubMode === "stroke" ? "active" : ""}" data-submode="stroke">${Components.esc(I18N.t("mode_stroke_write"))}</button>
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
        if (HSK4State.skillSubMode === "vocab_drill") this.renderListeningVocabDrill(stage, data.dynamic_drills, () => this.renderSkillsHub("listening"));
        else this.renderListeningExam(stage, data.items);
      } else if (skill === "speaking") {
        this.renderSpeakingSkill(stage, data.items);
      } else if (skill === "reading") {
        this.renderReadingSkill(stage, data.items);
      } else if (skill === "writing") {
        if (HSK4State.skillSubMode === "stroke") this.renderStrokePractice(stage, data.dynamic_drills);
        else this.renderWritingExam(stage, data.items);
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

  renderStrokePractice(stage, chars) {
    if (!chars.length) return;
    const isZh = I18N.isZh();
    const ch = chars[HSK4State.strokeIdx % chars.length];
    let strokeCount = 0;

    stage.innerHTML = `
      <div class="card center stack-md">
        <div class="row-between" style="width:100%">
          <span class="pill pill-primary">${Components.esc(I18N.t("mode_stroke_write"))} (${(HSK4State.strokeIdx % chars.length) + 1}/${chars.length})</span>
          <span class="pill">${!isZh ? `${Components.esc(ch.han_viet)} · ` : ""}部首 ${Components.esc(ch.radical)}</span>
        </div>
        <div class="row center">
          <strong style="font-size:20px">${Components.renderTonePinyin(ch.pinyin, ch.tone_numbers)}</strong>
          ${!isZh ? `<span style="color:var(--text-muted)">· ${Components.esc(ch.meaning_vi)}</span>` : ""}
          <button type="button" class="btn btn-soft btn-sm" data-speak-text="${Components.esc(ch.hanzi)}">${Icons.speaker}</button>
        </div>
        <div class="tianzige-wrap">
          <div class="tianzige-grid"></div>
          <div class="tianzige-guide">${Components.esc(ch.hanzi)}</div>
          <canvas id="tianzige-canvas" class="tianzige-canvas" width="240" height="240"></canvas>
        </div>
        <div class="row center">
          <button type="button" class="btn btn-soft btn-sm" id="btn-tz-clear">${Components.esc(I18N.t("reset_btn"))}</button>
          <button type="button" class="btn btn-primary btn-sm" id="btn-tz-score">✨ ${isZh ? "给手写打分" : "Chấm điểm chữ viết"}</button>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-tz-done">${Components.esc(I18N.t("next_btn"))}</button>
        </div>
        <div id="tz-score-fb" style="width:100%"></div>
        <details class="clean-details" style="width:100%; text-align:left">
          <summary>📏 ${isZh ? "查看田字格手写评分规则" : "Xem bộ luật chấm điểm viết chữ 田字格"}</summary>
          <div class="card-soft stack-sm" style="margin-top:8px; font-size:13px; color:var(--text-muted)">
            ${
              isZh
                ? `<div>• <strong>四大维度：</strong>笔画完整 (35%) · 字形贴合 (30%) · 结构居中 (20%) · 运笔规范 (15%)。</div>
                   <div>• <strong>鼠标/触屏友好：</strong>允许合理的手写轻微抖动，但会真实检测漏写区域与乱涂画，帮您把每个汉字写得既轻松又工整。</div>`
                : `<div>• <strong>4 tiêu chí:</strong> Độ đầy đủ nét (35%) · Độ khớp hình chữ (30%) · Cân đối khung 田字格 (20%) · Nhịp nét viết (15%).</div>
                   <div>• <strong>Thân thiện chuột/cảm ứng:</strong> Khoan dung độ rung tay nhẹ khi viết bằng chuột, nhưng vẫn bắt chính xác góc thiếu nét hoặc tô vẽ bừa!</div>`
            }
          </div>
        </details>
        <div class="row center">${chars.slice(0, 10).map((c, i) => `<button type="button" class="p-pill ${i === HSK4State.strokeIdx % chars.length ? "active" : ""}" data-tz-pick="${i}" style="min-height:38px; padding:4px 11px"><span class="p-zh" style="font-size:20px">${Components.esc(c.hanzi)}</span></button>`).join("")}</div>
      </div>
    `;
    const canvas = document.getElementById("tianzige-canvas");
    const ctx = canvas.getContext("2d");
    ctx.strokeStyle = "#1C1B19"; ctx.lineWidth = 10; ctx.lineCap = "round"; ctx.lineJoin = "round";
    let drawing = false;
    const pos = (e) => { const r = canvas.getBoundingClientRect(); const t = e.touches ? e.touches[0] : e; return { x: ((t.clientX - r.left) / r.width) * 240, y: ((t.clientY - r.top) / r.height) * 240 }; };
    const start = (e) => { e.preventDefault(); drawing = true; strokeCount++; const p = pos(e); ctx.beginPath(); ctx.moveTo(p.x, p.y); };
    const move = (e) => { if (!drawing) return; e.preventDefault(); const p = pos(e); ctx.lineTo(p.x, p.y); ctx.stroke(); };
    const end = () => { drawing = false; };
    canvas.addEventListener("mousedown", start); canvas.addEventListener("mousemove", move); window.addEventListener("mouseup", end);
    canvas.addEventListener("touchstart", start, { passive: false }); canvas.addEventListener("touchmove", move, { passive: false }); canvas.addEventListener("touchend", end);

    document.getElementById("btn-tz-clear")?.addEventListener("click", () => {
      ctx.clearRect(0, 0, 240, 240);
      strokeCount = 0;
      const fb = document.getElementById("tz-score-fb");
      if (fb) fb.innerHTML = "";
    });

    document.getElementById("btn-tz-score")?.addEventListener("click", async () => {
      const metrics = this.analyzeTianzigeCanvas(canvas, ch.hanzi);
      const btn = document.getElementById("btn-tz-score");
      btn.disabled = true;
      try {
        const res = await API.scoreWriting({
          kind: "handwriting",
          hanzi: ch.hanzi,
          stroke_count: strokeCount,
          ...metrics,
        });
        AudioEngine.chime(res.passed ? "ok" : "retry");
        CatStickers.pop(res.total_score);
        document.getElementById("tz-score-fb").innerHTML = this.renderRubricCard(res);
      } catch (e) {
        toast(e.message);
      } finally {
        btn.disabled = false;
      }
    });

    document.getElementById("btn-tz-done")?.addEventListener("click", () => {
      HSK4State.strokeIdx = (HSK4State.strokeIdx + 1) % chars.length;
      this.renderStrokePractice(stage, chars);
    });
    stage.querySelectorAll("[data-tz-pick]").forEach((b) => b.addEventListener("click", () => { HSK4State.strokeIdx = Number(b.dataset.tzPick); this.renderStrokePractice(stage, chars); }));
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
            <article class="vocab-card">
              <div>
                <div class="row-between">
                  <span class="vocab-zh">${Components.esc(w.hanzi)}</span>
                  <button type="button" class="btn btn-soft btn-icon" style="width:36px;height:36px;min-height:36px" data-speak-text="${Components.esc(w.hanzi)}">${Icons.speaker}</button>
                </div>
                <div class="py-text" style="font-size:15px">${Components.renderTonePinyin(w.pinyin, w.tone_numbers)}</div>
                <div class="row" style="margin:6px 0">
                  ${!isZh && w.han_viet ? `<span class="pill">${Components.esc(w.han_viet)}</span>` : ""}
                  <span class="pill">${Components.esc(I18N.pos(w.pos))}</span>
                  ${isZh && w.radical ? `<span class="pill">部首 ${Components.esc(w.radical)}</span>` : ""}
                </div>
                ${!isZh ? `<div style="font-size:14.5px; font-weight:600">${Components.esc(w.meaning_vi)}</div>` : `<div style="font-size:12.5px; color:var(--text-soft)">选中汉字可弹出翻译</div>`}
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
    body.querySelectorAll("[data-add-hsk-srs]").forEach((btn) => btn.addEventListener("click", async () => { const r = await API.hsk4AddSrs(Number(btn.dataset.addHskSrs)); btn.disabled = true; btn.classList.remove("btn-secondary"); btn.classList.add("btn-sage"); btn.textContent = I18N.t("in_srs"); toast(`✓ ${r.hanzi}`); }));
    body.querySelectorAll("[data-quick-note]").forEach((btn) => btn.addEventListener("click", async () => { await API.createNote({ hanzi: btn.dataset.quickNote, pinyin: btn.dataset.qnPy, han_viet: btn.dataset.qnHv, meaning_vi: btn.dataset.qnVi, tag: "HSK 4" }); btn.disabled = true; btn.textContent = "✓"; toast(`✓ ${btn.dataset.quickNote}`); }));
    document.getElementById("btn-vp-prev")?.addEventListener("click", () => { if (HSK4State.vocabPage > 1) { HSK4State.vocabPage--; this.renderVocabTab(units); } });
    document.getElementById("btn-vp-next")?.addEventListener("click", () => { if (HSK4State.vocabPage < totalPages) { HSK4State.vocabPage++; this.renderVocabTab(units); } });
  },

  async renderGrammarTab() {
    const body = document.getElementById("curriculum-body");
    const { grammar } = await API.hsk4Grammar();
    const isZh = I18N.isZh();
    body.innerHTML = `
      <div class="stack-md">
        ${grammar.map((g, idx) => `
          <article class="card stack-sm" style="padding:22px">
            <div class="row-between">
              <div>
                ${!isZh ? `<span class="pill pill-primary">${Components.esc(g.category)}</span>` : `<span class="pill pill-primary">HSK 4 语法</span>`}
                <h3 style="margin:6px 0 2px; font-family:var(--font-zh); font-size:24px">${Components.esc(g.pattern)} <span style="font-family:var(--font-ui); font-size:14px; font-weight:600; color:var(--text-muted)">${Components.esc(g.pinyin)}</span></h3>
              </div>
              <button type="button" class="btn btn-soft btn-sm" data-speak-text="${Components.esc(g.example_zh)}">${Icons.speaker} ${Components.esc(I18N.t("listen_btn"))}</button>
            </div>
            ${!isZh ? `<div style="font-size:15px; font-weight:600">${Components.esc(g.explanation_vi)}</div><div class="card-soft" style="font-size:13.5px"><code>${Components.esc(g.formula)}</code></div>` : ""}
            ${Components.renderSentenceCard({ chunks: g.chunks, natural_vi: g.example_vi }, idx, State.tiers)}
            ${!isZh ? `<div class="feedback-banner retry" style="font-size:13.5px">⚠️ ${Components.esc(g.vi_trap)}</div>` : ""}
          </article>`).join("")}
      </div>
    `;
    body.querySelectorAll("[data-play-chunks]").forEach((btn) => btn.addEventListener("click", () => {
      const gIdx = Number(btn.dataset.playChunks);
      const card = body.querySelector(`[data-sentence-card="${gIdx}"]`);
      AudioEngine.speakChunks(grammar[gIdx].chunks, AudioEngine.rate, (activeIdx) => card.querySelectorAll(".chunk-box").forEach((box, idx) => box.classList.toggle("speaking", idx === activeIdx)));
    }));
    body.querySelectorAll("[data-lookup-zh]").forEach((btn) => btn.addEventListener("click", (e) => { e.stopPropagation(); Components.openDictPopover(btn.dataset.lookupZh, btn); }));
  },
};
