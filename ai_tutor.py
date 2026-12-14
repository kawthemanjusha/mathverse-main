"""
MATHVERSE - AI Math Friend Backend (Maya & Aarav)
Supports:
1. Live LLM Integration via GEMINI_API_KEY or OPENAI_API_KEY (pure urllib, zero extra deps)
2. Authentic Built-in Symbolic Number Theory Tutor (Prototype AI Mode) powered by math_engine.py
   Always reports ai_mode honestly so prototype vs live AI is crystal clear.
"""

from __future__ import annotations
import json
import math
import os
import re
import urllib.error
import urllib.request
from typing import Any

from backend.curriculum_data import QUESTION_BANK, THEOREMS
from backend.math_engine import (
    analyze_euler_theorem,
    analyze_fermat_theorem,
    analyze_wilson_theorem,
    euler_totient,
    is_prime,
)


TUTOR_SYSTEM_PROMPT = """You are Maya and Aarav, two friendly, encouraging school friends who act as patient AI Math Tutors in MATHVERSE.
Topics: Euler's Theorem, Wilson's Theorem, and Fermat's Little Theorem.
Rules:
1. Never just drop the final answer without explaining the reasoning step by step.
2. Use simple, warm, student-friendly language suitable for curious learners.
3. Explain WHY a formula applies (e.g. gcd(a,n)=1 for Euler, prime p for Fermat & Wilson).
4. Keep responses concise, structured, and encouraging.
5. Be 100% mathematically accurate — never invent false real-world uses for Wilson's Theorem."""


def get_ai_status(override_key: str | None = None, override_provider: str | None = None) -> dict[str, Any]:
    gemini_key = (override_key if override_provider == "gemini" else None) or os.environ.get("GEMINI_API_KEY", "").strip()
    openai_key = (override_key if override_provider == "openai" else None) or os.environ.get("OPENAI_API_KEY", "").strip()

    if gemini_key:
        return {
            "mode": "live-gemini",
            "label": "Live AI Connected (Gemini API)",
            "is_live": True,
            "provider": "gemini",
        }
    if openai_key:
        return {
            "mode": "live-openai",
            "label": "Live AI Connected (OpenAI API)",
            "is_live": True,
            "provider": "openai",
        }
    return {
        "mode": "prototype-symbolic",
        "label": "Prototype AI Mode (Built-in Symbolic Math Engine)",
        "is_live": False,
        "provider": "symbolic",
    }


def _call_gemini(prompt: str, api_key: str) -> str | None:
    model = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    payload = {
        "system_instruction": {"parts": [{"text": TUTOR_SYSTEM_PROMPT}]},
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.4, "maxOutputTokens": 600},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            candidates = body.get("candidates", [])
            if candidates:
                parts = candidates[0].get("content", {}).get("parts", [])
                return "".join(p.get("text", "") for p in parts).strip() or None
    except Exception:
        return None
    return None


def _call_openai(prompt: str, api_key: str) -> str | None:
    model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    url = "https://api.openai.com/v1/chat/completions"
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": TUTOR_SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.4,
        "max_tokens": 600,
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            choices = body.get("choices", [])
            if choices:
                return choices[0].get("message", {}).get("content", "").strip() or None
    except Exception:
        return None
    return None


def _maybe_live_llm(prompt: str, override_key: str | None = None, override_provider: str | None = None) -> tuple[str | None, dict[str, Any]]:
    status = get_ai_status(override_key, override_provider)
    if status["mode"] == "live-gemini":
        key = (override_key if override_provider == "gemini" else None) or os.environ.get("GEMINI_API_KEY", "").strip()
        text = _call_gemini(prompt, key)
        if text:
            return text, status
        status = {
            "mode": "prototype-symbolic",
            "label": "Prototype AI Mode (Live API unreachable — using Symbolic Math Engine)",
            "is_live": False,
            "provider": "symbolic",
        }
    elif status["mode"] == "live-openai":
        key = (override_key if override_provider == "openai" else None) or os.environ.get("OPENAI_API_KEY", "").strip()
        text = _call_openai(prompt, key)
        if text:
            return text, status
        status = {
            "mode": "prototype-symbolic",
            "label": "Prototype AI Mode (Live API unreachable — using Symbolic Math Engine)",
            "is_live": False,
            "provider": "symbolic",
        }
    return None, status


