# DISY_IT901 – Session 2: Digital Signatures – Answers Sheet

**Group:** 02
**Student:** Viktoriia Drachuk (L00206072)
**Code:** `sig/keygen.py`, `sig/sign.py`, `sig/verify.py`, `sig/curves.py`, `sig/toycurve.py` (with `find_private_key`), `sig/ledger.py`

---

## Part 1 – Signing and verifying messages

### Part A – Starter
1. **Which values change each run? Why?** The private key, the public key and the signature all change. A new random private key is generated each run. The public key is derived from it, and the signature depends on the key. The message ("hello blockchain") and the result ("valid") stay the same.
2. **Sizes:** private key 32 bytes, compressed public key 33 bytes (1 prefix byte 02/03 + 32-byte x-coordinate), signature 64 bytes (r and s, 32 bytes each).
3. **Why does `.gitignore` list `*.key` and `private*`?** So that private key files are never committed by accident. Anyone who sees a private key can sign as its owner, and once something is pushed to GitHub it stays in the history.

### Part B – Key generation
1. **Public → private?** No. Recovering k from k×G is the elliptic-curve discrete logarithm problem. For a 256-bit curve the best known attack needs about 2¹²⁸ steps, which is infeasible.
2. **Private → public?** Yes, it is one scalar multiplication. `keygen.py` loads the private key from file and derives the same public key: `03cc63f6…1b334f` = `03cc63f6…1b334f`.
3. **Imbalance like PoW?** Yes, between *deriving the public key from the private key* (milliseconds) and *recovering the private key from the public key* (2¹²⁸ steps). Evidence: in our measurements key generation takes ≈0.4 ms, while brute-forcing even a tiny 24-bit toy key took ≈6 s, and the time grows exponentially with key size. (Signing ≈0.36 ms vs verifying ≈1.44 ms differ only slightly, so that is not the important asymmetry.)

### Part C – Test vectors
| Vector | Public key | Message | Signature | Valid? |
|---|---|---|---|---|
| A | Key Y | ATU\|group-00\|hello | S1 | **invalid** |
| B | Key X | ATU\|group-00\|Hello | S1 | **invalid** |
| C | Key X | ATU\|group-00\|hello | S1 | **valid** |
| D | Key X | ATU\|group-00\|hello | S2 | **invalid** |

