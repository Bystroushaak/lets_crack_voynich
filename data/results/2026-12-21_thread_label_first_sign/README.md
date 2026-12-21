# Standalone Label First Sign as Wheel Setting on `box.wheel.thread` (`popisek_jako_radek`, Form (a)) (I637)

```toml
datum = "2026-12-21"
jmeno = "thread_label_first_sign"
rodina = "thread_wheel"
co = "One operationalization of Form (a) of popisek_jako_radek directly on box.wheel.thread (12|34 at 1-deg resolution and all 9 physical 3-disc assignments across 1|2|34, 1|23|4, 12|3|4 at 5-deg 72x72 resolution; PROTOTYPE_CUTS = {whole, left, right}, CLEAN; physical Ring-2 angles from box.sources.wheel.glyphs(2)) across all canonical single-Ring-2-starting standalone labels (ZL 896 labels / 53 pages; IT 771 labels / 48 pages; excl. f57v, f66r, f49v, f76r and ch/sh/bench-gallows openers): Part 1 tests physical Ring-2 angle setting d_line(c_0) = d_0 + dir * theta_R2(c_0, q) on stripped remainders rest (and whole labels on 12|34) under GLOBAL_TOKEN, sign-balanced GLOBAL_MACRO, and PER_PAGE_12_34 (free d_0 per label page) against phonotactics-invariant 200x SIGN_ANGLE_SHUF; Part 2 tests non-parametric within-c_0 12|34 carry on stripped rest (token_diff_carry & type_carry) against 200x (hand, c_0)-matched running-text interior words (PROSE_MATCHED) and 200x ARC_SHIFT"
otazka = "On standalone labels starting with a canonical single Ring-2 sign c_0, does c_0 set the rotating disc on box.wheel.thread for reading the remainder rest (or whole label) — either via physical Ring-2 angles above phonotactics-invariant 200x SIGN_ANGLE_SHUF, or non-parametrically above 200x (hand, c_0)-matched running-text interior words (PROSE_MATCHED)?"
mira = "Pre-registered H_label_first_sign: Part 1 passes iff any evaluable cell clears >= 196/200 against SIGN_ANGLE_SHUF in both ZL and IT; Part 2 passes iff an evaluable metric clears >= 196/200 against PROSE_MATCHED in both ZL and IT"
nula = "Part 1: 200x SIGN_ANGLE_SHUF (holding every (page, c_0, rest) intact so 100% of Voynich word-internal c_0->rest phonotactics stays identical while permuting the 17 Ring-2 places over the 68 physical Ring-2 angles); Part 2: 200x PROSE_MATCHED (running-text interior words matched to each label stratum's exact (hand, c_0) informative count, with corpus-wide c_0 fallback for Hand 4) + 200x ARC_SHIFT"
kontrola = "Pre-registered exact real-density controls matching every (page, hand, c_0)'s real ZL informative count (PLANT_MATCHED_100 and 50%-signal PLANT_MATCHED_50): Part 1 47/48 cells pass PLANT_MATCHED_100 at 197-200/200 (20/48 also pass >= 196/200 at 50% sparse signal; only whole PER_PAGE_12_34 ANY_Q misses at 189/200 -> marked not evaluable); Part 2 2/2 metrics (token_diff_carry & type_carry) pass 200/200 against both PROSE_MATCHED and ARC_SHIFT at BOTH 100% signal (97.26/96.50% vs 29.34/31.07%) and 50% sparse signal (47.56/45.64%, 200/200)"
skript = "data/results/2026-12-21_thread_label_first_sign/thread_label_first_sign.py"
verdikt = "partly"
vysledek = "Partial test of Form (a) of popisek_jako_radek on box.wheel.thread: differences between first signs do not map to Ring-2 angle differences (refuted with verified power across 47/48 real-density-evaluable Part 1 cells); the dominant case, labels sharing the first sign o (621/896 = 69.31% ZL, 519/771 = 67.32% IT; followed by t in 32.5-33.5% and k in 30.6-32.0%), is invisible to Part 1 by construction (free d_0 absorbs any single sign's optimal angle under SIGN_ANGLE_SHUF) and undecided in Part 2 (PROSE_MATCHED is not hand-matched for Hand 4 [570/896 ZL, 441/771 IT], and ZL vs IT diverge across the gate on type_carry: 119/200 vs 197/200, while token_diff_carry sits at 43/200 ZL and 167/200 IT). In Part 1, 0/47 evaluable cells clear >= 196/200 in both ZL and IT (0/96 real rows reach 200/200; five isolated single-transcription rows at 197-199/200 collapse to 57-173/200 in the other transcription; PER_PAGE_12_34 sits at 5-182/200; whole PER_PAGE_12_34 ANY_Q not evaluable). Form (b) (o + X start-line copying artifact at 308 deg), 4-disc 1|2|3|4, two-position thread words, and non-thread procedures are not tested here."
fakta = ["I637"]
skripty = ["data/results/2026-12-21_thread_label_first_sign/thread_label_first_sign.py"]
soubory = [
  "data/results/2026-12-21_thread_label_first_sign/plan.md",
  "data/results/2026-12-21_thread_label_first_sign/label_profiles.tsv",
  "data/results/2026-12-21_thread_label_first_sign/label_ring2_angle.tsv",
  "data/results/2026-12-21_thread_label_first_sign/label_prose_matched.tsv",
]
data_v_gitu = true
vyplneno = true
```

