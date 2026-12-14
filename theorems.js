/* ==========================================================================
   MATHVERSE - Explore The Three Theorems (Euler, Wilson, Fermat)
   Three visually distinct interactive labs backed by /api/math/*
   ========================================================================== */

window.MathTheorems = {
  activeTab: "euler",

  render(container, curriculum) {
    const theorems = curriculum.theorems;
    const t = theorems[this.activeTab];

    container.innerHTML = `
      <div class="page-hero">
        <div>
          <span class="badge-tag">Interactive Theorem Worlds</span>
          <h1>Explore The Three Theorems</h1>
          <p>Don't just memorize symbols! Experiment with live modular clocks, inverse pairing circles, digital padlocks, and power cycles.</p>
        </div>
        <div class="tab-row" style="margin:0;">
          <button class="tab-btn ${this.activeTab === "euler" ? "active" : ""}" data-th="euler">🔑 Euler's Theorem</button>
          <button class="tab-btn ${this.activeTab === "wilson" ? "active" : ""}" data-th="wilson">🪞 Wilson's Theorem</button>
          <button class="tab-btn ${this.activeTab === "fermat" ? "active" : ""}" data-th="fermat">⚡ Fermat's Little</button>
        </div>
      </div>

      <div id="theorem-stage"></div>
    `;

    container.querySelectorAll("[data-th]").forEach((btn) => {
      btn.addEventListener("click", () => {
        this.activeTab = btn.dataset.th;
        this.render(container, curriculum);
      });
    });

    const stage = document.getElementById("theorem-stage");
    if (this.activeTab === "euler") {
      this.renderEulerLab(stage, t);
    } else if (this.activeTab === "wilson") {
      this.renderWilsonLab(stage, t);
    } else {
      this.renderFermatLab(stage, t);
    }
  },

  renderEulerLab(stage, t) {
    stage.innerHTML = `
      <div class="grid-2">
        <div class="glass-card">
          <span class="badge-tag">World 1 • Electric Blue Lab</span>
          <h2>${t.name}</h2>
          <p class="muted-sm">${t.subtitle}</p>
          <div class="formula-banner">${t.formula}</div>
          <p>${t.simple_explanation}</p>
          <div class="accuracy-callout">
            <strong>Real-World Accuracy:</strong> ${t.real_world_accuracy}
          </div>
          <h4 style="margin-bottom:0.4rem;">Animated Step-by-Step Example: ${t.example.title}</h4>
          <ol class="step-list">
            ${t.example.steps.map((s, i) => `<li><span class="step-num">${i + 1}</span><span>${s}</span></li>`).join("")}
          </ol>
        </div>

        <div class="glass-card">
          <h3>Interactive Euler Totient &amp; Exponent Explorer</h3>
          <p class="muted-sm">Choose base <code>a</code>, clock size <code>n</code>, and an optional big exponent to reduce!</p>
          <div class="controls-inline">
            <label class="field-label">Base (a)
              <input id="eu-a" type="number" class="text-input" value="3" min="1" max="500" />
            </label>
            <label class="field-label">Modulus (n)
              <input id="eu-n" type="number" class="text-input" value="10" min="2" max="120" />
            </label>
            <label class="field-label">Exponent (optional)
              <input id="eu-exp" type="number" class="text-input" value="22" min="0" max="10000" />
            </label>
            <button id="eu-run" class="btn btn-neon" type="button">Calculate φ(n)</button>
          </div>
          <div id="eu-output" class="viz-box">Loading Euler explorer...</div>
        </div>
      </div>

      <div class="glass-card" style="margin-top:1.2rem;">
        <span class="badge-tag green">Cryptography Demo • Powered by Euler's Theorem</span>
        <h3>Interactive RSA Digital Padlock Simulator</h3>
        <p class="muted-sm">Pick two small prime numbers <code>p</code> and <code>q</code>, type a secret number <code>m</code>, and watch Euler's Theorem lock and unlock your message!</p>
        <div class="controls-inline">
          <label class="field-label">Prime p
            <select id="rsa-p" class="text-input">
              <option value="3" selected>3</option>
              <option value="5">5</option>
              <option value="7">7</option>
              <option value="11">11</option>
            </select>
          </label>
          <label class="field-label">Prime q
            <select id="rsa-q" class="text-input">
              <option value="11" selected>11</option>
              <option value="13">13</option>
              <option value="17">17</option>
              <option value="19">19</option>
            </select>
          </label>
          <label class="field-label">Secret Message (m)
            <input id="rsa-m" type="number" class="text-input" value="4" min="1" max="150" />
          </label>
          <button id="rsa-run" class="btn btn-purple" type="button">🔐 Lock &amp; Unlock Message</button>
        </div>
        <div id="rsa-output"></div>
      </div>
    `;

    const runEuler = async () => {
      const a = Number(document.getElementById("eu-a").value || 3);
      const n = Number(document.getElementById("eu-n").value || 10);
      const expRaw = document.getElementById("eu-exp").value;
      const out = document.getElementById("eu-output");
      try {
        const res = await window.MathAPI.analyzeEuler(a, n, expRaw === "" ? null : Number(expRaw));
        const chips = Array.from({ length: Math.min(n, 48) }, (_, i) => i + 1)
          .map((k) => {
            const isCop = res.totient_info.coprimes.includes(k);
            return `<span class="num-chip ${isCop ? "coprime" : ""}">${k}</span>`;
          })
          .join("");

        out.innerHTML = `
          <div style="width:100%;">
            <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:0.5rem; margin-bottom:0.5rem;">
              <span class="badge-tag ${res.coprime ? "green" : "amber"}">
                ${res.coprime ? `gcd(${res.a}, ${res.n}) = 1 ✓ Coprime` : `gcd(${res.a}, ${res.n}) = ${res.gcd} ✗ Not Coprime`}
              </span>
              <span class="mono" style="color:var(--neon-cyan); font-weight:700;">φ(${res.n}) = ${res.phi}</span>
            </div>
            <div class="formula-banner" style="margin:0.4rem 0;">
              ${res.a}^${res.phi} ≡ ${res.a_phi_mod_n} (mod ${res.n})
              ${res.exp_reduction ? ` &nbsp;|&nbsp; ${res.a}^${res.exp_reduction.exp} ≡ ${res.exp_reduction.result} (mod ${res.n})` : ""}
            </div>
            <div class="muted-sm">Coprime numbers highlighted in glowing cyan (1..${Math.min(n, 48)}):</div>
            <div class="coprime-grid">${chips}</div>
            <ol class="step-list">
              ${res.steps.map((s, i) => `<li><span class="step-num">${i + 1}</span><span>${s}</span></li>`).join("")}
            </ol>
          </div>
        `;
      } catch (err) {
        out.innerHTML = `<div class="feedback-box bad">${err.message}</div>`;
      }
    };

    const runRsa = async () => {
      const p = Number(document.getElementById("rsa-p").value);
      const q = Number(document.getElementById("rsa-q").value);
      const m = Number(document.getElementById("rsa-m").value || 4);
      const out = document.getElementById("rsa-output");
      try {
        const res = await window.MathAPI.runRsaDemo(p, q, m, null);
        out.innerHTML = `
          <div class="grid-3" style="margin-top:0.75rem;">
            <div class="viz-box" style="min-height:140px; align-items:flex-start;">
              <div class="badge-tag">1. Key Setup</div>
              <div class="mono">n = ${res.p} × ${res.q} = ${res.n}</div>
              <div class="mono">φ(n) = (${res.p}-1)(${res.q}-1) = ${res.phi}</div>
              <div class="muted-sm" style="margin-top:0.35rem;">Public e = ${res.e} &nbsp;|&nbsp; Secret d = ${res.d}</div>
            </div>
            <div class="viz-box" style="min-height:140px; align-items:flex-start;">
              <div class="badge-tag amber">2. Lock (Encrypt)</div>
              <div class="mono" style="font-size:1.1rem; color:#fde68a;">c = ${res.message}^${res.e} mod ${res.n} = ${res.ciphertext}</div>
              <div class="muted-sm" style="margin-top:0.35rem;">Sent across network as scrambled number <strong>${res.ciphertext}</strong>!</div>
            </div>
            <div class="viz-box" style="min-height:140px; align-items:flex-start;">
              <div class="badge-tag green">3. Unlock (Decrypt)</div>
              <div class="mono" style="font-size:1.1rem; color:#6ee7b7;">m = ${res.ciphertext}^${res.d} mod ${res.n} = ${res.decrypted}</div>
              <div class="muted-sm" style="margin-top:0.35rem;">Original message recovered!</div>
            </div>
          </div>
          <div class="accuracy-callout" style="margin-top:0.85rem;">
            <strong>Why Euler's Theorem guarantees the unlock:</strong> ${res.euler_proof}
          </div>
        `;
      } catch (err) {
        out.innerHTML = `<div class="feedback-box bad">${err.message}</div>`;
      }
    };

    document.getElementById("eu-run").onclick = runEuler;
    document.getElementById("rsa-run").onclick = runRsa;
    runEuler();
    runRsa();
  },

  renderWilsonLab(stage, t) {
    stage.innerHTML = `
      <div class="grid-2">
        <div class="glass-card">
          <span class="badge-tag purple">World 2 • Neon Purple Mirror</span>
          <h2>${t.name}</h2>
          <p class="muted-sm">${t.subtitle}</p>
          <div class="formula-banner">${t.formula}</div>
          <p>${t.simple_explanation}</p>
          <div class="accuracy-callout">
            <strong>Mathematical Honesty Note:</strong> ${t.real_world_accuracy}
          </div>
          <h4 style="margin-bottom:0.4rem;">Worked Example: ${t.example.title}</h4>
          <ol class="step-list">
            ${t.example.steps.map((s, i) => `<li><span class="step-num">${i + 1}</span><span>${s}</span></li>`).join("")}
          </ol>
        </div>

        <div class="glass-card">
          <h3>Interactive Inverse Pairing Circle (2 ≤ n ≤ 19)</h3>
          <p class="muted-sm">Slide <code>n</code> to see whether every middle number pairs with its modular inverse — or collapses on composite numbers!</p>
          <div class="controls-inline">
            <label class="field-label">Test Integer n: <strong id="wil-n-lbl" style="color:var(--neon-cyan);">7</strong>
              <input id="wil-n" type="range" min="2" max="19" value="7" style="width:100%; accent-color:var(--neon-purple);" />
            </label>
          </div>
          <div id="wil-output" class="viz-box">Loading Wilson circle...</div>
        </div>
      </div>
    `;

    const drawWilsonCircle = (res) => {
      const n = res.n;
      const cx = 140;
      const cy = 125;
      const r = 92;
      const pts = {};
      for (let k = 1; k < n; k++) {
        const angle = ((k - 1) / Math.max(n - 1, 1)) * Math.PI * 2 - Math.PI / 2;
        pts[k] = { x: cx + r * Math.cos(angle), y: cy + r * Math.sin(angle) };
      }

      const arcs = (res.inverse_pairs || [])
        .map((pair, idx) => {
          const p1 = pts[pair.a];
          const p2 = pts[pair.b];
          if (!p1 || !p2) return "";
          const colors = ["#00e5ff", "#a855f7", "#34d399", "#fbbf24", "#f472b6"];
          const col = colors[idx % colors.length];
          return `<line x1="${p1.x}" y1="${p1.y}" x2="${p2.x}" y2="${p2.y}" stroke="${col}" stroke-width="2.6" stroke-opacity="0.85" />`;
        })
        .join("");

      const nodes = Object.entries(pts)
        .map(([k, p]) => {
          const num = Number(k);
          const isEnd = num === 1 || num === n - 1;
          const fill = res.is_prime ? (isEnd ? "#fbbf24" : "#2563eb") : "#be123c";
          return `
            <circle cx="${p.x}" cy="${p.y}" r="14" fill="${fill}" stroke="#e9d5ff" stroke-width="1.5"/>
            <text x="${p.x}" y="${p.y + 4}" text-anchor="middle" fill="#fff" font-size="11" font-family="JetBrains Mono, monospace" font-weight="700">${num}</text>
          `;
        })
        .join("");

      return `
        <svg viewBox="0 0 280 250" width="265" height="235">
          ${arcs}
          ${nodes}
          <text x="${cx}" y="${cy - 4}" text-anchor="middle" fill="#f8fafc" font-size="13" font-family="Fredoka, sans-serif" font-weight="700">
            ${res.is_prime ? `${n} IS PRIME` : `${n} COMPOSITE`}
          </text>
          <text x="${cx}" y="${cy + 14}" text-anchor="middle" fill="#67e8f9" font-size="11" font-family="JetBrains Mono, monospace">
            (${n}-1)! ≡ ${res.remainder_mod_n} (mod ${n})
          </text>
        </svg>
      `;
    };

    const runWilson = async () => {
      const n = Number(document.getElementById("wil-n").value || 7);
      document.getElementById("wil-n-lbl").textContent = String(n);
      const out = document.getElementById("wil-output");
      try {
        const res = await window.MathAPI.analyzeWilson(n);
        out.innerHTML = `
          ${drawWilsonCircle(res)}
          <div style="width:100%; margin-top:0.5rem;">
            <span class="badge-tag ${res.is_prime ? "green" : "amber"}">
              ${res.factorial_minus_one}! mod ${res.n} = ${res.remainder_mod_n} ${res.is_prime ? "≡ -1 (mod " + res.n + ") ✓ Prime" : "≠ " + (res.n - 1) + " ✗ Composite"}
            </span>
            <ol class="step-list">
              ${res.steps.map((s, i) => `<li><span class="step-num">${i + 1}</span><span>${s}</span></li>`).join("")}
            </ol>
          </div>
        `;
      } catch (err) {
        out.innerHTML = `<div class="feedback-box bad">${err.message}</div>`;
      }
    };

    document.getElementById("wil-n").oninput = runWilson;
    runWilson();
  },

  renderFermatLab(stage, t) {
    stage.innerHTML = `
      <div class="grid-2">
        <div class="glass-card">
          <span class="badge-tag">World 3 • Cyan-Lavender Accelerator</span>
          <h2>${t.name}</h2>
          <p class="muted-sm">${t.subtitle}</p>
          <div class="formula-banner">${t.formula}</div>
          <p>${t.simple_explanation}</p>
          <div class="accuracy-callout">
            <strong>Real-World Accuracy:</strong> ${t.real_world_accuracy}
          </div>
          <h4 style="margin-bottom:0.4rem;">Step-by-Step Example: ${t.example.title}</h4>
          <ol class="step-list">
            ${t.example.steps.map((s, i) => `<li><span class="step-num">${i + 1}</span><span>${s}</span></li>`).join("")}
          </ol>
        </div>

        <div class="glass-card">
          <h3>Power Cycle, Inverse &amp; Primality Witness Tester</h3>
          <p class="muted-sm">Try prime <code>p = 7</code>, composite <code>p = 15</code>, or even the famous Carmichael liar <code>p = 561</code>!</p>
          <div class="controls-inline">
            <label class="field-label">Base (a)
              <input id="fer-a" type="number" class="text-input" value="2" min="1" max="500" />
            </label>
            <label class="field-label">Modulus (p)
              <input id="fer-p" type="number" class="text-input" value="7" min="2" max="5000" />
            </label>
            <button id="fer-run" class="btn btn-neon" type="button">⚡ Trace Cycle</button>
            <button id="fer-carmichael" class="btn btn-glass btn-sm" type="button">Try 561 Trap</button>
          </div>
          <div id="fer-output" class="viz-box">Loading Fermat cycle...</div>
        </div>
      </div>
    `;

    const runFermat = async () => {
      const a = Number(document.getElementById("fer-a").value || 2);
      const p = Number(document.getElementById("fer-p").value || 7);
      const out = document.getElementById("fer-output");
      try {
        const res = await window.MathAPI.analyzeFermat(a, p);
        const cycleHtml = res.cycle
          .map((c) => {
            const isOne = c.value === 1;
            return `<span class="num-chip ${isOne ? "coprime" : ""}">${res.a}^${c.exp} ≡ ${c.value}</span>`;
          })
          .join("");

        out.innerHTML = `
          <div style="width:100%;">
            <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:0.5rem;">
              <span class="badge-tag ${res.is_prime ? "green" : "amber"}">
                ${res.is_prime ? `${res.p} is PRIME ✓` : res.is_carmichael ? `${res.p} is a CARMICHAEL NUMBER ⚠` : `${res.p} is COMPOSITE`}
              </span>
              ${res.mod_inverse !== null ? `<span class="mono" style="color:#6ee7b7;">Inverse ${res.a}⁻¹ ≡ ${res.mod_inverse} (mod ${res.p})</span>` : ""}
            </div>
            <div class="formula-banner">
              ${res.a}^${res.p - 1} ≡ ${res.a_p_minus_1_mod_p} (mod ${res.p})
              &nbsp;|&nbsp; ${res.a}^${res.p} ≡ ${res.a_p_mod_p} (mod ${res.p})
            </div>
            <div class="muted-sm">Power sequence mod ${res.p}:</div>
            <div class="coprime-grid">${cycleHtml}</div>
            <ol class="step-list">
              ${res.steps.map((s, i) => `<li><span class="step-num">${i + 1}</span><span>${s}</span></li>`).join("")}
            </ol>
          </div>
        `;
      } catch (err) {
        out.innerHTML = `<div class="feedback-box bad">${err.message}</div>`;
      }
    };

    document.getElementById("fer-run").onclick = runFermat;
    document.getElementById("fer-carmichael").onclick = () => {
      document.getElementById("fer-a").value = "2";
      document.getElementById("fer-p").value = "561";
      runFermat();
    };
    runFermat();
  },
};
