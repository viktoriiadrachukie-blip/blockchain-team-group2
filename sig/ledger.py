"""Session 2 Part 3: signed transactions, a ledger of balances, nonces, and a small UTXO sketch.
Run:  python ledger.py
"""
import hashlib
import json
from ecdsa import SECP256k1, BadSignatureError, SigningKey, VerifyingKey


def canonical(tx):
    return json.dumps(tx, sort_keys=True, separators=(",", ":")).encode()


def pub_hex(sk):
    return sk.get_verifying_key().to_string("compressed").hex()


def sign_transaction(tx, private_key):
    return {"tx": tx, "signature": private_key.sign_deterministic(canonical(tx)).hex()}


def verify_transaction(signed_tx, encode=canonical):
    try:
        vk = VerifyingKey.from_string(bytes.fromhex(signed_tx["tx"]["from"]),
                                      curve=SECP256k1, hashfunc=hashlib.sha256)
        return vk.verify(bytes.fromhex(signed_tx["signature"]), encode(signed_tx["tx"]))
    except (BadSignatureError, ValueError, KeyError):
        return False


class Ledger:
    def __init__(self, genesis, use_nonce=True):
        self.balances = dict(genesis)
        self.nonces = {}
        self.use_nonce = use_nonce

    def balance(self, key):
        return self.balances.get(key, 0)

    def apply(self, signed_tx):
        tx = signed_tx["tx"]
        if not verify_transaction(signed_tx):
            return False, "bad signature"
        amount = tx.get("amount")
        if not isinstance(amount, int) or amount <= 0:
            return False, "amount must be a positive integer"
        if self.balance(tx["from"]) < amount:
            return False, "insufficient balance"
        if self.use_nonce:
            expected = self.nonces.get(tx["from"], 0)
            if tx.get("nonce") != expected:
                return False, f"bad nonce (expected {expected})"
            self.nonces[tx["from"]] = expected + 1
        self.balances[tx["from"]] = self.balance(tx["from"]) - amount
        self.balances[tx["to"]] = self.balance(tx["to"]) + amount
        return True, "accepted"


def main():
    # Part A: course test vector
    print("== Part A ==")
    tx = {"from": "0270c23382aa04ac7d3bf7aced1a42cde1609026e64fa2a015229cc01e1f507fc4",
          "to": "02c5ee688f0251fdc5cfd9cb7a95da9639bec3c1485201fcd9a7450731de9f653b",
          "amount": 10}
    sig = "275f0c8e61ba50846833094a422226d38a54e5f8579b8438998941118c3bdcf2ebb037a28db0084d507b8c11746e12503c981a7735729b721968a659fe414d36"
    print("original:            ", verify_transaction({"tx": tx, "signature": sig}))
    print("amount 1000:         ", verify_transaction({"tx": {**tx, "amount": 1000}, "signature": sig}))
    print("non-canonical json:  ", verify_transaction({"tx": tx, "signature": sig},
                                                      encode=lambda t: json.dumps(t).encode()))

    k1 = SigningKey.generate(curve=SECP256k1, hashfunc=hashlib.sha256)
    k2 = SigningKey.generate(curve=SECP256k1, hashfunc=hashlib.sha256)
    a, b = pub_hex(k1), pub_hex(k2)

    # Part B: balances (no nonce yet)
    print("== Part B ==")
    led = Ledger({a: 100, b: 0}, use_nonce=False)
    for label, t, key in [("pay 30", {"from": a, "to": b, "amount": 30}, k1),
                          ("pay 500", {"from": a, "to": b, "amount": 500}, k1),
                          ("bad signature", {"from": a, "to": b, "amount": 5}, k2),
                          ("pay -50", {"from": a, "to": b, "amount": -50}, k1)]:
        print(f"{label:14}", led.apply(sign_transaction(t, key)), "| balances:", led.balance(a), led.balance(b))

    # Part C: replay before and after nonce
    print("== Part C ==")
    led = Ledger({a: 100, b: 0}, use_nonce=False)
    s = sign_transaction({"from": a, "to": b, "amount": 10}, k1)
    print("no nonce, 1st:", led.apply(s), "| 2nd (replay):", led.apply(s), "| balances:", led.balance(a), led.balance(b))
    led = Ledger({a: 100, b: 0}, use_nonce=True)
    s = sign_transaction({"from": a, "to": b, "amount": 10, "nonce": 0}, k1)
    print("nonce,    1st:", led.apply(s), "| 2nd (replay):", led.apply(s), "| balances:", led.balance(a), led.balance(b))

    # Part D: tiny UTXO model
    print("== Part D ==")
    utxos = {("genesis", 0): {"to": a, "amount": 100}}
    t = {"inputs": [{"txid": "genesis", "index": 0}],
         "outputs": [{"to": b, "amount": 30}, {"to": a, "amount": 70}]}
    signed = k1.sign_deterministic(canonical(t)).hex()

    def apply_utxo(t, signature, signer_pub):
        vk = VerifyingKey.from_string(bytes.fromhex(signer_pub), curve=SECP256k1, hashfunc=hashlib.sha256)
        try:
            vk.verify(bytes.fromhex(signature), canonical(t))
        except BadSignatureError:
            return "bad signature"
        total_in = 0
        for i in t["inputs"]:
            coin = utxos.get((i["txid"], i["index"]))
            if coin is None:
                return "input already spent or unknown"
            if coin["to"] != signer_pub:
                return "input not owned by signer"
            total_in += coin["amount"]
        if sum(o["amount"] for o in t["outputs"]) > total_in:
            return "outputs exceed inputs"
        for i in t["inputs"]:
            del utxos[(i["txid"], i["index"])]
        txid = hashlib.sha256(canonical(t)).hexdigest()
        for n, o in enumerate(t["outputs"]):
            utxos[(txid, n)] = o
        return "accepted"

    print("spend:  ", apply_utxo(t, signed, a))
    print("replay: ", apply_utxo(t, signed, a))
    bal = lambda k: sum(c["amount"] for c in utxos.values() if c["to"] == k)
    print("balances from UTXO set:", bal(a), bal(b))


if __name__ == "__main__":
    main()
