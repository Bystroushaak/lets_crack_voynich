# Fixed-Angle Two-Position Thread Words (`180°` Diameter, `90°` Cross, and Pink-`v` Cross) on `box.wheel.thread` (`12|34`) (I629)

```toml
datum = "2026-12-21"
jmeno = "thread_fixed_angle"
rodina = "thread_two_position"
co = "Fixed-angle two-position thread words (theta_2 = theta_1 + phi: 180-deg straight diameter, 0/180-deg diameter, 90-deg perpendicular cross, and drawn pink-v cross) directly on box.wheel.thread (12|34, PROTOTYPE_CUTS = {whole, left, right}, CLEAN) and box.wheel.arcs, testing out-of-sample within-paragraph turn carry on Currier B"
otazka = "When a two-position thread word binds its second thread position to the first by a fixed physical angle phi (180-deg straight diameter, 0/180-deg, 90-deg cross, or drawn pink-v cross), does it preserve sharp 12|34 delta arcs and recover a shared paragraph turn delta that carries across alternating lines on non-repeated word types?"
mira = "Pre-registered H_fixed_angle_thread: para_carry_diff (alternating-line split A -> split B within Currier B paragraphs excluding repeated word types) >= 98/100 against ARC_SHIFT, LINE_DEAL, and symmetric PARA_SHUF_SYM in both ZL_B and IT_B; secondary adj_carry_diff, para_best_cov, and profile sharpness"
nula = "100x ARC_SHIFT (independent circular arc shift per word type), 100x LINE_DEAL (within-page token deal preserving line/paragraph lengths), 100x PARA_SHUF_SYM (symmetric permuted paragraph turn excluding split A(q) types of the permuted training paragraph, plus legacy PARA_SHUF_STD for I628 continuity)"
kontrola = "Calibrated PLANT_DIAMETER_PARA on exact ZL_B folio/paragraph/line skeleton (360/360 valid deltas, 85% wheel [50% DIAMETER_180 + 50% BASELINE_1T] / 15% OOV at random delta_p per paragraph): passes 100/100 on all 3 nulls for BASELINE_1T, DIAMETER_180 (61.63%), and DIAMETER_0_180 (79.64%), and 100/100 on all 3 primary para_carry_diff nulls for CROSS_90 (69.80%, adj_diff 99/96); misses gate on PINK_CROSS (D:63/100, PS_SYM:48/100 at 60-61% joker share -> marked not evaluable)"
skript = "data/results/2026-12-21_thread_fixed_angle/thread_fixed_angle.py"
verdikt = "vyvraceno"
vysledek = "0/3 evaluated fixed-angle profiles pass H_fixed_angle_thread (DIAMETER_180, DIAMETER_0_180, CROSS_90 cleanly refuted on both LINE_DEAL and PARA_SHUF_SYM in both ZL_B and IT_B; PINK_CROSS marked not evaluable). Symmetric PARA_SHUF_SYM eliminates the downward selection bias seen in I628 on BASELINE_1T (4/100 -> 50/100 ZL, 2/100 -> 31/100 IT)."
fakta = ["I629"]
skripty = ["data/results/2026-12-21_thread_fixed_angle/thread_fixed_angle.py"]
soubory = [
  "data/results/2026-12-21_thread_fixed_angle/plan.md",
  "data/results/2026-12-21_thread_fixed_angle/fixed_angle_profiles.tsv",
  "data/results/2026-12-21_thread_fixed_angle/fixed_angle_carry.tsv",
]
data_v_gitu = true
vyplneno = true
```

Directly calls `box.wheel.thread` (`PROTOTYPE_CUTS = {whole, left, right}`, `grouping = "12|34"`, `same = CLEAN`, `RINGS = ALL_RINGS`), `box.wheel.arcs` (`meet`, `shifted`, `merged`), and `box.wheel.angle_rings.load()` (for the four drawn pink-`v` angles). Pre-registration: [plan.md](plan.md) (committed before code at `a85b5ef9`, seed `20261221`, zero parameter deviations). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

## 1. Pre-Registered Verdict (`H_fixed_angle_thread`) — By the Letter

Pre-registered decision criterion (`plan.md` §3–§4):
1. `PLANT_DIAMETER_PARA` must clear `>= 98/100` against all three nulls (`ARC_SHIFT`, `LINE_DEAL`, `PARA_SHUF_SYM`) on `para_carry_diff` and `adj_carry_diff` for both `DIAMETER_180` and `DIAMETER_0_180` (**MET: `100/100` on every null and both metrics**). Any profile whose positive control misses its gate is marked **`not evaluable`**.
2. Among evaluated profiles, `H_fixed_angle_thread` passes iff any profile simultaneously clears `>= 98/100` against all three nulls (`ARC_SHIFT`, `LINE_DEAL`, `PARA_SHUF_SYM`) on `para_carry_diff` in both `ZL_B` and `IT_B`.

