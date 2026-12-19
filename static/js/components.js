/* Compact, Visual-First Pedagogical Components */

const Icons = {
  speaker: `<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14"/></svg>`,
  mic: `<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" x2="12" y1="19" y2="22"/></svg>`,
  stop: `<svg class="ico" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="6" width="12" height="12" rx="2.5"/></svg>`,
  lock: `<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>`,
  arrow: `<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>`,
};

const ROLE_META = {
  S:   { label: "Chủ ngữ", short: "Chủ" },
  T:   { label: "Thời gian", short: "Khi nào" },
  P:   { label: "Nơi chốn", short: "Ở đâu" },
  ADV: { label: "Phó từ", short: "Phó từ" },
  V:   { label: "Động từ", short: "Làm gì" },
  C:   { label: "Bổ/Trợ từ", short: "Bổ/Trợ" },
  O:   { label: "Tân ngữ", short: "Cái gì" },
};

const TONE_MARKS = {
  1: /[āēīōūǖĀĒĪŌŪǕ]/,
  2: /[áéíóúǘÁÉÍÓÚǗ]/,
  3: /[ǎěǐǒǔǚǍĚǏǑǓǙ]/,
  4: /[àèìòùǜÀÈÌÒÙǜ]/,
};

const Components = {
  esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  },

  detectTone(syllable) {
    for (const [tone, regex] of Object.entries(TONE_MARKS)) {
      if (regex.test(syllable)) return Number(tone);
    }
    return 5;
  },

  renderTonePinyin(pinyin, toneNumbersCsv = "") {
    if (!pinyin) return "";
    const explicit = toneNumbersCsv
      ? String(toneNumbersCsv).split(",").map((x) => Number(x.trim())).filter(Boolean)
      : [];
    const tokens = String(pinyin).split(/(\s+)/);
    let toneIdx = 0;
    return tokens
      .map((tok) => {
        if (!tok.trim()) return tok;
        const tone = explicit[toneIdx] || this.detectTone(tok);
        toneIdx++;
        const sup = tone === 5 ? "·" : tone;
        return `<span class="tone-${tone}">${this.esc(tok)}<span class="tone-num">${sup}</span></span>`;
      })
      .join("");
  },

  renderRoleLegend() {
    return `<div class="row" style="gap:6px">${Object.entries(ROLE_META)
      .map(([code, m]) => `<span class="role-chip role-${code}">${I18N.role(code, m.label)}</span>`)
      .join("")}</div>`;
  },

  getTierPrefs() {
    try {
      const saved = JSON.parse(localStorage.getItem("hanxuoi_tiers") || "null");
      if (saved && typeof saved.t1 === "boolean") return saved;
    } catch (_) {}
    return { t1: true, t2: true, t3: true };
  },

  saveTierPrefs(prefs) {
    try { localStorage.setItem("hanxuoi_tiers", JSON.stringify(prefs)); } catch (_) {}
  },

  renderTierBar(prefs) {
    const isZh = I18N.isZh();
    return `
      <div class="row" style="gap:6px">
        <button class="tier-toggle ${prefs.t1 ? "active" : ""}" data-tier-toggle="t1" title="Alt+1">${isZh ? "拼音" : "Pinyin"}</button>
        ${!isZh ? `<button class="tier-toggle ${prefs.t2 ? "active" : ""}" data-tier-toggle="t2" title="Alt+2">Hiểu xuôi</button>` : ""}
        ${!isZh ? `<button class="tier-toggle ${prefs.t3 ? "active" : ""}" data-tier-toggle="t3" title="Alt+3">Dịch Việt</button>` : ""}
      </div>
    `;
  },

  renderSpeedControls(currentRate) {
    return [0.75, 1.0, 1.25]
      .map(
        (r) =>
          `<button class="btn btn-sm ${Number(currentRate) === r ? "btn-primary" : "btn-soft"}" data-speed="${r}">${r}x</button>`
      )
      .join("");
  },

  renderSentenceCard(sentence, idx, prefs) {
    const isZh = I18N.isZh();
    const chunksHtml = (sentence.chunks || [])
      .map((ch, cIdx) => {
        const role = ROLE_META[ch.role] ? ch.role : "C";
        return `
          <button type="button"
                  class="chunk-box role-${role}"
                  data-sentence-idx="${idx}"
                  data-chunk-idx="${cIdx}"
                  data-lookup-zh="${this.esc(ch.text)}"
                  title="${isZh ? "点击朗读" : "Chạm để tra từ"}">
            <span class="chunk-role-tag">${I18N.role(role, ROLE_META[role].short)}</span>
            ${prefs.t1 ? `<span class="chunk-py">${this.renderTonePinyin(ch.pinyin, ch.tone_numbers)}</span>` : ""}
            <span class="chunk-zh">${this.esc(ch.text)}</span>
            ${!isZh && prefs.t2 ? `<span class="chunk-gloss">${this.esc(ch.gloss_xuoi)}</span>` : ""}
          </button>
        `;
      })
      .join("");

    return `
      <div class="stack-md" data-sentence-card="${idx}">
        <div class="chunks-flow">${chunksHtml}</div>
        ${
          !isZh && prefs.t3
            ? `<div style="text-align:center; font-size:16px; color:var(--text-muted)">${this.esc(sentence.natural_vi)}</div>`
            : ""
        }
        <div class="row center">
          <button type="button" class="btn btn-primary btn-sm" data-play-chunks="${idx}">${Icons.speaker} ${isZh ? "按词组朗读" : "Nghe từng cụm"}</button>
        </div>
      </div>
    `;
  },

  renderParticleDetail(p) {
    if (!p) return `<div class="card"><p>${I18N.isZh() ? "暂无助词数据。" : "Chưa có dữ liệu trợ từ."}</p></div>`;
    const isZh = I18N.isZh();
    const pairs = p.pairs || [];
    const renderPair = (pair) => `
      <div class="stack-sm">
        <div class="pair-compare">
          <div class="pair-box without">
            <div class="row-between" style="margin-bottom:4px">
              <span class="pill">${isZh ? `不含 ${this.esc(p.hanzi)}` : `Không có ${this.esc(p.hanzi)}`}</span>
              <button type="button" class="btn btn-sm btn-soft" data-speak-text="${this.esc(pair.without_zh)}">${Icons.speaker}</button>
            </div>
            <div class="zh-sentence" style="font-size:24px">${this.esc(pair.without_zh)}</div>
            ${!isZh ? `<div style="font-size:13.5px; color:var(--text-muted)">${this.esc(pair.without_vi)}</div>` : `<div style="font-size:13.5px; color:var(--text-muted)">${this.esc(pair.without_py || "")}</div>`}
          </div>
          <div class="pair-box with">
            <div class="row-between" style="margin-bottom:4px">
              <span class="pill pill-sage">${isZh ? `含有 ${this.esc(p.hanzi)}` : `Có ${this.esc(p.hanzi)}`}</span>
              <button type="button" class="btn btn-sm btn-soft" data-speak-text="${this.esc(pair.with_zh)}">${Icons.speaker}</button>
            </div>
            <div class="zh-sentence" style="font-size:24px">${this.esc(pair.with_zh)}</div>
            ${!isZh ? `<div style="font-size:13.5px; font-weight:600">${this.esc(pair.with_vi)}</div>` : `<div style="font-size:13.5px; color:var(--text-muted)">${this.esc(pair.with_py || "")}</div>`}
          </div>
        </div>
      </div>
    `;

    return `
      <div class="card stack-md">
        <div class="row-between">
          <div class="row">
            <div class="zh-hero tone-${p.tone_number || 5}" style="font-size:50px">${this.esc(p.hanzi)}</div>
            <div>
              <div class="py-text">${this.renderTonePinyin(p.pinyin, String(p.tone_number || 5))} <span class="pill">HSK ${p.hsk_level}</span></div>
              ${!isZh ? `<div style="font-size:15px; font-weight:600; margin-top:2px">${this.esc(p.function_vi)}</div>` : ""}
            </div>
          </div>
          <button type="button" class="btn btn-secondary btn-icon" data-speak-text="${this.esc(p.hanzi)}" title="${I18N.t("listen_btn")}">${Icons.speaker}</button>
        </div>

        ${!isZh ? `<div class="card-soft" style="font-size:14px"><strong>Vị trí:</strong> <code>${this.esc(p.position_vi)}</code></div>` : ""}

        ${pairs[0] ? renderPair(pairs[0]) : ""}
        ${isZh && pairs[1] ? renderPair(pairs[1]) : ""}

        ${!isZh ? `<div class="rhyme-banner">🎵 "${this.esc(p.rhyme_vi)}"</div>` : ""}

        ${
          !isZh
            ? `<details class="clean-details">
                 <summary>▸ Xem lưu ý tránh nhầm & ví dụ thêm</summary>
                 <div class="stack-sm" style="margin-top:12px; font-size:14px">
                   ${pairs[1] ? renderPair(pairs[1]) : ""}
                   <div class="feedback-banner retry">⚠️ ${this.esc(p.vi_warning)}</div>
                   <div style="color:var(--text-muted)"><strong>Lỗi hay gặp:</strong> ${this.esc(p.common_mistakes)}</div>
                 </div>
               </details>`
            : ""
        }
      </div>
    `;
  },

  async openDictPopover(queryText, anchorEl) {
    const clean = String(queryText || "").replace(/[。！？，、,.!?\s]/g, "");
    if (!clean) return;
    const pop = document.getElementById("dict-popover");
    pop.classList.remove("hidden");

    const rect = anchorEl.getBoundingClientRect();
    const top = Math.min(window.innerHeight - 240, Math.max(12, rect.bottom + 8));
    const left = Math.min(window.innerWidth - 345, Math.max(12, rect.left));
    pop.style.top = `${top}px`;
    pop.style.left = `${left}px`;
    pop.innerHTML = `<div style="color:var(--text-muted); font-size:13.5px">Đang tra "${this.esc(clean)}"...</div>`;

    AudioEngine.speak(clean);

    try {
      const res = await API.dict(clean);
      const word = (res.matches || [])[0];
      const part = res.particle;

      let bodyHtml = "";
      if (word) {
        const mn = (word.mnemonics || [])[0];
        bodyHtml = `
          <div class="row-between">
            <div>
              <span style="font-family:var(--font-zh); font-size:30px; font-weight:700">${this.esc(word.hanzi)}</span>
              <span class="py-text" style="margin-left:6px; font-size:15px">${this.renderTonePinyin(word.pinyin, word.tone_numbers)}</span>
            </div>
            <button type="button" class="btn btn-sm btn-soft" data-speak-text="${this.esc(word.hanzi)}">🔊</button>
          </div>
          <div style="font-size:16px; font-weight:700; margin:4px 0">${this.esc(word.meaning_vi)}</div>
          <div class="row" style="margin-bottom:6px">
            <span class="pill">${this.esc(word.han_viet)}</span>
            ${word.han_viet_guessable ? `<span class="pill pill-sage">Đoán được ✨</span>` : ""}
          </div>
          ${mn ? `<div style="font-size:13px; color:var(--text-muted)">💡 ${this.esc(mn.content)}</div>` : ""}
        `;
      } else if (part) {
        bodyHtml = `
          <div class="row-between">
            <span style="font-family:var(--font-zh); font-size:30px; font-weight:700">${this.esc(part.hanzi)}</span>
            <span class="pill pill-primary">Trợ từ</span>
          </div>
          <p style="margin:6px 0 0; font-size:14px">${this.esc(part.function_vi)}</p>
        `;
      } else {
        bodyHtml = `
          <div class="row-between">
            <span style="font-family:var(--font-zh); font-size:26px; font-weight:700">${this.esc(clean)}</span>
            <button type="button" class="btn btn-sm btn-soft" data-speak-text="${this.esc(clean)}">🔊</button>
          </div>
        `;
      }

      pop.innerHTML = bodyHtml;
    } catch (e) {
      pop.innerHTML = `<p style="margin:0; color:var(--danger); font-size:13.5px">${this.esc(e.message)}</p>`;
    }
  },

  closeDictPopover() {
    document.getElementById("dict-popover")?.classList.add("hidden");
  },

  drawPitchComparison(canvas, userPoints = [], tones = [1, 2, 3, 4]) {
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    const W = canvas.width;
    const H = canvas.height;
    ctx.clearRect(0, 0, W, H);

    ctx.strokeStyle = "#ECE7DF";
    ctx.lineWidth = 1;
    [0.25, 0.5, 0.75].forEach((r) => {
      ctx.beginPath();
      ctx.moveTo(14, H * r);
      ctx.lineTo(W - 14, H * r);
      ctx.stroke();
    });

    const toneShapes = {
      1: [0.22, 0.22, 0.22],
      2: [0.60, 0.40, 0.22],
      3: [0.62, 0.84, 0.56],
      4: [0.20, 0.52, 0.82],
      5: [0.52, 0.52],
    };
    const safeTones = tones.length ? tones.slice(0, 8) : [1, 3];
    const segW = (W - 40) / safeTones.length;

    ctx.save();
    ctx.strokeStyle = "#2D7A52";
    ctx.lineWidth = 3;
    ctx.setLineDash([6, 5]);
    ctx.beginPath();
    safeTones.forEach((t, idx) => {
      const pts = toneShapes[t] || toneShapes[5];
      const x0 = 20 + idx * segW + 6;
      const w = Math.max(12, segW - 12);
      pts.forEach((yRatio, pIdx) => {
        const x = x0 + (pIdx / Math.max(1, pts.length - 1)) * w;
        const y = yRatio * H;
        if (pIdx === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      });
    });
    ctx.stroke();
    ctx.restore();

    if (userPoints.length > 1) {
      const minT = userPoints[0].t;
      const maxT = Math.max(minT + 300, userPoints[userPoints.length - 1].t);
      const logHz = userPoints.map((p) => Math.log(p.hz));
      const minL = Math.min(...logHz, Math.log(105));
      const maxL = Math.max(...logHz, Math.log(320));
      const span = Math.max(0.45, maxL - minL);

      ctx.save();
      ctx.strokeStyle = "#D4623F";
      ctx.lineWidth = 3.5;
      ctx.lineCap = "round";
      ctx.lineJoin = "round";
      ctx.beginPath();
      userPoints.forEach((p, idx) => {
        const x = 20 + ((p.t - minT) / (maxT - minT)) * (W - 40);
        const norm = (Math.log(p.hz) - minL) / span;
        const y = H * (0.86 - norm * 0.68);
        if (idx === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      });
      ctx.stroke();
      ctx.restore();
    }

    ctx.font = "600 11.5px 'Be Vietnam Pro', sans-serif";
    ctx.fillStyle = "#2D7A52";
    ctx.fillText(I18N.isZh() ? "— 标准" : "— Chuẩn", 14, 16);
    ctx.fillStyle = "#D4623F";
    ctx.fillText(I18N.isZh() ? "━ 你的" : "━ Bạn", 86, 16);
  },
};

/* ============================================================
   HIGHLIGHT-TO-TRANSLATE MINI POPOVER (Active in Pure 中文 Mode)
   When user highlights any Chinese word/phrase on screen, a compact
   floating box auto-translates it to Vietnamese + Pinyin + Hán Việt!
   ============================================================ */
const SelectionTranslator = {
  _timer: null,
  _lastQuery: "",

  hide() {
    document.getElementById("selection-translator")?.classList.add("hidden");
    this._lastQuery = "";
  },

  async handleSelection(ev) {
    if (!I18N.isZh()) return;
    if (ev && ev.target && ev.target.closest("#selection-translator")) return;

    const sel = window.getSelection();
    if (!sel || sel.isCollapsed || sel.rangeCount === 0) return;
    const raw = sel.toString().trim();
    if (!raw || raw.length > 60 || !/[\u4e00-\u9fff]/.test(raw)) return;

    const range = sel.getRangeAt(0);
    const rect = range.getBoundingClientRect();
    if (!rect || (rect.width === 0 && rect.height === 0)) return;

    const box = document.getElementById("selection-translator");
    if (!box) return;

    const popW = Math.min(340, window.innerWidth - 24);
    const left = Math.min(window.innerWidth - popW - 12, Math.max(12, rect.left + rect.width / 2 - popW / 2));
    const preferBelow = rect.bottom + 185 < window.innerHeight;
    const top = preferBelow ? rect.bottom + 10 : Math.max(12, rect.top - 175);

    box.style.left = `${left}px`;
    box.style.top = `${top}px`;
    box.classList.remove("hidden");
    box.innerHTML = `<div style="font-size:13px; color:var(--text-muted)">正在翻译 “${Components.esc(raw.slice(0, 18))}”...</div>`;

    try {
      const res = await API.translate(raw);
      const exact = res.exact;
      const segs = res.segments || [];

      if (exact) {
        box.innerHTML = `
          <div class="row-between">
            <div>
              <span style="font-family:var(--font-zh); font-size:24px; font-weight:700">${Components.esc(exact.hanzi)}</span>
              <span class="py-text" style="font-size:14px; margin-left:6px">${Components.renderTonePinyin(exact.pinyin)}</span>
            </div>
            <div class="row" style="gap:4px">
              <button type="button" class="btn btn-soft btn-icon" style="width:32px;height:32px;min-height:32px" data-speak-text="${Components.esc(exact.hanzi)}" title="朗读">${Icons.speaker}</button>
              <button type="button" class="btn btn-soft btn-icon" style="width:32px;height:32px;min-height:32px" id="sel-close-btn" title="关闭">✕</button>
            </div>
          </div>
          <div class="row" style="margin:5px 0">
            ${exact.han_viet ? `<span class="pill">${Components.esc(exact.han_viet)}</span>` : ""}
            ${exact.hsk ? `<span class="pill pill-primary">HSK ${exact.hsk}</span>` : ""}
          </div>
          <div style="font-size:14.5px; font-weight:700; color:var(--text-main)">${Components.esc(exact.vi || "—")}</div>
          <div style="margin-top:8px; display:flex; justify-content:flex-end">
            <button type="button" class="btn btn-secondary btn-sm" id="sel-save-note" style="min-height:30px; padding:3px 11px; font-size:12px">+ 记入生词本</button>
          </div>
        `;
      } else if (segs.length) {
        const rows = segs
          .map(
            (s) => `
            <div class="sel-seg-row">
              <div>
                <strong style="font-family:var(--font-zh); font-size:16px">${Components.esc(s.hanzi)}</strong>
                <span style="font-size:12px; color:var(--text-muted); margin-left:4px">${Components.esc(s.pinyin)}</span>
              </div>
              <span style="text-align:right; color:var(--text-main); font-weight:600">${Components.esc(s.vi)}</span>
            </div>`
          )
          .join("");
        box.innerHTML = `
          <div class="row-between">
            <strong style="font-family:var(--font-zh); font-size:16px">${Components.esc(res.query)}</strong>
            <div class="row" style="gap:4px">
              <button type="button" class="btn btn-soft btn-icon" style="width:30px;height:30px;min-height:30px" data-speak-text="${Components.esc(res.query)}" title="朗读">${Icons.speaker}</button>
              <button type="button" class="btn btn-soft btn-icon" style="width:30px;height:30px;min-height:30px" id="sel-close-btn" title="关闭">✕</button>
            </div>
          </div>
          <div class="sel-seg-list">${rows}</div>
          <div style="margin-top:8px; display:flex; justify-content:flex-end">
            <button type="button" class="btn btn-secondary btn-sm" id="sel-save-note" style="min-height:30px; padding:3px 11px; font-size:12px">+ 记入生词本</button>
          </div>
        `;
      } else {
        box.innerHTML = `<div style="font-size:13px; color:var(--text-muted)">未找到匹配词条。</div>`;
      }

      document.getElementById("sel-close-btn")?.addEventListener("click", () => this.hide());
      document.getElementById("sel-save-note")?.addEventListener("click", async () => {
        const target = exact || {
          hanzi: res.query,
          pinyin: segs.map((s) => s.pinyin).filter(Boolean).join(" "),
          han_viet: segs.map((s) => s.han_viet).filter(Boolean).join(" "),
          vi: segs.map((s) => s.vi).filter(Boolean).join(" / "),
        };
        await API.createNote({
          hanzi: target.hanzi,
          pinyin: target.pinyin || "",
          han_viet: target.han_viet || "",
          meaning_vi: target.vi || "",
          tag: "划词",
          add_to_srs: true,
        });
        toast(`✓ 已保存 “${target.hanzi}”`);
        this.hide();
      });
    } catch (_) {
      box.innerHTML = `<div style="font-size:13px; color:var(--danger)">翻译暂时不可用</div>`;
    }
  },

  init() {
    document.addEventListener("mouseup", (e) => {
      clearTimeout(this._timer);
      this._timer = setTimeout(() => this.handleSelection(e), 70);
    });
    document.addEventListener("touchend", (e) => {
      clearTimeout(this._timer);
      this._timer = setTimeout(() => this.handleSelection(e), 140);
    });
    document.addEventListener("mousedown", (e) => {
      if (!e.target.closest("#selection-translator")) this.hide();
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") this.hide();
    });
  },
};

SelectionTranslator.init();
