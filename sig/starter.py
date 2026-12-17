"""Generates a key pair, signs a message and verifies it.
Run with:
    python starter.py
"""

import hashlib

from ecdsa import SECP256k1, BadSignatureError, SigningKey

private_key = SigningKey.generate(curve=SECP256k1, hashfunc=hashlib.sha256)
public_key = private_key.get_verifying_key()

message = b"hello blockchain"
signature = private_key.sign_deterministic(message)

print(f"private key: {private_key.to_string().hex()}  (keep this secret)")
print(f"public key:  {public_key.to_string('compressed').hex()}")
print(f"signature:   {signature.hex()}")

try:
    public_key.verify(signature, message)
    print("valid")
except BadSignatureError:
    print("invalid")
