/* HánXuôi v2 — Clean, Low-Text, Visual-First SPA Controller */

const State = {
  user: null,
  dashboard: null,
  particles: null,
  learnTab: "path", // path | particles | placement
  selectedLevelCode: null,
  selectedParticle: "的",
  tiers: Components.getTierPrefs(),

  // Lesson Focus Mode
  lessonData: null,
  lessonStep: 1,
  wordIdx: 0,
  sentIdx: 0,
  exIdx: 0,
  exStreak: 0,
  exCorrectCount: 0,
  exTotalAnswered: 0,
  reflexTimes: [],
  exTimerId: null,
  exStartTime: 0,
  fgChunkIdx: 0,
  speakIdx: 0,
  speakMode: "read",
  speakScores: [],
  lastSpeechResult: null,
  micReady: false,

  // Review
  reviewMode: "cue",
  reviewUnit: "all",   // "all" | "0" (unassigned) | "1".."10"
  reviewView: "study", // "study" | "list" (grouped by lesson)
  reviewQueue: [],
  reviewIdx: 0,
  reviewFlipped: false,
  reviewDone: 0,

  // Account
  accountTab: "settings",
};

function toast(msg) {
  const c = document.getElementById("toast-container");
  const el = document.createElement("div");
  el.className = "toast";
  el.textContent = msg;
  c.appendChild(el);
  setTimeout(() => el.remove(), 2800);
}

function greetingVi() {
  const h = new Date().getHours();
  if (h < 12) return I18N.t("greeting_m");
  if (h < 18) return I18N.t("greeting_a");
  return I18N.t("greeting_e");
}

function applyUserPrefs(user) {
  if (!user) return;
  State.user = user;
  AudioEngine.soundEffectsEnabled = !!user.sound_effects;
  document.body.classList.toggle("high-contrast", !!user.high_contrast);
}

function setActiveNav(route) {
  document.querySelectorAll("[data-nav]").forEach((a) => {
    a.classList.toggle("active", a.dataset.nav === route);
  });
}

function syncSidebarWidget(user, todayMin) {
  if (!user) return;
  const pct = Math.min(100, Math.round(((todayMin ?? 0) / (user.daily_goal_minutes || 15)) * 100));
  const st = `🔥 ${user.streak_days} ${I18N.t("streak_days")}`;
  const sideStreak = document.getElementById("side-streak");
  const mobStreak = document.getElementById("mob-streak");
  const sideGoal = document.getElementById("side-goal");
  const sideBar = document.getElementById("side-bar");
  if (sideStreak) sideStreak.textContent = st;
  if (mobStreak) mobStreak.textContent = st;
  if (sideGoal) sideGoal.textContent = `${todayMin ?? 0}/${user.daily_goal_minutes}${I18N.isZh() ? "分" : "p"}`;
  if (sideBar) sideBar.style.width = `${pct}%`;
}

function updateDueBadge(count) {
  const b = document.getElementById("nav-due-badge");
  if (!b) return;
  if (count > 0) {
    b.textContent = count;
    b.classList.remove("hidden");
  } else {
    b.classList.add("hidden");
  }
}

function clearTimers() {
  if (State.exTimerId) {
    clearInterval(State.exTimerId);
    State.exTimerId = null;
  }
  AudioEngine.stop();
}

/* ============================================================
   ROUTER
   ============================================================ */
async function route() {
  clearTimers();
  Components.closeDictPopover();
  I18N.applyStaticShell();
  const hash = (window.location.hash || "#learn").replace(/^#/, "");
  const [section, param, subparam] = hash.split("/");
  document.body.classList.toggle("focus-mode", section === "lesson" && !!param);

  if (section === "lesson" && param) {
    setActiveNav("learn");
    await openLesson(Number(param));
  } else if (section === "unit" && param) {
    setActiveNav("curriculum");
    await HSK4Views.renderUnitWorkspace(Number(param), subparam || null);
  } else if (section === "skills") {
    const sk = param && SKILL_META[param] ? param : HSK4State.activeSkill;
    document.querySelectorAll("[data-nav]").forEach((a) => {
      a.classList.toggle("active", a.dataset.nav === `skill-${sk}` || a.dataset.nav === "skills-mob");
    });
    await HSK4Views.renderSkillsHub(sk);
  } else if (section === "curriculum") {
    setActiveNav("curriculum");
    await HSK4Views.renderCurriculumPage();
  } else if (section === "notes") {
    setActiveNav("notes");
    await HSK4Views.renderNotesPage();
  } else if (section === "review") {
    setActiveNav("review");
    await renderReviewPage();
  } else if (section === "progress") {
    setActiveNav("progress");
    await renderProgressPage();
  } else if (section === "account") {
    setActiveNav("account");
    await renderAccountPage();
  } else {
    setActiveNav("learn");
    await renderLearnHome();
  }
}

/* ============================================================
   1. HOME ("Học" — Modern 2026 Bento Grid Dashboard)
   ============================================================ */
async function renderLearnHome() {
  const main = document.getElementById("main-content");
  main.innerHTML = `<div class="loading-state"><div class="spinner"></div></div>`;
  try {
    const [data, hskOv] = await Promise.all([API.dashboard(), API.hsk4Overview()]);
    State.dashboard = data;
    HSK4State.overview = hskOv;
    applyUserPrefs(data.user);
    updateDueBadge(data.due_reviews);
    syncSidebarWidget(data.user, data.today_minutes);

    const u = data.user;
    if (State.selectedLevelCode === null) {
      State.selectedLevelCode = Math.min(2, u.recommended_level || 0);
    }

    const goalPct = Math.min(100, Math.round((data.today_minutes / u.daily_goal_minutes) * 100));
    const r = 34;
    const circ = 2 * Math.PI * r;
    const dashOffset = circ * (1 - goalPct / 100);

    const isZh = I18N.lang === "zh";
    const hasDue = data.due_reviews > 0;
    const nextLesson = data.next_lesson;
    const ctaHref = hasDue ? "#review" : "#unit/1";
    const heroTitle = hasDue
      ? (isZh ? `今日待复习 ${data.due_reviews} 张卡片` : `Ôn nhanh ${data.due_reviews} thẻ hôm nay`)
      : (isZh ? "第1课 · 简单的爱情" : "Bài 1 · Tình yêu giản đơn (HSK 4)");
    const heroMeta = hasDue
      ? (isZh ? `约3分钟 · 接着学 HSK 4 第1课` : `~3 phút · Tiếp theo: Giáo trình HSK 4 Tập 1`)
      : (isZh ? `10大主题课文 · 含听说读写配套练习` : `10 bài chủ đề theo sách · Kèm luyện tập trực tiếp`);

    main.innerHTML = `
      <div class="page-wrap stack-xl">
        ${isZh ? `<div class="zh-immersion-bar"><span>💡 ${Components.esc(I18N.t("zh_immersion_tip"))}</span></div>` : ""}
        <!-- Greeting Header -->
        <div class="row-between">
          <h1 style="margin:0; font-size:24px; letter-spacing:-0.02em">${greetingVi()}, ${Components.esc(I18N.userName(u.name))}</h1>
          <a href="#curriculum" class="pill pill-sage" style="text-decoration:none">🎯 ${Components.esc(I18N.t("goal_badge"))} · ${hskOv.stats.hsk4_v2} ${Components.esc(I18N.t("words_count"))}</a>
        </div>

        <!-- Bento Row 1: 2-Column Asymmetric Focus + Goal Ring -->
        <section class="bento-hero" aria-label="Tiến độ và bài học hôm nay">
          <div class="bento-card bento-focus">
            <div>
              <span class="bento-kicker">${Components.esc(hasDue ? I18N.t("due_kicker") : I18N.t("next_kicker"))}</span>
              <h2>${Components.esc(heroTitle)}</h2>
              <p>${Components.esc(heroMeta)}</p>
            </div>
            <div class="row">
              <a href="${ctaHref}" class="btn btn-primary btn-lg" id="hero-continue-btn">${Components.esc(I18N.t("btn_continue"))} ${Icons.arrow}</a>
              <a href="#notes" class="btn btn-secondary">📝 ${Components.esc(I18N.t("nav_notes"))} (${hskOv.stats.notes_count || 0})</a>
            </div>
          </div>

          <div class="bento-card bento-goal">
            <div class="stack-sm">
              <span style="font-size:12px; font-weight:700; text-transform:uppercase; letter-spacing:0.05em; color:var(--text-muted)">${Components.esc(I18N.t("daily_goal"))}</span>
              <div style="font-size:26px; font-weight:800; line-height:1.1">${data.today_minutes}<span style="font-size:15px; color:var(--text-muted); font-weight:600"> / ${u.daily_goal_minutes} ${Components.esc(I18N.t("minute_unit"))}</span></div>
              <span class="home-cat-badge" style="width:fit-content">
                <img src="${CatStickers.IMG.companion}" alt="" />
                <span>🔥 ${Components.esc(I18N.t("streak_prefix"))} ${u.streak_days} ${Components.esc(I18N.t("streak_days"))}</span>
              </span>
            </div>
            <div class="ring-wrap" aria-label="${goalPct}%">
              <svg width="82" height="82" viewBox="0 0 82 82">
                <circle cx="41" cy="41" r="${r}" stroke="#ECE8E0" stroke-width="7" fill="none"/>
                <circle cx="41" cy="41" r="${r}" stroke="#1E7A4F" stroke-width="7" fill="none"
                        stroke-linecap="round" stroke-dasharray="${circ}" stroke-dashoffset="${dashOffset}"/>
              </svg>
              <div class="ring-label">${goalPct}%</div>
            </div>
          </div>
        </section>

        <!-- Bento Row 2: 4-Skill HSK 4 Quick Hub -->
        <div class="stack-sm">
          <div class="row-between">
            <strong style="font-size:15px">${Components.esc(I18N.t("sec_skills"))}</strong>
            <a href="#curriculum" style="font-size:13.5px; font-weight:600; color:var(--primary); text-decoration:none">${Components.esc(I18N.t("tab_chapters"))} →</a>
          </div>
          ${HSK4Views.renderFourSkillStrip(hskOv.skills)}
        </div>

        <!-- Bento Row 3: Textbook Chapters & Foundation Path -->
        <div class="stack-lg">
          <div class="subtabs" role="tablist">
            <button class="subtab ${State.learnTab === "path" ? "active" : ""}" data-learn-tab="path">${Components.esc(I18N.t("tab_chapters"))}</button>
            <button class="subtab ${State.learnTab === "foundation" ? "active" : ""}" data-learn-tab="foundation">${Components.esc(I18N.t("tab_path"))}</button>
            <button class="subtab ${State.learnTab === "particles" ? "active" : ""}" data-learn-tab="particles">${Components.esc(I18N.t("tab_particles"))}</button>
            <button class="subtab ${State.learnTab === "placement" ? "active" : ""}" data-learn-tab="placement">${Components.esc(I18N.t("tab_placement"))}</button>
          </div>
          <section id="learn-tab-body"></section>
        </div>
      </div>
    `;

    document.querySelectorAll("[data-learn-tab]").forEach((btn) => {
      btn.addEventListener("click", () => {
        State.learnTab = btn.dataset.learnTab;
        renderLearnHome();
      });
    });

    if (State.learnTab === "particles") await renderParticlesTab();
    else if (State.learnTab === "placement") await renderPlacementTab();
    else if (State.learnTab === "foundation") renderCoursePathTab(data.levels);
    else {
      // Show top 6 chapters directly on Home with a clean "Xem đủ 10 bài" button
      const box = document.getElementById("learn-tab-body");
      box.innerHTML = `<div id="home-chapters"></div>`;
      const prevBody = document.getElementById("curriculum-body");
      const target = document.getElementById("home-chapters");
      target.id = "curriculum-body";
      HSK4Views.renderChaptersGrid(hskOv.units);
      target.id = "home-chapters";
    }
  } catch (e) {
    main.innerHTML = `<div class="card"><p style="color:var(--danger)">${Components.esc(e.message)}</p></div>`;
  }
}

function renderCoursePathTab(levels) {
  const container = document.getElementById("learn-tab-body");
  const activeLv = levels.find((l) => l.code === State.selectedLevelCode) || levels[0];

  const levelPills = levels
    .map(
      (lv) => `
      <button type="button" class="level-pill ${lv.code === activeLv.code ? "active" : ""}" data-lv-code="${lv.code}">
        Cấp ${lv.code} · ${Components.esc(lv.hsk_equiv)}
      </button>
    `
    )
    .join("");

  const allLessons = (activeLv.topics || []).flatMap((tp) => tp.lessons || []);

  const gridHtml = allLessons.length
    ? `<div class="lesson-grid">
        ${allLessons
          .map((ls) => {
            const status = ls.passed
              ? `<span class="pill pill-sage">✓ ${ls.progress?.score || 100}%</span>`
              : ls.unlocked
                ? `<span class="pill">${ls.estimated_minutes} phút</span>`
                : `<span class="pill" title="Chưa mở khóa">${Icons.lock}</span>`;

            if (ls.unlocked) {
              return `
                <a href="#lesson/${ls.id}" class="lesson-tile unlocked ${ls.passed ? "passed" : ""}">
                  <div class="row-between">
                    <div class="tile-icon">${Illustrations.get(ls.scene_illustration)}</div>
                    ${status}
                  </div>
                  <h3>${Components.esc(ls.title)}</h3>
                  <div class="tile-meta">
                    <span>${Components.esc(ls.code)} · Trợ từ <strong style="font-family:var(--font-zh); font-size:15px">${Components.esc(ls.focus_particle_hanzi || "—")}</strong></span>
                    <span style="color:var(--primary); font-weight:700">→</span>
                  </div>
                </a>
              `;
            }
            return `
              <div class="lesson-tile locked">
                <div class="row-between">
                  <div class="tile-icon">${Illustrations.get(ls.scene_illustration)}</div>
                  ${status}
                </div>
                <h3>${Components.esc(ls.title)}</h3>
                <div class="tile-meta">
                  <span>${Components.esc(ls.code)}</span>
                  <button type="button" class="btn btn-soft btn-sm" data-skip-lesson="${ls.id}" style="min-height:30px; padding:4px 10px; font-size:12px">Học vượt</button>
                </div>
              </div>
            `;
          })
          .join("")}
      </div>`
    : `<div class="card center" style="padding:36px; color:var(--text-muted)">
         Nội dung Cấp ${activeLv.code} đang được bổ sung — bạn có thể xem trước trợ từ 把, 被, 就, 才 ở tab <strong>15 Trợ từ</strong>.
       </div>`;

  container.innerHTML = `
    <div class="stack-md">
      <div class="level-pills">${levelPills}</div>
      ${gridHtml}
    </div>
  `;

  container.querySelectorAll("[data-lv-code]").forEach((btn) => {
    btn.addEventListener("click", () => {
      State.selectedLevelCode = Number(btn.dataset.lvCode);
      renderCoursePathTab(levels);
    });
  });

  container.querySelectorAll("[data-skip-lesson]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      await API.skipLesson(Number(btn.dataset.skipLesson));
      toast("Đã mở khóa bài học!");
      renderLearnHome();
    });
  });
}

