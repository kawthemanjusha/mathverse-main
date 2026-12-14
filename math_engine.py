"""
MATHVERSE - Exact Number Theory & Mathematical Computation Engine
Provides verified calculations and step-by-step traces for:
- Euler's Theorem & Euler's Totient Function phi(n)
- Wilson's Theorem & Modular Inverse Pairing
- Fermat's Little Theorem, Modular Inverses, & Primality Testing
- Toy RSA Digital Lock & Modular Arithmetic Demonstrations
"""

from __future__ import annotations
import math
from typing import Any


def is_prime(n: int) -> bool:
    """Deterministic primality check."""
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def prime_factorization(n: int) -> list[tuple[int, int]]:
    """Return prime factors as [(prime, exponent), ...] for n >= 1."""
    if n <= 1:
        return []
    factors: list[tuple[int, int]] = []
    temp = n
    d = 2
    while d * d <= temp:
        if temp % d == 0:
            count = 0
            while temp % d == 0:
                temp //= d
                count += 1
            factors.append((d, count))
        d += 1 if d == 2 else 2
    if temp > 1:
        factors.append((temp, 1))
    return factors


def euler_totient(n: int) -> dict[str, Any]:
    """Compute phi(n) with factorization steps and coprime list (capped for large n)."""
    if n < 1:
        raise ValueError("n must be a positive integer (>= 1).")
    if n == 1:
        return {
            "n": 1,
            "phi": 1,
            "factors": [],
            "formula_steps": ["By definition, φ(1) = 1 because gcd(1, 1) = 1."],
            "coprimes": [1],
            "coprimes_truncated": False,
        }

    factors = prime_factorization(n)
    phi = n
    step_parts = []
    for p, _exp in factors:
        phi = phi // p * (p - 1)
        step_parts.append(f"(1 - 1/{p})")

    factor_str = " × ".join(f"{p}^{e}" if e > 1 else f"{p}" for p, e in factors)
    steps = [
        f"Prime factorization of {n}: {n} = {factor_str}.",
        f"Apply Euler's product formula: φ({n}) = {n} × " + " × ".join(step_parts) + f" = {phi}.",
    ]
    if len(factors) == 1 and factors[0][1] == 1:
        steps.append(f"Since {n} is prime, every integer 1 to {n - 1} is coprime to {n}, so φ({n}) = {n} - 1 = {phi}.")

    limit = 60
    coprimes = [k for k in range(1, min(n, limit) + 1) if math.gcd(k, n) == 1]
    return {
        "n": n,
        "phi": phi,
        "factors": [{"prime": p, "exponent": e} for p, e in factors],
        "formula_steps": steps,
        "coprimes": coprimes,
        "coprimes_truncated": n > limit,
    }


def mod_pow_trace(base: int, exp: int, mod: int) -> dict[str, Any]:
    """Compute (base^exp) mod mod with binary exponentiation trace."""
    if mod < 1:
        raise ValueError("Modulus must be >= 1.")
    if exp < 0:
        raise ValueError("Exponent must be >= 0.")
    if mod == 1:
        return {"base": base, "exp": exp, "mod": 1, "result": 0, "steps": ["Any integer mod 1 is 0."]}

    b_reduced = base % mod
    binary = bin(exp)[2:]
    steps = [f"Reduce base modulo {mod}: {base} ≡ {b_reduced} (mod {mod})."]
    if exp <= 12:
        # Show intuitive step-by-step multiplication for small exponents
        cur = 1
        seq = []
        for i in range(1, exp + 1):
            cur = (cur * b_reduced) % mod
            seq.append({"power": i, "value": cur})
        steps.append(f"Multiply step-by-step mod {mod}: " + ", ".join(f"{b_reduced}^{s['power']} ≡ {s['value']}" for s in seq) + ".")
        return {"base": base, "exp": exp, "mod": mod, "result": cur, "sequence": seq, "steps": steps}

    # Square-and-multiply trace for larger exponents
    result = 1
    power = b_reduced
    e = exp
    bit_idx = 0
    steps.append(f"Write exponent {exp} in binary: {binary}.")
    while e > 0:
        bit = e & 1
        if bit == 1:
            new_res = (result * power) % mod
            steps.append(f"Bit {bit_idx} is 1: multiply result ({result} × {power}) mod {mod} = {new_res}.")
            result = new_res
        e >>= 1
        if e > 0:
            next_pow = (power * power) % mod
            steps.append(f"Square current power: {power}² mod {mod} = {next_pow}.")
            power = next_pow
        bit_idx += 1

    return {"base": base, "exp": exp, "mod": mod, "result": result, "sequence": [], "steps": steps}


