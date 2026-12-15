/* Audio Engine: Web Speech zh-CN TTS (0.75x/1x/1.25x, chunk-synced),
   Gentle Sound Effects, and Microphone + Autocorrelation Pitch Contour Visualizer */

const AudioEngine = {
  rate: 1.0,
  soundEffectsEnabled: true,
  _zhVoice: null,
  _fallbackZhVoice: null,
  _chunkAbort: 0,
  _audioEl: null,
  _activeUtterance: null,
  _pendingTimers: [],
  _lastToastAt: 0,

  _pickVoice() {
    if (!("speechSynthesis" in window)) return null;
    const voices = window.speechSynthesis.getVoices() || [];
    const isMandarin = (v) =>
      /zh[-_](CN|SG|TW|HK)/i.test(v.lang || "") ||
      /普通话|Chinese|Xiaoxiao|Xiaoyi|Yunjian|Yunxi|Yunyang|Ting|Yaoyao|Huihui|Kangkang/i.test(v.name || "");
    const zhVoices = voices.filter(isMandarin);
    const localZh = zhVoices.filter((v) => v.localService);
    this._zhVoice =
      localZh.find((v) => /zh[-_]CN/i.test(v.lang)) ||
      localZh[0] ||
      null;
    this._fallbackZhVoice =
      zhVoices.find((v) => /zh[-_]CN/i.test(v.lang)) ||
      zhVoices[0] ||
      null;
    return this._zhVoice;
  },

  initVoices() {
    if (!("speechSynthesis" in window)) return;
    this._pickVoice();
    window.speechSynthesis.onvoiceschanged = () => this._pickVoice();
  },

  _clearTimers() {
    while (this._pendingTimers.length) {
      clearTimeout(this._pendingTimers.pop());
    }
  },

  stop() {
    this._chunkAbort++;
    this._clearTimers();
    this._activeUtterance = null;
    if (this._audioEl) {
      try {
        this._audioEl.onended = null;
        this._audioEl.onerror = null;
        this._audioEl.onloadedmetadata = null;
        this._audioEl.onplaying = null;
        this._audioEl.pause();
        this._audioEl.removeAttribute("src");
        this._audioEl.load();
      } catch (_) {}
    }
    if ("speechSynthesis" in window) {
      try {
        window.speechSynthesis.cancel();
      } catch (_) {}
    }
  },

  _splitText(text, maxLen = 135) {
    const clean = String(text || "").replace(/\s+/g, " ").trim();
    if (!clean) return [];
    if (clean.length <= maxLen) return [clean];
    const parts = clean.split(/(?<=[。！？!?;；\n])/);
    const out = [];
    let cur = "";
    const pushPiece = (piece) => {
      if (!piece) return;
      if (piece.length <= maxLen) {
        if ((cur + piece).length <= maxLen) cur += piece;
        else {
          if (cur) out.push(cur.trim());
          cur = piece;
        }
        return;
      }
      const subParts = piece.split(/(?<=[，,、])/);
      for (const sp of subParts) {
        if ((cur + sp).length <= maxLen) cur += sp;
        else {
          if (cur) out.push(cur.trim());
          cur = sp;
        }
      }
    };
    for (const p of parts) pushPiece(p);
    if (cur.trim()) out.push(cur.trim());
    return out.length ? out : [clean.slice(0, maxLen)];
  },

  _playOnlineUrl(url, spd, token) {
    return new Promise((resolve) => {
      if (token !== this._chunkAbort) { resolve(true); return; }
      if (!this._audioEl) {
        this._audioEl = new Audio();
        this._audioEl.preload = "auto";
      }
      const el = this._audioEl;
      let settled = false;
      let started = false;
      const clampedRate = Math.max(0.55, Math.min(1.8, spd || 1.0));
      const finish = (ok) => {
        if (settled) return;
        settled = true;
        clearTimeout(watchdog);
        el.onended = null;
        el.onerror = null;
        el.onloadedmetadata = null;
        el.onplaying = null;
        resolve(ok);
      };
      const watchdog = setTimeout(() => {
        if (!started) finish(false);
      }, 6000);
      this._pendingTimers.push(watchdog);

      el.onloadedmetadata = () => {
        try { el.playbackRate = clampedRate; } catch (_) {}
      };
      el.onplaying = () => {
        started = true;
        clearTimeout(watchdog);
        try { el.playbackRate = clampedRate; } catch (_) {}
      };
      el.onended = () => finish(true);
      el.onerror = () => finish(false);

      try {
        el.src = url;
        el.playbackRate = clampedRate;
        const p = el.play();
        if (p && typeof p.catch === "function") {
          p.catch(() => finish(false));
        }
      } catch (_) {
        finish(false);
      }
    });
  },

  async _playOnlineChunk(text, spd, token) {
    const q = encodeURIComponent(text);
    const urls = [
      `https://translate.google.com/translate_tts?ie=UTF-8&tl=zh-CN&client=tw-ob&q=${q}`,
      `https://fanyi.baidu.com/gettts?lan=zh&spd=4&source=web&text=${q}`,
    ];
    for (const u of urls) {
      if (token !== this._chunkAbort) return true;
      const ok = await this._playOnlineUrl(u, spd, token);
      if (token !== this._chunkAbort) return true;
      if (ok) return true;
    }
    return false;
  },

  _playNativeChunk(text, spd, token, overrideVoice = null) {
    return new Promise((resolve) => {
      if (token !== this._chunkAbort) { resolve(true); return; }
      const voice = overrideVoice || this._zhVoice;
      if (!("speechSynthesis" in window) || !voice) { resolve(false); return; }

      const doSpeak = () => {
        if (token !== this._chunkAbort) { resolve(true); return; }
        let settled = false;
        let started = false;
        const finish = (ok) => {
          if (settled) return;
          settled = true;
          clearTimeout(startGuard);
          if (this._activeUtterance === u) this._activeUtterance = null;
          resolve(ok);
        };
        const u = new SpeechSynthesisUtterance(text);
        this._activeUtterance = u;
        u.lang = "zh-CN";
        u.voice = voice;
        u.rate = Math.max(0.55, Math.min(1.8, spd || 1.0));
        u.onstart = () => { started = true; clearTimeout(startGuard); };
        u.onend = () => finish(true);
        u.onerror = () => {
          try { window.speechSynthesis.cancel(); } catch (_) {}
          finish(false);
        };
        const startGuard = setTimeout(() => {
          if (!started) {
            try { window.speechSynthesis.cancel(); } catch (_) {}
            finish(false);
          }
        }, 1000);
        this._pendingTimers.push(startGuard);

        try {
          if (window.speechSynthesis.paused) window.speechSynthesis.resume();
          window.speechSynthesis.speak(u);
        } catch (_) {
          finish(false);
        }
      };

      if (window.speechSynthesis.speaking || window.speechSynthesis.pending) {
        try { window.speechSynthesis.cancel(); } catch (_) {}
        const t = setTimeout(doSpeak, 55);
        this._pendingTimers.push(t);
      } else {
        doSpeak();
      }
    });
  },

  _notifyAudioUnavailable() {
    const now = Date.now();
    if (now - this._lastToastAt < 4000) return;
    this._lastToastAt = now;
    if (typeof toast === "function") {
      const isZh = typeof I18N !== "undefined" && I18N.isZh && I18N.isZh();
      toast(
        isZh
          ? "无法播放中文语音：请检查网络连接或浏览器声音权限。"
          : "Không phát được giọng tiếng Trung: hãy kiểm tra kết nối mạng hoặc bật loa trình duyệt."
      );
    }
  },

  async _playOneSegment(text, spd, token) {
    const parts = this._splitText(text, 135);
    if (!parts.length) return true;
    this._pickVoice();
    for (const part of parts) {
      if (token !== this._chunkAbort) return true;
      let ok = false;
      if (this._zhVoice) {
        ok = await this._playNativeChunk(part, spd, token, this._zhVoice);
      }
      if (token !== this._chunkAbort) return true;
      if (!ok) {
        ok = await this._playOnlineChunk(part, spd, token);
      }
      if (token !== this._chunkAbort) return true;
      if (!ok && this._fallbackZhVoice) {
        ok = await this._playNativeChunk(part, spd, token, this._fallbackZhVoice);
      }
      if (token !== this._chunkAbort) return true;
      if (!ok) return false;
    }
    return true;
  },

  speak(text, rate = null, onEnd = null) {
    if (!text) {
      if (onEnd) onEnd();
      return;
    }
    this.stop();
    const token = ++this._chunkAbort;
    const spd = rate || this.rate || 1.0;
    this._playOneSegment(text, spd, token).then((ok) => {
      if (!ok && token === this._chunkAbort) this._notifyAudioUnavailable();
      if (onEnd) onEnd();
    });
  },

  speakChunks(chunks, rate = null, onActiveIdx = () => {}, onDone = () => {}) {
    if (!chunks || !chunks.length) {
      onDone();
      return;
    }
    this.stop();
    const token = ++this._chunkAbort;
    const spd = rate || this.rate || 1.0;

    (async () => {
      for (let idx = 0; idx < chunks.length; idx++) {
        if (token !== this._chunkAbort) return;
        onActiveIdx(idx);
        const ok = await this._playOneSegment(chunks[idx].text, spd, token);
        if (token !== this._chunkAbort) return;
        if (!ok) {
          this._notifyAudioUnavailable();
          break;
        }
        await new Promise((r) => {
          const t = setTimeout(r, 110);
          this._pendingTimers.push(t);
        });
      }
      if (token === this._chunkAbort) {
        onActiveIdx(-1);
        onDone();
      }
    })();
  },

  chime(kind = "ok") {
    if (!this.soundEffectsEnabled) return;
    try {
      const ctx = new (window.AudioContext || window.webkitAudioContext)();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = "sine";
      const now = ctx.currentTime;
      if (kind === "ok") {
        osc.frequency.setValueAtTime(523.25, now);
        osc.frequency.exponentialRampToValueAtTime(659.25, now + 0.11);
      } else {
        osc.frequency.setValueAtTime(320, now);
        osc.frequency.exponentialRampToValueAtTime(260, now + 0.14);
      }
      gain.gain.setValueAtTime(0.08, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.22);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start(now);
      osc.stop(now + 0.23);
      setTimeout(() => ctx.close(), 350);
    } catch (_) {}
  },
};

