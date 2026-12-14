/* ==========================================================================
   MATHVERSE - Additional Features:
   Home Dashboard, Formula Library, Daily Challenge, Quiz Zone,
   Learning Progress Dashboard & Achievement Badges, Student Scoreboard
   ========================================================================== */

window.MathExtras = {
  renderHome(container, appState) {
    const st = appState.student;
    const pct = Math.round((st.solved_ids.length / Math.max(st.total_questions, 1)) * 100);

    container.innerHTML = `
      <div class="page-hero">
        <div>
          <span class="badge-tag">MATHVERSE – Beyond The Numbers</span>
          <h1>Where Every Problem Becomes an Adventure!</h1>
          <p>Explore Euler's, Wilson's, and Fermat's Little Theorem through interactive clocks, digital locks, educational videos, and friendly AI tutoring with Maya &amp; Aarav.</p>
          <div style="display:flex; gap:0.7rem; flex-wrap:wrap; margin-top:1rem;">
            <button class="btn btn-neon" data-go="theorems" type="button">✨ Explore Theorems</button>
            <button class="btn btn-purple" data-go="applications" type="button">🎬 Real-World Videos</button>
            <button class="btn btn-glass" data-go="mathlab" type="button">🧪 Enter The Math Lab</button>
          </div>
        </div>
        <div style="display:flex; align-items:flex-end; gap:0.35rem;">
          <div style="width:115px;">${window.MathCharacters.renderBoySVG({ mood: "happy", pointing: true })}</div>
          <div style="width:115px;">${window.MathCharacters.renderGirlSVG({ mood: "excited" })}</div>
        </div>
      </div>

      <div class="grid-3" style="margin-bottom:1.2rem;">
        <div class="glass-card interactive" data-go="theorems" style="cursor:pointer;">
          <span class="badge-tag">Theorem 1</span>
          <h3>🔑 Euler's Theorem</h3>
          <div class="formula-banner" style="font-size:0.9rem;">a^φ(n) ≡ 1 (mod n)</div>
          <p class="muted-sm">Count coprime cycles and see how Euler's Theorem proves RSA public-key encryption works!</p>
        </div>

        <div class="glass-card interactive" data-go="theorems" data-tab="wilson" style="cursor:pointer;">
          <span class="badge-tag purple">Theorem 2</span>
          <h3>🪞 Wilson's Theorem</h3>
          <div class="formula-banner" style="font-size:0.9rem;">(p - 1)! ≡ -1 (mod p)</div>
          <p class="muted-sm">Watch inverse pairs lock together on prime clocks—and why primes form clean algebraic fields.</p>
        </div>

        <div class="glass-card interactive" data-go="theorems" data-tab="fermat" style="cursor:pointer;">
          <span class="badge-tag green">Theorem 3</span>
          <h3>⚡ Fermat's Little Theorem</h3>
          <div class="formula-banner" style="font-size:0.9rem;">a^(p - 1) ≡ 1 (mod p)</div>
          <p class="muted-sm">Trace lightning power cycles, compute instant inverses, and spot Carmichael impostors!</p>
        </div>
      </div>

      <div class="grid-2">
        <div class="glass-card">
          <h3>📊 Your Learning Snapshot</h3>
          <div style="display:flex; justify-content:space-between; font-size:0.9rem; font-weight:700; margin-top:0.5rem;">
            <span>Lab Problems Mastered</span>
            <span>${st.solved_ids.length} / ${st.total_questions} (${pct}%)</span>
          </div>
          <div class="progress-bar-track"><div class="progress-bar-fill" style="width:${pct}%"></div></div>
          <div style="display:grid; grid-template-columns:repeat(3, 1fr); gap:0.75rem; margin-top:1rem;">
            <div class="viz-box" style="min-height:86px;">
              <div style="font-size:1.4rem; font-weight:800; color:var(--neon-cyan);">${st.xp}</div>
              <div class="muted-sm">Total XP</div>
            </div>
            <div class="viz-box" style="min-height:86px;">
              <div style="font-size:1.4rem; font-weight:800; color:var(--amber-neon);">${st.accuracy}%</div>
              <div class="muted-sm">Accuracy</div>
            </div>
            <div class="viz-box" style="min-height:86px;">
              <div style="font-size:1.4rem; font-weight:800; color:var(--mint-neon);">${st.badges.length}</div>
              <div class="muted-sm">Badges</div>
            </div>
          </div>
        </div>

        <div class="glass-card">
          <h3>🚀 Quick Jump Adventures</h3>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:0.75rem; margin-top:0.75rem;">
            <button class="btn btn-glass" data-go="daily" type="button">📅 Daily Challenge</button>
            <button class="btn btn-glass" data-go="quiz" type="button">🎯 Quiz Zone</button>
            <button class="btn btn-glass" data-go="formulas" type="button">📚 Formula Library</button>
            <button class="btn btn-glass" data-go="scoreboard" type="button">🏆 Scoreboard</button>
          </div>
          <div class="accuracy-callout" style="margin-top:1rem;">
            <strong>Tip:</strong> Stuck on any question? Click <strong>"I'M STUCK! HELP ME."</strong> inside The Math Lab for a personalized step-by-step guide, animated video, or AI chat!
          </div>
        </div>
      </div>
    `;

    container.querySelectorAll("[data-go]").forEach((el) => {
      el.addEventListener("click", () => {
        if (el.dataset.tab) {
          window.MathTheorems.activeTab = el.dataset.tab;
        }
        window.MathApp.navigate(el.dataset.go);
      });
    });
  },

  renderFormulas(container, curriculum) {
    const formulas = curriculum.formulas || [];
    container.innerHTML = `
      <div class="page-hero">
        <div>
          <span class="badge-tag">Quick Reference Vault</span>
          <h1>Formula Library</h1>
          <p>Every formula from Euler's, Wilson's, and Fermat's Little Theorem—alongside when to use it and a worked pocket example.</p>
        </div>
      </div>
      <div class="grid-2">
        ${formulas
          .map(
            (f) => `
          <div class="glass-card interactive">
            <span class="badge-tag purple">${f.theorem}</span>
            <h3>${f.title}</h3>
            <div class="formula-banner">${f.formula}</div>
            <p class="muted-sm"><strong>When to use:</strong> ${f.when_to_use}</p>
            <div class="viz-box" style="min-height:auto; align-items:flex-start; padding:0.7rem 0.9rem;">
              <span class="mono-sm" style="color:#6ee7b7;">Example: ${f.example}</span>
            </div>
          </div>
        `
          )
          .join("")}
      </div>
    `;
  },

  async renderDaily(container, appState) {
    container.innerHTML = `<div class="glass-card">Loading today's Daily Mathematical Challenge...</div>`;
    try {
      const data = await window.MathAPI.getDailyChallenge();
      const ch = data.challenge;
      container.innerHTML = `
        <div class="page-hero">
          <div>
            <span class="badge-tag amber">Fresh Daily Puzzle • +${ch.xp_reward} XP</span>
            <h1>${ch.title}</h1>
            <p>A new modular number theory challenge generated for ${ch.date}. Solve it to earn the Daily Challenger badge!</p>
          </div>
          ${ch.completed ? `<span class="badge-tag green" style="font-size:0.95rem;">✓ Completed Today</span>` : ""}
        </div>

        <div class="glass-card">
          <span class="badge-tag">${ch.theorem.toUpperCase()}</span>
          <h2 style="margin-top:0.35rem;">${ch.prompt}</h2>
          <p class="muted-sm"><strong>Hint:</strong> ${ch.hint}</p>

          <div class="controls-inline" style="max-width:420px;">
            <label class="field-label">Your Answer
              <input id="daily-ans-input" type="text" class="text-input mono" placeholder="Enter integer..." />
            </label>
            <button id="daily-submit-btn" class="btn btn-neon" type="button">Submit Daily Answer</button>
          </div>
          <div id="daily-feedback"></div>
        </div>
      `;

      document.getElementById("daily-submit-btn").onclick = async () => {
        const val = document.getElementById("daily-ans-input").value.trim();
        if (!val) {
          window.MathApp.toast("Enter an answer first!");
          return;
        }
        try {
          const res = await window.MathAPI.submitDailyChallenge(val);
          appState.student = res.student;
          window.MathApp.syncHeaderAndSidebar();
          if (res.newly_unlocked_badges?.length) {
            res.newly_unlocked_badges.forEach((b) => window.MathApp.toast(`🏅 Badge Unlocked: ${b.icon} ${b.title}!`));
          }
          document.getElementById("daily-feedback").innerHTML = `
            <div class="feedback-box ${res.correct ? "ok" : "bad"}">
              <div style="font-weight:800; margin-bottom:0.4rem;">
                ${res.correct ? `🎉 Nailed Today's Challenge! (+${res.xp_gained} XP)` : `Not quite! Correct answer is ${res.correct_answer}.`}
              </div>
              <ol class="step-list">
                ${res.steps.map((s, i) => `<li><span class="step-num">${i + 1}</span><span>${s}</span></li>`).join("")}
              </ol>
            </div>
          `;
        } catch (err) {
          window.MathApp.toast(err.message);
        }
      };
    } catch (err) {
      container.innerHTML = `<div class="feedback-box bad">${err.message}</div>`;
    }
  },

  quizState: { questions: [], answers: {}, result: null, topic: "all" },

  async renderQuiz(container, appState) {
    const startQuiz = async (topic) => {
      this.quizState.topic = topic;
      this.quizState.answers = {};
      this.quizState.result = null;
      const data = await window.MathAPI.generateQuiz(topic, 5);
      this.quizState.questions = data.questions || [];
      paintQuiz();
    };

    const paintQuiz = () => {
      const qs = this.quizState.questions;
      const res = this.quizState.result;

      container.innerHTML = `
        <div class="page-hero">
          <div>
            <span class="badge-tag purple">Timed-Free Mastery Check</span>
            <h1>Quiz Zone</h1>
            <p>Test yourself on a randomized 5-question mix! Score 80%+ to unlock the Quiz Zone Champion badge.</p>
          </div>
          <div class="tab-row" style="margin:0;">
            <button class="tab-btn ${this.quizState.topic === "all" ? "active" : ""}" data-qt="all">Mixed</button>
            <button class="tab-btn ${this.quizState.topic === "euler" ? "active" : ""}" data-qt="euler">Euler</button>
            <button class="tab-btn ${this.quizState.topic === "wilson" ? "active" : ""}" data-qt="wilson">Wilson</button>
            <button class="tab-btn ${this.quizState.topic === "fermat" ? "active" : ""}" data-qt="fermat">Fermat</button>
          </div>
        </div>

        ${
          res
            ? `<div class="glass-card" style="margin-bottom:1.2rem;">
                <h2>🏆 Quiz Result: ${res.score} / ${res.total} (${res.percent}%) &nbsp;•&nbsp; +${res.xp_gained} XP</h2>
                <div style="display:flex; flex-direction:column; gap:0.85rem; margin-top:1rem;">
                  ${res.results
                    .map(
                      (r, i) => `
                    <div class="feedback-box ${r.correct ? "ok" : "bad"}" style="margin-top:0;">
                      <div><strong>Q${i + 1}:</strong> ${r.prompt}</div>
                      <div class="muted-sm" style="margin:0.3rem 0;">
                        Your answer: <span class="mono">${r.user_answer || "(blank)"}</span> &nbsp;|&nbsp;
                        Correct: <span class="mono">${r.correct_answer}</span>
                      </div>
                      <ol class="step-list">
                        ${r.steps.map((s, idx) => `<li><span class="step-num">${idx + 1}</span><span>${s}</span></li>`).join("")}
                      </ol>
                    </div>
                  `
                    )
                    .join("")}
                </div>
                <button id="quiz-retry-btn" class="btn btn-neon" style="margin-top:1rem;" type="button">🔄 New Quiz Run</button>
              </div>`
            : `<div style="display:flex; flex-direction:column; gap:1rem;">
                ${qs
                  .map(
                    (q, i) => `
                  <div class="glass-card">
                    <div style="display:flex; justify-content:space-between; gap:0.5rem;">
                      <span class="badge-tag">${q.theorem.toUpperCase()} • ${q.difficulty}</span>
                      <span class="mono-sm">Question ${i + 1} of ${qs.length}</span>
                    </div>
                    <h3 style="margin-top:0.5rem;">${q.prompt}</h3>
                    ${
                      q.type === "mcq"
                        ? `<div class="option-grid">
                            ${(q.options || [])
                              .map(
                                (opt) => `<button type="button" class="mcq-btn ${this.quizState.answers[q.id] === opt ? "selected" : ""}" data-qid="${q.id}" data-opt="${opt.replace(/"/g, "&quot;")}">${opt}</button>`
                              )
                              .join("")}
                          </div>`
                        : `<input type="text" class="text-input mono quiz-num-inp" data-qid="${q.id}" value="${this.quizState.answers[q.id] || ""}" placeholder="Enter answer..." style="max-width:260px;" />`
                    }
                  </div>
                `
                  )
                  .join("")}
                <div>
                  <button id="quiz-submit-all" class="btn btn-neon" type="button">🚀 Grade My Quiz</button>
                </div>
              </div>`
        }
      `;

      container.querySelectorAll("[data-qt]").forEach((b) => {
        b.onclick = () => startQuiz(b.dataset.qt);
      });

      container.querySelectorAll(".mcq-btn").forEach((b) => {
        b.onclick = () => {
          this.quizState.answers[b.dataset.qid] = b.dataset.opt;
          paintQuiz();
        };
      });

      container.querySelectorAll(".quiz-num-inp").forEach((inp) => {
        inp.oninput = () => {
          this.quizState.answers[inp.dataset.qid] = inp.value;
        };
      });

      const retryBtn = document.getElementById("quiz-retry-btn");
      if (retryBtn) retryBtn.onclick = () => startQuiz(this.quizState.topic);

      const subBtn = document.getElementById("quiz-submit-all");
      if (subBtn) {
        subBtn.onclick = async () => {
          const payload = {};
          qs.forEach((q) => {
            payload[q.id] = this.quizState.answers[q.id] || "";
          });
          try {
            const out = await window.MathAPI.submitQuiz(payload, this.quizState.topic);
            this.quizState.result = out;
            appState.student = out.student;
            window.MathApp.syncHeaderAndSidebar();
            if (out.newly_unlocked_badges?.length) {
              out.newly_unlocked_badges.forEach((b) => window.MathApp.toast(`🏅 Badge Unlocked: ${b.icon} ${b.title}!`));
            }
            paintQuiz();
          } catch (err) {
            window.MathApp.toast(err.message);
          }
        };
      }
    };

    if (this.quizState.questions.length === 0) {
      await startQuiz(this.quizState.topic);
    } else {
      paintQuiz();
    }
  },

  renderProgress(container, appState) {
    const st = appState.student;
    const th = st.by_theorem;
    const df = st.by_difficulty;

    const barRow = (label, solved, total) => {
      const pct = Math.round((solved / Math.max(total, 1)) * 100);
      return `
        <div style="margin-bottom:0.85rem;">
          <div style="display:flex; justify-content:space-between; font-size:0.88rem; font-weight:700;">
            <span>${label}</span>
            <span>${solved} / ${total} (${pct}%)</span>
          </div>
          <div class="progress-bar-track"><div class="progress-bar-fill" style="width:${pct}%"></div></div>
        </div>
      `;
    };

    container.innerHTML = `
      <div class="page-hero">
        <div>
          <span class="badge-tag green">Analytics &amp; Achievements</span>
          <h1>Learning Progress &amp; Badges</h1>
          <p>Track your mastery across Euler, Wilson, and Fermat's theorems and collect every Achievement Badge!</p>
        </div>
      </div>

      <div class="grid-2" style="margin-bottom:1.2rem;">
        <div class="glass-card">
          <h3>Mastery by Theorem</h3>
          ${barRow("🔑 Euler's Theorem", th.euler.solved, th.euler.total)}
          ${barRow("🪞 Wilson's Theorem", th.wilson.solved, th.wilson.total)}
          ${barRow("⚡ Fermat's Little Theorem", th.fermat.solved, th.fermat.total)}
        </div>

        <div class="glass-card">
          <h3>Mastery by Difficulty</h3>
          ${barRow("Beginner", df.beginner.solved, df.beginner.total)}
          ${barRow("Intermediate", df.intermediate.solved, df.intermediate.total)}
          ${barRow("Advanced", df.advanced.solved, df.advanced.total)}
          ${barRow("🔥 Challenge Zone", df.challenge.solved, df.challenge.total)}
        </div>
      </div>

      <div class="glass-card">
        <h3>🏅 Achievement Badges (${st.badges.length} / ${st.badges_detail.length} Unlocked)</h3>
        <div class="grid-3" style="margin-top:0.85rem;">
          ${st.badges_detail
            .map(
              (b) => `
            <div class="badge-card ${b.unlocked ? "unlocked" : ""}">
              <div class="badge-icon">${b.icon}</div>
              <div>
                <div style="font-weight:800;">${b.title}</div>
                <div class="muted-sm">${b.description}</div>
                <div style="font-size:0.74rem; color:${b.unlocked ? "var(--mint-neon)" : "var(--lavender-mid)"}; margin-top:0.25rem; font-weight:700;">
                  ${b.unlocked ? "✓ UNLOCKED" : "Goal: " + b.requirement}
                </div>
              </div>
            </div>
          `
            )
            .join("")}
        </div>
      </div>
    `;
  },

  async renderScoreboard(container) {
    container.innerHTML = `<div class="glass-card">Loading Student Scoreboard...</div>`;
    try {
      const data = await window.MathAPI.getScoreboard();
      const rows = data.scoreboard || [];
      container.innerHTML = `
        <div class="page-hero">
          <div>
            <span class="badge-tag amber">Classroom Leaderboard</span>
            <h1>Student Scoreboard</h1>
            <p>Solve Lab problems, Daily Challenges, and Quizzes to climb past Maya, Aarav, and Leo!</p>
          </div>
          <button id="sb-edit-name" class="btn btn-neon" type="button">✎ Customize My Name</button>
        </div>

        <div class="glass-card" style="overflow-x:auto;">
          <table class="score-table">
            <thead>
              <tr>
                <th>Rank</th>
                <th>Student</th>
                <th>XP</th>
                <th>Solved</th>
                <th>Accuracy</th>
                <th>Streak</th>
                <th>Badges</th>
              </tr>
            </thead>
            <tbody>
              ${rows
                .map(
                  (r) => `
                <tr class="${r.is_current_user ? "score-row-you" : ""}">
                  <td><strong>#${r.rank}</strong></td>
                  <td>${r.avatar} <strong>${r.name}</strong> ${r.is_current_user ? `<span class="badge-tag" style="margin:0 0 0 0.4rem;">YOU</span>` : ""}</td>
                  <td class="mono" style="color:var(--neon-cyan); font-weight:700;">${r.xp}</td>
                  <td>${r.solved_count}</td>
                  <td>${r.accuracy}%</td>
                  <td>🔥 ${r.streak}</td>
                  <td>🏅 ${r.badges_count}</td>
                </tr>
              `
                )
                .join("")}
            </tbody>
          </table>
        </div>
      `;

      document.getElementById("sb-edit-name").onclick = () => window.MathApp.openProfileModal();
    } catch (err) {
      container.innerHTML = `<div class="feedback-box bad">${err.message}</div>`;
    }
  },
};
