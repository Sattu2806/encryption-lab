"""Experiment 8 -- Real post-quantum crypto: ML-KEM (FIPS 203).

Alice and Bob agree on a shared secret over an open channel using
ML-KEM-512 from Open Quantum Safe (liboqs). Then that secret becomes
an AES-256 key that encrypts an actual message.

Runs on a normal laptop -- post-quantum crypto doesn't need a quantum computer.
"""

import contextlib
import io
import os

os.environ.setdefault("OQS_INSTALL_PATH", "/opt/homebrew")   # brew install liboqs
with contextlib.redirect_stdout(io.StringIO()):
    import oqs

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from labui import title, step, show, say, good, beat

algorithm = "ML-KEM-512"

title("EXPERIMENT 8 · POST-QUANTUM KEY EXCHANGE", f"{algorithm} via liboqs {oqs.oqs_version()}")

with oqs.KeyEncapsulation(algorithm) as alice:

    # 1. Alice makes a key pair and publishes the public key
    step("1 · Alice generates a key pair")
    alice_public_key = alice.generate_keypair()
    show("Public key size", f"{len(alice_public_key)} bytes  (RSA-2048: 256 bytes)")
    show("Public key", alice_public_key[:24].hex() + " …", "green")

    with oqs.KeyEncapsulation(algorithm) as bob:

        # 2. Bob uses it to lock up a fresh random secret
        step("2 · Bob encapsulates a secret with Alice's public key")
        ciphertext, bob_secret = bob.encap_secret(alice_public_key)
        show("Ciphertext sent back", f"{len(ciphertext)} bytes", "magenta")
        show("Bob's secret", bob_secret.hex(), "cyan")

        # 3. Alice unlocks it with her private key
        step("3 · Alice decapsulates it with her private key")
        alice_secret = alice.decap_secret(ciphertext)
        show("Alice's secret", alice_secret.hex(), "cyan")

        beat()
        good(f"Do they match? {alice_secret == bob_secret}")
        say("The secret itself never crossed the wire.")

# 4. Use the shared secret as an AES-256 key
step("4 · Use the shared secret to encrypt a real message (AES-256-GCM)")
message = b"The internet isn't broken. But the locks protecting it are changing."

nonce = os.urandom(12)
sealed = AESGCM(bob_secret).encrypt(nonce, message, None)
show("Bob sends", sealed[:28].hex() + " …", "magenta")

opened = AESGCM(alice_secret).decrypt(nonce, sealed, None)
beat()
good(f"Alice reads: {opened.decode()}")

step("Why this setup?")
say("ML-KEM only agrees on a key. AES does the bulk encryption.")
say("AES-256 stays safe against quantum computers -- Grover only halves its strength.")
say("Chrome, Cloudflare and Signal already mix ML-KEM into today's connections.")
