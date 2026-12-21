# DISY_IT901 — Group 2 — Project ideas (one-page draft for Week 4)

Group 2: Viktoriia Drachuk, Rob Foran, Hoda

## Idea A — Trade Document Chain (combines A and B) — proposed by Viktoriia Drachuk

**Problem.** In international trade, buyers, banks and customs must trust export documents (certificates of origin, invoices, bills of lading) issued by parties they don't know. Today these are often emailed PDFs. They are easy to forge, and nobody shares one record of which version is authentic, whether it was revoked, or who currently owns the goods. Two well-known frauds follow from this: forged certificates of origin, and selling or financing the same cargo twice.

**Key insight.** An electronic bill of lading (eBL) behaves like a coin: there is exactly one, it has an owner, and it is transferred (exporter → bank → buyer). Selling the same cargo twice is a double-spend. So we build "Group 2 Coin", where the coin is the title to the goods.

**Core (from Idea B).** Our own chain: blocks with Merkle roots, a consensus rule, signed transactions with nonces (Session 2 code), and 2–3 nodes exchanging blocks over HTTP.

**Application (from Idea A).** Instead of coin transfers, transactions are document events:

- `ISSUE` — the issuer anchors the document hash, its type (certificate of origin, invoice, eBL) and an ECDSA signature. Document contents stay off-chain (privacy).
- `TRANSFER` — the current holder transfers title of an eBL to a new holder.
- `REVOKE` — the issuer revokes a document.
- Verify — anyone uploads a PDF and gets back: valid / tampered / revoked, who issued it, when, and who holds it now.

**Nodes = real roles.** Exporter, chamber of commerce / customs, bank. They don't fully trust each other, so no single party should run "the" database.

**Demo.**

1. The exporter issues an eBL; the chamber signs a certificate of origin.
2. The exporter tries to transfer the same eBL to two banks — the network rejects the second transfer (double-spend prevention).
3. A PDF is edited — verification reports "tampered".
4. A fork between nodes is resolved live.

**Why a distributed ledger, if at all?** Several organisations that don't trust each other need one append-only, timestamped record of document status and ownership that no single party can rewrite. Limits: a ledger can't prove the paper document is true, only that it hasn't changed since signing; key management and onboarding issuers are the real hard parts.

**Market relevance.** Electronic trade documents now have legal recognition in the UK (Electronic Trade Documents Act 2023, based on UNCITRAL MLETR), and the bill of lading is the key document. In the report we compare PoW (course requirement) with Proof of Authority, which permissioned trade consortia use in practice.

**Possible split.** Viktoriia: document/transaction model, trade scenarios, report and market analysis. Rob: blocks, PoW, nodes and sync. Hoda: PDF verification and a simple web UI or CLI for the demo.

## Idea B — "Group 2 Coin": a minimal PoW cryptocurrency

**Problem (educational).** Build end-to-end what Bitcoin solves: ownership, double-spending prevention and agreement without a central authority.

**Trust assumptions.** Honest majority of hash power; nodes verify everything themselves; keys prove ownership.

**What we build.** Extend Session 1 and 2: signed transactions (account model with nonces, or UTXO), blocks with Merkle roots, a PoW difficulty target, longest-chain (most-work) fork choice, and 2–3 nodes exchanging blocks over HTTP. Demo: a double-spend attempt and a fork resolution live.

**Reuse.** Course starter code (ca-carr/blockchains), Python ecdsa, Flask or FastAPI for nodes.

**Why a distributed ledger?** It is the point of the exercise: show where a ledger beats a database (no trusted operator) and what it costs (energy, latency, probabilistic finality).

## Suggested choice

Idea A now contains Idea B's full technical core, with a real-world trade application on top. It keeps B's safe technical scope and adds a stronger problem statement for the Week 4 consensus discussion. If time runs short, we can deliver B's core first and add the document events afterwards.
