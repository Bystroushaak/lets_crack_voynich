# Pre-Registration Plan: Standalone Label First Sign as Wheel Setting on `box.wheel.thread` (`popisek_jako_radek`, Form (a)) (I637)

**Date:** 2026-12-21  
**Allocated fact code:** `I637`  
**Script to be written after this commit:** `data/results/2026-12-21_thread_label_first_sign/thread_label_first_sign.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.thread` (`12|34` at `1°` resolution and `TWO_TURN_GROUPINGS = ("1|2|34", "1|23|4", "12|3|4")` at `5°` `72 × 72` resolution, `PROTOTYPE_CUTS = {whole, left, right}`, `same = CLEAN`, `RINGS = ALL_RINGS`, `Composition.region`, `Region.holds`), `box.wheel.envelope`, `box.wheel.arcs`, `box.sources.wheel.glyphs(2)`, and `box.sources.pages`.
- **Discovery honesty:** 100% blind pre-registration directly testing **Form (a)** of open theory **`popisek_jako_radek`** in `docs/teorie/teorie.toml` (RemoteFox 26 Oct 2026: *"the first letter of a label dictates the setting of the wheel, or a part of the setting; a label stands standalone … for a label you have to set by the first letter, as if it were a separate line"*). Prior `I227` tested only Wave-1 machines (`slabé`); `I210` tested Form (b) only without a planted check. Zero `box.wheel.thread` label-setting scores were computed before this commit.
- **Operationalization scope:** Tests **Form (a)** of `popisek_jako_radek` on `box.wheel.thread` (`PROTOTYPE_CUTS`, `CLEAN`) across all canonical single-Ring-2-starting standalone labels (`kind="L"`, excluding `f57v, f66r, f49v, f76r`, uncertain tokens, and multi-char openers `ch, sh, ckh, cth, cph, cfh`; `896` labels across `53` pages in `ZL`, `771` across `48` pages in `IT`): (Part 1) physical Ring-2 angle setting `d_line(c_0) = d_0 + dir · θ_R2(c_0, q)` on stripped remainders `rest` (and unstripped `whole` labels on `12|34`) under global token-weighted, sign-balanced macro-averaged, and per-page `d_0(page)` scopes; and (Part 2) non-parametric label-specific within-`c_0` `12|34` turn concentration vs `(hand, c_0)`-matched running-text interior words (`PROSE_MATCHED`). Does **not** test Form (b) (`o + X` start-line copying artifact at `308°`), non-thread wheel procedures, 4-disc `1|2|3|4`, or two-position thread words.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question:** On standalone manuscript labels starting with a canonical single Ring-2 sign `c_0`, does `c_0` set the rotating disc on `box.wheel.thread` for reading the remainder `rest` (or whole label) — either via physical Ring-2 angles `θ_R2(c_0, q)` above phonotactics-preserving `200× SIGN_ANGLE_SHUF`, or non-parametrically above `(hand, c_0)`-matched running-text interior words (`200× PROSE_MATCHED`)?

## 1. Data & Canonical First-Unit Stripping
- **Standalone labels (`kind="L"`):** All certain `len >= 2` tokens from `sources.pages(rd, kind="L")` excluding `f57v, f66r, f49v, f76r`, rejecting multi-char openers (`ch, sh, ckh, cth, cph, cfh`) and keeping tokens whose first character `c_0` lies on Ring 2 (`o, l, d, r, v, x, k, m, f, p, t, s, y, e`; `896` tokens / `631` unique `rest` types in `ZL`, `771` tokens / `559` unique `rest` types in `IT`).
- **Running-text interior pool (`kind="P"`):** All certain `len >= 2` non-line-initial interior tokens (`j >= 1`) from `sources.pages(rd, kind="P")` excluding `f57v, f66r, f49v, f76r` passing the exact same canonical single-Ring-2 `c_0` filter, stratified by `(hand, c_0)` for `PROSE_MATCHED`.
- **Strictly informative filter:** Only tokens whose `rest` (or `whole` where specified) is strictly informative (`1..359` cells on `12|34`, `1..5,183` cells on 3-disc `72 × 72`) enter the carry/angle scores. Report exact `n_tot, n_zero, n_info, n_joker` per corpus and grouping in Part A (`label_profiles.tsv`).

## 2. Two Parts & Phonotactics-Clean Nulls (`200×` Each)

### Part 1: Physical Ring-2 Angle Setting (`d_line(c_0) = d_0 + dir · θ_R2(c_0, q)`)
Evaluated under BOTH **`FIXED_Q`** (one quadrant `q ∈ {0..3}` across all labels, `dir ∈ {+1, -1}`) and **`ANY_Q`** (global `dir`, per-label or per-`c_0`-sign `q ∈ {0..3}` — specifically per-`c_0` `q(c_0) ∈ {0..3}` for global scopes, and per-label `q_l ∈ {0..3}` for `PER_PAGE_12_34`):
1. **`GLOBAL_TOKEN` (on `rest`, `12|34` + all `9` three-disc `(page_pair, line_disc)` assignments across `1|2|34`, `1|23|4`, `12|3|4`; plus `12|34` on `whole`):** Maximize total informative token hits across all labels over global `(d_0, dir, q)` (2-disc) or `(d_page, d_line_0, dir, q)` (3-disc), divided by `n_info`.
2. **`GLOBAL_MACRO` (on `rest`, `12|34` + all `9` three-disc assignments; plus `12|34` on `whole`):** Same global optimization, but averaging `hit_rate(c_0)` **equally across all Ring-2 starting signs `c_0` with `n_info(c_0) >= 3`** (prevents `o` [`~69%` of labels] from drowning out `d, y, s, k, l, t, e, r`).
3. **`PER_PAGE_12_34` (on `rest` and on `whole`, `12|34` `1°` grid):** Restricted to label pages with `>= 2` distinct Ring-2 starting signs `c_0` having informative tokens (`46` pages in `ZL`, `44` in `IT`); allows a **different base offset `d_0(page) ∈ {0..359}` on every page** while holding global `(q, dir)` (`FIXED_Q`) or global `dir` (`ANY_Q`) constant across pages: `max_{q, dir} sum_{page} max_{d_0(page)} sum_{l in page} hits(l, d_0(page) + dir · θ_R2(c_0(l), q))` / `n_info`.
- **Primary phonotactics-clean null (`200× SIGN_ANGLE_SHUF`):** Holds every single `(page, c_0, rest)` intact (100% of Voynich word-internal `c_0 → rest` phonotactics preserved identically!) and permutes ONLY the `17` Ring-2 sign places `{0..16}` over the `68` physical scan angles of `f57v` Ring 2, running the exact same global `max` optimization on every draw.

