# Layer L1 — e/acc Epistemic Boundary Specification & Blind Adversarial Audit

Full verbatim v5 specification: [`docs/EACC_FORMAL_STATEMENT_V5.md`](../docs/EACC_FORMAL_STATEMENT_V5.md) (`SHA-256: 60bb0b2046bf986b...`, derived from sealed v4 `1ca9e3a7fbb4e550...`).
Companion blind audit in `Atlas3DSS/monkey-musings`: `papers/companion/effective_acceleration/FARM_ADVERSARIAL_FALSIFICATION.md`.

## 1. Strict Partition: Tier 1 (Falsifiable `e/acc`) vs. Tier 2 (Normative Commitments)

Tier 1 carries empirical and formal kill conditions. Tier 2 states personal human values and carries **`0` empirical weight** inside proofs, benchmarks, or verdicts (`F-B1`, `F-AA1`).

### What `e/acc` IS NOT (`F-N1` .. `F-N6`)
| ID | Negative Boundary | Binary Refutation Condition |
|---|---|---|
| **F-N1** | Not blind raw throughput (`tok/s` ignoring error cleanup) | Refuted if unverified high-throughput loops beat verified pipelines on total `USD`, `Joules`, or human hours per verified-correct outcome after rework. |
| **F-N2** | Not unfalsifiable physics mysticism | Refuted if any core Tier-1 mechanism depends on thermodynamics/entropy rhetoric irreplaceable by an empirical or decision-theoretic test. |
| **F-N3** | Not ego-anchored authority or label ownership | Refuted if any verdict requires trusting a speaker rather than rerunning inspectable proofs, code, or data. |
| **F-N4** | Not single-gatekeeper central pacing and not zero-boundary anarchy | Refuted if a single central gatekeeper avoids capture/blindspot collapse, or if zero-boundary anarchy matches bounded systems on catastrophe containment. |
| **F-N5** | Not unpriced externalities, rentier extraction, or file-drawer hiding of failures | Refuted if suppressing failure logs and externalizing cleanup increases net verified discovery per total resource once externalized costs enter the denominator. |
| **F-N6** | Not a guarantee of zero unknowns or automatic truth survival | Refuted if finite checks remove shared blindspots without external reality contact, or if accuracy out-survives falsehoods regardless of feedback lag and conformism. |

### What `e/acc` IS (`F-S1` .. `F-S5` + Core Structural Falsifiers)
- **`F-S1` Falsification-first search pruning:** Assume claims false by default; apply cheap external refutations before heavy spend whenever oracle cost exceeds filter overhead (already bounded where direct checks are sub-millisecond unit tests).
- **`F-S2` Parallel diverse exploration with open nogood sharing:** Non-cloned explorers walking distinct paths and publishing reproducible failures outperform siloed herds on net verified discovery per total compute.
- **`F-S3` External deterministic verification outside untrusted generation:** Keep stochastic generation outside the commit authority of an externally verified ledger (`author != auditor`) rather than relying on in-weights self-grading.
- **`F-S4` Minimal shared error-correction overlap + local autonomy, exit, and permissionless forking:** Coordinate on verifiable non-harm and error correction while leaving local norms autonomous, rather than forcing one global alignment chart.
- **`F-S5` Non-extractive, self-liquidating infrastructure finance:** Finance productive local compute via maturing non-voting capital (`capitalVotingPower = 0`, two-way non-dictate symmetry) rather than permanent rentier capture.
- **`F-FALL-1`, `F-SHOW-1`, `F-CENTAUR-1`, `F-BREACH-1`, `F-CAP-1`:** Open-domain residual fallibility; scoped non-infohazard failure+success receipts beating prose trust claims; non-sycophantic centaurs beating solo loops on incomplete-oracle open tasks while pure automation wins closed complete-oracle loops; asymmetric post-breach human veto + out-of-band ground-truth checks against lying sensors (`S1..S10`); multi-observer lower-bound seam discovery (`Chao2`), never claiming zero shared blindspots.

