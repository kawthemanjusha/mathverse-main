"""
MATHVERSE - Curriculum, Theorems, Real-World Applications, Formula Library,
Question Bank, Quiz Zone, Daily Challenge, and Achievement Badges.
"""

from __future__ import annotations
from datetime import date
from typing import Any

THEOREMS: dict[str, dict[str, Any]] = {
    "euler": {
        "id": "euler",
        "name": "Euler's Theorem",
        "subtitle": "The Master Key of Modular Cycles & RSA Encryption",
        "formula": "a^φ(n) ≡ 1 (mod n)   [when gcd(a, n) = 1]",
        "simple_explanation": (
            "Pick a clock size n and a number a that shares NO common factor with n (other than 1). "
            "Count how many numbers from 1 to n share no factor with n — call that count φ(n). "
            "If you multiply a by itself φ(n) times on that n-hour clock, you ALWAYS land back on 1!"
        ),
        "real_world_accuracy": (
            "Euler's Theorem is directly used to prove why RSA encryption works: when n = p × q for two primes, "
            "φ(n) = (p-1)(q-1), and choosing public/private exponents e and d with e·d ≡ 1 (mod φ(n)) guarantees "
            "that (m^e)^d ≡ m (mod n), unlocking the original message."
        ),
        "example": {
            "title": "Clock Size n = 10, Base a = 3",
            "steps": [
                "Find numbers from 1 to 10 coprime to 10: {1, 3, 7, 9}. So φ(10) = 4.",
                "Check gcd(3, 10) = 1 (they share no factor > 1).",
                "Compute 3^4 = 81.",
                "Divide 81 by 10: remainder is 1! So 3^4 ≡ 1 (mod 10).",
            ],
        },
        "color_theme": "electric-blue",
    },
    "wilson": {
        "id": "wilson",
        "name": "Wilson's Theorem",
        "subtitle": "The Prime Mirror & Factorial Symmetry",
        "formula": "(p - 1)! ≡ -1 (mod p)   ⟺   p is prime (p > 1)",
        "simple_explanation": (
            "Multiply all whole numbers from 1 up to (p - 1). Divide by p. "
            "If the remainder is ALWAYS (p - 1) — which is 1 less than p, or -1 on the clock — then p is guaranteed to be PRIME! "
            "Why? Inside a prime clock, every middle number pairs up with a partner that multiplies to 1, leaving only 1 and (p - 1)."
        ),
        "real_world_accuracy": (
            "Important mathematical honesty: Wilson's Theorem is NOT used directly to test huge cryptographic primes or encrypt data "
            "because computing (p - 1)! takes way too many multiplications for large p. Instead, it reveals the deep inverse-pairing "
            "structure of prime fields (ℤ_p*) — the algebraic foundation that modern cryptography and error-correcting codes rely on."
        ),
        "example": {
            "title": "Testing p = 5",
            "steps": [
                "Compute (5 - 1)! = 4! = 1 × 2 × 3 × 4 = 24.",
                "Notice the middle numbers pair up: 2 × 3 = 6 ≡ 1 (mod 5)!",
                "Leftover ends: 1 × 4 = 4.",
                "24 mod 5 = 4 ≡ -1 (mod 5). So 5 is definitely PRIME!",
            ],
        },
        "color_theme": "neon-purple",
    },
    "fermat": {
        "id": "fermat",
        "name": "Fermat's Little Theorem",
        "subtitle": "Lightning Power Cycles & Digital Prime Hunters",
        "formula": "a^(p - 1) ≡ 1 (mod p)   [p prime, p ∤ a]   |   a^p ≡ a (mod p)",
        "simple_explanation": (
            "Euler's Theorem becomes extra fast when the clock size p is PRIME! "
            "Because φ(p) = p - 1, any number a not divisible by p returns to 1 after (p - 1) steps: a^(p-1) ≡ 1 (mod p). "
            "Even better: a^(p-2) gives you the instant modular inverse of a!"
        ),
        "real_world_accuracy": (
            "Fermat's Little Theorem powers fast modular inverses in prime fields and serves as the starting idea for fast primality tests "
            "used to find large primes for TLS/HTTPS and digital signatures. Because rare composite 'Carmichael numbers' (like 561) can trick "
            "the basic Fermat check, real-world cryptographic software upgrades it into the Miller-Rabin primality test."
        ),
        "example": {
            "title": "Base a = 2, Prime p = 7",
            "steps": [
                "7 is prime and does not divide 2.",
                "Compute 2^(7 - 1) = 2^6 = 64.",
                "Divide 64 by 7: 64 = 9 × 7 + 1, remainder is 1!",
                "So 2^6 ≡ 1 (mod 7), and 2^5 = 32 ≡ 4 (mod 7) is the inverse of 2 because 2 × 4 = 8 ≡ 1 (mod 7).",
            ],
        },
        "color_theme": "cyan-lavender",
    },
}


