"""Experiment 2 -- "Cracking" SHA-256 by guessing.

We never reverse the hash. We just try every possible input until
one produces the same fingerprint. Short secret = found in seconds.
Long secret = not in this universe.

Usage:  python 02_hash_crack.py [secret]     (lowercase letters, default "moon")
"""

import hashlib
import itertools
import string
import sys
import time

from labui import title, step, show, say, good, beat, human_time

title("EXPERIMENT 2 · BRUTE-FORCING A HASH", "Guessing, not decrypting")

secret = sys.argv[1] if len(sys.argv) > 1 else "moon"
target = hashlib.sha256(secret.encode()).hexdigest()

step("The attacker only sees this leaked hash")
show("Target SHA-256", target, "red")

step("Try every lowercase word: a, b, ... z, aa, ab, ...")
alphabet = string.ascii_lowercase
attempts = 0
start = time.perf_counter()
found = None

for length in range(1, 7):
    for letters in itertools.product(alphabet, repeat=length):
        guess = "".join(letters)
        attempts += 1
        if hashlib.sha256(guess.encode()).hexdigest() == target:
            found = guess
            break
    if found:
        break

elapsed = time.perf_counter() - start
rate = attempts / elapsed

beat()
good(f"Found it: {found!r}")
show("Guesses", f"{attempts:,}")
show("Time", f"{elapsed:.2f} s")
show("Speed (this laptop)", f"{rate:,.0f} hashes / second")

step("Now scale it up")
cases = [
    ("8 letters (a-z)", 26 ** 8),
    ("8 chars (any symbol)", 94 ** 8),
    ("12 chars (any symbol)", 94 ** 12),
    ("Random 256-bit key", 2 ** 256),
]
for label, space in cases:
    show(label, human_time(space / rate))

step("What this tells us")
say("SHA-256 wasn't broken -- the SECRET was just too short.")
say("A quantum computer (Grover's algorithm) only square-roots this search:")
say("2^256 guesses becomes ~2^128. Still hopeless. Hashes are not the weak link.")
say("(Storing passwords? Use a deliberately SLOW hash like Argon2id, not plain SHA-256.)")
