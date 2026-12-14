/* ==========================================================================
   MATHVERSE - THE MATH LAB (Interactive Problem-Solving Lab)
   ========================================================================== */

window.MathLab = {
  theoremFilter: "all",
  diffFilter: "beginner",
  questions: [],
  currentIndex: 0,
  selectedOption: "",
  lastFeedback: null,

  async render(container, appState) {
    container.innerHTML = `
      <div class="page-hero">
        <div>
          <span class="badge-tag amber">Interactive Problem-Solving Lab</span>
          <h1>THE MATH LAB</h1>
          <p>Sharpen your skills across four difficulty tiers. Earn XP, track your theorem progress, and tap <strong>I'M STUCK! HELP ME.</strong> anytime!</p>
        </div>
        <div style="min-width:220px;">
          <div style="display:flex; justify-content:space-between; font-size:0.85rem; font-weight:700;">
            <span>Overall Lab Mastery</span>
            <span>${appState.student.solved_ids.length} / ${appState.student.total_questions}</span>
          </div>
          <div class="progress-bar-track">
            <div class="progress-bar-fill" style="width:${Math.round((appState.student.solved_ids.length / Math.max(appState.student.total_questions, 1)) * 100)}%"></div>
          </div>
        </div>
      </div>

      <div class="glass-card" style="margin-bottom:1.2rem;">
        <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:1rem;">
          <div>
            <div class="field-label">Difficulty Tier</div>
            <div class="tab-row" style="margin-bottom:0;">
              ${["beginner", "intermediate", "advanced", "challenge"]
                .map(
                  (d) => `<button class="tab-btn ${this.diffFilter === d ? "active" : ""}" data-diff="${d}">
                    ${d === "challenge" ? "🔥 Challenge Zone" : d[0].toUpperCase() + d.slice(1)}
                  </button>`
                )
                .join("")}
            </div>
          </div>

          <div>
            <div class="field-label">Theorem Topic</div>
            <div class="tab-row" style="margin-bottom:0;">
              <button class="tab-btn ${this.theoremFilter === "all" ? "active" : ""}" data-th="all">All</button>
              <button class="tab-btn ${this.theoremFilter === "euler" ? "active" : ""}" data-th="euler">Euler</button>
              <button class="tab-btn ${this.theoremFilter === "wilson" ? "active" : ""}" data-th="wilson">Wilson</button>
              <button class="tab-btn ${this.theoremFilter === "fermat" ? "active" : ""}" data-th="fermat">Fermat</button>
            </div>
          </div>
        </div>
      </div>

      <div id="lab-problem-stage" class="glass-card">Loading problems...</div>
    `;

    container.querySelectorAll("[data-diff]").forEach((btn) => {
      btn.onclick = () => {
        this.diffFilter = btn.dataset.diff;
        this.currentIndex = 0;
        this.lastFeedback = null;
        this.selectedOption = "";
        this.render(container, appState);
      };
    });

    container.querySelectorAll("[data-th]").forEach((btn) => {
      btn.onclick = () => {
        this.theoremFilter = btn.dataset.th;
        this.currentIndex = 0;
        this.lastFeedback = null;
        this.selectedOption = "";
        this.render(container, appState);
      };
    });

    await this.loadAndDrawQuestion(container, appState);
  },

  async loadAndDrawQuestion(container, appState) {
    const stage = document.getElementById("lab-problem-stage");
    try {
      const data = await window.MathAPI.getQuestions(this.theoremFilter, this.diffFilter);
      this.questions = data.questions || [];
      if (this.questions.length === 0) {
        stage.innerHTML = `<p>No problems match this filter yet. Try choosing "All" theorems!</p>`;
        return;
      }
      if (this.currentIndex >= this.questions.length) this.currentIndex = 0;
      const q = this.questions[this.currentIndex];
      appState.activeProblem = q;

      const theoremName =
        q.theorem === "euler" ? "Euler's Theorem" : q.theorem === "wilson" ? "Wilson's Theorem" : "Fermat's Little Theorem";

      const pills = this.questions
        .map((item, idx) => {
          const active = idx === this.currentIndex;
          const solved = item.solved;
          return `<button class="btn btn-sm ${active ? "btn-neon" : "btn-glass"} lab-q-jump" data-idx="${idx}" type="button">
            ${solved ? "✓ " : ""}Q${idx + 1}
          </button>`;
        })
        .join("");

      const inputBlock =
        q.type === "mcq"
          ? `<div class="option-grid">
              ${(q.options || [])
                .map(
                  (opt) => `<button type="button" class="mcq-btn ${this.selectedOption === opt ? "selected" : ""}" data-opt="${opt.replace(/"/g, "&quot;")}">${opt}</button>`
                )
                .join("")}
            </div>`
          : `<div class="controls-inline" style="max-width:340px;">
              <label class="field-label">Your Numerical Answer
                <input id="lab-num-input" type="text" class="text-input mono" placeholder="Type number e.g. 4" autocomplete="off" />
              </label>
            </div>`;

      const fbHtml = this.lastFeedback
        ? `<div class="feedback-box ${this.lastFeedback.correct ? "ok" : "bad"}">
            <div style="font-weight:800; font-size:1.05rem; margin-bottom:0.4rem;">
              ${this.lastFeedback.correct ? `🎉 Awesome! Correct! (+${this.lastFeedback.xp_gained} XP)` : `💡 Not quite yet — let's check the reasoning!`}
            </div>
            <div class="muted-sm" style="margin-bottom:0.5rem;">
              <strong>Verified Answer:</strong> <span class="mono">${this.lastFeedback.correct_answer}</span>
            </div>
            <ol class="step-list">
              ${this.lastFeedback.steps.map((s, i) => `<li><span class="step-num">${i + 1}</span><span>${s}</span></li>`).join("")}
            </ol>
          </div>`
        : "";

      stage.innerHTML = `
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.75rem; margin-bottom:1rem;">
          <div style="display:flex; gap:0.45rem; flex-wrap:wrap;">${pills}</div>
          <div style="display:flex; gap:0.45rem;">
            <span class="badge-tag">${theoremName}</span>
            <span class="badge-tag purple">${q.difficulty.toUpperCase()}</span>
            ${q.solved ? `<span class="badge-tag green">✓ Solved</span>` : ""}
          </div>
        </div>

        <h2 style="font-size:1.35rem; line-height:1.4; margin-bottom:0.9rem;">${q.prompt}</h2>

        ${inputBlock}

        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.75rem; margin-top:1rem;">
          <div style="display:flex; gap:0.65rem; flex-wrap:wrap;">
            <button id="lab-submit-btn" class="btn btn-neon" type="button">✓ Submit Answer</button>
            <button id="lab-stuck-btn" class="btn btn-stuck" type="button">🆘 I'M STUCK! HELP ME.</button>
          </div>
          <div style="display:flex; gap:0.5rem;">
            <button id="lab-prev-btn" class="btn btn-glass btn-sm" type="button">← Prev</button>
            <button id="lab-next-btn" class="btn btn-glass btn-sm" type="button">Next →</button>
          </div>
        </div>

        ${fbHtml}
      `;

      stage.querySelectorAll(".lab-q-jump").forEach((b) => {
        b.onclick = () => {
          this.currentIndex = Number(b.dataset.idx);
          this.selectedOption = "";
          this.lastFeedback = null;
          this.loadAndDrawQuestion(container, appState);
        };
      });

      stage.querySelectorAll(".mcq-btn").forEach((b) => {
        b.onclick = () => {
          this.selectedOption = b.dataset.opt;
          stage.querySelectorAll(".mcq-btn").forEach((x) => x.classList.remove("selected"));
          b.classList.add("selected");
        };
      });

      document.getElementById("lab-prev-btn").onclick = () => {
        this.currentIndex = (this.currentIndex - 1 + this.questions.length) % this.questions.length;
        this.selectedOption = "";
        this.lastFeedback = null;
        this.loadAndDrawQuestion(container, appState);
      };

      document.getElementById("lab-next-btn").onclick = () => {
        this.currentIndex = (this.currentIndex + 1) % this.questions.length;
        this.selectedOption = "";
        this.lastFeedback = null;
        this.loadAndDrawQuestion(container, appState);
      };

      document.getElementById("lab-stuck-btn").onclick = () => {
        window.MathApp.openAiForProblem(q);
      };

      const submitFn = async () => {
        const answer = q.type === "mcq" ? this.selectedOption : document.getElementById("lab-num-input")?.value || "";
        if (!String(answer).trim()) {
          window.MathApp.toast("Please enter or select an answer first!");
          return;
        }
        try {
          const res = await window.MathAPI.submitLabAnswer(q.id, answer);
          this.lastFeedback = res;
          appState.student = res.student;
          window.MathApp.syncHeaderAndSidebar();
          if (res.newly_unlocked_badges?.length) {
            res.newly_unlocked_badges.forEach((b) => window.MathApp.toast(`🏅 Badge Unlocked: ${b.icon} ${b.title}!`));
          }
          await this.loadAndDrawQuestion(container, appState);
        } catch (err) {
          window.MathApp.toast(err.message);
        }
      };

      document.getElementById("lab-submit-btn").onclick = submitFn;
      const numInp = document.getElementById("lab-num-input");
      if (numInp) {
        numInp.addEventListener("keydown", (e) => {
          if (e.key === "Enter") submitFn();
        });
      }
    } catch (err) {
      stage.innerHTML = `<div class="feedback-box bad">${err.message}</div>`;
    }
  },
};
