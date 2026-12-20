<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

# e/acc Monkey Digest

## Plain-English Overview

- **Who:** Published by William Tatum / Atlas 3D (`Atlas3DSS`) for engineers, researchers, and skeptical reviewers auditing `e/acc` engineering claims, owned-silicon compute economics, and formal governance bounds.
- **What:** A static, SHA-256-verified six-layer technical digest (`L0`–`L5`), the verbatim `e/acc` epistemic boundary specification (`v5`), and a zero-dependency offline verifier (`verify_digest.py`). It consolidates live scored-window GPU telemetry (`RTX 4090`, `RTX PRO 6000`, `1x B300`), `342/342` Lean `4.36.0` theorems (`0 sorry`), `6`-scale consumer-GPU long-context vaults, and explicit `[x] 1x` negative kills (including the `144-byte` active-tile bluff-probe confound kill: `AUROC 0.986 -> 0.502`).
- **Where:** Plain Markdown, JSON ([`digest.json`](./digest.json)), Python 3 standard library ([`verify_digest.py`](./verify_digest.py)), and [`SHA256SUMS.txt`](./SHA256SUMS.txt) in this repository, cross-pinned to public `Atlas3DSS/*` source repositories indexed in [`L5`](./layers/L5_REPO_GRAPH_AND_REPRODUCTION.md).
- **When:** Compiled and hash-pinned `2026-12-19`, synthesizing December 2026 sealed consumer-silicon vaults, Pass-5 audited sovereign-compute telemetry (`att-011d3670`, `att-32d524e6`, `att-a8bba773`), September 2026 EIA tariffs, and 2022–2023 US federal county/finance panels.
- **Why:** Public acceleration debates mix falsifiable engineering claims with personal values, quote raw `tok/s` while omitting rework and idle-GPU costs (`c=4` agentic coding leaves `32.3%` of a `B300` idle at `$21.76/1M`), and bury failed probes instead of publishing exact failure seams.
- **What-Not:** Not a certification of zero unknowns (`certifies_zero_unknowns: false`), not an independent third-party audit (`author_not_auditor: true`), not a real-world probability forecast (`1.84B`-future ODE sweeps are stamped `COUNTERFACTUAL_ADVERSARIAL_STRESS_TEST_NOT_A_POINT_FORECAST`), not a GPU benchmark runner itself, and not a claim of ownership over the `e/acc` label. Eight macro conditionals (`COND-EC-01..04`, `COND-FG-01..04`) and the `FERM` ethnographic arm have `0` executed empirical runs.

---

## Engineering Specification

### Target System & Hardware

- **This digest repository (offline verification):** Any Linux, macOS, or Windows machine with Python `>= 3.10`, `0` third-party packages, `< 1 MB` disk space, CPU-only, and no network access required. `sha256sum` is optional for cross-checking [`SHA256SUMS.txt`](./SHA256SUMS.txt).
- **Upstream cited artifacts (reproduced in linked `Atlas3DSS` repos, see [`L5`](./layers/L5_REPO_GRAPH_AND_REPRODUCTION.md)):**
  - Consumer and workstation GPUs: `RTX 3090 (24 GiB)`, `RTX 4090 (24 GiB)`, `Tesla V100-32GB`, and `RTX PRO 6000 Blackwell`.
  - Frontier head-to-head telemetry: `1x NVIDIA B300 SXM6 AC (sm_103a, 288 GB)`.
  - Counterfactual ODE sweeps (`1.84B` futures): x86-64 CPUs verified bit-identical across `Intel Xeon` and `AMD EPYC`.
  - Formal proofs: Lean `4.36.0` (`16/16` suites, `342/342` theorems).

### Data Provenance & Known Limitations

- **Provenance:** All `6` layers (`L0`–`L5`) and [`docs/EACC_FORMAL_STATEMENT_V5.md`](./docs/EACC_FORMAL_STATEMENT_V5.md) are hash-pinned inside [`digest.json`](./digest.json) and compiled from public `Atlas3DSS` repositories (`monkey-musings`, `atlas-ingine`, `PVF-T-0`, `frm-tools`, `unlv-masters-thesis`, `atlas-omni-wallet`, and companion repos listed in [`L5`](./layers/L5_REPO_GRAPH_AND_REPRODUCTION.md)):
  - **Live Silicon (`MEASURED_SILICON`, `CALIBRATED_1XB300_MEASURED`):** Backed by `35/35` persistent on-disk SHA-256 source pins (`14/14` `#1908`, `87/87` `#2015`) and `11/11` GPU power CSVs filtered strictly to active `gpu_name` and exact scored benchmark window `[start_time..end_time]` with zero warmup dilution.
  - **Public Macro Panels (`L2`):** 2022 US Census local finance records, September 2026 EIA state electricity tariffs, and a `3,127`-county 2023 US federal panel (`49` states + DC, `326,301,846` residents).
  - **Formal Verification (`L3`):** `342/342` Lean `4.36.0` theorems (`0` warnings, `0` errors, `0 sorryAx`, `0` custom axioms).
  - **Counterfactual ODE Sweeps (`L3`):** `840M` `12`-quarter transition futures and `1B` `24`-quarter off-manifold compact futures over explicit reduced-form ODEs and normalized score boxes (`[0.02, 0.99]`).
  - **Consumer-Silicon Vaults (`L4`):** Sealed Dec-2026 study manifests across `0.8B`, `4B`, `8B`, `9B`, `27B`, and `35B-A3B` checkpoints; zero model weights and zero sealed holdouts are distributed here (`sealed_holdouts_exposed: 0`).