Directly calls `box.wheel.thread` (`12|34` and `TWO_TURN_GROUPINGS = ("1|2|34", "1|23|4", "12|3|4")`, `PROTOTYPE_CUTS = {whole, left, right}`, `CLEAN`, `ALL_RINGS`, `Composition.region`, `Region.holds`), `box.wheel.envelope`, `box.wheel.arcs`, `box.sources.wheel.glyphs(2)`, and `box.sources.pages`. Pre-registration: [plan.md](plan.md) (committed before code at `b3bdcf5a`, seed `20261221`, zero parameter deviations). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

**Scope (Form (a) of `popisek_jako_radek` on `box.wheel.thread`):** Tests whether the canonical first single Ring-2 sign `c_0` of a standalone label (`kind="L"`, excluding `f57v, f66r, f49v, f76r` and multi-char openers `ch, sh, ckh, cth, cph, cfh`) sets the rotating disc of `f57v` on `box.wheel.thread` (`PROTOTYPE_CUTS`, `CLEAN`) for reading the remainder `rest` (or whole label) — both via physical Ring-2 angles (`Part 1`, phonotactics-invariant `200× SIGN_ANGLE_SHUF`) and non-parametrically against `(hand, c_0)`-matched running-text interior words (`Part 2`, `200× PROSE_MATCHED`). Does **not** test Form (b) (`o + X` start-line copying artifact at `308°`), 4-disc `1|2|3|4`, two-position thread words, or any non-thread procedure.

## 1. Pre-Registered Verdict — By the Letter First

**Summary verdict (`verdikt = "partly"`):** **Differences between first signs do not map to Ring-2 angle differences (refuted with verified power across `47/48` real-density-evaluable Part 1 cells); the dominant case — labels sharing the first sign `o` (`621/896 = 69.31%` in `ZL`, `519/771 = 67.32%` in `IT`, followed by `t` in `32.53%/33.53%` and `k` in `30.60%/31.98%`) — is invisible to Part 1 by construction and undecided in Part 2.**