def analyze_euler_theorem(a: int, n: int, exp: int | None = None) -> dict[str, Any]:
    """Analyze Euler's theorem a^phi(n) ≡ 1 (mod n) and optional exponent reduction a^exp mod n."""
    if n < 2:
        raise ValueError("Modulus n must be >= 2.")
    g = math.gcd(abs(a), n)
    tot = euler_totient(n)
    phi = tot["phi"]
    coprime = (g == 1)

    power_val = pow(a, phi, n)
    steps = list(tot["formula_steps"])
    steps.append(f"Check coprimality: gcd({a}, {n}) = {g}.")

    if coprime:
        steps.append(f"Since gcd({a}, {n}) = 1, Euler's Theorem applies: {a}^{phi} ≡ 1 (mod {n}).")
        steps.append(f"Direct verification: {a}^{phi} mod {n} = {power_val}.")
    else:
        steps.append(
            f"Since gcd({a}, {n}) = {g} ≠ 1, {a} and {n} share a common factor, so Euler's Theorem does NOT guarantee 1 (mod {n})."
        )
        steps.append(f"Indeed, {a}^{phi} mod {n} = {power_val} ≠ 1.")

    exp_reduction = None
    if exp is not None and exp >= 0:
        actual = pow(a, exp, n)
        if coprime:
            q, r = divmod(exp, phi)
            reduced_val = pow(a, r, n)
            steps.append(
                f"To compute {a}^{exp} mod {n}: divide exponent {exp} by φ({n})={phi}: {exp} = {q}×{phi} + {r}."
            )
            steps.append(
                f"Thus {a}^{exp} = ({a}^{phi})^{q} × {a}^{r} ≡ 1^{q} × {a}^{r} ≡ {reduced_val} (mod {n})."
            )
            exp_reduction = {
                "exp": exp,
                "quotient": q,
                "remainder": r,
                "result": actual,
            }
        else:
            steps.append(f"Without coprimality, compute {a}^{exp} mod {n} directly = {actual}.")
            exp_reduction = {"exp": exp, "quotient": None, "remainder": None, "result": actual}

    return {
        "a": a,
        "n": n,
        "gcd": g,
        "coprime": coprime,
        "phi": phi,
        "a_phi_mod_n": power_val,
        "totient_info": tot,
        "exp_reduction": exp_reduction,
        "steps": steps,
    }


def analyze_wilson_theorem(n: int) -> dict[str, Any]:
    """Analyze Wilson's theorem (n-1)! ≡ -1 (mod n) for 2 <= n <= 25 (keeps visualization responsive)."""
    if n < 2 or n > 25:
        raise ValueError("Please choose n between 2 and 25 for Wilson's Theorem exploration.")

    prime = is_prime(n)
    fact_mod = 1
    for k in range(2, n):
        fact_mod = (fact_mod * k) % n

    # Compute exact factorial only if small enough to display cleanly
    exact_fact = math.factorial(n - 1) if n <= 13 else None

    # Find modular inverse pairs in {2, ..., n-2} when prime
    pairs = []
    used = set()
    if prime:
        for x in range(2, n - 1):
            if x in used:
                continue
            inv = pow(x, -1, n)
            used.add(x)
            used.add(inv)
            pairs.append({"a": x, "b": inv, "product_mod": (x * inv) % n})

    steps = [f"Testing n = {n} with Wilson's Theorem: check ({n}-1)! mod {n} = {n - 1}! mod {n}."]
    if exact_fact is not None:
        steps.append(f"Compute {n - 1}! = {exact_fact}.")
    steps.append(f"Reduce modulo {n}: {n - 1}! ≡ {fact_mod} (mod {n}).")

    if prime:
        steps.append(f"Notice {fact_mod} ≡ -1 (mod {n}) because {n - 1} ≡ -1 (mod {n})!")
        if pairs:
            pair_text = ", ".join(f"{p['a']}×{p['b']}≡1" for p in pairs)
            steps.append(f"Every middle number pairs with its inverse mod {n}: {pair_text}.")
        steps.append(f"Conclusion: {n} IS PRIME.")
    else:
        if n == 4:
            steps.append("Special composite case n = 4: 3! = 6 ≡ 2 ≢ 3 (mod 4), so 4 is COMPOSITE.")
        else:
            steps.append(
                f"Because {n} is composite (> 4), its factors appear inside 1×2×...×{n - 1}, forcing {n - 1}! ≡ 0 (mod {n}) ≠ {n - 1}."
            )
            steps.append(f"Conclusion: {n} is COMPOSITE.")

    return {
        "n": n,
        "is_prime": prime,
        "factorial_minus_one": n - 1,
        "exact_factorial": str(exact_fact) if exact_fact is not None else None,
        "remainder_mod_n": fact_mod,
        "expected_for_prime": n - 1,
        "inverse_pairs": pairs,
        "steps": steps,
    }