def _find_question(question_id: str | None) -> dict[str, Any] | None:
    if not question_id:
        return None
    for q in QUESTION_BANK:
        if q["id"] == question_id:
            return q
    return None


def explain_problem(
    question_id: str | None = None,
    custom_prompt: str | None = None,
    override_key: str | None = None,
    override_provider: str | None = None,
) -> dict[str, Any]:
    """Option 1: Explain It to Me — breaks the question into simple, friendly steps."""
    q = _find_question(question_id)
    problem_text = q["prompt"] if q else (custom_prompt or "How does Euler's Theorem work?")
    theorem_id = q["theorem"] if q else "euler"
    theorem = THEOREMS.get(theorem_id, THEOREMS["euler"])

    llm_prompt = (
        f"A student clicked 'I'M STUCK! HELP ME -> Explain It to Me' on this problem:\n"
        f"Theorem: {theorem['name']}\n"
        f"Question: {problem_text}\n"
        f"Break the solution into 3-4 super clear, encouraging steps as Maya & Aarav, "
        f"explaining WHY each step works before showing the verified answer."
    )
    live_text, status = _maybe_live_llm(llm_prompt, override_key, override_provider)

    if q:
        steps = [
            f"Maya: Don't worry! Let's read what we're given carefully: \"{q['prompt']}\"",
            f"Aarav: This uses {theorem['name']} ({theorem['formula']}). Hint: {q['hint']}",
            *[f"Step {i}: {s}" for i, s in enumerate(q["steps"], start=1)],
            f"Maya: Let's double check — our verified result is {q['answer']}! You've got this!",
        ]
        summary = live_text or (
            f"Hey friend! Let's break this {theorem['name']} puzzle into tiny, friendly pieces together. "
            f"Remember the key clue: {q['hint']}"
        )
    else:
        symbolic = _symbolic_solve_freeform(problem_text)
        steps = symbolic["steps"]
        summary = live_text or symbolic["reply"]

    return {
        "ai_status": status,
        "speaker": "Maya & Aarav",
        "theorem": theorem["name"],
        "headline": "Explain It to Me — Step-by-Step Guide",
        "summary": summary,
        "steps": steps,
        "verified_answer": q["answer"] if q else None,
    }


