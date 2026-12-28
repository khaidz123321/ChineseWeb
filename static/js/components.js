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

  _extractContextWord(anchorEl, cleanChar) {
    if (!anchorEl || !anchorEl.classList || !anchorEl.classList.contains("tap-char") || cleanChar.length !== 1) {
      return { windowText: cleanChar, charPos: 0 };
    }
    const left = [];
    let cur = anchorEl.previousSibling;
    while (cur && left.length < 4 && cur.nodeType === 1 && cur.classList.contains("tap-char")) {
      left.unshift(cur.textContent || "");
      cur = cur.previousSibling;
    }
    const right = [];
    cur = anchorEl.nextSibling;
    while (cur && right.length < 4 && cur.nodeType === 1 && cur.classList.contains("tap-char")) {
      right.push(cur.textContent || "");
      cur = cur.nextSibling;
    }
    return { windowText: left.join("") + cleanChar + right.join(""), charPos: left.length };
  },

  inferUnitFromNode(node) {
    let el = node && node.nodeType === 1 ? node : (node && node.parentElement ? node.parentElement : null);
    while (el && el !== document.body) {
      if (el.dataset && el.dataset.unitNo) {
        const n = Number(el.dataset.unitNo);
        if (n >= 1 && n <= 10) return n;
      }
      if (el.matches && el.matches(".wb-acc, .wb-track-card, .speak-studio, .grammar-clean-card, .textbook-card, .kewen-qa-block, .cue-card-box, .card, .note-card")) {
        const head = el.querySelector(".wb-acc-kicker, .pill, .unit-meta-inline, .badge, .kewen-qa-kicker, .speak-select option:checked, h2, h3");
        const txt = ((head && head.textContent) || "") + " " + ((el.innerText || "").slice(0, 120));
        const m = txt.match(/(?:Bài|第)\s*(\d{1,2})\s*(?:课|\b)|\bB(\d{1,2})\s*[·•]/);
        if (m) {
          const n = Number(m[1] || m[2]);
          if (n >= 1 && n <= 10) return n;
        }
      }
      el = el.parentElement;
    }
    const hm = (window.location.hash || "").match(/^#unit\/(\d+)/);
    if (hm) {
      const n = Number(hm[1]);
      if (n >= 1 && n <= 10) return n;
    }
    if (typeof HSK4State !== "undefined") {
      const h = window.location.hash || "";
      if (h.startsWith("#skills/") && Number(HSK4State.skillUnitFilter) >= 1 && Number(HSK4State.skillUnitFilter) <= 10) {
        return Number(HSK4State.skillUnitFilter);
      }
      if (h.startsWith("#curriculum") && Number(HSK4State.grammarUnitFilter) >= 1 && Number(HSK4State.grammarUnitFilter) <= 10) {
        return Number(HSK4State.grammarUnitFilter);
      }
      if (h.startsWith("#review") && Number(HSK4State.cueUnitNo) >= 1 && Number(HSK4State.cueUnitNo) <= 10) {
        return Number(HSK4State.cueUnitNo);
      }
    }
    return 0;
  },

  async openDictPopover(queryText, anchorEl) {
    const activeSel = window.getSelection();
    if (activeSel && !activeSel.isCollapsed && activeSel.toString().trim().length > 0) return;

    const clean = String(queryText || "").replace(/[。！？，、,.!?\s]/g, "");
    if (!clean) return;
    const isZh = I18N.isZh();
    const detectedUnitNo = this.inferUnitFromNode(anchorEl);
    const pop = document.getElementById("dict-popover");
    pop.classList.remove("hidden");

    const rect = anchorEl.getBoundingClientRect();
    const top = Math.min(window.innerHeight - 280, Math.max(12, rect.bottom + 8));
    const left = Math.min(window.innerWidth - 355, Math.max(12, rect.left));
    pop.style.top = `${top}px`;
    pop.style.left = `${left}px`;
    pop.innerHTML = `<div style="color:var(--text-muted); font-size:13.5px">${isZh ? `正在查词 “${this.esc(clean)}”...` : `Đang tra “${this.esc(clean)}”...`}</div>`;

    try {
      let lookupTarget = clean;
      let coveringSeg = null;
      let singleCharFallback = null;
      if (clean.length === 1 && anchorEl?.classList?.contains("tap-char")) {
        const ctx = this._extractContextWord(anchorEl, clean);
        if (ctx.windowText.length > 1) {
          const ctxRes = await API.translate(ctx.windowText);
          let cursor = 0;
          for (const seg of (ctxRes.segments || [])) {
            const segLen = Array.from(seg.hanzi || "").length;
            if (cursor <= ctx.charPos && ctx.charPos < cursor + segLen) {
              if (segLen > 1 && seg.vi && seg.vi !== "—") {
                coveringSeg = seg;
                lookupTarget = seg.hanzi;
              }
              break;
            }
            cursor += segLen;
          }
          if (coveringSeg) {
            const scRes = await API.translate(clean);
            singleCharFallback = scRes.exact || (scRes.segments || [])[0] || null;
          }
        }
      }

      AudioEngine.speak(lookupTarget);
      const res = await API.dict(lookupTarget);
      const word = coveringSeg
        ? {
            hanzi: coveringSeg.hanzi,
            pinyin: coveringSeg.pinyin || "",
            tone_numbers: "",
            han_viet: coveringSeg.han_viet || "",
            meaning_vi: coveringSeg.vi || "",
            mnemonics: (res.matches && res.matches[0] && res.matches[0].hanzi === coveringSeg.hanzi ? res.matches[0].mnemonics : []) || [],
          }
        : (res.matches || [])[0];
      const part = res.particle;

      let saveCardPayload = null;
      let bodyHtml = "";
      if (word) {
        const mn = (word.mnemonics || [])[0];
        saveCardPayload = {
          hanzi: word.hanzi,
          pinyin: word.pinyin || "",
          han_viet: word.han_viet || "",
          meaning_vi: word.meaning_vi || "",
        };
        bodyHtml = `
          <div class="row-between" style="gap:8px">
            <div style="min-width:0">
              <span style="font-family:var(--font-zh); font-size:28px; font-weight:700">${this.esc(word.hanzi)}</span>
              <span class="py-text" style="margin-left:6px; font-size:14.5px">${this.renderTonePinyin(word.pinyin, word.tone_numbers)}</span>
            </div>
            <button type="button" class="btn btn-sm btn-soft" data-speak-text="${this.esc(word.hanzi)}">🔊</button>
          </div>
          <div style="font-size:15.5px; font-weight:700; margin:4px 0">${this.esc(word.meaning_vi)}</div>
          <div class="row" style="margin-bottom:6px; gap:6px; flex-wrap:wrap">
            ${word.han_viet ? `<span class="pill">${this.esc(word.han_viet)}</span>` : ""}
            ${word.han_viet_guessable ? `<span class="pill pill-sage">${isZh ? "汉越近音" : "Đoán được ✨"}</span>` : ""}
          </div>
          ${mn ? `<div style="font-size:12.5px; color:var(--text-muted); margin-bottom:6px">💡 ${this.esc(mn.content)}</div>` : ""}
          ${
            singleCharFallback && singleCharFallback.hanzi !== word.hanzi
              ? `<div class="pop-char-hint">${isZh ? `单字 “${this.esc(singleCharFallback.hanzi)}”` : `Chữ lẻ “${this.esc(singleCharFallback.hanzi)}”`}: ${this.esc(singleCharFallback.pinyin || "")} · ${this.esc(singleCharFallback.vi || "—")}
                   <button type="button" class="pop-mini-save" id="pop-save-single-char">+ ${isZh ? "加单字" : "Card chữ lẻ"}</button>
                 </div>`
              : ""
          }
        `;
      } else if (part) {
        saveCardPayload = {
          hanzi: part.hanzi,
          pinyin: part.pinyin || "",
          han_viet: "",
          meaning_vi: part.function_vi || "",
        };
        bodyHtml = `
          <div class="row-between">
            <span style="font-family:var(--font-zh); font-size:28px; font-weight:700">${this.esc(part.hanzi)}</span>
            <span class="pill pill-primary">${isZh ? "虚词" : "Trợ từ"}</span>
          </div>
          <p style="margin:6px 0 0; font-size:13.5px">${this.esc(part.function_vi)}</p>
        `;
      } else {
        saveCardPayload = { hanzi: lookupTarget, pinyin: "", han_viet: "", meaning_vi: "" };
        bodyHtml = `
          <div class="row-between">
            <span style="font-family:var(--font-zh); font-size:26px; font-weight:700">${this.esc(lookupTarget)}</span>
            <button type="button" class="btn btn-sm btn-soft" data-speak-text="${this.esc(lookupTarget)}">🔊</button>
          </div>
        `;
      }

      if (saveCardPayload && saveCardPayload.hanzi) {
        bodyHtml += `
          <div class="pop-actions-row">
            <button type="button" class="btn btn-primary btn-sm" id="pop-add-srs" style="min-height:32px; padding:4px 12px; font-size:12.5px">
              ${isZh ? "+ 加入复习卡片" : "+ Thêm vào Ôn tập (Card)"}
            </button>
            <button type="button" class="btn btn-soft btn-sm" id="pop-add-note" style="min-height:32px; padding:4px 10px; font-size:12px">
              ${isZh ? "+ 笔记" : "+ Ghi chú"}
            </button>
            <button type="button" class="btn btn-soft btn-sm" id="pop-open-cb" style="min-height:32px; padding:4px 10px; font-size:12px">
              ${isZh ? "🧩 拆解" : "🧩 Bộ thủ"}
            </button>
          </div>
        `;
      }

      pop.innerHTML = bodyHtml;

      const saveFn = async (payload, addSrs, btnEl, okLabel) => {
        if (!btnEl) return;
        btnEl.disabled = true;
        try {
          const out = await API.createNote({
            hanzi: payload.hanzi,
            pinyin: payload.pinyin,
            han_viet: payload.han_viet,
            meaning_vi: payload.meaning_vi,
            tag: isZh ? "课文" : "Bài khóa",
            unit_no: detectedUnitNo || 0,
            add_to_srs: addSrs,
          });
          const uSaved = Number((out.note && out.note.unit_no) || 0);
          const uTag = uSaved > 0 ? (isZh ? `（第${uSaved}课）` : ` (Bài ${uSaved})`) : "";
          if (out.already_in_srs && addSrs) {
            btnEl.textContent = isZh ? "✓ 已在复习卡中" : "✓ Đã có trong Ôn tập";
            btnEl.classList.remove("btn-primary");
            btnEl.classList.add("btn-sage");
            toast(isZh ? `“${payload.hanzi}” 已在复习卡片中${uTag}` : `“${payload.hanzi}” đã có trong Ôn tập${uTag}!`);
          } else {
            btnEl.textContent = okLabel;
            btnEl.classList.remove("btn-primary", "btn-soft");
            btnEl.classList.add("btn-sage");
            toast(addSrs ? (isZh ? `✓ 已加入复习卡 “${payload.hanzi}”${uTag}` : `✓ Đã thêm “${payload.hanzi}” vào Ôn tập${uTag}!`) : (isZh ? `✓ 已记入笔记 “${payload.hanzi}”${uTag}` : `✓ Đã lưu ghi chú “${payload.hanzi}”${uTag}!`));
          }
        } catch (err) {
          btnEl.disabled = false;
          toast(err.message || "Không thể lưu từ.");
        }
      };

      document.getElementById("pop-add-srs")?.addEventListener("click", (e) => {
        saveFn(saveCardPayload, true, e.currentTarget, isZh ? "✓ 已加入复习" : "✓ Đã thêm vào Ôn tập");
      });
      document.getElementById("pop-add-note")?.addEventListener("click", (e) => {
        saveFn(saveCardPayload, false, e.currentTarget, isZh ? "✓ 已存笔记" : "✓ Đã lưu ghi chú");
      });
      document.getElementById("pop-open-cb")?.addEventListener("click", () => {
        if (typeof HSK4 !== "undefined" && HSK4.openCharBreakdownModal && saveCardPayload) {
          this.closeDictPopover();
          HSK4.openCharBreakdownModal(saveCardPayload.hanzi, {
            pinyin: saveCardPayload.pinyin || "",
            meaning_vi: saveCardPayload.meaning_vi || "",
          });
        }
      });
      document.getElementById("pop-save-single-char")?.addEventListener("click", (e) => {
        if (!singleCharFallback) return;
        saveFn({
          hanzi: singleCharFallback.hanzi,
          pinyin: singleCharFallback.pinyin || "",
          han_viet: singleCharFallback.han_viet || "",
          meaning_vi: singleCharFallback.vi || "",
        }, true, e.currentTarget, isZh ? "✓ 已加" : "✓ Đã thêm");
      });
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
  _lastUnitNo: 0,

  hide() {
    document.getElementById("selection-translator")?.classList.add("hidden");
    this._lastQuery = "";
    this._lastUnitNo = 0;
  },

  async handleSelection(ev) {
    if (ev && ev.target && (ev.target.closest("#selection-translator") || ev.target.closest("#dict-popover"))) return;

    const sel = window.getSelection();
    if (!sel || sel.isCollapsed || sel.rangeCount === 0) return;
    const raw = sel.toString().trim();
    if (!raw || raw.length > 160 || !/[\u4e00-\u9fff]/.test(raw)) return;
    if (raw === this._lastQuery && !document.getElementById("selection-translator")?.classList.contains("hidden")) return;
    this._lastQuery = raw;

    // Close single-char tap popover so popups never overlap
    Components.closeDictPopover();

    const range = sel.getRangeAt(0);
    // Capture lesson number DIRECTLY from the highlighted DOM element (works even on "Tất cả 10 bài"!)
    this._lastUnitNo = Components.inferUnitFromNode(range.commonAncestorContainer || sel.anchorNode);
    const rect = range.getBoundingClientRect();
    if (!rect || (rect.width === 0 && rect.height === 0)) return;

    const box = document.getElementById("selection-translator");
    if (!box) return;

    const isZh = I18N.isZh();
    const popW = Math.min(390, window.innerWidth - 24);
    const left = Math.min(window.innerWidth - popW - 12, Math.max(12, rect.left + rect.width / 2 - popW / 2));
    const preferBelow = rect.bottom + 240 < window.innerHeight;
    const top = preferBelow ? rect.bottom + 10 : Math.max(12, rect.top - 220);

    box.style.left = `${left}px`;
    box.style.top = `${top}px`;
    box.classList.remove("hidden");
    box.innerHTML = `<div style="font-size:13px; color:var(--text-muted)">${isZh ? `正在翻译 “${Components.esc(raw.slice(0, 22))}”…` : `Đang dịch “${Components.esc(raw.slice(0, 22))}”…`}</div>`;

    try {
      const res = await API.translate(raw);
      const exact = res.exact;
      const segs = res.segments || [];
      const phrasePy = res.phrase_pinyin || segs.map((s) => s.pinyin).filter(Boolean).join(" ");
      const phraseHv = res.phrase_han_viet || segs.map((s) => s.han_viet).filter(Boolean).join(" ");
      const phraseVi = res.phrase_vi || segs.map((s) => s.vi).filter((v) => v && v !== "—").join(" ");
      const gTransUrl = `https://translate.google.com/?sl=zh-CN&tl=vi&text=${encodeURIComponent(res.query || raw)}&op=translate`;

      if (exact) {
        box.innerHTML = `
          <div class="row-between" style="gap:6px">
            <div style="min-width:0">
              <span style="font-family:var(--font-zh); font-size:24px; font-weight:700">${Components.esc(exact.hanzi)}</span>
              <span class="py-text" style="font-size:14px; margin-left:6px">${Components.renderTonePinyin(exact.pinyin)}</span>
            </div>
            <div class="row" style="gap:4px; flex-shrink:0">
              <button type="button" class="btn btn-soft btn-icon" style="width:30px;height:30px;min-height:30px" data-speak-text="${Components.esc(exact.hanzi)}" title="${isZh ? "朗读" : "Nghe"}">${Icons.speaker}</button>
              <button type="button" class="btn btn-soft btn-icon" style="width:30px;height:30px;min-height:30px" id="sel-close-btn" title="${isZh ? "关闭" : "Đóng"}">✕</button>
            </div>
          </div>
          <div class="row" style="margin:5px 0; gap:6px; flex-wrap:wrap">
            ${exact.han_viet ? `<span class="pill">${Components.esc(exact.han_viet)}</span>` : ""}
            ${exact.hsk ? `<span class="pill pill-primary">HSK ${exact.hsk}</span>` : ""}
          </div>
          <div style="font-size:14.5px; font-weight:700; color:var(--text-main); line-height:1.45">${Components.esc(exact.vi || "—")}</div>
          <div class="pop-actions-row">
            <button type="button" class="btn btn-primary btn-sm" id="sel-save-srs" style="min-height:30px; padding:3px 11px; font-size:12px">${isZh ? "+ 加入复习卡片" : "+ Thêm Card Ôn tập"}</button>
            <button type="button" class="btn btn-soft btn-sm" id="sel-save-note" style="min-height:30px; padding:3px 10px; font-size:12px">${isZh ? "+ 笔记" : "+ Ghi chú"}</button>
            <a href="${gTransUrl}" target="_blank" rel="noopener noreferrer" class="sel-ext-link">${isZh ? "谷歌翻译 ↗" : "Google Dịch ↗"}</a>
          </div>
        `;
      } else if (segs.length) {
        const rows = segs
          .map(
            (s, si) => `
            <div class="sel-seg-row">
              <div style="min-width:0; flex:1">
                <strong style="font-family:var(--font-zh); font-size:15.5px">${Components.esc(s.hanzi)}</strong>
                ${s.pinyin ? `<span style="font-size:11.5px; color:var(--text-muted); margin-left:4px">${Components.esc(s.pinyin)}</span>` : ""}
              </div>
              <span style="text-align:right; color:var(--text-main); font-weight:600; max-width:52%; line-height:1.35">${Components.esc(s.vi)}</span>
              ${s.vi && s.vi !== "—" ? `<button type="button" class="pop-mini-save" data-sel-seg-srs="${si}" title="${isZh ? "加入复习卡" : "Thêm từ này vào Ôn tập"}">+</button>` : ""}
            </div>`
          )
          .join("");
        box.innerHTML = `
          <div class="row-between" style="gap:6px">
            <strong style="font-family:var(--font-zh); font-size:16px; line-height:1.4; min-width:0">${Components.esc(res.query)}</strong>
            <div class="row" style="gap:4px; flex-shrink:0">
              <button type="button" class="btn btn-soft btn-icon" style="width:30px;height:30px;min-height:30px" data-speak-text="${Components.esc(res.query)}" title="${isZh ? "朗读" : "Nghe"}">${Icons.speaker}</button>
              <button type="button" class="btn btn-soft btn-icon" style="width:30px;height:30px;min-height:30px" id="sel-close-btn" title="${isZh ? "关闭" : "Đóng"}">✕</button>
            </div>
          </div>
          <div class="sel-phrase-summary">
            ${phrasePy ? `<div class="py-text" style="font-size:12.5px; margin-bottom:2px">${Components.esc(phrasePy)}</div>` : ""}
            <div style="font-size:13.5px; font-weight:700; color:var(--text-main); line-height:1.45">${Components.esc(phraseVi || "—")}</div>
            ${phraseHv ? `<div style="font-size:11.5px; color:var(--text-muted); margin-top:2px">${isZh ? "汉越音：" : "Hán Việt: "}${Components.esc(phraseHv)}</div>` : ""}
          </div>
          <div class="sel-seg-list">${rows}</div>
          <div class="pop-actions-row">
            <button type="button" class="btn btn-primary btn-sm" id="sel-save-srs" style="min-height:30px; padding:3px 11px; font-size:12px">${isZh ? "+ 整句加入复习" : "+ Thêm cả cụm vào Ôn tập"}</button>
            <button type="button" class="btn btn-soft btn-sm" id="sel-save-note" style="min-height:30px; padding:3px 10px; font-size:12px">${isZh ? "+ 笔记" : "+ Ghi chú"}</button>
            <a href="${gTransUrl}" target="_blank" rel="noopener noreferrer" class="sel-ext-link">${isZh ? "谷歌翻译 ↗" : "Google Dịch ↗"}</a>
          </div>
        `;
      } else {
        box.innerHTML = `<div style="font-size:13px; color:var(--text-muted)">${isZh ? "未找到匹配词条。" : "Không tìm thấy từ phù hợp."}</div>`;
      }

      document.getElementById("sel-close-btn")?.addEventListener("click", () => this.hide());

      const target = exact || {
        hanzi: res.query,
        pinyin: phrasePy,
        han_viet: phraseHv,
        vi: phraseVi,
      };
      const saveTarget = async (item, addSrs, btnEl) => {
        if (btnEl) btnEl.disabled = true;
        try {
          const out = await API.createNote({
            hanzi: item.hanzi,
            pinyin: item.pinyin || "",
            han_viet: item.han_viet || "",
            meaning_vi: item.vi || "",
            tag: isZh ? "划词" : "Bôi đen",
            unit_no: this._lastUnitNo || 0,
            add_to_srs: addSrs,
          });
          const uSaved = Number((out.note && out.note.unit_no) || 0);
          const uTag = uSaved > 0 ? (isZh ? `（第${uSaved}课）` : ` (Bài ${uSaved})`) : "";
          if (btnEl) {
            btnEl.textContent = out.already_in_srs && addSrs ? (isZh ? "✓ 已在卡包" : "✓ Đã có") : "✓";
            btnEl.classList.add("btn-sage");
            btnEl.classList.remove("btn-primary");
          }
          toast(
            addSrs
              ? (out.already_in_srs
                ? (isZh ? `“${item.hanzi}” 已在复习卡片中${uTag}` : `“${item.hanzi}” đã có trong Ôn tập${uTag}!`)
                : (isZh ? `✓ 已加入复习卡片 “${item.hanzi}”${uTag}` : `✓ Đã thêm “${item.hanzi}” vào Ôn tập${uTag}!`))
              : (isZh ? `✓ 已记入笔记 “${item.hanzi}”${uTag}` : `✓ Đã lưu ghi chú “${item.hanzi}”${uTag}!`)
          );
          if (addSrs && !btnEl?.dataset?.selSegSrs) this.hide();
        } catch (err) {
          if (btnEl) btnEl.disabled = false;
          toast(err.message || "Không thể lưu.");
        }
      };

      document.getElementById("sel-save-srs")?.addEventListener("click", (e) => saveTarget(target, true, e.currentTarget));
      document.getElementById("sel-save-note")?.addEventListener("click", (e) => saveTarget(target, false, e.currentTarget));
      box.querySelectorAll("[data-sel-seg-srs]").forEach((b) => {
        b.addEventListener("click", () => {
          const s = segs[Number(b.dataset.selSegSrs)];
          if (s) saveTarget(s, true, b);
        });
      });
    } catch (_) {
      box.innerHTML = `<div style="font-size:13px; color:var(--danger)">${isZh ? "翻译暂时不可用" : "Không thể dịch lúc này."}</div>`;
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
