# Dynamic Two-Disc (`12|34`) Relative Rotation (`Delta` per Folio, Paragraph, and Line) in Reversible Pink-Pointer Reading on Physical `f57v` (I625)

```toml
datum = "2026-12-21"
jmeno = "pointer_turn_dynamic_delta"
rodina = "neon"
co = "Directly calls box.wheel.angle_rings.load() (exact scanned 0.1-deg glyph centers on Rings 1-4, A=3600, Ring-2 4x17 letter middles, pink v pointers at 329.7/65.1/155.0/235.5 deg) and exact 12|34 algebraic factorization across all 103,680,000 (schedule, h_out, Delta) two-disc settings on R1_R3_alt (1,3,1,3) and R1_R3_pair (1,1,3,3) to test whether rotating the inner disc (Ring 3) to a fresh reversible angle Delta per folio, per paragraph, or per line reads Currier B prose: (Part 1, L=2) per-folio and per-paragraph dynamic Delta with strict alternating-line split A (select Delta_u*) -> split B (blind held-out 2-word pairs on odd->even folios, ZL_B and IT_B) vs 50x DEALT_MATCHED, 50x PERTURBED_CROSS, and 20x UNIT_DELTA_SHUF; (Part 2, L=2 and L=3) exact per-line dynamic Delta complete whole-run decoding (even_run_any_delta on 1,216 ZL_B / 1,215 IT_B runs) vs 50x DEALT_MATCHED, 50x PERTURBED_CROSS, and 20x within-line word-order shuffles (+ spot-5 perturbed crosses); plus three calibrated positive controls (PLANT_FOLIO_DELTA, PLANT_LINE_DELTA_L2, PLANT_LINE_DELTA_L3)."
otazka = "Does letting the inner disc (Ring 3) turn to a fresh reversible relative angle Delta per folio, per paragraph, or per line (with one fixed corpus-wide outer-disc setting on Ring 1) turn the 12|34 two-disc pink-pointer machine at L=2 or L=3 into a Currier B reader above length-matched dealt rings, perturbed crosses, and key/order shuffles?"
mira = "Part 1 (L=2): odd-folio-selected outer-disc (schedule, h_out, d) evaluated on held-out even-folio split B consecutive 2-word pairs under each unit's split-A-fitted Delta_u* (even_B_2w) vs 50x DEALT_MATCHED, 50x PERTURBED_CROSS, and 20x UNIT_DELTA_SHUF. Part 2 (L=2, L=3): odd-folio-selected outer-disc setting evaluated on complete held-out even runs decodable by at least one reversible Delta_line (even_run_any_delta) vs 50x DEALT_MATCHED, 50x PERTURBED_CROSS, and 20x even_run_ord (+ spot-5 PERTURBED_CROSS)."
nula = "50x DEALT_MATCHED (length-matched item permutations per ring keeping exact scanned 0.1-deg sign middles fixed) and 50x PERTURBED_CROSS (real f57v rings with 4 uniform random arm angles) with full exact refitting of global outer-disc settings and all per-unit/per-line Delta angles on every draw; plus 20x UNIT_DELTA_SHUF (permuting fitted Delta_u* across even units), 20x within-line word-order shuffles, and three calibrated positive controls."
kontrola = "100% blind pre-registration (plan.md committed before code @ 7e4a9fc6, seed 20261221); zero parameter deviations. Directly calls box.wheel.angle_rings.load(). Built-in startup sanity checks passed 100%: (1) exact I621 L=2 half counts (Half_R1_02=168, Half_R3_13=155, Half_R1_01=173, Half_R3_23=62) and I622 L=3 half counts (10,351 / 1,134); (2) exact factorization out_ok & any_in_ok matched an explicit unfactored (h_out, h_in) loop 100% (0 discrepancies on 94 even-length lines, 17 out x 49 in tables). All three calibrated positive controls passed every gate 50/50 on both nulls and 20/20 on shuffles with exact blind recovery: PLANT_FOLIO_DELTA (L=2, R1_R3_alt, fixed/0/d=+1/h=1.5 deg) even_B_2w=312/617 (50.57%, shuf 20/20 vs 138.2, 50/50 dealt 22.9, 50/50 pert 55.1); PLANT_LINE_DELTA_L2 even_run=351/500 (ord 20/20 vs 61.2, 50/50 dealt 0.5, 50/50 pert 9.8); PLANT_LINE_DELTA_L3 even_run=350/500 (ord 20/20 vs 50.2, 50/50 dealt 0.0, 50/50 pert 14.7). ZL and IT are two transcriptions of the same sites (transcription independence, not independent replication). Limits: tests fixed L=2 (unit/line) and L=3 (line) clockwise copies on Ring 1 + Ring 3 without silent gaps, word resets, or variable-length prefix-free / item-bounded codebooks at dynamic Delta."
skript = "data/results/2026-12-21_pointer_turn_dynamic_delta/pointer_turn_dynamic_delta.py"
verdikt = "refuted"
vysledek = "Both pre-registered hypotheses (H_dynamic_delta_unit for per-folio/per-paragraph L=2 and H_dynamic_delta_line for per-line L=2 & L=3 across all 103,680,000 two-disc settings) are cleanly refuted (0/4 pass in Part 1, 0/4 pass in Part 2; all 3 calibrated positive controls pass 50/50 on both nulls and 20/20 on key/order shuffles with 350-351/500 whole runs). In Part 1 (even split B 2-word pairs), real f57v stays at 1.48-2.26% and inside both nulls on all 4 rows: R1_R3_alt folio 101/5,079 (1.99%, shuf 15/20, 22/50 dealt, 20/50 pert; IT 89 18/20, 25/50, 20/50), R1_R3_alt paragraph 70/4,716 (1.48%, 6/20, 4/50, 0/50; IT 53 0/20, 4/50, 0/50), R1_R3_pair folio 115/5,079 (2.26%, n_in=2, shuf 20/20 ZL / 19/20 IT [untested candidate: folio register drift I112], yet 34/50 dealt & 41/50 pert; IT 96 32/50 & 38/50), R1_R3_pair paragraph 105/4,716 (n_in=1, 19/50 dealt, 29/50 pert). In Part 2 (per-line dynamic Delta), even allowing any reversible inner-disc angle Delta_line on every individual line yields only 1/1,216 complete held-out runs at L=2 (R1_R3_alt 0/50 dealt 1.1, 5/50 pert 1.0, ord 0/20; R1_R3_pair 2/50 dealt, 2/50 pert, ord 0/20) and 0/1,216 complete runs at L=3 despite up to 151 reversible inner-disc angles per schedule (IT_B identical: 1/1,215 at L=2, 0/1,215 at L=3)."
fakta = ["I625"]
skripty = ["data/results/2026-12-21_pointer_turn_dynamic_delta/pointer_turn_dynamic_delta.py"]
soubory = ["plan.md", "dynamic_delta_unit.tsv", "dynamic_delta_line.tsv"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

Pre-registered blindly in [plan.md](plan.md) (`7e4a9fc6`, seed `20261221`) before writing [pointer_turn_dynamic_delta.py](pointer_turn_dynamic_delta.py) and executed with zero parameter deviations. **Directly calls `box.wheel.angle_rings.load()`** (`A = 3,600` exact scanned `0.1°` glyph centers on Rings 1–4, Ring-2 `4 × 17` letter middles, and exact pink `v` pointers `PINK = (3297, 651, 1550, 2355)`). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

## 1. Startup Sanity Checks and Calibrated Positive Controls

1. **Exact `I621` `L = 2` and `I622` `L = 3` half-counts:** `Half_R1_02 = 168`, `Half_R3_13 = 155`, `Half_R1_01 = 173`, `Half_R3_23 = 62` (`L = 2`); `Half_R1_02 = 10,351`, `Half_R3_13 = 1,134` (`L = 3`) — exact match.
2. **Exact factorization equivalence:** `out_ok & any_in_ok` matched an explicit unfactored loop over all `(h_out, h_in)` pairs with `0` discrepancies on `94` even-length lines (`17` out × `49` in tables).
3. **All three calibrated positive controls (`R1_R3_alt`) — PASSED (`100%`):**
   - **`PLANT_FOLIO_DELTA` (`L = 2`, `fixed/0/d=+1/h=1.5°`, `30` odd + `30` even folios, fresh random `Delta_f` per folio):** exact blind recovery (`exact = True`), held-out `even_B_2w = 312 / 617` (`50.57%`), **`20/20`** `UNIT_DELTA_SHUF` (`312` vs `138.2`), **`50/50`** `DEALT_MATCHED` (`22.9`), **`50/50`** `PERTURBED_CROSS` (`55.1`).
   - **`PLANT_LINE_DELTA_L2` (`fixed/0/d=+1/h=1.5°`, fresh random `Delta_line` per line):** exact blind recovery (`exact = True`), **`even_run = 351 / 500`** (`70.2%`), **`20/20`** `even_run_ord` (`351` vs `61.2`), **`50/50`** `DEALT_MATCHED` (`0.5`), **`50/50`** `PERTURBED_CROSS` (`9.8`).
   - **`PLANT_LINE_DELTA_L3` (`fixed/0/d=+1/h=0.5°`, fresh random `Delta_line` per line):** exact blind recovery (`exact = True`), **`even_run = 350 / 500`** (`70.0%`), **`20/20`** `even_run_ord` (`350` vs `50.2`), **`50/50`** `DEALT_MATCHED` (`0.0`), **`50/50`** `PERTURBED_CROSS` (`14.7`).

## 2. Pre-Registered Verdicts (`H_dynamic_delta_unit` & `H_dynamic_delta_line`): **BOTH REFUTED (`0/4` & `0/4`)**

Reported strictly by the letter against the pre-registered `>= 49/50` gate on BOTH nulls in BOTH `ZL_B` and `IT_B`:
- **`H_dynamic_delta_unit` (`per-folio` & `per-paragraph` `L = 2`) — REFUTED (`0/4`):** No row approaches `49/50` on either null (max `34/50` dealt and `41/50` pert on `R1_R3_pair / folio`, `IT_B` `32/50` & `38/50`), and held-out `split B` coverage stays at `1.48–2.26%` (vs `50.57%` planted). On `R1_R3_pair / folio`, `UNIT_DELTA_SHUF` reaches `20/20` (`ZL_B`: `115` vs `106.2`, `n_in = 2`) and `19/20` (`IT_B`: `96` vs `90.0`), splitting folios between two inner settings (untested candidate: folio-level vocabulary/register drift as in `I112`), while remaining well inside both wheel nulls (`34/50` dealt, `41/50` pert).
- **`H_dynamic_delta_line` (`per-line` whole-run `L = 2` & `L = 3`, all `103.68M` settings) — REFUTED (`0/4`):** Even when the inner disc (`Ring 3`) is allowed to take ANY of its reversible angles on every individual line (`14–16` angles per schedule at `L = 2`; `28–151` angles per schedule at `L = 3`), real `f57v` decodes only **`1 / 1,216`** complete held-out runs at `L = 2` (`0–5/50` vs nulls, `0/20` word order, identical to null mean `1.0–1.1`) and **`0 / 1,216`** complete runs at `L = 3` (`IT_B` identical: `1/1,215` at `L = 2`, `0/1,215` at `L = 3`), against `350–351 / 500` on the planted controls.

## 3. Part 1 Table: Per-Folio & Per-Paragraph Dynamic `Delta` (`dynamic_delta_unit.tsv`, `L = 2`)

| Config | Unit | `ZL_B` selected (`n_in`, used) | `ZL even_B_2w` (`%`) | `ZL shuf` (mean) | `ZL dealt` (mean) | `ZL pert` (mean) | `IT even_B_2w` (`shuf`, `dealt`/`pert`) |
| :--- | :--- | :--- | ---: | :---: | :---: | :---: | :---: |
| `R1_R3_alt` | `folio` | `follow/1/d=-1/h=284.0°` (`16`, `5`) | `101/5,079` (`1.99%`) | `15/20` (`97.2`) | `22/50` (`104.5`) | `20/50` (`111.7`) | `89` (`18/20`, `25`/`20`) |
| `R1_R3_alt` | `paragraph` | `follow/1/d=-1/h=284.0°` (`16`, `11`) | `70/4,716` (`1.48%`) | `6/20` (`70.9`) | `4/50` (`100.9`) | `0/50` (`113.0`) | `53` (`0/20`, `4`/`0`) |
| `R1_R3_pair` | `folio` | `follow/0/d=-1/h=280.2°` (`2`, `2`) | `115/5,079` (`2.26%`) | `20/20` (`106.2`) | `34/50` (`103.9`) | `41/50` (`99.6`) | `96` (`19/20`, `32`/`38`) |
| `R1_R3_pair` | `paragraph` | `fixed/1/d=+1/h=278.9°` (`1`, `1`) | `105/4,716` (`2.23%`) | `0/20` (`105.0`) | `19/50` (`110.8`) | `29/50` (`101.5`) | `92` (`0/20`, `27`/`33`) |
| `PLANT_FOLIO_DELTA` | `folio` | `fixed/0/d=+1/h=1.5°` (exact; `49`, `19`) | `312/617` (`50.57%`) | `20/20` (`138.2`) | `50/50` (`22.9`) | `50/50` (`55.1`) | — |

## 4. Part 2 Table: Per-Line Dynamic `Delta` Whole-Run Decoding (`dynamic_delta_line.tsv`, All `103.68M` Settings)

| Config | `L` | `ZL_B` selected (`n_in`) | `ZL even_run` (`2w`) | `ZL ord` (mean) | `ZL dealt` (mean) | `ZL pert` (mean) | `IT even_run` (`ord`, `dealt`/`pert`) |
| :--- | :---: | :--- | ---: | :---: | :---: | :---: | :---: |
| `R1_R3_alt` | `2` | `follow/1/d=-1/h=283.7°` (`16`) | `1/1,216` (`397`) | `0/20` (`1.0`) | `0/50` (`1.1`) | `5/50` (`1.0`) | `1/1,215` (`0/20`, `1`/`3`) |
| `R1_R3_alt` | `3` | `follow/1/d=+1/h=332.0°` (`151`) | `0/1,216` (`94`) | `0/20` (`0.0`) | `0/50` (`0.0`) | `0/50` (`0.0`) | `0/1,215` (`0/20`, `0`/`0`) |
| `R1_R3_pair` | `2` | `fixed/0/d=-1/h=105.9°` (`14`) | `1/1,216` (`352`) | `0/20` (`1.0`) | `2/50` (`1.0`) | `2/50` (`1.0`) | `1/1,215` (`0/20`, `4`/`5`) |
| `R1_R3_pair` | `3` | `follow/0/d=-1/h=243.1°` (`28`) | `0/1,216` (`83`) | `0/20` (`0.0`) | `0/50` (`0.0`) | `0/50` (`0.0`) | `0/1,215` (`0/20`, `0`/`0`) |
| `PLANT_LINE_DELTA_L2` | `2` | `fixed/0/d=+1/h=1.5°` (exact; `49`) | `351/500` (`1,067`) | `20/20` (`61.2`) | `50/50` (`0.5`) | `50/50` (`9.8`) | — |
| `PLANT_LINE_DELTA_L3` | `3` | `fixed/0/d=+1/h=0.5°` (exact; `216`) | `350/500` (`1,055`) | `20/20` (`50.2`) | `50/50` (`0.0`) | `50/50` (`14.7`) | — |

## 5. Notes and Limits

- **Candidate-count transparency:** As shown in `I621` and `I622`, `Half_R3_13` sits right at the dealt median (`155` vs `155.0` at `L = 2`; `1,134` vs `54/100` at `L = 3`), whereas `Half_R1_02` has fewer `L = 2` outer candidates (`168` vs dealt mean `1,530`). Even with `151` reversible inner-disc `Delta_line` positions available on every single line at `L = 3` (where `Half_R1_02` has `10,351` outer candidates), real `f57v` decodes `0/1,216` complete runs — ruling out candidate-count asymmetry as an explanation for the failure.
- **Scope limits:** Closes dynamic per-folio, per-paragraph, and per-line `Delta` turns for fixed `L = 2` and `L = 3` reversible pink-pointer copies on `12|34` (`R1 + R3`). Does not test dynamic `Delta` combined with variable-length prefix-free / item-bounded codebooks, silent gaps, word-boundary resets, or non-pink-pointer procedures.

## 6. Files

- [plan.md](plan.md) — blind pre-registration committed before code (`7e4a9fc6`).
- [pointer_turn_dynamic_delta.py](pointer_turn_dynamic_delta.py) — exact `12|34` factored search + `50×` nulls + `3` planted controls (`332.9s`).
- [dynamic_delta_unit.tsv](dynamic_delta_unit.tsv) — Part 1 per-folio & per-paragraph dynamic `Delta` table.
- [dynamic_delta_line.tsv](dynamic_delta_line.tsv) — Part 2 per-line dynamic `Delta` whole-run table.
