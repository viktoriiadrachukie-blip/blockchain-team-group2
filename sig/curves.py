"""Signs the same message with three curves and prints the sizes.
Run with:
    python curves.py
"""

from ecdsa import NIST256p, SECP256k1, Ed25519, SigningKey

MESSAGE = b"ATU|group-00|hello"

for name, curve in [("secp256k1", SECP256k1), ("P-256", NIST256p), ("Ed25519", Ed25519)]:
    private_key = SigningKey.generate(curve=curve)
    public_key = private_key.get_verifying_key()
    signature = private_key.sign(MESSAGE)
    print(name)
    print(f"  private key: {len(private_key.to_string())} bytes")
    print(f"  public key:  {len(public_key.to_string('compressed'))} bytes")
    print(f"  signature:   {len(signature)} bytes")
    print(f"  verifies:    {public_key.verify(signature, MESSAGE)}")

# Verify a secp256k1 signature with a P-256 public key. What happens?
from ecdsa import BadSignatureError
k1 = SigningKey.generate(curve=SECP256k1)
p256 = SigningKey.generate(curve=NIST256p)
sig_k1 = k1.sign(MESSAGE)
try:
    print("cross-curve verify:", p256.get_verifying_key().verify(sig_k1, MESSAGE))
except BadSignatureError:
    print("cross-curve verify: BadSignatureError (invalid) - curves must match")