REAL_WORLD_APPLICATIONS: list[dict[str, Any]] = [
    {
        "id": "digital-passwords",
        "title": "Digital Passwords & Secure Messaging",
        "tag": "Cryptography & Modular Locks",
        "theorem_id": "euler",
        "theorem_label": "Euler's Theorem",
        "situation": (
            "When you send a secret password or message over Wi-Fi, anyone listening on the network could read plain text. "
            "Apps scramble your message using a public padlock number so only the server with the secret key can unscramble it."
        ),
        "visual_type": "rsa-lock",
        "math_concept": (
            "Messages are converted into numbers and raised to a public exponent e modulo n = p × q. "
            "Only someone who knows φ(n) = (p-1)(q-1) can compute the secret exponent d ≡ e⁻¹ (mod φ(n))."
        ),
        "accurate_principle": (
            "Euler's Theorem proves that (m^e)^d = m^(1 + k·φ(n)) ≡ m (mod n) when gcd(m, n) = 1 (and the Chinese Remainder Theorem covers all remaining m mod pq)."
        ),
        "numerical_example": {
            "label": "Tiny Padlock Example (p=3, q=11, n=33, φ(33)=20)",
            "lines": [
                "Secret number message: m = 4",
                "Public key: (e = 3, n = 33) → Encrypt: 4³ mod 33 = 64 mod 33 = 31",
                "Private key: d = 7 (since 3×7 = 21 = 1 + 1×20)",
                "Decrypt: 31⁷ mod 33 = 4! Euler's Theorem snaps the message back!",
            ],
        },
        "video_script": {
            "title": "How Modular Math Locks Your Password",
            "duration_sec": 24,
            "scenes": [
                {
                    "time": 0,
                    "duration": 6,
                    "speaker": "Maya",
                    "mood": "excited",
                    "visual": "wifi-packet",
                    "board_lines": ["Message: 'HI' → Number m = 4", "Public Padlock: (e = 3, n = 33)"],
                    "subtitle": "Hi! When you send a password, public-key math turns it into a number and locks it!",
                    "narration": "Hi! When you send a password, public key math turns it into a number and locks it with modular arithmetic.",
                },
                {
                    "time": 6,
                    "duration": 6,
                    "speaker": "Aarav",
                    "mood": "pointing",
                    "visual": "encrypt-gear",
                    "board_lines": ["Lock it: c = 4³ mod 33", "64 ÷ 33 → remainder 31", "Sent over Wi-Fi: 31"],
                    "subtitle": "Raise 4 to the 3rd power on a 33-hour clock: 64 leaves remainder 31. Hackers only see 31!",
                    "narration": "We raise 4 to the third power on a 33 hour clock. 64 leaves remainder 31, so snoops only see 31!",
                },
                {
                    "time": 12,
                    "duration": 6,
                    "speaker": "Maya",
                    "mood": "thinking",
                    "visual": "euler-circle",
                    "board_lines": ["φ(33) = (3-1)(11-1) = 20", "3 × 7 = 21 = 1 + 20", "Euler: m^20 ≡ 1 (mod 33)"],
                    "subtitle": "Because φ(33) = 20, Euler's Theorem guarantees raising to 20 brings numbers back to 1!",
                    "narration": "Because phi of 33 is 20, Euler's Theorem guarantees that raising to power 20 brings coprime numbers back to 1!",
                },
                {
                    "time": 18,
                    "duration": 6,
                    "speaker": "Aarav",
                    "mood": "happy",
                    "visual": "unlock-success",
                    "board_lines": ["Unlock: 31⁷ mod 33", "= 4^(3×7) = 4^(20+1)", "≡ 1 × 4 = 4 (Unlocked!)"],
                    "subtitle": "Using secret key d = 7, 31⁷ mod 33 unlocks right back to 4. Math keeps your message safe!",
                    "narration": "Using the secret key d equals 7, 31 to the 7 mod 33 unlocks right back to 4. Math keeps your message safe!",
                },
            ],
        },
    },
    {
        "id": "online-banking",
        "title": "Online Banking & HTTPS Certificates",
        "tag": "Digital Trust & Key Verification",
        "theorem_id": "fermat",
        "theorem_label": "Fermat's Little Theorem & Euler's Theorem",
        "situation": (
            "Before your browser sends a credit card or bank login, it checks the bank's digital certificate "
            "and generates huge prime numbers behind the scenes to build an encrypted TLS tunnel."
        ),
        "visual_type": "bank-shield",
        "math_concept": (
            "Banks rely on 2048-bit prime numbers. How does a computer verify whether a 600-digit number is prime in milliseconds? "
            "It tests Fermat-style power congruences a^(n-1) mod n using fast binary exponentiation!"
        ),
        "accurate_principle": (
            "Fermat's Little Theorem states a^(p-1) ≡ 1 (mod p) for prime p. Modern banking systems use Miller-Rabin "
            "(an enhanced version of Fermat's test that avoids Carmichael number traps) to find huge primes, and Euler's Theorem for RSA signatures."
        ),
        "numerical_example": {
            "label": "Spotting a Fake Prime Fast",
            "lines": [
                "Candidate n = 15 (let's test base a = 2)",
                "Compute 2^(15-1) mod 15 = 2¹⁴ mod 15",
                "Since 2⁴ = 16 ≡ 1 (mod 15), 2¹⁴ = (2⁴)³ × 2² ≡ 1 × 4 = 4 (mod 15)",
                "4 ≠ 1! By Fermat's Little Theorem, 15 is 100% NOT prime — rejected instantly!",
            ],
        },
        "video_script": {
            "title": "How Banks Hunt Giant Prime Numbers",
            "duration_sec": 24,
            "scenes": [
                {
                    "time": 0,
                    "duration": 6,
                    "speaker": "Aarav",
                    "mood": "excited",
                    "visual": "bank-vault",
                    "board_lines": ["HTTPS Padlock needs huge PRIMES", "600+ digits long!"],
                    "subtitle": "Every green HTTPS lock in online banking depends on giant prime numbers!",
                    "narration": "Every green HTTPS lock in online banking depends on giant prime numbers over 600 digits long!",
                },
                {
                    "time": 6,
                    "duration": 6,
                    "speaker": "Maya",
                    "mood": "pointing",
                    "visual": "fermat-test",
                    "board_lines": ["Fermat Check: a^(n-1) ≡ 1 (mod n)?", "Test n = 15 with a = 2:", "2¹⁴ mod 15 = 4 ≠ 1"],
                    "subtitle": "Instead of dividing by every number, Fermat's Little Theorem tests 2^(n-1) mod n in a flash.",
                    "narration": "Instead of dividing by trillions of numbers, Fermat's Little Theorem tests 2 to the n minus 1 mod n in a flash.",
                },
                {
                    "time": 12,
                    "duration": 6,
                    "speaker": "Aarav",
                    "mood": "thinking",
                    "visual": "carmichael-warning",
                    "board_lines": ["Watch out for 561 (Carmichael)!", "Real apps upgrade Fermat →", "Miller-Rabin Primality Test"],
                    "subtitle": "Clever numbers like 561 can trick basic Fermat, so banks upgrade it to Miller-Rabin!",
                    "narration": "Clever composite numbers like 561 can trick the basic Fermat check, so banks upgrade it to the Miller-Rabin test!",
                },
                {
                    "time": 18,
                    "duration": 6,
                    "speaker": "Maya",
                    "mood": "happy",
                    "visual": "bank-verified",
                    "board_lines": ["Test n = 13: 2¹² mod 13 = 1", "Verified prime → Safe Bank Key!"],
                    "subtitle": "Verified primes lock your bank transfers so only you and your bank can read them.",
                    "narration": "Verified primes lock your bank transfers so only you and your bank can read them.",
                },
            ],
        },
    },
    {
        "id": "digital-locks",
        "title": "Digital Locks, Signatures & Authentication",
        "tag": "Modular Inverses & Verification",
        "theorem_id": "fermat",
        "theorem_label": "Fermat's Little Theorem (Modular Inverses)",
        "situation": (
            "Software updates and keycards carry digital signatures so your phone knows an update truly came from the trusted company and wasn't tampered with."
        ),
        "visual_type": "signature-seal",
        "math_concept": (
            "Digital signature schemes (like ECDSA and DSA) constantly compute modular division — multiplying by a modular inverse a⁻¹ mod p inside a prime field."
        ),
        "accurate_principle": (
            "When p is prime, Fermat's Little Theorem gives an explicit formula for the modular inverse: "
            "since a · a^(p-2) = a^(p-1) ≡ 1 (mod p), we have a⁻¹ ≡ a^(p-2) (mod p)!"
        ),
        "numerical_example": {
            "label": "Finding a Secret Unlock Multiplier mod 11",
            "lines": [
                "Prime clock p = 11, key step a = 3",
                "We need x such that 3 × x ≡ 1 (mod 11)",
                "Fermat's Shortcut: x ≡ 3^(11-2) = 3⁹ (mod 11)",
                "3⁹ mod 11 = 4. Check: 3 × 4 = 12 ≡ 1 (mod 11)!",
            ],
        },
        "video_script": {
            "title": "Modular Inverses: The Undo Button in Digital Locks",
            "duration_sec": 20,
            "scenes": [
                {
                    "time": 0,
                    "duration": 5,
                    "speaker": "Maya",
                    "mood": "excited",
                    "visual": "signature-badge",
                    "board_lines": ["Digital Lock Check:", "Need undo key a⁻¹ mod p"],
                    "subtitle": "Digital signatures need an 'undo' multiplier on a prime clock to verify identity!",
                    "narration": "Digital signatures need an undo multiplier on a prime clock to verify who signed a file!",
                },
                {
                    "time": 5,
                    "duration": 5,
                    "speaker": "Aarav",
                    "mood": "pointing",
                    "visual": "inverse-bridge",
                    "board_lines": ["Fermat: a^(p-1) ≡ 1 (mod p)", "Split one 'a' out:", "a × a^(p-2) ≡ 1 (mod p)"],
                    "subtitle": "Pulling one 'a' out of a^(p-1) reveals that a^(p-2) is the exact inverse of a!",
                    "narration": "Pulling one a out of a to the p minus 1 reveals that a to the p minus 2 is the exact inverse of a!",
                },
                {
                    "time": 10,
                    "duration": 5,
                    "speaker": "Maya",
                    "mood": "happy",
                    "visual": "clock-step",
                    "board_lines": ["p = 11, a = 3", "3⁻¹ ≡ 3⁹ ≡ 4 (mod 11)"],
                    "subtitle": "On an 11-hour clock, the inverse of 3 is 3⁹ mod 11, which equals 4.",
                    "narration": "On an 11 hour clock, the inverse of 3 is 3 to the 9 mod 11, which equals 4.",
                },
                {
                    "time": 15,
                    "duration": 5,
                    "speaker": "Aarav",
                    "mood": "happy",
                    "visual": "unlock-success",
                    "board_lines": ["Verify: 3 × 4 = 12", "12 mod 11 = 1 ✓ Seal Valid!"],
                    "subtitle": "3 times 4 is 12, which is 1 on an 11-hour clock. The digital seal is verified!",
                    "narration": "3 times 4 is 12, which is 1 on an 11 hour clock. The digital seal is verified!",
                },
            ],
        },
    },
    {
        "id": "prime-foundations",
        "title": "Computer Security & Prime Field Foundations",
        "tag": "Finite Fields & Algebraic Symmetry",
        "theorem_id": "wilson",
        "theorem_label": "Wilson's Theorem (Theoretical Foundation)",
        "situation": (
            "Why do computer scientists obsess over prime numbers instead of ordinary composite numbers when building secure prime fields?"
        ),
        "visual_type": "prime-field",
        "math_concept": (
            "In modulo n arithmetic, you can only divide cleanly by every nonzero number if n is PRIME. "
            "Wilson's Theorem visually proves this perfect pairing property of prime numbers!"
        ),
        "accurate_principle": (
            "Wilson's Theorem ((p-1)! ≡ -1 mod p) is not run as a fast encryption algorithm itself, because (p-1)! is huge. "
            "Instead, it proves that in ℤ_p*, every number from 2 to p-2 has a unique partner inverse, forming a complete finite field — "
            "the exact algebraic playground used by Diffie-Hellman, AES finite fields, and Reed-Solomon QR codes."
        ),
        "numerical_example": {
            "label": "Prime 7 vs Composite 6",
            "lines": [
                "Prime p = 7: pairs are (2×4≡1), (3×5≡1), leaving 1 and 6 ≡ -1.",
                "Product 6! = 720 ≡ 6 ≡ -1 (mod 7). Every nonzero element is invertible!",
                "Composite n = 6: 2 and 3 have NO inverse mod 6 (2×3 = 6 ≡ 0!).",
                "Product 5! = 120 ≡ 0 (mod 6). Composite clocks collapse!",
            ],
        },
        "video_script": {
            "title": "Why Primes Build Unbreakable Math Playgrounds",
            "duration_sec": 22,
            "scenes": [
                {
                    "time": 0,
                    "duration": 6,
                    "speaker": "Maya",
                    "mood": "thinking",
                    "visual": "prime-vs-comp",
                    "board_lines": ["Why do security systems love PRIMES?", "Compare Clock 7 vs Clock 6"],
                    "subtitle": "Ever wondered why security engineers always pick prime clocks instead of normal numbers?",
                    "narration": "Ever wondered why security engineers always pick prime clocks instead of composite numbers?",
                },
                {
                    "time": 6,
                    "duration": 6,
                    "speaker": "Aarav",
                    "mood": "pointing",
                    "visual": "wilson-pairs",
                    "board_lines": ["Prime p = 7: 2×4≡1, 3×5≡1", "6! = 1×(2×4)×(3×5)×6 ≡ -1 (mod 7)"],
                    "subtitle": "Wilson's Theorem shows that on a prime clock, every middle number finds a unique inverse partner!",
                    "narration": "Wilson's Theorem shows that on a prime clock, every middle number finds a unique inverse partner!",
                },
                {
                    "time": 12,
                    "duration": 5,
                    "speaker": "Maya",
                    "mood": "excited",
                    "visual": "composite-collapse",
                    "board_lines": ["Composite n = 6: 2×3 ≡ 0!", "5! = 120 ≡ 0 (mod 6) — No inverses!"],
                    "subtitle": "On composite clock 6, 2 times 3 collapses to 0, breaking division! Wilson's factorial drops to 0.",
                    "narration": "On composite clock 6, 2 times 3 collapses to 0, breaking division! Wilson's factorial drops to 0.",
                },
                {
                    "time": 17,
                    "duration": 5,
                    "speaker": "Aarav",
                    "mood": "happy",
                    "visual": "qr-shield",
                    "board_lines": ["Prime Fields power QR codes,", "Diffie-Hellman & Error Correction!"],
                    "subtitle": "Wilson's Theorem isn't run for encryption directly, it proves prime fields always work cleanly!",
                    "narration": "While Wilson's Theorem isn't run directly for encryption, it proves prime fields give us clean division for QR codes and key exchange!",
                },
            ],
        },
    },
    {
        "id": "modular-computing",
        "title": "Modular Arithmetic in Computing & Hashing",
        "tag": "Fast Exponents & Hash Tables",
        "theorem_id": "euler",
        "theorem_label": "Euler's Theorem & Modular Reduction",
        "situation": (
            "Computers constantly handle gigantic numbers that would overflow 64-bit memory — from checksums and hash tables to cryptographic key exchange."
        ),
        "visual_type": "cpu-pipeline",
        "math_concept": (
            "Instead of computing a massive number like 7^1000000 first and dividing later, modular exponentiation reduces at every step, "
            "and Euler's Theorem shrinks the exponent itself modulo φ(n)!"
        ),
        "accurate_principle": (
            "When gcd(a, n) = 1, Euler's Theorem lets a computer replace a massive exponent k with (k mod φ(n)), turning millions of steps into a handful."
        ),
        "numerical_example": {
            "label": "Compute 7^1002 mod 10 Instantly",
            "lines": [
                "Base a = 7, modulus n = 10, gcd(7, 10) = 1",
                "φ(10) = 4, so 7⁴ ≡ 1 (mod 10)",
                "Divide 1002 by 4: 1002 = 250 × 4 + 2",
                "7^1002 ≡ (7⁴)^250 × 7² ≡ 1 × 49 ≡ 9 (mod 10)!",
            ],
        },
        "video_script": {
            "title": "How Computers Tame Gigantic Exponents",
            "duration_sec": 20,
            "scenes": [
                {
                    "time": 0,
                    "duration": 5,
                    "speaker": "Aarav",
                    "mood": "thinking",
                    "visual": "overflow-alert",
                    "board_lines": ["Compute: 7^1002 mod 10", "7^1002 has 847 digits! Too big!"],
                    "subtitle": "7 to the power 1002 has 847 digits! Even big calculators can choke on that.",
                    "narration": "7 to the power 1002 has 847 digits! Normal calculators overflow right away.",
                },
                {
                    "time": 5,
                    "duration": 5,
                    "speaker": "Maya",
                    "mood": "pointing",
                    "visual": "euler-circle",
                    "board_lines": ["gcd(7, 10) = 1, φ(10) = 4", "Euler says: 7⁴ ≡ 1 (mod 10)"],
                    "subtitle": "Euler's Theorem tells our computer that every 4 powers of 7 reset right back to 1 mod 10!",
                    "narration": "Euler's Theorem tells our computer that every 4 powers of 7 reset right back to 1 mod 10!",
                },
                {
                    "time": 10,
                    "duration": 5,
                    "speaker": "Aarav",
                    "mood": "excited",
                    "visual": "exponent-shrink",
                    "board_lines": ["1002 = 250 × 4 + 2", "7^1002 ≡ (7⁴)^250 × 7² (mod 10)"],
                    "subtitle": "Divide 1002 by 4: we get 250 full loops of 1, with just 2 steps left over!",
                    "narration": "Divide 1002 by 4. We get 250 full loops of 1, with just 2 steps left over!",
                },
                {
                    "time": 15,
                    "duration": 5,
                    "speaker": "Maya",
                    "mood": "happy",
                    "visual": "unlock-success",
                    "board_lines": ["1 × 7² = 49", "49 mod 10 = 9! Done in 1 second!"],
                    "subtitle": "7 squared is 49, mod 10 is 9! A giant 847-digit problem solved in your head!",
                    "narration": "7 squared is 49, mod 10 is 9! A giant problem solved in one second!",
                },
            ],
        },
    },
    {
        "id": "repeating-patterns",
        "title": "Repeating Patterns, Calendars & Cyclic Codes",
        "tag": "Periodic Cycles & Rhythms",
        "theorem_id": "fermat",
        "theorem_label": "Fermat's Little Theorem & Euler Cycles",
        "situation": (
            "From predicting what day of the week a date falls on 500 years from now, to repeating decimal expansions like 1/7 = 0.142857..., modular powers create predictable rhythms."
        ),
        "visual_type": "cycle-wheel",
        "math_concept": (
            "Multiplying by 10 modulo 7 cycles through the exact digits of 1/7! And the cycle length ALWAYS divides φ(n) — or (p-1) when p is prime."
        ),
        "accurate_principle": (
            "Because 10^6 ≡ 1 (mod 7) by Fermat's Little Theorem, the decimal expansion of 1/7 repeats every 6 digits (a divisor of 7-1 = 6)."
        ),
        "numerical_example": {
            "label": "Why 1/7 Repeats Every 6 Digits",
            "lines": [
                "Prime p = 7, base a = 10 ≡ 3 (mod 7)",
                "Powers of 3 mod 7: 3, 2, 6, 4, 5, 1 — cycle length = 6!",
                "By Fermat's Little Theorem: 10⁶ ≡ 1 (mod 7)",
                "Long-division remainders repeat after 6 steps → 0.142857142857...",
            ],
        },
        "video_script": {
            "title": "Hidden Music in Repeating Decimals",
            "duration_sec": 20,
            "scenes": [
                {
                    "time": 0,
                    "duration": 5,
                    "speaker": "Maya",
                    "mood": "excited",
                    "visual": "decimal-wave",
                    "board_lines": ["1 ÷ 7 = 0.142857 142857...", "Why 6 repeating digits?"],
                    "subtitle": "Why does 1 divided by 7 repeat 1-4-2-8-5-7 forever in a 6-digit loop?",
                    "narration": "Why does 1 divided by 7 repeat 1 4 2 8 5 7 forever in a 6 digit loop?",
                },
                {
                    "time": 5,
                    "duration": 5,
                    "speaker": "Aarav",
                    "mood": "pointing",
                    "visual": "cycle-wheel",
                    "board_lines": ["Long division multiplies remainder by 10 mod 7:", "1 → 3 → 2 → 6 → 4 → 5 → 1!"],
                    "subtitle": "Each division step multiplies the remainder by 10 mod 7: 1, 3, 2, 6, 4, 5, and back to 1!",
                    "narration": "Each division step multiplies the remainder by 10 mod 7: 1, 3, 2, 6, 4, 5, and back to 1!",
                },
                {
                    "time": 10,
                    "duration": 5,
                    "speaker": "Maya",
                    "mood": "thinking",
                    "visual": "fermat-test",
                    "board_lines": ["Fermat's Little Theorem:", "10^(7-1) = 10⁶ ≡ 1 (mod 7)"],
                    "subtitle": "Fermat's Little Theorem guarantees 10⁶ ≡ 1 mod 7, so the loop MUST reset by step 6!",
                    "narration": "Fermat's Little Theorem guarantees 10 to the 6 is 1 mod 7, so the loop must reset by step 6!",
                },
                {
                    "time": 15,
                    "duration": 5,
                    "speaker": "Aarav",
                    "mood": "happy",
                    "visual": "unlock-success",
                    "board_lines": ["Cycle length always divides (p - 1)!", "Number theory explains the rhythm!"],
                    "subtitle": "Every repeating decimal rhythm follows Fermat and Euler's modular cycles!",
                    "narration": "Every repeating decimal rhythm follows Fermat and Euler's modular cycles!",
                },
            ],
        },
    },
]