async function renderParticlesTab() {
  return renderParticlesTabIn(document.getElementById("learn-tab-body"));
}

async function renderParticlesTabIn(container) {
  if (!State.particles) {
    container.innerHTML = `<div class="loading-state"><div class="spinner"></div></div>`;
    const res = await API.particles();
    State.particles = res.particles || [];
  }
  const active = State.particles.find((p) => p.hanzi === State.selectedParticle) || State.particles[0];
  const pills = State.particles
    .map(
      (p) => `
      <button type="button" class="p-pill ${p.hanzi === active.hanzi ? "active" : ""}" data-select-particle="${Components.esc(p.hanzi)}">
        <span class="p-zh tone-${p.tone_number || 5}">${Components.esc(p.hanzi)}</span>
        <span class="p-py">${Components.esc(p.pinyin)}</span>
      </button>
    `
    )
    .join("");

  container.innerHTML = `
    <div class="stack-md">
      <div class="particle-bar">${pills}</div>
      ${Components.renderParticleDetail(active)}
    </div>
  `;

  container.querySelectorAll("[data-select-particle]").forEach((btn) => {
    btn.addEventListener("click", () => {
      State.selectedParticle = btn.dataset.selectParticle;
      renderParticlesTabIn(container);
    });
  });
}

async function renderPlacementTab() {
  const container = document.getElementById("learn-tab-body");
  const res = await API.placement();
  const questions = res.questions || [];
  const answers = {};
  let qIdx = 0;
  let result = null;

  const draw = () => {
    if (result) {
      container.innerHTML = `
        <div class="card focus-wrap center stack-md">
          <div style="font-size:40px">🧭</div>
          <h2 style="margin:0">Gợi ý: Cấp ${result.recommended_level}</h2>
          <p style="margin:0; color:var(--text-muted)">Đúng ${result.correct}/${result.total} câu · ${Components.esc(result.summary)}</p>
          <button type="button" class="btn btn-primary" id="btn-go-rec">Vào lộ trình Cấp ${result.recommended_level} →</button>
        </div>
      `;
      document.getElementById("btn-go-rec")?.addEventListener("click", () => {
        State.selectedLevelCode = result.recommended_level;
        State.learnTab = "path";
        renderLearnHome();
      });
      return;
    }

    const q = questions[qIdx];
    container.innerHTML = `
      <div class="card focus-wrap stack-md">
        <div class="row-between">
          <span class="pill">Câu ${qIdx + 1} / ${questions.length}</span>
          <button type="button" class="btn btn-soft btn-sm" id="btn-im-beginner">Tôi mới bắt đầu →</button>
        </div>
        <h3 style="margin:0">${Components.esc(q.prompt)}</h3>
        ${q.audio_zh ? `<div><button type="button" class="btn btn-primary btn-sm" data-speak-text="${Components.esc(q.audio_zh)}">🔊 Nghe âm</button></div>` : ""}
        ${q.display_zh ? `<div class="zh-sentence" style="text-align:center; padding:8px 0">${Components.esc(q.display_zh)}</div>` : ""}
        <div class="stack-sm">
          ${q.options
            .map(
              (opt, oIdx) => `
              <button type="button" class="btn ${answers[q.id] === oIdx ? "btn-primary" : "btn-secondary"}" style="justify-content:flex-start" data-place-o="${oIdx}">
                ${oIdx + 1}. ${Components.esc(opt)}
              </button>
            `
            )
            .join("")}
        </div>
      </div>
    `;

    document.getElementById("btn-im-beginner")?.addEventListener("click", async () => {
      await API.updateSettings({ recommended_level: 0 });
      State.selectedLevelCode = 0;
      State.learnTab = "path";
      renderLearnHome();
    });

    container.querySelectorAll("[data-place-o]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        answers[q.id] = Number(btn.dataset.placeO);
        if (qIdx < questions.length - 1) {
          qIdx++;
          draw();
        } else {
          result = await API.submitPlacement(answers);
          draw();
        }
      });
    });
  };
  draw();
}

/* ============================================================
   2. 6-STEP LESSON RUNNER (True Distraction-Free Focus Mode)
   ============================================================ */
async function openLesson(lessonId) {
  const main = document.getElementById("main-content");
  main.innerHTML = `<div class="loading-state"><div class="spinner"></div></div>`;
  try {
    const data = await API.lesson(lessonId);
    State.lessonData = data;
    State.lessonStep = 1;
    State.wordIdx = 0;
    State.sentIdx = 0;
    State.exIdx = 0;
    State.exStreak = 0;
    State.exCorrectCount = 0;
    State.exTotalAnswered = 0;
    State.reflexTimes = [];
    State.fgChunkIdx = 0;
    State.speakIdx = 0;
    State.speakScores = [];
    State.lastSpeechResult = null;
    applyUserPrefs(data.user);
    renderLessonStep();
  } catch (e) {
    main.innerHTML = `<div class="card"><p style="color:var(--danger)">${Components.esc(e.message)}</p><a href="#learn" class="btn btn-secondary">← Về trang Học</a></div>`;
  }
}

function renderLessonStep() {
  clearTimers();
  const main = document.getElementById("main-content");
  const stepNames = ["", "Khởi động", "Từ mới", "Khung câu", "Trợ từ", "Phản xạ", "Luyện nói"];

  const segsHtml = [1, 2, 3, 4, 5, 6]
    .map(
      (n) =>
        `<button type="button" class="seg ${State.lessonStep === n ? "active" : State.lessonStep > n ? "done" : ""}" data-jump-step="${n}" title="Bước ${n}: ${stepNames[n]}"></button>`
    )
    .join("");

  main.innerHTML = `
    <div class="focus-wrap">
      <div class="focus-header">
        <a href="#learn" class="btn btn-soft btn-icon" title="Thoát bài học">✕</a>
        <div class="progress-segments" role="navigation" aria-label="Tiến trình 6 bước">${segsHtml}</div>
        <span class="step-caption">${State.lessonStep <= 6 ? `${State.lessonStep}/6 · ${stepNames[State.lessonStep]}` : "Xong"}</span>
      </div>
      <div id="lesson-stage"></div>
    </div>
  `;

  document.querySelectorAll("[data-jump-step]").forEach((btn) => {
    btn.addEventListener("click", () => {
      State.lessonStep = Number(btn.dataset.jumpStep);
      renderLessonStep();
    });
  });

  if (State.lessonStep === 1) renderStep1Warmup();
  else if (State.lessonStep === 2) renderStep2Words();
  else if (State.lessonStep === 3) renderStep3SentenceFrame();
  else if (State.lessonStep === 4) renderStep4Particle();
  else if (State.lessonStep === 5) renderStep5Reflex();
  else if (State.lessonStep === 6) renderStep6Speaking();
  else renderStep7Summary();
}

/* --- Step 1: Khởi động (Visual + Audio only) --- */
function renderStep1Warmup() {
  const stage = document.getElementById("lesson-stage");
  const { lesson, sentences } = State.lessonData;
  let showPeek = false;

  const draw = () => {
    stage.innerHTML = `
      <div class="card center stack-lg">
        <div class="flashcard-art" style="width:136px; height:136px">
          ${Illustrations.get(lesson.scene_illustration)}
        </div>

        <div class="stack-sm">
          <h2 style="margin:0; font-size:21px">Nghe hội thoại mẫu</h2>
          <p style="margin:0; font-size:14.5px; color:var(--text-muted)">${Components.esc(lesson.scene_description)}</p>
        </div>

        <button type="button" class="btn-play-circle" id="btn-play-dialogue" title="Nghe (Space)" aria-label="Nghe hội thoại mẫu">${Icons.speaker}</button>

        <div class="row center">
          ${Components.renderSpeedControls(AudioEngine.rate)}
          <button type="button" class="btn btn-sm btn-soft" id="btn-peek-dialogue">${showPeek ? "Ẩn chữ" : "Xem chữ"}</button>
        </div>

        ${
          showPeek
            ? `<div class="card-soft stack-sm" style="text-align:left; width:100%">
                ${sentences
                  .map((s) => `<div><strong>${Components.esc(s.speaker)}:</strong> <span style="font-family:var(--font-zh); font-size:20px">${Components.esc(s.hanzi)}</span> · <span style="color:var(--text-muted); font-size:13.5px">${Components.esc(s.natural_vi)}</span></div>`)
                  .join("")}
               </div>`
            : ""
        }

        <div style="width:100%; display:flex; justify-content:flex-end; padding-top:4px">
          <button type="button" class="btn btn-primary" id="btn-step-next">Tiếp tục →</button>
        </div>
      </div>
    `;

    document.getElementById("btn-play-dialogue")?.addEventListener("click", () => {
      AudioEngine.speak(sentences.map((s) => s.hanzi).join(" "), AudioEngine.rate);
    });
    document.getElementById("btn-peek-dialogue")?.addEventListener("click", () => {
      showPeek = !showPeek;
      draw();
    });
    stage.querySelectorAll("[data-speed]").forEach((b) => {
      b.addEventListener("click", () => { AudioEngine.rate = Number(b.dataset.speed); draw(); });
    });
    document.getElementById("btn-step-next")?.addEventListener("click", () => {
      State.lessonStep = 2; State.wordIdx = 0; renderLessonStep();
    });
  };
  draw();
}

