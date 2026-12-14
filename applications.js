/* ==========================================================================
   MATHVERSE - Real-World Applications & Synchronized Educational Video Player
   ========================================================================== */

window.MathVideoPlayer = {
  script: null,
  playing: false,
  elapsed: 0,
  speed: 1,
  voiceOn: true,
  lastSpokenScene: -1,
  rafId: null,
  lastTick: 0,

  open(videoScript, badgeText = "Educational Video Clip") {
    this.script = videoScript;
    this.elapsed = 0;
    this.playing = false;
    this.lastSpokenScene = -1;

    document.getElementById("video-engine-badge").textContent = badgeText;
    document.getElementById("video-modal-title").textContent = videoScript.title || "Animated Explanation";
    document.getElementById("video-modal").classList.remove("hidden");

    this.bindControls();
    this.drawFrame();
    this.play();
  },

  close() {
    this.pause();
    document.getElementById("video-modal").classList.add("hidden");
  },

  bindControls() {
    const playBtn = document.getElementById("vid-play-btn");
    const replayBtn = document.getElementById("vid-replay-btn");
    const voiceBtn = document.getElementById("vid-voice-btn");
    const scrubber = document.getElementById("vid-scrubber");
    const speedSel = document.getElementById("vid-speed");
    const closeBtn = document.getElementById("close-video-modal");

    playBtn.onclick = () => (this.playing ? this.pause() : this.play());
    replayBtn.onclick = () => {
      this.elapsed = 0;
      this.lastSpokenScene = -1;
      this.play();
    };
    voiceBtn.onclick = () => {
      this.voiceOn = !this.voiceOn;
      voiceBtn.textContent = this.voiceOn ? "🔊 Narration: ON" : "🔇 Narration: OFF";
      if (!this.voiceOn) window.MathCharacters.stopSpeech();
    };
    scrubber.oninput = () => {
      if (!this.script) return;
      const total = this.getTotalDuration();
      this.elapsed = (Number(scrubber.value) / 100) * total;
      this.lastSpokenScene = -1;
      this.drawFrame();
    };
    speedSel.onchange = () => {
      this.speed = Number(speedSel.value || 1);
    };
    closeBtn.onclick = () => this.close();
  },

  getTotalDuration() {
    if (!this.script || !this.script.scenes) return 20;
    const sum = this.script.scenes.reduce((acc, s) => acc + (s.duration || 5), 0);
    return sum || this.script.duration_sec || 20;
  },

  getCurrentScene() {
    const scenes = this.script?.scenes || [];
    let acc = 0;
    for (let i = 0; i < scenes.length; i++) {
      const dur = scenes[i].duration || 5;
      if (this.elapsed < acc + dur || i === scenes.length - 1) {
        return { index: i, scene: scenes[i], localElapsed: Math.max(0, this.elapsed - acc), dur };
      }
      acc += dur;
    }
    return { index: 0, scene: scenes[0], localElapsed: 0, dur: 5 };
  },

  play() {
    if (!this.script) return;
    if (this.elapsed >= this.getTotalDuration()) {
      this.elapsed = 0;
      this.lastSpokenScene = -1;
    }
    this.playing = true;
    document.getElementById("vid-play-btn").textContent = "⏸ Pause";
    this.lastTick = performance.now();
    const tick = (now) => {
      if (!this.playing) return;
      const dt = ((now - this.lastTick) / 1000) * this.speed;
      this.lastTick = now;
      this.elapsed += dt;
      const total = this.getTotalDuration();
      if (this.elapsed >= total) {
        this.elapsed = total;
        this.drawFrame();
        this.pause();
        return;
      }
      this.drawFrame();
      this.rafId = requestAnimationFrame(tick);
    };
    this.rafId = requestAnimationFrame(tick);
  },

  pause() {
    this.playing = false;
    if (this.rafId) cancelAnimationFrame(this.rafId);
    document.getElementById("vid-play-btn").textContent = "▶ Play";
    window.MathCharacters.stopSpeech();
  },

  drawFrame() {
    const canvas = document.getElementById("video-canvas");
    if (!canvas || !this.script) return;
    const ctx = canvas.getContext("2d");
    const w = canvas.width;
    const h = canvas.height;
    const total = this.getTotalDuration();
    const { index, scene, localElapsed } = this.getCurrentScene();

    // Update UI controls & subtitles
    document.getElementById("vid-scrubber").value = String(Math.min(100, Math.round((this.elapsed / total) * 100)));
    const fmt = (sec) => {
      const s = Math.floor(sec);
      return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
    };
    document.getElementById("vid-time-label").textContent = `${fmt(this.elapsed)} / ${fmt(total)}`;
    document.getElementById("video-subtitle").textContent = scene?.subtitle || "";

    // Speak narration when entering a new scene
    if (this.playing && this.voiceOn && this.lastSpokenScene !== index && scene) {
      this.lastSpokenScene = index;
      window.MathCharacters.speak(scene.narration || scene.subtitle, scene.speaker || "Maya", this.speed);
    }

    // Background gradient (Deep purple -> cosmic blue)
    const bg = ctx.createLinearGradient(0, 0, w, h);
    bg.addColorStop(0, "#160738");
    bg.addColorStop(0.55, "#1f104e");
    bg.addColorStop(1, "#0b1a42");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, w, h);

    // Floating stars / grid glow
    ctx.fillStyle = "rgba(0, 229, 255, 0.25)";
    for (let i = 0; i < 18; i++) {
      const sx = ((i * 97 + this.elapsed * 14) % w);
      const sy = ((i * 53) % (h - 40)) + 20;
      ctx.beginPath();
      ctx.arc(sx, sy, (i % 3) + 1.2, 0, Math.PI * 2);
      ctx.fill();
    }

    // Blackboard frame
    ctx.fillStyle = "#6b3e1b";
    this._roundRect(ctx, 36, 26, 560, 310, 18, true, false);
    ctx.fillStyle = "#102b24";
    this._roundRect(ctx, 48, 38, 536, 286, 12, true, false);

    // Chalk header
    ctx.fillStyle = "rgba(196, 181, 253, 0.72)";
    ctx.font = "700 13px 'JetBrains Mono', monospace";
    ctx.fillText(`SCENE ${index + 1}/${this.script.scenes.length} • MATHVERSE BLACKBOARD`, 70, 66);

    // Chalk lines revealed progressively
    const lines = scene?.board_lines || [];
    lines.forEach((line, i) => {
      const appearAt = i * 0.9;
      if (localElapsed >= appearAt) {
        const alpha = Math.min(1, (localElapsed - appearAt) * 2.2);
        ctx.fillStyle = i === lines.length - 1 ? `rgba(103, 232, 249, ${alpha})` : `rgba(248, 250, 252, ${alpha})`;
        ctx.font = "700 22px 'Fredoka', sans-serif";
        ctx.fillText(String(line).slice(0, 44), 70, 118 + i * 48);
      }
    });

    // Animated right-side visual emblem (Lock / Wheel / Shield)
    this._drawVisualProp(ctx, scene?.visual || "euler-circle", 740, 130, this.elapsed);

    // Speaker Avatar Card at bottom right
    const speaker = scene?.speaker || "Maya";
    const isMaya = speaker === "Maya";
    const talkBounce = this.playing ? Math.sin(this.elapsed * 10) * 3 : 0;

    ctx.fillStyle = "rgba(15, 7, 36, 0.78)";
    this._roundRect(ctx, 635, 225, 230, 145, 18, true, false);
    ctx.strokeStyle = isMaya ? "#c084fc" : "#38bdf8";
    ctx.lineWidth = 2;
    this._roundRect(ctx, 635, 225, 230, 145, 18, false, true);

    // Stylized character badge
    ctx.fillStyle = isMaya ? "#9333ea" : "#2563eb";
    ctx.beginPath();
    ctx.arc(750, 282 + talkBounce, 34, 0, Math.PI * 2);
    ctx.fill();

    // Eyes & smile
    ctx.fillStyle = "#fff";
    ctx.beginPath();
    ctx.arc(739, 276 + talkBounce, 4.5, 0, Math.PI * 2);
    ctx.arc(761, 276 + talkBounce, 4.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "#fff";
    ctx.lineWidth = 3;
    ctx.beginPath();
    const mouthOpen = this.playing ? Math.abs(Math.sin(this.elapsed * 12)) * 6 : 2;
    ctx.ellipse(750, 293 + talkBounce, 8, 2.5 + mouthOpen, 0, 0, Math.PI * 2);
    ctx.stroke();

    ctx.fillStyle = "#e9d5ff";
    ctx.font = "700 17px 'Fredoka', sans-serif";
    ctx.textAlign = "center";
    ctx.fillText(`${speaker} Explaining`, 750, 348);
    ctx.textAlign = "left";

    // Bottom progress strip inside canvas
    ctx.fillStyle = "rgba(255,255,255,0.12)";
    ctx.fillRect(36, 392, 828, 8);
    ctx.fillStyle = "#00e5ff";
    ctx.fillRect(36, 392, 828 * Math.min(1, this.elapsed / total), 8);
  },

  _drawVisualProp(ctx, visual, cx, cy, t) {
    ctx.save();
    ctx.translate(cx, cy);
    const pulse = 1 + Math.sin(t * 3.5) * 0.06;
    ctx.scale(pulse, pulse);

    // Glowing ring
    ctx.strokeStyle = "rgba(0, 229, 255, 0.55)";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.arc(0, 0, 62, 0, Math.PI * 2);
    ctx.stroke();

    // Orbiting dot
    const ox = Math.cos(t * 2.2) * 62;
    const oy = Math.sin(t * 2.2) * 62;
    ctx.fillStyle = "#fbbf24";
    ctx.beginPath();
    ctx.arc(ox, oy, 6, 0, Math.PI * 2);
    ctx.fill();

    // Central icon text
    ctx.fillStyle = "#ffffff";
    ctx.font = "700 34px 'Fredoka', sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    const iconMap = {
      "wifi-packet": "📡",
      "encrypt-gear": "⚙️",
      "euler-circle": "φ(n)",
      "unlock-success": "🔓",
      "bank-vault": "🏦",
      "fermat-test": "⚡",
      "carmichael-warning": "⚠️",
      "bank-verified": "🛡️",
      "signature-badge": "✍️",
      "inverse-bridge": "a⁻¹",
      "clock-step": "🕒",
      "prime-vs-comp": "💎",
      "wilson-pairs": "🪞",
      "composite-collapse": "💥",
      "qr-shield": "📱",
      "overflow-alert": "💻",
      "exponent-shrink": "📉",
      "decimal-wave": "🌊",
      "cycle-wheel": "🎡",
      "blackboard-intro": "✏️",
      "blackboard-steps": "🧮",
    };
    ctx.fillText(iconMap[visual] || "∑", 0, 2);
    ctx.restore();
  },

  _roundRect(ctx, x, y, width, height, radius, fill, stroke) {
    ctx.beginPath();
    ctx.moveTo(x + radius, y);
    ctx.arcTo(x + width, y, x + width, y + height, radius);
    ctx.arcTo(x + width, y + height, x, y + height, radius);
    ctx.arcTo(x, y + height, x, y, radius);
    ctx.arcTo(x, y, x + width, y, radius);
    ctx.closePath();
    if (fill) ctx.fill();
    if (stroke) ctx.stroke();
  },
};

