/* ==========================================================================
   MATHVERSE - AI Math Friend (Maya & Aarav)
   Option 1: Explain It to Me
   Option 2: Show Me a Video
   Option 3: Chat With My Math Friend
   ========================================================================== */

window.MathAiTutor = {
  chatHistory: [
    {
      role: "ai",
      text: "Hey, my friend! We're Maya & Aarav, your AI Math Friends! Stuck on Euler, Wilson, or Fermat? Pick a button or ask us anything below — we'll never just drop an answer without explaining why!",
    },
  ],
  explainResult: null,
  activeQuestion: null,

  render(container, appState) {
    const q = appState.activeProblem || null;
    this.activeQuestion = q;
    const status = appState.aiStatus || { label: "Prototype AI Mode (Symbolic Math Engine)", is_live: false };

    container.innerHTML = `
      <div class="page-hero">
        <div>
          <span class="badge-tag ${status.is_live ? "green" : "amber"}">
            ${status.is_live ? "🟢 " + status.label : "🧪 " + status.label}
          </span>
          <h1>AI Math Friend — Maya &amp; Aarav</h1>
          <p>Choose how you want to learn: get a step-by-step breakdown, watch a custom blackboard video, or chat directly about your doubts!</p>
        </div>
        ${
          q
            ? `<div class="viz-box" style="min-height:auto; max-width:420px; align-items:flex-start; padding:0.8rem 1rem;">
                <span class="badge-tag purple">Active Lab Question</span>
                <div style="font-size:0.88rem; font-weight:700;">${q.prompt}</div>
              </div>`
            : ""
        }
      </div>

      <div class="ai-workspace">
        <!-- Left Character Panel + 3 Help Options -->
        <div class="glass-card" style="text-align:center;">
          <div style="display:flex; justify-content:center; gap:0.25rem;">
            <div style="width:125px;">${window.MathCharacters.renderBoySVG({ mood: "happy", speaking: false })}</div>
            <div style="width:125px;">${window.MathCharacters.renderGirlSVG({ mood: "excited", speaking: true, pointing: true })}</div>
          </div>
          <h3 style="margin-bottom:0.25rem;">Aarav &amp; Maya</h3>
          <p class="muted-sm" style="margin-top:0;">Your Patient Math Friends</p>

          <div style="display:flex; flex-direction:column; gap:0.65rem; margin-top:1rem;">
            <button id="ai-opt-explain" class="btn btn-neon" type="button">💡 Option 1: Explain It to Me</button>
            <button id="ai-opt-video" class="btn btn-purple" type="button">🎬 Option 2: Show Me a Video</button>
            <button id="ai-opt-focus-chat" class="btn btn-glass" type="button">💬 Option 3: Chat With My Math Friend</button>
          </div>

          <div class="accuracy-callout" style="text-align:left; margin-top:1rem;">
            <strong>Honest AI Transparency:</strong>
            ${
              status.is_live
                ? "Connected to a real external LLM API plus exact backend verification."
                : "Running in Prototype AI Mode using our built-in Symbolic Number Theory Engine (zero fake answers). Add a Gemini/OpenAI key in Profile Settings or .env for live LLM chat."
            }
          </div>
        </div>

        <!-- Right Interactive Tutor Output + Chat -->
        <div style="display:flex; flex-direction:column; gap:1.2rem;">
          <div id="ai-explain-box" class="glass-card ${this.explainResult ? "" : "hidden"}"></div>

          <div class="glass-card">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.5rem; margin-bottom:0.75rem;">
              <h3 style="margin:0;">💬 Chat With My Math Friend</h3>
              <div style="display:flex; gap:0.4rem; flex-wrap:wrap;">
                <button class="btn btn-glass btn-sm ai-quick-q" data-msg="Why is this formula used?" type="button">Why this formula?</button>
                <button class="btn btn-glass btn-sm ai-quick-q" data-msg="Give me another simpler example" type="button">Simpler example</button>
                <button class="btn btn-glass btn-sm ai-quick-q" data-msg="Where do students usually make mistakes?" type="button">Common mistakes?</button>
              </div>
            </div>

            <div id="ai-chat-window" class="chat-window">
              ${this.chatHistory
                .map((m) => `<div class="chat-msg ${m.role === "user" ? "user" : "ai"}">${this._escape(m.text)}</div>`)
                .join("")}
            </div>

            <div style="display:flex; gap:0.6rem; margin-top:0.85rem;">
              <input id="ai-chat-input" type="text" class="text-input" placeholder="Ask a doubt, e.g. 'Compute 3^25 mod 7' or 'Why gcd(a,n)=1?'" />
              <button id="ai-chat-send" class="btn btn-neon" type="button">Send</button>
            </div>
          </div>
        </div>
      </div>
    `;

    if (this.explainResult) {
      this._renderExplainCard(this.explainResult);
    }

    document.getElementById("ai-opt-explain").onclick = () => this.runExplain(appState);
    document.getElementById("ai-opt-video").onclick = () => this.runVideo(appState);
    document.getElementById("ai-opt-focus-chat").onclick = () => {
      document.getElementById("ai-chat-input").focus();
    };

    const sendChat = async (textOverride) => {
      const inp = document.getElementById("ai-chat-input");
      const msg = (textOverride || inp.value || "").trim();
      if (!msg) return;
      if (!textOverride) inp.value = "";

      this.chatHistory.push({ role: "user", text: msg });
      this._scrollAndPaintChat();

      try {
        const res = await window.MathAPI.aiChat(msg, this.activeQuestion?.id || null, this.chatHistory);
        appState.aiStatus = res.ai_status;
        if (res.student) {
          appState.student = res.student;
          window.MathApp.syncHeaderAndSidebar();
        }
        const stepsSuffix = res.steps && res.steps.length ? "\n\nStep-by-step:\n• " + res.steps.join("\n• ") : "";
        this.chatHistory.push({ role: "ai", text: res.reply + stepsSuffix });
        this._scrollAndPaintChat();
      } catch (err) {
        this.chatHistory.push({ role: "ai", text: `Oops! ${err.message}` });
        this._scrollAndPaintChat();
      }
    };

    document.getElementById("ai-chat-send").onclick = () => sendChat();
    document.getElementById("ai-chat-input").addEventListener("keydown", (e) => {
      if (e.key === "Enter") sendChat();
    });
    container.querySelectorAll(".ai-quick-q").forEach((b) => {
      b.onclick = () => sendChat(b.dataset.msg);
    });
  },

  async runExplain(appState) {
    const box = document.getElementById("ai-explain-box");
    box.classList.remove("hidden");
    box.innerHTML = `<p>Maya & Aarav are writing out the steps for you...</p>`;
    try {
      const res = await window.MathAPI.aiExplain(
        this.activeQuestion?.id || null,
        this.activeQuestion ? null : "Explain Euler's Theorem with an example"
      );
      this.explainResult = res;
      if (res.student) {
        appState.student = res.student;
        window.MathApp.syncHeaderAndSidebar();
      }
      this._renderExplainCard(res);
      window.MathCharacters.speak(res.summary, "Maya", 1.0);
    } catch (err) {
      box.innerHTML = `<div class="feedback-box bad">${err.message}</div>`;
    }
  },

  _renderExplainCard(res) {
    const box = document.getElementById("ai-explain-box");
    if (!box) return;
    box.classList.remove("hidden");
    box.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.5rem;">
        <span class="badge-tag">${res.theorem}</span>
        <span class="muted-sm">${res.ai_status?.label || ""}</span>
      </div>
      <h3 style="margin:0.35rem 0;">${res.headline}</h3>
      <p style="line-height:1.55;">${res.summary}</p>
      <ol class="step-list">
        ${(res.steps || []).map((s, i) => `<li><span class="step-num">${i + 1}</span><span>${s}</span></li>`).join("")}
      </ol>
    `;
  },

  async runVideo(appState) {
    try {
      const res = await window.MathAPI.aiVideoScript(
        this.activeQuestion?.id || null,
        this.activeQuestion ? null : "3^4 mod 10"
      );
      if (res.student) {
        appState.student = res.student;
        window.MathApp.syncHeaderAndSidebar();
      }
      window.MathVideoPlayer.open(res, res.ai_status?.label || "Prototype AI Video");
    } catch (err) {
      window.MathApp.toast(err.message);
    }
  },

  _scrollAndPaintChat() {
    const win = document.getElementById("ai-chat-window");
    if (!win) return;
    win.innerHTML = this.chatHistory
      .map((m) => `<div class="chat-msg ${m.role === "user" ? "user" : "ai"}">${this._escape(m.text)}</div>`)
      .join("");
    win.scrollTop = win.scrollHeight;
  },

  _escape(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  },
};
