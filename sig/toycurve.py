"""A tiny curve, y^2 = x^3 + 7 (mod p): the same equation as secp256k1, but with a small p.
Run with:
    python toycurve.py 16      (or 20, or 24)
"""

import random
import sys

# bits: (p, G, n), where n is the number of possible private keys
TOY_CURVES = {
    16: (52999, (41245, 29646), 52639),
    20: (686911, (448043, 555347), 687961),
    24: (11976703, (2957668, 1944750), 11981329),
}


def add(P, Q, p):
    """Add two points. None is the point at infinity (the curve's zero)."""
    if P is None:
        return Q
    if Q is None:
        return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P == Q:
        slope = 3 * x1 * x1 * pow(2 * y1, -1, p) % p
    else:
        slope = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (slope * slope - x1 - x2) % p
    return (x3, (slope * (x1 - x3) - y1) % p)


def multiply(k, P, p):
    """k * P, using double-and-add: about log2(k) steps, not k."""
    result = None
    while k:
        if k & 1:
            result = add(result, P, p)
        P = add(P, P, p)
        k >>= 1
    return result


def find_private_key(p, G, public_key):
    """Brute force: try k = 1, 2, 3, ... keeping a running total k*G."""
    total, k = G, 1
    while total != public_key:
        total = add(total, G, p)
        k += 1
    return k


def main():
    bits = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    p, G, n = TOY_CURVES[bits]
    private_key = random.randrange(1, n)
    public_key = multiply(private_key, G, p)
    print(f"p: {p}  G: {G}  n: {n}")
    print(f"public key:  {public_key}")
    print(f"private key: {private_key}  (pretend you can't see this)")

    import time
    start = time.perf_counter()
    found = find_private_key(p, G, public_key)
    elapsed = time.perf_counter() - start
    print(f"found:       {found}  correct: {found == private_key}  time: {elapsed:.3f} s")


if __name__ == "__main__":
    main()