/* --- Step 2: Từ mới (Clean Visual Flashcard) --- */
function renderStep2Words() {
  const stage = document.getElementById("lesson-stage");
  const words = State.lessonData.words || [];
  if (!words.length) { State.lessonStep = 3; return renderLessonStep(); }
  const w = words[State.wordIdx] || words[0];

  const distractors = words.filter((x) => x.id !== w.id).slice(0, 2);
  const checkOpts = [w, ...distractors].sort((a, b) => a.hanzi.localeCompare(b.hanzi));
  const firstMn = (w.mnemonics || [])[0];

  stage.innerHTML = `
    <div class="card center stack-md">
      <div class="row-between" style="width:100%">
        <span class="pill">Từ ${State.wordIdx + 1} / ${words.length}</span>
        <div class="row">
          <span class="pill">${Components.esc(w.han_viet)}</span>
          ${w.han_viet_guessable ? `<span class="pill pill-sage">Đoán được ✨</span>` : ""}
        </div>
      </div>

      <div class="flashcard-art">${Illustrations.get(w.illustration_key)}</div>

      <div class="stack-sm center">
        <div class="row center">
          <div class="zh-hero">${Components.esc(w.hanzi)}</div>
          <button type="button" class="btn btn-soft btn-icon" id="btn-word-audio" title="Nghe (Space)" aria-label="Nghe phát âm">${Icons.speaker}</button>
        </div>
        <div class="py-text">${Components.renderTonePinyin(w.pinyin, w.tone_numbers)}</div>
        <div style="font-size:21px; font-weight:800; margin-top:2px">${Components.esc(w.meaning_vi)}</div>
      </div>

      ${firstMn ? `<div class="mnemonic-chip">💡 ${Components.esc(firstMn.content)}</div>` : ""}

      <div class="row center" style="padding-top:4px">
        ${checkOpts
          .map((opt) => `<button type="button" class="btn btn-secondary btn-sm" data-word-opt="${opt.id}">${Components.esc(opt.meaning_vi)}</button>`)
          .join("")}
      </div>
      <div id="word-check-fb" style="width:100%"></div>

      ${
        (w.examples || []).length
          ? `<details class="clean-details" style="width:100%">
               <summary>▸ Xem câu ví dụ</summary>
               <div class="stack-sm" style="margin-top:10px">
                 ${w.examples
                   .map(
                     (ex) => `
                     <div class="row-between">
                       <div>
                         <span style="font-family:var(--font-zh); font-size:19px">${Components.esc(ex.zh)}</span>
                         <span style="font-size:13.5px; color:var(--text-muted); margin-left:6px">${Components.esc(ex.vi)}</span>
                       </div>
                       <button type="button" class="btn btn-sm btn-soft" data-speak-text="${Components.esc(ex.zh)}">🔊</button>
                     </div>`
                   )
                   .join("")}
               </div>
             </details>`
          : ""
      }

      <div class="row-between" style="width:100%; padding-top:4px">
        <button type="button" class="btn btn-soft" id="btn-word-prev" ${State.wordIdx === 0 ? "disabled" : ""}>← Trước</button>
        <button type="button" class="btn btn-primary" id="btn-word-next">
          ${State.wordIdx < words.length - 1 ? "Từ tiếp →" : "Sang Khung câu →"}
        </button>
      </div>
    </div>
  `;

  AudioEngine.speak(w.hanzi);
  document.getElementById("btn-word-audio")?.addEventListener("click", () => AudioEngine.speak(w.hanzi));

  stage.querySelectorAll("[data-word-opt]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const fb = document.getElementById("word-check-fb");
      if (Number(btn.dataset.wordOpt) === w.id) {
        AudioEngine.chime("ok");
        btn.classList.remove("btn-secondary");
        btn.classList.add("btn-sage");
        fb.innerHTML = `<div class="feedback-banner ok">✓ Chuẩn xác!</div>`;
      } else {
        AudioEngine.chime("retry");
        fb.innerHTML = `<div class="feedback-banner retry">Thử lại nhé!</div>`;
      }
    });
  });

  document.getElementById("btn-word-prev")?.addEventListener("click", () => {
    if (State.wordIdx > 0) { State.wordIdx--; renderStep2Words(); }
  });
  document.getElementById("btn-word-next")?.addEventListener("click", () => {
    if (State.wordIdx < words.length - 1) { State.wordIdx++; renderStep2Words(); }
    else { State.lessonStep = 3; State.sentIdx = 0; renderLessonStep(); }
  });
}

/* --- Step 3: Khung câu (ONE sentence at a time — crisp & calm!) --- */
function renderStep3SentenceFrame() {
  const stage = document.getElementById("lesson-stage");
  const { lesson, sentences, words } = State.lessonData;
  const sent = sentences[State.sentIdx] || sentences[0];
  let customChunks = sentences[0] ? JSON.parse(JSON.stringify(sentences[0].chunks)) : [];

  const draw = () => {
    const curSent = sentences[State.sentIdx] || sentences[0];
    const swapWords = words.slice(0, 4);

    stage.innerHTML = `
      <div class="card stack-lg">
        <div class="row-between">
          <div class="row">
            <span class="pill pill-primary">Câu ${State.sentIdx + 1} / ${sentences.length}</span>
            ${curSent.speaker ? `<span class="pill">${Components.esc(curSent.speaker)}</span>` : ""}
          </div>
          ${Components.renderTierBar(State.tiers)}
        </div>

        <div class="card-soft" style="text-align:center; font-size:14px; font-weight:700; color:var(--primary)">
          ${Components.esc(lesson.pattern_formula || lesson.pattern_title)}
        </div>

        ${Components.renderSentenceCard(curSent, State.sentIdx, State.tiers)}

        <div class="row-between">
          <button type="button" class="btn btn-soft btn-sm" id="btn-sent-prev" ${State.sentIdx === 0 ? "disabled" : ""}>‹ Câu trước</button>
          <div class="row">${Components.renderSpeedControls(AudioEngine.rate)}</div>
          <button type="button" class="btn btn-soft btn-sm" id="btn-sent-next" ${State.sentIdx >= sentences.length - 1 ? "disabled" : ""}>Câu sau ›</button>
        </div>

        <details class="clean-details">
          <summary>▸ Chú thích màu & Thử thay từ vào khung</summary>
          <div class="stack-md" style="margin-top:12px">
            ${Components.renderRoleLegend()}
            <div class="chunks-flow">
              ${customChunks
                .map(
                  (c) => `
                  <div class="chunk-box role-${ROLE_META[c.role] ? c.role : "O"}">
                    <span class="chunk-role-tag">${ROLE_META[c.role]?.short || "Cụm"}</span>
                    <span class="chunk-zh" style="font-size:24px">${Components.esc(c.text)}</span>
                    <span class="chunk-gloss">${Components.esc(c.gloss_xuoi)}</span>
                  </div>`
                )
                .join("")}
            </div>
            <div class="row center">
              ${swapWords.map((w, i) => `<button type="button" class="btn btn-sm btn-secondary" data-swap-word="${i}">${Components.esc(w.hanzi)} · ${Components.esc(w.meaning_vi)}</button>`).join("")}
              <button type="button" class="btn btn-sm btn-primary" id="btn-speak-built">🔊 Nghe</button>
            </div>
          </div>
        </details>

        <div class="row-between">
          <button type="button" class="btn btn-soft" id="btn-s3-prev">← Từ mới</button>
          <button type="button" class="btn btn-primary" id="btn-s3-next">Sang Trợ từ →</button>
        </div>
      </div>
    `;

    stage.querySelectorAll("[data-tier-toggle]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const k = btn.dataset.tierToggle;
        State.tiers[k] = !State.tiers[k];
        Components.saveTierPrefs(State.tiers);
        draw();
      });
    });

    stage.querySelectorAll("[data-speed]").forEach((btn) => {
      btn.addEventListener("click", () => { AudioEngine.rate = Number(btn.dataset.speed); draw(); });
    });

    stage.querySelectorAll("[data-play-chunks]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const card = stage.querySelector(`[data-sentence-card="${State.sentIdx}"]`);
        AudioEngine.speakChunks(curSent.chunks, AudioEngine.rate, (activeIdx) => {
          card.querySelectorAll(".chunk-box").forEach((box, idx) => box.classList.toggle("speaking", idx === activeIdx));
        });
      });
    });

    stage.querySelectorAll("[data-lookup-zh]").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        Components.openDictPopover(btn.dataset.lookupZh, btn);
      });
    });

    stage.querySelectorAll("[data-swap-word]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const w = swapWords[Number(btn.dataset.swapWord)];
        const tIdx = customChunks.length - 1;
        customChunks[tIdx] = { ...customChunks[tIdx], text: w.hanzi, pinyin: w.pinyin, gloss_xuoi: w.meaning_vi };
        AudioEngine.speak(customChunks.map((c) => c.text).join(""));
        draw();
      });
    });

    document.getElementById("btn-speak-built")?.addEventListener("click", () => AudioEngine.speak(customChunks.map((c) => c.text).join(""), AudioEngine.rate));
    document.getElementById("btn-sent-prev")?.addEventListener("click", () => { if (State.sentIdx > 0) { State.sentIdx--; draw(); } });
    document.getElementById("btn-sent-next")?.addEventListener("click", () => { if (State.sentIdx < sentences.length - 1) { State.sentIdx++; draw(); } });
    document.getElementById("btn-s3-prev")?.addEventListener("click", () => { State.lessonStep = 2; renderLessonStep(); });
    document.getElementById("btn-s3-next")?.addEventListener("click", () => { State.lessonStep = 4; renderLessonStep(); });
  };
  draw();
}

/* --- Step 4: Trợ từ --- */
function renderStep4Particle() {
  const stage = document.getElementById("lesson-stage");
  stage.innerHTML = `
    <div class="stack-md">
      ${Components.renderParticleDetail(State.lessonData.particle)}
      <div class="row-between">
        <button type="button" class="btn btn-soft" id="btn-s4-prev">← Khung câu</button>
        <button type="button" class="btn btn-primary" id="btn-s4-next">Sang Phản xạ →</button>
      </div>
    </div>
  `;
  document.getElementById("btn-s4-prev")?.addEventListener("click", () => { State.lessonStep = 3; renderLessonStep(); });
  document.getElementById("btn-s4-next")?.addEventListener("click", () => { State.lessonStep = 5; State.exIdx = 0; renderLessonStep(); });
}