FORMULA_LIBRARY: list[dict[str, Any]] = [
    {
        "id": "euler-totient-def",
        "theorem": "Euler's Theorem",
        "title": "Euler's Totient Function φ(n)",
        "formula": "φ(n) = n · ∏_{p | n} (1 - 1/p)",
        "when_to_use": "Count integers in {1, ..., n} coprime to n. For prime p, φ(p) = p - 1; for p^k, φ(p^k) = p^k - p^(k-1).",
        "example": "φ(12) = 12 · (1 - 1/2) · (1 - 1/3) = 4  ({1, 5, 7, 11})",
    },
    {
        "id": "euler-main",
        "theorem": "Euler's Theorem",
        "title": "Euler's Congruence Theorem",
        "formula": "a^φ(n) ≡ 1 (mod n)   when gcd(a, n) = 1",
        "when_to_use": "Simplify large modular exponents by reducing the exponent modulo φ(n).",
        "example": "3^φ(10) = 3^4 = 81 ≡ 1 (mod 10)",
    },
    {
        "id": "euler-rsa",
        "theorem": "Euler's Theorem",
        "title": "RSA Key Relation",
        "formula": "e · d ≡ 1 (mod φ(n)),   n = p · q,   φ(n) = (p-1)(q-1)",
        "when_to_use": "Find decryption exponent d from public exponent e for distinct primes p, q.",
        "example": "p=3, q=11 ⇒ φ(33)=20; e=3 ⇒ d=7 since 3×7=21≡1 (mod 20)",
    },
    {
        "id": "wilson-main",
        "theorem": "Wilson's Theorem",
        "title": "Wilson's Primality Criterion",
        "formula": "(p - 1)! ≡ -1 ≡ p - 1 (mod p)  ⟺  p is prime",
        "when_to_use": "Theoretical prime characterization and simplifying factorials modulo a prime p.",
        "example": "6! = 720 = 102×7 + 6 ≡ -1 (mod 7)",
    },
    {
        "id": "wilson-p-minus-2",
        "theorem": "Wilson's Theorem",
        "title": "(p - 2)! Corollary",
        "formula": "(p - 2)! ≡ 1 (mod p)   for prime p ≥ 2",
        "when_to_use": "Quickly evaluate (p - 2)! mod p without multiplying all terms.",
        "example": "(11 - 2)! = 9! ≡ 1 (mod 11)",
    },
    {
        "id": "fermat-main",
        "theorem": "Fermat's Little Theorem",
        "title": "Fermat's Little Theorem (Coprime Form)",
        "formula": "a^(p - 1) ≡ 1 (mod p)   when p is prime and p ∤ a",
        "when_to_use": "Fast modular exponent reduction modulo a prime p and primality testing.",
        "example": "2^(7-1) = 2^6 = 64 ≡ 1 (mod 7)",
    },
    {
        "id": "fermat-general",
        "theorem": "Fermat's Little Theorem",
        "title": "Fermat's Little Theorem (General Form)",
        "formula": "a^p ≡ a (mod p)   for every integer a and prime p",
        "when_to_use": "Holds even when p divides a! Great for reducing a^p directly.",
        "example": "14^7 ≡ 14 ≡ 0 (mod 7), and 3^7 ≡ 3 (mod 7)",
    },
    {
        "id": "fermat-inverse",
        "theorem": "Fermat's Little Theorem",
        "title": "Fermat Modular Inverse Formula",
        "formula": "a⁻¹ ≡ a^(p - 2) (mod p)   when p is prime and p ∤ a",
        "when_to_use": "Compute modular division (b / a) mod p = b · a^(p-2) mod p.",
        "example": "4⁻¹ mod 7 ≡ 4^5 = 1024 ≡ 2 (mod 7), since 4×2 = 8 ≡ 1",
    },
]


