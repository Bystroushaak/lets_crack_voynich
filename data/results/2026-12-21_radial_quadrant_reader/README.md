# Direct Radial 4-Quadrant Reading (`+M[q, x] + offset`, Without Pink Pointers) on Physical `f57v` (I626)

```toml
datum = "2026-12-21"
jmeno = "radial_quadrant_reader"
rodina = "neon"
co = "Directly calls box.wheel.angle_rings.load() (exact scanned 0.1-deg glyph centers on Rings 1-4, A=3600, Ring-2 4x17 letter middles M) without using the pink v angles as reading pointers: tests direct radial 4-quadrant reading (contact = (M[q, x] + offset) mod 3600, positive +M orientation, advancing q -> (q + d) mod 4) across all 3,600 rigid 0.1-deg rotations of Ring 2 against Rings 1 and 3 on 4 ring assignments (R1_rad, R3_rad, R1_R3_alt_rad, R1_R3_pair_rad): (Part A, 100x nulls) reversibility counts at L=2, L=3, L=4, to_end, min_pf_len, and collision counts at the drawn wheel position offset=0 deg (+-2 deg window) vs 100x DEALT_MATCHED and 100x SHIFTED_QUADRANTS; (Part B, 50x nulls) exact out-of-sample Currier B prose evaluation (odd->even folios, ZL_B and IT_B) over all unique reversible L=2, L=3, and minimal prefix-free (PF, 1-4 sign) tables vs 50x DEALT_MATCHED, 50x SHIFTED_QUADRANTS, 20x within-line word-order shuffles (+ spot-5 SHIFTED_QUADRANTS), and calibrated positive control PLANT_RAD_PF (RT=8,000 spaceless)."
otazka = "Stepping outside the closed pink-pointer family (I620-I625), does direct radial 4-quadrant reading above/below Ring-2 letters (+M[q, x] + offset, pink v marks serving only as quadrant separators) yield higher reversibility at drawn offset=0 deg or any rigid rotation, or read continuous Currier B prose above length-matched dealt rings and independently shifted quadrants?"
mira = "Part A: reversible setting counts n_rev across 3,600 offsets for L=2, L=3, L=4, to_end, min_pf_len, and drawn offset=0 deg (+-2 deg) missing-output counts vs 100x DEALT_MATCHED and 100x SHIFTED_QUADRANTS. Part B: odd-selected held-out even_2word, even_run, even_word, core words, and 20x even_2word_ord (+ spot-5 SHIFTED_QUADRANTS) on ZL_B and IT_B vs 50x DEALT_MATCHED and 50x SHIFTED_QUADRANTS."
nula = "100x (Part A) and 50x (Part B) DEALT_MATCHED (length-matched item permutations per ring keeping exact scanned 0.1-deg sign middles fixed) and SHIFTED_QUADRANTS (real f57v rings and intra-quadrant Ring-2 spacing with 4 uniform random independent quadrant shifts), with full exact odd_2word refitting on every draw in Part B; plus 20x within-line word-order shuffles and calibrated positive control PLANT_RAD_PF (8,000 spaceless round-trip)."
kontrola = "100% blind pre-registration (plan.md committed before code @ 6e9e518d, seed 20261221); zero parameter deviations. Directly calls box.wheel.angle_rings.load(). Built-in startup sanity checks passed 100%: (1) +M contacts verified >85% distinct from -M contacts on R1 and R3; (2) 64-table uint64 bitpacked scorer matched deterministic scalar decoder 100% on 500 pairs x 70 tables for both L3 (best=15) and PF (best=137). Positive control note: PLANT_RAD_L2 could not be instantiated on real f57v because 0/3,600 real L=2 reversible settings exist on any of the 4 configs (refuting L=2 purely geometrically before text evaluation); PLANT_RAD_PF (R1_R3_alt_rad, off=87.5 deg, RT=8,000 spaceless) passed every gate 100%: exact blind recovery, even_2w=1,084/2,252 (48.13%, ord 20/20 vs 698.8, 50/50 dealt 217.4, 50/50 shift 215.7) and even_run=351/500 (50/50 dealt 1.2, 50/50 shift 1.7). ZL and IT are two transcriptions of the same sites (transcription independence, not independent replication). Limits: covers only a rigid single offset between Ring 2 and the output ring, clockwise copying of 2, 3, or minimal prefix-free 1-4 signs from the ray, and cyclic quadrant alternation; does not cover other copy rules from the ray, silent gaps, word resets, independent inner-disc rotation Delta, or non-cyclic quadrant selection."
skript = "data/results/2026-12-21_radial_quadrant_reader/radial_quadrant_reader.py"
verdikt = "refuted"
vysledek = "Direct radial 4-quadrant reading (+M[q, x] + offset, without pink pointers) on physical f57v is cleanly refuted across all 4 ring configs and all 3 readout widths (0/12 pass H_radial_quadrant; PLANT_RAD_PF passes 50/50 on both nulls and 20/20 word order with 351/500 whole runs). Geometrically (Part A, 100x nulls), 0/3,600 reversible settings exist anywhere for L=2 or to_end on any config (0/3,600 on R3_rad even at L=3 and L=4), the drawn wheel position offset=0 deg has 8-14 missing outputs at L=2 (4-9 within +-2 deg) and 3-6 at L=4 on all R3-involving configs, and R1_rad reproduces the same Ring-1 collision deficit seen under -M in I622 (L=3: 304 vs 97/100 dealt higher mean 921.0 and 97/100 shifted higher mean 402.5; min_pf_len 1.647 vs 98/100 dealt shorter mean 1.571; L=4 saturates at 2,280/3,600, 43/100 dealt). On Currier B prose (Part B, odd->even, 50x nulls), all 6 active rows fail: R1_rad PF (2,280 rev, saturated) reaches 1,275/10,348 ZL_B 2-word pairs (12.32%, 8/1,216 runs, 41/50 dealt but only 16/50 SHIFTED_QUADRANTS mean 1,375.2; IT 1,144 41/50 & 18/50; word-order +67.6 beaten by 5/5 spot-5 shifted quadrants +78..+144); R1_R3_pair_rad PF 892 (ord 18/20 ZL, 12/20 IT, 6 runs, 45/50 & 35/50); R1_R3_alt_rad PF 621 (18/50 & 20/50, 5 runs); and all three active L=3 rows stay at 0.21-0.39% 2-word pairs and 0/1,216 whole runs (R1_R3_pair_rad L=3 34 pairs hits 50/50 dealt in ZL but 47/50 shift, 43/45 in IT, 0 runs, and +19.5 ord beaten by spot-5 shift +24)."
fakta = ["I626"]
skripty = ["data/results/2026-12-21_radial_quadrant_reader/radial_quadrant_reader.py"]
soubory = ["plan.md", "radial_geometry.tsv", "radial_currier_b.tsv"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

Pre-registered blindly in [plan.md](plan.md) (`6e9e518d`, seed `20261221`) before writing [radial_quadrant_reader.py](radial_quadrant_reader.py) and executed with zero parameter deviations. **Directly calls `box.wheel.angle_rings.load()`** (`A = 3,600` exact scanned `0.1°` glyph centers on Rings 1–4 and Ring-2 `4 × 17` letter middles `M`, without using pink `v` angles as reading pointers). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

## 1. Startup Sanity Checks and Calibrated Positive Control

1. **`+M` vs `-M` orientation check:** Direct radial `+M[q, x]` contacts verified `> 85%` distinct from mirror `-M[q, x]` contacts (`I620`–`I625`) on both Ring 1 and Ring 3.
2. **64-table `uint64` bitpacked DP verification:** Matched deterministic scalar decoder `100%` on `500` `ZL_B` 2-word pairs × `70` tables for both `L3` (`best = 15`) and `PF` (`best = 137`).
3. **Positive control:**
   - **`PLANT_RAD_L2`:** Not instantiated on real `f57v` because `0 / 3,600` real `L = 2` reversible settings exist on any of the `4` configs (`L = 2` is refuted geometrically before text evaluation).
   - **`PLANT_RAD_PF` (`R1_R3_alt_rad`, `off = 87.5°`, `RT = 8,000` spaceless) — PASSED (`100%`):** Exact blind recovery (`off = 87.5° / d = +1`); held-out `even_2w = 1,084 / 2,252` (`48.13%`, `20/20` word order vs `698.8`, **`50/50`** `DEALT_MATCHED` `217.4`, **`50/50`** `SHIFTED_QUADRANTS` `215.7`); held-out `even_run = 351 / 500` (`70.2%`, **`50/50`** dealt `1.2`, **`50/50`** shift `1.7`).

## 2. Pre-Registered Verdict (`H_radial_quadrant`): **REFUTED (`0/12`)**

Reported strictly by the letter against the pre-registered `>= 49/50` gate on BOTH nulls in BOTH `ZL_B` and `IT_B` plus word-order excess exceeding spot-5 `SHIFTED_QUADRANTS`:
- **`6/12` rows have `0 / 3,600` reversible settings:** All four `L = 2` rows (`R1_rad`, `R3_rad`, `R1_R3_alt_rad`, `R1_R3_pair_rad`) plus `R3_rad / L3` and `R3_rad / PF`.
- **`6/12` active rows — `0/6` pass:**
  - **`R1_rad / PF`** (`rev = 2,280`, saturated candidate count): `ZL_B` `1,275 / 10,348` (`12.32%`, `8/1,216` runs, `41/50` dealt `1,085.2`, **`16/50` `SHIFTED_QUADRANTS` `1,375.2`**; `IT_B` `1,144`, `41/50` & `18/50`); word-order excess `+67.6` (`20/20`) is beaten by **`5/5`** spot-checked `SHIFTED_QUADRANTS` (`+78` to `+144`, all `20/20`).
  - **`R1_R3_pair_rad / PF`** (`rev = 31`): `892` (`8.62%`, `6` runs, `ord 18/20` `ZL_B`, `12/20` `IT_B`, `45/50` dealt, `35/50` shift).
  - **`R1_R3_alt_rad / PF`** (`rev = 46`): `621` (`6.00%`, `5` runs, `18/50` dealt `753.2`, `20/50` shift `741.3`).
  - **`R1_rad / L3`** (`rev = 304`), **`R1_R3_alt_rad / L3`** (`rev = 6`), **`R1_R3_pair_rad / L3`** (`rev = 4`): all three stay at `22–40 / 10,348` (`0.21–0.39%`) and **`0 / 1,216` whole runs** (`R1_R3_pair_rad / L3` hits `50/50` vs dealt in `ZL_B` at `34` pairs but misses `shift` `47/50`, misses both in `IT_B` `43/50` & `45/50`, has `0` runs, and its `+19.5` word-order excess is exceeded by spot-5 `SHIFTED_QUADRANTS` `+24`).

## 3. Part A: Direct Radial (`+M`) Reversibility Geometry & Drawn `offset = 0°` (`radial_geometry.tsv`, `100×` Nulls)

| Config | Metric | Drawn `f57v` (`/3,600`) | `DEALT > real` (`mean` / `med`) | `SHIFT > real` (`mean`) | `off = 0°` miss (`±2°` min) | `off = 0°` `d<r` / `s<r` |
| :--- | :--- | ---: | ---: | ---: | :---: | :---: |
| `R1_rad` | `L = 2` | `0` | `57/100` (`3.4` / `1.0`) | `5/100` (`0.2`) | `8` (`4`) | `78` / `32` |
| `R1_rad` | `L = 3` | `304` | **`97/100`** (`921.0` / `936.0`) | **`97/100`** (`402.5`) | `1` (`0`) | `28` / `17` |
| `R1_rad` | `L = 4` | `2,280` | `43/100` (`2,146.4` / `2,216.0`) | `42/100` (`2,273.9`) | `0` (`0`) | `0` / `0` |
| `R1_rad` | `to_end` | `0` | `5/100` (`0.1`) | `12/100` (`0.3`) | `9` (`5`) | `13` / `47` |
| `R1_rad` | `min_pf_len` | `1.647` | **shorter `98/100`** (`1.571`) | shorter `74/100` (`1.613`) | — | — |
| `R3_rad` | `L = 2 / 3 / 4 / to_end` | `0 / 0 / 0 / 0` | `0 / 5 / 27 / 0` | `2 / 47 / 55 / 0` | `11 / 6 / 6 / 11` (`8/3/3/8`) | — |
| `R1_R3_alt_rad` | `L = 2 / 3 / 4 / to_end` | `0 / 6 / 46 / 0` | `3 / 74 / 41 / 4` | `1 / 77 / 49 / 2` | `14 / 6 / 5 / 11` (`9/3/3/7`) | — |
| `R1_R3_alt_rad` | `min_pf_len` | `1.647` | shorter `41/100` (`1.650`) | shorter `15/100` (`1.697`) | — | — |
| `R1_R3_pair_rad` | `L = 2 / 3 / 4 / to_end` | `0 / 4 / 31 / 0` | `0 / 73 / 28 / 1` | `2 / 87 / 70 / 0` | `13 / 4 / 3 / 12` (`8/3/3/7`) | — |
| `R1_R3_pair_rad` | `min_pf_len` | `1.662` | shorter `23/97` (`1.693`) | shorter `24/100` (`1.697`) | — | — |

The Ring-1 collision deficit from `I620`–`I622` (`-M` mirror orientation) persists identically under direct radial `+M` orientation (`R1_rad L = 3`: `97/100` dealt & `97/100` shifted; `min_pf_len`: `98/100` dealt), showing it is an intrinsic property of Ring 1's item layout rather than an artifact of `-M` sign reversal.

## 4. Part B: Currier B Prose Summary (`radial_currier_b.tsv`, `50×` Nulls)

| Config | Width | `n_rev` (`u`) | `ZL_B` sel (`mean_k`) | `ZL even_2w` (`%`) | `ZL run` | `ZL ord` (shuf) | `ZL dealt`/`shift` | `IT even_2w` (`dealt`/`shift`) | Core (`ZL_B`) |
| :--- | :---: | ---: | :--- | ---: | ---: | :---: | :---: | :---: | :--- |
| `R1_rad` | `L3` | `304` (`285`) | `off=22.6°/d=+1` (`3.00`) | `40` (`0.39%`) | `0` | `20/20` (`14.9`) | `46`/`37` | `33` (`47`/`39`) | — |
| `R1_rad` | `PF` | `2,280` (`2,154`) | `off=128.2°/d=+1` (`1.81`) | `1,275` (`12.32%`) | `8` | `20/20` (`1,207.4`) | `41`/`16` | `1,144` (`41`/`18`) | `qokee, shedy, chedy` |
| `R1_R3_alt_rad` | `L3` | `6` (`6`) | `off=352.0°/d=-1` (`3.00`) | `22` (`0.21%`) | `0` | `20/20` (`11.1`) | `33`/`26` | `16` (`31`/`25`) | — |
| `R1_R3_alt_rad` | `PF` | `46` (`41`) | `off=347.9°/d=+1` (`1.94`) | `621` (`6.00%`) | `5` | `20/20` (`506.6`) | `18`/`20` | `553` (`19`/`21`) | `chedy, daiin` |
| `R1_R3_pair_rad` | `L3` | `4` (`4`) | `off=178.5°/d=-1` (`3.00`) | `34` (`0.33%`) | `0` | `20/20` (`14.5`) | `50`/`47` | `22` (`43`/`45`) | — |
| `R1_R3_pair_rad` | `PF` | `31` (`28`) | `off=177.0°/d=+1` (`1.66`) | `892` (`8.62%`) | `6` | `18/20` (`866.5`) | `45`/`35` | `781` (`45`/`36`) | `chedy` |
| `PLANT_RAD_PF` | `PF` | `46` (`41`) | `off=87.5°/d=+1` (exact) | `1,084/2,252` (`48.13%`) | `351/500` | `20/20` (`698.8`) | `50`/`50` | `run: 50/50` | — |

(The `6` zero-setting rows — all `4` `L2` rows plus `R3_rad L3/PF` — are recorded explicitly in `radial_currier_b.tsv`.)

## 5. Limits

- **What `I626` covers and does not cover:** Covers only a rigid single angular offset between Ring 2 and the output ring(s), clockwise copying of `2`, `3`, or parameter-free minimal prefix-free `1–4` signs directly from the ray, and cyclic quadrant alternation (`q -> (q + d) mod 4`) on Rings 1 and 3. Does **not** cover other ways of copying from the wheel at the ray, silent gaps, word-boundary resets, independent relative rotation `Delta` of the inner disc (`34`), or non-cyclic quadrant selection (e.g. choosing the quadrant by previous word or letter).

## 6. Files

- [plan.md](plan.md) — blind pre-registration committed before code (`6e9e518d`).
- [radial_quadrant_reader.py](radial_quadrant_reader.py) — exact `+M` geometry + 64-table bitpacked DP + controls (`629.8s`).
- [radial_geometry.tsv](radial_geometry.tsv) — Part A `100×` null reversibility & `offset = 0°` table.
- [radial_currier_b.tsv](radial_currier_b.tsv) — Part B `50×` null Currier B + planted control table.