**Verdict: REFUTED (`0/3` evaluated profiles pass; `PINK_CROSS` marked `not evaluable`).**
- **`DIAMETER_180` (`phi = 180°`, opposite ends of one straight thread across the center):** Passes `PLANT_DIAMETER_PARA` `100/100` on all nulls (`61.63%` vs `47.39 / 52.70 / 48.81%`). On real Currier B, misses both `LINE_DEAL` (`94/100` ZL, `93/100` IT) and `PARA_SHUF_SYM` (`71/100` ZL `34.67%` vs `34.31%`; `78/100` IT `34.93%` vs `34.46%`). **Refuted.**
- **`DIAMETER_0_180` (`phi ∈ {0°, 180°}`, same or opposite end of one straight thread):** Passes `PLANT_DIAMETER_PARA` `100/100` on all nulls (`79.64%` vs `55.36 / 60.11 / 55.04%`). On real Currier B, misses both `LINE_DEAL` (`94/100` ZL, `69/100` IT) and `PARA_SHUF_SYM` (`73/100` ZL `36.80%` vs `36.43%`; `39/100` IT `36.08%` vs `36.33%`). **Refuted.**
- **`CROSS_90` (`phi ∈ {0°, 90°, 180°, 270°}`, two perpendicular threads):** Clears `100/100` on all three primary `para_carry_diff` nulls under `PLANT_DIAMETER_PARA` (`69.80%` vs `60.86 / 64.42 / 63.34%`; secondary `adj_diff` `99/100` ARC, `96/100` DEAL, noting `PLANT_DIAMETER_PARA` plants `{0°, 180°}` rather than `{90°, 270°}` specifically). On real Currier B, misses both `LINE_DEAL` (`71/100` ZL, `59/100` IT) and `PARA_SHUF_SYM` (`86/100` ZL `40.71%` vs `39.98%`; `82/100` IT `40.50%` vs `39.93%`). **Refuted.**
- **`PINK_CROSS` (`phi = 0°` plus the `12` non-zero pairwise angular offsets of the `4` drawn pink `v` pointers: `80.5°, 89.9°, 94.2°, 95.4°, 170.4°, 174.7°, 185.3°, 189.6°, 264.6°, 265.8°, 270.1°, 279.5°`):** **`Not evaluable`** — `PLANT_DIAMETER_PARA` misses the control gate (`LINE_DEAL 63/100`, `PARA_SHUF_SYM 48/100`, `adj_diff DEAL 7/100`) as `60.09–60.85%` of Currier B tokens collapse into `360°` jokers with `156.8–157.8°` mean remaining width (and `PLANT_DIAMETER_PARA` did not plant non-`180°` pink-cross offsets). For completeness, real `PINK_CROSS` also sits inside `PARA_SHUF_SYM` (`ZL_B 86/100`, `IT_B 28/100`).

## 2. Startup Sanity Checks

1. **Exact `I290` & rasterizer check:** `qokeeody` and `qokeody` are both active at `delta = -30°` in `BASELINE_1T` and `DIAMETER_0_180`; the fast `1°` rasterizer matched `thread.turns` `100%` identically.
2. **Exact fixed-angle interval algebra (`phi = 0°`):** On `200/200` sampled Currier B words, combining `(A_1, B_1)` and `(A_2, B_2)` at `phi = 0°` was an exact subset of unconstrained `GENERAL_2POS` (strictly tighter on `137/200` words).

## 3. Part A — Profile Sharpness & Joker Collapse (`fixed_angle_profiles.tsv`)

Binding `theta_2 = theta_1 + 180°` completely avoids `I628`'s `GENERAL_2POS` joker collapse (`75.6–76.9%`): `DIAMETER_180` actually increases strictly `delta`-informative tokens above `BASELINE_1T` (`50.48%` vs `47.50%` in `ZL_B`, `52.01%` vs `48.81%` in `IT_B`) while keeping `360°` jokers near `31%` and mean arc width sharp (`107.8–108.2°`). Adding more angles (`0/180°` -> `90°` cross -> `12`-offset `PINK_CROSS`) progressively inflates jokers from `31.3%` to `60.9%`.