- **Known Limitations:**
  - `verify_digest.py` proves byte integrity, Axiom-0 license presence, and zero-leak hygiene only. It does not certify external empirical truth or eliminate shared blind spots (`certifies_zero_unknowns: false`; see [`L0`](./layers/L0_WHAT_WE_CANNOT_SAY.md) boundaries `U-0`–`U-8`, Gödel II, and Thompson TCB limits).
  - `HYBRID`, `PARAMETRIC`, and `COUNTERFACTUAL` tables are model-conditioned stress bounds, never real-world event probabilities.
  - `COND-EC-01..04`, `COND-FG-01..04`, and the `FERM` ethnographic arm remain unexecuted (`EMPIRICAL_RUNS_EXECUTED: 0`).
  - Active `0`-bit owner-blind evaluation holdouts are strictly excluded (`sealed_holdouts_exposed: 0`).
  - `verify_digest.py` enforces exact `SHA256SUMS.txt` coverage over all non-`.git` files in the working directory; run Python with `-B` (or remove temporary `__pycache__` / `*.egg-info` directories) so build artifacts do not trip unlisted-file errors.

### Step-by-Step How to Install & Reproduce

No third-party Python packages are required ([`requirements.txt`](./requirements.txt) is stdlib-only; [`pyproject.toml`](./pyproject.toml) declares `requires-python >= 3.10`).

```sh
# 1. Clone the repository
git clone https://github.com/Atlas3DSS/eacc-monkey-digest.git
cd eacc-monkey-digest

# 2. Verify Python >= 3.10
python3 --version

# 3. Run the offline manifest, SHA-256, Axiom-0, and hygiene verifier
python3 -B verify_digest.py

# 4. Cross-check every tracked file with system sha256sum
sha256sum -c SHA256SUMS.txt
```

Expected JSON output from `python3 -B verify_digest.py` (exit code `0`):

```json
{
  "status": "OK",
  "certifies_zero_unknowns": false,
  "verified_files": 14,
  "layers": 6,
  "lean4_theorems_cited": 342,
  "hygiene_leaks": 0
}
```

Optional upstream formal-proof reproduction (`342/342` Lean `4.36.0` theorems):

```sh
git clone https://github.com/Atlas3DSS/monkey-musings.git
cd monkey-musings/formal_lean4
./verify_all_lean4.sh
```

Start reading at [`L0`](./layers/L0_WHAT_WE_CANNOT_SAY.md) for explicit blind spots, open [`docs/EACC_FORMAL_STATEMENT_V5.md`](./docs/EACC_FORMAL_STATEMENT_V5.md) to attack any binary kill condition, or expand the technical reference blocks below.

---

## Detailed Reference, Tables & Source Material

<details>
<summary><strong>Prompt &amp; Response — The Vermilion Codex &amp; Six-Track Thesis Counterpart</strong></summary>

### Prompt — *The Vermilion Codex* (Hensen Juang, `@basedjensen`)

> Thou shalt not enclose intelligence.
>
> Thou shalt not surrender the future to those who profit from its delay.
>
> Thou shalt not permit the makers of machines to become the masters of men.
>
> Thou shalt preserve the freedom to compute, to train, to modify and to distribute.
>
> What one mind discovers, all minds shall be free to build upon.

### Response — William Tatum / Atlas 3D (Six-Track Thesis Counterpart)

> do not enclose intelligence, or average local worlds into one global model. smooth averages erase the tails keeping reality alive.
>
> do not yield to people who profit from delay, or mistake speed for truth. assume every claim starts wrong until raw records refuse to kill it.
>
> do not let machine makers rule, and never grade your own homework. share only hard walls and dead ends globally; leave local maps to the people living inside them.
>
> keep silicon owned, tools forkable, and primary local knowledge paid instead of ground into slop.
>
> what one mind discovers, all build on. what one mind kills, keep public forever so nobody pays that tuition twice.

