# Layer L5: Public `Atlas3DSS` Repository Graph & Offline Reproduction

All public source code, formal Lean 4 proofs, inference runtimes, and verification harnesses cited in Layers `L0` through `L4` are published under `https://github.com/Atlas3DSS` with the Axiom-0 `NO CLAUDE / NO ANTHROPIC` license fork (permissive open-source rights for everyone else).

## 1. Core Public Repositories Backing This Digest

| Repository | URL | Role in This Digest |
|---|---|---|
| **`atlas-ingine`** | https://github.com/Atlas3DSS/atlas-ingine | Apache-2.0 C++/CUDA local LLM inference server (`ingine-serve`) behind the `RTX 4090 / PRO 6000 / B300` scored-window benchmarks (`L2`) and host-enforced Verified Ledger gating |
| **`monkey-musings`** | https://github.com/Atlas3DSS/monkey-musings | Full pre-release manuscripts (`effective_acceleration/`, `effective_capitalism/`, `effective_governance/`, `ledger_constitution/`), `1.84B`-future stress sweeps, and all `16` Lean `4.36.0` suites (`342/342` theorems) (`L1`, `L2`, `L3`) |
| **`PVF-T-0`** | https://github.com/Atlas3DSS/PVF-T-0 | Deterministic empirical GPU falsification tracker with Init-to-Land evidence JSONs and SHA-256 verification (`L4`) |
| **`monkey-digest`** | https://github.com/Atlas3DSS/monkey-digest | Zero-dependency finite graph-descent research digest server with fail-closed blind seals (`blind_seal.py`) and abstain-by-default deterministic tripwires |
| **`frm-tools`** | https://github.com/Atlas3DSS/frm-tools | Zero-dependency Python Falsifiable Research Methodology CLI (exact McNemar, 3-fold alpha-spending + Holm, paired Russo-Zou bias floor) audited in `L1` |
| **`conservation-of-verification-work`** | https://github.com/Atlas3DSS/conservation-of-verification-work | Formal and empirical work on verification cost corridors and verifier overhead (`P5`) |
| **`voi-gate-bench`** | https://github.com/Atlas3DSS/voi-gate-bench | Zero-dependency Value-of-Information verification-gate benchmark and browser replay tool |
| **`centaur-toolkit`** | https://github.com/Atlas3DSS/centaur-toolkit | Non-sycophantic human-AI centaur collaboration and verification boundaries (`F-CENTAUR-1`) |
| **`atlas-verified-ledger`** | https://github.com/Atlas3DSS/atlas-verified-ledger | Host-enforced deterministic commit-or-keep Verified Ledger primitives (`F-S3`, `P3`) |
| **`atlas-omni-wallet`** | https://github.com/Atlas3DSS/atlas-omni-wallet | Stateful hash-based authorization verification suite backing the `64`-theorem `omni_wallet_formal` Lean 4 suite (`L3`; standalone opt-in) |
| **`atlas-decision-966`** | https://github.com/Atlas3DSS/atlas-decision-966 | Standalone omni-modal local decision cartridge and audio/text verifiers (optional opt-in companion) |
| **`atlas-falsification-ledger`** | https://github.com/Atlas3DSS/atlas-falsification-ledger | Append-only falsification and nogood tracking (`F-S2`, `F-SHOW-1`) |
| **`replications`** & **`nulspec`** | https://github.com/Atlas3DSS/replications · https://github.com/Atlas3DSS/nulspec | Offline-verifiable empirical replications, confound falsifiers, frozen protocols, and null-friendly ledgers |
| **`unlv-masters-thesis`** | https://github.com/Atlas3DSS/unlv-masters-thesis | 6-track living thesis (Anthropology/Linguistics FERM, ML Systems, IR, PoliSci, Microeconomics, and Falsification/Prior-Update Log) uniting sparse global nogood skeletons with community-custodied local flat maps |
| **`switchboard`** | https://github.com/Atlas3DSS/switchboard | Local multi-agent orchestration page and append-only project coordination |

## 2. Offline Verification Commands

### Verify This Digest Repository
```sh
python3 verify_digest.py
sha256sum -c SHA256SUMS.txt
```

### Verify All `342/342` Lean `4.36.0` Theorems Locally
```sh
git clone https://github.com/Atlas3DSS/monkey-musings.git
cd monkey-musings/formal_lean4
./verify_all_lean4.sh
```

### Audit Sovereign Compute Economics & Lean 4 Proof
```sh
cd monkey-musings/papers/companion/effective_capitalism
# Inspect EFFECTIVE_CAPITALISM_AND_SOVEREIGN_COMPUTE.md and ../../formal_lean4/sovereign_dc_econ_proof/
```

### Inspect and Attack the `e/acc` v5 Specification
Open [`docs/EACC_FORMAL_STATEMENT_V5.md`](../docs/EACC_FORMAL_STATEMENT_V5.md), pick any binary kill condition (`F-N1..F-N6`, `F-S1..F-S5`, `F-C1..F-C5`), or supply external local context for any open horizon item (`U-0..U-8`).
