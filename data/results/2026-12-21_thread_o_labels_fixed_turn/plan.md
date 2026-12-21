# Pre-Registration Plan: Dominant `o-` Standalone Labels at One Fixed Turn on `box.wheel.thread` (`popisek_jako_radek`) (I638)

**Date:** 2026-12-21  
**Allocated fact code:** `I638`  
**Script to be written after this commit:** `data/results/2026-12-21_thread_o_labels_fixed_turn/thread_o_labels_fixed_turn.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.thread` (`12|34` at `1°` resolution and `TWO_TURN_GROUPINGS = ("1|2|34", "1|23|4", "12|3|4")` at `5°` `72 × 72` resolution, `PROTOTYPE_CUTS = {whole, left, right}`, `same = CLEAN`, `RINGS = ALL_RINGS`, `Composition.region`, `Region.holds`), `box.wheel.envelope`, `box.wheel.arcs`, and `box.sources.pages`.
- **Discovery honesty:** 100% blind pre-registration directly addressing the dominant `o-` label case (`69.3%` `ZL` / `67.3%` `IT` of canonical Ring-2 standalone labels) left undecided by `I637` (where free `d_0` made Part 1 blind to any single sign `o` by construction, and Hand-4 prose fallback + `ZL`/`IT` divergence left Part 2 undecided; neither `I210` nor `I227` tested `o-` labels at one fixed wheel turn). Zero fixed-turn `o-` label `box.wheel.thread` scores (at `delta = 0°`, quadrants, or width-adjusted peak excess vs length/hand-matched `o-` prose) were computed before this commit.
- **Operationalization scope:** Tests whether standalone `o-` labels (`kind="L"`, `w[0] == 'o'`, `len >= 2`, excluding `f57v, f66r, f49v, f76r` and uncertain tokens; `621` in `ZL`, `519` in `IT`) — both stripped remainders `rest = w[1:]` and unstripped whole labels `whole = w` — concentrate at a single fixed wheel turn on `box.wheel.thread` (`PROTOTYPE_CUTS`, `CLEAN`): (Part 1) specifically at the drawn null position `delta = 0°` (or canonical quadrants `{0°, 90°, 180°, 270°}`, zero free `d_0`), and (Part 2) at any single fixed turn `delta* ∈ {0..359°}` on `12|34` or `(d1*, d2*)` on 3-disc (`1|2|34`, `1|23|4`, `12|3|4`). Does **not** test Form (b) (`o + X` start-line copying artifact at `308°` outside the thread model), 4-disc `1|2|3|4`, two-position thread words, or non-thread procedures.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question:** Do stripped remainders `rest` (or whole words `whole`) of standalone `o-` labels read better at one fixed wheel turn on `box.wheel.thread` — specifically at `delta = 0°` / `{0°, 90°, 180°, 270°}` (Part 1) or at any single fixed `delta*` / `(d1*, d2*)` (Part 2, width-adjusted above the `360°` / torus average) — than across the remaining turns, than `200× ARC_SHIFT`, and than `200× PROSE_O_MATCHED` (length-matched running-text interior `o-` words, strictly same-hand matched with zero fallback on Hand 1, Hand 2, and Hand 1+2, and length-matched corpus-wide on Hand 4 and All Hands)?

## 1. Data & Hand/Length Strata
- **Target standalone `o-` labels (`kind="L"`):** Certain tokens `len >= 2` with `w[0] == 'o'` from `sources.pages(rd, kind="L")` excluding `f57v, f66r, f49v, f76r` (`ZL`: `621` tokens [H1 `128`, H2 `74`, H4 `417`, H3 `2`]; `IT`: `519` tokens [H1 `124`, H2 `75`, H4 `319`, H3 `1`]).
- **Running-text interior `o-` pool (`kind="P"`, `j >= 1`):** Certain interior tokens `len >= 2` with `w[0] == 'o'` from `sources.pages(rd, kind="P")` excluding `f57v, f66r, f49v, f76r` (`ZL`: `6,363` [H1 `1,388`, H2 `2,162`, H4 `92`]; `IT`: `6,405` [H1 `1,397`, H2 `2,176`, H4 `87`]).
- **Five evaluation scopes:**
  - **Strict same-hand + length-matched (ZERO fallback):** `H1` (Hand 1), `H2` (Hand 2), `H12` (Hand 1 + Hand 2 combined, matched within each hand and token length!).
  - **Zodiac / full-corpus (length-matched against corpus-wide `o-` prose interior):** `H4` (Hand 4 Zodiac/cosmological), `ALL` (all `o-` labels combined, matched within-hand for H1/H2/H3 and corpus-wide by length for H4).
- **Strictly informative filter:** Only tokens whose `rest` (or `whole`) has `1..359` active cells (`12|34`) or `1..5,183` active cells (3-disc `72 × 72`) enter the turn metrics. Exact `(n_tot, n_zero, n_info, n_joker, mean_width_deg)` reported in `o_label_profiles.tsv`.

## 2. Two Parts & Width-Adjusted Metrics (Eliminating Mean-Width Confounds)
Every metric compares **width-adjusted excess** above the uniform turn average (`mean_360` on `12|34`, `mean_torus` on 3-disc) so any difference in mean arc width between labels and running-text words cancels identically to zero (raw hit rates are also reported alongside).

