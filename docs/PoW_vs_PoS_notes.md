# Proof-of-Work vs Proof-of-Stake — study notes
DISY_IT901, 3-week break task (Session 3, 17 Dec 2026)

| | **Proof-of-Work (Bitcoin)** | **Proof-of-Stake (Ethereum since Sept 2022)** |
|---|---|---|
| **Resource** | External: electricity + hardware (ASICs). Security = cost of hashing. | Internal: staked coins (32 ETH per validator). Security = capital at risk. |
| **Participant selection** | Lottery weighted by hash power: first miner to find a nonce with H(block) ≤ target wins. Anyone can join (permissionless). | Pseudo-random selection (RANDAO) weighted by stake: one proposer per 12 s slot, committees attest. Joining requires locking stake. |
| **Fork choice** | Chain with the most cumulative work ("longest chain" = most work, not most blocks). | LMD-GHOST: follow the branch with the most validator attestation weight, starting from the last finalized checkpoint (Gasper). |
| **Finality** | Probabilistic: reorg risk drops exponentially with confirmations (~6 blocks ≈ 1 h is the usual rule of thumb). | Economic finality via Casper FFG: a checkpoint is finalized after 2 epochs (~12.8 min) with ≥ 2/3 of stake. Reverting it means ≥ 1/3 of stake gets slashed. |
| **Security assumption** | Honest miners control > 50% of hash power, and the network is roughly synchronous. | Honest validators hold ≥ 2/3 of stake (for finality) and > 50% (for liveness and fork choice). Weak subjectivity: new nodes need a recent trusted checkpoint. |
| **Penalties** | Implicit: wasted electricity on orphaned blocks. | Explicit: slashing for double-signing or surround votes, plus inactivity leak. |
| **Main attacks** | 51% attack, selfish mining. Attack cost is renting or buying hash power. | Long-range attack (mitigated by weak subjectivity), stake centralisation (pools, liquid staking such as Lido), nothing-at-stake (mitigated by slashing). |
| **Energy** | Very high. | About 99.95% lower than Ethereum's PoW era. |
| **Decentralisation** | Mining pools and ASIC manufacturers concentrate power. | Exchanges and liquid-staking providers concentrate stake ("rich get richer"). |

## Key takeaways
- PoW ties security to **physical cost**. PoS ties it to **economic stake that can be destroyed** (slashing).
- PoW finality is **probabilistic**. PoS (Ethereum) adds **explicit economic finality**.
- Both rely on an **honest-majority assumption**: of hash power in PoW, of stake in PoS.
- Link to the lecture: PoW = repeatedly hashing (prev-hash, txs, timestamp, target, nonce) until h ≤ target. Difficulty adjusts every 2016 blocks so a block comes about every 10 min.

## Questions to bring
1. Is economic finality in PoS "stronger" than 6 PoW confirmations, or just different?
2. How does weak subjectivity change the trust model compared with the Bitcoin whitepaper?
3. Which model fits a permissioned trade-finance consortium better (e.g. PoA / BFT instead)?

## Sources
- Nakamoto, S. (2008) *Bitcoin: A Peer-to-Peer Electronic Cash System*. bitcoin.org/bitcoin.pdf
- Buterin, V. et al. (2020) *Combining GHOST and Casper* (Gasper). arXiv:2003.03052
- ethereum.org — Proof-of-Stake; Gasper; Weak subjectivity (developer docs)
- Course slides: Session_3.pdf, hash-slides2.pdf (C. Carr, ATU)