| Corpus | Profile | Total tok | Impossible (`0°`) | `delta`-informative (`1–359°`) | Mean arc width | Joker (`360°`) |
|---|---|---:|---:|---:|---:|---:|
| `ZL_B` | `BASELINE_1T` | 22,894 | 22.66% (5,187) | 47.50% (10,875) | 94.35° | 29.84% (6,832) |
| `ZL_B` | `DIAMETER_180` | 22,894 | 18.21% (4,168) | 50.48% (11,557) | 107.81° | 31.31% (7,169) |
| `ZL_B` | `DIAMETER_0_180` | 22,894 | 15.01% (3,437) | 43.93% (10,058) | 125.10° | 41.05% (9,399) |
| `ZL_B` | `CROSS_90` | 22,894 | 10.20% (2,336) | 37.69% (8,628) | 130.07° | 52.11% (11,930) |
| `ZL_B` | `PINK_CROSS` | 22,894 | 6.59% (1,509) | 32.56% (7,454) | 156.76° | 60.85% (13,931) |
| `IT_B` | `BASELINE_1T` | 22,526 | 22.91% (5,160) | 48.81% (10,994) | 94.82° | 28.29% (6,372) |
| `IT_B` | `DIAMETER_180` | 22,526 | 16.46% (3,707) | 52.01% (11,716) | 108.17° | 31.53% (7,103) |
| `IT_B` | `DIAMETER_0_180` | 22,526 | 14.92% (3,360) | 45.39% (10,224) | 125.35° | 39.70% (8,942) |
| `IT_B` | `CROSS_90` | 22,526 | 9.97% (2,245) | 38.86% (8,754) | 130.32° | 51.17% (11,527) |
| `IT_B` | `PINK_CROSS` | 22,526 | 6.34% (1,429) | 33.57% (7,561) | 157.83° | 60.09% (13,536) |

## 4. Part B & C — Paragraph Coherence & Out-of-Sample Carry (`fixed_angle_carry.tsv`)

All nulls are `100×`. Primary metric is `para_carry_diff` (`split A` odd-indexed lines -> `split B` even-indexed lines within each Currier B paragraph, strictly on `delta`-informative tokens whose word type does not appear in the training split).

| Corpus | Profile | `n` (`carry_diff`) | `para_best` (A / D) | **`para_carry_diff`** | `ARC_SHIFT` | `LINE_DEAL` | **`PARA_SHUF_SYM`** | `PARA_SHUF_STD` | `adj_diff` (A / D) | Status |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `ZL_B` | `BASELINE_1T` | 3,938 | 53.11% (100/100) | 27.76% | 99/100 (26.13%) | 55/100 (27.72%) | **50/100 (27.76%)** | 4/100 (28.77%) | 27.40% (79/48) | baseline |
| `ZL_B` | `DIAMETER_180` | 4,087 | 58.03% (100/100) | 34.67% | 100/100 (30.14%) | 94/100 (33.52%) | **71/100 (34.31%)** | 28/100 (35.12%) | 33.99% (100/94) | **refuted** |
| `ZL_B` | `DIAMETER_0_180` | 3,598 | 61.69% (100/100) | 36.80% | 100/100 (34.32%) | 94/100 (35.56%) | **73/100 (36.43%)** | 53/100 (36.74%) | 37.07% (96/100) | **refuted** |
| `ZL_B` | `CROSS_90` | 3,154 | 65.50% (100/100) | 40.71% | 100/100 (37.55%) | 71/100 (40.27%) | **86/100 (39.98%)** | 19/100 (41.33%) | 40.84% (100/100) | **refuted** |
| `ZL_B` | `PINK_CROSS` | 2,654 | 76.20% (100/98) | 51.21% | 100/100 (44.51%) | 100/100 (48.75%) | 86/100 (50.23%) | 88/100 (50.13%) | 51.38% (100/100) | *not evaluable* |
| `IT_B` | `BASELINE_1T` | 3,998 | 53.06% (100/100) | 27.84% | 98/100 (25.90%) | 54/100 (27.70%) | **31/100 (28.23%)** | 2/100 (28.90%) | 27.86% (92/80) | baseline |
| `IT_B` | `DIAMETER_180` | 4,151 | 58.09% (100/100) | 34.93% | 100/100 (30.46%) | 93/100 (33.82%) | **78/100 (34.46%)** | 28/100 (35.37%) | 34.30% (100/97) | **refuted** |
| `IT_B` | `DIAMETER_0_180` | 3,661 | 61.71% (100/100) | 36.08% | 98/100 (34.15%) | 69/100 (35.65%) | **39/100 (36.33%)** | 27/100 (36.51%) | 36.85% (99/96) | **refuted** |
| `IT_B` | `CROSS_90` | 3,217 | 65.40% (100/100) | 40.50% | 99/100 (37.27%) | 59/100 (40.28%) | **82/100 (39.93%)** | 16/100 (41.16%) | 40.44% (99/97) | **refuted** |
| `IT_B` | `PINK_CROSS` | 2,712 | 76.31% (100/97) | 50.52% | 100/100 (44.95%) | 97/100 (48.84%) | 28/100 (50.98%) | 38/100 (50.76%) | 51.53% (100/100) | *not evaluable* |
| `PLANT_DIAMETER_PARA` | `BASELINE_1T` | 5,978 | 71.60% (100/100) | **51.17%** | **100/100** (39.30%) | **100/100** (42.98%) | **100/100 (39.98%)** | 100/100 (42.98%) | 46.65% (100/100) | control PASS |
| `PLANT_DIAMETER_PARA` | `DIAMETER_180` | 5,423 | 81.18% (100/100) | **61.63%** | **100/100** (47.39%) | **100/100** (52.70%) | **100/100 (48.81%)** | 100/100 (52.04%) | 57.84% (100/100) | control PASS |
| `PLANT_DIAMETER_PARA` | `DIAMETER_0_180` | 4,646 | 93.45% (100/100) | **79.64%** | **100/100** (55.36%) | **100/100** (60.11%) | **100/100 (55.04%)** | 100/100 (57.19%) | 66.86% (100/100) | control PASS |
| `PLANT_DIAMETER_PARA` | `CROSS_90` | 2,682 | 92.31% (100/100) | **69.80%** | **100/100** (60.86%) | **100/100** (64.42%) | **100/100 (63.34%)** | 100/100 (63.31%) | 65.31% (99/96) | primary PASS |
| `PLANT_DIAMETER_PARA` | `PINK_CROSS` | 1,536 | 94.81% (100/81) | 70.57% | 100/100 (65.94%) | 63/100 (70.14%) | 48/100 (70.66%) | 90/100 (69.31%) | 69.48% (97/7) | control FAIL |