/* --- Step 5: Phản xạ --- */
function renderStep5Reflex() {
  clearTimers();
  const stage = document.getElementById("lesson-stage");
  const exercises = State.lessonData.exercises || [];
  if (State.exIdx >= exercises.length) {
    State.lessonStep = 6;
    return renderLessonStep();
  }
  const ex = exercises[State.exIdx];
  if (ex.kind === "listen_pic") renderExListenPic(stage, ex, exercises.length);
  else if (ex.kind === "forward_gloss") renderExForwardGloss(stage, ex, exercises.length);
  else if (ex.kind === "order_chunks") renderExOrderChunks(stage, ex, exercises.length);
  else { State.exIdx++; renderStep5Reflex(); }
}

function renderExListenPic(stage, ex, total) {
  const d = ex.data;
  const baseLimit = Math.max(3.5, (d.time_limit_sec || 5) - Math.min(1.5, State.exStreak * 0.5));
  const limitMs = baseLimit * 1000;
  let answered = false;

  stage.innerHTML = `
    <div class="card stack-md">
      <div class="row-between">
        <span class="pill">Nghe chọn hình · ${State.exIdx + 1}/${total}</span>
        <span class="pill" id="timer-label">⏱ ${baseLimit.toFixed(1)}s</span>
      </div>
      <div class="timer-track"><div class="timer-fill" id="timer-fill" style="width:100%"></div></div>

      <div class="row center" style="padding:4px 0">
        <button type="button" class="btn-play-circle" id="btn-replay-prompt" title="Nghe lại (Space)" aria-label="Nghe lại">${Icons.speaker}</button>
      </div>

      <div class="pic-options">
        ${d.options
          .map(
            (opt, idx) => `
            <button type="button" class="pic-option" data-pic-opt="${idx}">
              <span class="key-hint">${idx + 1}</span>
              <div style="width:76px; height:76px">${Illustrations.get(opt.illustration_key)}</div>
              <strong style="font-size:14.5px">${Components.esc(opt.label)}</strong>
            </button>`
          )
          .join("")}
      </div>
      <div id="ex-feedback"></div>
    </div>
  `;

  AudioEngine.speak(d.prompt_zh, AudioEngine.rate);
  State.exStartTime = performance.now();

  State.exTimerId = setInterval(() => {
    if (answered) return;
    const remain = Math.max(0, limitMs - (performance.now() - State.exStartTime));
    const pct = (remain / limitMs) * 100;
    const fill = document.getElementById("timer-fill");
    const lbl = document.getElementById("timer-label");
    if (fill) { fill.style.width = `${pct}%`; fill.classList.toggle("urgent", pct < 35); }
    if (lbl) lbl.textContent = remain > 0 ? `⏱ ${(remain / 1000).toFixed(1)}s` : "Chọn thoải mái nhé";
    if (remain <= 0) clearInterval(State.exTimerId);
  }, 60);

  document.getElementById("btn-replay-prompt")?.addEventListener("click", () => AudioEngine.speak(d.prompt_zh, AudioEngine.rate));

  stage.querySelectorAll("[data-pic-opt]").forEach((b) => {
    b.addEventListener("click", () => {
      if (answered) return;
      const idx = Number(b.dataset.picOpt);
      const respMs = Math.round(performance.now() - State.exStartTime);
      const fb = document.getElementById("ex-feedback");
      if (idx === d.correct_idx) {
        answered = true;
        clearInterval(State.exTimerId);
        AudioEngine.chime("ok");
        b.classList.add("correct");
        State.exStreak++;
        State.exCorrectCount++;
        State.exTotalAnswered++;
        State.reflexTimes.push(respMs);
        API.logReflex({ lesson_id: State.lessonData.lesson.id, exercise_kind: "listen_pic", response_ms: respMs, is_correct: true }).catch(() => {});
        fb.innerHTML = `
          <div class="feedback-banner ok row-between">
            <span>✓ ${Components.esc(d.prompt_zh)} (${(respMs / 1000).toFixed(1)}s)</span>
            <button type="button" class="btn btn-sage btn-sm" id="btn-ex-next">Tiếp →</button>
          </div>
        `;
        document.getElementById("btn-ex-next")?.addEventListener("click", () => { State.exIdx++; renderStep5Reflex(); });
      } else {
        AudioEngine.chime("retry");
        State.exStreak = 0;
        b.classList.add("wrong", "shake");
        API.logReflex({ lesson_id: State.lessonData.lesson.id, exercise_kind: "listen_pic", response_ms: respMs, is_correct: false }).catch(() => {});
        fb.innerHTML = `<div class="feedback-banner retry">Chưa phải — nghe lại rồi chọn nhé!</div>`;
        AudioEngine.speak(d.prompt_zh, 0.85);
      }
    });
  });
}

function renderExForwardGloss(stage, ex, total) {
  const d = ex.data;
  const steps = d.steps || [];
  State.fgChunkIdx = 0;

  const draw = () => {
    const done = State.fgChunkIdx >= steps.length;
    const revealedHtml = steps
      .slice(0, Math.min(steps.length, State.fgChunkIdx + 1))
      .map((st, idx) => `
        <div class="chunk-box role-${st.role} ${idx === State.fgChunkIdx && !done ? "speaking" : ""}">
          <span class="chunk-role-tag">${ROLE_META[st.role]?.short || "Cụm"}</span>
          <span class="chunk-py">${Components.renderTonePinyin(st.py)}</span>
          <span class="chunk-zh">${Components.esc(st.zh)}</span>
          <span class="chunk-gloss">${idx < State.fgChunkIdx ? Components.esc(st.options[st.correct_idx]) : "?"}</span>
        </div>
      `)
      .join("");

    const cur = steps[State.fgChunkIdx];
    stage.innerHTML = `
      <div class="card stack-md center">
        <div class="row-between" style="width:100%">
          <span class="pill">Hiểu xuôi · ${State.exIdx + 1}/${total}</span>
          ${!done ? `<button type="button" class="btn btn-sm btn-soft" data-speak-text="${Components.esc(cur.zh)}">🔊 Nghe</button>` : ""}
        </div>

        <div class="chunks-flow">${revealedHtml}</div>

        ${
          !done
            ? `<div class="row center">
                 ${cur.options.map((opt, idx) => `<button type="button" class="btn btn-secondary" data-fg-opt="${idx}">${idx + 1}. ${Components.esc(opt)}</button>`).join("")}
               </div>
               <div id="fg-fb" style="width:100%"></div>`
            : `<div class="feedback-banner ok row-between" style="width:100%">
                 <span>✓ "${Components.esc(d.natural_vi)}"</span>
                 <button type="button" class="btn btn-sage btn-sm" id="btn-ex-next">Tiếp →</button>
               </div>`
        }
      </div>
    `;

    if (!done) {
      AudioEngine.speak(cur.zh, AudioEngine.rate);
      stage.querySelectorAll("[data-fg-opt]").forEach((btn) => {
        btn.addEventListener("click", () => {
          if (Number(btn.dataset.fgOpt) === cur.correct_idx) {
            AudioEngine.chime("ok");
            State.fgChunkIdx++;
            if (State.fgChunkIdx >= steps.length) {
              State.exCorrectCount++;
              State.exTotalAnswered++;
              AudioEngine.speak(steps.map((s) => s.zh).join(""), AudioEngine.rate);
            }
            draw();
          } else {
            AudioEngine.chime("retry");
            btn.classList.add("shake");
            document.getElementById("fg-fb").innerHTML = `<div class="feedback-banner retry">Thử chọn lại cho cụm "${Components.esc(cur.zh)}" nhé!</div>`;
          }
        });
      });
    } else {
      document.getElementById("btn-ex-next")?.addEventListener("click", () => { State.exIdx++; renderStep5Reflex(); });
    }
  };
  draw();
}

function renderExOrderChunks(stage, ex, total) {
  const d = ex.data;
  const slots = d.slots || [];
  const bank = slots.map((s, idx) => ({ ...s, origIdx: idx })).sort((a, b) => a.expected_zh.localeCompare(b.expected_zh));
  const placed = new Array(slots.length).fill(null);
  let solved = false;
  let errorSlotIdx = -1;
  let hintMsg = "";

  const draw = () => {
    const usedIds = new Set(placed.filter(Boolean).map((x) => x.origIdx));
    stage.innerHTML = `
      <div class="card stack-md center">
        <div class="row-between" style="width:100%">
          <span class="pill">Xếp khung câu · ${State.exIdx + 1}/${total}</span>
          <button type="button" class="btn btn-soft btn-sm" id="btn-reset-order">Xếp lại</button>
        </div>

        <h2 style="margin:4px 0">"${Components.esc(d.prompt_vi)}"</h2>

        <div class="slots-row">
          ${slots
            .map((sl, idx) => {
              const item = placed[idx];
              return `
                <button type="button" class="order-slot role-${sl.role} ${item ? "filled" : ""} ${errorSlotIdx === idx ? "shake" : ""}" data-clear-slot="${idx}">
                  <span class="chunk-role-tag">${Components.esc(sl.label)}</span>
                  ${item ? `<span class="chunk-zh" style="font-size:24px">${Components.esc(item.expected_zh)}</span>` : `<span style="font-size:12px; color:var(--text-soft)">+</span>`}
                </button>`;
            })
            .join("")}
        </div>

        <div class="row center">
          ${bank
            .map((item) => `<button type="button" class="btn btn-secondary" data-pick-chunk="${item.origIdx}" ${usedIds.has(item.origIdx) ? "disabled" : ""}><span style="font-family:var(--font-zh); font-size:20px">${Components.esc(item.expected_zh)}</span></button>`)
            .join("")}
        </div>

        ${hintMsg ? `<div class="feedback-banner retry" style="width:100%">💡 ${Components.esc(hintMsg)}</div>` : ""}

        ${
          solved
            ? `<div class="feedback-banner ok row-between" style="width:100%">
                 <span>✓ Đúng trật tự tiếng Trung!</span>
                 <button type="button" class="btn btn-sage btn-sm" id="btn-ex-next">Tiếp →</button>
               </div>`
            : `<button type="button" class="btn btn-primary" id="btn-check-order" ${placed.some((x) => !x) ? "disabled" : ""}>Kiểm tra</button>`
        }
      </div>
    `;

    stage.querySelectorAll("[data-pick-chunk]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const item = bank.find((b) => b.origIdx === Number(btn.dataset.pickChunk));
        const emptyIdx = placed.findIndex((x) => x === null);
        if (emptyIdx !== -1 && item) { placed[emptyIdx] = item; errorSlotIdx = -1; AudioEngine.speak(item.expected_zh); draw(); }
      });
    });

    stage.querySelectorAll("[data-clear-slot]").forEach((btn) => {
      btn.addEventListener("click", () => { if (!solved) { placed[Number(btn.dataset.clearSlot)] = null; errorSlotIdx = -1; draw(); } });
    });

    document.getElementById("btn-reset-order")?.addEventListener("click", () => {
      for (let i = 0; i < placed.length; i++) placed[i] = null;
      hintMsg = ""; errorSlotIdx = -1; draw();
    });

    document.getElementById("btn-check-order")?.addEventListener("click", () => {
      const wrongIdx = slots.findIndex((sl, idx) => !placed[idx] || placed[idx].expected_zh !== sl.expected_zh);
      if (wrongIdx === -1) {
        solved = true; hintMsg = "";
        AudioEngine.chime("ok");
        AudioEngine.speak(slots.map((s) => s.expected_zh).join(""));
        State.exCorrectCount++; State.exTotalAnswered++;
        draw();
      } else {
        AudioEngine.chime("retry");
        errorSlotIdx = wrongIdx;
        hintMsg = d.rule_hint;
        draw();
      }
    });

    document.getElementById("btn-ex-next")?.addEventListener("click", () => { State.exIdx++; renderStep5Reflex(); });
  };
  draw();
}

