"""Experiment 6 -- The idea behind Shor's algorithm (simulated classically).

Shor's trick: factoring n is the same as finding the PERIOD of
    a^x mod n
Once you know the period r, two gcd()s hand you the factors.

We find the period the slow way, by counting. A quantum computer
finds it in one go using interference -- that is the whole threat.
"""

from math import gcd

from labui import title, step, show, say, good, console, beat


def find_period(a, n):
    """The step a quantum computer does exponentially faster."""
    value, r = a % n, 1
    while value != 1:
        value = (value * a) % n
        r += 1
    return r


def shor_factor(n, a):
    r = find_period(a, n)
    if r % 2:
        return r, None                     # odd period: pick another a
    half = pow(a, r // 2, n)
    if half == n - 1:
        return r, None                     # unlucky a: pick another
    return r, (gcd(half - 1, n), gcd(half + 1, n))


title("EXPERIMENT 6 · SHOR'S ALGORITHM", "Why quantum computers threaten RSA")

# --- The pattern ----------------------------------------------------
n, a = 15, 7
step(f"Watch {a}^x mod {n}")
row = [pow(a, x, n) for x in range(12)]
colours = {1: "bold green", 7: "cyan", 4: "magenta", 13: "yellow"}
console.print("  x:        " + "  ".join(f"{x:>3}" for x in range(12)))
console.print("  7^x mod 15" + "  ".join(
    f"[{colours[v]}]{v:>3}[/]" for v in row))
beat()
say("1, 7, 4, 13 … it repeats! The period is r = 4.")

step("Turn the period into factors")
r, factors = shor_factor(n, a)
half = pow(a, r // 2, n)
show("a^(r/2) mod n", f"{a}^{r // 2} mod {n} = {half}")
show("gcd(4 - 1, 15)", gcd(half - 1, n), "bold green")
show("gcd(4 + 1, 15)", gcd(half + 1, n), "bold green")
good(f"{n} = {factors[0]} × {factors[1]}")

# --- Back to our RSA key --------------------------------------------
n = 3233
step(f"Now our RSA key from experiment 4: n = {n}")
for a in range(2, 50):
    if gcd(a, n) != 1:
        continue
    r, factors = shor_factor(n, a)
    show(f"a = {a}", f"period r = {r}" + ("" if factors else "   (unlucky, next)"))
    if factors:
        break
beat()
good(f"{n} = {factors[0]} × {factors[1]}  -- the private key is gone again")

step("So what's the problem for real RSA?")
say("For a 2048-bit n, the period can be ~2^2048 steps long. Counting is hopeless.")
say("A quantum computer puts ALL x values in superposition at once, and the")
say("quantum Fourier transform makes the period pop out of the interference.")
say("Recent estimates for RSA-2048 range from tens of thousands to a million qubits,")
say("depending on the design. Nobody has built one -- but nobody wants to wait and see.")
