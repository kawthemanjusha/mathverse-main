/* ==========================================================================
   MATHVERSE - Expressive Animated Characters (Aarav & Maya) + Voice Engine
   ========================================================================== */

window.MathCharacters = {
  voiceEnabled: true,

  renderBoySVG({ mood = "happy", speaking = false, pointing = false } = {}) {
    const cls = [
      "char-svg",
      speaking ? "char-speaking" : "",
      pointing ? "char-pointing" : "",
    ].join(" ");

    const browOffset = mood === "thinking" ? -3 : mood === "excited" ? -2 : 0;
    const mouthPath =
      mood === "thinking"
        ? "M78 86 Q85 83 92 86"
        : mood === "excited"
          ? "M75 82 Q85 95 95 82 Z"
          : "M76 83 Q85 92 94 83";

    return `
      <svg viewBox="0 0 170 210" class="${cls}" aria-label="Aarav character">
        <defs>
          <linearGradient id="boyHoodie" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#2563eb"/>
            <stop offset="100%" stop-color="#00c6ff"/>
          </linearGradient>
        </defs>
        <g class="char-body-float">
          <!-- Shadow -->
          <ellipse cx="85" cy="198" rx="44" ry="8" fill="rgba(0,0,0,0.35)"/>
          <!-- Legs -->
          <rect x="64" y="152" width="16" height="40" rx="7" fill="#1e293b"/>
          <rect x="90" y="152" width="16" height="40" rx="7" fill="#1e293b"/>
          <ellipse cx="72" cy="194" rx="12" ry="6" fill="#38bdf8"/>
          <ellipse cx="98" cy="194" rx="12" ry="6" fill="#38bdf8"/>

          <!-- Torso Hoodie -->
          <rect x="52" y="102" width="66" height="58" rx="18" fill="url(#boyHoodie)"/>
          <text x="85" y="137" text-anchor="middle" fill="#e0f2fe" font-family="Fredoka, sans-serif" font-weight="700" font-size="18">φ</text>

          <!-- Left Arm -->
          <path d="M54 114 Q36 130 44 150" stroke="#2563eb" stroke-width="14" stroke-linecap="round" fill="none"/>
          <circle cx="44" cy="152" r="8" fill="#d99b72"/>

          <!-- Right Arm (can point) -->
          <g class="char-arm-right">
            <path d="M116 114 Q136 128 130 148" stroke="#00b4ff" stroke-width="14" stroke-linecap="round" fill="none"/>
            <circle cx="130" cy="150" r="8" fill="#d99b72"/>
          </g>

          <!-- Head -->
          <circle cx="85" cy="64" r="36" fill="#d99b72"/>
          <!-- Hair -->
          <path d="M49 58 C50 24, 120 22, 121 58 C110 42, 95 40, 85 45 C73 39, 58 43, 49 58 Z" fill="#1e1b4b"/>
          <path d="M68 34 Q82 18 98 32" stroke="#312e81" stroke-width="6" stroke-linecap="round" fill="none"/>

          <!-- Glasses -->
          <rect x="61" y="57" width="20" height="14" rx="5" fill="rgba(255,255,255,0.18)" stroke="#e0f2fe" stroke-width="2.2"/>
          <rect x="89" y="57" width="20" height="14" rx="5" fill="rgba(255,255,255,0.18)" stroke="#e0f2fe" stroke-width="2.2"/>
          <line x1="81" y1="63" x2="89" y2="63" stroke="#e0f2fe" stroke-width="2.2"/>

          <!-- Eyebrows -->
          <path d="M64 ${53 + browOffset} Q71 ${49 + browOffset} 78 ${53 + browOffset}" stroke="#1e1b4b" stroke-width="2.5" stroke-linecap="round" fill="none"/>
          <path d="M92 ${53 + browOffset} Q99 ${49 + browOffset} 106 ${53 + browOffset}" stroke="#1e1b4b" stroke-width="2.5" stroke-linecap="round" fill="none"/>

          <!-- Eyes -->
          <g class="char-blink">
            <circle cx="71" cy="64" r="3.6" fill="#0f172a"/>
            <circle cx="99" cy="64" r="3.6" fill="#0f172a"/>
            <circle cx="72.2" cy="62.6" r="1.2" fill="#fff"/>
            <circle cx="100.2" cy="62.6" r="1.2" fill="#fff"/>
          </g>

          <!-- Cheeks -->
          <circle cx="62" cy="75" r="4.5" fill="rgba(244, 114, 182, 0.35)"/>
          <circle cx="108" cy="75" r="4.5" fill="rgba(244, 114, 182, 0.35)"/>

          <!-- Mouth -->
          <path class="char-mouth" d="${mouthPath}" stroke="#7f1d1d" stroke-width="2.8" stroke-linecap="round" fill="${mood === "excited" ? "#fb7185" : "none"}"/>
        </g>
      </svg>
    `;
  },

  renderGirlSVG({ mood = "happy", speaking = false, pointing = false } = {}) {
    const cls = [
      "char-svg",
      speaking ? "char-speaking" : "",
      pointing ? "char-pointing" : "",
    ].join(" ");

    const browOffset = mood === "thinking" ? -3 : mood === "excited" ? -2 : 0;
    const mouthPath =
      mood === "thinking"
        ? "M78 86 Q85 83 92 86"
        : mood === "excited"
          ? "M75 82 Q85 95 95 82 Z"
          : "M76 83 Q85 92 94 83";

    return `
      <svg viewBox="0 0 170 210" class="${cls}" aria-label="Maya character">
        <defs>
          <linearGradient id="girlJacket" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#9333ea"/>
            <stop offset="100%" stop-color="#ec4899"/>
          </linearGradient>
        </defs>
        <g class="char-body-float">
          <!-- Shadow -->
          <ellipse cx="85" cy="198" rx="44" ry="8" fill="rgba(0,0,0,0.35)"/>
          <!-- Pigtails -->
          <circle cx="44" cy="62" r="14" fill="#2e1065"/>
          <circle cx="126" cy="62" r="14" fill="#2e1065"/>
          <circle cx="49" cy="54" r="4" fill="#38bdf8"/>
          <circle cx="121" cy="54" r="4" fill="#38bdf8"/>

          <!-- Legs -->
          <rect x="65" y="152" width="15" height="40" rx="7" fill="#312e81"/>
          <rect x="90" y="152" width="15" height="40" rx="7" fill="#312e81"/>
          <ellipse cx="72" cy="194" rx="12" ry="6" fill="#c084fc"/>
          <ellipse cx="98" cy="194" rx="12" ry="6" fill="#c084fc"/>

          <!-- Top / Sweater -->
          <path d="M52 106 Q85 98 118 106 L124 158 Q85 166 46 158 Z" fill="url(#girlJacket)"/>
          <text x="85" y="137" text-anchor="middle" fill="#fdf4ff" font-family="Fredoka, sans-serif" font-weight="700" font-size="18">π</text>

          <!-- Left Arm -->
          <path d="M52 114 Q34 128 43 148" stroke="#9333ea" stroke-width="13" stroke-linecap="round" fill="none"/>
          <circle cx="43" cy="150" r="8" fill="#eab38f"/>

          <!-- Right Arm -->
          <g class="char-arm-right">
            <path d="M118 114 Q138 128 130 148" stroke="#db2777" stroke-width="13" stroke-linecap="round" fill="none"/>
            <circle cx="130" cy="150" r="8" fill="#eab38f"/>
          </g>

          <!-- Head -->
          <circle cx="85" cy="64" r="35" fill="#eab38f"/>
          <!-- Hair Crown -->
          <path d="M50 60 C52 24, 118 24, 120 60 C108 42, 92 40, 85 45 C75 39, 60 44, 50 60 Z" fill="#2e1065"/>
          <!-- Headband star -->
          <circle cx="103" cy="36" r="5" fill="#00e5ff"/>

          <!-- Eyebrows -->
          <path d="M64 ${53 + browOffset} Q71 ${49 + browOffset} 78 ${53 + browOffset}" stroke="#2e1065" stroke-width="2.5" stroke-linecap="round" fill="none"/>
          <path d="M92 ${53 + browOffset} Q99 ${49 + browOffset} 106 ${53 + browOffset}" stroke="#2e1065" stroke-width="2.5" stroke-linecap="round" fill="none"/>

          <!-- Eyes -->
          <g class="char-blink">
            <circle cx="71" cy="64" r="4" fill="#0f172a"/>
            <circle cx="99" cy="64" r="4" fill="#0f172a"/>
            <circle cx="72.4" cy="62.5" r="1.4" fill="#fff"/>
            <circle cx="100.4" cy="62.5" r="1.4" fill="#fff"/>
          </g>

          <!-- Cheeks -->
          <circle cx="61" cy="75" r="5" fill="rgba(244, 114, 182, 0.42)"/>
          <circle cx="109" cy="75" r="5" fill="rgba(244, 114, 182, 0.42)"/>

          <!-- Mouth -->
          <path class="char-mouth" d="${mouthPath}" stroke="#831843" stroke-width="2.8" stroke-linecap="round" fill="${mood === "excited" ? "#fb7185" : "none"}"/>
        </g>
      </svg>
    `;
  },

  speak(text, speaker = "Maya", rate = 1.0) {
    if (!this.voiceEnabled || !("speechSynthesis" in window)) return;
    try {
      window.speechSynthesis.cancel();
      const utter = new SpeechSynthesisUtterance(text);
      const voices = window.speechSynthesis.getVoices();
      const englishVoices = voices.filter((v) => v.lang && v.lang.toLowerCase().startsWith("en"));

      if (englishVoices.length > 0) {
        if (speaker === "Maya") {
          const femalePref = englishVoices.find((v) => /zira|samantha|victoria|female|google us/i.test(v.name));
          utter.voice = femalePref || englishVoices[0];
          utter.pitch = 1.18;
        } else {
          const malePref = englishVoices.find((v) => /david|mark|alex|daniel|male/i.test(v.name));
          utter.voice = malePref || englishVoices[englishVoices.length - 1];
          utter.pitch = 1.02;
        }
      } else {
        utter.pitch = speaker === "Maya" ? 1.15 : 1.0;
      }
      utter.rate = Math.min(Math.max(rate, 0.75), 1.35);
      window.speechSynthesis.speak(utter);
    } catch {
      // Ignore speech synthesis errors on headless/unsupported browsers
    }
  },

  stopSpeech() {
    if ("speechSynthesis" in window) {
      try {
        window.speechSynthesis.cancel();
      } catch {
        // ignore
      }
    }
  },
};
