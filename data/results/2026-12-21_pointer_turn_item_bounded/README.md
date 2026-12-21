# Item-Bounded (`to_end`, `from_start`, `head_tail`) Reversible Pink-Pointer Machine on Physical `f57v` (I624)

```toml
datum = "2026-12-21"
jmeno = "pointer_turn_item_bounded"
rodina = "neon"
co = "Directly calls box.wheel.angle_rings.load() (exact scanned 0.1-deg glyph centers on Rings 1-4, A=3600, Ring-2 4x17 letter middles, pink v pointers at 329.7/65.1/155.0/235.5 deg) to evaluate item-bounded pink-pointer reading that never crosses physical gaps between items on f57v — to_end (pointer to item end), from_start (item start to pointer), and head_tail (alternating from_start on even turns and to_end on odd turns) — across 6 pointer configs (2-pointer Half_R1_02, Half_R3_13, Half_R1_R3_01, Half_R1_R3_02; 4-pointer R1x4, R1_R3_alt) at Delta=0: (Part A) step-reversibility geometry vs 100x DEALT_MATCHED and 100x PERTURBED_CROSS; (Part B) out-of-sample Currier B prose evaluation (odd->even folios, ZL_B and IT_B) under both continuous cross-space pointer carry (even_2word_wb, even_2word_uniq, even_run_wb, 20x even_2word_ord + spot-5 perturbed crosses) and fixed corpus-wide word-start reset (even_word_reset, even_word_reset_uniq) vs 50x DEALT_MATCHED, 50x PERTURBED_CROSS, and two calibrated positive controls (PLANT_IB_CONT and PLANT_IB_RESET)."
otazka = "If the writer stops copying at the physical item boundaries drawn on f57v (to_end, from_start, or alternating head_tail), does drawn f57v yield a step-reversible pink-pointer machine that reads Currier B prose — continuously across word boundaries or with a fixed corpus-wide word-start reset — above length-matched dealt rings and perturbed crosses?"
mira = "Part A: step-reversible setting count n_rev across 28,800 (schedule, h) settings vs 100x DEALT_MATCHED and 100x PERTURBED_CROSS. Part B: odd-selected held-out even_2word_wb (primary continuous), even_2word_uniq, even_run_wb, 20x even_2word_ord (+ spot-5 PERTURBED_CROSS), and even_word_reset / even_word_reset_uniq (secondary fixed word-start reset) on ZL_B and IT_B vs 50x DEALT_MATCHED and 50x PERTURBED_CROSS."
nula = "100x (Part A) and 50x (Part B) DEALT_MATCHED (length-matched item permutations per ring keeping exact scanned 0.1-deg sign middles fixed) and PERTURBED_CROSS (real f57v rings with 4 uniform random arm angles; Half_* uses the corresponding 2 arms), with full exact odd-folio refitting across all unique reversible tables on every draw; plus 20x within-line word-order shuffles and calibrated positive controls PLANT_IB_CONT and PLANT_IB_RESET."
kontrola = "100% blind pre-registration (plan.md committed before code @ bb6eef1a, seed 20261221); zero parameter deviations. Directly calls box.wheel.angle_rings.load(). Built-in startup sanity checks passed 100%: (1) exact I622 to_end reproduction (Half_R1_02=211, R1x4=1); (2) 64-table uint64 bitpacked (seen1, seen2) DP matched deterministic scalar DP 100% on 508 pairs x 70 tables for both admissible and strictly unique counts in continuous and word-reset modes. Both calibrated positive controls (built on real Half_R1_R3_02/head_tail fixed/0/h=349.8 deg, unique_parse given p0 = 629/700 = 89.86%) passed every gate: PLANT_IB_CONT exact blind table recovery, even_2word_wb=1,112/2,263 (49.14%, u=915, 20/20 word-order vs 808.5, 50/50 dealt mean 159.6, 50/50 pert mean 240.0; uniq 50/50 both; even_run_wb=350/500 50/50 dealt 2.1 & 50/50 pert 13.7); PLANT_IB_RESET exact blind table + p0=0 recovery, even_word_reset=1,630/2,762 (59.02%, u=1,529, 50/50 dealt mean 441.3, 50/50 pert mean 578.5; uniq 50/50 both). ZL and IT are two transcriptions of the same sites (transcription independence, not independent replication). Limits: tests Delta=0 without silent gaps, multi-sign cross-item overlaps, per-word free start pointer, or dynamic per-word/line Delta turns."
skript = "data/results/2026-12-21_pointer_turn_item_bounded/pointer_turn_item_bounded.py"
verdikt = "refuted"
vysledek = "Both pre-registered hypotheses (H_item_bounded_cont and H_item_bounded_reset) are cleanly refuted (0/18 real config x mode rows pass either gate; both planted controls PLANT_IB_CONT and PLANT_IB_RESET pass 50/50 on both nulls with 350/500 whole runs and 59.0% word coverage). Geometrically (Part A, 100x nulls), only Half_R1_02 to_end sits at the dealt median (211 vs 200.5, 46/100), whereas from_start and head_tail tend below dealt (85 to 93 of 100, not decisive) on Half_R1_02 (60 [93/100] and 76 [92/100]) and Half_R3_13 (2 [93/100] and 8 [85/100]; shared openings are an untested candidate); 4-pointer item-bounded configs are nearly empty (R1x4: 1/2/0; R1_R3_alt: 0/0/0). On Currier B prose (Part B, odd->even, 50x nulls), the highest-scoring real rows are 2-pointer head_tail: Half_R1_R3_02 head_tail reaches 585/10,348 ZL_B 2-word pairs (5.65%, u=428, 1/1,216 whole run, 40/50 dealt 433.2, 48/50 pert 408.4; IT_B 504 40/50 & 46/50) and 1,991/11,564 reset words (17.22%, 38/50 dealt, 43/50 pert; core: daiin only), and Half_R1_02 head_tail reaches 569/10,348 (5.50%, 1/1,216 run, 36/50 dealt, 47/50 pert; IT_B 499 35/50 & 46/50) and 2,087/11,564 reset words (18.05%, 37/50 dealt, 45/50 pert; core: daiin only); all other rows stay at 0-4.44% 2-word pairs and 0-2/1,216 runs, Half_R1_02 to_end lands below/at null despite candidate-count symmetry (16/50 dealt & 29/50 pert continuous; 19/50 & 25/50 reset), and 20/20 word-order excesses (+74..+104) are matched by spot-5 perturbed crosses (up to +108/+138) via Currier B's 1-step seam."
fakta = ["I624"]
skripty = ["data/results/2026-12-21_pointer_turn_item_bounded/pointer_turn_item_bounded.py"]
soubory = ["plan.md", "item_bounded_geometry.tsv", "item_bounded_currier_b.tsv"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

Pre-registered blindly in [plan.md](plan.md) (`bb6eef1a`, seed `20261221`) before writing [pointer_turn_item_bounded.py](pointer_turn_item_bounded.py) and executed with zero parameter deviations. **Directly calls `box.wheel.angle_rings.load()`** (`A = 3,600` exact scanned `0.1°` glyph centers on Rings 1–4, Ring-2 `4 × 17` letter middles, and exact pink `v` pointers `PINK = (3297, 651, 1550, 2355)`). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

## 1. Startup Sanity Checks and Calibrated Positive Controls

1. **`I622` `to_end` reproduction:** `Half_R1_02 = 211`, `R1x4 = 1` (exact match).
2. **64-table `uint64` bitpacked `(seen1, seen2)` DP verification:** Matched deterministic scalar DP `100%` on `508` pairs × `70` tables for both `admissible` (`count >= 1`) and `strictly_unique` (`count == 1`), in both continuous and word-reset modes (`best_pair_adm = 38`).
3. **Positive controls (built on real `Half_R1_R3_02 / head_tail`, `fixed/0/h=349.8°`, `unique_parse` given `p0` = `629/700 = 89.86%`):**
   - **`PLANT_IB_CONT` — PASSED (`100%`):** Exact blind table recovery; `even_2word_wb = 1,112 / 2,263` (`49.14%`, `uniq = 915`), **`50/50`** vs `DEALT_MATCHED` (`159.6`) and **`50/50`** vs `PERTURBED_CROSS` (`240.0`) on both `adm` and `uniq`; `even_run_wb = 350 / 500` (`70.0%`, **`50/50`** dealt `2.1`, **`50/50`** pert `13.7`); `20/20` word-order shuffles (`1,112` vs `808.5`, `+303.5`).
   - **`PLANT_IB_RESET` — PASSED (`100%`):** Exact blind table + `p0 = 0` recovery; `even_word_reset = 1,630 / 2,762` (`59.02%`, `uniq = 1,529`), **`50/50`** vs `DEALT_MATCHED` (`441.3`) and **`50/50`** vs `PERTURBED_CROSS` (`578.5`) on both `adm` and `uniq`.

## 2. Pre-Registered Verdicts (`H_item_bounded_cont` & `H_item_bounded_reset`): **BOTH REFUTED (`0/18`)**

Reported strictly by the letter against the pre-registered `>= 49/50` gate on BOTH nulls in BOTH `ZL_B` and `IT_B`:
- **`H_item_bounded_cont` (`0/18` pass):** No `(config, mode)` clears `>= 49/50` on `DEALT_MATCHED` (max `40/50` on `Half_R1_R3_02 / head_tail`, `36/50` on `Half_R1_02 / head_tail`, all others `0–32/50`). Whole held-out runs stay at `0–2 / 1,216` (`0.00–0.16%`) across all `18` rows (vs `350/500` planted). On `R1x4 / from_start`, the `49/50` vs `PERTURBED_CROSS` rank is a degenerate zero-count artifact (`97/100` perturbed crosses have `0` reversible settings, mean `1.7` pairs, while real `R1x4` gets only `36/10,348 = 0.35%`, `16/50` vs dealt mean `124.6`, `0` runs, `4/20` word order). Spot-5 `PERTURBED_CROSS` draws match or exceed the real `20/20` word-order excess (`Half_R1_02 / head_tail` real `+87.9` vs perturbed up to `+108`; `Half_R1_R3_01 / head_tail` perturbed up to `+138`; `Half_R1_02 / to_end` real `+104.2` vs `5/5` perturbed at `20/20`, `+34..+92`).
- **`H_item_bounded_reset` (`0/18` pass):** No `(config, mode)` clears `>= 49/50` on `DEALT_MATCHED` (max `38–39/50` on `Half_R1_R3_02 / head_tail`, `34–38/50` on `Half_R1_02 / head_tail` and `Half_R1_R3_02 / to_end`, all others `1–29/50`). `R1x4 / from_start` `49–50/50` vs perturbed is the same degenerate `0`-table perturbed artifact (`604/11,564 = 5.22%`, `15/50` vs dealt mean `775.9`).

## 3. Part A: Item-Bounded Reversibility Geometry (`item_bounded_geometry.tsv`, `100×` Nulls)

| Config | Mode | Drawn `f57v` (`u`) | `DEALT > real` (`eq`) | `DEALT` `mean` / `med` (`max`) | `PERT > real` (`mean`) |
| :--- | :--- | ---: | ---: | ---: | ---: |
| `Half_R1_02` | `to_end` | `211` (`159`) | `46/100` (`1`) | `209.2` / `200.5` (`514`) | `8/100` (`163.1`) |
| `Half_R1_02` | `from_start` | `60` (`48`) | `93/100` (`0`) | `195.3` / `163.0` (`646`) | `21/100` (`49.2`) |
| `Half_R1_02` | `head_tail` | `76` (`61`) | `92/100` (`0`) | `151.5` / `141.5` (`291`) | `78/100` (`94.0`) |
| `Half_R3_13` | `to_end` | `13` (`5`) | `86/100` (`0`) | `124.4` / `101.5` (`744`) | `27/100` (`13.2`) |
| `Half_R3_13` | `from_start` | `2` (`1`) | `93/100` (`4`) | `55.6` / `43.0` (`303`) | `70/100` (`10.3`) |
| `Half_R3_13` | `head_tail` | `8` (`5`) | `85/100` (`1`) | `46.2` / `34.0` (`232`) | `44/100` (`11.7`) |
| `Half_R1_R3_01` | `to_end` | `35` (`24`) | `78/100` (`0`) | `74.4` / `67.5` (`203`) | `50/100` (`38.7`) |
| `Half_R1_R3_01` | `from_start` | `50` (`37`) | `46/100` (`1`) | `53.4` / `45.5` (`211`) | `2/100` (`21.5`) |
| `Half_R1_R3_01` | `head_tail` | `35` (`26`) | `68/100` (`1`) | `62.7` / `51.5` (`386`) | `11/100` (`21.5`) |
| `Half_R1_R3_02` | `to_end` | `51` (`42`) | `74/100` (`1`) | `98.0` / `83.5` (`335`) | `28/100` (`42.3`) |
| `Half_R1_R3_02` | `from_start` | `24` (`18`) | `70/100` (`1`) | `52.5` / `41.0` (`228`) | `25/100` (`19.7`) |
| `Half_R1_R3_02` | `head_tail` | `15` (`11`) | `86/100` (`2`) | `65.8` / `56.0` (`238`) | `59/100` (`19.0`) |
| `R1x4` | `to_end` / `from_start` / `head_tail` | `1` / `2` / `0` | `64` / `55` / `49` | `6.6` / `12.2` / `3.2` | `33` / `3` / `9` |
| `R1_R3_alt` | `to_end` / `from_start` / `head_tail` | `0` / `0` / `0` | `17` / `15` / `13` | `0.5` / `0.4` / `0.4` | `5` / `0` / `1` |

This narrows `I622`'s `to_end` observation: stopping at item endings puts `Half_R1_02` at the dealt median (`211` vs `200.5`, `46/100`), whereas `from_start` (`60`, `93/100`) and `head_tail` (`76`, `92/100`) — along with `Half_R3_13` (`85–93/100`) — tend below dealt (not decisive; shared opening heads on drawn Ring-1 and Ring-3 items are an untested candidate).

## 4. Part B: Currier B Prose Summary (`item_bounded_currier_b.tsv`, `50×` Nulls)

`ZL_B` `even_2w = 10,348`, `even_w = 11,564`, `even_run = 1,216`; `IT_B` `even_2w = 10,154`, `even_w = 11,369`, `even_run = 1,215` (all `14` active rows plus `4` zero-setting rows; full table in `item_bounded_currier_b.tsv`):

| Config | Mode | `n_rev` (`u`) | `ZL even_2w` (`%`, `u`) | `ZL run` | `ZL 2w` `dealt`/`pert` | `IT 2w` `dealt`/`pert` | `ZL reset_w` (`%`, `u`) | `ZL reset` `dealt`/`pert` | `IT reset` `dealt`/`pert` | Core (`reset`) |
| :--- | :--- | ---: | ---: | ---: | :---: | :---: | ---: | :---: | :---: | :--- |
| `Half_R1_02` | `to_end` | `211` (`159`) | `459` (`4.44%`, `314`) | `1` | `16`/`29` | `15`/`24` | `1,766` (`15.27%`, `1,693`) | `19`/`25` | `16`/`22` | `daiin` |
| `Half_R1_02` | `from_start` | `60` (`48`) | `170` (`1.64%`, `170`) | `0` | `5`/`8` | `4`/`6` | `1,103` (`9.54%`, `867`) | `2`/`8` | `2`/`8` | — |
| `Half_R1_02` | `head_tail` | `76` (`61`) | `569` (`5.50%`, `331`) | `1` | `36`/`47` | `35`/`46` | `2,087` (`18.05%`, `1,837`) | `37`/`45` | `34`/`43` | `daiin` |
| `Half_R3_13` | `to_end` | `13` (`5`) | `319` (`3.08%`, `255`) | `0` | `25`/`34` | `26`/`34` | `1,563` (`13.52%`, `1,414`) | `29`/`35` | `29`/`35` | `daiin` |
| `Half_R3_13` | `from_start` | `2` (`1`) | `0` (`0.00%`, `0`) | `0` | `0`/`0` | `0`/`0` | `64` (`0.55%`, `63`) | `4`/`12` | `4`/`12` | — |
| `Half_R3_13` | `head_tail` | `8` (`5`) | `141` (`1.36%`, `95`) | `2` | `3`/`22` | `3`/`22` | `1,233` (`10.66%`, `1,163`) | `8`/`19` | `7`/`19` | `daiin` |
| `Half_R1_R3_01` | `to_end` | `35` (`24`) | `283` (`2.73%`, `170`) | `0` | `3`/`6` | `3`/`3` | `1,208` (`10.45%`, `1,206`) | `2`/`1` | `1`/`1` | `daiin` |
| `Half_R1_R3_01` | `from_start` | `50` (`37`) | `186` (`1.80%`, `178`) | `0` | `4`/`19` | `5`/`19` | `1,365` (`11.80%`, `1,360`) | `14`/`36` | `11`/`32` | `chedy` |
| `Half_R1_R3_01` | `head_tail` | `35` (`26`) | `351` (`3.39%`, `255`) | `1` | `19`/`17` | `17`/`19` | `1,569` (`13.57%`, `1,418`) | `17`/`14` | `17`/`14` | `daiin` |
| `Half_R1_R3_02` | `to_end` | `51` (`42`) | `449` (`4.34%`, `327`) | `1` | `32`/`42` | `31`/`40` | `1,831` (`15.83%`, `1,772`) | `38`/`44` | `34`/`42` | — |
| `Half_R1_R3_02` | `from_start` | `24` (`18`) | `355` (`3.43%`, `219`) | `0` | `24`/`45` | `25`/`45` | `1,588` (`13.73%`, `1,238`) | `24`/`45` | `24`/`49` | `qokee, qokeedy` |
| `Half_R1_R3_02` | `head_tail` | `15` (`11`) | `585` (`5.65%`, `428`) | `1` | `40`/`48` | `40`/`46` | `1,991` (`17.22%`, `1,889`) | `38`/`43` | `39`/`41` | `daiin` |
| `R1x4` | `to_end` | `1` (`1`) | `178` (`1.72%`, `109`) | `1` | `10`/`34` | `11`/`34` | `927` (`8.02%`, `921`) | `8`/`34` | `8`/`34` | — |
| `R1x4` | `from_start` | `2` (`2`) | `36` (`0.35%`, `12`) | `0` | `16`/`49`* | `16`/`49`* | `604` (`5.22%`, `604`) | `15`/`50`* | `15`/`49`* | — |
| `PLANT_IB_CONT` / `RESET` | `head_tail` | `15` (`11`) | `1,112/2,263` (`49.14%`) | `350/500` | `50`/`50` | `u:50/50` | `1,630/2,762` (`59.02%`) | `50`/`50` | `u:50/50` | — |

\* Degenerate perturbed-cross zero-table artifact: `97/100` perturbed crosses have `0` reversible settings on `R1x4 / from_start` (mean `1.7` pairs, `11.4` reset words), while real `R1x4 / from_start` sits at `15–16/50` vs dealt (`0.35%` 2-word pairs, `0` runs, `4/20` word order).

## 5. Notes and Limits

- **Selection asymmetry note:** On `Half_R1_02 / to_end`, real `f57v` and dealt draws have matching candidate counts (`211` vs `209.2` mean), and real `f57v` sits below dealt (`16/50` continuous, `19/50` reset) and at/near the perturbed-cross median (`29/50`, `25/50`). On `Half_R1_R3_02 / head_tail` and `Half_R1_02 / head_tail`, dealt draws have `2–4×` more candidate tables (`65.8` vs `15`, `151.5` vs `76`), slightly disfavoring the real wheel against dealt; even against `PERTURBED_CROSS` (where candidate counts are nearly matched: `19.0` vs `15` and `94.0` vs `76`), neither passes `49/50`, both achieve only `1/1,216` whole held-out runs (`0.08%`), `5.5–5.65%` 2-word pairs, `17.2–18.0%` reset words, and admit only `1/6` core words (`daiin`, blocking `qokee`, `qokeedy`, `shedy`, `chedy`, `qokaiin`).
- **Scope limits:** Tests pure item-bounded copying (`to_end`, `from_start`, `head_tail`) at drawn relative disc phase (`Delta = 0`) without silent gaps, multi-sign cross-item overlaps, per-word free start pointers, hand-tuned tables, or dynamic per-word / per-line `Delta` relative disc turns.

## 6. Files

- [plan.md](plan.md) — blind pre-registration committed before code (`bb6eef1a`).
- [pointer_turn_item_bounded.py](pointer_turn_item_bounded.py) — exact 64-table `uint64` bitpacked `(seen1, seen2)` DP + controls (`75.0s`).
- [item_bounded_geometry.tsv](item_bounded_geometry.tsv) — Part A `100×` null reversibility geometry table.
- [item_bounded_currier_b.tsv](item_bounded_currier_b.tsv) — Part B `50×` null Currier B + planted controls table.
