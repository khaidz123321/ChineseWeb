/* Static GitHub Pages Adapter for HánXuôi
   Activates ONLY in static builds (when <meta name="hanxuoi-static" content="1"> is present).
   Replays all /api/* routes from ./static/data/bundle.json + localStorage persistence,
   including Highlight-to-Translate, Personal Notes, SM-2 SRS, 120 4-skill chapter drills,
   and the full Fair 4-Criterion Speaking & Writing (Sentence + 田字格) Rubrics! */

(function () {
  const isStatic = !!document.querySelector('meta[name="hanxuoi-static"]');
  if (!isStatic) return;

  const STORAGE_KEY = "hanxuoi_pages_state_v1";
  let bundlePromise = null;

  function loadBundle() {
    if (!bundlePromise) {
      bundlePromise = fetch("./static/data/bundle.json?v=58")
        .then((r) => {
          if (!r.ok) throw new Error("Không tải được dữ liệu tĩnh HánXuôi.");
          return r.json();
        });
    }
    return bundlePromise;
  }

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) return JSON.parse(raw);
    } catch (_) {}
    return {
      user: null,
      notes: [],
      nextNoteId: 100,
      skillDoneIds: {}, // item_id -> score
      skillAttempts: [], // {skill, item_id, score, is_correct}
      srsCards: [], // custom added hsk_vocab / note cards
      srsCompletedIds: {},
      lessonProgress: {},
      speechScores: [],
    };
  }

  function saveState(st) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(st));
    } catch (_) {}
  }

  function cleanZh(s) {
    return String(s || "").replace(/[^\u4e00-\u9fff]/g, "");
  }

  function scoreToGrade(score) {
    if (score >= 90) return { code: "A+", label_vi: "Xuất sắc", label_zh: "优秀" };
    if (score >= 80) return { code: "A", label_vi: "Giỏi", label_zh: "良好" };
    if (score >= 70) return { code: "B", label_vi: "Đạt chuẩn HSK 4", label_zh: "达标" };
    if (score >= 55) return { code: "C", label_vi: "Cần luyện thêm", label_zh: "继续加油" };
    return { code: "D", label_vi: "Thử lại nhé", label_zh: "再试一次" };
  }

  const TONE_MAP = {
    "ā": ["a", 1], "á": ["a", 2], "ǎ": ["a", 3], "à": ["a", 4],
    "ē": ["e", 1], "é": ["e", 2], "ě": ["e", 3], "è": ["e", 4],
    "ī": ["i", 1], "í": ["i", 2], "ǐ": ["i", 3], "ì": ["i", 4],
    "ō": ["o", 1], "ó": ["o", 2], "ǒ": ["o", 3], "ò": ["o", 4],
    "ū": ["u", 1], "ú": ["u", 2], "ǔ": ["u", 3], "ù": ["u", 4],
    "ǖ": ["v", 1], "ǘ": ["v", 2], "ǚ": ["v", 3], "ǜ": ["v", 4], "ü": ["v", 5],
  };

  function parsePy(raw) {
    const s = String(raw || "").trim().toLowerCase();
    let base = "", tone = 5;
    for (const ch of s) {
      if (TONE_MAP[ch]) { base += TONE_MAP[ch][0]; if (TONE_MAP[ch][1] !== 5) tone = TONE_MAP[ch][1]; }
      else if (ch >= "a" && ch <= "z") base += ch;
      else if (ch >= "1" && ch <= "5") tone = Number(ch);
    }
    return [base, tone];
  }

  const HSK4_CONNS = [
    ["不仅", "而且"], ["不但", "而且"], ["虽然", "但是"], ["因为", "所以"],
    ["只要", "就"], ["只有", "才"], ["即使", "也"], ["无论", "都"],
    ["与其", "不如"], ["如果", "就"], ["既然", "就"],
  ];

  function shortViGloss(raw) {
    if (!raw || raw === "—") return "";
    const part = String(raw).split(/[;；/]/)[0].trim();
    if (part.startsWith("(") && part.includes(")")) return "";
    return part.replace(/\([^)]*\)/g, "").trim();
  }

  function translateSelection(q, dictMap) {
    const stripped = String(q || "").trim().replace(/^[，。！？、：；“”"'（）()《》【】★\-\s]+|[，。！？、：；“”"'（）()《》【】★\-\s]+$/g, "");
    if (!stripped) return { query: "", exact: null, segments: [], phrase_pinyin: "", phrase_han_viet: "", phrase_vi: "" };
    if (dictMap[stripped]) {
      const h = dictMap[stripped];
      const exact = { hanzi: stripped, pinyin: h.p || "", han_viet: h.hv || "", vi: h.vi || "" };
      return {
        query: stripped, exact, segments: [exact],
        phrase_pinyin: exact.pinyin, phrase_han_viet: exact.han_viet, phrase_vi: exact.vi,
      };
    }
    const segments = [];
    let i = 0;
    while (i < stripped.length && segments.length < 32) {
      const ch = stripped[i];
      if (!/[\u4e00-\u9fff]/.test(ch)) { i++; continue; }
      let hit = null;
      for (let len = Math.min(6, stripped.length - i); len > 0; len--) {
        const sub = stripped.slice(i, i + len);
        if (dictMap[sub]) {
          const d = dictMap[sub];
          hit = { hanzi: sub, pinyin: d.p || "", han_viet: d.hv || "", vi: d.vi || "" };
          i += len;
          break;
        }
      }
      if (hit) segments.push(hit);
      else { segments.push({ hanzi: ch, pinyin: "", han_viet: "", vi: "—" }); i++; }
    }
    const phrase_pinyin = segments.map((s) => s.pinyin).filter(Boolean).join(" ");
    const phrase_han_viet = segments.map((s) => s.han_viet).filter(Boolean).join(" ");
    const phrase_vi = segments.map((s) => shortViGloss(s.vi)).filter(Boolean).join(" ");
    return { query: stripped, exact: null, segments, phrase_pinyin, phrase_han_viet, phrase_vi };
  }

  function scoreSpeechLocal(body, dictMap) {
    const mode = body.mode || "repeat";
    const pitchBase = Math.max(48, Math.min(98, Number(body.pitch_score ?? 82)));
    const rec = cleanZh(body.recognized_text || "");
    const dur = Number(body.duration_ms || 0);

    if (mode === "qa") {
      const kws = (body.keywords || []).map((k) => cleanZh(String(k).replace(/\([^)]*\)/g, ""))).filter(Boolean);
      const hits = kws.filter((k) => rec.includes(k));
      const conns = HSK4_CONNS.filter(([a, b]) => rec.includes(a) && rec.includes(b)).map(([a, b]) => `${a}……${b}`);
      const contentScore = rec ? Math.min(100, 66 + hits.length * 14 + conns.length * 8) : 78;
      const lenScore = !rec ? 78 : (rec.length >= 16 ? 96 : rec.length >= 10 ? 86 : rec.length >= 6 ? 74 : 56);
      const fluScore = Math.round(0.55 * pitchBase + 0.45 * lenScore);
      const total = Math.max(35, Math.min(100, Math.round(0.35 * contentScore + 0.25 * lenScore + 0.2 * pitchBase + 0.2 * fluScore)));
      return {
        total_score: total, grade: scoreToGrade(total), passed: total >= 70,
        pronunciation_score: contentScore, tone_score: pitchBase, completeness_score: lenScore, fluency_score: fluScore,
        char_scores: Array.from(rec).slice(0, 16).map((c) => ({ char: c, pinyin: (dictMap[c] && dictMap[c].p) || "", score: Math.max(78, total), status: "good" })),
        rubric: [
          { key: "content", label_vi: "Từ khóa & Ý chính", label_zh: "主题关键词", score: contentScore, weight: 35 },
          { key: "length", label_vi: "Độ phát triển ý", label_zh: "表达完整度", score: lenScore, weight: 25 },
          { key: "tones", label_vi: "Thanh điệu & Ngữ điệu", label_zh: "声调语调", score: pitchBase, weight: 20 },
          { key: "fluency", label_vi: "Trôi chảy tự nhiên", label_zh: "表达流利度", score: fluScore, weight: 20 },
        ],
        advice_vi: total >= 80 ? "Câu trả lời mở rất tự nhiên và đúng trọng tâm!" : "Khởi đầu tốt rồi! Hãy thử nói thêm 1–2 câu có từ khóa gợi ý nhé.",
        advice_zh: total >= 80 ? "开放回答非常自然切题！" : "开口很棒！试着多展开一两句并用上主题词！",
        tips_vi: hits.length ? [`Bạn đã dùng tự nhiên từ khóa: ${hits.join(", ")}.`] : [],
        tips_zh: hits.length ? [`自然用上了关键词：${hits.join("、")}。`] : [],
      };
    }

    const tChars = Array.from(cleanZh(body.target_hanzi || ""));
    const rChars = Array.from(rec);
    const charScores = [];
    let good = 0, warn = 0;
    const pool = [...rChars];
    tChars.forEach((tch, idx) => {
      const tPy = (dictMap[tch] && dictMap[tch].p) || "";
      if (rChars.length) {
        const eqIdx = pool.indexOf(tch);
        if (eqIdx !== -1) {
          pool.splice(eqIdx, 1); good++;
          charScores.push({ char: tch, pinyin: tPy, score: Math.min(98, Math.round(0.75 * 96 + 0.25 * pitchBase)), status: "good" });
        } else {
          const [tb, tt] = parsePy(tPy);
          const homoIdx = pool.findIndex((rc) => {
            const [rb, rt] = parsePy((dictMap[rc] && dictMap[rc].p) || "");
            return rb && rb === tb && (rt === tt || rt === 5 || tt === 5);
          });
          const toneIdx = homoIdx === -1 ? pool.findIndex((rc) => parsePy((dictMap[rc] && dictMap[rc].p) || "")[0] === tb && tb) : -1;
          if (homoIdx !== -1) {
            pool.splice(homoIdx, 1); good++;
            charScores.push({ char: tch, pinyin: tPy, score: 92, status: "good" });
          } else if (toneIdx !== -1) {
            pool.splice(toneIdx, 1); warn++;
            charScores.push({ char: tch, pinyin: tPy, score: 78, status: "warn" });
          } else {
            charScores.push({ char: tch, pinyin: tPy, score: 46, status: "error" });
          }
        }
      } else {
        const s = Math.max(66, Math.min(94, pitchBase + ((idx * 5) % 9 - 4)));
        const st = s >= 76 ? "good" : "warn";
        if (st === "good") good++; else warn++;
        charScores.push({ char: tch, pinyin: tPy, score: s, status: st });
      }
    });
    const pron = charScores.length ? Math.round(charScores.reduce((a, c) => a + c.score, 0) / charScores.length) : 85;
    const rawCov = tChars.length ? (good + 0.78 * warn) / tChars.length : 0.85;
    const comp = mode === "monologue"
      ? (rawCov >= 0.88 ? 100 : Math.min(98, Math.round((rawCov / 0.8) * 94)))
      : (tChars.length ? Math.min(100, Math.round(((good + 0.75 * warn) / tChars.length) * 100)) : 85);
    const cps = dur >= 400 && (rChars.length || tChars.length) ? Number(((rChars.length || tChars.length) / (dur / 1000)).toFixed(2)) : 0;
    const flu = Math.round(0.55 * pitchBase + 0.45 * comp);
    const total = mode === "monologue"
      ? Math.max(30, Math.min(100, Math.round(0.3 * pron + 0.25 * comp + 0.25 * pitchBase + 0.2 * flu)))
      : Math.max(30, Math.min(100, Math.round(0.35 * pron + 0.25 * pitchBase + 0.2 * comp + 0.2 * flu)));
    return {
      total_score: total, grade: scoreToGrade(total), passed: total >= 70,
      pronunciation_score: pron, tone_score: pitchBase, completeness_score: comp, fluency_score: flu, pace_cps: cps,
      char_scores: charScores.slice(0, 28),
      rubric: mode === "monologue"
        ? [
            { key: "pronunciation", label_vi: "Phát âm & Chính xác", label_zh: "正音准确度", score: pron, weight: 30 },
            { key: "completeness", label_vi: "Độ đầy đủ đoạn đọc", label_zh: "朗读完整度", score: comp, weight: 25 },
            { key: "intonation", label_vi: "Ngắt nghỉ & Ngữ điệu", label_zh: "停顿与语调", score: pitchBase, weight: 25 },
            { key: "fluency", label_vi: "Nhịp điệu & Trôi chảy", label_zh: "流畅与节奏", score: flu, weight: 20 },
          ]
        : [
            { key: "pronunciation", label_vi: "Phát âm & Khớp âm", label_zh: "发音准确度", score: pron, weight: 35 },
            { key: "tones", label_vi: "Thanh điệu & Cao độ", label_zh: "声调与音高", score: pitchBase, weight: 25 },
            { key: "completeness", label_vi: "Độ đầy đủ câu", label_zh: "内容完整度", score: comp, weight: 20 },
            { key: "fluency", label_vi: "Trôi chảy & Nhịp", label_zh: "流利与语速", score: flu, weight: 20 },
          ],
      advice_vi: total >= 85 ? (mode === "monologue" ? "Tuyệt vời! Bạn đọc đoạn văn trôi chảy và ngắt nghỉ rất tự nhiên!" : "Xuất sắc! Phát âm rõ chữ và thanh điệu rất tự nhiên!") : total >= 70 ? "Khá tốt rồi! Chỉnh nhẹ vài chữ màu vàng/đỏ là lên 90+ ngay." : "Cố lên nhé! Nghe mẫu chậm 0.75x rồi đọc từng cụm ngắn nha.",
      advice_zh: total >= 85 ? (mode === "monologue" ? "非常出色！整段朗读流畅自然、停顿得当！" : "非常棒！吐字清晰、声调自然流畅！") : total >= 70 ? "很不错！微调一下标黄或标红的字就能拿 90+！" : "继续加油！用 0.75x 慢速跟读一遍会进步很快！",
      tips_vi: [], tips_zh: [],
    };
  }

  function scoreWritingLocal(body, dictMap) {
    if (body.kind === "stroke_order") {
      const tot = Math.max(1, Number(body.total_strokes || 1));
      const comp = Math.max(0, Math.min(tot, Number(body.completed_strokes || 0)));
      const oErr = Math.max(0, Number(body.order_errors || 0));
      const dErr = Math.max(0, Number(body.direction_errors || 0));
      const hints = Math.max(0, Number(body.hint_uses || 0));
      const extra = Math.max(0, Number(body.extra_strokes || 0));
      const shortC = Math.max(0, Number(body.short_strokes || 0));
      const hz = body.hanzi || "";
      if (comp === 0 && shortC === 0 && extra === 0) {
        return {
          total_score: 0, grade: scoreToGrade(0), passed: false,
          rubric: [
            { key: "order", label_vi: "Đúng thứ tự nét", label_zh: "笔顺准确", score: 0, weight: 35 },
            { key: "direction", label_vi: "Đúng hướng viết", label_zh: "运笔方向", score: 0, weight: 30 },
            { key: "shape", label_vi: "Độ khớp hình & Đủ nét", label_zh: "字形贴合", score: 0, weight: 20 },
            { key: "completion", label_vi: "Hoàn thiện cả chữ", label_zh: "完整书写", score: 0, weight: 15 },
          ],
          advice_vi: `Ô viết đang trống — hãy tự viết chữ “${hz}” vào khung 田字格 rồi bấm Chấm điểm nhé!`,
          advice_zh: `画布还是空的，请在田字格内自由写出“${hz}”字后再评分！`,
          tips_vi: [], tips_zh: [],
        };
      }
      let orderS = oErr === 0 ? 100 : oErr === 1 ? 74 : oErr === 2 ? 52 : Math.max(10, 100 - oErr * 24);
      let dirS = dErr === 0 ? 100 : dErr === 1 ? 72 : dErr === 2 ? 48 : Math.max(10, 100 - dErr * 24);
      const shapeAcc = Math.max(0.05, Math.min(1, Number(body.shape_accuracy ?? 0.75)));
      const shapeS = Math.max(0, Math.min(100, Math.round(shapeAcc * 100) - Math.min(28, extra * 9) - Math.min(24, shortC * 12)));
      const compRatio = comp / tot;
      const compS = Math.max(0, Math.min(100, Math.round(compRatio * 100) - Math.min(12, hints * 4)));
      if (comp === 0) { orderS = Math.min(orderS, 25); dirS = Math.min(dirS, 25); }
      let total = Math.round(0.35 * orderS + 0.3 * dirS + 0.2 * shapeS + 0.15 * compS);
      if (compRatio < 0.65) total = Math.min(total, 45);
      else if (comp < tot) total = Math.min(total, compRatio < 0.85 ? 62 : 66);
      if (oErr >= 2) total = Math.min(total, 58);
      if (dErr >= 2) total = Math.min(total, 58);
      if (shapeAcc < 0.45 || shortC >= 2) total = Math.min(total, 48);
      if (extra >= 3) total = Math.min(total, 60);
      total = Math.max(10, Math.min(100, total));
      const tipsVi = [], tipsZh = [];
      if (comp < tot) { tipsVi.push(`Mới hoàn thành ${comp}/${tot} nét — thiếu nét sẽ không thể qua bài.`); tipsZh.push(`仅完成 ${comp}/${tot} 笔 — 漏笔会影响达标分数。`); }
      if (shortC > 0) { tipsVi.push(`Phát hiện ${shortC} nét mới gạch ngắn ở đầu, chưa kéo hết nét.`); tipsZh.push(`检测到 ${shortC} 笔过短未写完整。`); }
      if (oErr > 0) { tipsVi.push(`Sai thứ tự ${oErr} lần.`); tipsZh.push(`有 ${oErr} 处笔顺错误。`); }
      if (dErr > 0) { tipsVi.push(`Ngược hướng ${dErr} nét.`); tipsZh.push(`有 ${dErr} 笔运笔方向相反。`); }
      if (extra > 0) { tipsVi.push(`Phát hiện ${extra} nét thừa hoặc lệch xa khỏi khung chữ mẫu.`); tipsZh.push(`检测到 ${extra} 笔多余或偏离字形。`); }
      return {
        total_score: total, grade: scoreToGrade(total), passed: total >= 70, stroke_count: comp,
        rubric: [
          { key: "order", label_vi: "Đúng thứ tự nét", label_zh: "笔顺准确", score: orderS, weight: 35 },
          { key: "direction", label_vi: "Đúng hướng viết", label_zh: "运笔方向", score: dirS, weight: 30 },
          { key: "shape", label_vi: "Độ khớp hình & Đủ nét", label_zh: "字形贴合", score: shapeS, weight: 20 },
          { key: "completion", label_vi: "Hoàn thiện cả chữ", label_zh: "完整书写", score: compS, weight: 15 },
        ],
        advice_vi: total >= 88 ? `Xuất sắc! Chữ “${hz}” viết tự do chuẩn thứ tự và hướng nét!` : total >= 70 ? `Đạt yêu cầu cho chữ “${hz}”! Chỉnh nhẹ vài chi tiết bên trên là lên 90+.` : `Chưa đạt (${total}/100): cần viết đủ ${tot} nét đúng thứ tự & hướng. Bấm “Xem mẫu bút thuận” để xem lại nét chạy chậm nhé!`,
        advice_zh: total >= 88 ? `太棒了！“${hz}”字自由书写依然笔顺规范！` : total >= 70 ? `“${hz}”字已达标！` : `未达标（${total}/100）：请按正确笔顺与方向写满 ${tot} 笔！`,
        tips_vi: tipsVi, tips_zh: tipsZh,
      };
    }
    if (body.kind === "handwriting") {
      const ink = Number(body.user_ink_pixels || 0);
      const strokes = Number(body.stroke_count || 0);
      const hz = body.hanzi || "";
      if (ink < 90 || strokes <= 0) {
        return {
          total_score: 0, grade: scoreToGrade(0), passed: false,
          rubric: [
            { key: "coverage", label_vi: "Độ đầy đủ nét", label_zh: "笔画完整", score: 0, weight: 35 },
            { key: "precision", label_vi: "Độ khớp hình chữ", label_zh: "字形贴合", score: 0, weight: 30 },
            { key: "balance", label_vi: "Cân đối ô 田字格", label_zh: "结构居中", score: 0, weight: 20 },
            { key: "strokes", label_vi: "Nhịp nét viết", label_zh: "运笔规范", score: 0, weight: 15 },
          ],
          advice_vi: "Ô viết đang trống — hãy tô theo chữ mẫu mờ rồi bấm Chấm điểm nhé!",
          advice_zh: "画布还是空的哦，请先在田字格里描红再点击评分！",
          tips_vi: [], tips_zh: [],
        };
      }
      const cov = Math.max(0, Math.min(1, Number(body.coverage_ratio || 0)));
      const prec = Math.max(0, Math.min(1, Number(body.precision_ratio || 0)));
      const off = Math.max(0, Math.min(1, Number(body.center_offset_ratio || 0.5)));
      const sz = Math.max(0.05, Math.min(3, Number(body.size_ratio || 1)));
      const covS = cov > 0.05 ? Math.min(100, Math.round((cov / 0.76) * 96)) : 10;
      const precS = prec > 0.05 ? Math.min(100, Math.round((prec / 0.78) * 96)) : 10;
      const balS = Math.round(0.6 * Math.max(35, Math.min(100, Math.round(100 - off * 145))) + 0.4 * (sz >= 0.65 && sz <= 1.38 ? 96 : 74));
      const strS = strokes >= 3 ? 95 : strokes === 2 ? 80 : 58;
      let total = Math.round(0.35 * covS + 0.3 * precS + 0.2 * balS + 0.15 * strS);
      if (prec < 0.35 || cov < 0.25) total = Math.min(total, 58);
      total = Math.max(15, Math.min(100, total));
      return {
        total_score: total, grade: scoreToGrade(total), passed: total >= 70, stroke_count: strokes,
        rubric: [
          { key: "coverage", label_vi: "Độ đầy đủ nét", label_zh: "笔画完整", score: covS, weight: 35 },
          { key: "precision", label_vi: "Độ khớp hình chữ", label_zh: "字形贴合", score: precS, weight: 30 },
          { key: "balance", label_vi: "Cân đối ô 田字格", label_zh: "结构居中", score: balS, weight: 20 },
          { key: "strokes", label_vi: "Nhịp nét viết", label_zh: "运笔规范", score: strS, weight: 15 },
        ],
        advice_vi: total >= 85 ? `Chữ “${hz}” viết rất đẹp và cân đối!` : total >= 70 ? `Khá gọn gàng rồi! Tô thêm 1 lượt nữa là xuất sắc!` : `Thử viết lại chữ “${hz}” chậm hơn bám theo nét mờ nhé!`,
        advice_zh: total >= 85 ? `“${hz}”字写得非常工整端正！` : total >= 70 ? `“${hz}”字结构清晰达标！` : `试着慢一点照着“${hz}”的描红把每一笔写完整哦！`,
        tips_vi: [], tips_zh: [],
      };
    }

    const raw = String(body.text || "").trim();
    const zh = cleanZh(raw);
    const kw = cleanZh(body.keyword || "");
    if (!zh.length) {
      return {
        total_score: 0, grade: scoreToGrade(0), passed: false, detected_patterns: [],
        rubric: [
          { key: "keyword", label_vi: "Từ khóa trọng tâm", label_zh: "重点词语使用", score: 0, weight: 30 },
          { key: "grammar", label_vi: "Cấu trúc & Ngữ pháp", label_zh: "语法与句式", score: 0, weight: 30 },
          { key: "vocab", label_vi: "Từ vựng & Biểu đạt", label_zh: "词汇丰富度", score: 0, weight: 25 },
          { key: "mechanics", label_vi: "Trình bày & Dấu câu", label_zh: "书写与标点", score: 0, weight: 15 },
        ],
        strengths_vi: [], strengths_zh: [], improvements_vi: ["Hãy gõ một câu tiếng Trung hoàn chỉnh có chứa từ khóa nhé!"], improvements_zh: ["请输入包含重点词语的完整句子！"],
        advice_vi: "Chưa có chữ Hán nào — hãy đặt 1 câu từ 6 chữ trở lên nhé.", advice_zh: "还没有输入汉字哦，请试着用重点词语造句吧。",
      };
    }
    const exactKw = kw && zh.includes(kw);
    const sepKw = !exactKw && kw.length === 2 && new RegExp(`${kw[0]}[\\u4e00-\\u9fff]{1,4}${kw[1]}`).test(zh);
    const kwS = exactKw ? 100 : sepKw ? 95 : 15;
    const patterns = HSK4_CONNS.filter(([a, b]) => zh.includes(a) && zh.includes(b)).map(([a, b]) => `${a}……${b}`);
    if (zh.includes("把") && zh.length >= 7) patterns.push("把字句");
    if (sepKw) patterns.push("离合词");
    const gramS = Math.min(100, (zh.length < 4 ? 38 : zh.length < 6 ? 68 : 86) + (zh.length >= 9 ? 6 : 0) + (patterns.length ? 8 : 0));
    const segs = translateSelection(zh, dictMap).segments;
    const known = segs.filter((s) => s.vi && s.vi !== "—");
    const vocabS = Math.min(100, Math.max(30, Math.round(50 * Math.min(1, known.length / Math.max(1, segs.length)) + 50 * Math.min(1, new Set(known.map((s) => s.hanzi)).size / 5))));
    const mechS = Math.min(100, 88 + (/[。！？!?.]$/.test(raw) ? 8 : 0) + (/[，。！？]/.test(raw) ? 4 : 0));
    let total = Math.round(0.3 * kwS + 0.3 * gramS + 0.25 * vocabS + 0.15 * mechS);
    if (zh.length < 4) total = Math.min(total, 38);
    else if (zh.length < 6) total = Math.min(total, 55);
    if (new Set(zh).size / Math.max(1, zh.length) < 0.45 && zh.length >= 5) total = Math.min(total, 35);
    if (!exactKw && !sepKw) total = Math.min(total, 52);
    total = Math.max(10, Math.min(100, total));
    return {
      total_score: total, grade: scoreToGrade(total), passed: total >= 70, detected_patterns: patterns,
      rubric: [
        { key: "keyword", label_vi: "Từ khóa trọng tâm", label_zh: "重点词语使用", score: kwS, weight: 30 },
        { key: "grammar", label_vi: "Cấu trúc & Ngữ pháp", label_zh: "语法与句式", score: gramS, weight: 30 },
        { key: "vocab", label_vi: "Từ vựng & Biểu đạt", label_zh: "词汇丰富度", score: vocabS, weight: 25 },
        { key: "mechanics", label_vi: "Trình bày & Dấu câu", label_zh: "书写与标点", score: mechS, weight: 15 },
      ],
      strengths_vi: exactKw ? [`Đã dùng chính xác từ trọng tâm “${kw}”.`] : sepKw ? [`Vận dụng linh hoạt ly hợp từ “${kw}”!`] : [],
      strengths_zh: exactKw ? [`准确使用了重点词语“${kw}”。`] : sepKw ? [`灵活运用了“${kw}”的离合词用法！`] : [],
      improvements_vi: (!exactKw && !sepKw) ? [`Cần đưa từ trọng tâm “${kw}” vào câu.`] : (!/[。！？!?.]$/.test(raw) ? ["Mẹo nhỏ: thêm dấu chấm câu tiếng Trung (。) ở cuối câu nhé."] : []),
      improvements_zh: (!exactKw && !sepKw) ? [`请把重点词语“${kw}”放进句子里。`] : (!/[。！？!?.]$/.test(raw) ? ["小提示：句末加上中文标点（。）更规范。"] : []),
      advice_vi: total >= 85 ? "Quá tuyệt vời! Câu tự nhiên và chuẩn phong cách HSK 4!" : total >= 70 ? "Đạt chuẩn HSK 4! Xem thêm câu mẫu để mở rộng diễn đạt nhé." : "Chỉnh nhẹ theo gợi ý bên trên là đạt ngay!",
      advice_zh: total >= 85 ? "太棒了！句子自然通顺，妥妥的 HSK 4 高分！" : total >= 70 ? "达标啦！看看参考范例还能学到更多说法。" : "按上面的提示稍微修改一下就达标啦！",
    };
  }

  function computeUnitStats(bundle, st) {
    const doneIds = new Set(Object.keys(st.skillDoneIds).map(Number));
    const units = bundle.hsk4_overview.units.map((u) => {
      const detail = bundle.units[String(u.unit_no)];
      const sp = {};
      let dSum = 0, tSum = 0;
      for (const sk of ["listening", "speaking", "reading", "writing"]) {
        const list = (detail && detail.skills_items && detail.skills_items[sk]) || [];
        const dC = list.filter((it) => doneIds.has(it.id)).length;
        sp[sk] = { done: dC, total: list.length };
        dSum += dC; tSum += list.length;
      }
      return { ...u, skill_progress: sp, completed_items: dSum, total_items: tSum };
    });
    const skills = {};
    for (const sk of ["listening", "speaking", "reading", "writing"]) {
      let tot = 0, dn = 0;
      units.forEach((u) => { tot += u.skill_progress[sk].total; dn += u.skill_progress[sk].done; });
      skills[sk] = { total_items: tot, completed_items: dn, attempts: dn, avg_score: dn ? 90 : 0, pct: Math.round((dn / Math.max(1, tot)) * 100) };
    }
    return { units, skills };
  }

  window.__HANXUOI_STATIC_REQ__ = async function (path, opts = {}) {
    const bundle = await loadBundle();
    const st = loadState();
    const method = (opts.method || "GET").toUpperCase();
    const body = opts.body ? JSON.parse(opts.body) : {};
    const url = new URL(path, "https://hanxuoi.local");
    const p = url.pathname;
    const q = url.searchParams;
    const user = st.user || bundle.dashboard.user;

    if (p === "/api/me") return { user };
    if (p === "/api/me/settings" && method === "PUT") {
      st.user = { ...user, ...body }; saveState(st); return { user: st.user };
    }
    if (p === "/api/dashboard") {
      return { ...bundle.dashboard, user, due_reviews: Math.max(0, st.srsCards.length) };
    }
    if (p === "/api/hsk4/overview") {
      const { units, skills } = computeUnitStats(bundle, st);
      return {
        stats: { ...bundle.hsk4_overview.stats, notes_count: st.notes.length, saved_srs: st.srsCards.length },
        units,
        skills,
      };
    }
    if (p.startsWith("/api/book/units/")) {
      const uno = p.split("/").pop();
      const raw = bundle.units[uno];
      if (!raw) throw new Error("Không tìm thấy bài học.");
      const doneIds = new Set(Object.keys(st.skillDoneIds).map(Number));
      const srsIds = new Set(st.srsCards.filter((c) => c.item_type === "hsk_vocab").map((c) => c.item_id));
      const skills_items = {};
      const skill_stats = {};
      for (const sk of ["listening", "speaking", "reading", "writing"]) {
        const arr = (raw.skills_items[sk] || []).map((it) => ({ ...it, completed: doneIds.has(it.id) }));
        skills_items[sk] = arr;
        const dn = arr.filter((it) => it.completed).length;
        skill_stats[sk] = { total_items: arr.length, completed_items: dn, pct: Math.round((dn / Math.max(1, arr.length)) * 100) };
      }
      return {
        ...raw,
        vocab: raw.vocab.map((v) => ({ ...v, in_srs: srsIds.has(v.id) })),
        notes: st.notes.filter((n) => Number(n.unit_no) === Number(uno)),
        skills_items,
        skill_stats,
      };
    }
    if (p.startsWith("/api/skills/")) {
      if (p === "/api/skills/attempt" && method === "POST") {
        if (body.item_id && body.is_correct) st.skillDoneIds[body.item_id] = body.score || 100;
        st.skillAttempts.push(body); saveState(st);
        const { skills } = computeUnitStats(bundle, st);
        return { ok: true, stats: skills[body.skill] || {} };
      }
      const sk = p.split("/").pop();
      const unitFilter = Number(q.get("unit") || 0);
      const doneIds = new Set(Object.keys(st.skillDoneIds).map(Number));
      let items = [];
      let dyn = [];
      let workbookAudio = [];
      let workbookReading = [];
      let workbookWriting = [];
      const unitsList = bundle.hsk4_overview.units.map((u) => ({ unit_no: u.unit_no, title_zh: u.title_zh, title_vi: u.title_vi, pinyin: u.pinyin }));
      for (const u of unitsList) {
        if (unitFilter > 0 && u.unit_no !== unitFilter) continue;
        const det = bundle.units[String(u.unit_no)];
        if (!det) continue;
        items.push(...(det.skills_items[sk] || []).map((it) => ({ ...it, completed: doneIds.has(it.id) })));
        if (sk === "listening" && det.texts && det.texts.workbook_audio) {
          det.texts.workbook_audio.forEach((tr) => workbookAudio.push({ unit_no: u.unit_no, unit_title_zh: u.title_zh, unit_title_vi: u.title_vi, ...tr }));
        }
        if (sk === "reading" && det.texts && det.texts.workbook_reading) {
          workbookReading.push({ unit_no: u.unit_no, unit_title_zh: u.title_zh, unit_title_vi: u.title_vi, ...det.texts.workbook_reading });
        }
        if (sk === "writing") {
          dyn.push(...(det.stroke_chars || []));
          if (det.texts && det.texts.workbook_writing) {
            workbookWriting.push({ unit_no: u.unit_no, unit_title_zh: u.title_zh, unit_title_vi: u.title_vi, ...det.texts.workbook_writing });
          }
        }
        if (sk === "speaking" && det.texts) {
          (det.texts.dialogues || []).forEach((dl) => dyn.push({ kind: "dialogue", unit_no: u.unit_no, unit_title_zh: u.title_zh, unit_title_vi: u.title_vi, ...dl }));
          (det.texts.passages || []).forEach((ps) => dyn.push({ kind: "passage", unit_no: u.unit_no, unit_title_zh: u.title_zh, unit_title_vi: u.title_vi, ...ps }));
        }
      }
      if (sk === "writing" && unitFilter === 0 && dyn.length > 0) {
        // Keep exact unique chars from the core vocabulary order across lessons
        const seenCh = new Set();
        dyn = dyn.filter((c) => (seenCh.has(c.hanzi) ? false : (seenCh.add(c.hanzi), true)));
      }
      const dn = items.filter((it) => it.completed).length;
      const realStats = sk === "reading"
        ? { total_items: workbookReading.length * 21, completed_items: 0, pct: 0 }
        : sk === "writing"
          ? { total_items: workbookWriting.length * 7, completed_items: 0, pct: 0 }
          : { total_items: items.length, completed_items: dn, pct: Math.round((dn / Math.max(1, items.length)) * 100) };
      return { skill: sk, unit_no: unitFilter, units: unitsList, items, dynamic_drills: dyn, workbook_audio: workbookAudio, workbook_reading: workbookReading, workbook_writing: workbookWriting, stats: realStats };
    }
    if (p === "/api/hsk4/vocab") {
      const qTxt = (q.get("q") || "").trim().toLowerCase();
      const std = q.get("std") || "hsk2";
      const lv = Number(q.get("level") || 4);
      const unitNo = Number(q.get("unit") || 0);
      const page = Math.max(1, Number(q.get("page") || 1));
      const limit = Math.min(60, Math.max(12, Number(q.get("limit") || 24)));
      const srsIds = new Set(st.srsCards.filter((c) => c.item_type === "hsk_vocab").map((c) => c.item_id));
      let list = bundle.hsk4_vocab;
      if (qTxt) list = list.filter((w) => (w.hanzi + " " + w.pinyin + " " + w.han_viet + " " + w.meaning_vi).toLowerCase().includes(qTxt));
      else if (unitNo > 0) list = list.filter((w) => w.unit_no === unitNo);
      else if (lv >= 1 && lv <= 4) list = list.filter((w) => (std === "hsk3" ? w.hsk3_level : w.hsk2_level) === lv);
      const slice = list.slice((page - 1) * limit, page * limit).map((w) => ({ ...w, in_srs: srsIds.has(w.id) }));
      return { items: slice, total: list.length, page, limit };
    }
    if (p.match(/^\/api\/hsk4\/vocab\/\d+\/srs$/) && method === "POST") {
      const vid = Number(p.split("/")[4]);
      const v = bundle.hsk4_vocab.find((x) => x.id === vid);
      if (v && !st.srsCards.some((c) => c.item_type === "hsk_vocab" && c.item_id === vid)) {
        st.srsCards.push({
          id: Date.now(), item_type: "hsk_vocab", item_id: vid, hanzi: v.hanzi, pinyin: v.pinyin,
          tone_numbers: v.tone_numbers, han_viet: v.han_viet, meaning_vi: v.meaning_vi,
          unit_no: Number(v.unit_no || 0), source_tag: "Từ vựng",
          radicals: v.radicals || "", mnemonic_vi: v.mnemonic_vi || "", mnemonic_zh: v.mnemonic_zh || "",
          lapses: 0, mnemonics: v.mnemonic_vi ? [{ kind: "Giáo trình HSK 4", content: v.mnemonic_vi }] : [],
        });
        saveState(st);
      }
      return { ok: true, vocab_id: vid, hanzi: v ? v.hanzi : "" };
    }
    if (p === "/api/hsk4/grammar") {
      const uNo = Number(q.get("unit") || 0);
      const list = uNo > 0 ? bundle.hsk4_grammar.filter((g) => Number(g.unit_no) === uNo) : bundle.hsk4_grammar;
      return { grammar: list };
    }
    if (p === "/api/particles") return { particles: bundle.particles };
    if (p === "/api/placement") return { questions: bundle.placement };
    if (p === "/api/placement/submit") return { correct: 4, total: bundle.placement.length, recommended_level: 1, summary: "Nền tảng tốt! Bạn có thể bắt đầu ngay với Giáo trình HSK 4 Tập 1." };
    if (p === "/api/sources") return { sources: bundle.sources };
    if (p.startsWith("/api/lessons/")) {
      const lid = p.split("/")[3];
      if (p.endsWith("/complete")) { st.lessonProgress[lid] = body.score || 90; saveState(st); return { score: body.score || 90, passed: true, added_srs: 4, streak_days: user.streak_days }; }
      if (p.endsWith("/skip")) return { ok: true, lesson_id: Number(lid) };
      return bundle.lessons_by_id[lid];
    }
    if (p === "/api/translate") return translateSelection(q.get("q") || "", bundle.dict_map);
    if (p === "/api/dict") {
      const qStr = (q.get("q") || "").trim();
      const tr = translateSelection(qStr, bundle.dict_map);
      const matches = (tr.exact ? [tr.exact] : tr.segments).slice(0, 5).map((m, idx) => {
        const vHit = (bundle.hsk4_vocab || []).find((w) => w.hanzi === m.hanzi && w.is_core && w.unit_no >= 1 && w.unit_no <= 10)
          || (bundle.hsk4_vocab || []).find((w) => w.hanzi === m.hanzi && w.unit_no >= 1 && w.unit_no <= 10);
        return {
          id: idx + 1, hanzi: m.hanzi, pinyin: m.pinyin, tone_numbers: "", han_viet: m.han_viet, meaning_vi: m.vi,
          pos: "từ vựng", unit_no: vHit ? Number(vHit.unit_no) : 0, examples: [], mnemonics: [],
        };
      });
      const particle = bundle.particles.find((pt) => pt.hanzi === qStr) || null;
      return { query: qStr, matches, particle };
    }
    if (p === "/api/notes" && method === "GET") {
      const qTxt = (q.get("q") || "").trim().toLowerCase();
      const tag = (q.get("tag") || "").trim();
      const unitParam = (q.get("unit") || "").trim();
      // Auto-classify legacy saved notes whose hanzi matches an official HSK 4 core word
      const coreUnitMap = new Map();
      (bundle.hsk4_vocab || []).forEach((w) => {
        if (w.is_core && w.unit_no >= 1 && w.unit_no <= 10 && !coreUnitMap.has(w.hanzi)) {
          coreUnitMap.set(w.hanzi, Number(w.unit_no));
        }
      });
      let dirty = false;
      st.notes.forEach((n) => {
        if (!Number(n.unit_no) && coreUnitMap.has(n.hanzi)) {
          n.unit_no = coreUnitMap.get(n.hanzi);
          dirty = true;
        }
      });
      if (dirty) saveState(st);

      const unit_counts = {};
      st.notes.forEach((n) => {
        const k = String(Number(n.unit_no || 0));
        unit_counts[k] = (unit_counts[k] || 0) + 1;
      });
      let notes = st.notes.map((n) => ({ ...n, unit_no: Number(n.unit_no || 0) }));
      if (qTxt) notes = notes.filter((n) => (n.hanzi + " " + n.pinyin + " " + n.meaning_vi + " " + n.note_text).toLowerCase().includes(qTxt));
      if (tag) notes = notes.filter((n) => n.tag === tag);
      if (unitParam !== "" && unitParam !== "all" && unitParam !== "-1") {
        const uv = Math.max(0, Math.min(10, Number(unitParam)));
        notes = notes.filter((n) => Number(n.unit_no || 0) === uv);
      }
      const tags = [...new Set(st.notes.map((n) => n.tag).filter(Boolean))];
      const units = (bundle.hsk4_overview.units || []).map((u) => ({
        unit_no: u.unit_no, title_zh: u.title_zh, title_vi: u.title_vi,
      }));
      return { notes, tags, units, unit_counts };
    }
    if (p === "/api/notes" && method === "POST") {
      const hz = (body.hanzi || "").trim();
      const tr = translateSelection(hz, bundle.dict_map);
      const hit = bundle.dict_map[hz] || {};
      const coreHit = (bundle.hsk4_vocab || []).find((w) => w.hanzi === hz && w.is_core && w.unit_no >= 1 && w.unit_no <= 10)
        || (bundle.hsk4_vocab || []).find((w) => w.hanzi === hz && w.unit_no >= 1 && w.unit_no <= 10);
      const rawUnit = Number(body.unit_no || 0);
      const unitNo = (rawUnit >= 1 && rawUnit <= 10) ? rawUnit : (coreHit ? Number(coreHit.unit_no) : 0);
      const existingNote = st.notes.find((n) => n.hanzi === hz);
      const alreadyCard = st.srsCards.some((c) => c.hanzi === hz);
      if (existingNote) {
        if (!Number(existingNote.unit_no) && unitNo > 0) {
          existingNote.unit_no = unitNo;
        }
        if (body.note_text && String(body.note_text).trim()) {
          existingNote.note_text = String(body.note_text).trim();
        }
        if (body.pinyin && !existingNote.pinyin) existingNote.pinyin = String(body.pinyin).trim();
        if (body.meaning_vi && !existingNote.meaning_vi) existingNote.meaning_vi = String(body.meaning_vi).trim();
        existingNote.updated_at = new Date().toISOString().slice(0, 10);
        if (body.add_to_srs) {
          existingNote.in_srs = true;
          if (!alreadyCard) {
            st.srsCards.push({
              id: Date.now(), item_type: "note", item_id: existingNote.id,
              hanzi: existingNote.hanzi, pinyin: existingNote.pinyin || tr.phrase_pinyin || "",
              han_viet: existingNote.han_viet || tr.phrase_han_viet || "",
              meaning_vi: existingNote.meaning_vi || tr.phrase_vi || "",
              unit_no: Number(existingNote.unit_no || unitNo || 0),
              lapses: 0, mnemonics: [],
            });
          }
        }
        saveState(st);
        return { note: existingNote, already_in_srs: alreadyCard, already_exists: true };
      }
      const note = {
        id: st.nextNoteId++, hanzi: hz,
        pinyin: body.pinyin || hit.p || tr.phrase_pinyin || "",
        han_viet: (body.han_viet || hit.hv || tr.phrase_han_viet || "").toUpperCase(),
        meaning_vi: body.meaning_vi || hit.vi || tr.phrase_vi || "",
        note_text: body.note_text || "", tag: body.tag || "Cần nhớ",
        unit_no: unitNo, updated_at: new Date().toISOString().slice(0, 10),
        in_srs: !!body.add_to_srs || alreadyCard,
      };
      st.notes.unshift(note);
      if (body.add_to_srs && !alreadyCard) {
        st.srsCards.push({ id: Date.now(), item_type: "note", item_id: note.id, hanzi: note.hanzi, pinyin: note.pinyin, han_viet: note.han_viet, meaning_vi: note.meaning_vi, unit_no: unitNo, lapses: 0, mnemonics: [] });
      }
      saveState(st);
      return { note, already_in_srs: alreadyCard };
    }
    if (p.match(/^\/api\/notes\/\d+$/) && method === "PUT") {
      const nid = Number(p.split("/")[3]);
      const n = st.notes.find((x) => x.id === nid);
      if (!n) throw new Error("Không tìm thấy ghi chú.");
      if (body.hanzi !== undefined && String(body.hanzi).trim()) n.hanzi = String(body.hanzi).trim();
      if (body.pinyin !== undefined) n.pinyin = String(body.pinyin).trim();
      if (body.han_viet !== undefined) n.han_viet = String(body.han_viet).trim().toUpperCase();
      if (body.meaning_vi !== undefined) n.meaning_vi = String(body.meaning_vi).trim();
      if (body.note_text !== undefined) n.note_text = String(body.note_text).trim();
      if (body.tag !== undefined) n.tag = String(body.tag).trim() || "Cần nhớ";
      if (body.unit_no !== undefined) {
        const uv = Number(body.unit_no || 0);
        n.unit_no = (uv >= 0 && uv <= 10) ? uv : 0;
      }
      n.updated_at = new Date().toISOString().slice(0, 10);
      // Keep linked SRS card synchronized when a note is edited or moved to another lesson
      st.srsCards.forEach((c) => {
        if (c.item_type === "note" && c.item_id === nid) {
          c.hanzi = n.hanzi;
          c.pinyin = n.pinyin;
          c.han_viet = n.han_viet;
          c.meaning_vi = n.meaning_vi;
          c.unit_no = n.unit_no;
        }
      });
      saveState(st);
      return { note: n };
    }
    if (p.match(/^\/api\/notes\/\d+$/) && method === "DELETE") {
      const nid = Number(p.split("/")[3]);
      st.srsCards = st.srsCards.filter((c) => !(c.item_type === "note" && c.item_id === nid));
      st.notes = st.notes.filter((n) => n.id !== nid); saveState(st); return { deleted: 1 };
    }
    if (p.match(/^\/api\/notes\/\d+\/srs$/) && method === "POST") {
      const nid = Number(p.split("/")[3]);
      const n = st.notes.find((x) => x.id === nid);
      if (n) {
        n.in_srs = true;
        if (!st.srsCards.some((c) => c.hanzi === n.hanzi)) {
          st.srsCards.push({
            id: Date.now(), item_type: "note", item_id: nid, hanzi: n.hanzi, pinyin: n.pinyin,
            han_viet: n.han_viet, meaning_vi: n.meaning_vi, unit_no: Number(n.unit_no || 0),
            source_tag: n.tag || "Ghi chú", note_text: n.note_text || "", lapses: 0, mnemonics: [],
          });
        }
        saveState(st);
      }
      return { ok: true, note_id: nid };
    }
    if (p === "/api/reviews/due") {
      const onlyMistakes = q.get("mistakes") === "1";
      const unitParam = (q.get("unit") || "").trim();
      const vByHz = new Map();
      (bundle.hsk4_vocab || []).forEach((v) => { if (v.is_core || !vByHz.has(v.hanzi)) vByHz.set(v.hanzi, v); });
      const nById = new Map();
      st.notes.forEach((n) => nById.set(n.id, n));
      let dirty = false;
      const enriched = st.srsCards.map((c) => {
        const hit = vByHz.get(c.hanzi);
        const linkedNote = c.item_type === "note" ? nById.get(c.item_id) : null;
        let uNo = Number(c.unit_no || 0);
        if (!uNo && linkedNote && Number(linkedNote.unit_no) > 0) uNo = Number(linkedNote.unit_no);
        if (!uNo && hit && Number(hit.unit_no) >= 1 && Number(hit.unit_no) <= 10) uNo = Number(hit.unit_no);
        if (uNo > 0 && !Number(c.unit_no)) { c.unit_no = uNo; dirty = true; }
        if (linkedNote && uNo > 0 && !Number(linkedNote.unit_no)) { linkedNote.unit_no = uNo; dirty = true; }
        const srcTag = c.source_tag || (linkedNote ? (linkedNote.tag || "Ghi chú") : (c.item_type === "hsk_vocab" ? "Từ vựng" : "Ghi chú"));
        return {
          ...c,
          unit_no: uNo,
          source_tag: srcTag,
          note_text: c.note_text || (linkedNote ? linkedNote.note_text || "" : ""),
          radicals: c.radicals || (hit ? hit.radicals || "" : ""),
          mnemonic_vi: c.mnemonic_vi || (hit ? hit.mnemonic_vi || "" : ""),
          mnemonic_zh: c.mnemonic_zh || (hit ? hit.mnemonic_zh || "" : ""),
        };
      });
      if (dirty) saveState(st);

      const modeCards = onlyMistakes ? enriched.filter((c) => c.lapses > 0) : enriched;
      const unit_counts = {};
      modeCards.forEach((c) => {
        const uk = String(Number(c.unit_no || 0));
        unit_counts[uk] = (unit_counts[uk] || 0) + 1;
      });
      let cards = modeCards;
      if (unitParam !== "" && unitParam !== "all" && unitParam !== "-1") {
        const uv = Math.max(0, Math.min(10, Number(unitParam)));
        cards = modeCards.filter((c) => Number(c.unit_no || 0) === uv);
      }
      const units = (bundle.hsk4_overview.units || []).map((u) => ({
        unit_no: u.unit_no, title_zh: u.title_zh, title_vi: u.title_vi,
      }));
      return {
        cards,
        mistakes_count: enriched.filter((c) => c.lapses > 0).length,
        total_cards: modeCards.length,
        units,
        unit_counts,
      };
    }
    if (p.match(/^\/api\/reviews\/cards\/\d+$/) && method === "PUT") {
      const cid = Number(p.split("/")[4]);
      const newU = Math.max(0, Math.min(10, Number(body.unit_no || 0)));
      const c = st.srsCards.find((x) => x.id === cid);
      if (c) {
        c.unit_no = newU;
        if (c.item_type === "note") {
          const n = st.notes.find((x) => x.id === c.item_id);
          if (n) { n.unit_no = newU; n.updated_at = new Date().toISOString().slice(0, 10); }
        }
        saveState(st);
      }
      return { ok: true, card_id: cid, unit_no: newU };
    }
    if (p.match(/^\/api\/reviews\/cards\/\d+$/) && method === "DELETE") {
      const cid = Number(p.split("/")[4]);
      const c = st.srsCards.find((x) => x.id === cid);
      if (c && c.item_type === "note") {
        const n = st.notes.find((x) => x.id === c.item_id);
        if (n) n.in_srs = false;
      }
      st.srsCards = st.srsCards.filter((x) => x.id !== cid);
      saveState(st);
      return { deleted: c ? 1 : 0 };
    }
    if (p === "/api/reviews/answer" && method === "POST") {
      const c = st.srsCards.find((x) => x.id === body.card_id);
      const requeue = Number(body.quality) <= 1;
      if (c && requeue) c.lapses = (c.lapses || 0) + 1;
      else st.srsCards = st.srsCards.filter((x) => x.id !== body.card_id);
      saveState(st);
      return { requeue_in_session: requeue, lapses: c ? c.lapses : 0 };
    }
    if (p === "/api/speech/score" && method === "POST") {
      const res = scoreSpeechLocal(body, bundle.dict_map);
      st.speechScores.push(res.total_score); saveState(st);
      return res;
    }
    if (p === "/api/writing/score" && method === "POST") {
      const res = scoreWritingLocal(body, bundle.dict_map);
      if (body.item_id && res.passed) { st.skillDoneIds[body.item_id] = res.total_score; saveState(st); }
      return res;
    }
    if (p === "/api/progress") {
      const avgSp = st.speechScores.length ? Math.round(st.speechScores.reduce((a, b) => a + b, 0) / st.speechScores.length) : 82;
      return {
        kpis: { streak_days: user.streak_days, mastered_words: 6 + Object.keys(st.skillDoneIds).length, avg_speech_score: avgSp, avg_reflex_ms: 2400 },
        reflex_series: [
          { day: "2026-12-01", avg_ms: 3200 }, { day: "2026-12-06", avg_ms: 2800 },
          { day: "2026-12-11", avg_ms: 2500 }, { day: "2026-12-16", avg_ms: 2200 },
        ],
        recent_lessons: [{ code: "HSK4-1", title: "简单的爱情", score: 90 }],
      };
    }
    if (p === "/api/reflex") return { ok: true };
    return { ok: true };
  };
})();