/* --- Step 6: Luyện nói --- */
function renderStep6Speaking() {
  const stage = document.getElementById("lesson-stage");
  const sentences = State.lessonData.sentences || [];
  const sent = sentences[State.speakIdx] || sentences[0];
  if (!sent) { State.lessonStep = 7; return renderLessonStep(); }

  const targetTones = (sent.chunks || []).flatMap((c) => String(c.tone_numbers || "1").split(",").map((n) => Number(n.trim()) || 5));

  const draw = () => {
    const res = State.lastSpeechResult;
    const isShadow = State.speakMode === "shadow";

    stage.innerHTML = `
      <div class="card center stack-md">
        <div class="row-between" style="width:100%">
          <span class="pill">Câu ${State.speakIdx + 1} / ${sentences.length}</span>
          <div class="subtabs">
            <button type="button" class="subtab ${!isShadow ? "active" : ""}" data-speak-mode="read">Đọc theo</button>
            <button type="button" class="subtab ${isShadow ? "active" : ""}" data-speak-mode="shadow">Nói đuổi</button>
          </div>
        </div>

        <div class="stack-sm center" style="padding:6px 0">
          <div class="zh-hero" style="font-size:44px">${Components.esc(sent.hanzi)}</div>
          <div class="py-text">${Components.renderTonePinyin(sent.pinyin)}</div>
          <div style="font-size:14.5px; color:var(--text-muted)">${Components.esc(sent.natural_vi)}</div>
          <div class="row center" style="margin-top:4px">
            <button type="button" class="btn btn-soft btn-sm" id="btn-speak-sample-slow">🔊 0.75x</button>
            <button type="button" class="btn btn-soft btn-sm" id="btn-speak-sample-norm">🔊 1.0x</button>
            ${isShadow ? `<button type="button" class="btn btn-primary btn-sm" id="btn-start-shadow">⚡ Nói đuổi ngay</button>` : ""}
          </div>
        </div>

        <button type="button" class="mic-btn ${SpeechRecorder.isRecording ? "recording" : ""}" id="btn-mic-toggle" title="Ghi âm (Space)" aria-label="Ghi âm giọng nói">
          ${SpeechRecorder.isRecording ? Icons.stop : Icons.mic}
        </button>
        <div class="vu-track"><div class="vu-fill" id="vu-fill"></div></div>
        <canvas id="pitch-canvas" class="pitch-canvas" width="540" height="120"></canvas>

        ${
          res
            ? `<div class="card-soft stack-sm" style="width:100%; text-align:left">
                 <div class="row-between">
                   <strong style="font-size:22px; color:${res.total_score >= 75 ? "var(--sage)" : "var(--primary)"}">${res.total_score}/100</strong>
                   <div class="row">
                     <button type="button" class="btn btn-sm btn-secondary" id="btn-play-mine">▶ Giọng bạn</button>
                     <button type="button" class="btn btn-sm btn-soft" data-speak-text="${Components.esc(sent.hanzi)}">🔊 Chuẩn</button>
                   </div>
                 </div>
                 <div class="row">
                   ${(res.char_scores || []).map((c) => `<button type="button" class="char-score-chip ${c.status}" data-speak-text="${Components.esc(c.char)}"><span style="font-family:var(--font-zh); font-size:22px">${Components.esc(c.char)}</span><span style="font-size:11px">${c.score}</span></button>`).join("")}
                 </div>
                 <div style="font-size:14px">💬 ${Components.esc(res.advice_vi)}</div>
               </div>`
            : `<span style="font-size:12.5px; color:var(--text-soft)">🔒 Không lưu bản ghi âm mặc định</span>`
        }

        <div class="row-between" style="width:100%">
          <button type="button" class="btn btn-soft btn-sm" id="btn-skip-speaking">Bỏ qua</button>
          <button type="button" class="btn btn-primary" id="btn-speak-next">
            ${State.speakIdx < sentences.length - 1 ? "Câu tiếp →" : "Hoàn thành 🎉"}
          </button>
        </div>
      </div>
    `;

    Components.drawPitchComparison(document.getElementById("pitch-canvas"), SpeechRecorder.pitchPoints, targetTones);

    stage.querySelectorAll("[data-speak-mode]").forEach((b) => {
      b.addEventListener("click", () => { State.speakMode = b.dataset.speakMode; draw(); });
    });
    document.getElementById("btn-speak-sample-slow")?.addEventListener("click", () => AudioEngine.speak(sent.hanzi, 0.75));
    document.getElementById("btn-speak-sample-norm")?.addEventListener("click", () => AudioEngine.speak(sent.hanzi, 1.0));
    document.getElementById("btn-play-mine")?.addEventListener("click", () => {
      if (!SpeechRecorder.playUserAudio()) toast("Chưa có bản ghi tạm.");
    });

    const handleRecordDone = async (rec) => {
      try {
        const scored = await API.scoreSpeech({
          sentence_id: sent.id,
          target_hanzi: sent.hanzi,
          target_pinyin: sent.pinyin,
          recognized_text: rec.recognizedText,
          pitch_score: rec.pitchScore,
        });
        State.lastSpeechResult = scored;
        State.speakScores.push(scored.total_score);
        draw();
      } catch (_) { draw(); }
    };

    const toggleRecord = async () => {
      if (SpeechRecorder.isRecording) { SpeechRecorder.stop(handleRecordDone); return; }
      try {
        await SpeechRecorder.start({
          onVolume: (pct) => { const el = document.getElementById("vu-fill"); if (el) el.style.width = `${pct}%`; },
          onPitchUpdate: (pts) => Components.drawPitchComparison(document.getElementById("pitch-canvas"), pts, targetTones),
          onStop: handleRecordDone,
        });
        State.micReady = true;
        API.updateSettings({ voice_consent: true }).catch(() => {});
        draw();
      } catch (_) { toast("Chưa cấp quyền micro — bạn có thể bấm Bỏ qua."); }
    };

    document.getElementById("btn-mic-toggle")?.addEventListener("click", toggleRecord);
    document.getElementById("btn-start-shadow")?.addEventListener("click", () => {
      AudioEngine.speak(sent.hanzi, 0.75);
      setTimeout(() => { if (!SpeechRecorder.isRecording) toggleRecord(); }, 450);
    });
    document.getElementById("btn-skip-speaking")?.addEventListener("click", () => { State.lessonStep = 7; renderLessonStep(); });
    document.getElementById("btn-speak-next")?.addEventListener("click", () => {
      State.lastSpeechResult = null;
      SpeechRecorder.pitchPoints = [];
      if (State.speakIdx < sentences.length - 1) { State.speakIdx++; renderStep6Speaking(); }
      else { State.lessonStep = 7; renderLessonStep(); }
    });
  };
  draw();
}

/* --- Step 7: Tổng kết --- */
async function renderStep7Summary() {
  const stage = document.getElementById("lesson-stage");
  const { lesson } = State.lessonData;
  const exPct = State.exTotalAnswered ? Math.round((State.exCorrectCount / State.exTotalAnswered) * 100) : 90;
  const spPct = State.speakScores.length ? Math.round(State.speakScores.reduce((a, b) => a + b, 0) / State.speakScores.length) : exPct;
  const finalScore = Math.max(75, Math.round(exPct * 0.65 + spPct * 0.35));
  const avgReflex = State.reflexTimes.length ? Math.round(State.reflexTimes.reduce((a, b) => a + b, 0) / State.reflexTimes.length) : 0;

  const res = await API.completeLesson(lesson.id, { score: finalScore, avg_reflex_ms: avgReflex });
  AudioEngine.chime("ok");
  CatStickers.pop(res.score);

  stage.innerHTML = `
    <div class="card center stack-lg">
      ${CatStickers.renderInlineBadge(res.score)}
      <h2 style="margin:0">${I18N.isZh() ? `完成 ${Components.esc(lesson.code)}！` : `Hoàn thành ${Components.esc(lesson.code)}!`}</h2>
      <div class="kpi-grid" style="grid-template-columns:repeat(3,1fr); width:100%">
        <div class="kpi-card"><div class="kpi-label">${I18N.isZh() ? "得分" : "Điểm"}</div><div class="kpi-value" style="color:var(--sage)">${res.score}%</div></div>
        <div class="kpi-card"><div class="kpi-label">${I18N.isZh() ? "加入复习" : "Thêm ôn tập"}</div><div class="kpi-value">+${res.added_srs}</div></div>
        <div class="kpi-card"><div class="kpi-label">${I18N.isZh() ? "反应速度" : "Phản xạ"}</div><div class="kpi-value">${avgReflex ? (avgReflex / 1000).toFixed(1) + "s" : (I18N.isZh() ? "很棒" : "Tốt")}</div></div>
      </div>
      <div class="row center">
        <a href="#learn" class="btn btn-primary btn-lg">${I18N.isZh() ? "返回首页 →" : "Về trang Học →"}</a>
        <a href="#review" class="btn btn-secondary">${Components.esc(I18N.t("nav_review"))}</a>
      </div>
    </div>
  `;
}

/* ============================================================
   3. ÔN TẬP (Cue Cards + Lesson-Classified Saved Cards)
   ============================================================ */
