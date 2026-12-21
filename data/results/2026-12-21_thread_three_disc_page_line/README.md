# Three-Disc Page-Turn + Line-Turn Reading on `box.wheel.thread` (`1|2|34`, `1|23|4`, `12|3|4`) (`disky_radek_stranka`) (I634)

```toml
datum = "2026-12-21"
jmeno = "thread_three_disc_page_line"
rodina = "thread_wheel"
co = "One operationalization of disky_radek_stranka directly on box.wheel.thread (TWO_TURN_GROUPINGS = 1|2|34, 1|23|4, 12|3|4; PROTOTYPE_CUTS = {whole, left, right}, CLEAN, 5-deg 72x72 grid = 5,184 cells): all 9 physical (page_pair, line_disc) assignments where two discs stay fixed relative to each other across an entire folio (d_page) while the third disc turns freely per line (d_line(l)), tested out-of-sample (split A even lines -> split B_diff odd lines excluding split-A word types) on Currier B (ZL_B, IT_B)"
otazka = "Under any of the 9 physical three-disc (page_pair, line_disc) assignments on box.wheel.thread, does a folio-wide fixed relative turn d_page fitted on even lines carry out-of-sample onto odd lines (excluding repeated word types) above 100x PAGE_SHUF_SYM, 100x CORPUS_LINE_SHUF, and 100x ARC_SHIFT_2D?"
mira = "Pre-registered H_three_disc_page_line: any evaluable configuration among the 9 assignments simultaneously >= 98/100 against all 3 nulls (PAGE_SHUF_SYM, CORPUS_LINE_SHUF, ARC_SHIFT_2D) on page_carry_diff in both ZL_B and IT_B, while retaining positive carry above PAGE_SHUF_SYM on the strict out-of-sample line_split_carry_diff diagnostic"
nula = "100x PAGE_SHUF_SYM (permuting d_page*(q) across folios with symmetric B(p) \\ A(q) exclusion), 100x CORPUS_LINE_SHUF (permuting intact whole lines across folios preserving line lengths and per-line d_line), and 100x ARC_SHIFT_2D (independent 2D toroidal shifts per word type)"
kontrola = "9 matched calibrated PLANT_3DISC controls (85% real ZL_B strictly 2D-informative words at random folio d_page + random line d_line / 15% OOV on the exact ZL_B folio/line/word skeleton): all 9/9 controls pass 100/100 on all 3 primary nulls (page_carry_diff 99.55-99.93% vs 67.89-91.72% nulls) and 100/100 on line_split_carry_diff (58.92-73.69% vs 39.39-53.59%)"
skript = "data/results/2026-12-21_thread_three_disc_page_line/thread_three_disc_page_line.py"
verdikt = "no"
vysledek = "Refutes this operationalization of disky_radek_stranka (one-thread reading on box.wheel.thread with two discs fixed across a folio and the third turning freely per line — the line turn is free per line; a key taken from the sign at the line is not tested, nor any non-thread procedure) across all 9/9 evaluable three-disc assignments: all 9/9 matched PLANT_3DISC controls pass 100/100 on every null and diagnostic, whereas 0/9 real Currier B assignments pass H_three_disc_page_line. Zero of 9 pass CORPUS_LINE_SHUF in either transcription (max 68/100 ZL_B on 1|23|4 D0, 95/100 IT_B on 12|3|4 D1), and all 18/18 real rows sit below PAGE_SHUF_SYM on the strict out-of-sample line_split_carry_diff diagnostic (0-19/100, 21.12-27.25% vs 22.86-29.02%). Also does not test 4-disc 1|2|3|4 reading, two-position thread words, or Currier A."
fakta = ["I634"]
skripty = ["data/results/2026-12-21_thread_three_disc_page_line/thread_three_disc_page_line.py"]
soubory = [
  "data/results/2026-12-21_thread_three_disc_page_line/plan.md",
  "data/results/2026-12-21_thread_three_disc_page_line/three_disc_profiles.tsv",
  "data/results/2026-12-21_thread_three_disc_page_line/three_disc_carry.tsv",
]
data_v_gitu = true
vyplneno = true
```

