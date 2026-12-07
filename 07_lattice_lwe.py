"""Experiment 7 -- The math behind post-quantum crypto: Learning With Errors.

ML-KEM (the new standard) hides a secret inside equations that
each carry a tiny bit of noise. Without the noise, school algebra
solves them instantly. With the noise, nobody knows how --
not classical computers, and (as far as we know) not quantum ones.
"""

import random

from labui import title, step, show, say, good, bad, console, beat

q = 97          # all arithmetic is "mod 97"   (ML-KEM uses 3329)
dim = 4         # secret has 4 numbers          (ML-KEM-512 uses 512)


def solve_mod(A, b):
    """Gaussian elimination mod q -- the 'school algebra' attack."""
    rows = [row[:] + [bi] for row, bi in zip(A, b)]
    for col in range(dim):
        pivot = next(r for r in range(col, dim) if rows[r][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        inv = pow(rows[col][col], -1, q)
        rows[col] = [x * inv % q for x in rows[col]]
        for r in range(dim):
            if r != col and rows[r][col]:
                factor = rows[r][col]
                rows[r] = [(x - factor * y) % q for x, y in zip(rows[r], rows[col])]
    return [rows[i][-1] for i in range(dim)]


def dot(u, v):
    return sum(x * y for x, y in zip(u, v)) % q


title("EXPERIMENT 7 · LEARNING WITH ERRORS", "The lock behind ML-KEM")

random.seed(7)
secret = [random.randrange(q) for _ in range(dim)]
A = [[random.randrange(q) for _ in range(dim)] for _ in range(8)]

# --- Without noise --------------------------------------------------
step("Hide a secret in equations -- WITHOUT noise")
b_clean = [dot(row, secret) for row in A]
for row, bi in list(zip(A, b_clean))[:4]:
    console.print(f"  [dim]{row[0]:>2}·s₁ + {row[1]:>2}·s₂ + {row[2]:>2}·s₃ + {row[3]:>2}·s₄ ≡[/] {bi:>2}  (mod {q})")

guess = solve_mod(A[:dim], b_clean[:dim])
beat()
show("Attacker solves it", guess)
show("Real secret", secret, "green")
good("Recovered the secret instantly. Plain algebra wins.")

# --- With noise -----------------------------------------------------
step("Same equations -- now add a tiny error (-1, 0 or +1) to each")
errors = [random.choice((-1, 0, 1)) for _ in A]
b_noisy = [(bi + ei) % q for bi, ei in zip(b_clean, errors)]
show("Clean answers", b_clean[:dim])
show("Noisy answers", b_noisy[:dim], "magenta")

guess = solve_mod(A[:dim], b_noisy[:dim])
beat()
show("Attacker solves it", guess, "red")
show("Real secret", secret, "green")
bad("Total garbage. A ±1 nudge destroyed the algebra.")

# --- Encrypting with it ---------------------------------------------
step("Use the noisy equations as a PUBLIC key to encrypt bits")
public_key = (A, b_noisy)


def encrypt_bit(bit, public_key):
    A, b = public_key
    chosen = [i for i in range(len(A)) if random.random() < 0.5] or [0]
    u = [sum(A[i][j] for i in chosen) % q for j in range(dim)]
    v = (sum(b[i] for i in chosen) + bit * (q // 2)) % q
    return u, v


def decrypt_bit(ciphertext, secret):
    u, v = ciphertext
    x = (v - dot(u, secret)) % q       # = noise + bit·48
    x = (x + q // 4) % q - q // 4      # show 96 as -1, 95 as -2 ...
    return int(x > q // 4), x


message = "Hi"
bits = [int(b) for ch in message for b in f"{ord(ch):08b}"]
ciphertexts = [encrypt_bit(bit, public_key) for bit in bits]
results = [decrypt_bit(c, secret) for c in ciphertexts]

show("Message bits", "".join(map(str, bits)))
show("Leftover after decrypt", " ".join(f"{x:>2}" for _, x in results[:8]) + " …", "yellow")
say(f"Near 0 means bit 0, near {q // 2} means bit 1 -- the noise just wiggles it.")
decoded = bytes(
    int("".join(str(bit) for bit, _ in results[i:i + 8]), 2)
    for i in range(0, len(results), 8)
).decode()
good(f"Decrypted: {decoded!r}")

step("Scale it up")
say(f"Here: {dim} unknowns mod {q} -- a laptop could brute-force {q}^{dim} ≈ {q ** dim:,} options.")
say("ML-KEM-512 uses the same idea with polynomials: a secret of 512 numbers mod 3329,")
say("hidden behind small noise. It's far more refined than this toy -- but the lock is the same:")
say("no known algorithm, classical or quantum, strips the noise off efficiently.")