def generate_problem_video_script(
    question_id: str | None = None,
    custom_prompt: str | None = None,
) -> dict[str, Any]:
    """Option 2: Show Me a Video — generates synchronized blackboard scenes for any problem."""
    q = _find_question(question_id)
    if not q:
        # Fallback if user asks from custom prompt
        solved = _symbolic_solve_freeform(custom_prompt or "3^4 mod 10")
        return {
            "ai_status": {
                "mode": "prototype-video-engine",
                "label": "Procedural Blackboard Video Engine (Prototype AI Video)",
                "is_live": False,
            },
            "title": "Maya & Aarav's Blackboard Walkthrough",
            "duration_sec": 20,
            "scenes": [
                {
                    "time": 0,
                    "duration": 6,
                    "speaker": "Maya",
                    "mood": "excited",
                    "visual": "blackboard-intro",
                    "board_lines": [custom_prompt or "Modular Arithmetic Puzzle", "Let's check the rules first!"],
                    "subtitle": "Hey friend! Let's write this question on the blackboard and solve it calmly together.",
                    "narration": "Hey friend! Let's write this question on the blackboard and solve it calmly together.",
                },
                {
                    "time": 6,
                    "duration": 8,
                    "speaker": "Aarav",
                    "mood": "pointing",
                    "visual": "blackboard-steps",
                    "board_lines": solved["steps"][:3],
                    "subtitle": solved["reply"],
                    "narration": solved["reply"],
                },
                {
                    "time": 14,
                    "duration": 6,
                    "speaker": "Maya",
                    "mood": "happy",
                    "visual": "unlock-success",
                    "board_lines": [solved["steps"][-1] if solved["steps"] else "Verified!"],
                    "subtitle": "And that's our verified answer! Great job sticking with it!",
                    "narration": "And that is our verified answer! Great job sticking with it!",
                },
            ],
        }

    theorem = THEOREMS.get(q["theorem"], THEOREMS["euler"])
    steps = q["steps"]
    mid_lines = steps[:2]
    late_lines = steps[2:] if len(steps) > 2 else steps

    scenes = [
        {
            "time": 0,
            "duration": 6,
            "speaker": "Maya",
            "mood": "thinking",
            "visual": "blackboard-intro",
            "board_lines": [f"Problem ({theorem['name']}):", q["prompt"][:68] + ("..." if len(q["prompt"]) > 68 else "")],
            "subtitle": f"Hey, my friend! Having trouble with this {theorem['name']} question? Let's solve it together!",
            "narration": f"Hey, my friend! Having trouble with this {theorem['name']} question? Don't worry, let's solve it together!",
        },
        {
            "time": 6,
            "duration": 6,
            "speaker": "Aarav",
            "mood": "pointing",
            "visual": f"{q['theorem']}-diagram",
            "board_lines": [f"Rule: {theorem['formula']}", f"Clue: {q['hint'][:65]}"],
            "subtitle": f"First, grab our theorem clue: {q['hint']}",
            "narration": f"First, look at our theorem clue. {q['hint']}",
        },
        {
            "time": 12,
            "duration": 7,
            "speaker": "Maya",
            "mood": "excited",
            "visual": "blackboard-steps",
            "board_lines": mid_lines,
            "subtitle": " ".join(mid_lines),
            "narration": " ".join(mid_lines),
        },
        {
            "time": 19,
            "duration": 6,
            "speaker": "Aarav",
            "mood": "happy",
            "visual": "unlock-success",
            "board_lines": [*late_lines, f"Verified Answer = {q['answer']} ✓"],
            "subtitle": f"Putting it together gives our verified answer: {q['answer']}!",
            "narration": f"Putting it all together gives our verified answer: {q['answer']}! Awesome work!",
        },
    ]

    return {
        "ai_status": {
            "mode": "prototype-video-engine",
            "label": "Procedural Blackboard Video Engine (Prototype AI Video)",
            "is_live": False,
        },
        "title": f"Blackboard Video: {theorem['name']}",
        "duration_sec": 25,
        "scenes": scenes,
    }