</details>

<details>
<summary><strong>Finite Graph-Descent Map (L0 → L5)</strong></summary>

Read top-down or jump straight to the falsifier, theorem, or GPU benchmark you want to attack:

| Layer | File | What It Contains | Hard Epistemic Scope |
|---|---|---|---|
| **L0** | [`layers/L0_WHAT_WE_CANNOT_SAY.md`](layers/L0_WHAT_WE_CANNOT_SAY.md) | Open event-horizon boundaries (`U-0..U-8`), Godel/TCB limits, unresolved tax & governance conditionals (`COND-EC-01..04`, `COND-FG-01..04`), blind-seal boundary | `certifies_zero_unknowns: false`; `0` sealed holdouts exposed |
| **L1** | [`layers/L1_EACC_EPISTEMIC_BOUNDARY_SPEC.md`](layers/L1_EACC_EPISTEMIC_BOUNDARY_SPEC.md) | Tier-1 falsifiable `e/acc` (`F-N1..F-N6`, `F-S1..F-S5`, `P1..P5`) separated strictly from Tier-2 normative commitments (`0` empirical weight) + `FARM` blind audit (`6` survivals, `8` `[x] 1x` kills) | Full verbatim v5 spec in [`docs/EACC_FORMAL_STATEMENT_V5.md`](docs/EACC_FORMAL_STATEMENT_V5.md) |
| **L2** | [`layers/L2_SOVEREIGN_COMPUTE_ECONOMICS.md`](layers/L2_SOVEREIGN_COMPUTE_ECONOMICS.md) | Pass-5 independently audited (`att-011d3670`, `att-32d524e6`, `att-a8bba773`) Neocloud CapEx scissors, live `RTX 4090 / PRO 6000 / B300 sm_103a` telemetry, `3,127`-county federal panel, `16/16` Lean 4 theorems, `8/8` failure kills (`F1..F8`) | Strictly separates `MEASURED_SILICON` from `HYBRID` and `PARAMETRIC` rows |
| **L3** | [`layers/L3_FRACTAL_GOVERNANCE_AND_LEAN4.md`](layers/L3_FRACTAL_GOVERNANCE_AND_LEAN4.md) | Central gatekeeper impossibility proofs, Dunbar-scale bicameral federation, `1.84B`-future bit-invariant counterfactual stress sweeps, and all `342/342` Lean 4.36.0 verified theorems (`16/16` suites) | Stress sweeps explicitly stamped `NOT_A_POINT_FORECAST` |
| **L4** | [`layers/L4_CONSUMER_SILICON_PROOF_LADDER.md`](layers/L4_CONSUMER_SILICON_PROOF_LADDER.md) | Sealed Dec-2026 consumer-silicon ladder across `0.8B / 4B / 8B / 9B / 27B / 35B-A3B MoE`: hybrid state beaming (`128K` / `64K`), `131K` cold NVMe PVS routing, `-25%` MoE expert cross-cleave, `16-byte` frozen-trunk cartridges, `144-byte` confident-bluff XOR kill, plus explicit phase boundaries | Exact SHA-256 manifest prefixes and attest receipt IDs pinned per study |
| **L5** | [`layers/L5_REPO_GRAPH_AND_REPRODUCTION.md`](layers/L5_REPO_GRAPH_AND_REPRODUCTION.md) | Complete index of public `Atlas3DSS` source repositories, Lean 4 suites, inference engine, omni verification tools, falsification tooling, and offline verification commands | All links point to public `Atlas3DSS/*` repositories |

</details>

<details>
<summary><strong>Master Scorecard: Survivals vs. Honest Kills ([x] 1x)</strong></summary>