AudioEngine.initVoices();

/* ---- Microphone + Autocorrelation Pitch Tracker + Web Speech zh-CN ---- */
const SpeechRecorder = {
  stream: null,
  audioCtx: null,
  analyser: null,
  mediaRecorder: null,
  chunks: [],
  lastBlobUrl: null,
  pitchPoints: [],
  recognition: null,
  recognizedText: "",
  isRecording: false,
  rafId: null,
  silenceStart: null,
  recordStart: 0,

  async requestMic() {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true, video: false });
    this.stream = stream;
    return stream;
  },

  autoCorrelate(buf, sampleRate) {
    const SIZE = buf.length;
    let rms = 0;
    for (let i = 0; i < SIZE; i++) rms += buf[i] * buf[i];
    rms = Math.sqrt(rms / SIZE);
    if (rms < 0.015) return { hz: -1, rms };

    let r1 = 0, r2 = SIZE - 1;
    const thres = 0.2;
    for (let i = 0; i < SIZE / 2; i++) {
      if (Math.abs(buf[i]) < thres) { r1 = i; break; }
    }
    for (let i = 1; i < SIZE / 2; i++) {
      if (Math.abs(buf[SIZE - i]) < thres) { r2 = SIZE - i; break; }
    }
    const trimmed = buf.slice(r1, r2);
    const len = trimmed.length;
    if (len < 32) return { hz: -1, rms };

    const c = new Float32Array(len);
    for (let i = 0; i < len; i++) {
      let sum = 0;
      for (let j = 0; j < len - i; j++) sum += trimmed[j] * trimmed[j + i];
      c[i] = sum;
    }
    let d = 0;
    while (d + 1 < len && c[d] > c[d + 1]) d++;
    let maxval = -1, maxpos = -1;
    for (let i = d; i < len; i++) {
      if (c[i] > maxval) { maxval = c[i]; maxpos = i; }
    }
    if (maxpos <= 0) return { hz: -1, rms };
    const hz = sampleRate / maxpos;
    if (hz < 75 || hz > 520) return { hz: -1, rms };
    return { hz, rms };
  },

  async start({ onVolume, onPitchUpdate, onStop, maxDurationMs = 15000, silenceMs = 1500 }) {
    if (this.isRecording) return;
    if (!this.stream || !this.stream.active) {
      await this.requestMic();
    }
    this.pitchPoints = [];
    this.recognizedText = "";
    this.chunks = [];
    if (this.lastBlobUrl) {
      URL.revokeObjectURL(this.lastBlobUrl);
      this.lastBlobUrl = null;
    }

    this.audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    this.analyser = this.audioCtx.createAnalyser();
    this.analyser.fftSize = 2048;
    const src = this.audioCtx.createMediaStreamSource(this.stream);
    src.connect(this.analyser);

    // Local temporary MediaRecorder so learner can compare "chuẩn ↔ của bạn" (never uploaded unless enabled)
    if (typeof MediaRecorder !== "undefined") {
      try {
        this.mediaRecorder = new MediaRecorder(this.stream);
        this.mediaRecorder.ondataavailable = (e) => { if (e.data.size > 0) this.chunks.push(e.data); };
        this.mediaRecorder.onstop = () => {
          if (this.chunks.length) {
            const blob = new Blob(this.chunks, { type: "audio/webm" });
            this.lastBlobUrl = URL.createObjectURL(blob);
          }
        };
        this.mediaRecorder.start();
      } catch (_) {}
    }

    // Optional browser Web Speech zh-CN fallback recognition
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (SR) {
      try {
        this.recognition = new SR();
        this.recognition.lang = "zh-CN";
        this.recognition.interimResults = true;
        this.recognition.continuous = maxDurationMs > 20000;
        this.recognition.onresult = (ev) => {
          let text = "";
          for (let i = 0; i < ev.results.length; i++) {
            text += ev.results[i][0].transcript;
          }
          this.recognizedText = text;
        };
        this.recognition.start();
      } catch (_) {}
    }

    this.isRecording = true;
    this.recordStart = performance.now();
    this.silenceStart = null;
    let spokeOnce = false;
    const buf = new Float32Array(this.analyser.fftSize);

    const loop = () => {
      if (!this.isRecording) return;
      this.analyser.getFloatTimeDomainData(buf);
      const { hz, rms } = this.autoCorrelate(buf, this.audioCtx.sampleRate);
      const volPct = Math.min(100, Math.round(rms * 420));
      if (onVolume) onVolume(volPct);

      const elapsed = performance.now() - this.recordStart;
      if (hz > 0) {
        spokeOnce = true;
        this.silenceStart = null;
        this.pitchPoints.push({ t: elapsed, hz });
        if (onPitchUpdate) onPitchUpdate(this.pitchPoints);
      } else if (spokeOnce) {
        if (!this.silenceStart) this.silenceStart = performance.now();
        // Auto-stop after configured silence once user started speaking
        if (performance.now() - this.silenceStart > silenceMs) {
          this.stop(onStop);
          return;
        }
      }

      if (elapsed >= maxDurationMs) {
        this.stop(onStop);
        return;
      }
      this.rafId = requestAnimationFrame(loop);
    };
    this.rafId = requestAnimationFrame(loop);
  },

  stop(onStop) {
    if (!this.isRecording) return;
    this.isRecording = false;
    if (this.rafId) cancelAnimationFrame(this.rafId);
    if (this.mediaRecorder && this.mediaRecorder.state !== "inactive") {
      try { this.mediaRecorder.stop(); } catch (_) {}
    }
    if (this.recognition) {
      try { this.recognition.stop(); } catch (_) {}
    }
    if (this.audioCtx) {
      try { this.audioCtx.close(); } catch (_) {}
    }

    // Compute a fair pitch confidence score (0-100) from voiced frames + natural pitch contour range
    const durationMs = Math.max(300, Math.round(performance.now() - this.recordStart));
    const voiced = this.pitchPoints.length;
    let pitchScore = 66;
    if (voiced >= 10) {
      const hzs = this.pitchPoints.map((p) => p.hz);
      const minHz = Math.min(...hzs);
      const maxHz = Math.max(...hzs);
      const span = maxHz - minHz;
      // Natural Mandarin tones have healthy pitch modulation (span ~35-180 Hz)
      const contourBonus = span >= 35 && span <= 220 ? 12 : (span >= 18 ? 6 : 0);
      pitchScore = Math.min(96, 72 + Math.min(12, Math.floor(voiced / 6)) + contourBonus);
    } else if (voiced > 3) {
      pitchScore = 72;
    }

    setTimeout(() => {
      if (onStop) {
        onStop({
          recognizedText: this.recognizedText.trim(),
          pitchPoints: [...this.pitchPoints],
          pitchScore,
          durationMs,
          audioUrl: this.lastBlobUrl,
        });
      }
    }, 220);
  },

  playUserAudio() {
    if (!this.lastBlobUrl) return false;
    const audio = new Audio(this.lastBlobUrl);
    audio.play().catch(() => {});
    return true;
  },
};
