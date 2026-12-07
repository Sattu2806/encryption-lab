"""Experiment 4 -- Crack the RSA key. (The main scene.)

The attacker knows ONLY what is public: n, e and an intercepted
ciphertext. Factor n, rebuild the private key, read the message.
"""

from math import isqrt

from labui import title, step, show, say, good, beat

title("EXPERIMENT 4 · CRACKING RSA", "We only know the public key")

# Everything the attacker can see:
n = 3233
e = 17
intercepted = [3000, 28, 2726, 2726, 1307]   # "HELLO" from experiment 3

step("What we intercepted")
show("Public key (n, e)", (n, e))
show("Ciphertext", intercepted, "magenta")

# --- 1. Factor the modulus -----------------------------------------
step("1 · Factor n by trial division")
for candidate in range(2, isqrt(n) + 1):
    if n % candidate == 0:
        p = candidate
        q = n // candidate
        break

beat()
good(f"Factored! {n} = {p} × {q}   (after {p - 1} tries)")

# --- 2. Rebuild the private key ------------------------------------
step("2 · Rebuild the private key")
phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)
show("φ(n)", phi)
show("Private key d", d, "bold red")

# --- 3. Read the message -------------------------------------------
step("3 · Decrypt the intercepted message")
plaintext = "".join(chr(pow(c, d, n)) for c in intercepted)
beat()
good(f"Secret message: {plaintext!r}")

step("That was embarrassingly easy. So why is RSA still safe?")
say(f"n here has {n.bit_length()} bits. Real RSA uses 2048 bits --")
say("a number over 600 digits long. Let's see how fast this falls apart. (experiment 5)")