def _symbolic_solve_freeform(message: str) -> dict[str, Any]:
    """Deterministic mathematical parser + friendly Socratic tutor for common number theory queries."""
    low = message.lower().strip()

    # Check if user asks to compute a^b mod n
    pow_match = re.search(r"(\d+)\s*\^\s*(\d+)\s*(?:mod|%)\s*(\d+)", low)
    if pow_match:
        a, b, n = int(pow_match.group(1)), int(pow_match.group(2)), int(pow_match.group(3))
        if n >= 2 and b >= 0:
            if is_prime(n):
                res = analyze_fermat_theorem(a, n)
                q_div, r_rem = divmod(b, n - 1) if n > 1 else (0, 0)
                ans = pow(a, b, n)
                steps = [
                    f"Notice the modulus {n} is PRIME!",
                    f"By Fermat's Little Theorem (if {n} ∤ {a}): {a}^{n - 1} ≡ 1 (mod {n}).",
                    f"Divide the exponent {b} by {n - 1}: {b} = {q_div} × {n - 1} + {r_rem}.",
                    f"So {a}^{b} ≡ {a}^{r_rem} ≡ {ans} (mod {n})." if res["gcd"] == 1 else f"Since {n} divides {a}, {a}^{b} ≡ 0 (mod {n}).",
                ]
                return {
                    "reply": f"Aarav: Great question! Before jumping to {ans}, notice WHY it simplifies: {n} is prime, so powers of {a} repeat every {n - 1} steps! Try reducing {b} mod {n - 1} = {r_rem} first — that gives {a}^{r_rem} ≡ {ans} (mod {n}).",
                    "steps": steps,
                }
            else:
                res = analyze_euler_theorem(a, n, b)
                return {
                    "reply": (
                        f"Maya: Let's check gcd({a}, {n}) = {res['gcd']} first! "
                        + (
                            f"Since they are coprime, Euler's Theorem says {a}^φ({n}) = {a}^{res['phi']} ≡ 1 (mod {n}). "
                            f"Dividing exponent {b} by {res['phi']} leaves remainder {res['exp_reduction']['remainder']}, giving {res['exp_reduction']['result']}!"
                            if res["coprime"]
                            else f"Wait! gcd({a}, {n}) = {res['gcd']} ≠ 1, so Euler's Theorem does NOT apply directly! Instead we compute {a}^{b} mod {n} = {res['exp_reduction']['result']} directly."
                        )
                    ),
                    "steps": res["steps"],
                }

    # Check if user asks for phi(n) or totient
    phi_match = re.search(r"(?:phi|φ|totient)\s*\(?\s*(\d+)\s*\)?", low)
    if phi_match:
        n = int(phi_match.group(1))
        if 1 <= n <= 10000:
            tot = euler_totient(n)
            return {
                "reply": f"Maya: To find φ({n}), we factor {n} into primes and remove multiples of each prime factor! That gives φ({n}) = {tot['phi']}.",
                "steps": tot["formula_steps"],
            }

    # Check if user asks for (k)! mod n
    fact_match = re.search(r"(\d+)\s*!\s*(?:mod|%)\s*(\d+)", low)
    if fact_match:
        k, n = int(fact_match.group(1)), int(fact_match.group(2))
        if 2 <= n <= 25 and k == n - 1:
            w = analyze_wilson_theorem(n)
            return {
                "reply": f"Aarav: Look closely at {k}! mod {n} — notice {k} is exactly {n} - 1! By Wilson's Theorem, the answer depends on whether {n} is prime ({n-1} ≡ -1 mod {n}) or composite (0 mod {n} for n > 4).",
                "steps": w["steps"],
            }

    # Conceptual intent matching
    if any(w in low for w in ["why", "when", "condition", "rule", "formula"]):
        if "euler" in low or "phi" in low or "totient" in low:
            return {
                "reply": (
                    "Maya: Euler's Theorem (a^φ(n) ≡ 1 mod n) works ONLY when gcd(a, n) = 1 — meaning a and n share no common factor other than 1! "
                    "Why? Because only coprime numbers can invert and loop cleanly back to 1 on an n-hour clock (just like in RSA encryption)."
                ),
                "steps": THEOREMS["euler"]["example"]["steps"],
            }
        if "wilson" in low or "factorial" in low:
            return {
                "reply": (
                    "Aarav: Wilson's Theorem says (p - 1)! ≡ -1 (mod p) if and only if p is prime! "
                    "Every number from 2 to p-2 pairs up with its inverse to make 1, leaving only 1 × (p-1) ≡ -1. "
                    "And remember: it's a theoretical prime property (too slow for huge primes), but it proves why prime clocks allow division!"
                ),
                "steps": THEOREMS["wilson"]["example"]["steps"],
            }
        if "fermat" in low or "carmichael" in low:
            return {
                "reply": (
                    "Maya: Fermat's Little Theorem is Euler's Theorem specialized for a PRIME clock p! Since φ(p) = p - 1, a^(p-1) ≡ 1 (mod p) whenever p doesn't divide a. "
                    "That's why it's awesome for fast exponents, modular inverses a^(p-2), and spotting composite numbers!"
                ),
                "steps": THEOREMS["fermat"]["example"]["steps"],
            }

    if any(w in low for w in ["example", "another", "simpler", "easy", "explain"]):
        if "wilson" in low:
            return {
                "reply": "Aarav: Let's try a super small Wilson example with p = 5! Check (5 - 1)! = 4! = 24. On a 5-hour clock, 24 = 4×5 + 4, so 4! ≡ 4 ≡ -1 (mod 5). Prime confirmed!",
                "steps": THEOREMS["wilson"]["example"]["steps"],
            }
        if "fermat" in low:
            return {
                "reply": "Maya: Let's try Fermat with p = 5 and a = 2! Fermat says 2^(5-1) = 2^4 ≡ 1 (mod 5). Check: 2^4 = 16, and 16 ÷ 5 leaves remainder 1! Easy, right?",
                "steps": ["Pick prime p = 5 and a = 2 (5 does not divide 2).", "Compute 2^(5-1) = 2^4 = 16.", "16 mod 5 = 1!"],
            }
        return {
            "reply": "Aarav: Let's try a gentle Euler example! Take n = 8 and a = 3. The numbers coprime to 8 are {1, 3, 5, 7}, so φ(8) = 4. Now check 3^4 = 81. Divide 81 by 8: 81 = 10×8 + 1, so 3^4 ≡ 1 (mod 8)!",
            "steps": ["List numbers 1..8 coprime to 8: {1, 3, 5, 7} → φ(8) = 4.", "Check gcd(3, 8) = 1.", "Compute 3^4 = 81 ≡ 1 (mod 8)."],
        }

    if any(w in low for w in ["mistake", "wrong", "stuck", "confused", "error"]):
        return {
            "reply": (
                "Maya: Making mistakes is literally how math brains grow! The 3 most common slips here are:\n"
                "1) Forgetting to check gcd(a, n) = 1 before using Euler's Theorem.\n"
                "2) Reducing a^k mod n by replacing k with (k mod n) instead of (k mod φ(n)) — remember the exponent reduces mod φ(n), NOT mod n!\n"
                "3) For Wilson's Theorem, forgetting that -1 (mod p) equals (p - 1), not 0! Tell me what number you got and we'll spot the exact step together."
            ),
            "steps": [],
        }

    return {
        "reply": (
            "Maya & Aarav: We're right here with you! You can ask us things like:\n"
            "• \"Compute 3^25 mod 7\" or \"Find phi(18)\"\n"
            "• \"Why do we reduce the exponent mod φ(n)?\"\n"
            "• \"Give me a simpler Wilson's Theorem example\"\n"
            "• \"Where did I make a mistake?\""
        ),
        "steps": [],
    }