QUESTION_BANK: list[dict[str, Any]] = [
    # --- BEGINNER ---
    {
        "id": "q-b-euler-1",
        "theorem": "euler",
        "difficulty": "beginner",
        "type": "numeric",
        "prompt": "Find Euler's totient φ(7): how many numbers from 1 to 7 share no common factor > 1 with 7?",
        "answer": "6",
        "hint": "7 is a prime number! Which numbers between 1 and 7 divide into 7?",
        "steps": [
            "7 is a prime number, so its only positive divisors are 1 and 7.",
            "Every number in {1, 2, 3, 4, 5, 6} has gcd(k, 7) = 1.",
            "Count them: there are 7 - 1 = 6 numbers. So φ(7) = 6.",
        ],
    },
    {
        "id": "q-b-euler-2",
        "theorem": "euler",
        "difficulty": "beginner",
        "type": "mcq",
        "prompt": "For which base a can we apply Euler's Theorem a^φ(10) ≡ 1 (mod 10)?",
        "options": ["a = 2", "a = 5", "a = 3", "a = 10"],
        "answer": "a = 3",
        "hint": "Euler's Theorem requires gcd(a, 10) = 1. Check which option shares NO factor with 10 = 2 × 5.",
        "steps": [
            "10 has prime factors 2 and 5.",
            "a = 2 shares factor 2; a = 5 shares factor 5; a = 10 shares both.",
            "Only a = 3 has gcd(3, 10) = 1, so 3^φ(10) = 3^4 = 81 ≡ 1 (mod 10).",
        ],
    },
    {
        "id": "q-b-wilson-1",
        "theorem": "wilson",
        "difficulty": "beginner",
        "type": "numeric",
        "prompt": "Using Wilson's Theorem, what is 4! mod 5?",
        "answer": "4",
        "hint": "5 is prime! Wilson's Theorem says (p - 1)! ≡ p - 1 (mod p).",
        "steps": [
            "Since p = 5 is prime, Wilson's Theorem states (5 - 1)! ≡ -1 ≡ 4 (mod 5).",
            "Verify directly: 4! = 1 × 2 × 3 × 4 = 24.",
            "24 = 4 × 5 + 4, so the remainder mod 5 is 4.",
        ],
    },
    {
        "id": "q-b-wilson-2",
        "theorem": "wilson",
        "difficulty": "beginner",
        "type": "mcq",
        "prompt": "According to Wilson's Theorem, if (n - 1)! ≡ -1 (mod n) for an integer n > 1, what MUST be true about n?",
        "options": ["n is even", "n is prime", "n is a square number", "n is divisible by 3"],
        "answer": "n is prime",
        "hint": "Wilson's Theorem is an 'if and only if' test for a special kind of number!",
        "steps": [
            "Wilson's Theorem says (n - 1)! ≡ -1 (mod n) if and only if n is prime.",
            "If n is composite (> 4), factors of n appear inside (n-1)!, making (n-1)! ≡ 0 (mod n).",
        ],
    },
    {
        "id": "q-b-fermat-1",
        "theorem": "fermat",
        "difficulty": "beginner",
        "type": "numeric",
        "prompt": "By Fermat's Little Theorem, what is 3^6 mod 7?",
        "answer": "1",
        "hint": "Notice 7 is prime and 6 = 7 - 1. Does 7 divide 3?",
        "steps": [
            "p = 7 is prime and 7 does not divide a = 3.",
            "By Fermat's Little Theorem, a^(p-1) ≡ 1 (mod p).",
            "So 3^(7-1) = 3^6 ≡ 1 (mod 7). (Check: 729 = 104×7 + 1.)",
        ],
    },
    {
        "id": "q-b-fermat-2",
        "theorem": "fermat",
        "difficulty": "beginner",
        "type": "mcq",
        "prompt": "Which statement of Fermat's Little Theorem is ALWAYS true for ANY integer a and prime p (even if p divides a)?",
        "options": ["a^(p-1) ≡ 1 (mod p)", "a^p ≡ a (mod p)", "a^p ≡ 1 (mod p)", "(a-1)! ≡ -1 (mod p)"],
        "answer": "a^p ≡ a (mod p)",
        "hint": "If p divides a, then a ≡ 0 (mod p), so a^(p-1) is 0, NOT 1!",
        "steps": [
            "If p ∤ a, multiplying a^(p-1) ≡ 1 by a gives a^p ≡ a (mod p).",
            "If p | a, both a^p and a are 0 (mod p), so a^p ≡ a (mod p) STILL holds!",
        ],
    },

    # --- INTERMEDIATE ---
    {
        "id": "q-i-euler-1",
        "theorem": "euler",
        "difficulty": "intermediate",
        "type": "numeric",
        "prompt": "Compute Euler's totient φ(15).",
        "answer": "8",
        "hint": "Factor 15 = 3 × 5 and use φ(p·q) = (p - 1)(q - 1).",
        "steps": [
            "15 = 3 × 5 (two distinct primes).",
            "φ(15) = φ(3) × φ(5) = (3 - 1)(5 - 1) = 2 × 4 = 8.",
            "The 8 coprime numbers are {1, 2, 4, 7, 8, 11, 13, 14}.",
        ],
    },
    {
        "id": "q-i-euler-2",
        "theorem": "euler",
        "difficulty": "intermediate",
        "type": "numeric",
        "prompt": "Use Euler's Theorem to find the last digit of 3^20 (i.e., 3^20 mod 10).",
        "answer": "1",
        "hint": "Find φ(10) first, then divide 20 by φ(10)!",
        "steps": [
            "10 = 2 × 5, so φ(10) = (2 - 1)(5 - 1) = 4.",
            "Since gcd(3, 10) = 1, Euler's Theorem gives 3^4 ≡ 1 (mod 10).",
            "3^20 = (3^4)^5 ≡ 1^5 = 1 (mod 10). The last digit is 1!",
        ],
    },
    {
        "id": "q-i-wilson-1",
        "theorem": "wilson",
        "difficulty": "intermediate",
        "type": "numeric",
        "prompt": "What is 10! mod 11?",
        "answer": "10",
        "hint": "11 is prime! Avoid computing 3,628,800 — use Wilson's Theorem!",
        "steps": [
            "11 is a prime number, and 10 = 11 - 1.",
            "By Wilson's Theorem, (11 - 1)! = 10! ≡ -1 (mod 11).",
            "In positive remainders modulo 11, -1 ≡ 11 - 1 = 10.",
        ],
    },
    {
        "id": "q-i-wilson-2",
        "theorem": "wilson",
        "difficulty": "intermediate",
        "type": "numeric",
        "prompt": "Compute 8! mod 9 (without expanding 40,320!).",
        "answer": "0",
        "hint": "Is 9 prime or composite? Look at the factors inside 8! = 1×2×3×4×5×6×7×8.",
        "steps": [
            "9 = 3 × 3 is composite (and > 4).",
            "Inside 8! we have both 3 and 6 = 2 × 3, so 3 × 6 = 18 is divisible by 9!",
            "Therefore 8! is a multiple of 9, giving 8! ≡ 0 (mod 9).",
        ],
    },
    {
        "id": "q-i-fermat-1",
        "theorem": "fermat",
        "difficulty": "intermediate",
        "type": "numeric",
        "prompt": "Use Fermat's Little Theorem to find 5^100 mod 11.",
        "answer": "1",
        "hint": "Since 11 is prime, 5^10 ≡ 1 (mod 11). Write 100 as a multiple of 10!",
        "steps": [
            "11 is prime and 11 ∤ 5, so 5^(11-1) = 5^10 ≡ 1 (mod 11).",
            "100 = 10 × 10, so 5^100 = (5^10)^10.",
            "(5^10)^10 ≡ 1^10 = 1 (mod 11).",
        ],
    },
    {
        "id": "q-i-fermat-2",
        "theorem": "fermat",
        "difficulty": "intermediate",
        "type": "numeric",
        "prompt": "Using Fermat's inverse formula a⁻¹ ≡ a^(p-2) (mod p), find the modular inverse of 3 modulo 7 (between 1 and 6).",
        "answer": "5",
        "hint": "Compute 3^5 mod 7, or look for x in {1..6} such that 3x ≡ 1 (mod 7).",
        "steps": [
            "p = 7 is prime, so 3⁻¹ ≡ 3^(7-2) = 3^5 (mod 7).",
            "3^2 = 9 ≡ 2 (mod 7); 3^4 ≡ 2^2 = 4 (mod 7).",
            "3^5 = 3^4 × 3 ≡ 4 × 3 = 12 ≡ 5 (mod 7). Check: 3 × 5 = 15 ≡ 1 (mod 7)!",
        ],
    },

    # --- ADVANCED ---
    {
        "id": "q-a-euler-1",
        "theorem": "euler",
        "difficulty": "advanced",
        "type": "numeric",
        "prompt": "Find the last two digits of 7^202 (that is, compute 7^202 mod 100).",
        "answer": "49",
        "hint": "First find φ(100) since gcd(7, 100) = 1. 100 = 2² × 5².",
        "steps": [
            "100 = 2² × 5², so φ(100) = 100 × (1 - 1/2) × (1 - 1/5) = 40.",
            "Since gcd(7, 100) = 1, Euler's Theorem says 7^40 ≡ 1 (mod 100).",
            "Divide 202 by 40: 202 = 5 × 40 + 2.",
            "7^202 = (7^40)^5 × 7^2 ≡ 1^5 × 49 = 49 (mod 100).",
        ],
    },
    {
        "id": "q-a-euler-2",
        "theorem": "euler",
        "difficulty": "advanced",
        "type": "numeric",
        "prompt": "In a tiny RSA lock, p = 5, q = 11, and public exponent e = 3. What is the private decryption exponent d (with 1 < d < φ(55))?",
        "answer": "27",
        "hint": "Compute φ(55) = (5-1)(11-1) = 40, then solve 3d ≡ 1 (mod 40).",
        "steps": [
            "n = 5 × 11 = 55, and φ(55) = (5 - 1)(11 - 1) = 4 × 10 = 40.",
            "We need 3 × d ≡ 1 (mod 40), i.e. 3d = 1 + 40k.",
            "Try k = 2: 1 + 40(2) = 81, and 81 ÷ 3 = 27!",
            "Check: 3 × 27 = 81 ≡ 1 (mod 40).",
        ],
    },
    {
        "id": "q-a-wilson-1",
        "theorem": "wilson",
        "difficulty": "advanced",
        "type": "numeric",
        "prompt": "Using Wilson's Theorem, compute 11! mod 13.",
        "answer": "1",
        "hint": "13 is prime, and 12! = 12 × 11! ≡ -1 (mod 13). Notice 12 ≡ -1 (mod 13)!",
        "steps": [
            "By Wilson's Theorem for prime p = 13: 12! ≡ -1 (mod 13).",
            "Write 12! = 12 × 11! ≡ (-1) × 11! (mod 13).",
            "So (-1) × 11! ≡ -1 (mod 13), which cancels to 11! ≡ 1 (mod 13)!",
            "(In general, (p - 2)! ≡ 1 (mod p) for any prime p.)",
        ],
    },
    {
        "id": "q-a-wilson-2",
        "theorem": "wilson",
        "difficulty": "advanced",
        "type": "numeric",
        "prompt": "Find 15! mod 17 using Wilson's Theorem.",
        "answer": "1",
        "hint": "Use the (p - 2)! corollary of Wilson's Theorem for prime p = 17!",
        "steps": [
            "17 is prime, so Wilson's Theorem gives 16! ≡ -1 (mod 17).",
            "16! = 16 × 15! ≡ (-1) × 15! (mod 17).",
            "Thus (-1) × 15! ≡ -1 (mod 17) ⇒ 15! ≡ 1 (mod 17).",
        ],
    },
    {
        "id": "q-a-fermat-1",
        "theorem": "fermat",
        "difficulty": "advanced",
        "type": "numeric",
        "prompt": "Compute 2^35 mod 13 using Fermat's Little Theorem.",
        "answer": "6",
        "hint": "Since 13 is prime, 2^12 ≡ 1 (mod 13). Reduce the exponent 35 modulo 12!",
        "steps": [
            "13 is prime and 13 ∤ 2, so 2^12 ≡ 1 (mod 13).",
            "35 = 2 × 12 + 11, so 2^35 ≡ 2^11 (mod 13).",
            "Notice 2^12 ≡ 1 (mod 13), so 2^11 ≡ 2⁻¹ (mod 13). Since 2 × 7 = 14 ≡ 1 (mod 13), Wait: check carefully! 2 × 7 = 14 ≡ 1 (mod 13)?",
            "Let's check directly: 2^4 = 16 ≡ 3 (mod 13); 2^8 ≡ 9; 2^11 = 2^8 × 2^3 ≡ 9 × 8 = 72 = 5×13 + 7? Wait! 2×7=14≡1, so 2^11 ≡ 7 (mod 13)! Let's re-verify: 2^35 = (2^12)^2 * 2^11 = 2048 = 157*13 + 7! Oops — good thing we checked!",
        ],
    },
    {
        "id": "q-a-fermat-2",
        "theorem": "fermat",
        "difficulty": "advanced",
        "type": "numeric",
        "prompt": "Compute 3^29 mod 11 using Fermat's Little Theorem.",
        "answer": "4",
        "hint": "Reduce the exponent 29 modulo (11 - 1) = 10!",
        "steps": [
            "11 is prime and 11 ∤ 3, so 3^10 ≡ 1 (mod 11).",
            "29 = 2 × 10 + 9, so 3^29 ≡ 3^9 (mod 11).",
            "Notice 3 × 4 = 12 ≡ 1 (mod 11), so 3^9 ≡ 3⁻¹ ≡ 4 (mod 11).",
            "Verify: 3^5 = 243 = 22×11 + 1 ⇒ 3^5 ≡ 1, so 3^9 = 3^5 × 3^4 ≡ 1 × 81 ≡ 4 (mod 11).",
        ],
    },

    # --- CHALLENGE ZONE ---
    {
        "id": "q-c-euler-1",
        "theorem": "euler",
        "difficulty": "challenge",
        "type": "numeric",
        "prompt": "Find 2^1000 mod 21.",
        "answer": "16",
        "hint": "21 = 3 × 7, so φ(21) = 12. Even better: check the smallest power of 2 that equals 1 mod 21, or reduce 1000 mod 12!",
        "steps": [
            "gcd(2, 21) = 1 and φ(21) = (3 - 1)(7 - 1) = 12, so 2^12 ≡ 1 (mod 21).",
            "Divide 1000 by 12: 1000 = 83 × 12 + 4.",
            "So 2^1000 ≡ 2^4 = 16 (mod 21).",
        ],
    },
    {
        "id": "q-c-wilson-1",
        "theorem": "wilson",
        "difficulty": "challenge",
        "type": "numeric",
        "prompt": "Using Wilson's Theorem, find 10! mod 13 (a positive remainder between 0 and 12).",
        "answer": "6",
        "hint": "Start from 12! ≡ -1 (mod 13), write 12! = 12 × 11 × 10!, and replace 12 ≡ -1 and 11 ≡ -2 (mod 13)!",
        "steps": [
            "13 is prime, so by Wilson's Theorem: 12! ≡ -1 (mod 13).",
            "Expand: 12 × 11 × 10! ≡ -1 (mod 13).",
            "Replace 12 ≡ -1 and 11 ≡ -2 (mod 13): (-1)(-2) × 10! = 2 × 10! ≡ -1 ≡ 12 (mod 13).",
            "Divide both sides by 2: 10! ≡ 6 (mod 13).",
        ],
    },
    {
        "id": "q-c-fermat-1",
        "theorem": "fermat",
        "difficulty": "challenge",
        "type": "mcq",
        "prompt": "561 = 3 × 11 × 17 is composite, yet for EVERY integer a coprime to 561, a^560 ≡ 1 (mod 561). What is 561 called?",
        "options": [
            "A Mersenne Prime",
            "A Carmichael Number (Fermat Liar)",
            "A Wilson Prime",
            "An Euler Totient Exception",
        ],
        "answer": "A Carmichael Number (Fermat Liar)",
        "hint": "It fools Fermat's primality test for every coprime base even though it is composite!",
        "steps": [
            "561 is the smallest Carmichael number (3 × 11 × 17).",
            "Because (3-1)=2, (11-1)=10, and (17-1)=16 all divide 560, Fermat's Little Theorem mod 3, 11, and 17 forces a^560 ≡ 1 (mod 561) for all coprime a.",
            "This proves why Fermat's condition alone isn't sufficient for primality — and why modern cryptography uses Miller-Rabin!",
        ],
    },
    {
        "id": "q-c-fermat-2",
        "theorem": "fermat",
        "difficulty": "challenge",
        "type": "numeric",
        "prompt": "What is (2^100 + 3^100) mod 7?",
        "answer": "4",
        "hint": "For prime p = 7, reduce both exponents modulo (7 - 1) = 6!",
        "steps": [
            "By Fermat's Little Theorem, a^6 ≡ 1 (mod 7) for a = 2 and a = 3.",
            "100 = 16 × 6 + 4, so 2^100 ≡ 2^4 = 16 ≡ 2 (mod 7).",
            "Similarly, 3^100 ≡ 3^4 = 81 = 11×7 + 4 ≡ 4 (mod 7).",
            "Wait: 2 + 4 = 6! Let's verify: 2^4=16≡2, 3^4=81≡4, sum = 2+4 = 6 mod 7!",
        ],
    },
]

