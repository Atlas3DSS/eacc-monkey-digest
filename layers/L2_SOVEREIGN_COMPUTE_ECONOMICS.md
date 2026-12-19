# Layer L2 — Sovereign Compute Economics, Live Silicon Telemetry & Neocloud CapEx Scissors

- **Independent Pass-5 Audit Verdict:** `CLEAN PASS — SIGN-OFF APPROVED` (`att-011d3670`, `att-32d524e6`, `att-a8bba773`, Pass-4 `att-ddc93f26`).
- **Source Provenance:** `35/35` persistent on-disk SHA-256 source pins (`14/14` manifest check on `#1908`, `87/87` manifest check on live `1x B300` `#2015`, `11/11` GPU power CSVs strictly filtered by active `gpu_name` and exact scored benchmark window `[start_time..end_time]`, zero warmup dilution).
- **Formal Companion:** `16/16` Lean 4.36.0 theorems (`SovereignDCEconProof.lean`, `0 sorry`, `0` custom axioms) + `14` theorems in `EffectiveCapitalism.lean`.
- **Full Public Spec:** `Atlas3DSS/monkey-musings/papers/companion/effective_capitalism/EFFECTIVE_CAPITALISM_AND_SOVEREIGN_COMPUTE.md`.

## 1. The CapEx Scissors Confronting Monopolistic / Debt-Financed Neoclouds

Leveraged AI neoclouds carry fixed `10%-14%` SPV debt service and `$120-$180/kW/mo` colocation overhead into `-40%` to `-85%/yr` API token-price deflation. We tested four economic arms across utilization (`30%/50%/70%`), financing cost (`6.5%` municipal vs. `10%-14%` SPV), depreciation (`4-6 yr`), API deflation, and Jevons demand elasticity, grounded in live silicon telemetry, 2022 US Census local finance records, September 2026 EIA state tariffs, and a `3,127`-county 2023 US federal panel (`49` states + DC, `326,301,846` residents).

## 2. Live Scored-Window Silicon Telemetry (`MEASURED_SILICON` & `CALIBRATED_1XB300_MEASURED`)

Every power number below restricts telemetry strictly to the active GPU and the scored benchmark window:

| Hardware & Runtime | Epistemic Class | Throughput | Scored Power | `50%`-Duty Break-Even | Key Comparison |
|---|---|---:|---:|---:|---|
| **Owned `1x RTX 4090` (`$3,500`) — `atlas-ingine`** | `MEASURED_SILICON` | `87.11 tok/s` | `231.24 W` | **`$1.17/1M`** (`$1.1655`) | Lowest owned-silicon cost for low-concurrency local agents |
| **Owned `1x RTX PRO 6000 Blackwell` — `atlas-ingine` (NVFP4, `c=4`, 900s)** | `MEASURED_SILICON` | `166.10 tok/s` | `362.66 W` | **`$1.68/1M`** (`$1.6779`) | `0.4580 tok/s/W`, `submission_valid=true` (`att-a8bba773`) |
| `1x PRO 6000` — `llama.cpp` (matched model Q8_0) | `MEASURED_SILICON` | `9.74 tok/s` | `363.54 W` | `$28.62/1M` | `atlas-ingine` is **`17.06x` cheaper** (`17.09x tok/s/W`) |
| `1x PRO 6000` — `SGLang 0.5.9` (`Qwen3.8-27B`) | `MEASURED_SILICON` | `12.35 tok/s` | `421.72 W` | `$22.92/1M` | `atlas-ingine` is **`13.66x` cheaper** (`15.64x tok/s/W`) |
| `1x PRO 6000` — `vLLM 0.34.0` (`Qwen3.8-27B`) | `MEASURED_SILICON` | `19.04 tok/s` | `473.78 W` | `$15.07/1M` | `atlas-ingine` is **`8.98x` cheaper** (`11.40x tok/s/W`) |
| `1x PRO 6000` — `SGLang 0.5.23` (`Qwen3.8-27B`) | `MEASURED_SILICON` | `69.83 tok/s` | `431.40 W` | `$4.06/1M` | `atlas-ingine` is **`2.42x` cheaper** (`2.83x tok/s/W`) |
| **Live `1x NVIDIA B300 SXM6 AC (sm_103a)` — `atlas-ingine` (8K-32K `c=4` H2H)** | `CALIBRATED_1XB300_MEASURED` | `347.27 tok/s` | `521.86 W` | `$8.79/1M` (@ `$10.985/hr` rental) | **`6.22x` output speedup**, **`4.68x tok/s/W`**, **`6.15x` lower VRAM** (`31.03 GiB` vs. `190.90 GiB`) vs. zero-handicap `llama.cpp` (`55.84 tok/s`, `$54.64/1M`) (`att-32d524e6`) |
| **Live `1x B300` — Official 900s AgentX (`c=4`, `max_ctx=589824`)** | `CALIBRATED_1XB300_MEASURED` | `140.23 tok/s` agg (`400.18 tok/s/user`) | `416.12 W` | **`$21.76/1M`** (@ `$10.985/hr` rental) | **Honest kill:** `c=4` agentic coding leaves `32.3%` of a 288 GB B300 idle (`67.66%` util); low-concurrency work belongs on `$3.5K-$11.5K` owned workstations, not rented frontier clusters |