### Minimal Stated Premises (`P1` .. `P5`)
1. **`P1` Effective Acceleration Metric:** Verified net capability or knowledge gain per unit physical resource (energy, time, capital, human attention) after downstream rework and failure cost.
2. **`P2` Asymmetric Refutation:** Finite passes never certify zero unknowns; one valid counterexample refutes a universal claim relative to explicit axioms and TCB.
3. **`P3` Anti-Self-Grading Boundary:** An untrusted stochastic generator cannot verify its own output (`author != auditor`).
4. **`P4` Correlation Ceiling & Non-Flat Coordination:** Under pairwise error correlation `rho > 0`, `K` observers saturate strictly below `1/rho` (`N_eff = K / (1 + (K-1)*rho)`), and incompatible local charts with non-trivial holonomy admit no non-coercive global scalar rulebook.
5. **`P5` Finite Overhead & Feedback Limits:** Verification pays off only inside a bounded cost corridor where prevented loss exceeds check plus false-discard overhead.

### Tier 2 — Quarantined Normative Commitments (`0` Empirical Weight)
- **Show, do not tell; preserve human agency and local context:** Refusing to flatten local load-bearing tensions that outsiders cannot see in advance.
- **Coupled ethnographic harm-search (`FERM`):** Decentralized acceleration ("million monkey eyes" vs. centralized monoculture) still needs an independent ethnographic arm actively hunting plausible, testable local harms. Currently `0` shipped code and `0` field trials.
- **Self-bound compliance kill conditions (`F-C1..F-C5`):** No `--skip-safety` switches, no hidden logged failures, day-0 halt on extreme blast-radius collapse, deterministic Verified Ledger gating on automated execution, and zero personal preference leakage inside benchmarks or audits.

## 2. Blind Adversarial Audit Scorecard (`FARM`: `6` Survivals, `8` `[x] 1x` Kills, `3` Code Cracks)

We ran a default-reject (`ASSUME CRAP`) blind audit against our own `FRM / FERM / FARM` proposals and live `Atlas3DSS/frm-tools` v0.1 (`frm_ratchet.py`) using exact statistical computations (`exact_mcnemar_p`, `russo_zou_bias_floor`, exact trinomial power, Bayes PPV under `Axelsson 2000`) plus published counterexamples:

| Target | Audit Verdict | Concrete Survival or Kill Seam |
|---|---|---|
| **Blind Salting (`frm_salt.py`)** | **SPLIT** (`SURVIVED` calibration-only sealed set · `[x] 1x` mixed into real Holm/RZ) | Mixing `2-8` salts into `m_real=2` (`n=200, fold=2, W=2`) collapses true `+14 pp` power `46.6% -> 19.2% -> 5.0%` (`9.3x` drop); synthetic salts miss `27%` uncoupled real faults (`Just et al. 2014`). |
| **Blind Rival-Mechanism Pre-Commitment** | **SPLIT** (`SURVIVED` single cross-family/human counterfactual table · `[x] 1x` same-family LLM prose pairs) | Same-family LLMs exhibit correlated errors and self-preference; dual prose pre-regs double human review load. |
| **Upper-Tail Surprisal Interlock (`HALT_AUDIT_REQUIRED`)** | **KILLED `[x] 1x`** as general breaker (`SURVIVED` narrow invariant-violation diagnostic only) | At `1%` true leak rate (`TPR=80%`), even a calibrated 6-bit breaker (`FPR=1.56%`) triggers `65.9%` false alarms (`86.1%-97.4%` under stale priors), inducing `49%-96%` override fatigue while stealth `+3.0 pp` leaks stay under `2.00 bits` at `n=100`. |
| **Axiom-0 Front-Page CLI Branding (`K-1`)** | **KILLED `[x] 1x`** | Cut from statistical CLI tools; quarantined strictly to normative specs with `0` empirical weight. |
| **Synchronous Ethnographic Sprint Gating (`K-8`)** | **KILLED `[x] 1x`** | Cadence mismatch (days vs. months) breeds counterfeit surveys (`~50%` self-report vs. log divergence) or captive ethics teams; local ethnography gives local refutations, zero humanity-scale safety certification. |
| **Live `frm_ratchet.py` v0.1 Code Seams** | **3 LIVE CRACKS EXPOSED** | Unanchored local SHA-256 `verify-bundle` returns `verified: true` on locally rewritten bundles if `--expected-manifest-sha256` is omitted; `publish` prints 6-decimal `net_delta`/`p` while `evaluate_ratchet` charges `1 bit/fold`; non-i.i.d. clustering checks are prose checkboxes rather than code enforcement. |
