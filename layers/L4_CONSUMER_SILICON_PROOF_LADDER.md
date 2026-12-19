# Layer L4: Consumer-Silicon Anti-Monopoly Proof Ladder (Dec 2026 Sealed Vaults)

An anti-monopoly thesis collapses if frontier context lengths, MoE checkpoints, or verifiable steering stay trapped inside hyperscaler clusters. Across **six model scales** (`0.8B`, `4B`, `8B`, `9B`, `27B`, and `35B-A3B` 256-expert MoE) on single consumer/workstation GPUs (`RTX 3090`, `RTX 4090`, `Tesla V100-32GB`, `RTX PRO 6000 Blackwell`), we sealed a hash-verified ladder proving both what works on owned silicon and exactly where each mechanism breaks.

## 1. Hybrid State Beaming vs. Pure-Attention KV Wall (Five Model Scales, Six Studies)

Hybrid architectures (`Qwen3.5` / `Qwen3.8` combining GDN recurrent layers with periodic attention layers) cut KV cache elements per token by **`4.50x`** relative to pure attention (`Qwen3-8B` 36L = `73,728` KV elems/tok). Freezing and beaming quantized attention KV plus a tiny subset of quantized early GDN states (`INGSTAT1`) eliminates repeated long-context prefill without losing exact retrieval:

| Study | Model & Scale | GPU | Measured Result (Exact Retrieval / Prose) | Speedup / Size vs. Baseline | Sealed `SHA256SUMS` Prefix |
|---|---|---|---|---|---|
| **Study 31** | `Qwen3.5-4B` (Hybrid) | PRO 6000 | `L=48K/64K/96K/128K` (`131,063` tok): `q4_g32__early2_q8` **`8/8 (100%)`** at every length (`q3` also `8/8`) | **`151.78x`** vs. exact prefill at `128K` (`q3`: `148.28x`); `tock_only_q4` collapses `0/8` | `02c0d9564382993b` |
| **Study 32** | `Qwen3.5-9B` (Hybrid) | RTX 3090 (`24 GiB`) | `L=8K/16K`: `q4_g32__early12_q8` **`8/8 (100%)`** (`q3` also `8/8`) | Fits cleanly in `24 GiB` (`19.22x` at `8K`, `39.4x` at `16K`) | `cc25efad3108fdbe` |
| **Study 39-v2 & 42** | `Qwen3-8B` (Pure-Attn 36L Control) | RTX 3090 -> PRO 6000 | **OOMs `24 GiB` RTX 3090 at `16K`** (`23.46/23.56 GiB`); on PRO 6000 `L=16,321` hits `8/8` (`23.6x`) at `645.51 MB` Q4 / `502.06 MB` Q3; G1 cross-cleave to `-8.33%` holds `K16=16/16`, `Rival2=16/16`, prose `97.9%` | Proves `4.50x` KV tax of pure attention vs. hybrid `9B`; `36/36` G1 bijections verified (`att-9f19716f`, `att-c44a4fe0`) | `93e36da81f708c4c` / `bdd0a7f607ed2494` |
| **Study 23-v2 Parts A & B** | `Qwen3.8-27B` (64L Hybrid) | Tesla V100-32GB | Parity `argmax_eq=True`; `K=16`: `early_6_q8` (`12.5%` GDN) **`16/16 (100%)`**, `all_48_q8` **`16/16`** vs. `tock_only_q4` `9/16`; Prose BPB: `all_48_q8` **`99.96%`**, `all_48_q4` `97.36%` vs. `tock_only` `50.52%`, `gdn_only` `-4.56%` | Proves `27B` 64-layer hybrid beaming on single refurbished 32 GB V100 (`att-d91bfe59`, `att-33b48ab7`) | `7df4b8571fd50647` / `30ebe52e5b46acc1` |
| **Study 38** | `Qwen3.5-35B-A3B` (256E MoE) | PRO 6000 | `L=8K/16K`: `q4_e6` & `q3_e6` **`8/8`** (`9.78x / 18.75x`) vs. `tock=1/8, 0/8`; canonical 256E slab beams straight into `-12.5%` (`224E`) and **`-25%` (`192E`) cleaved MoE trunks** at **`24/24` VL PVS** across all three (`q3=21/24` at `-25%`) | One canonical state slab survives `-25%` expert cleaving without rebaking (`att-3bc946d4`) | `5141502b0f0a320f` |
| **Study 41-v2** | `Qwen3.5-35B-A3B` (256E MoE) | PRO 6000 | `L=32K`: `q4_e6` & `q3_e6` **`8/8 (35.98x)`**; `L=64K`: **`q4_e6=8/8 (70.52x)`**, `q3_e6=7/8` (knee) vs. `tock=1/8`; zero-rebake 1-shot 2-hop `gdn_avg_AB=15/16 (93.75%, NLL 1.082)` vs. `true_joint=2/16` | Scales hybrid MoE beaming to `64K` on a single workstation GPU (`att-5914014d`) | `9c2be7a1044d5de6` |