async function renderReviewPage() {
  const main = document.getElementById("main-content");
  main.innerHTML = `<div class="loading-state"><div class="spinner"></div></div>`;
  try {
    const isZh = I18N.isZh();
    const isMistakes = State.reviewMode === "mistakes";
    const res = await API.reviewsDue(isMistakes, State.reviewMode === "cue" ? "all" : State.reviewUnit);
    if (!State.dashboard) {
      API.dashboard().then((d) => { State.dashboard = d; syncSidebarWidget(d.user, d.today_minutes); }).catch(() => {});
    } else {
      syncSidebarWidget(State.dashboard.user, State.dashboard.today_minutes);
    }
    const unitsList = res.units || [];
    const unitCounts = res.unit_counts || {};
    const totalSavedMode = Number(res.total_cards ?? (res.cards || []).length);
    State.reviewQueue = res.cards || [];
    State.reviewIdx = Math.max(0, Math.min(State.reviewIdx || 0, Math.max(0, State.reviewQueue.length - 1)));
    State.reviewFlipped = false;
    State.reviewDone = 0;
    if (!State.reviewMode) State.reviewMode = "cue";
    if (!isMistakes) updateDueBadge(totalSavedMode);

    const unitShort = (uno) => {
      const n = Number(uno || 0);
      if (n <= 0) return I18N.t("unassigned_lesson");
      return isZh ? `第${n}课` : `Bài ${n}`;
    };
    const unitFull = (uno) => {
      const n = Number(uno || 0);
      if (n <= 0) return I18N.t("unassigned_lesson");
      const found = unitsList.find((x) => Number(x.unit_no) === n);
      if (isZh) return found ? `第${n}课 · ${found.title_zh}` : `第${n}课`;
      return found ? `Bài ${n} · ${found.title_vi}` : `Bài ${n}`;
    };
    const renderUnitSelect = (cardId, curU) => `
      <select class="note-unit-select" data-rev-move-unit="${cardId}" aria-label="${Components.esc(I18N.t("note_unit_lbl"))}">
        <option value="0" ${!Number(curU) ? "selected" : ""}>📂 ${Components.esc(I18N.t("unassigned_lesson"))}</option>
        ${unitsList.map((u) => `<option value="${u.unit_no}" ${Number(curU) === Number(u.unit_no) ? "selected" : ""}>📘 ${Components.esc(unitShort(u.unit_no))}</option>`).join("")}
      </select>`;

    if (State.reviewMode === "cue") {
      main.innerHTML = `
        <div class="stack-lg">
          <div class="row-between" style="flex-wrap:wrap; gap:10px">
            <h1 style="margin:0; font-size:22px">${Components.esc(I18N.t("review_title"))}</h1>
            <div class="subtabs">
              <button type="button" class="subtab active" data-rev-mode="cue">${isZh ? "分课抽认卡" : "Cue Card theo bài"}</button>
              <button type="button" class="subtab" data-rev-mode="due">${isZh ? "已存卡片" : "Thẻ đã lưu"} (${totalSavedMode})</button>
              <button type="button" class="subtab" data-rev-mode="mistakes">${Components.esc(I18N.t("review_mistakes"))} (${res.mistakes_count})</button>
            </div>
          </div>
          <div id="cue-studio-mount"></div>
        </div>
      `;
      main.querySelectorAll("[data-rev-mode]").forEach((btn) => {
        btn.addEventListener("click", () => { State.reviewMode = btn.dataset.revMode; renderReviewPage(); });
      });
      if (typeof HSK4 !== "undefined" && HSK4.renderCueCardStudio) {
        HSK4.renderCueCardStudio(document.getElementById("cue-studio-mount"), { showUnitPicker: true });
      }
      return;
    }

    const renderFilterBar = () => {
      const nonEmptyKeys = Object.keys(unitCounts)
        .filter((k) => Number(unitCounts[k]) > 0)
        .sort((a, b) => (Number(a) === 0 ? 1 : Number(b) === 0 ? -1 : Number(a) - Number(b)));
      return `
        <div class="rev-toolbar">
          <div class="row" style="gap:8px; flex-wrap:wrap; align-items:center">
            <select class="input" id="rev-unit-filter" style="max-width:255px; min-height:36px; padding:4px 10px; font-size:13.5px" aria-label="${Components.esc(I18N.t("note_unit_lbl"))}">
              <option value="all" ${State.reviewUnit === "all" ? "selected" : ""}>${Components.esc(I18N.t("all_lessons"))} (${totalSavedMode})</option>
              ${unitsList.map((u) => `<option value="${u.unit_no}" ${State.reviewUnit === String(u.unit_no) ? "selected" : ""}>${Components.esc(unitFull(u.unit_no))} (${unitCounts[String(u.unit_no)] || 0})</option>`).join("")}
              <option value="0" ${State.reviewUnit === "0" ? "selected" : ""}>📂 ${Components.esc(I18N.t("unassigned_lesson"))} (${unitCounts["0"] || 0})</option>
            </select>
            <div class="reader-seg" role="group">
              <button type="button" class="reader-seg-btn ${State.reviewView === "study" ? "active" : ""}" data-rev-view="study">${Components.esc(I18N.t("rev_study_view"))}</button>
              <button type="button" class="reader-seg-btn ${State.reviewView === "list" ? "active" : ""}" data-rev-view="list">${Components.esc(I18N.t("rev_list_view"))}</button>
            </div>
          </div>
          ${
            nonEmptyKeys.length > 1 || (nonEmptyKeys.length === 1 && State.reviewUnit !== "all")
              ? `<div class="row rev-unit-pills">
                   <button type="button" class="level-pill ${State.reviewUnit === "all" ? "active" : ""}" data-rev-unit="all">${Components.esc(I18N.t("all_lessons"))} (${totalSavedMode})</button>
                   ${nonEmptyKeys.map((k) => `<button type="button" class="level-pill ${State.reviewUnit === k ? "active" : ""}" data-rev-unit="${k}">${Components.esc(unitShort(k))} (${unitCounts[k]})</button>`).join("")}
                 </div>`
              : ""
          }
        </div>
      `;
    };

    const bindCommonControls = () => {
      main.querySelectorAll("[data-rev-mode]").forEach((btn) => {
        btn.addEventListener("click", () => { State.reviewMode = btn.dataset.revMode; renderReviewPage(); });
      });
      main.querySelectorAll("[data-rev-view]").forEach((btn) => {
        btn.addEventListener("click", () => { State.reviewView = btn.dataset.revView; drawCard(); });
      });
      main.querySelectorAll("[data-rev-unit]").forEach((btn) => {
        btn.addEventListener("click", () => { State.reviewUnit = btn.dataset.revUnit; State.reviewIdx = 0; renderReviewPage(); });
      });
      document.getElementById("rev-unit-filter")?.addEventListener("change", (e) => {
        State.reviewUnit = e.target.value;
        State.reviewIdx = 0;
        renderReviewPage();
      });
      document.getElementById("btn-rev-show-all")?.addEventListener("click", () => {
        State.reviewUnit = "all";
        State.reviewIdx = 0;
        renderReviewPage();
      });
      main.querySelectorAll("[data-rev-move-unit]").forEach((sel) => {
        sel.addEventListener("change", async (e) => {
          const cid = Number(sel.dataset.revMoveUnit);
          const newU = Number(e.target.value || 0);
          try {
            await API.updateReviewCardUnit(cid, newU);
            toast(`✓ ${I18N.t("note_moved_msg")} ${unitShort(newU)}`);
            renderReviewPage();
          } catch (err) { toast(err.message); }
        });
      });
      main.querySelectorAll("[data-rev-del]").forEach((btn) => {
        btn.addEventListener("click", async () => {
          const cid = Number(btn.dataset.revDel);
          try {
            await API.deleteReviewCard(cid);
            toast(isZh ? "已从复习卡片中移除。" : "Đã gỡ khỏi Thẻ đã lưu.");
            renderReviewPage();
          } catch (err) { toast(err.message); }
        });
      });
      main.querySelectorAll("[data-rev-practice-unit]").forEach((btn) => {
        btn.addEventListener("click", () => {
          State.reviewUnit = btn.dataset.revPracticeUnit;
          State.reviewView = "study";
          State.reviewIdx = 0;
          renderReviewPage();
        });
      });
    };

    const drawCard = () => {
      const topTabsHtml = `
        <div class="row-between" style="flex-wrap:wrap; gap:10px">
          <h1 style="margin:0; font-size:22px">${Components.esc(I18N.t("review_title"))}</h1>
          <div class="subtabs">
            <button type="button" class="subtab" data-rev-mode="cue">${isZh ? "分课抽认卡" : "Cue Card theo bài"}</button>
            <button type="button" class="subtab ${State.reviewMode === "due" ? "active" : ""}" data-rev-mode="due">${isZh ? "已存卡片" : "Thẻ đã lưu"}${!isMistakes ? ` (${totalSavedMode})` : ""}</button>
            <button type="button" class="subtab ${State.reviewMode === "mistakes" ? "active" : ""}" data-rev-mode="mistakes">${Components.esc(I18N.t("review_mistakes"))} (${res.mistakes_count})</button>
          </div>
        </div>
      `;

      // Grouped-by-lesson browse view for ALL saved cards (including highlighted phrases!)
      if (State.reviewView === "list") {
        const buckets = new Map();
        State.reviewQueue.forEach((c) => {
          const k = Number(c.unit_no || 0);
          if (!buckets.has(k)) buckets.set(k, []);
          buckets.get(k).push(c);
        });
        const orderedKeys = [...buckets.keys()].sort((a, b) => (a === 0 ? 1 : b === 0 ? -1 : a - b));
        main.innerHTML = `
          <div class="page-wrap stack-lg">
            ${topTabsHtml}
            ${totalSavedMode > 0 ? renderFilterBar() : ""}
            ${
              !State.reviewQueue.length
                ? `<div class="card center stack-md" style="padding:44px 24px">
                     <img src="${CatStickers.IMG.cheer}" alt="" class="cat-sticker-img" style="width:92px; height:92px" />
                     <h2 style="margin:0">${State.reviewUnit !== "all" ? Components.esc(I18N.t("rev_empty_unit")) : Components.esc(I18N.t("review_done"))}</h2>
                     ${State.reviewUnit !== "all" ? `<button type="button" class="btn btn-primary" id="btn-rev-show-all">${Components.esc(I18N.t("rev_show_all_units"))} →</button>` : `<a href="#curriculum" class="btn btn-primary">${Components.esc(I18N.t("btn_new_lesson"))} →</a>`}
                   </div>`
                : `<div class="stack-lg">
                     ${orderedKeys.map((k) => {
                       const list = buckets.get(k) || [];
                       return `
                         <section class="note-unit-group">
                           <div class="note-unit-head">
                             <div class="row" style="gap:8px; align-items:center">
                               <span class="note-unit-title">${k > 0 ? "📘" : "📂"} ${Components.esc(unitFull(k))}</span>
                               <span class="pill pill-primary">${list.length} ${isZh ? "张" : "thẻ"}</span>
                             </div>
                             <div class="row" style="gap:8px">
                               <button type="button" class="btn btn-soft btn-sm" data-rev-practice-unit="${k}" style="min-height:30px; padding:3px 10px; font-size:12px">${Components.esc(I18N.t("rev_practice_card"))} →</button>
                             </div>
                           </div>
                           <div class="notes-grid">
                             ${list.map((c) => `
                               <article class="note-card">
                                 <div>
                                   <div class="row-between">
                                     <span class="vocab-zh" style="font-size:26px">${Components.esc(c.hanzi)}</span>
                                     <div class="row" style="gap:4px">
                                       <button type="button" class="btn btn-soft btn-icon" style="width:30px;height:30px;min-height:30px" data-speak-text="${Components.esc(c.hanzi)}">${Icons.speaker}</button>
                                       <button type="button" class="btn btn-soft btn-icon" style="width:30px;height:30px;min-height:30px" data-rev-del="${c.id}" title="${Components.esc(I18N.t("rev_remove_card"))}">✕</button>
                                     </div>
                                   </div>
                                   ${c.pinyin ? `<div class="py-text" style="font-size:14px">${Components.renderTonePinyin(c.pinyin, c.tone_numbers)}</div>` : ""}
                                   <div class="row" style="margin:6px 0; gap:6px; flex-wrap:wrap; align-items:center">
                                     ${renderUnitSelect(c.id, c.unit_no)}
                                     ${c.source_tag ? `<span class="pill">${Components.esc(c.source_tag)}</span>` : ""}
                                   </div>
                                   ${!isZh && c.meaning_vi ? `<div style="font-size:14px; font-weight:700">${Components.esc(c.meaning_vi)}</div>` : ""}
                                 </div>
                               </article>
                             `).join("")}
                           </div>
                         </section>
                       `;
                     }).join("")}
                   </div>`
            }
          </div>
        `;
        bindCommonControls();
        return;
      }

      const safeIdx = Math.max(0, Math.min(State.reviewIdx || 0, Math.max(0, State.reviewQueue.length - 1)));
      State.reviewIdx = safeIdx;
      const card = State.reviewQueue[safeIdx];
      main.innerHTML = `
        <div class="narrow-wrap stack-lg">
          ${topTabsHtml}
          ${totalSavedMode > 0 ? renderFilterBar() : ""}

          ${
            !card
              ? `<div class="card center stack-md" style="padding:44px 24px">
                   <img src="${CatStickers.IMG.cheer}" alt="" class="cat-sticker-img" style="width:92px; height:92px" />
                   <h2 style="margin:0">${State.reviewUnit !== "all" && totalSavedMode > 0 ? Components.esc(I18N.t("rev_empty_unit")) : Components.esc(I18N.t("review_done"))}</h2>
                   <div style="font-size:14px; color:var(--text-muted)">${isZh ? "小猫送你一颗爱心！去学一节新课吧~" : "Bé mèo tặng bạn một trái tim! Cùng chinh phục bài mới nhé~"}</div>
                   ${State.reviewUnit !== "all" && totalSavedMode > 0 ? `<button type="button" class="btn btn-primary" id="btn-rev-show-all">${Components.esc(I18N.t("rev_show_all_units"))} →</button>` : `<a href="#curriculum" class="btn btn-primary">${Components.esc(I18N.t("btn_new_lesson"))} →</a>`}
                 </div>`
              : `<div class="card center stack-lg" style="padding:32px 24px">
                   <div class="row-between" style="width:100%; flex-wrap:wrap; gap:8px">
                     <div class="row" style="gap:6px; align-items:center; flex-wrap:wrap">
                       ${renderUnitSelect(card.id, card.unit_no)}
                       ${card.source_tag ? `<span class="pill">${Components.esc(card.source_tag)}</span>` : ""}
                     </div>
                     <div class="row" style="gap:6px; align-items:center">
                       <span class="pill">${safeIdx + 1}/${State.reviewQueue.length} ${Components.esc(I18N.t("words_count"))}</span>
                       ${card.lapses > 0 ? `<span class="pill pill-streak">!</span>` : ""}
                     </div>
                   </div>

                   <div class="stack-sm center" style="padding:12px 0">
                     <div class="zh-hero">${Components.esc(card.hanzi)}</div>
                     <button type="button" class="btn btn-soft btn-sm" data-speak-text="${Components.esc(card.hanzi)}">${Icons.speaker} ${Components.esc(I18N.t("listen_btn"))}</button>
                   </div>

                   <div style="width:100%; max-width:440px">
                     <button type="button" class="btn btn-secondary btn-sm" id="btn-srs-toggle-stroke" style="margin:0 auto">
                       ✍️ ${I18N.isZh() ? "按笔顺练习书写" : "Tập viết theo nét chữ (田字格)"}
                     </button>
                     <div id="srs-stroke-mount" style="display:none; width:100%"></div>
                   </div>

                   ${
                     !State.reviewFlipped
                       ? `<button type="button" class="btn btn-primary btn-lg" id="btn-flip-srs">${Components.esc(I18N.t("flip_card"))}</button>`
                       : `<div class="stack-md center" style="width:100%">
                            <div class="py-text" style="font-size:20px">${Components.renderTonePinyin(card.pinyin, card.tone_numbers)}</div>
                            ${!I18N.isZh() ? `<div style="font-size:22px; font-weight:800">${Components.esc(card.meaning_vi)}</div><span class="pill">${Components.esc(card.han_viet)}</span>` : ""}
                            <div id="srs-cb-mount" style="width:100%; max-width:520px; text-align:left"></div>
                            <button type="button" class="btn btn-soft btn-sm" id="btn-flip-srs">${isZh ? "收起答案 (Space)" : "Ẩn đáp án (Space)"}</button>
                          </div>`
                   }

                   <div class="row-between" style="width:100%; max-width:460px; padding-top:12px; border-top:1px solid var(--border); gap:10px; flex-wrap:wrap">
                     <button type="button" class="btn btn-secondary btn-sm" id="btn-srs-prev" ${safeIdx <= 0 ? "disabled" : ""}>${Components.esc(I18N.t("prev_btn"))}</button>
                     <span style="font-size:12px; color:var(--text-soft)">${isZh ? "← / → 切换词 · Space 翻面" : "← / → chuyển từ · Space lật thẻ"}</span>
                     <button type="button" class="btn btn-primary btn-sm" id="btn-srs-next" ${safeIdx >= State.reviewQueue.length - 1 ? "disabled" : ""}>${Components.esc(I18N.t("next_btn"))}</button>
                   </div>
                 </div>`
          }
        </div>
      `;

      bindCommonControls();

      const strokeBtn = document.getElementById("btn-srs-toggle-stroke");
      const strokeMount = document.getElementById("srs-stroke-mount");
      if (strokeBtn && strokeMount && card) {
        let mounted = false;
        strokeBtn.addEventListener("click", async () => {
          const open = strokeMount.style.display === "none";
          strokeMount.style.display = open ? "block" : "none";
          if (open && !mounted && typeof HSK4 !== "undefined" && HSK4.mountInlineStrokePad) {
            mounted = true;
            await HSK4.mountInlineStrokePad(strokeMount, card.hanzi, {
              radicals: card.radicals || "",
              mnemonic_vi: card.mnemonic_vi || "",
              mnemonic_zh: card.mnemonic_zh || "",
            });
          }
        });
      }

      document.getElementById("btn-flip-srs")?.addEventListener("click", () => {
        State.reviewFlipped = !State.reviewFlipped;
        if (State.reviewFlipped && card) AudioEngine.speak(card.hanzi);
        drawCard();
      });

      document.getElementById("btn-srs-prev")?.addEventListener("click", () => {
        if (State.reviewIdx > 0) {
          State.reviewIdx--;
          State.reviewFlipped = false;
          drawCard();
        }
      });
      document.getElementById("btn-srs-next")?.addEventListener("click", () => {
        if (State.reviewIdx < State.reviewQueue.length - 1) {
          State.reviewIdx++;
          State.reviewFlipped = false;
          drawCard();
        }
      });

      const cbMount = document.getElementById("srs-cb-mount");
      if (cbMount && card && State.reviewFlipped && typeof HSK4 !== "undefined" && HSK4.openCharBreakdownModal) {
        cbMount.innerHTML = `<div class="center"><button type="button" class="btn btn-soft btn-sm" id="btn-srs-open-cb">${I18N.isZh() ? "🧩 查看逐字部件拆解 & 速记" : "🧩 Xem giải thích bộ thủ & từ liên quan"}</button></div>`;
        document.getElementById("btn-srs-open-cb")?.addEventListener("click", () => {
          HSK4.openCharBreakdownModal(card.hanzi, {
            pinyin: card.pinyin || "",
            meaning_vi: card.meaning_vi || "",
            mnemonic_vi: card.mnemonic_vi || "",
            mnemonic_zh: card.mnemonic_zh || "",
          });
        });
      }
    };
    drawCard();
  } catch (e) {
    main.innerHTML = `<div class="card"><p style="color:var(--danger)">${Components.esc(e.message)}</p></div>`;
  }
}

