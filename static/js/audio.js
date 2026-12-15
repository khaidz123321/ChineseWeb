/* Audio Engine: Web Speech zh-CN TTS (0.75x/1x/1.25x, chunk-synced),
   Gentle Sound Effects, and Microphone + Autocorrelation Pitch Contour Visualizer */

const AudioEngine = {
  rate: 1.0,
  soundEffectsEnabled: true,
  _zhVoice: null,
  _chunkAbort: 0,

  initVoices() {
    if (!("speechSynthesis" in window)) return;
    const pick = () => {
      const voices = window.speechSynthesis.getVoices() || [];
      this._zhVoice =
        voices.find((v) => /zh[-_]CN/i.test(v.lang) && /Xiaoxiao|Ting|Yaoyao|Google/i.test(v.name)) ||
        voices.find((v) => /zh[-_]CN/i.test(v.lang)) ||
        voices.find((v) => /^zh/i.test(v.lang)) ||
        null;
    };
    pick();
    window.speechSynthesis.onvoiceschanged = pick;
  },

  stop() {
    this._chunkAbort++;
    if ("speechSynthesis" in window) {
      window.speechSynthesis.cancel();
    }
  },

  speak(text, rate = null, onEnd = null) {
    if (!text) return;
    if (!("speechSynthesis" in window)) {
      if (onEnd) onEnd();
      return;
    }
    this.stop();
    const u = new SpeechSynthesisUtterance(text);
    u.lang = "zh-CN";
    if (this._zhVoice) u.voice = this._zhVoice;
    u.rate = rate || this.rate || 1.0;
    u.onend = () => { if (onEnd) onEnd(); };
    u.onerror = () => { if (onEnd) onEnd(); };
    window.speechSynthesis.speak(u);
  },

  speakChunks(chunks, rate = null, onActiveIdx = () => {}, onDone = () => {}) {
    if (!chunks || !chunks.length) {
      onDone();
      return;
    }
    if (!("speechSynthesis" in window)) {
      onDone();
      return;
    }
    this.stop();
    const token = ++this._chunkAbort;
    const spd = rate || this.rate || 1.0;

    let idx = 0;
    const playNext = () => {
      if (token !== this._chunkAbort) return;
      if (idx >= chunks.length) {
        onActiveIdx(-1);
        onDone();
        return;
      }
      onActiveIdx(idx);
      const u = new SpeechSynthesisUtterance(chunks[idx].text);
      u.lang = "zh-CN";
      if (this._zhVoice) u.voice = this._zhVoice;
      u.rate = spd;
      u.onend = () => {
        if (token !== this._chunkAbort) return;
        idx++;
        setTimeout(playNext, 110);
      };
      u.onerror = () => {
        if (token !== this._chunkAbort) return;
        idx++;
        playNext();
      };
      window.speechSynthesis.speak(u);
    };
    playNext();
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
