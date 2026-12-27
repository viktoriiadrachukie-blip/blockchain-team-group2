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

**NFT protocol — "Trade Title Token" (TTT).** Each eBL is minted as one non-fungible token on our own chain. It is a native transaction type, not a smart contract, and follows the ERC-721 ideas of a unique ID, one owner and a transfer history.

- *Token data:* `token_id` = SHA-256(issuer public key + document hash), `issuer`, `owner`, `doc_hash`, `doc_type`, `status` (active / surrendered / revoked). The PDF itself stays off-chain.
- *Mint* (`ISSUE`): only a registered issuer can mint, and a `token_id` can exist only once.
- *Transfer* (`TRANSFER`): must be signed by the current owner with the correct account nonce. Every node checks this before accepting the block, so a second transfer of the same eBL is rejected.
- *Burn* (`SURRENDER`): the final holder gives up the token when the goods are released, and it can never be transferred again.
- *Revoke* (`REVOKE`): the issuer can revoke an eBL only while it is still the owner, so it cannot cancel a title that a bank or buyer already holds.
- *Queries:* `owner_of(token_id)`, `history(token_id)`, `verify(pdf)`.
- *What is not an NFT:* certificates of origin and invoices are signed, non-transferable records linked to the eBL's `token_id`, because nobody "owns" and resells them.

*Why an NFT and not a coin?* Coins are interchangeable, but each eBL represents one specific cargo, so its identity and chain of holders matter. *Limit:* the token stops double transfer of the same eBL. It cannot stop a dishonest issuer from minting a second eBL for the same cargo, so issuer registration is still needed.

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

## Idea C - Blockchain-Based Digital Forensics Chain of Custody

### Project Idea

A blockchain-based system for tracking digital forensic evidence throughout an investigation.

The idea is to create a system where every time digital evidence is collected, accessed or transferred between investigators, a record of that activity is added to the blockchain. This would give everyone involved access to a shared history that is difficult to alter or manipulate.

Rather than storing actual evidence files on the blockchain, we would store details such as evidence IDs, SHA-256 hashes, timestamps and information about who handled the evidence. The evidence would be stored off the blockchain, but details about its handling would be kept of the blockchain.

This proposal follows the five minimum project requirements outlined in the assignment brief, covering the use case and participants, implementation and deployment, consensus mechanisms, NFT protocol, and evaluation of security, governance and wider implications.


**Use Case, Participants and Trust**
- The system would be designed for use by different parties involved in a digital investigation, such as police officers, forensic investigators and prosecutors.
- Since these parties may belong to different organisations, having a shared and verifiable record could help reduce disputes about who handled evidence and whether it has been altered.

**Implementation and Deployment**

We would build a working prototype using Solidity (to write smart contracts) and Remix IDE (to compile, test, debug, and deploy blockchain smart contracts), deploying it on a private blockchain network or testnet.

Some of the features we could implement include:
- Registering new digital evidence.
- Recording its SHA-256 hash.
- Recording who collected and handled it.
- Tracking transfers between investigators.
- Viewing the evidence's full chain-of-custody history.
- Checking whether evidence has been modified by comparing hashes.

**Consensus Mechanism**
- We would look at how the chosen blockchain validates transactions and adds them to the ledger. 
- We would also compare its consensus mechanism with an alternative, looking at the advantages and disadvantages of each. (see PoW_vs_PoS_notes.md file)

**Non-Fungible Asset (NFT) Protocol**

- Each piece of registered evidence would be represented by a unique NFT using a standard such as ERC-721.
- The NFT would act as a unique digital reference to the evidence record, rather than representing ownership of the actual evidence. This would allow each item to be individually identified and tracked.

**Security, Governance and Wider Implications**
We would consider some of the main challenges and limitations of the system, including:
- **Security:** How to prevent unauthorised access and manipulation.
- **Governance:** Who should have permission to register, access and transfer evidence.
- **Transparency:** How the shared ledger makes evidence handling easier to audit.
- **Immutability:** The benefits and limitations of keeping permanent records.
- **Social and economic implications:** Privacy concerns, implementation costs and the potential value of blockchain in criminal investigations.

**Expected Outcome**

- By the end of the project, we aim to have a working prototype that demonstrates how blockchain could be used to improve the tracking and integrity of digital forensic evidence.
- It would also give us an opportunity to explore the practical benefits and limitations of DLT in a real-world scenario.


## Suggested choice

Idea A now contains Idea B's full technical core, with a real-world trade application on top. It keeps B's safe technical scope and adds a stronger problem statement for the Week 4 consensus discussion. If time runs short, we can deliver B's core first and add the document events afterwards.