/* ============================================================
   4. TIẾN ĐỘ (Clean 4 KPIs + Airy Chart)
   ============================================================ */
async function renderProgressPage() {
  const main = document.getElementById("main-content");
  main.innerHTML = `<div class="loading-state"><div class="spinner"></div></div>`;
  try {
    const data = await API.progress();
    const k = data.kpis;
    const series = data.reflex_series || [];

    let chartHtml = `<p style="color:var(--text-muted); font-size:14px; margin:0">Hoàn thành bài Phản xạ để xem biểu đồ.</p>`;
    if (series.length >= 2) {
      const W = 640, H = 170, pad = 32;
      const vals = series.map((s) => Number(s.avg_ms));
      const maxV = Math.max(...vals, 3500), minV = Math.min(...vals, 1200);
      const span = Math.max(400, maxV - minV);
      const pts = series.map((s, idx) => ({
        x: pad + (idx / (series.length - 1)) * (W - pad * 2),
        y: H - pad - ((s.avg_ms - minV) / span) * (H - pad * 2),
        ...s,
      }));
      const poly = pts.map((p) => `${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(" ");
      chartHtml = `
        <svg viewBox="0 0 ${W} ${H}" style="width:100%; height:auto">
          <line x1="${pad}" y1="${H - pad}" x2="${W - pad}" y2="${H - pad}" stroke="#ECE7DF" stroke-width="1.5"/>
          <polyline fill="none" stroke="#2D7A52" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" points="${poly}"/>
          ${pts.map((p) => `<circle cx="${p.x}" cy="${p.y}" r="5" fill="#D4623F" stroke="#fff" stroke-width="2"/><text x="${p.x}" y="${p.y - 10}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#22201E">${(p.avg_ms / 1000).toFixed(1)}s</text><text x="${p.x}" y="${H - 10}" text-anchor="middle" font-size="11" fill="#706A64">${p.day.slice(5)}</text>`).join("")}
        </svg>
      `;
    }

    const isZh = I18N.isZh();
    main.innerHTML = `
      <div class="page-wrap stack-xl">
        <h1 style="margin:0; font-size:24px">${Components.esc(I18N.t("progress_title"))}</h1>

        ${CatStickers.renderCompanionBanner(k)}

        <section class="kpi-grid">
          <div class="kpi-card"><div class="kpi-label">🔥 ${Components.esc(I18N.t("kpi_streak"))}</div><div class="kpi-value" style="color:var(--primary)">${k.streak_days}</div></div>
          <div class="kpi-card"><div class="kpi-label">📚 ${Components.esc(I18N.t("kpi_words"))}</div><div class="kpi-value" style="color:var(--sage)">${k.mastered_words}</div></div>
          <div class="kpi-card"><div class="kpi-label">🎙️ ${Components.esc(I18N.t("kpi_speech"))}</div><div class="kpi-value">${k.avg_speech_score || "—"}</div></div>
          <div class="kpi-card"><div class="kpi-label">⚡ ${Components.esc(I18N.t("kpi_reflex"))}</div><div class="kpi-value">${k.avg_reflex_ms ? (k.avg_reflex_ms / 1000).toFixed(1) + "s" : "—"}</div></div>
        </section>

        <section class="card stack-sm">
          <div class="row-between">
            <h3 style="margin:0; font-size:16px">${isZh ? "听力反应速度趋势" : "Tốc độ phản xạ nghe"}</h3>
            <span class="pill pill-sage">${isZh ? "越低越快" : "Càng thấp càng nhanh"}</span>
          </div>
          ${series.length >= 2 ? chartHtml : `<p style="color:var(--text-muted); font-size:14px; margin:0">${isZh ? "完成听力练习后即可查看反应速度曲线。" : "Hoàn thành bài Phản xạ để xem biểu đồ."}</p>`}
        </section>

        ${typeof SecretHints !== "undefined" ? SecretHints.renderVaultSection() : ""}

        ${
          data.recent_lessons.length
            ? `<section class="card stack-sm">
                 <h3 style="margin:0; font-size:16px">${isZh ? "最近完成的课程" : "Bài gần đây"}</h3>
                 <table class="table">
                   <tbody>
                     ${data.recent_lessons.map((r) => `<tr><td><strong>${Components.esc(r.code)}</strong></td><td>${Components.esc(r.title)}</td><td><span class="row" style="gap:6px"><img src="${r.score >= 85 ? CatStickers.IMG.high : r.score >= 70 ? CatStickers.IMG.good : CatStickers.IMG.encourage}" alt="" style="width:24px;height:24px" /><strong>${r.score}%</strong></span></td></tr>`).join("")}
                   </tbody>
                 </table>
               </section>`
            : ""
        }
      </div>
    `;
    if (typeof SecretHints !== "undefined") SecretHints.bindVaultEvents(main);
  } catch (e) {
    main.innerHTML = `<div class="card"><p style="color:var(--danger)">${Components.esc(e.message)}</p></div>`;
  }
}

/* ============================================================
   5. TÀI KHOẢN (Clean Narrow Settings)
   ============================================================ */
async function renderAccountPage() {
  const main = document.getElementById("main-content");
  const { user } = await API.me();
  applyUserPrefs(user);

  main.innerHTML = `
    <div class="focus-wrap stack-lg">
      <div class="row-between">
        <div>
          <h1 style="margin:0; font-size:23px">${Components.esc(user.name)}</h1>
          <div style="font-size:13.5px; color:var(--text-muted)">${Components.esc(user.email)}</div>
        </div>
        <div class="subtabs">
          <button type="button" class="subtab ${State.accountTab === "settings" ? "active" : ""}" data-acc-tab="settings">${Components.esc(I18N.t("acc_settings"))}</button>
          <button type="button" class="subtab ${State.accountTab === "admin" ? "active" : ""}" data-acc-tab="admin">${Components.esc(I18N.t("acc_admin"))}</button>
          <button type="button" class="subtab ${State.accountTab === "sources" ? "active" : ""}" data-acc-tab="sources">${Components.esc(I18N.t("acc_sources"))}</button>
        </div>
      </div>
      <div id="account-tab-body"></div>
    </div>
  `;

  main.querySelectorAll("[data-acc-tab]").forEach((b) => {
    b.addEventListener("click", () => { State.accountTab = b.dataset.accTab; renderAccountPage(); });
  });

  if (State.accountTab === "admin") await renderAdminTab();
  else if (State.accountTab === "sources") await renderSourcesTab();
  else renderSettingsTab(user);
}

function renderSettingsTab(user) {
  const body = document.getElementById("account-tab-body");
  body.innerHTML = `
    <div class="stack-md">
      <section class="card stack-md">
        <div class="form-grid">
          <div>
            <label style="font-size:13px; font-weight:600; color:var(--text-muted)">Tên hiển thị</label>
            <input class="input" id="set-name" value="${Components.esc(user.name)}" />
          </div>
          <div>
            <label style="font-size:13px; font-weight:600; color:var(--text-muted)">Mục tiêu ngày</label>
            <select class="select" id="set-goal">
              <option value="5" ${user.daily_goal_minutes === 5 ? "selected" : ""}>5 phút / ngày</option>
              <option value="15" ${user.daily_goal_minutes === 15 ? "selected" : ""}>15 phút / ngày</option>
              <option value="30" ${user.daily_goal_minutes === 30 ? "selected" : ""}>30 phút / ngày</option>
            </select>
          </div>
        </div>

        <div class="stack-sm" style="font-size:14.5px">
          <label class="row" style="cursor:pointer"><input type="checkbox" id="set-sfx" ${user.sound_effects ? "checked" : ""} /> Âm thanh phản hồi</label>
          <label class="row" style="cursor:pointer"><input type="checkbox" id="set-hc" ${user.high_contrast ? "checked" : ""} /> Chế độ tương phản cao</label>
          <label class="row" style="cursor:pointer"><input type="checkbox" id="set-save-rec" ${user.save_recordings ? "checked" : ""} /> Lưu lịch sử luyện nói</label>
        </div>

        <div class="row">
          <button type="button" class="btn btn-primary" id="btn-save-settings">Lưu</button>
          <button type="button" class="btn btn-soft btn-sm" id="btn-export-data">Xuất JSON</button>
          <button type="button" class="btn btn-soft btn-sm" id="btn-delete-speech">Xóa bản ghi nói</button>
        </div>
      </section>

      <details class="card clean-details" style="border-top:none; padding:20px 24px">
        <summary>▸ Đăng nhập / Tạo tài khoản riêng ${!user.is_demo ? "(Đang dùng tài khoản riêng)" : ""}</summary>
        <div class="form-grid" style="margin-top:16px">
          <div class="stack-sm">
            <strong>Đăng nhập</strong>
            <input class="input" id="login-email" placeholder="Email" type="email" />
            <input class="input" id="login-pass" placeholder="Mật khẩu" type="password" />
            <div class="row">
              <button type="button" class="btn btn-secondary btn-sm" id="btn-login">Đăng nhập</button>
              ${!user.is_demo ? `<button type="button" class="btn btn-soft btn-sm" id="btn-logout">Đăng xuất</button>` : ""}
            </div>
          </div>
          <div class="stack-sm">
            <strong>Đăng ký</strong>
            <input class="input" id="reg-name" placeholder="Tên" />
            <input class="input" id="reg-email" placeholder="Email" type="email" />
            <input class="input" id="reg-pass" placeholder="Mật khẩu (>=6 ký tự)" type="password" />
            <button type="button" class="btn btn-primary btn-sm" id="btn-register">Tạo tài khoản</button>
          </div>
        </div>
      </details>
    </div>
  `;

  document.getElementById("btn-save-settings")?.addEventListener("click", async () => {
    const res = await API.updateSettings({
      name: document.getElementById("set-name").value,
      daily_goal_minutes: Number(document.getElementById("set-goal").value),
      sound_effects: document.getElementById("set-sfx").checked,
      high_contrast: document.getElementById("set-hc").checked,
      save_recordings: document.getElementById("set-save-rec").checked,
    });
    applyUserPrefs(res.user);
    toast("Đã lưu!");
  });

  document.getElementById("btn-export-data")?.addEventListener("click", async () => {
    const data = await API.exportData();
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([JSON.stringify(data, null, 2)], { type: "application/json" }));
    a.download = "hanxuoi-data.json";
    a.click();
  });

  document.getElementById("btn-delete-speech")?.addEventListener("click", async () => {
    const res = await API.deleteSpeechRecords();
    toast(`Đã xóa ${res.deleted} bản ghi nói.`);
  });

  document.getElementById("btn-login")?.addEventListener("click", async () => {
    try { await API.login({ email: document.getElementById("login-email").value, password: document.getElementById("login-pass").value }); toast("Đã đăng nhập!"); renderAccountPage(); }
    catch (e) { toast(e.message); }
  });

  document.getElementById("btn-register")?.addEventListener("click", async () => {
    try { await API.register({ name: document.getElementById("reg-name").value, email: document.getElementById("reg-email").value, password: document.getElementById("reg-pass").value }); toast("Đã tạo tài khoản!"); renderAccountPage(); }
    catch (e) { toast(e.message); }
  });

  document.getElementById("btn-logout")?.addEventListener("click", async () => {
    await API.logout(); toast("Đã đăng xuất."); renderAccountPage();
  });
}

async function renderAdminTab() {
  const body = document.getElementById("account-tab-body");
  const { words } = await API.adminWords();
  body.innerHTML = `
    <div class="stack-md">
      <section class="card stack-sm">
        <h3 style="margin:0; font-size:16px">Thêm từ mới</h3>
        <div class="form-grid">
          <input class="input" id="aw-hanzi" placeholder="Chữ Hán (vd: 咖啡)" />
          <input class="input" id="aw-pinyin" placeholder="Pinyin (vd: kāfēi)" />
          <input class="input" id="aw-hv" placeholder="Hán Việt (vd: CA PHÊ)" />
          <input class="input" id="aw-vi" placeholder="Nghĩa Việt (vd: cà phê)" />
        </div>
        <input class="input" id="aw-mn" placeholder="Móc nhớ (bắt buộc)" />
        <div><button type="button" class="btn btn-primary btn-sm" id="btn-add-word">+ Thêm từ</button></div>
      </section>

      <details class="card clean-details" style="border-top:none; padding:20px 24px">
        <summary>▸ Nhập hàng loạt qua CSV</summary>
        <div class="stack-sm" style="margin-top:12px">
          <textarea class="textarea" id="csv-input" rows="3" placeholder="hanzi,pinyin,han_viet,meaning_vi,mnemonic&#10;水果,shuǐguǒ,THỦY QUẢ,trái cây,Quả mọng nước (水+果)"></textarea>
          <div><button type="button" class="btn btn-secondary btn-sm" id="btn-import-csv">Nhập CSV</button></div>
          <div id="csv-result"></div>
        </div>
      </details>

      <section class="card stack-sm">
        <h3 style="margin:0; font-size:16px">Kho từ (${words.length})</h3>
        <table class="table">
          <tbody>
            ${words.slice(0, 12).map((w) => `<tr><td style="font-family:var(--font-zh); font-size:19px">${Components.esc(w.hanzi)}</td><td>${Components.esc(w.pinyin)}</td><td>${Components.esc(w.meaning_vi)}</td></tr>`).join("")}
          </tbody>
        </table>
      </section>
    </div>
  `;

  document.getElementById("btn-add-word")?.addEventListener("click", async () => {
    try {
      await API.adminAddWord({
        hanzi: document.getElementById("aw-hanzi").value,
        pinyin: document.getElementById("aw-pinyin").value,
        han_viet: document.getElementById("aw-hv").value,
        meaning_vi: document.getElementById("aw-vi").value,
        mnemonic: document.getElementById("aw-mn").value,
      });
      toast("Đã thêm từ!"); renderAdminTab();
    } catch (e) { toast(e.message); }
  });

  document.getElementById("btn-import-csv")?.addEventListener("click", async () => {
    try {
      const res = await API.adminImportCsv(document.getElementById("csv-input").value);
      document.getElementById("csv-result").innerHTML = `<div class="feedback-banner ${res.errors.length ? "retry" : "ok"}">Đã nhập ${res.added} từ. ${res.errors.join(" ")}</div>`;
      if (res.added > 0) renderAdminTab();
    } catch (e) { toast(e.message); }
  });
}

async function renderSourcesTab() {
  const body = document.getElementById("account-tab-body");
  const { sources } = await API.sources();
  body.innerHTML = `
    <section class="card stack-sm">
      <h3 style="margin:0; font-size:16px">Nguồn dữ liệu & Giấy phép</h3>
      <table class="table">
        <tbody>
          ${sources.map((s) => `<tr><td><strong>${Components.esc(s.name)}</strong><div style="font-size:12.5px; color:var(--text-muted)">${Components.esc(s.license)}</div></td><td style="font-size:13.5px">${Components.esc(s.scope)}</td></tr>`).join("")}
        </tbody>
      </table>
    </section>
  `;
}

/* ============================================================
   GLOBAL DELEGATED EVENTS & KEYBOARD SHORTCUTS
   ============================================================ */
document.addEventListener("click", (e) => {
  const langBtn = e.target.closest("[data-lang-btn]");
  if (langBtn) {
    I18N.setLang(langBtn.dataset.langBtn);
    route();
    return;
  }
  const speakBtn = e.target.closest("[data-speak-text]");
  if (speakBtn) { AudioEngine.speak(speakBtn.dataset.speakText, AudioEngine.rate); return; }
  if (!e.target.closest("#dict-popover") && !e.target.closest("[data-lookup-zh]")) {
    Components.closeDictPopover();
  }
});

document.addEventListener("keydown", (e) => {
  const tag = (e.target.tagName || "").toUpperCase();
  if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return;

  if (e.key === "Escape") { Components.closeDictPopover(); return; }

  if (e.altKey && ["1", "2", "3"].includes(e.key)) {
    e.preventDefault();
    const k = `t${e.key}`;
    const btn = document.querySelector(`[data-tier-toggle="${k}"]`);
    if (btn) btn.click();
    else { State.tiers[k] = !State.tiers[k]; Components.saveTierPrefs(State.tiers); }
    return;
  }

  if (e.code === "Space") {
    for (const sel of ["#btn-play-dialogue", "#btn-word-audio", "#btn-replay-prompt", "#btn-flip-srs", "#btn-mic-toggle"]) {
      const el = document.querySelector(sel);
      if (el) { e.preventDefault(); el.click(); return; }
    }
  }

  if (e.key === "ArrowLeft" && !e.altKey && !e.ctrlKey && !e.metaKey) {
    const prevBtn = document.getElementById("btn-srs-prev");
    if (prevBtn && !prevBtn.disabled) { e.preventDefault(); prevBtn.click(); return; }
  }
  if (e.key === "ArrowRight" && !e.altKey && !e.ctrlKey && !e.metaKey) {
    const nextBtn = document.getElementById("btn-srs-next");
    if (nextBtn && !nextBtn.disabled) { e.preventDefault(); nextBtn.click(); return; }
  }

  if (["1", "2", "3", "4"].includes(e.key) && !e.altKey && !e.ctrlKey) {
    const idx = Number(e.key) - 1;
    const el = document.querySelector(`[data-pic-opt="${idx}"]`) || document.querySelector(`[data-fg-opt="${idx}"]`);
    if (el) { el.click(); return; }
  }

  if (e.key === "Enter") {
    for (const sel of ["#btn-ex-next", "#btn-step-next", "#btn-word-next", "#btn-s3-next", "#btn-s4-next", "#btn-speak-next"]) {
      const el = document.querySelector(sel);
      if (el && !el.disabled) { e.preventDefault(); el.click(); return; }
    }
  }
});

window.addEventListener("hashchange", route);
window.addEventListener("DOMContentLoaded", route);
