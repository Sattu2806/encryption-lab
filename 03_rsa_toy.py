"""Experiment 3 -- Build RSA from scratch with tiny numbers.

Multiplying two primes is easy. Everything RSA keeps secret
depends on nobody being able to un-multiply them.
"""

from labui import title, step, show, say, beat

title("EXPERIMENT 3 · RSA FROM SCRATCH", "Two primes, one lock")

# --- Key generation -------------------------------------------------
p = 61                     # secret prime #1
q = 53                     # secret prime #2

n = p * q                  # public modulus     -> 3233
phi = (p - 1) * (q - 1)    # needs p and q!     -> 3120

e = 17                     # public exponent
d = pow(e, -1, phi)        # private exponent   -> 2753

step("Pick two secret primes and multiply them")
show("p", p)
show("q", q)
show("n = p × q", n, "bold green")

step("Build the keys")
show("φ(n) = (p-1)(q-1)", f"{phi}   ← only computable if you know p and q")
show("Public key  (n, e)", (n, e), "bold green")
show("Private key (d)", d, "bold red")

# --- Encrypt & decrypt ----------------------------------------------
message = 65                         # the letter 'A' in ASCII

ciphertext = pow(message, e, n)      # c = m^e mod n
decrypted = pow(ciphertext, d, n)    # m = c^d mod n

step("Encrypt with the PUBLIC key")
show("Message", f"{message}  ('{chr(message)}')")
show("c = m^e mod n", ciphertext, "bold magenta")
beat()

step("Decrypt with the PRIVATE key")
show("m = c^d mod n", f"{decrypted}  ('{chr(decrypted)}')", "bold green")

# --- A whole word ---------------------------------------------------
word = "HELLO"
encrypted = [pow(ord(ch), e, n) for ch in word]
recovered = "".join(chr(pow(c, d, n)) for c in encrypted)

step(f"Encrypt a whole word: {word!r}")
show("Ciphertext", encrypted, "magenta")
show("Decrypted", recovered, "bold green")

step("Here's the catch")
say(f"Everyone can see n = {n}. If anyone can split it back into {p} × {q},")
say("they can rebuild φ(n), then d -- the private key. Let's try. (experiment 4)")