def analyze_fermat_theorem(a: int, p: int) -> dict[str, Any]:
    """Analyze Fermat's Little Theorem a^(p-1) ≡ 1 (mod p) & modular inverse."""
    if p < 2:
        raise ValueError("Modulus p must be >= 2.")
    prime = is_prime(p)
    g = math.gcd(abs(a), p)
    a_mod = a % p
    pow_p_minus_1 = pow(a, p - 1, p)
    pow_p = pow(a, p, p)

    # Power cycle up to min(p, 24)
    cycle_limit = min(p, 24)
    cycle = [{"exp": k, "value": pow(a, k, p)} for k in range(1, cycle_limit + 1)]

    mod_inverse = pow(a, p - 2, p) if (prime and g == 1) else None
    is_carmichael = (not prime) and p in {561, 1105, 1729, 2465, 2821, 6601, 8911}

    steps = [f"Test base a = {a} (a mod {p} = {a_mod}) and modulus p = {p}."]
    if prime:
        steps.append(f"{p} is PRIME.")
        if g == 1:
            steps.append(f"Since {p} does not divide {a}, Fermat's Little Theorem guarantees {a}^{p - 1} ≡ 1 (mod {p}).")
            steps.append(f"Verification: {a}^{p - 1} mod {p} = {pow_p_minus_1}.")
            steps.append(f"Also, the general form gives {a}^{p} ≡ {a_mod} (mod {p}).")
            steps.append(f"Modular inverse shortcut: a⁻¹ ≡ {a}^{p - 2} ≡ {mod_inverse} (mod {p}) because ({a_mod} × {mod_inverse}) mod {p} = {(a_mod * mod_inverse) % p}.")
        else:
            steps.append(f"Since {p} divides {a} ({a} ≡ 0 mod {p}), {a}^{p - 1} ≡ 0 (mod {p}), while the general form {a}^{p} ≡ {a} ≡ 0 (mod {p}) still holds!")
    else:
        steps.append(f"{p} is COMPOSITE (not prime).")
        if pow_p_minus_1 != 1:
            steps.append(f"Fermat Witness found! {a}^{p - 1} ≡ {pow_p_minus_1} ≠ 1 (mod {p}), proving {p} is composite!")
        else:
            if is_carmichael:
                steps.append(
                    f"Whoa! {p} is a Carmichael number (a Fermat liar)! Even though {p} is composite, {a}^{p - 1} ≡ 1 (mod {p}) whenever gcd({a},{p})=1. This is why cryptography uses Miller-Rabin instead of basic Fermat!"
                )
            else:
                steps.append(
                    f"Interesting! {a}^{p - 1} ≡ 1 (mod {p}) even though {p} is composite — here {a} is a 'Fermat liar' for {p}. Trying another base reveals {p} is composite."
                )

    return {
        "a": a,
        "p": p,
        "is_prime": prime,
        "gcd": g,
        "a_mod_p": a_mod,
        "a_p_minus_1_mod_p": pow_p_minus_1,
        "a_p_mod_p": pow_p,
        "mod_inverse": mod_inverse,
        "is_carmichael": is_carmichael,
        "cycle": cycle,
        "cycle_truncated": p > cycle_limit,
        "steps": steps,
    }


def rsa_toy_demo(p: int, q: int, message: int, e: int | None = None) -> dict[str, Any]:
    """Educational RSA demonstration explicitly highlighting Euler's Theorem."""
    if not (is_prime(p) and is_prime(q)):
        raise ValueError("Both p and q must be prime numbers.")
    if p == q:
        raise ValueError("p and q must be two distinct primes.")
    n = p * q
    if n <= 3:
        raise ValueError("Choose larger primes so n = p × q > 3.")
    phi = (p - 1) * (q - 1)

    if e is None:
        # Pick smallest valid e >= 3 coprime to phi
        candidate = 3
        while candidate < phi and math.gcd(candidate, phi) != 1:
            candidate += 2
        e = candidate
    else:
        if not (1 < e < phi) or math.gcd(e, phi) != 1:
            raise ValueError(f"Public exponent e must satisfy 1 < e < φ(n)={phi} and gcd(e, φ(n)) = 1.")

    d = pow(e, -1, phi)
    m_norm = message % n
    ciphertext = pow(m_norm, e, n)
    decrypted = pow(ciphertext, d, n)
    ed_minus_1 = e * d - 1
    k = ed_minus_1 // phi

    return {
        "p": p,
        "q": q,
        "n": n,
        "phi": phi,
        "e": e,
        "d": d,
        "message": m_norm,
        "ciphertext": ciphertext,
        "decrypted": decrypted,
        "k": k,
        "euler_proof": f"e × d = {e} × {d} = 1 + {k} × {phi}. So (m^e)^d = m^(1 + {k}·φ({n})) = m × (m^φ({n}))^{k} ≡ m × 1^{k} ≡ {decrypted} (mod {n}).",
        "coprime_to_n": math.gcd(m_norm, n) == 1,
    }