window.MathApplications = {
  render(container, curriculum) {
    const apps = curriculum.applications || [];

    container.innerHTML = `
      <div class="page-hero">
        <div>
          <span class="badge-tag green">Mathematics Outside The Classroom</span>
          <h1>Real-World Applications &amp; Video Clips</h1>
          <p>Discover WHERE and WHY number theory powers passwords, online banking, digital locks, prime fields, and repeating patterns—complete with animated video explanations!</p>
        </div>
        <button id="apps-play-featured" class="btn btn-neon" type="button">🎬 Play Featured Digital Lock Video</button>
      </div>

      <div class="grid-2">
        ${apps
          .map(
            (app, idx) => `
          <article class="glass-card interactive">
            <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:0.75rem;">
              <div>
                <span class="badge-tag ${idx % 2 === 0 ? "" : "purple"}">${app.tag}</span>
                <h3>${app.title}</h3>
              </div>
              <button class="btn btn-neon btn-sm play-app-video" data-app-id="${app.id}" type="button">▶ Watch Video</button>
            </div>

            <p><strong>Real-World Situation:</strong> ${app.situation}</p>

            <div class="viz-box" style="min-height:110px; align-items:flex-start; margin:0.75rem 0;">
              <div class="badge-tag amber">Relevant Principle: ${app.theorem_label}</div>
              <div style="font-size:0.9rem; line-height:1.45;">${app.math_concept}</div>
            </div>

            <div class="accuracy-callout">
              <strong>Accurate Math Connection:</strong> ${app.accurate_principle}
            </div>

            <div style="margin-top:0.85rem;">
              <div class="field-label">${app.numerical_example.label}</div>
              <ul class="step-list">
                ${app.numerical_example.lines.map((l, i) => `<li><span class="step-num">${i + 1}</span><span class="mono" style="font-size:0.84rem;">${l}</span></li>`).join("")}
              </ul>
            </div>
          </article>
        `
          )
          .join("")}
      </div>
    `;

    container.querySelectorAll(".play-app-video").forEach((btn) => {
      btn.addEventListener("click", () => {
        const app = apps.find((a) => a.id === btn.dataset.appId);
        if (app && app.video_script) {
          window.MathVideoPlayer.open(app.video_script, `Real-World Clip • ${app.theorem_label}`);
        }
      });
    });

    const featBtn = document.getElementById("apps-play-featured");
    if (featBtn && apps[0]) {
      featBtn.onclick = () => {
        window.MathVideoPlayer.open(apps[0].video_script, `Real-World Clip • ${apps[0].theorem_label}`);
      };
    }
  },
};