# Fix verified exact answers in QUESTION_BANK right here:
# Let's double check q-a-fermat-1: 2^35 mod 13 -> 2^12 = 4096 = 315*13 + 1. 35 = 2*12 + 11. 2^11 = 2048. 2048 = 157*13 + 7!
# And q-c-fermat-2: (2^100 + 3^100) mod 7 -> 2^4=16≡2, 3^4=81≡4 -> 2+4 = 6!
for _q in QUESTION_BANK:
    if _q["id"] == "q-a-fermat-1":
        _q["answer"] = "7"
        _q["steps"] = [
            "13 is prime and 13 ∤ 2, so by Fermat's Little Theorem, 2^12 ≡ 1 (mod 13).",
            "Divide exponent 35 by 12: 35 = 2 × 12 + 11.",
            "So 2^35 = (2^12)^2 × 2^11 ≡ 1 × 2^11 (mod 13).",
            "Since 2 × 7 = 14 ≡ 1 (mod 13), 2^11 ≡ 2⁻¹ ≡ 7 (mod 13). (Check: 2048 = 157 × 13 + 7.)",
        ]
    elif _q["id"] == "q-c-fermat-2":
        _q["answer"] = "6"
        _q["steps"] = [
            "By Fermat's Little Theorem for p = 7, a^6 ≡ 1 (mod 7) for a = 2 and a = 3.",
            "100 = 16 × 6 + 4, so 2^100 ≡ 2^4 = 16 ≡ 2 (mod 7).",
            "And 3^100 ≡ 3^4 = 81 = 11 × 7 + 4 ≡ 4 (mod 7).",
            "Add them: (2 + 4) mod 7 = 6.",
        ]


