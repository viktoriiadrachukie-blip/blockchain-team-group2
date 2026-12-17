"""Generate a secp256k1 key pair, save it, and load it back.
Run:  python keygen.py
"""
import hashlib
from ecdsa import SECP256k1, SigningKey, VerifyingKey

PRIVATE_FILE = "private.key"   # ignored by .gitignore, never commit
PUBLIC_FILE = "public.txt"     # safe to commit


def generate():
    sk = SigningKey.generate(curve=SECP256k1, hashfunc=hashlib.sha256)
    with open(PRIVATE_FILE, "w") as f:
        f.write(sk.to_string().hex())
    vk = sk.get_verifying_key()
    with open(PUBLIC_FILE, "w") as f:
        f.write(vk.to_string("compressed").hex())
    return sk, vk


def load_private(path=PRIVATE_FILE):
    with open(path) as f:
        return SigningKey.from_string(bytes.fromhex(f.read().strip()),
                                      curve=SECP256k1, hashfunc=hashlib.sha256)


def load_public(path=PUBLIC_FILE):
    with open(path) as f:
        return VerifyingKey.from_string(bytes.fromhex(f.read().strip()),
                                        curve=SECP256k1, hashfunc=hashlib.sha256)


if __name__ == "__main__":
    sk, vk = generate()
    print("public key:", vk.to_string("compressed").hex())
    # Round-trip check: keys loaded from files match the generated ones
    assert load_private().to_string() == sk.to_string()
    assert load_public().to_string() == vk.to_string()
    # Private -> public is easy (demonstration for question 2)
    derived = load_private().get_verifying_key().to_string("compressed").hex()
    print("public key derived from private key:", derived)
