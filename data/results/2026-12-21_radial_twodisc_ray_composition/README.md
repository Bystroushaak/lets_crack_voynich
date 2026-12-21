# Simultaneous Radial Two-Disc (`12|34`) Ray Composition (`R1 + R4` and `R1 + R3`) on Exact `0.1°` Ring-2 Rays Across All `3,600` Relative Rotations `Delta` (I627)

```toml
datum = "2026-12-21"
jmeno = "radial_twodisc_ray_composition"
rodina = "neon"
co = "Directly calls box.wheel.angle_rings.load() (exact scanned 0.1-deg glyph centers on Rings 1-4, A=3600, Ring-2 4x17 letter middles M) without using pink v angles as pointers: tests simultaneous two-disc (12|34) radial ray composition — keeping R1 and R2 fixed together on outer disc 12 at drawn M[q, x] while rotating inner disc 34 (R4 or R3) across all 3,600 0.1-deg angles Delta — outputting piece_out(R1 at M[q, x]) + piece_in(R4 or R3 at (M[q, x] + Delta) mod 3600) in four parameter-free modes (c1_c1, c2_c1, c1_c2, and head_tail_ray = from_start(R1) + to_end(R4/R3)) across cyclic quadrants q -> (q + d) mod 4: (Part A, 100x nulls) step-reversibility geometry and drawn Delta=0 deg check vs 100x DEALT_MATCHED and 100x SHIFTED_INNER_QUADS; (Part B, 50x nulls) exact out-of-sample Currier B prose evaluation (odd->even folios, ZL_B and IT_B) vs 50x DEALT_MATCHED, 50x SHIFTED_INNER_QUADS, 20x within-line word-order shuffles (+ spot-5 shifted inner quads), and two calibrated positive controls built on real R1_R4 (PLANT_RAY_FIXED and PLANT_RAY_HT)."
otazka = "Bringing 60-sign Ring 4 (and Ring 3) into a fully reversible 17-output-per-quadrant 12|34 ray machine by reading both discs simultaneously along exact 0.1-deg Ring-2 rays across all 3,600 relative rotations Delta, does simultaneous radial two-disc composition (c1_c1, c2_c1, c1_c2, or head_tail_ray = start of the Ring-1 item to the ray plus ray to the end of the inner item) read continuous Currier B prose above length-matched dealt rings and independently shifted inner quadrants?"
mira = "Part A: step-reversible setting count n_rev out of 3,600 Delta values and drawn Delta=0 deg (+-2 deg) missing-output counts vs 100x DEALT_MATCHED and 100x SHIFTED_INNER_QUADS. Part B: odd-selected held-out even_2word (even_2word_wb for head_tail_ray), even_2word_uniq, even_run, even_word, even_1turn_w, and 20x even_2word_ord (+ spot-5 SHIFTED_INNER_QUADS) on ZL_B and IT_B vs 50x DEALT_MATCHED and 50x SHIFTED_INNER_QUADS."
nula = "100x (Part A) and 50x (Part B) DEALT_MATCHED (length-matched item permutations per ring R1/R3/R4 keeping exact scanned 0.1-deg sign middles fixed) and SHIFTED_INNER_QUADS (real f57v rings and drawn outer R1/R2 contacts with 4 uniform random independent angular shifts on the 4 inner quadrants), with full exact odd-folio refitting on every draw in Part B; plus 20x within-line word-order shuffles and two calibrated R1_R4 positive controls."
kontrola = "100% blind pre-registration (plan.md committed before code @ a5065363, seed 20261221); zero parameter deviations. Directly calls box.wheel.angle_rings.load(). Built-in startup sanity checks passed 100%: (1) I290 alignment check: R4:oteeody - R1:qokar = +32.86 deg, while exact 0.1-deg Ring-2 letter middles M[q, x] yield 0 hits of qokeeody/qokeody in R1_R4/head_tail_ray across all 3,600 Delta; (2) 64-table uint64 bitpacked scorers matched scalar decoder/DP 100% on 500-508 pairs x up to 70 tables for c1_c1, c2_c1, and head_tail_ray (adm, uniq & 1-turn). Both calibrated positive controls on real R1_R4 passed every gate 50/50 on both nulls and 20/20 on word order with exact blind recovery: PLANT_RAY_FIXED (R1_R4/c1_c1, D=10.4 deg, RT=8,000 spaceless) even_2w=1,039/2,298 (45.21%, ord 20/20 vs 465.1, 50/50 dealt 14.3, 50/50 shift 18.4) and even_run=350/500 (50/50 both, null mean 0.0); PLANT_RAY_HT (R1_R4/head_tail_ray, D=0.0 deg, unique_parse=700/700=100.0%) even_2w=1,063/2,361 (45.02%, uniq=1,063, ord 20/20 vs 441.0, 50/50 dealt 4.6, 50/50 shift 20.4) and even_run=350/500 (50/50 both, null mean 0.0). ZL and IT are two transcriptions of the same sites (transcription independence, not independent replication). Limits: covers simultaneous 12|34 radial ray reading with R1+R2 fixed in drawn orientation, a single corpus-wide Delta, cyclic quadrant advance, and the four tested piece rules; does not cover dynamic per-folio/line Delta, arbitrary non-M[q, x] thread angles, free start choice per word, silent gaps, or word-boundary resets."
skript = "data/results/2026-12-21_radial_twodisc_ray_composition/radial_twodisc_ray_composition.py"
verdikt = "refuted"
vysledek = "Simultaneous radial two-disc (12|34) ray composition (R1+R4 and R1+R3) across all 3,600 0.1-deg relative rotations Delta is cleanly refuted on Currier B prose across all 8 (pair, mode) rows (0/8 pass H_twodisc_ray; both R1_R4 calibrated controls pass 50/50 on both nulls and 20/20 word order with 350/500 whole runs), including head_tail_ray (start of the Ring-1 item to the ray plus ray to the end of the inner item; does not reproduce I290's f66r.5 qokeeody/qokeody at any Delta, 0/3,600 exact M[q, x] hits). Geometrically (Part A, 100x nulls), pairing R1 with 60-sign R4 yields reversible 4-quadrant settings in every mode (c1_c1 28, c1_c2 306, c2_c1 1,714, head_tail_ray 2,627); fixed-width modes stay below dealt (R1_R3 c2_c1 98/100 dealt higher; c1_c2 90-93/100), whereas R1_R4 head_tail_ray exceeds 96/100 dealt draws (2,627 vs mean 1,722.8, while sitting at the SHIFTED_INNER_QUADS median 45/100 mean 2,621.6). On Currier B prose (Part B, odd->even, 50x nulls), all 8 real rows achieve exactly 0/1,216 (ZL_B) and 0/1,215 (IT_B) complete held-out runs and only 0.10-0.34% consecutive 2-word pairs (10-35/10,348 ZL_B, 4-18/10,154 IT_B), sitting squarely inside both nulls (R1_R4 c1_c1 35 pairs = 24/50 dealt, 37/50 shift; R1_R4 head_tail_ray 12 pairs = 11/50 dealt, 12/50 shift, 518/11,564 = 4.48% single-turn words; R1_R3 head_tail_ray 18 pairs = 32/50, 25/50, 604 = 5.22% single-turn words)."
fakta = ["I627"]
skripty = ["data/results/2026-12-21_radial_twodisc_ray_composition/radial_twodisc_ray_composition.py"]
soubory = ["plan.md", "ray_composition_geometry.tsv", "ray_composition_currier_b.tsv"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

Pre-registered blindly in [plan.md](plan.md) (`a5065363`, seed `20261221`) before writing [radial_twodisc_ray_composition.py](radial_twodisc_ray_composition.py) and executed with zero parameter deviations. **Directly calls `box.wheel.angle_rings.load()`** (`A = 3,600` exact scanned `0.1°` glyph centers on Rings 1–4 and Ring-2 `4 × 17` letter middles `M`, without using pink `v` angles as reading pointers). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

## 1. Startup Sanity Checks and Calibrated Positive Controls

1. **`I290` radial alignment check:** `R4:oteeody - R1:qokar = +32.86°`; however, exact `0.1°` Ring-2 letter middles `M[q, x]` produce `0` hits of `qokeeody` or `qokeody` in `R1_R4 / head_tail_ray` across all `3,600` `Delta` values (the `I290` thread passes through a ray offset from the exact Ring-2 letter centers).
2. **64-table `uint64` bitpacked DP verification:** `100%` exact match against scalar decoder/DP on `500–508` `ZL_B` pairs × up to `70` tables for `c1_c1`, `c2_c1`, and `head_tail_ray` (`adm`, `uniq`, and `1-turn`).
3. **Both calibrated positive controls built on real `R1_R4` — PASSED (`100%`):**
   - **`PLANT_RAY_FIXED` (`R1_R4 / c1_c1`, `D = 10.4°`, `RT = 8,000` spaceless):** exact blind recovery (`D = 10.4° / d = +1`); `even_2w = 1,039 / 2,298` (`45.21%`, `20/20` word order vs `465.1`, **`50/50`** `DEALT_MATCHED` `14.3`, **`50/50`** `SHIFTED_INNER_QUADS` `18.4`); `even_run = 350 / 500` (`70.0%`, **`50/50`** on both nulls, null mean `0.0`).
   - **`PLANT_RAY_HT` (`R1_R4 / head_tail_ray`, `D = 0.0°`, `unique_parse = 700/700 = 100.0%`):** exact blind recovery (`D = 0.0° / d = +1`); `even_2w = 1,063 / 2,361` (`45.02%`, `uniq = 1,063`, `20/20` word order vs `441.0`, **`50/50`** dealt `4.6`, **`50/50`** shift `20.4`); `even_run = 350 / 500` (`70.0%`, **`50/50`** on both nulls, null mean `0.0`).

## 2. Pre-Registered Verdict (`H_twodisc_ray`): **REFUTED (`0/8`)**

Reported strictly by the letter against the pre-registered `>= 49/50` gate on BOTH nulls in BOTH `ZL_B` and `IT_B`:
- **`0/8` rows pass:** Maximum null rank across all `8` rows is `46/50` vs dealt (`R1_R4 / c2_c1` in `ZL_B` at `20` pairs, dropping to `6/50` in `IT_B` and `29/50` / `2/50` vs shifted inner quads).
- **Complete held-out runs (`even_run`):** Exactly **`0 / 1,216` (`ZL_B`) and `0 / 1,215` (`IT_B`) across all `8/8` rows** (vs `350 / 500` on both `R1_R4` planted controls).
- **Consecutive 2-word pairs (`even_2w`):** Only `10–35 / 10,348` (`0.10–0.34%`) in `ZL_B` and `4–18 / 10,154` (`0.04–0.18%`) in `IT_B`, inside both null distributions throughout.

## 3. Part A: Two-Disc (`12|34`) Ray Reversibility Geometry (`ray_composition_geometry.tsv`, `100×` Nulls)

| Pair | Mode | Drawn `f57v` (`/3,600`, `u`) | `DEALT > real` (`mean` / `med`) | `SHIFT > real` (`mean`) | `D = 0°` miss (`±2°` min) | `D = 0°` `d<r` / `s<r` |
| :--- | :--- | ---: | ---: | ---: | :---: | :---: |
| `R1_R4` | `c1_c1` | `28` (`18`) | `69/100` (`82.5` / `56.5`) | `63/100` (`36.0`) | `4` (`2`) | `61` / `47` |
| `R1_R4` | `c2_c1` | `1,714` (`1,185`) | `79/100` (`2,161.1` / `2,173.0`) | `51/100` (`1,711.0`) | `0` (`0`) | `0` / `0` |
| `R1_R4` | `c1_c2` | `306` (`217`) | `90/100` (`957.0` / `891.5`) | `19/100` (`277.3`) | `4` (`1`) | `98` / `95` |
| `R1_R4` | `head_tail_ray` | `2,627` (`1,811`) | **`4/100`** (`1,722.8` / `1,745.0`) | `45/100` (`2,621.6`) | `0` (`0`) | `0` / `0` |
| `R1_R3` | `c1_c1` | `61` (`51`) | `87/100` (`173.3` / `141.5`) | `51/100` (`65.6`) | `4` (`2`) | `67` / `62` |
| `R1_R3` | `c2_c1` | `1,445` (`1,212`) | `98/100` (`2,338.3` / `2,333.0`) | `50/100` (`1,441.0`) | `1` (`0`) | `63` / `42` |
| `R1_R3` | `c1_c2` | `1,034` (`878`) | `93/100` (`1,655.0` / `1,637.5`) | `68/100` (`1,065.8`) | `3` (`1`) | `97` / `89` |
| `R1_R3` | `head_tail_ray` | `3,030` (`2,593`) | `15/100` (`2,739.2` / `2,734.0`) | `39/100` (`3,024.2`) | `0` (`0`) | `0` / `0` |

Pairing Ring 1 with `60`-sign Ring 4 yields reversible `4 × 17` ray settings in every mode. Fixed-width ray modes remain below length-matched dealt rings (`R1_R3 c2_c1`: `98/100` dealt higher; `c1_c2`: `90–93/100`), whereas `R1_R4 / head_tail_ray` reverses direction vs dealt (`2,627` vs `4/100` dealt higher, mean `1,722.8`) while sitting at the `SHIFTED_INNER_QUADS` median (`45/100`, mean `2,621.6`), indicating an item-set property of drawn `R1` and `R4` rather than quadrant-to-quadrant angular alignment.

## 4. Part B: Currier B Prose Summary (`ray_composition_currier_b.tsv`, `50×` Nulls)

| Pair | Mode | `n_rev` (`u`) | `ZL_B` sel | `ZL even_2w` (`%`) | `ZL run` | `ZL w` (`1-turn`) | `ZL ord` (shuf) | `ZL dealt`/`shift` | `IT even_2w` (`dealt`/`shift`) |
| :--- | :--- | ---: | :--- | ---: | ---: | ---: | :---: | :---: | :---: |
| `R1_R4` | `c1_c1` | `28` (`18`) | `D=124.6°/d=-1` | `35` (`0.34%`) | `0` | `690` (`0`) | `20/20` (`20.6`) | `24`/`37` | `18` (`26`/`39`) |
| `R1_R4` | `c2_c1` | `1,714` (`1,185`) | `D=223.5°/d=+1` | `20` (`0.19%`) | `0` | `282` (`0`) | `20/20` (`10.0`) | `46`/`29` | `5` (`6`/`2`) |
| `R1_R4` | `c1_c2` | `306` (`217`) | `D=149.6°/d=+1` | `10` (`0.10%`) | `0` | `57` (`0`) | `19/20` (`4.3`) | `20`/`29` | `8` (`33`/`28`) |
| `R1_R4` | `head_tail_ray` | `2,627` (`1,811`) | `D=265.0°/d=+1` | `12` (`0.12%`) | `0` | `532` (`518`) | `10/20` (`11.2`) | `11`/`12` | `11` (`12`/`18`) |
| `R1_R3` | `c1_c1` | `61` (`51`) | `D=215.9°/d=-1` | `28` (`0.27%`) | `0` | `580` (`0`) | `18/20` (`21.8`) | `23`/`32` | `11` (`16`/`25`) |
| `R1_R3` | `c2_c1` | `1,445` (`1,212`) | `D=150.0°/d=-1` | `14` (`0.14%`) | `0` | `118` (`0`) | `18/20` (`8.8`) | `31`/`19` | `4` (`5`/`4`) |
| `R1_R3` | `c1_c2` | `1,034` (`878`) | `D=95.1°/d=+1` | `14` (`0.14%`) | `0` | `212` (`0`) | `18/20` (`8.9`) | `38`/`32` | `11` (`36`/`34`) |
| `R1_R3` | `head_tail_ray` | `3,030` (`2,593`) | `D=3.0°/d=-1` | `18` (`0.17%`) | `0` | `623` (`604`) | `16/20` (`14.9`) | `32`/`25` | `16` (`34`/`26`) |
| `PLANT_RAY_FIXED` | `R1_R4 c1_c1` | `28` (`18`) | `D=10.4°/d=+1` (exact) | `1,039/2,298` (`45.21%`) | `350/500` | `1,414` | `20/20` (`465.1`) | `50`/`50` | `run: 50/50` |
| `PLANT_RAY_HT` | `R1_R4 head_tail_ray` | `2,627` (`1,811`) | `D=0.0°/d=+1` (exact) | `1,063/2,361` (`45.02%`) | `350/500` | `1,466` (`661`) | `20/20` (`441.0`) | `50`/`50` | `run: 50/50` |

## 5. Limits

- Covers simultaneous two-disc (`12|34`) radial ray composition with Ring 1 and Ring 2 fixed in their drawn alignment on outer disc `12`, a single corpus-wide relative rotation `Delta ∈ [0°, 360°)` of inner disc `34` (`R4` or `R3`), cyclic quadrant advance `q -> (q + d) mod 4`, and the four tested parameter-free piece rules (`c1_c1`, `c2_c1`, `c1_c2`, `head_tail_ray`). Note on `I290`/`I296`: `head_tail_ray` here is narrower than `I290`/`I296` because it draws a point ray through each Ring-2 glyph center `M[q, x]` with a single output (`0/3,600` hits of `qokeeody`/`qokeody`), whereas `I290` (`2026-11-07_thread_path`) and `I296` (`2026-11-08_thread_envelope`, `box.wheel.thread`) allow the thread anywhere across a Ring-2 sign span (reproducing `f66r.5` and already closing per-line rotation for single-thread words). Does not cover dynamic per-folio or per-line `Delta` under simultaneous ray composition, two-position thread words (left open by `I296`), free per-word quadrant selection, silent gaps, or word-boundary resets.

## 6. Files

- [plan.md](plan.md) — blind pre-registration committed before code (`a5065363`).
- [radial_twodisc_ray_composition.py](radial_twodisc_ray_composition.py) — exact two-disc ray geometry + 64-table bitpacked scorers + controls (`516.4s`).
- [ray_composition_geometry.tsv](ray_composition_geometry.tsv) — Part A `100×` null reversibility & `Delta = 0°` table.
- [ray_composition_currier_b.tsv](ray_composition_currier_b.tsv) — Part B `50×` null Currier B + planted controls table.