Directly calls `box.wheel.thread` (`TWO_TURN_GROUPINGS = ("1|2|34", "1|23|4", "12|3|4")`, `PROTOTYPE_CUTS = {whole, left, right}`, `CLEAN`, `ALL_RINGS`, `Composition.region`, `Region.holds`), `box.wheel.envelope`, and `box.wheel.arcs`. Pre-registration: [plan.md](plan.md) (committed before code at `dfc513b6`, seed `20261221`, zero parameter deviations). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

**Scope (one operationalization of `disky_radek_stranka`):** Tests whether one-thread reading on `box.wheel.thread` (`5°` `72 × 72` grid) carries a shared folio-wide relative angle `d_page` between two discs while the third disc turns freely per line `d_line(l)`. Does **not** test a line-initial sign explicitly setting `d_line`, 4-disc `1|2|3|4` reading, two-position thread words, Currier A, or non-thread wheel procedures.

## 1. Pre-Registered Verdict — By the Letter First

1. **Control gate (`9` matched `PLANT_3DISC` controls, `85%` real `ZL_B` strictly 2D-informative words / `15%` OOV on exact `ZL_B` skeleton):** **9/9 PASS `100/100` ON EVERY NULL AND DIAGNOSTIC.**
   - Across all `9` `(grouping, line_disc)` assignments, `PLANT_3DISC` reaches `99.55%–99.93%` on `page_carry_diff` vs `67.89–91.05%` `PAGE_SHUF_SYM` (`100/100`), `75.46–91.72%` `CORPUS_LINE_SHUF` (`100/100`), and `80.67–90.52%` `ARC_SHIFT_2D` (`100/100`), and `58.92%–73.69%` vs `39.39–53.59%` `PAGE_SHUF_SYM` (`100/100`) on strict out-of-sample `line_split_carry_diff`.
   - All `9/9` physical assignments are therefore **evaluable** with full power.
2. **Pre-registered `H_three_disc_page_line` verdict (`verdikt = "no"`):** **CLEANLY REFUTED (`0/9` assignments pass).**
   - **Zero of `9` assignments pass `CORPUS_LINE_SHUF` (`>= 98/100`) in either `ZL_B` or `IT_B`:** maximum `gt_cls` is `68/100` in `ZL_B` (`1|23|4 D0`: `58.99%` vs `58.72%`) and `95/100` in `IT_B` (`12|3|4 D1`: `60.83%` vs `59.91%`, where `ZL_B` is `63/100`).
   - **One assignment clears `PAGE_SHUF_SYM` and `ARC_SHIFT_2D` in both transcriptions (`1|23|4 D0`, `page=23|4; line=1`):** `58.99%` (`PS: 100/100 [58.13%]`, `ARC: 100/100 [56.45%]`) in `ZL_B` and `59.20%` (`PS: 100/100 [58.08%]`, `ARC: 100/100 [56.38%]`) in `IT_B`, yet it fails `CORPUS_LINE_SHUF` (`68/100` `ZL_B`, `92/100` `IT_B`) and sits *below* `PAGE_SHUF_SYM` on strict out-of-sample `line_split_carry_diff` (`27.16%` vs `28.03%`, `3/100` `ZL_B`; `26.98%` vs `27.55%`, `14/100` `IT_B`).
   - **Strict out-of-sample `line_split_carry_diff` (`ls`) fails on `18/18` real rows (`0–19/100` vs `PAGE_SHUF_SYM`):** real carry sits at `21.12%–27.25%` vs `PAGE_SHUF_SYM` `22.86%–29.02%` (`-0.46` to `-2.67 pp`, `0/100` on `14/18` rows), opposite in sign to all `9/9` `PLANT_3DISC` controls (`+7.87` to `+34.30 pp`, `100/100`).

## 2. Startup Sanity Checks

1. **Exact 2D rasterizer verification:** Across `100` sampled Currier B words × `20` random `(d1, d2)` grid points × `3` groupings (`6,000` checks), the fast 2D rasterizer matched `any(comp.region(g).holds((5.0*i1, 5.0*i2)))` `100%` identically (with `±1e-6°` boundary tolerance for one IEEE-754 boundary rounding point at `dals 1|2|34 (62, 65)` where `282.1 + 325.0 - 360.0 = 247.10000000000002` against right edge `247.1`).
2. **`I290` anchor check:** `qokeeody` and `qokeody` both verified active at `(0°, -30°)` on `1|2|34` and at `(-30°, -30°)` on `12|3|4`.

