# MATHVERSE – Beyond The Numbers

An interactive full-stack mathematics learning & real-world discovery platform centered on:
1. **Euler's Theorem** (`a^φ(n) ≡ 1 (mod n)`)
2. **Wilson's Theorem** (`(p - 1)! ≡ -1 (mod p) ⟺ p is prime`)
3. **Fermat's Little Theorem** (`a^(p - 1) ≡ 1 (mod p)`)

## Features
- **Animated Classroom Welcome Movie**: School friends **Aarav & Maya** interact in front of a chalkboard with gradual chalk equations, expressions, child-friendly speech narration, and a Skip Introduction option.
- **Three Interactive Theorem Worlds**:
  - *Euler*: Totient explorer, coprime grid, exponent reducer, and interactive RSA Digital Padlock simulator.
  - *Wilson*: Inverse pairing circle visualization (`2..p-2` pairing vs composite collapse) with accurate explanation of its theoretical role in finite prime fields.
  - *Fermat*: Power cycle tracer, modular inverse finder (`a^(p-2) mod p`), and primality witness tester including Carmichael number `561`.
- **Real-World Applications & Synchronized Educational Videos**: Six interactive real-world modules with custom animated blackboard video clips, narration, subtitles, and play/pause/replay/speed controls.
- **THE MATH LAB**: Practice problems across *Beginner*, *Intermediate*, *Advanced*, and *Challenge Zone*, with MCQs, numeric inputs, step-by-step solutions, XP, and **"I'M STUCK! HELP ME."**
- **AI Math Friend**:
  - *Option 1: Explain It to Me* (simple step-by-step breakdown)
  - *Option 2: Show Me a Video* (dynamic problem-specific blackboard animation + narration)
  - *Option 3: Chat With My Math Friend* (patient Socratic math dialogue)
  - Supports `GEMINI_API_KEY` or `OPENAI_API_KEY` (via `.env` or Profile modal) and transparently reports **Prototype AI Mode (Built-in Symbolic Math Engine)** when no external LLM key is configured.
- **Extras**: Home Dashboard, Formula Library, Daily Mathematical Challenge, Quiz Zone, Learning Progress & Achievement Badges, and Student Scoreboard.

## Running Locally

```powershell
# Using PowerShell launcher (auto-detects Python)
.\start_mathverse.ps1
```

Or run the backend directly:

```powershell
python -m backend.server
```

Then open `http://127.0.0.1:8000`.