### Part 2: Non-Parametric Label-Specific Within-`c_0` Turn Concentration (`12|34` vs `200× PROSE_MATCHED`)
Ignoring Ring-2 angles completely:
- Restricted to Ring-2 starting signs `c_0` with `>= 6` strictly informative `rest` tokens (and `>= 6` unique strictly informative `rest` types).
- Measure **two** strictly out-of-sample within-`c_0` carry metrics on `12|34` (`1°` grid):
  1. **`token_diff_carry`:** Within each `c_0`, split tokens in reading order into even (`split A`) and odd (`split B`), fit `delta*(c_0)` on `split A`, and score `split B` excluding all `rest` types present in `split A` (`split B_diff`).
  2. **`type_carry`:** Within each `c_0`, deduplicate to unique `rest` types (sorted deterministically), split `even → odd` types, fit `delta*(c_0)` on even types, score odd types (completely immune to high-frequency label repetition!).
- **Primary null (`200× PROSE_MATCHED`):** On each draw, sample running-text interior words (`kind="P"`, `j >= 1`) without replacement from the same `(hand, c_0)` stratum (matching each label's exact `hand` and `c_0` count; fallback to same `c_0` across hands only if a rare `(hand, c_0)` cell has fewer prose tokens than labels, logged explicitly), and run the exact same `token_diff_carry` and `type_carry` evaluation!
- Also report **`200× ARC_SHIFT`** (random circular shift per `rest` type) as a secondary reference.

## 3. Startup Sanity Checks
1. Verify canonical single-Ring-2 label counts (`ZL = 896`, `IT = 771`), rejection of `ch`/`sh`/bench-gallows openers (`0` leaked), and `>= 2` distinct `c_0` label pages.
2. Verify `1D` (`12|34`) and `2D` (3-disc) rasterizers `100%` exact vs `Region.holds` on `100` sampled words × `20` random turns (`8,000` checks, within `±1e-6°` IEEE-754 boundary tolerance), plus `I290` `qokeeody`/`qokeody` anchor.
3. Verify fast vectorized Part 1 (`GLOBAL_TOKEN`, `GLOBAL_MACRO`, `PER_PAGE_12_34`, `FIXED_Q` & `ANY_Q`) scorers match naive scalar loops `100%` identically (`max_diff < 1e-12`).

## 4. Pre-Registered Exact Real-Density Calibrated Controls (`PLANT_MATCHED_100` & `PLANT_MATCHED_50`)
For EVERY SINGLE cell in Part 1 (`GLOBAL_TOKEN`, `GLOBAL_MACRO`, `PER_PAGE_12_34` across `rest`/`whole`, `12|34` + `9` 3-disc, `FIXED_Q`/`ANY_Q`) and Part 2 (`token_diff_carry`, `type_carry`), run exact real-density controls matching every `(page, hand, c_0)`'s exact real `ZL` informative token count (using frequency-weighted real `ZL` strictly informative `rest` or `whole` strings from the running-text pool):
- **`PLANT_MATCHED_100`:** `100%` of each `(page, c_0)`'s real informative tokens active at the true setting `(d_page*, d_0*(page) + dir* · θ_R2(c_0, q*))` (or independent random `delta*(c_0)` for Part 2).
- **`PLANT_MATCHED_50`:** Sparse-signal stress test (`50%` at the true setting, `50%` random informative strings from the pool).
- **Control gate:** A cell is **evaluable** iff its exact real-density `PLANT_MATCHED_100` clears **`>= 196/200`** against `SIGN_ANGLE_SHUF` (Part 1) or `PROSE_MATCHED` (Part 2). Any cell whose `PLANT_MATCHED_100` misses `196/200` is explicitly marked **`not evaluable`**.

## 5. Pre-Registered Decision Criterion (`H_label_first_sign`)
- **Part 1:** Passes iff any evaluable cell clears **`>= 196/200`** against `SIGN_ANGLE_SHUF` in BOTH `ZL` and `IT`.
- **Part 2:** Passes iff an evaluable non-parametric metric clears **`>= 196/200`** against `PROSE_MATCHED` in BOTH `ZL` and `IT`.

## 6. Planned Output Files
- `plan.md` (this file, committed before code)
- `thread_label_first_sign.py`
- `label_profiles.tsv`
- `label_ring2_angle.tsv`
- `label_prose_matched.tsv`
- `README.md`