## 3. Part A — 2D Three-Disc Profile Shares (`three_disc_profiles.tsv`)

Adding a second relative turn cuts impossible (`zero`) tokens sharply relative to two-disc `12|34` (`22.66%/22.91%` in `I629`) while keeping `56%–69%` of Currier B tokens strictly 2D-informative with mean active area `22.7%–27.9%` of the `72 × 72` torus (`23%–29%` full-torus jokers):

| Corpus | Grouping | `n_tot` | `n_zero` (`%`) | `n_info` (`%`) | `mean_area_pct` | `n_joker` (`%`) |
|---|---|---:|---:|---:|---:|---:|
| `ZL_B` | `1\|2\|34` | 22,894 | 3,355 (14.65%) | 12,863 (56.19%) | 22.70% | 6,676 (29.16%) |
| `ZL_B` | `1\|23\|4` | 22,894 | 2,154 (9.41%) | 15,003 (65.53%) | 26.77% | 5,737 (25.06%) |
| `ZL_B` | `12\|3\|4` | 22,894 | 2,020 (8.82%) | 15,260 (66.66%) | 27.85% | 5,614 (24.52%) |
| `IT_B` | `1\|2\|34` | 22,526 | 3,278 (14.55%) | 13,020 (57.80%) | 22.68% | 6,228 (27.65%) |
| `IT_B` | `1\|23\|4` | 22,526 | 2,058 (9.14%) | 15,226 (67.59%) | 26.76% | 5,242 (23.27%) |
| `IT_B` | `12\|3\|4` | 22,526 | 1,922 (8.53%) | 15,469 (68.67%) | 27.85% | 5,135 (22.80%) |

## 4. Part B & C — Out-of-Sample Page Carry & Line-Split Diagnostic (`three_disc_carry.tsv`)

All `9` physical `(page_pair, line_disc)` assignments evaluated on Currier B (`ZL_B`, `IT_B`) and their own matched `PLANT_3DISC` control (`100×` nulls throughout):