1. **Valid / why invalid:** Only C is valid. A uses the wrong public key (S1 was made with X's private key). B changes one letter, "hello" → "Hello". D changes the last hex character of the signature (…13f → …130).
2. **Why does a one-character change break it?** The message is hashed (SHA-256) before signing. The **avalanche effect** means one changed character gives a completely different hash, so the signature no longer matches. A signature covers the exact bytes that were signed. Changing the signature itself breaks the r/s equation.
3. **`sign_deterministic` vs `sign`:** Deterministic signing gives the same signature twice. `sign` gives a different signature each time, because it uses a random nonce k. Deterministic signing (RFC 6979) derives k from the key and the message, so it cannot fail because of bad randomness. Sony's PS3 reused the same k for every signature, which allowed attackers to compute the private key. Random k gives unlinkable signatures, but only if the RNG is perfect.

### Part D – Swap with another group
*[Fill in after the swap: other group number, their public key, the message and signature received, and our verifier's output. Also record whether their verifier caught our forged message. Expected: "invalid".]*

1. **How do we know the key belongs to them?** We cannot know from the message alone. The key should come through a different, trusted channel (in person, the group repo, Blackboard), so that one attacker cannot change both the message and the key.
2. **If an attacker swapped the key:** they could sign any message with their own key and we would accept it as coming from the other group (man-in-the-middle). Real systems use certificates and PKI (certificate authorities), key fingerprints checked out of band, or, in blockchains, addresses that are bound to on-chain history.
3. **Replay of "pay group-05 10 coins":** The signature is still valid, because the same bytes are signed by the same key. That is a problem for payments: group 5 could be paid twice, or as many times as they like. A nonce or unique transaction ID is needed (Part 3C).

### Part E – What a signature proves
1. It proves the signer had the private key, **not** who the person is. A key is not an identity unless something else links them.
2. It proves the message is unchanged, **not when** it was signed. A timestamp needs a trusted time source or inclusion in a block.
3. **Lost private key:** anything owned by that public key is lost forever. No one can sign for it.
4. **Stolen key:** it cannot be "cancelled" on a blockchain, because there is no central issuer. The only remedy is to move the funds to a new key faster than the thief. A bank can block a card and refund you, because a central authority exists.
5. **Address = first 40 hex characters of SHA-256(public key):** `87f0aa09fae3859e611121e24d13d671a206717a`. Benefits: shorter, the public key is only revealed when funds are spent (extra protection against future attacks on ECDSA, e.g. quantum), and checksums are possible.

---

## Part 2 – Choosing a curve

### Part A
- secp256k1: 32 / 33 / 64 bytes; P-256: 32 / 33 / 64; Ed25519: 32 / 32 / 64. All verify.
- Verifying a secp256k1 signature with a P-256 public key → `BadSignatureError` (**invalid**). The signer and the verifier must use the same curve parameters.
1. **Why similar sizes / what is 256?** All three work over ~256-bit fields with a ~256-bit group order. "256" is the bit size of the prime/order, so keys are ~32 bytes and signatures are 2×32 bytes.
2. **Why is deterministic Ed25519 safer?** The nonce is derived from the key and the message, so a bad or repeated random nonce (the PS3 failure) cannot leak the private key.

### Part B – Toy-curve attack (brute force, running total with `add`)
| Bits | n | Time | Note |
|---|---|---|---|
| 16 | 52,639 | 0.021 s | |
| 20 | 687,961 | 0.112 s | |
| 24 | 11,981,329 | 6.2 s | k happened to be ~8.7M |

Measured speed ≈ 1.3 million steps/s.

3. **Growth / 256-bit estimate:** each extra bit doubles the work (exponential). Trying every k for 256 bits: 2²⁵⁶ / 1.3×10⁶ ≈ 9×10⁷⁰ s ≈ **3×10⁶³ years**.
4. **Miners' 10²¹ steps/s, 2¹²⁸ steps:** 3.4×10³⁸ / 10²¹ ≈ 3.4×10¹⁷ s ≈ **1.1×10¹⁰ years**. That is roughly the age of the universe (1.38×10¹⁰ years) for **one** key.

### Part C – Curve table
| Curve | Who chose it? | Used by | Why use it? | Why not? | New system? |
|---|---|---|---|---|---|
| secp256k1 | Certicom/SECG (SEC 2); chosen for Bitcoin by Satoshi (2009). Unusual because it was not NIST's P-256 | Bitcoin, Ethereum | Koblitz curve with "nothing-up-my-sleeve" parameters, efficient; Schnorr/BIP-340 allows key and signature aggregation | Not NIST-approved; not supported by phone secure enclaves or passkeys | Only for Bitcoin/Ethereum compatibility |
| P-256 | NIST (FIPS 186), from NSA-generated seeds | TLS/HTTPS, passkeys (WebAuthn), Apple Secure Enclave, Android Keystore, EMV cards | Widest hardware and standards support | Unexplained seed (trust concerns after Dual_EC_DRBG; SafeCurves criticisms) | Yes, when hardware or passkeys are needed (EIP-7951 allows cheap on-chain verification of passkey wallets) |
| Ed25519 | D. J. Bernstein et al. (2011) | Solana, Cardano, Stellar, Algorand, Polkadot; SSH, Signal | Fast, deterministic, constant-time, hard to misuse | Not in older HSMs and secure enclaves; did not exist in 2009, so Bitcoin could not use it | Yes, for a new chain |
| BN254 | Barreto–Naehrig (2005) | Ethereum precompiles (EIP-196/197), zk-SNARKs (Groth16) | Pairings make zk-SNARKs and BLS possible; cheap on Ethereum | Security reduced to ~100 bits since exTNFS (Kim–Barbulescu 2016) | Only for compatibility with existing Ethereum zk tooling |
| BLS12-381 | Sean Bowe (2017) for Zcash Sapling | Ethereum consensus (BLS validator signatures), Zcash, Filecoin, EIP-2537 | ~128-bit pairing security; **signature aggregation** turns thousands of signatures into one | Larger keys (48 B public key, 96 B signature vs 33/64), slower pairings | Yes, for large validator sets |

Sources: SEC 2 (secg.org); NIST FIPS 186-5; RFC 8032 (EdDSA); BIP-340; EIP-196/197, EIP-2537, EIP-7951; safecurves.cr.yp.to; Kim & Barbulescu (2016) "Extended Tower Number Field Sieve"; Bowe (2017) "BLS12-381: New zk-SNARK Elliptic Curve Construction" (Electric Coin Co. blog).

### Part D – Pick a curve
- **Scenario 1, passkey wallet → P-256.** (1) It is the curve phone secure chips and WebAuthn/passkeys support. (2) EIP-7951 makes P-256 verification cheap on Ethereum.
- **Scenario 5, our Session 1 chain → Ed25519.** (1) Deterministic and hard to implement wrongly, which matters for a student project. (2) Fast verification and small 32-byte keys. (We would choose secp256k1 instead if we wanted Bitcoin/Ethereum wallet compatibility.)

---

## Part 3 – Signed transactions (`ledger.py`)

### Part A
1. Original → **True**. Amount changed to 1000 → **False** (different bytes signed). `json.dumps(tx)` without sort_keys/separators → **False** (different key order and spacing, so different bytes, even though the data is the same). Everyone must agree on one canonical encoding.
2. **Why sign `to` as well?** Otherwise an attacker could take a valid signed payment and change the recipient to themselves, redirecting the money.

### Part B – Ledger (genesis: key1 = 100, key2 = 0)
3. Pay 30 → **accepted** (balances 70/30). Pay 500 → rejected, **insufficient balance**. Bad signature (signed with key2) → rejected, **bad signature**. Pay −50 → rejected, **amount must be positive**.
4. **Negative payment:** without the check it would move 50 from the *recipient* to the sender, i.e. steal money without the victim's signature.
5. **Who creates money?** Only the protocol rules. For example, a fixed block reward to whoever mines a valid block (coinbase transaction) with a fixed supply schedule, so no single person can print money.

### Part C – Replays
6. Without a nonce, the same signed 10-coin transaction was applied **twice** (100/0 → 80/20). With a nonce, the replay was rejected (**bad nonce, expected 1**; balances 90/10). **Anyone** who sees the transaction can replay it. No private key is needed.
7. **Why inside the signed data?** If it were added afterwards, an attacker could change it to the next expected value and replay the payment. The signature must cover it.
8. **PoW nonce vs account nonce:** the PoW nonce is a number miners vary to find a hash below the target. The account nonce is a transaction counter that makes each payment unique and ordered.

### Part D – UTXO (sketch in `ledger.py`: spend accepted, replay rejected "input already spent", balances 70/30)
9. **Replay without a nonce:** each coin (txid, index) can be spent only once. After spending it is removed from the UTXO set, so the same transaction refers to coins that no longer exist.
10. **Balance:** the sum of all unspent outputs owned by that key/address.
11. **Outputs < inputs:** the difference is the **transaction fee**, collected by the miner.
12. **Advantages:** account model: simple balances, smaller transactions, easy for smart contracts (Ethereum). UTXO: transactions can be validated in parallel, better privacy (new change addresses), and no nonce state per account (Bitcoin).