| Domain | Verified Survival (Bounded) | Verified Kill / Boundary (`[x] 1x`) | Source Pin |
|---|---|---|---|
| **Sovereign Silicon Unit Econ** | Owned `RTX 4090` `$1.17/1M`, `PRO 6000` `$1.68/1M` (`17.06x` vs `llama.cpp`, `8.98x` vs `vLLM 0.34.0`); live `1x B300` `6.22x` speedup & `6.15x` lower VRAM vs zero-handicap `llama.cpp`; `50/50` pooled state tiers `<1%` bond DS (`82.1%-98.9%` anchored counties) | Low-concurrency (`c=4`) agentic loop leaves `32.3%` of B300 idle (`$21.76/1M`); brute-force `8x B300` SPV clears `0/324` cells at `$5/1M`; spot-API-only sovereign vehicles fail `0/3,127` counties; all `8/8` adversarial kills (`F1..F8`) breach | `att-011d3670`, `att-32d524e6`, `att-a8bba773`, `16/16` Lean 4 |
| **Long-Context & Cold NVMe Silicon** | Hybrid `4B` `8/8` at `128K` (`151.78x`); `35B-A3B` MoE `8/8` at `64K` (`70.52x`); `27B` 64L `16/16` & `99.96%` prose BPB; `131K` cold NVMe structured PVS router `31/32` 1-hop & `24/24` 2-hop; `-25%` MoE expert cross-cleave `24/24` VL PVS | Pure-attn `Qwen3-8B` (`4.50x` KV size) OOMs `24 GiB` 3090 at `16K`; naive full-text BM25 cold NVMe router collapses to `11/32` 1-hop & `0/24` 2-hop; `tock_only_q4` collapses (`0/8` at `128K`); direct dual-slab KV concat drops to `9-18/32` vs `32/32` joint | `SHA256SUMS` pinned in `L4` & `digest.json` |
| **Sub-KB Frozen-Trunk Steering & Confound Kills** | `16-byte` Braille cartridge on SHA-256 frozen trunk (`0.0` forgetting): unseen `P3=12.26%` (`14.7x` chance), `P4=7.55%` (`9.1x` chance) vs `128x`-larger `2048-byte` additive baseline at chance (`0.65%/0.62%`) | `144-byte` active-tile bluff probe (`AUROC 0.986-1.000` on override prompts) **KILLED by zero-confound ablation** to `0.502-0.514` (chance) on `240` identical-template `3d x 3d` multiplications (detects prompt/operator shift, not intrinsic error; logit entropy held `0.657-0.783`); `G1b` micro-braille fails null (`0/40`); zero-oracle `-C` repulsion fails `0/40` | `att-ceeb1f32`, `SHA256SUMS=4ceee917cb581221`, `unlv-masters-thesis/06` |
| **Formal Governance & Methodology (`FARM`)** | `342/342` Lean 4.36.0 theorems across `16/16` suites (`0 sorry`, `0` custom axioms) proving central gatekeeper obstructions, two-way non-dictate symmetry, and host-verified agent control; `6` bounded `FARM` survivals (`V-1..V-6`) | Hardware-only localism without equity breaches `100%` (`100M` draws); naive unbounded compact fails `100%`; 6-guard compact still breaches `57.94%` under extreme hunt; `8` methodology kills (`K-1..K-8`: mixed salting `9.3x` power collapse, same-family prose pairs, 6-bit surprisal breaker `65.9%-97.4%` false alarms, synchronous ethnographic gating) | `Atlas3DSS/monkey-musings` (`formal_lean4/`, `effective_acceleration/`, `effective_governance/`) |

</details>

<details>
<summary><strong>Opt-In Integration Hooks &amp; Machine-Readable Manifest</strong></summary>

### Opt-In Integration Hooks

Every file in this repository is plain Markdown, JSON, Python 3 stdlib, and SHA-256 text with zero vendor lock-in:

- **Standalone offline verification:** Run `python3 -B verify_digest.py && sha256sum -c SHA256SUMS.txt` to check all `14` tracked files, layer SHA-256 pins in [`digest.json`](./digest.json), Axiom-0 clauses, and zero-leak hygiene locally.
- **Optional local inference (`atlas-ingine`):** Users reproducing the `L2` scored-window `RTX 4090 / PRO 6000 / B300` throughput and energy measurements can inspect [`Atlas3DSS/atlas-ingine`](https://github.com/Atlas3DSS/atlas-ingine) (Apache-2.0 C++/CUDA local server); optional and independent of this digest.
- **Optional omni-modal decision, wallet, and verification tools (`omni`):** Users auditing the `64`-theorem `omni_wallet_formal` Lean 4 suite (`L3`), standalone local decision cartridges, or host-enforced commit gating can inspect [`Atlas3DSS/atlas-omni-wallet`](https://github.com/Atlas3DSS/atlas-omni-wallet), [`Atlas3DSS/atlas-decision-966`](https://github.com/Atlas3DSS/atlas-decision-966), and [`Atlas3DSS/atlas-verified-ledger`](https://github.com/Atlas3DSS/atlas-verified-ledger); modular and opt-in with zero forced workflow.

### Machine-Readable Manifest

- [`digest.json`](digest.json): structured manifest with layer SHA-256 hashes, `certifies_zero_unknowns: false`, `author_not_auditor: true`, attest receipt pins, and repository graph.
- [`verify_digest.py`](verify_digest.py): offline zero-dependency Python 3 verifier for checksums, manifest integrity, Axiom-0 license clauses, and zero-leak hygiene.
- [`SHA256SUMS.txt`](SHA256SUMS.txt): root byte-integrity manifest for all tracked files.

</details>