| Grouping | `line_disc` | Assignment | Corpus | `n_b_diff` | `carry_pct` | `PS` mean (`gt_ps`) | `CLS` mean (`gt_cls`) | `ARC` mean (`gt_arc`) | `n_ls` | `ls_pct` | `ls_ps` mean (`gt_ls_ps`) |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `1\|2\|34` | `D2` | `page=1\|2;line=34` | `ZL_B` | 3,946 | 59.13% | 59.18% (46/100) | 59.55% (24/100) | 58.84% (83/100) | 1,577 | 21.66% | 23.51% (0/100) |
| `1\|2\|34` | `D2` | `page=1\|2;line=34` | `IT_B` | 4,014 | 58.94% | 58.90% (60/100) | 59.07% (42/100) | 58.67% (84/100) | 1,620 | 21.12% | 22.86% (0/100) |
| `1\|2\|34` | `D2` | `page=1\|2;line=34` | `PLANT_3DISC` | 4,395 | 99.73% | 91.05% (100/100) | 91.72% (100/100) | 86.96% (100/100) | 1,845 | 58.92% | 51.05% (100/100) |
| `1\|2\|34` | `D1` | `page=1\|34;line=2` | `ZL_B` | 3,946 | 47.62% | 47.17% (82/100) | 47.73% (45/100) | 45.30% (100/100) | 1,577 | 21.97% | 23.86% (0/100) |
| `1\|2\|34` | `D1` | `page=1\|34;line=2` | `IT_B` | 4,014 | 47.48% | 46.94% (86/100) | 47.46% (51/100) | 45.13% (100/100) | 1,620 | 22.14% | 23.67% (0/100) |
| `1\|2\|34` | `D1` | `page=1\|34;line=2` | `PLANT_3DISC` | 3,676 | 99.93% | 67.89% (100/100) | 75.46% (100/100) | 80.67% (100/100) | 1,434 | 73.69% | 39.39% (100/100) |
| `1\|2\|34` | `D0` | `page=2\|34;line=1` | `ZL_B` | 3,946 | 58.93% | 58.46% (92/100) | 58.73% (63/100) | 57.63% (100/100) | 1,577 | 23.45% | 23.91% (19/100) |
| `1\|2\|34` | `D0` | `page=2\|34;line=1` | `IT_B` | 4,014 | 58.99% | 58.15% (100/100) | 58.39% (87/100) | 57.27% (100/100) | 1,620 | 22.69% | 23.40% (7/100) |
| `1\|2\|34` | `D0` | `page=2\|34;line=1` | `PLANT_3DISC` | 4,276 | 99.76% | 89.71% (100/100) | 91.12% (100/100) | 86.56% (100/100) | 1,728 | 62.48% | 51.08% (100/100) |
| `1\|23\|4` | `D2` | `page=1\|23;line=4` | `ZL_B` | 4,495 | 57.14% | 56.41% (95/100) | 57.12% (52/100) | 55.57% (100/100) | 1,888 | 25.61% | 27.24% (0/100) |
| `1\|23\|4` | `D2` | `page=1\|23;line=4` | `IT_B` | 4,573 | 57.10% | 56.11% (99/100) | 57.16% (46/100) | 55.59% (100/100) | 1,933 | 25.41% | 26.73% (0/100) |
| `1\|23\|4` | `D2` | `page=1\|23;line=4` | `PLANT_3DISC` | 4,317 | 99.80% | 86.77% (100/100) | 89.01% (100/100) | 89.43% (100/100) | 1,771 | 67.06% | 51.58% (100/100) |
| `1\|23\|4` | `D1` | `page=1\|4;line=23` | `ZL_B` | 4,495 | 60.26% | 59.56% (96/100) | 60.42% (40/100) | 57.58% (100/100) | 1,888 | 26.85% | 28.22% (0/100) |
| `1\|23\|4` | `D1` | `page=1\|4;line=23` | `IT_B` | 4,573 | 60.14% | 59.48% (93/100) | 60.11% (49/100) | 57.68% (100/100) | 1,933 | 26.89% | 28.08% (0/100) |
| `1\|23\|4` | `D1` | `page=1\|4;line=23` | `PLANT_3DISC` | 4,393 | 99.66% | 89.46% (100/100) | 90.61% (100/100) | 90.52% (100/100) | 1,828 | 63.96% | 52.61% (100/100) |
| `1\|23\|4` | `D0` | `page=23\|4;line=1` | `ZL_B` | 4,495 | 58.99% | 58.13% (100/100) | 58.72% (68/100) | 56.45% (100/100) | 1,888 | 27.16% | 28.03% (3/100) |
| `1\|23\|4` | `D0` | `page=23\|4;line=1` | `IT_B` | 4,573 | 59.20% | 58.08% (100/100) | 58.52% (92/100) | 56.38% (100/100) | 1,933 | 26.98% | 27.55% (14/100) |
| `1\|23\|4` | `D0` | `page=23\|4;line=1` | `PLANT_3DISC` | 4,250 | 99.84% | 88.17% (100/100) | 89.54% (100/100) | 88.51% (100/100) | 1,733 | 66.24% | 51.67% (100/100) |
| `12\|3\|4` | `D2` | `page=12\|3;line=4` | `ZL_B` | 4,580 | 57.48% | 57.37% (59/100) | 58.08% (12/100) | 56.25% (100/100) | 1,914 | 25.15% | 27.82% (0/100) |
| `12\|3\|4` | `D2` | `page=12\|3;line=4` | `IT_B` | 4,664 | 57.82% | 57.41% (83/100) | 57.73% (60/100) | 56.19% (100/100) | 1,972 | 26.06% | 27.82% (0/100) |
| `12\|3\|4` | `D2` | `page=12\|3;line=4` | `PLANT_3DISC` | 4,257 | 99.76% | 87.29% (100/100) | 89.05% (100/100) | 88.85% (100/100) | 1,737 | 67.61% | 52.90% (100/100) |
| `12\|3\|4` | `D1` | `page=12\|4;line=3` | `ZL_B` | 4,580 | 60.25% | 59.62% (95/100) | 60.07% (63/100) | 57.60% (100/100) | 1,914 | 27.25% | 28.97% (0/100) |
| `12\|3\|4` | `D1` | `page=12\|4;line=3` | `IT_B` | 4,664 | 60.83% | 59.60% (100/100) | 59.91% (95/100) | 57.54% (100/100) | 1,972 | 27.00% | 29.02% (0/100) |
| `12\|3\|4` | `D1` | `page=12\|4;line=3` | `PLANT_3DISC` | 4,374 | 99.86% | 88.10% (100/100) | 89.71% (100/100) | 89.12% (100/100) | 1,794 | 67.60% | 52.94% (100/100) |
| `12\|3\|4` | `D0` | `page=3\|4;line=12` | `ZL_B` | 4,580 | 61.62% | 60.88% (98/100) | 61.66% (50/100) | 58.19% (100/100) | 1,914 | 26.26% | 28.83% (0/100) |
| `12\|3\|4` | `D0` | `page=3\|4;line=12` | `IT_B` | 4,664 | 61.53% | 60.77% (97/100) | 61.29% (68/100) | 58.17% (100/100) | 1,972 | 26.81% | 28.83% (0/100) |
| `12\|3\|4` | `D0` | `page=3\|4;line=12` | `PLANT_3DISC` | 4,436 | 99.55% | 88.89% (100/100) | 91.19% (100/100) | 89.25% (100/100) | 1,826 | 65.99% | 53.59% (100/100) |

