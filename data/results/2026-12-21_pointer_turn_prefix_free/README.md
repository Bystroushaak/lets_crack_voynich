```toml
[meta]
code = "I623"
date = "2026-12-21"
status = "refuted"
seed = 20261221
pre_registered = "plan.md (b184f9e7)"
box_wheel = "box.wheel.angle_rings.load() (A=3600 exact 0.1-deg centers, pink v pointers)"
```

# Parameter-Free Minimal Prefix-Free (`1–4` Sign) Reversible Pink-Pointer Machine on Physical `f57v` (`I623`)

Directly calls `box.wheel.angle_rings.load()` (`A = 3,600` exact scanned `0.1°` glyph centers on Rings 1–4, exact Ring-2 `4 × 17` letter middles, exact pink `v` pointers `PINK = (3297, 651, 1550, 2355)`). 100% blind pre-registration ([plan.md](plan.md) committed before code at `b184f9e7`, zero parameter deviations).

## 1. Question

Fixed-width reversible pink-pointer tables on physical `f57v` failed on Currier B prose at `L = 2` (`I620`, `I621`) and `L = 3` (`I622` Part B), partly because fixed `mod 2` / `mod 3` turn widths misalign with variable-length Voynich words (`qokeedy` = 7 signs, `shedy` = 5), whereas `I620` Mode 2's non-reversible flexible `1–3` superset let random nulls match `262–319/500` planted whole runs. Meanwhile, Astra's variable-length prefix-free pointer tables (`I584`–`I586`) were hand-fitted on Ring 1 only.

`I623` tests the **exact, parameter-free minimal prefix-free (`1–4` sign) reversible machine** uniquely determined by the physical `f57v` drawing at every `L = 4`-reversible `(schedule, h)` across all `28,800` settings on `R1x4` `(1,1,1,1)`, `R3x4` `(3,3,3,3)`, `R1_R3_alt` `(1,3,1,3)`, and `R1_R1_R3_R4` `(1,1,3,4)`:
- At each pointer `p ∈ {0,1,2,3}` and input `x ∈ {0..16}`, take `code(p, x) = t_x[:k_x]` where `k_x ∈ {1,2,3,4}` is the smallest length making `t_x[:k_x]` unique among `{t_0[:k_x], ..., t_16[:k_x]}`.
- Instantaneous prefix-free property: no `code(p, x)` is a prefix of any other `code(p, y)` (`y != x`), giving exact `100%` unambiguous round-trip decoding without spaces and zero fitted length parameters.
- Evaluation is strictly out-of-sample (`odd → even` folios on `ZL_B` and `IT_B`, `Xch` expansion, excluding `f57v` and `f66r`), globally maximizing `odd_2word_pf` (exact boundary-aligned deterministic decoding of consecutive within-line 2-word pairs concatenated without spaces, starting at any `p_0 ∈ {0..3}` and `d ∈ {+1, -1}`) across **all** unique prefix-free 4-tables with full exact refitting on `50× DEALT_MATCHED` and `50× PERTURBED_CROSS`.

## 2. Pre-Registered Verdict (`H_prefix_free_rev`): **REFUTED (`0/4`)**

Pre-registered criteria (reported by the letter):
1. **Control gate (`PLANT_PF_REV`) — PASSED (`100%`):**
   - Built-in `I622` `L = 4` sanity check matched identically: `R1x4 = 19,156`, `R3x4 = 177`, `R1_R3_alt = 1,259`, `R1_R1_R3_R4 = 97`.
   - Built-in 64-table `uint64` bitpacked prefix-free DP verifier matched the deterministic scalar decoder `100%` across `500` pairs × `70` tables (`best = 126`).
   - Planted control (`R1_R3_alt`, `fixed/0/d=+1/h=1.8°`, `mean_k = 1.662`): verified `100%` spaceless round-trip on `8 × 1,000` random 17-letter strings (`4` starts × `2` directions). Blind `odd_2word_pf` search over all `28,800 × 2` settings recovered `fixed/0/d=+1/h=1.8°` identically and cleared every held-out gate: `even_2word_pf = 967 / 2,040` (`47.40%`, `50/50` vs `DEALT_MATCHED` mean `225.2`, `50/50` vs `PERTURBED_CROSS` mean `215.5`), `even_run_pf = 363 / 500` (`72.6%`, `50/50` vs dealt mean `2.3`, `50/50` vs pert mean `2.9`), and `20/20` within-line word-order shuffles (`967` vs `533.2`, excess `+433.8`).
