/* Lightweight REST API client for HánXuôi */
const API = {
  async req(path, opts = {}) {
    if (typeof window.__HANXUOI_STATIC_REQ__ === "function") {
      return window.__HANXUOI_STATIC_REQ__(path, opts);
    }
    const res = await fetch(path, {
      headers: { "Content-Type": "application/json", ...(opts.headers || {}) },
      credentials: "same-origin",
      ...opts,
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      throw new Error(data.error || `Lỗi máy chủ (${res.status})`);
    }
    return data;
  },

  dashboard: () => API.req("/api/dashboard"),
  me: () => API.req("/api/me"),
  register: (body) => API.req("/api/auth/register", { method: "POST", body: JSON.stringify(body) }),
  login: (body) => API.req("/api/auth/login", { method: "POST", body: JSON.stringify(body) }),
  logout: () => API.req("/api/auth/logout", { method: "POST" }),
  updateSettings: (body) => API.req("/api/me/settings", { method: "PUT", body: JSON.stringify(body) }),
  exportData: () => API.req("/api/me/export"),
  deleteSpeechRecords: () => API.req("/api/me/speech-records", { method: "DELETE" }),

  lesson: (id) => API.req(`/api/lessons/${id}`),
  completeLesson: (id, body) => API.req(`/api/lessons/${id}/complete`, { method: "POST", body: JSON.stringify(body) }),
  skipLesson: (id) => API.req(`/api/lessons/${id}/skip`, { method: "POST" }),

  dict: (q) => API.req(`/api/dict?q=${encodeURIComponent(q)}`),
  translate: (q) => API.req(`/api/translate?q=${encodeURIComponent(q)}`),
  particles: () => API.req("/api/particles"),
  placement: () => API.req("/api/placement"),
  submitPlacement: (answers) => API.req("/api/placement/submit", { method: "POST", body: JSON.stringify({ answers }) }),

  logReflex: (body) => API.req("/api/reflex", { method: "POST", body: JSON.stringify(body) }),
  scoreSpeech: (body) => API.req("/api/speech/score", { method: "POST", body: JSON.stringify(body) }),
  scoreWriting: (body) => API.req("/api/writing/score", { method: "POST", body: JSON.stringify(body) }),

  reviewsDue: (mistakes = false, unit = "") => {
    const params = [];
    if (mistakes) params.push("mistakes=1");
    if (unit !== "" && unit !== "all" && unit !== null && unit !== undefined) {
      params.push(`unit=${encodeURIComponent(unit)}`);
    }
    return API.req(`/api/reviews/due${params.length ? `?${params.join("&")}` : ""}`);
  },
  updateReviewCardUnit: (card_id, unit_no) => API.req(`/api/reviews/cards/${card_id}`, { method: "PUT", body: JSON.stringify({ unit_no }) }),
  deleteReviewCard: (card_id) => API.req(`/api/reviews/cards/${card_id}`, { method: "DELETE" }),
  reviewAnswer: (card_id, quality) => API.req("/api/reviews/answer", { method: "POST", body: JSON.stringify({ card_id, quality }) }),
  progress: () => API.req("/api/progress"),

  sources: () => API.req("/api/sources"),
  adminWords: () => API.req("/api/admin/words"),
  adminAddWord: (body) => API.req("/api/admin/words", { method: "POST", body: JSON.stringify(body) }),
  adminImportCsv: (csv_text) => API.req("/api/admin/words/csv", { method: "POST", body: JSON.stringify({ csv_text }) }),

  hsk4Overview: () => API.req("/api/hsk4/overview"),
  hsk4Vocab: ({ q = "", std = "hsk2", level = 4, unit = 0, page = 1, limit = 24 } = {}) =>
    API.req(`/api/hsk4/vocab?q=${encodeURIComponent(q)}&std=${encodeURIComponent(std)}&level=${level}&unit=${unit}&page=${page}&limit=${limit}`),
  hsk4AddSrs: (id) => API.req(`/api/hsk4/vocab/${id}/srs`, { method: "POST" }),
  hsk4Grammar: (unit = 0) => API.req(`/api/hsk4/grammar${unit ? `?unit=${unit}` : ""}`),
  getSkill: (skill, unit = 0) => API.req(`/api/skills/${skill}${unit ? `?unit=${unit}` : ""}`),
  logSkillAttempt: (body) => API.req("/api/skills/attempt", { method: "POST", body: JSON.stringify(body) }),

  bookUnit: (unitNo) => API.req(`/api/book/units/${unitNo}`),
  notes: (q = "", tag = "", unit = "") => {
    const params = [`q=${encodeURIComponent(q)}`, `tag=${encodeURIComponent(tag)}`];
    if (unit !== "" && unit !== "all" && unit !== null && unit !== undefined) {
      params.push(`unit=${encodeURIComponent(unit)}`);
    }
    return API.req(`/api/notes?${params.join("&")}`);
  },
  createNote: (body) => API.req("/api/notes", { method: "POST", body: JSON.stringify(body) }),
  updateNote: (id, body) => API.req(`/api/notes/${id}`, { method: "PUT", body: JSON.stringify(body) }),
  deleteNote: (id) => API.req(`/api/notes/${id}`, { method: "DELETE" }),
  noteAddSrs: (id) => API.req(`/api/notes/${id}/srs`, { method: "POST" }),
};
