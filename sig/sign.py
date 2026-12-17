"""Sign a message with your private key.
Run:  python sign.py "ATU|group-02|hello"
"""
import sys
from keygen import load_private

message = sys.argv[1] if len(sys.argv) > 1 else "hello blockchain"
sk = load_private()
signature = sk.sign_deterministic(message.encode())
print("message:   ", message)
print("public key:", sk.get_verifying_key().to_string("compressed").hex())
print("signature: ", signature.hex())
