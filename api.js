/* ==========================================================================
   MATHVERSE - REST API Client
   ========================================================================== */

window.MathAPI = {
  sessionAi: {
    provider: "gemini",
    apiKey: "",
  },

  async request(path, options = {}) {
    const res = await fetch(path, {
      headers: { "Content-Type": "application/json", ...(options.headers || {}) },
      ...options,
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      throw new Error(data.error || `Request failed (${res.status})`);
    }
    return data;
  },

  getHealth() {
    return this.request("/api/health");
  },
  getCurriculum() {
    return this.request("/api/curriculum");
  },
  getQuestions(theorem = "all", difficulty = "all") {
    const qs = new URLSearchParams({ theorem, difficulty });
    return this.request(`/api/questions?${qs.toString()}`);
  },
  submitLabAnswer(questionId, answer) {
    return this.request("/api/lab/submit", {
      method: "POST",
      body: JSON.stringify({ question_id: questionId, answer }),
    });
  },
  getDailyChallenge() {
    return this.request("/api/daily-challenge");
  },
  submitDailyChallenge(answer) {
    return this.request("/api/daily-challenge/submit", {
      method: "POST",
      body: JSON.stringify({ answer }),
    });
  },
  generateQuiz(theorem = "all", count = 5) {
    const qs = new URLSearchParams({ theorem, count: String(count) });
    return this.request(`/api/quiz/generate?${qs.toString()}`);
  },
  submitQuiz(answers, theorem = "all") {
    return this.request("/api/quiz/submit", {
      method: "POST",
      body: JSON.stringify({ answers, theorem }),
    });
  },
  getProgress() {
    return this.request("/api/progress");
  },
  updateProfile(name, avatar) {
    return this.request("/api/progress/profile", {
      method: "POST",
      body: JSON.stringify({ name, avatar }),
    });
  },
  resetProgress() {
    return this.request("/api/progress/reset", { method: "POST", body: "{}" });
  },
  getScoreboard() {
    return this.request("/api/scoreboard");
  },
  analyzeEuler(a, n, exp) {
    return this.request("/api/math/euler", {
      method: "POST",
      body: JSON.stringify({ a, n, exp }),
    });
  },
  analyzeWilson(n) {
    return this.request("/api/math/wilson", {
      method: "POST",
      body: JSON.stringify({ n }),
    });
  },
  analyzeFermat(a, p) {
    return this.request("/api/math/fermat", {
      method: "POST",
      body: JSON.stringify({ a, p }),
    });
  },
  runRsaDemo(p, q, message, e) {
    return this.request("/api/math/rsa", {
      method: "POST",
      body: JSON.stringify({ p, q, message, e }),
    });
  },
  aiExplain(questionId, prompt) {
    return this.request("/api/ai/explain", {
      method: "POST",
      body: JSON.stringify({
        question_id: questionId || null,
        prompt: prompt || null,
        api_key: this.sessionAi.apiKey || undefined,
        provider: this.sessionAi.provider,
      }),
    });
  },
  aiVideoScript(questionId, prompt) {
    return this.request("/api/ai/video-script", {
      method: "POST",
      body: JSON.stringify({
        question_id: questionId || null,
        prompt: prompt || null,
      }),
    });
  },
  aiChat(message, questionId, history) {
    return this.request("/api/ai/chat", {
      method: "POST",
      body: JSON.stringify({
        message,
        question_id: questionId || null,
        history: history || [],
        api_key: this.sessionAi.apiKey || undefined,
        provider: this.sessionAi.provider,
      }),
    });
  },
};