### Part 1: Fixed Null Position `delta = 0°` and Canonical Quadrants `{0°, 90°, 180°, 270°}` (Zero Free `d_0`)
Evaluated on `12|34` (`rest` & `whole`) across all 5 scopes (`H1`, `H2`, `H12`, `H4`, `ALL`) and on 3-disc `1|2|34`, `1|23|4`, `12|3|4` at `(0°, 0°)` (`rest`, `H12` & `ALL`):
1. **`excess_at_0_tok` / `excess_at_0_type`:** `hit(0°) - mean_360` (on all informative tokens and on deduplicated unique `rest`/`whole` types), plus exact **angle rank of `0°`** among all `360` angles (`gt_359 / 359`).
2. **`max_quad_excess_type`:** `max_{d in {0, 90, 180, 270}} (hit_type(d) - mean_360_type)`.

### Part 2: Any Single Fixed Turn `delta*` / `(d1*, d2*)` (Peak Sharpness & Out-of-Sample Carry)
Evaluated on `12|34` (`rest` & `whole`, all 5 scopes `H1`, `H2`, `H12`, `H4`, `ALL`) and on 3-disc (`1|2|34`, `1|23|4`, `12|3|4`, `rest`, `H12` & `ALL`):
1. **`peak_excess_tok`:** `max_d hit_tok(d) - mean_360_tok`.
2. **`peak_excess_type`:** `max_d hit_type(d) - mean_360_type` (immune to repeated label words).
3. **`oos_type_excess`:** Strictly out-of-sample `even → odd` split over deterministically sorted unique strictly-informative `rest`/`whole` types: fit `delta*_A = argmax_d hit_A(d)` (averaging uniformly over ties), evaluate `hit_B(delta*_A) - mean_360_B`.
4. **Diagnostic comparison of `delta*`:** Report exact `argmax delta*` of `o-` labels vs `argmax delta*` of running-text interior `o-` words in the same scope (checking whether `o-` labels share the exact same `ok-/ot-` peak angle as ordinary prose!).

### Nulls (`200×` Each)
1. **`200× PROSE_O_MATCHED`:** Sample strictly informative running-text interior `o-` tokens without replacement matching each label's exact `(hand, len)` stratum (exact same-hand for `H1`, `H2`, `H12`, with length fallback to `±1` only if an extreme length bin is sparse; corpus-wide length-matched for `H4` and the `H4` portion of `ALL`, logged explicitly), computing every Part 1 and Part 2 metric identically.
2. **`200× ARC_SHIFT`:** Independent uniform circular shift (1D) or 2D toroidal shift per unique `rest`/`whole` type.

## 3. Startup Sanity Checks
1. Verify exact `o-` label and `o-` prose interior counts per hand (`ZL = 621`, `IT = 519`, `H1 = 128/124`, `H2 = 74/75`, `H4 = 417/319`) and verify ZERO hand-fallback on `H1`, `H2`, and `H12`.
2. Verify `1D` (`12|34`) and `2D` (3-disc) rasterizers `100%` exact vs `Region.holds` on `100` sampled words × `20` random turns (`8,000` checks, within `±1e-6°` IEEE-754 boundary rounding), plus `I290` `qokeeody`/`qokeody` anchor.
3. Verify width-adjusted `excess` cancels uniform arc-width differences (`mean(excess over all 360°) == 0.0` to `< 1e-12`).

## 4. Pre-Registered Exact Real-Density Calibrated Controls (`PLANT_MATCHED_100` & `PLANT_MATCHED_50`)
For EVERY scope (`H1`, `H2`, `H12`, `H4`, `ALL`) and grouping (`12|34` `rest` & `whole`; 3-disc `rest` on `H12` & `ALL`), build exact real-density `ZL` controls matching the exact real `(hand, len)` informative count:
- **Part 1 plants (`PLANT_0_100`, `PLANT_0_50`):** `100%` (or `50%`) of real informative tokens drawn from frequency-weighted real `o-` prose `rest`/`whole` strings active at exact `delta = 0°` (or `(0°, 0°)` for 3-disc).
- **Part 2 plants (`PLANT_FIXED_100`, `PLANT_FIXED_50`):** `100%` (or `50%`) drawn active at a random fixed turn `delta*` (or `(d1*, d2*)`).
- **Control gate:** A cell/metric is **evaluable** iff its exact real-density `100%`-signal plant clears **`>= 196/200`** against **BOTH** `PROSE_O_MATCHED` AND `ARC_SHIFT` (and for `excess_at_0`, `angle_rank >= 352/359`). Any cell missing the gate is explicitly marked **`not evaluable`**.

## 5. Pre-Registered Decision Criterion (`H_o_label_fixed_turn`)
- **Part 1 (null position `0°` / quadrants):** Passes on a scope iff an evaluable Part 1 metric clears **`>= 196/200`** against BOTH `PROSE_O_MATCHED` and `ARC_SHIFT` (and `>= 352/359` angle rank for `0°`) in BOTH `ZL` and `IT`.
- **Part 2 (any fixed turn `delta*` / `(d1*, d2*)`):** Passes on a scope iff an evaluable Part 2 metric (`peak_excess_type` or `oos_type_excess`) clears **`>= 196/200`** against BOTH `PROSE_O_MATCHED` and `ARC_SHIFT` in BOTH `ZL` and `IT`.

## 6. Planned Output Files
- `plan.md` (this file, committed before code)
- `thread_o_labels_fixed_turn.py`
- `o_label_profiles.tsv`
- `o_label_12_34.tsv`
- `o_label_3disc.tsv`
- `README.md`