## 2. Zero-Oracle `131K` Cold NVMe Archive Routing (Kill -> Fix)

A `130,823`-token archive (`32` serialized slabs, `512` entities, `74.5 MB` per slab container) stored cold on NVMe (`Qwen3.5-4B`):

- **Study 36 (Naive Full-Text BM25 Router: KILLED `[x] 1x`):** Top-1 route accuracy collapses to **`11/32 (34.4%)`**, 1-hop end-to-end exact accuracy `11/32 (34.4%)`, and **2-hop multi-slab exact accuracy `0/24 (0.0%)`** (`SHA256SUMS=f6a20acc459b6108`).
- **Study 37 (Structured PVS Definition Router: PASS):** Indexing structured definition keys instead of raw full-text flips top-1 route accuracy to **`32/32 (100%)`**, 1-hop cold NVMe exact accuracy to **`31/32 (96.9%)`** (`969.6 ms` cold / `602.3 ms` warm vs. `2/32` for `tock_only_q4`), and **2-hop cold NVMe beam-hop accuracy to `24/24 (100%)`** (`1,696 ms` cold; `SHA256SUMS=a076b68238616098`).

## 3. Sub-Kilobyte Frozen-Trunk Steering & Self-Falsified Confound Kill

- **16-Byte Braille Cartridges on a SHA-256 Frozen Trunk (`4090-06`, `att-ceeb1f32`, `SHA256SUMS=5647fb23c1573d48`):** With trunk weights SHA-256 frozen (`0.0` catastrophic forgetting across 3 seeds), a `16`-byte structured cartridge reaches `12.26%` on unseen `P3` (`14.7x` chance) and `7.55%` on unseen `P4` (`9.1x` chance), whereas a `128x`-larger `2,048`-byte additive baseline stays at random chance (`0.65% / 0.62%`).
- **144-Byte Read-Only Active-Tile Bitmask Probe (KILLED BY ZERO-CONFOUND ABLATION, `SHA256SUMS=4ceee917cb581221` + `Atlas3DSS/unlv-masters-thesis/06_falsification_and_prior_updates/PRIOR_UPDATE_LOG.md`):** On `40` grounded vs. `40` system-override prompts, the `144`-byte XOR centroid initially hit `AUROC = 0.98625` (`64`-bit diff mask `1.000`) while logit entropy scored `0.6025`. Suspecting a template confound, we ran a hostile zero-confound ablation on `240` strictly identical-template, identical-operator `3d x 3d` multiplications (`209` right, `31` wrong): `144`-byte XOR (`0.514`), `64`-bit diff (`0.507`), and ridge (`0.502`) collapsed straight to chance while logit entropy held `0.657` (`0.783` on the low-entropy half). Retired as an intrinsic hallucination detector; detects prompt/operator shift only.

## 4. Honest Kills & Phase Boundaries Exposed (`[x] 1x`)

| Mechanism Tested | Observed Failure / Boundary | Sealed Evidence |
|---|---|---|
| Naive full-text BM25 cold NVMe routing | `34.4%` 1-hop, **`0/24` 2-hop** due to lexical collision across dense entities | `SHA256SUMS=f6a20acc459b6108` |
| Pure-attention KV at `16K` on `24 GiB` consumer GPU | `Qwen3-8B` OOMs RTX 3090 (`23.46/23.56 GiB`) where Hybrid `9B` passes `8/8` (`39.4x`) | `att-c44a4fe0`, `SHA256SUMS=bdd0a7f607ed2494` |
| Attention-only KV without early GDN state (`tock_only_q4`) | Collapses to `0/8` at `48K-128K` (`4B`), `1/8` at `64K` (`35B-A3B`), `9/16` & `50.5%` prose (`27B`) | Studies 23, 31, 38, 41-v2 |
| Direct dual-slab KV concatenation on disjoint entities | Drops from `24/32` (`4B`) / `32/32` (`35B-A3B`) joint prefill down to `9-18/32` direct concat (whereas GDN semigroup routing hits `14/16` on `4B` and `15/16` on `35B-A3B` on 1-shot 2-hop) | `att-fda8111b`, `att-5914014d` |
| `Q3` quantization at `64K` MoE & `2-bit` G1 permuted micro-braille (`G1b`) | `35B-A3B` `q3_e6` hits first knee at `64K` (`7/8` vs. `q4_e6` `8/8`); `G1b` micro-braille scores `0/40` and fails null | `att-5914014d`, `SHA256SUMS=4ceee917cb581221` |
| Read-only `144-byte` active-tile bluff probe & zero-oracle `-C` repulsion | `144-byte` probe collapses `AUROC 1.000 -> 0.502` on identical-template `3d x 3d` math (template confound kill); zero-oracle in-layer `-C` repulsion recovers `0/40 (0.0%)` on hard Loop-1 failures with collateral damage (`95% -> 67.5%`) | `Atlas3DSS/unlv-masters-thesis` (`PRIOR_UPDATE_LOG.md`) |