2. **Real Currier B (`ZL_B` `even_2w = 10,348`, `even_run = 1,216`; `IT_B` `even_2w = 10,154`, `even_run = 1,215`) — FAILED `0/4`:**
   - **Null-rank gate (`>= 48/50` vs BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` in BOTH `ZL_B` and `IT_B`):** `0/4` pass. Best config is `R1_R3_alt` at `34/50` dealt and `35/50` (`ZL_B`) / `36/50` (`IT_B`) pert; `R1x4` sits at `33/50` dealt and the exact median `25/50` pert (`1,653` below the perturbed-cross mean `1,692.5`); `R3x4` (`19/50`, `24/50`) and `R1_R1_R3_R4` (`10–13/50`, `11–12/50`) sit below both null means.
   - **Word-order excess gate (`>= 19/20` AND exceeding `5` spot-checked `PERTURBED_CROSS` draws):** Failed on both spot-checked configs. On `R1x4`, real excess is `+81.0` (`1,653` vs `1,572.0`, `20/20`), whereas `3/5` perturbed crosses have a larger excess (`+168`, `+199`, `+114`) and `5/5` reach `19–20/20`. On `R1_R3_alt`, real excess is `+81.0` (`1,341` vs `1,260.0`, `20/20`), matched/beaten by perturbed crosses (`+107` at `20/20`, `+76` at `20/20`, `4/5` at `20/20`) — confirming the same Currier B 1-step cross-space seam (`-y qo-`) artifact documented in `I621` and `I622`.
   - **Whole-line reading (`even_run_pf`):** Only `2–6 / 1,216` (`0.16–0.49%`) complete held-out runs across all `4` configs (`6` on `R1x4` and `R1_R3_alt`, `3` on `R3x4`, `2` on `R1_R1_R3_R4`) vs `363 / 500` (`72.6%`) on the planted control.

## 3. Full Results Table (`prefix_free_currier_b.tsv`)

| Config | Rings | `n_rev4` | `n_pf_uniq` | Selected (`ZL_B` & `IT_B` identical) | `mean_k` | `ZL even_2w` (`%`) | `ZL dealt` (mean) | `ZL pert` (mean) | `ZL ord` (shuf) | `ZL run` | `ZL word` | `IT even_2w` (`dealt`/`pert`) | Core words admitted |
| :--- | :---: | ---: | ---: | :--- | ---: | ---: | ---: | ---: | :---: | ---: | ---: | :---: | :--- |
| `R1x4` | `1,1,1,1` | `19,156` | `18,110` | `follow/1/d=-1/h=310.9°` | `2.015` | `1,653` (`15.97%`) | `33/50` (`1,582.8`) | `25/50` (`1,692.5`) | `20/20` (`1,572.0`) | `6` | `6,216` | `1,521` (`33`/`25`) | `qokee, qokeedy, chedy, qokaiin, daiin` |
| `R3x4` | `3,3,3,3` | `177` | `148` | `fixed/0/d=-1/h=273.6°` | `1.588` | `973` (`9.40%`) | `19/50` (`1,345.8`) | `24/50` (`1,071.2`) | `20/20` (`835.8`) | `3` | `4,271` | `867` (`19`/`24`) | `daiin` |
| `R1_R3_alt` | `1,3,1,3` | `1,259` | `1,137` | `follow/3/d=+1/h=89.5°` | `1.515` | `1,341` (`12.96%`) | `34/50` (`1,291.8`) | `35/50` (`1,268.4`) | `20/20` (`1,260.0`) | `6` | `5,534` | `1,226` (`34`/`36`) | `chedy, daiin` |
| `R1_R1_R3_R4` | `1,1,3,4` | `97` | `81` | `fixed/0/d=+1/h=334.1°` | `1.853` | `684` (`6.61%`) | `13/50` (`879.4`) | `12/50` (`808.7`) | `20/20` (`631.5`) | `2` | `3,983` | `587` (`10`/`11`) | `shedy, chedy` |
| `PLANT_PF_REV` | `1,3,1,3` | `1,259` | `1,137` | `fixed/0/d=+1/h=1.8°` (exact) | `1.662` | `967/2,040` (`47.40%`) | `50/50` (`225.2`) | `50/50` (`215.5`) | `20/20` (`533.2`) | `363/500` | `1,630` | `run: 50/50` (`2.3`/`2.9`) | — |

Spot-5 `PERTURBED_CROSS` within-line word-order check (`real_2w / shuf_mean (rank)`):
- `R1x4`: `1,520/1,352 (20/20, +168)`; `1,875/1,676 (20/20, +199)`; `1,579/1,543 (19/20, +36)`; `1,981/1,921 (20/20, +60)`; `1,746/1,632 (20/20, +114)` — vs real `f57v` `+81.0`.
- `R1_R3_alt`: `1,391/1,341 (20/20, +50)`; `1,568/1,461 (20/20, +107)`; `1,238/1,231 (13/20, +7)`; `1,389/1,313 (20/20, +76)`; `1,172/1,114 (20/20, +58)` — vs real `f57v` `+81.0`.

## 4. Notes and Limits

- **Selection symmetry on `R1x4`:** In `I620` (`L = 2`) and `I621` (`12|34` `L = 2`), real `f57v` had `11–46×` fewer reversible candidate tables than dealt draws. At `L = 4`, `I622` showed `R1x4` is saturated (`19,156` real vs dealt median `19,188.5`, `51/100`), removing candidate-count asymmetry on `R1x4` — yet real `R1x4` still lands at the exact median of `PERTURBED_CROSS` (`25/50`, `1,653` vs `1,692.5`) and `33/50` of `DEALT_MATCHED`, even while admitting `5/6` core words (`qokee, qokeedy, chedy, qokaiin, daiin`) and `6,216` isolated `even` words. Variable-length prefix-free copying removes fixed-width word-length misalignment, raising `even_2word` from `3.61%` (`I622` `L = 3`) to `15.97%` (`R1x4`), but null wheels gain by the exact same amount.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication). Both select the identical setting on all `4` configs and give matching null ranks.
- **Scope limits:** Tests parameter-free minimal prefix-free (`1–4` sign) clockwise copies at drawn relative disc phase (`Delta = 0`), without silent gaps, word-boundary resets, hand-adjusted code lengths, item-bounded (`to_end`) reading, or dynamic per-word / per-line `Delta` relative disc turns.

## 5. Files

- [plan.md](plan.md) — blind pre-registration committed before code (`b184f9e7`).
- [pointer_turn_prefix_free.py](pointer_turn_prefix_free.py) — exact 64-table `uint64` bitpacked prefix-free DP search + controls (`260.1s`).
- [prefix_free_currier_b.tsv](prefix_free_currier_b.tsv) — machine-readable results table.
