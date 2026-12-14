"""Starter file for the Session 1 proof-of-work exercise.
Run with:
    python starter.py
"""

import hashlib


def main():
    message = "hello blockchain"

    # SHA-256 works on bytes, so we must encode the string as UTF-8 first.
    digest = hashlib.sha256(message.encode("utf-8")).hexdigest()

    print(f"message: {message}")
    print(f"sha256:  {digest}")


if __name__ == "__main__":
    main()
