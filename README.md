# Encryption Lab

Eight short, hands-on Python experiments that answer one question: **did AI just break encryption?**

You hash things, brute-force a password, build RSA from scratch and crack it, see why the same attack is hopeless on real keys, simulate the trick behind Shor's quantum algorithm, play with the math inside post-quantum crypto, and finally run a real post-quantum key exchange.

Companion code for the YouTube video **"Did AI Just Break Encryption? I Tested It."**

## Setup

You need Python 3.10+ and, for experiment 8 only, the [Open Quantum Safe](https://openquantumsafe.org/) C library `liboqs`.

```bash
# macOS
brew install liboqs

# Python deps
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Experiment 8 looks for liboqs in `/opt/homebrew` by default. On Linux, or if it's installed elsewhere, point to it:

```bash
export OQS_INSTALL_PATH=/usr/local
```

## Run

```bash
python lab.py            # menu
python lab.py 4          # one experiment
python lab.py all        # all of them in order (~15 s)
python lab.py 4 --pause  # wait for Enter before each step
```

Each file also runs on its own, for example `python 04_rsa_crack.py`.

## The experiments

| # | File | What you'll see |
|---|------|-----------------|
| 1 | `01_sha256_demo.py` | Change one letter and about half of SHA-256's 256 bits flip. A hash is a fingerprint, not encryption. There's no key to decrypt it. |
| 2 | `02_hash_crack.py` | "Cracking" a hash means guessing: the hash of `moon` falls in a fraction of a second, while a random 256-bit key would take longer than the universe has existed many times over. Try your own word: `python 02_hash_crack.py pizza` |
| 3 | `03_rsa_toy.py` | RSA built from two tiny primes, 61 and 53. Encrypt `65` → `2790` → back to `65`, then a whole word. |
| 4 | `04_rsa_crack.py` | As the attacker, with only the public key: factor `3233` in 52 tries, rebuild the private key, read the secret message. |
| 5 | `05_rsa_scaling.py` | Crack bigger and bigger keys and time it, then extrapolate to RSA-2048 (about 10²⁹³ years with this method). |
| 6 | `06_shor_classical.py` | The idea behind Shor's algorithm: `7^x mod 15` repeats with period 4, which gives `15 = 3 × 5`. The same trick factors `3233`. A quantum computer does the period-finding step fast. |
| 7 | `07_lattice_lwe.py` | Learning With Errors, the idea inside ML-KEM. Without noise, plain algebra recovers the secret. Add ±1 of noise and the same algebra gives garbage, and the noisy equations work as a public key. |
| 8 | `08_mlkem_demo.py` | A real ML-KEM-512 key exchange via liboqs. Alice and Bob end up with the same secret (`Do they match? True`), which then encrypts a message with AES-256-GCM. |

## Files

- `lab.py`: menu and runner for the experiments
- `labui.py`: small helpers that give every experiment the same terminal look (uses `rich`)

## Note

These are teaching toys. Experiments 1–7 use tiny numbers on purpose so you can see what's happening. Never use them to protect anything real. For real cryptography, use vetted libraries like `cryptography` and liboqs.
