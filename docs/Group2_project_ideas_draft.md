# DISY_IT901 — Group 2 — Project ideas (one-page draft for Week 4)
Group 2: Viktoriia Drachuk, Rob Foran, Hoda

## Idea A — Verifiable Trade Documents Ledger
**Problem.** In international trade, buyers, banks and customs must trust export documents (certificates of origin, invoices, inspection reports) issued by parties they don't know. Today these are emailed PDFs. They are easy to forge, and nobody shares one record of which version is authentic or whether it was revoked.

**Trust assumptions.** Issuers (exporters, chambers of commerce, inspectors) each hold their own key. No single party is trusted to run "the" database, but verifiers trust a registered issuer's public key. Document contents stay off-chain (privacy). Only hashes and signatures go on-chain.

**What we build.**
- Issuers sign the document hash (ECDSA, as in Session 2) and anchor it on a ledger.
- Verifiers upload a PDF and get back: valid / tampered / revoked, plus who issued it and when.
- Revocation and a version history for each document.

**Reuse.** Our Session 1 PoW chain and Session 2 signing code (keygen, sign, verify, ledger with nonces). Optional: Hardhat + OpenZeppelin on an Ethereum testnet for comparison.

**Why a distributed ledger, if at all?** Several organisations that don't trust each other need one append-only, timestamped record that no single party can rewrite. A central database would need a trusted operator. **Limits:** a ledger can't prove the paper document is true, only that it hasn't changed since signing. Key management and onboarding issuers are the real hard parts.

## Idea B — "Group 2 Coin": a minimal PoW cryptocurrency
**Problem (educational).** Build end-to-end what Bitcoin solves: ownership, double-spending prevention and agreement without a central authority.

**Trust assumptions.** Honest majority of hash power; nodes verify everything themselves; keys prove ownership.

**What we build.** Extend Session 1 and 2: signed transactions (account model with nonces, or UTXO), blocks with Merkle roots, a PoW difficulty target, longest-chain (most-work) fork choice, and 2–3 nodes exchanging blocks over HTTP. Demo: a double-spend attempt and a fork resolution live.

**Reuse.** Course starter code (ca-carr/blockchains), Python `ecdsa`, Flask or FastAPI for nodes.

**Why a distributed ledger?** It is the point of the exercise: show where a ledger beats a database (no trusted operator) and what it costs (energy, latency, probabilistic finality).

## Suggested choice
**Idea A** has a real-world problem and fits the Week 4 consensus discussion. **Idea B** is the safer technical scope. One option: build B's core and use A as the application on top.