def chat_with_math_friend(
    message: str,
    question_id: str | None = None,
    history: list[dict[str, str]] | None = None,
    override_key: str | None = None,
    override_provider: str | None = None,
) -> dict[str, Any]:
    """Option 3: Chat With My Math Friend — patient Socratic dialogue."""
    q = _find_question(question_id)
    context_block = ""
    if q:
        context_block = (
            f"\nActive Lab Problem ({q['theorem']} / {q['difficulty']}): {q['prompt']}\n"
            f"Hint: {q['hint']}\n"
            f"(Do not just blurt out {q['answer']} unless the student already solved it or asks to verify their final step; guide them patiently!)\n"
        )

    history_text = ""
    if history:
        recent = history[-6:]
        history_text = "\nRecent chat:\n" + "\n".join(f"{h.get('role', 'user')}: {h.get('text', '')}" for h in recent)

    llm_prompt = f"{context_block}{history_text}\nStudent asks: {message}\nRespond as Maya & Aarav."
    live_text, status = _maybe_live_llm(llm_prompt, override_key, override_provider)

    if live_text:
        return {
            "ai_status": status,
            "speaker": "Maya & Aarav",
            "reply": live_text,
            "steps": [],
        }

    # Check if student asked about the active problem specifically
    low = message.lower()
    if q and any(k in low for k in ["this", "problem", "question", "hint", "help", "why", "how", "start"]):
        theorem = THEOREMS.get(q["theorem"], THEOREMS["euler"])
        return {
            "ai_status": status,
            "speaker": "Maya & Aarav",
            "reply": (
                f"Maya: Let's look at this {theorem['name']} problem together without giving away the ending too fast!\n"
                f"Clue: {q['hint']}\n"
                f"First step to try: {q['steps'][0]}\n"
                f"What do you get after that step? Tell us, or ask 'show next step'!"
            ),
            "steps": [q["steps"][0]],
        }

    if q and "next step" in low:
        return {
            "ai_status": status,
            "speaker": "Aarav",
            "reply": f"Aarav: Here's the full reasoning chain step-by-step so you can follow every jump:",
            "steps": q["steps"],
        }

    symbolic = _symbolic_solve_freeform(message)
    return {
        "ai_status": status,
        "speaker": "Maya & Aarav",
        "reply": symbolic["reply"],
        "steps": symbolic.get("steps", []),
    }