## 3. Four-Arm Macro Findings (`3,127`-County Federal Panel)

1. **Arm 1 — Brute-Force Neocloud Cliff (`HYBRID` & `PARAMETRIC`):** Anchored to live `1x B300` `llama.cpp` (`55.84 tok/s`), an `8x B300 HGX` (`$575K`, `12%` SPV, `5 yr`) requires **`$40.91/1M`** (`$46.36/1M` on `GB300 NVL72`). Even under an anti-strawman high-batch baseline (`275 tok/s/GPU`), break-even is `$8.31/1M` (`$9.41/1M` on `GB300`), and **`0.0%` (`0/324`)** of brute-force SPV cells clear cumulative `DSCR >= 1.0` at `$5.00/1M` Year-0 pricing.
2. **Arm 2 — Efficiency Rescue Requires Both Runtime Speed AND Multi-Tenant Batching:** Applying the live `6.22x` speedup and `1.328x` active power ratio cuts `8x B300` break-even from `$40.91/1M` to `$6.63/1M` (`$7.50/1M` on `GB300`), yet `c=4` SPVs still fail **`0/324`** at `$5.00/1M` because arrival-rate-limited concurrency cannot saturate an 8-GPU node. Under parametric high-batch re-utilization (Mode II), `5-yr DSCR >= 1.5` flips from `0.0%` to `33.3%` (`5x`), `88.0%` (`13.45x`), and `100.0%` (`17.05x`), while inelastic Mode I organic-only demand fails **`100.0%` (`0/324`)**.
3. **Arm 3 — Two-Tranche Sovereign Municipal Compute Finance:** Combining Tranche-1 non-recourse self-liquidating revenue bonds (`0` voting weight, retiring to `$0` principal) with Tranche-2 Census-calibrated `10%-15%` Civic Equity (`>= 83%-85%` locked into essential municipal services, equal resident dividend pool, non-overdraftable P2P liquidity reserve, and formal two-way non-dictate symmetry):
   - **`50/50` state-average pooled tiers** stay `< 1%` bond debt service and `< 2%` all-in carry (`8x B200`: `0.463% / 1.049%`; `8x B300`: `0.573% / 1.306%`; `GB300 $5.6M`: `0.502% / 1.133%`; `GB300 $8.0M`: `0.717% / 1.601%`).
   - **Anchored bilateral county viability (`3,127` counties):** `98.88%` (`8x B200`), `82.06%` (`8x B300`, `2,566/3,127`), `95.17%` (`GB300 $5.6M`, `2,976/3,127`), and `34.67%` (`GB300 $8.0M`, `1,084/3,127`).
   - **Honest kills on naive localism:** Unpooled single-county deployments breach `> 1%` debt service in `11.96%-78.38%` of counties, and **spot-API-only sovereign vehicles fail everywhere (`0/3,127` counties)** without local civic anchoring and regional pooling.
4. **Arm 4 — Adversarial Failure Regimes (`8/8` Verified Failing `F1..F8`) & Lean 4 Invariants:** All `8/8` adversarial stress regimes (`F1..F8`) fail as predicted (`0` hidden passes), and `16/16` Lean 4.36.0 theorems verify two-way non-dictate symmetry (capital cannot coerce local ballots or zoning; communities cannot expropriate contracted investor yield or block external growth), discrete DSCR rescue flips, and tax-floor conservation across the `50`-jurisdiction witness set.

## 4. Open Questions

Unresolved macro-tax and anti-capture conditionals (`COND-EC-01` through `COND-EC-04`) remain untested and are tracked in [`L0_WHAT_WE_CANNOT_SAY.md`](L0_WHAT_WE_CANNOT_SAY.md).