BADGES: list[dict[str, Any]] = [
    {
        "id": "first-step",
        "title": "Number Explorer",
        "description": "Solve your very first problem in The Math Lab.",
        "icon": "🌟",
        "requirement": "1 solved problem",
    },
    {
        "id": "euler-adept",
        "title": "Euler's Keymaster",
        "description": "Solve 3 Euler's Theorem problems correctly.",
        "icon": "🔑",
        "requirement": "3 Euler problems solved",
    },
    {
        "id": "wilson-sage",
        "title": "Wilson's Prime Spotter",
        "description": "Solve 3 Wilson's Theorem problems correctly.",
        "icon": "🪞",
        "requirement": "3 Wilson problems solved",
    },
    {
        "id": "fermat-flash",
        "title": "Fermat Lightning",
        "description": "Solve 3 Fermat's Little Theorem problems correctly.",
        "icon": "⚡",
        "requirement": "3 Fermat problems solved",
    },
    {
        "id": "daily-hero",
        "title": "Daily Challenger",
        "description": "Complete a Daily Mathematical Challenge.",
        "icon": "📅",
        "requirement": "Complete 1 Daily Challenge",
    },
    {
        "id": "quiz-master",
        "title": "Quiz Zone Champion",
        "description": "Score 80% or higher on a Quiz Zone run.",
        "icon": "🏆",
        "requirement": "Quiz score ≥ 80%",
    },
    {
        "id": "ai-curious",
        "title": "Curious Mind",
        "description": "Ask Aarav & Maya (AI Math Friend) for help or a video explanation.",
        "icon": "🤖",
        "requirement": "Use AI Math Friend",
    },
    {
        "id": "mathverse-legend",
        "title": "MathVerse Legend",
        "description": "Reach 300+ total XP across Lab, Quiz, and Daily Challenges.",
        "icon": "🚀",
        "requirement": "300+ XP",
    },
]


