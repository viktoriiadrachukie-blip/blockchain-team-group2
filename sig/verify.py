"""Verify a signature. Needs no private key.
Run:  python verify.py <public_key_hex> "<message>" <signature_hex>
"""
import hashlib
import sys
from ecdsa import SECP256k1, BadSignatureError, VerifyingKey


def verify(pub_hex, message, sig_hex):
    try:
        vk = VerifyingKey.from_string(bytes.fromhex(pub_hex),
                                      curve=SECP256k1, hashfunc=hashlib.sha256)
        return vk.verify(bytes.fromhex(sig_hex), message.encode())
    except (BadSignatureError, ValueError):
        return False


if __name__ == "__main__":
    pub, msg, sig = sys.argv[1], sys.argv[2], sys.argv[3]
    print("valid" if verify(pub, msg, sig) else "invalid")
