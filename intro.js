/* ==========================================================================
   MATHVERSE - Animated Classroom Welcome Experience (Short Educational Movie)
   ========================================================================== */

window.MathIntro = {
  timerId: null,
  lineTimers: [],
  sceneIndex: 0,
  onComplete: null,

  scenes: [
    {
      duration: 5000,
      speaker: "Aarav",
      aaravMood: "thinking",
      mayaMood: "happy",
      aaravPointing: true,
      mayaPointing: false,
      board: [
        { text: "Today's Puzzle on the Board:", cls: "" },
        { text: "Find the remainder of  3¹⁰⁰ ÷ 7", cls: "highlight" },
      ],
      bubble: "Whoa... 3 to the power 100?! That number has 48 digits! How can anyone divide that by 7?",
      subtitle: "Aarav stares at a gigantic exponent puzzle on the Classroom 3.14 blackboard.",
    },
    {
      duration: 6000,
      speaker: "Maya",
      aaravMood: "thinking",
      mayaMood: "excited",
      aaravPointing: false,
      mayaPointing: true,
      board: [
        { text: "Find the remainder of  3¹⁰⁰ ÷ 7", cls: "" },
        { text: "Shortcut Secret:  3⁶ ≡ 1 (mod 7)", cls: "highlight" },
        { text: "100 = 16 × 6 + 4", cls: "accent" },
      ],
      bubble: "Hey, my friend! Having trouble understanding this problem? Don't worry! Let's solve it together!",
      subtitle: "Maya steps up with a smile: \"Hey, my friend! Having trouble understanding this problem? Don't worry! Let's solve it together!\"",
    },
    {
      duration: 5500,
      speaker: "Aarav",
      aaravMood: "excited",
      mayaMood: "happy",
      aaravPointing: true,
      mayaPointing: false,
      board: [
        { text: "3¹⁰⁰ = (3⁶)¹⁶ × 3⁴  (mod 7)", cls: "" },
        { text: "≡ 1¹⁶ × 81  (mod 7)", cls: "accent" },
        { text: "81 = 11 × 7 + 4  ⇒  Answer = 4 ✓", cls: "highlight" },
      ],
      bubble: "Wait—every 6 steps resets back to 1?! So 3¹⁰⁰ mod 7 is just 4! That's pure magic!",
      subtitle: "Using Fermat's Little Theorem, a 48-digit giant shrinks into a 3-second mental puzzle!",
    },
    {
      duration: 5500,
      speaker: "Maya",
      aaravMood: "happy",
      mayaMood: "excited",
      aaravPointing: false,
      mayaPointing: true,
      board: [
        { text: "1. Euler's Theorem:  a^φ(n) ≡ 1 (mod n)", cls: "" },
        { text: "2. Wilson's Theorem:  (p-1)! ≡ -1 (mod p)", cls: "" },
        { text: "3. Fermat's Little Theorem:  a^(p-1) ≡ 1 (mod p)", cls: "highlight" },
      ],
      bubble: "Welcome to MATHVERSE – Beyond The Numbers! Here, math isn't memorizing—it's locks, clocks, videos & adventures!",
      subtitle: "Maya introduces MATHVERSE: three legendary theorems powering digital locks, primes & real-world tech!",
    },
    {
      duration: 4500,
      speaker: "Aarav",
      aaravMood: "happy",
      mayaMood: "happy",
      aaravPointing: true,
      mayaPointing: true,
      board: [
        { text: "MATHVERSE — Where Every Problem", cls: "accent" },
        { text: "Becomes an Adventure! 🚀", cls: "highlight" },
      ],
      bubble: "Ready to explore the theorems, watch real-world videos, and challenge The Math Lab? Let's dive in!",
      subtitle: "Aarav and Maya invite you into MATHVERSE – Beyond The Numbers!",
    },
  ],

  start(onComplete) {
    this.onComplete = onComplete;
    this.stopTimers();
    this.sceneIndex = 0;

    const stage = document.getElementById("intro-stage");
    const shell = document.getElementById("app-shell");
    stage.classList.remove("hidden");
    shell.classList.add("hidden");

    this.bindControls();
    this.playScene(0);
  },

  bindControls() {
    const skipBtn = document.getElementById("skip-intro-btn");
    const replayBtn = document.getElementById("intro-replay-btn");
    const voiceBtn = document.getElementById("intro-voice-toggle");

    skipBtn.onclick = () => this.finish();
    replayBtn.onclick = () => this.start(this.onComplete);
    voiceBtn.onclick = () => {
      window.MathCharacters.voiceEnabled = !window.MathCharacters.voiceEnabled;
      voiceBtn.textContent = window.MathCharacters.voiceEnabled ? "🔊 Voice: ON" : "🔇 Voice: OFF";
      if (!window.MathCharacters.voiceEnabled) window.MathCharacters.stopSpeech();
    };
  },

  playScene(idx) {
    if (idx >= this.scenes.length) {
      this.finish();
      return;
    }
    this.sceneIndex = idx;
    const sc = this.scenes[idx];

    document.getElementById("intro-scene-badge").textContent = `Scene ${idx + 1} / ${this.scenes.length}`;
    document.getElementById("intro-progress-fill").style.width = `${((idx + 1) / this.scenes.length) * 100}%`;
    document.getElementById("intro-subtitle-box").textContent = sc.subtitle;

    // Render characters
    const aaravSlot = document.getElementById("intro-aarav-slot");
    const mayaSlot = document.getElementById("intro-maya-slot");
    const aaravBubble = document.getElementById("intro-aarav-bubble");
    const mayaBubble = document.getElementById("intro-maya-bubble");

    const aSpeaking = sc.speaker === "Aarav";
    const mSpeaking = sc.speaker === "Maya";

    aaravSlot.classList.toggle("speaking", aSpeaking);
    mayaSlot.classList.toggle("speaking", mSpeaking);

    document.getElementById("intro-aarav-svg").innerHTML = window.MathCharacters.renderBoySVG({
      mood: sc.aaravMood,
      speaking: aSpeaking,
      pointing: sc.aaravPointing,
    });
    document.getElementById("intro-maya-svg").innerHTML = window.MathCharacters.renderGirlSVG({
      mood: sc.mayaMood,
      speaking: mSpeaking,
      pointing: sc.mayaPointing,
    });

    if (aSpeaking) {
      aaravBubble.textContent = sc.bubble;
      aaravBubble.classList.remove("hidden");
      mayaBubble.classList.add("hidden");
    } else {
      mayaBubble.textContent = sc.bubble;
      mayaBubble.classList.remove("hidden");
      aaravBubble.classList.add("hidden");
    }

    // Gradual chalkboard equation reveal
    const board = document.getElementById("intro-board-content");
    board.innerHTML = "";
    this.lineTimers.forEach((t) => clearTimeout(t));
    this.lineTimers = [];

    sc.board.forEach((line, i) => {
      const t = setTimeout(() => {
        const div = document.createElement("div");
        div.className = `chalk-line ${line.cls || ""}`;
        div.textContent = line.text;
        board.appendChild(div);
      }, i * 750);
      this.lineTimers.push(t);
    });

    // Child-friendly narration
    window.MathCharacters.speak(sc.bubble, sc.speaker, 1.0);

    this.timerId = setTimeout(() => {
      this.playScene(idx + 1);
    }, sc.duration);
  },

  stopTimers() {
    if (this.timerId) {
      clearTimeout(this.timerId);
      this.timerId = null;
    }
    this.lineTimers.forEach((t) => clearTimeout(t));
    this.lineTimers = [];
    window.MathCharacters.stopSpeech();
  },

  finish() {
    this.stopTimers();
    document.getElementById("intro-stage").classList.add("hidden");
    document.getElementById("app-shell").classList.remove("hidden");
    try {
      localStorage.setItem("mathverse_intro_seen", "1");
    } catch {
      // ignore storage errors
    }
    if (typeof this.onComplete === "function") {
      this.onComplete();
    }
  },
};