## 5. Interpretation and Honest Limits

- **Why `ARC_SHIFT_2D` (`83–100/100`) and `PAGE_SHUF_SYM` (`46–100/100`) sit below real while `CORPUS_LINE_SHUF` (`12–95/100`) matches real:** `ARC_SHIFT_2D` destroys shared 2D word-type geometry across the corpus (similar to `ARC_SHIFT` in `I628`–`I629`). `CORPUS_LINE_SHUF` keeps intact real lines and destroys *only* folio-level co-occurrence of lines, and real Currier B sits squarely inside `CORPUS_LINE_SHUF` across all `9/9` assignments (whereas every `PLANT_3DISC` control exceeds `CORPUS_LINE_SHUF` by `+8.0` to `+24.5 pp`, `100/100`).
- **Diagnostic note on `ls` (`0–19/100` vs `PAGE_SHUF_SYM`) and `1|23|4 D0` (`PS 100/100`, `CLS 68/92`):** Because all `18/18` real rows sit below `PAGE_SHUF_SYM` on `line_split_carry_diff` in the same direction (by `-0.5` to `-2.7 pp`, mean `~1.7 pp`), this uniform offset is likely a property of the null rather than of the manuscript (similar to `I628` before symmetric exclusion). An untested candidate is folio vocabulary/register drift (`I112`): removing `split A(p)` word types from `split B(p)` removes more frequent words shared across lines of the same folio than removing `split A(q)` of a different folio does, which can shift both `page_carry_diff` and `line_split_carry_diff` relative to `PAGE_SHUF_SYM` without creating any excess over `CORPUS_LINE_SHUF`. Relative to the `PLANT_3DISC` gain (`+7.9` to `+34.3 pp`, `100/100`), this `~1.7 pp` offset is small and does not threaten the verdict (which already fails `CORPUS_LINE_SHUF` on `0/9` assignments), though it made the secondary criterion "beat `PAGE_SHUF_SYM` on `ls`" stricter by that shift than intended.
- **Limits:**
  - Tests one operationalization of `disky_radek_stranka`: one-thread reading on `box.wheel.thread` (`PROTOTYPE_CUTS = {whole, left, right}`, `CLEAN`, `5°` grid) where two discs stay fixed relative to each other across a folio and the third turns freely per line.
  - Does not test a line-initial sign or word explicitly setting `d_line`, 4-disc `1|2|3|4` reading, two-position thread words (`I628`/`I629`) generalized to three discs, Currier A, or non-thread procedures.