1. **Exact real-density control gate (`PLANT_MATCHED_100` matching every `(page, hand, c_0)`'s exact real `ZL` informative count):**
   - **Part 1 (`48` cells):** **`47/48` PASS `197–200/200`** against `SIGN_ANGLE_SHUF` (and **`20/48` also pass `>= 196/200` at `50%` sparse signal** `PLANT_MATCHED_50`, including `rest GLOBAL_TOKEN 12|34 FIXED_Q` `197/200` & `ANY_Q` `197/200`, `rest GLOBAL_MACRO 12|34 FIXED_Q` `200/200`, `whole GLOBAL_TOKEN 12|34 FIXED_Q` `200/200`, and `16/36` three-disc cells). Only `1/48` (`whole PER_PAGE_12_34 ANY_Q`, `189/200`) misses `196/200` and is marked **`not evaluable`**. Because `d_0` is free (globally or per page) and `SIGN_ANGLE_SHUF` permutes the `17` Ring-2 places, any single sign (`o` alone) receives its exact optimal `d_0` in both real and null draws; Part 1 therefore specifically tests **angular differences between distinct first signs** (`o` vs `d, y, s, k, l, t, e, r, ...`).
   - **Part 2 (`2` metrics on `12|34`):** **`2/2` PASS `200/200`** against BOTH `PROSE_MATCHED` and `ARC_SHIFT` at BOTH `100%` signal (`token_diff_carry` `97.26%`, `type_carry` `96.50%` vs `29.34%`/`31.07%` prose) and `50%` sparse signal (`47.56%` & `45.64%`, `200/200`).
2. **Pre-registered `H_label_first_sign` results (`0/47` evaluable Part 1 cells pass; `0/2` Part 2 metrics pass in both `ZL` and `IT`):**
   - **Part 1 (`SIGN_ANGLE_SHUF`):** Zero of `47` evaluable cells clear `>= 196/200` in BOTH `ZL` and `IT`, and zero of `96` real rows reach `200/200`. Only `5` isolated single-transcription rows fall in `197–199/200` (all collapsing in the other transcription of the same sites):
     - `rest GLOBAL_TOKEN 1|23|4 D0 FIXED_Q`: `ZL` `40.32%` (`198/200`), `IT` `41.51%` (`57/200`).
     - `rest GLOBAL_MACRO 12|34 ANY_Q`: `IT` `58.41%` (`199/200`, `s = 5` signs), `ZL` `50.87%` (`151/200`, `s = 7`).
     - `rest GLOBAL_TOKEN 1|2|34 D2 FIXED_Q`: `IT` `40.00%` (`198/200`), `ZL` `35.15%` (`125/200`).
     - `whole GLOBAL_MACRO 12|34 FIXED_Q`: `IT` `46.93%` (`198/200`), `ZL` `47.34%` (`61/200`).
     - `whole GLOBAL_TOKEN 12|34 ANY_Q`: `IT` `47.36%` (`197/200`), `ZL` `44.86%` (`173/200`).
   - **Part 2 (`PROSE_MATCHED`):** `0/2` metrics clear `>= 196/200` in both transcriptions:
     - `token_diff_carry`: `ZL` `26.05%` (`n = 163`, `PROSE 43/200` [below `29.34%`], `ARC 138/200`), `IT` `35.21%` (`n = 137`, `PROSE 167/200` [`30.60%`], `ARC 200/200`).
     - `type_carry`: `ZL` `32.41%` (`n = 160`, `PROSE 119/200` [`31.07%`], `ARC 200/200`), `IT` `39.66%` (`n = 145`, `PROSE 197/200` [`31.05%`], `ARC 200/200` — single-transcription excess on `IT` not reproduced on `ZL` at the same label sites).

## 2. Startup Sanity Checks

1. **Canonical label counts:** `ZL = 896` (`46` multi-`c_0` pages), `IT = 771` (`44` multi-`c_0` pages), `0` leaked `ch`/`sh`/bench-gallows openers.
2. **Exact rasterizer verification:** `8,000` checks (`100` sampled words × `20` random turns × `4` groupings) matched `Region.holds` `100%` identically (`11` IEEE-754 `±1e-6°` boundary tolerance hits); `I290` `qokeeody`/`qokeody` verified on `12|34`, `1|2|34`, `12|3|4`.
3. **Vectorized scorer equivalence:** `GLOBAL_TOKEN`, `GLOBAL_MACRO`, and `PER_PAGE_12_34` (`FIXED_Q` & `ANY_Q`) matched naive scalar loops `100%` identically (`max_diff < 1e-12`).

## 3. Part A — Standalone Label Profile Shares & `o-` Share (`label_profiles.tsv`)

Dominant `o-` opening share among the tested canonical single-Ring-2 standalone labels:
- **`ZL` (`n = 896`):** **`621/896` (`69.31%`)** start with `o`; after `o`, the next character is `t` in `202` (`32.53%`), `k` in `190` (`30.60%`), `l` in `41` (`6.60%`), `r` in `27` (`4.35%`), `d` in `16` (`2.58%`).
- **`IT` (`n = 771`):** **`519/771` (`67.32%`)** start with `o`; after `o`, the next character is `t` in `174` (`33.53%`), `k` in `166` (`31.98%`), `l` in `38` (`7.32%`), `r` in `29` (`5.59%`), `d` in `13` (`2.50%`).

| Corpus | Target | Grouping | `n_tot` | `n_zero` (`%`) | `n_info` (`%`) | `n_joker` (`%`) |
|---|---|---|---:|---:|---:|---:|
| `ZL` | `rest` | `12\|34` | 896 | 211 (23.55%) | 443 (49.44%) | 242 (27.01%) |
| `ZL` | `rest` | `1\|2\|34` | 896 | 120 (13.39%) | 549 (61.27%) | 227 (25.33%) |
| `ZL` | `rest` | `1\|23\|4` | 896 | 88 (9.82%) | 625 (69.75%) | 183 (20.42%) |
| `ZL` | `rest` | `12\|3\|4` | 896 | 86 (9.60%) | 626 (69.87%) | 184 (20.54%) |
| `ZL` | `whole` | `12\|34` | 896 | 253 (28.24%) | 457 (51.00%) | 186 (20.76%) |
| `IT` | `rest` | `12\|34` | 771 | 170 (22.05%) | 379 (49.16%) | 222 (28.79%) |
| `IT` | `rest` | `1\|2\|34` | 771 | 100 (12.97%) | 460 (59.66%) | 211 (27.37%) |
| `IT` | `rest` | `1\|23\|4` | 771 | 76 (9.86%) | 518 (67.19%) | 177 (22.96%) |
| `IT` | `rest` | `12\|3\|4` | 771 | 77 (9.99%) | 519 (67.32%) | 175 (22.70%) |
| `IT` | `whole` | `12\|34` | 771 | 204 (26.46%) | 397 (51.49%) | 170 (22.05%) |

## 4. Part 1 Highlights (`12|34` & `PER_PAGE_12_34`; full `192`-row table in [label_ring2_angle.tsv](label_ring2_angle.tsv))

| Target | Scope | Mode | Eval? | `PLANT_100` (`ANG`) | `PLANT_50` (`ANG`) | `ZL` (`obs%`, `ANG`) | `IT` (`obs%`, `ANG`) |
|---|---|---|---|---|---|---|---|
| `rest` | `GLOBAL_TOKEN 12\|34` | `FIXED_Q` | yes | 100.0% (`200/200`) | 58.24% (`197/200`) | 39.73% (`36/200` [40.30]) | 44.59% (`154/200` [43.81]) |
| `rest` | `GLOBAL_TOKEN 12\|34` | `ANY_Q` | yes | 100.0% (`200/200`) | 60.95% (`197/200`) | 41.31% (`10/200` [42.10]) | 45.12% (`22/200` [45.70]) |
| `rest` | `GLOBAL_MACRO 12\|34` | `FIXED_Q` | yes | 100.0% (`200/200`) | 74.68% (`200/200`) | 44.09% (`158/200` [42.16]) | 54.64% (`192/200` [50.75]) |
| `rest` | `GLOBAL_MACRO 12\|34` | `ANY_Q` | yes | 100.0% (`200/200`) | 61.46% (`148/200`) | 50.87% (`151/200` [49.71]) | 58.41% (`199/200` [54.93]) |
| `whole` | `GLOBAL_TOKEN 12\|34` | `FIXED_Q` | yes | 100.0% (`200/200`) | 68.49% (`200/200`) | 42.23% (`101/200` [42.15]) | 45.59% (`193/200` [43.89]) |
| `whole` | `GLOBAL_TOKEN 12\|34` | `ANY_Q` | yes | 100.0% (`200/200`) | 63.68% (`92/200`) | 44.86% (`173/200` [44.30]) | 47.36% (`197/200` [45.97]) |
| `whole` | `GLOBAL_MACRO 12\|34` | `FIXED_Q` | yes | 100.0% (`200/200`) | 68.08% (`105/200`) | 47.34% (`61/200` [48.33]) | 46.93% (`198/200` [43.49]) |
| `whole` | `GLOBAL_MACRO 12\|34` | `ANY_Q` | yes | 100.0% (`200/200`) | 81.07% (`183/200`) | 55.34% (`43/200` [56.48]) | 49.34% (`168/200` [48.44]) |
| `rest` | `PER_PAGE_12_34` (`41`/`37` pgs) | `FIXED_Q` | yes | 100.0% (`200/200`) | 73.14% (`28/200`) | 58.03% (`5/200` [58.86]) | 64.05% (`53/200` [64.28]) |
| `rest` | `PER_PAGE_12_34` (`41`/`37` pgs) | `ANY_Q` | yes | 100.0% (`197/200`) | 93.05% (`176/200`) | 80.82% (`86/200` [80.85]) | 86.40% (`182/200` [85.20]) |
| `whole` | `PER_PAGE_12_34` (`36`/`34` pgs) | `FIXED_Q` | yes | 100.0% (`200/200`) | 75.44% (`168/200`) | 63.54% (`167/200` [62.91]) | 69.00% (`142/200` [68.49]) |
| `whole` | `PER_PAGE_12_34` (`36`/`34` pgs) | `ANY_Q` | **no** | 100.0% (`189/200`) | 92.66% (`110/200`) | 84.05% (`30/200` [84.51]) | 89.06% (`152/200` [88.29]) |

All `36` three-disc `rest` cells (`9` assignments × `GLOBAL_TOKEN`/`GLOBAL_MACRO` × `FIXED_Q`/`ANY_Q`) passed `PLANT_MATCHED_100` (`200/200`) and `0/36` cleared `>= 196/200` in both `ZL` and `IT` (complete rows in [label_ring2_angle.tsv](label_ring2_angle.tsv)).

## 5. Part 2 — Non-Parametric Within-`c_0` `12|34` Carry vs `PROSE_MATCHED` (`label_prose_matched.tsv`)

| Ref | Dataset | Metric | Eval? | `n_eval` | `obs_pct` | `PROSE_MATCHED` (`gt`) | `ARC_SHIFT` (`gt`) |
|---|---|---|---|---:|---:|---|---|
| `ZL` | `PLANT_MATCHED_100` | `token_diff_carry` | yes | 73 | 97.26% | 29.34% (`200/200`) | 55.30% (`200/200`) |
| `ZL` | `PLANT_MATCHED_100` | `type_carry` | yes | 80 | 96.50% | 31.07% (`200/200`) | 52.15% (`200/200`) |
| `ZL` | `PLANT_MATCHED_50` | `token_diff_carry` | yes | 114 | 47.56% | 29.34% (`200/200`) | 35.15% (`200/200`) |
| `ZL` | `PLANT_MATCHED_50` | `type_carry` | yes | 119 | 45.64% | 31.07% (`200/200`) | 32.08% (`200/200`) |
| `ZL` | `ZL` (real) | `token_diff_carry` | yes | 163 | 26.05% | 29.34% (`43/200`) | 24.68% (`138/200`) |
| `ZL` | `ZL` (real) | `type_carry` | yes | 160 | 32.41% | 31.07% (`119/200`) | 24.75% (`200/200`) |
| `IT` | `IT` (real) | `token_diff_carry` | yes | 137 | 35.21% | 30.60% (`167/200`) | 26.51% (`200/200`) |
| `IT` | `IT` (real) | `type_carry` | yes | 145 | 39.66% | 31.05% (`197/200`) | 26.49% (`200/200`) |

## 6. Honest Limits

- **`PROSE_MATCHED` Hand-4 fallback:** Hand 4 (Zodiac/astronomical pages) contributes `570/896` `ZL` (`441/771` `IT`) canonical labels but has far fewer running-text (`kind="P"`) interior words (`36` `ZL` / `31` `IT` `o-` interior words vs `214`/`169` needed; likewise `d, y` and rare `e, l, r` in Hand 4), so those Hand-4 strata fell back to corpus-wide `c_0`-matched running-text interior words. Because Hand 4 labels and corpus-wide prose come from different sections, the single-transcription `IT` `type_carry` excess (`197/200`, vs `ZL` `119/200` on the same sites) is not cross-transcription consistent and could reflect `IT`-specific label orthography/section differences (untested candidate).
- **Sparse-signal power on `PER_PAGE_12_34`:** `PER_PAGE_12_34` passes `PLANT_MATCHED_100` (`197–200/200` on `3/4` cells; `whole ANY_Q` `not evaluable` at `189/200`) but loses power at `50%` sparse signal (`28–176/200`), whereas global `12|34` and `16/36` three-disc cells plus both Part 2 metrics retain `>= 196/200` power even at `50%` sparse signal.
- **Operationalization scope:** Tests **Form (a)** of `popisek_jako_radek` on `box.wheel.thread` (`PROTOTYPE_CUTS`, `CLEAN`) only. Does **not** test **Form (b)** (`o + X` as a start-line copying artifact from `308°`, place `0` of Ring 2), multi-character openers (`ch, sh`, bench-gallows), 4-disc `1|2|3|4`, two-position thread words, or any non-thread procedure.