## 5. Diagnostic Notes

1. **Contrast between `ARC_SHIFT` and `PARA_SHUF_SYM`:** As in `I296` and `I628`, real profiles clear `ARC_SHIFT` (`98–100/100`) while staying inside `PARA_SHUF_SYM` (`31–86/100`, with a margin of `-0.25` to `+0.73 pp` vs `+12.82` to `+24.60 pp` on `PLANT_DIAMETER_PARA`). `ARC_SHIFT` destroys shared corpus-wide arc alignment across frequent Currier B word types, whereas `PARA_SHUF_SYM` preserves every word's exact wheel arc and tests whether a paragraph's own fitted `delta` carries across its lines better than another paragraph's fitted `delta`.
2. **Symmetric `PARA_SHUF_SYM` vs. legacy `PARA_SHUF_STD` (methodological check on `I628`):** Excluding `split A(q)` (the training set of the permuted turn `delta_q*`) instead of `split A(p)` removes the systematic `+0.3` to `+1.4 pp` upward null shift seen under `PARA_SHUF_STD`: on `BASELINE_1T`, real `ZL_B` moves from `4/100` (`27.76%` vs `28.77%`) to the exact median `50/100` (`27.76%` vs `27.76%`), and `IT_B` moves from `2/100` to `31/100`. Across all three evaluated fixed-angle profiles, `PARA_SHUF_STD` ranks `16–53/100` move to neutral `39–86/100` under `PARA_SHUF_SYM`. (Note: `I628`'s `QO_ONLY` subset itself was not re-evaluated here; this directly confirms the existence of the `diff_word` conditioning shift on `BASELINE_1T` and fixed-angle profiles.)

## 6. Limits & Uncovered Scope

- Directly closes the fixed-angle two-position thread branch (`180°` straight diameter, `0/180°`, and `90°` perpendicular cross) for a shared paragraph-level `12|34` turn `delta` on `box.wheel.thread` (`PROTOTYPE_CUTS = {whole, left, right}`, `CLEAN`).
- `PINK_CROSS` (`12` non-zero pairwise pink-`v` offsets) is `not evaluable` at the `box.wheel.thread` glyph-span width because `60–61%` of tokens collapse to `360°` jokers and `PLANT_DIAMETER_PARA` misses the control gate (`D:63/100`, `PS_SYM:48/100`).
- Does not test other disc groupings (`1|2|34`, `1|23|4`, `12|3|4`), per-word dynamic `delta` changes (where `para_carry_diff` is blind by construction), or fixed-angle rules that couple `phi` explicitly to the previous word rather than allowing a static union of offsets.
