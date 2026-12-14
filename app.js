/* ==========================================================================
   MATHVERSE - Main Application Controller & Router
   ========================================================================== */

window.MathApp = {
  state: {
    route: "home",
    curriculum: null,
    student: null,
    aiStatus: null,
    activeProblem: null,
  },

  async init() {
    this.spawnFloatingCosmos();

    try {
      const [health, curriculum, progress] = await Promise.all([
        window.MathAPI.getHealth(),
        window.MathAPI.getCurriculum(),
        window.MathAPI.getProgress(),
      ]);
      this.state.aiStatus = health.ai_status;
      this.state.curriculum = curriculum;
      this.state.student = progress.student;
    } catch (err) {
      this.toast(`Backend connection warning: ${err.message}`);
    }

    this.bindGlobalEvents();
    this.syncHeaderAndSidebar();

    // Hide mathematical loader cleanly
    const loader = document.getElementById("app-loader");
    loader.style.opacity = "0";
    setTimeout(() => loader.classList.add("hidden"), 350);

    // Show animated welcome movie on first visit (or let user skip/replay anytime)
    let seen = false;
    try {
      seen = localStorage.getItem("mathverse_intro_seen") === "1";
    } catch {
      seen = false;
    }

    if (!seen) {
      window.MathIntro.start(() => this.navigate("home"));
    } else {
      document.getElementById("intro-stage").classList.add("hidden");
      document.getElementById("app-shell").classList.remove("hidden");
      this.navigate("home");
    }
  },

  spawnFloatingCosmos() {
    const cosmos = document.getElementById("math-cosmos");
    if (!cosmos) return;
    const symbols = ["φ(n)", "≡", "π", "∑", "p", "mod", "a^φ(n)", "(p-1)!", "∞", "∀", "∃"];
    for (let i = 0; i < 16; i++) {
      const el = document.createElement("span");
      el.className = "cosmos-float";
      el.textContent = symbols[i % symbols.length];
      el.style.left = `${(i * 6.5) % 96}%`;
      el.style.fontSize = `${14 + (i % 4) * 5}px`;
      el.style.animationDuration = `${16 + (i % 7) * 4}s`;
      el.style.animationDelay = `-${(i * 2.1) % 18}s`;
      cosmos.appendChild(el);
    }
    for (let j = 0; j < 24; j++) {
      const st = document.createElement("span");
      st.className = "cosmos-star";
      st.style.left = `${(j * 13 + 7) % 98}%`;
      st.style.top = `${(j * 17 + 11) % 95}%`;
      st.style.animationDelay = `${(j * 0.4) % 4}s`;
      cosmos.appendChild(st);
    }
  },

  bindGlobalEvents() {
    document.querySelectorAll("[data-nav]").forEach((el) => {
      el.addEventListener("click", () => {
        this.navigate(el.dataset.nav);
        document.getElementById("sidebar-nav").classList.remove("open");
      });
    });

    document.getElementById("mobile-nav-btn").onclick = () => {
      document.getElementById("sidebar-nav").classList.toggle("open");
    };

    document.getElementById("hdr-ai-btn").onclick = () => this.navigate("aitutor");
    document.getElementById("hdr-replay-intro").onclick = () => {
      window.MathIntro.start(() => this.navigate(this.state.route));
    };

    document.getElementById("edit-profile-btn").onclick = () => this.openProfileModal();
    document.getElementById("close-profile-modal").onclick = () => {
      document.getElementById("profile-modal").classList.add("hidden");
    };

    let selectedAv = "🚀";
    document.querySelectorAll(".av-opt").forEach((btn) => {
      btn.onclick = () => {
        selectedAv = btn.dataset.av;
        document.querySelectorAll(".av-opt").forEach((x) => x.classList.remove("active"));
        btn.classList.add("active");
      };
    });

    document.getElementById("save-profile-btn").onclick = async () => {
      const name = document.getElementById("profile-name-input").value;
      const provider = document.getElementById("ai-provider-select").value;
      const key = document.getElementById("ai-key-input").value.trim();

      window.MathAPI.sessionAi.provider = provider;
      window.MathAPI.sessionAi.apiKey = key;

      try {
        const res = await window.MathAPI.updateProfile(name, selectedAv);
        this.state.student = res.student;
        if (key) {
          this.state.aiStatus = {
            mode: `live-${provider}`,
            label: `Live AI Connected (${provider === "gemini" ? "Gemini" : "OpenAI"} Session Key)`,
            is_live: true,
          };
        }
        this.syncHeaderAndSidebar();
        document.getElementById("profile-modal").classList.add("hidden");
        this.toast("Profile & AI settings saved!");
        this.navigate(this.state.route);
      } catch (err) {
        this.toast(err.message);
      }
    };

    document.getElementById("reset-progress-btn").onclick = async () => {
      try {
        const res = await window.MathAPI.resetProgress();
        this.state.student = res.student;
        this.syncHeaderAndSidebar();
        document.getElementById("profile-modal").classList.add("hidden");
        this.toast("Progress reset cleanly.");
        this.navigate(this.state.route);
      } catch (err) {
        this.toast(err.message);
      }
    };
  },

  openProfileModal() {
    const st = this.state.student;
    if (st) {
      document.getElementById("profile-name-input").value = st.name;
      document.querySelectorAll(".av-opt").forEach((b) => {
        b.classList.toggle("active", b.dataset.av === st.avatar);
      });
    }
    document.getElementById("profile-modal").classList.remove("hidden");
  },

  openAiForProblem(question) {
    this.state.activeProblem = question;
    window.MathAiTutor.explainResult = null;
    this.navigate("aitutor");
  },

  syncHeaderAndSidebar() {
    const st = this.state.student;
    if (st) {
      document.getElementById("hdr-xp").textContent = String(st.xp);
      document.getElementById("hdr-streak").textContent = String(st.streak);
      document.getElementById("side-avatar").textContent = st.avatar || "🚀";
      document.getElementById("side-name").textContent = st.name;
      document.getElementById("side-accuracy").textContent = `${st.accuracy}% Accuracy • ${st.badges.length} Badges`;
    }
    const ai = this.state.aiStatus;
    if (ai) {
      const card = document.getElementById("sidebar-ai-status");
      card.classList.toggle("live", Boolean(ai.is_live));
      document.getElementById("ai-status-label").textContent = ai.label;
    }
  },

  navigate(route) {
    this.state.route = route;
    document.querySelectorAll(".nav-item").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.nav === route);
    });

    const main = document.getElementById("main-content");
    const curr = this.state.curriculum;
    if (!main || !curr) return;

    switch (route) {
      case "home":
        window.MathExtras.renderHome(main, this.state);
        break;
      case "theorems":
        window.MathTheorems.render(main, curr);
        break;
      case "applications":
        window.MathApplications.render(main, curr);
        break;
      case "mathlab":
        window.MathLab.render(main, this.state);
        break;
      case "aitutor":
        window.MathAiTutor.render(main, this.state);
        break;
      case "formulas":
        window.MathExtras.renderFormulas(main, curr);
        break;
      case "daily":
        window.MathExtras.renderDaily(main, this.state);
        break;
      case "quiz":
        window.MathExtras.renderQuiz(main, this.state);
        break;
      case "progress":
        window.MathExtras.renderProgress(main, this.state);
        break;
      case "scoreboard":
        window.MathExtras.renderScoreboard(main);
        break;
      default:
        window.MathExtras.renderHome(main, this.state);
    }
    window.scrollTo({ top: 0, behavior: "smooth" });
  },

  toast(message) {
    const box = document.getElementById("toast-container");
    if (!box) return;
    const item = document.createElement("div");
    item.className = "toast";
    item.textContent = message;
    box.appendChild(item);
    setTimeout(() => item.remove(), 3800);
  },
};

document.addEventListener("DOMContentLoaded", () => {
  window.MathApp.init();
});