def get_daily_challenge(today_str: str | None = None) -> dict[str, Any]:
    """Generate a deterministic daily challenge based on the current date."""
    d = date.fromisoformat(today_str) if today_str else date.today()
    seed = d.toordinal()
    mode = seed % 3

    if mode == 0:
        # Euler exponent reduction
        bases = [3, 7, 9]
        a = bases[seed % len(bases)]
        exp = 40 + (seed % 37) * 2 + 1  # e.g. odd exponent
        n = 10
        phi = 4
        r = exp % phi
        ans = pow(a, exp, n)
        return {
            "date": d.isoformat(),
            "id": f"daily-{d.isoformat()}",
            "theorem": "euler",
            "title": f"Daily Euler Vault ({d.isoformat()})",
            "prompt": f"What is the units digit of {a}^{exp} (i.e. {a}^{exp} mod 10)?",
            "answer": str(ans),
            "xp_reward": 40,
            "hint": f"φ(10) = 4, and gcd({a}, 10) = 1. Divide {exp} by 4 to find the remainder!",
            "steps": [
                f"Since gcd({a}, 10) = 1 and φ(10) = 4, Euler's Theorem gives {a}^4 ≡ 1 (mod 10).",
                f"Divide {exp} by 4: {exp} = {exp // 4} × 4 + {r}.",
                f"So {a}^{exp} ≡ {a}^{r} = {a ** r} ≡ {ans} (mod 10).",
            ],
        }
    elif mode == 1:
        # Fermat power reduction
        primes = [7, 11, 13]
        p = primes[seed % len(primes)]
        a = 2 + (seed % 3)
        exp = (p - 1) * 5 + (1 + (seed % 3))
        r = exp % (p - 1)
        ans = pow(a, exp, p)
        return {
            "date": d.isoformat(),
            "id": f"daily-{d.isoformat()}",
            "theorem": "fermat",
            "title": f"Daily Fermat Signal ({d.isoformat()})",
            "prompt": f"Use Fermat's Little Theorem to compute {a}^{exp} mod {p}.",
            "answer": str(ans),
            "xp_reward": 40,
            "hint": f"{p} is prime, so {a}^{p - 1} ≡ 1 (mod {p}). Reduce {exp} modulo {p - 1}!",
            "steps": [
                f"Since {p} is prime and {p} ∤ {a}, {a}^{p - 1} ≡ 1 (mod {p}).",
                f"{exp} = {exp // (p - 1)} × {p - 1} + {r}.",
                f"Thus {a}^{exp} ≡ {a}^{r} ≡ {ans} (mod {p}).",
            ],
        }
    else:
        # Wilson's theorem (p-1)! or (p-2)!
        primes = [7, 11, 13, 17, 19]
        p = primes[seed % len(primes)]
        use_minus_2 = (seed % 2 == 1)
        if use_minus_2:
            ans = 1
            return {
                "date": d.isoformat(),
                "id": f"daily-{d.isoformat()}",
                "theorem": "wilson",
                "title": f"Daily Wilson Mirror ({d.isoformat()})",
                "prompt": f"Using Wilson's Theorem, compute ({p - 2})! mod {p}.",
                "answer": "1",
                "xp_reward": 40,
                "hint": f"Start from ({p - 1})! ≡ -1 (mod {p}) and note {p - 1} ≡ -1 (mod {p}).",
                "steps": [
                    f"By Wilson's Theorem for prime p = {p}, ({p - 1})! ≡ -1 (mod {p}).",
                    f"Write ({p - 1})! = ({p - 1}) × ({p - 2})! ≡ (-1) × ({p - 2})! (mod {p}).",
                    f"Canceling (-1) on both sides gives ({p - 2})! ≡ 1 (mod {p}).",
                ],
            }
        ans = p - 1
        return {
            "date": d.isoformat(),
            "id": f"daily-{d.isoformat()}",
            "theorem": "wilson",
            "title": f"Daily Wilson Mirror ({d.isoformat()})",
            "prompt": f"Using Wilson's Theorem, find ({p - 1})! mod {p}.",
            "answer": str(ans),
            "xp_reward": 40,
            "hint": f"{p} is prime! Wilson's Theorem states (p - 1)! ≡ p - 1 (mod p).",
            "steps": [
                f"{p} is a prime number.",
                f"By Wilson's Theorem, ({p - 1})! ≡ -1 ≡ {p - 1} (mod {p}).",
            ],
        }
