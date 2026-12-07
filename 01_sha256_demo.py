"""Experiment 1 -- Is SHA-256 actually encryption?

One capital letter changes, and the whole fingerprint changes.
And there is no key that "decrypts" a hash back into the message.
"""

import hashlib

from labui import title, step, show, say, console, beat

title("EXPERIMENT 1 · SHA-256", "Is hashing the same as encryption?")

message1 = "Hello World"
message2 = "Hello world"

hash1 = hashlib.sha256(message1.encode()).hexdigest()
hash2 = hashlib.sha256(message2.encode()).hexdigest()

step("Hash two almost identical messages")
show("Message 1", repr(message1))
show("SHA-256", hash1, "green")
beat()
show("Message 2", repr(message2))
show("SHA-256", hash2, "magenta")

step("How many characters stayed the same?")
same = "".join(
    f"[bold white on dark_green]{a}[/]" if a == b else f"[dim]{a}[/]"
    for a, b in zip(hash1, hash2)
)
console.print(f"  {same}")
matches = sum(a == b for a, b in zip(hash1, hash2))
show("Matching hex characters", f"{matches} / 64   (pure chance ≈ 4)")

bits1 = int(hash1, 16)
bits2 = int(hash2, 16)
flipped = bin(bits1 ^ bits2).count("1")
show("Bits that flipped", f"{flipped} / 256   (≈ half -- the avalanche effect)")

step("Same input → same hash, every single time")
again = hashlib.sha256(message1.encode()).hexdigest()
show("Hash it again", again, "green")
show("Identical?", again == hash1)

step("So can we decrypt it?")
say("There is no key. A hash is a one-way fingerprint, not a locked box.")
say("The only way back is to GUESS inputs until one matches -- see experiment 2.")
