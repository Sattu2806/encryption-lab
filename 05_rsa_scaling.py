"""Experiment 5 -- Why the same attack fails on real RSA.

Generate bigger and bigger RSA moduli and time how long trial
division takes to crack each one. Then extrapolate to 2048 bits.
"""

import random
import time

from labui import title, step, show, say, console, beat, human_time


def is_prime(n, rounds=20):
    """Miller-Rabin primality test."""
    if n < 4:
        return n in (2, 3)
    if n % 2 == 0:
        return False
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for _ in range(rounds):
        x = pow(random.randrange(2, n - 1), d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def random_prime(bits):
    while True:
        candidate = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(candidate):
            return candidate


def trial_division(n):
    if n % 2 == 0:
        return 2, 1
    candidate, tries = 3, 1
    while n % candidate:
        candidate += 2
        tries += 1
    return candidate, tries


title("EXPERIMENT 5 · HOW FAST DOES IT GET HARD?", "Same attack, bigger keys")

random.seed(2026)   # same numbers every take

step("Crack bigger and bigger keys")
console.print(f"  [dim]{'key size':>10}  {'modulus n':>18}  {'tries':>12}  {'time':>9}[/]")

for bits in (16, 24, 32, 40, 44, 48):
    p = random_prime(bits // 2)
    q = random_prime(bits // 2)
    n = p * q

    start = time.perf_counter()
    factor, tries = trial_division(n)
    elapsed = time.perf_counter() - start

    console.print(
        f"  {bits:>7} bit  {n:>18,}  {tries:>12,}  [bold]{elapsed:>8.3f}s[/]"
    )
    beat(0.3)

rate = tries / elapsed
console.print()
show("Speed (this laptop)", f"{rate:,.0f} divisions / second")

step("Every 2 extra bits ≈ doubles the work. Extrapolate:")
for bits in (64, 128, 512, 1024, 2048):
    tries_needed = 2 ** (bits // 2 - 1)        # ~ sqrt(n) / 2 odd candidates
    show(f"RSA-{bits}", human_time(tries_needed / rate))
    beat(0.4)

step("To be fair -- trial division is the dumbest attack there is")
say("The best classical method (the number field sieve) is vastly smarter.")
say("The record is RSA-250 (829 bits), factored in 2020 using ~2,700 CPU-core-years.")
say("RSA-2048 is still out of reach for every classical computer on Earth.")
say("The thing that changes the game is a big quantum computer. (experiment 6)")
