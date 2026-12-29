# 2026-11-24 bench_choice

```toml
name = "bench_choice"
date = 2026-11-24
what = "Does the bench carry a choice, or is it spelling? How many bits of the choice \"bench / spelled-out run of `e`\" remain after the surroundings (A), where the text writes both (B), the opener (sign of place 16 + gallows) against the ligature (`e` + sign + `e`) with a check that passes (C ii), and whether the gallows in a bench lies in the row nearest to place 16 or to the sign before it (C iii)"
question = "Is the choice of a bench given by the surroundings (sign before, sign after, position in the word, end of the previous word, position in the line, page, language A/B), or does a choice remain by which information enters? Where does the remainder sit? How many `e` does the bench absorb on which side (opener against ligature)?"
measure = "A: bits per occurrence that remain after the conditions, as log loss on held-out data (5 random parts): one condition by Dirichlet smoothing (alpha 2), all conditions by a tree over categories (sklearn HistGradientBoosting), plus the word frame (the word with the run cut out) smoothed towards the tree's prediction. B: in frames written both ways, the share of benches by class of surroundings. C ii: for each shape e^m X e^n (m, n 0 to 2) the mean log-likelihood of the pair (left neighbour, right neighbour) of benches by the spelled-out shapes of the same gallows (jointly, smoothed towards the product of the sides, backoff 20); the shape with the highest wins; ligature margin = best shape with n ≥ 1 minus best with n = 0. C iii: share of benches by distance of the gallows from place 16 and agreement of the gallows with the sign nearest in the row to the sign before it."
null = "A: choices dealt among occurrences of the same local surroundings (G: sign before, sign after, position, gallows; CH: the same with run length; SH: first three), 10 draws. B: benches dealt inside each frame, 1,000 draws. C iii: benches dealt inside the sign before, 1,000 draws. C ii: the null is the set of planted shapes (the measure must pick the planted one)."
control = "A (box.control): on the real places and surroundings of the manuscript invented choices, a rule (majority of the manuscript in the cell sign before, sign after, position, end of the previous word, gallows: spelling, truth 0 bit), a coin (1 bit) and half and half (truth 0.811); 3 draws each; passed (rule 0.14 to 0.16 bit = floor of the estimator, coin 1.01 to 1.05, half and half 0.85 to 0.90). C ii (box.control): a book without words with a bench, with as many places of the shape e^m X e^n as the book has benches (at most 40 % of the places of the shape), rewritten to a bench, 10 texts per shape; passed for all plantable shapes (X, Xe, Xee, eX: picked 10 of 10, both sides correct 10 of 10); post hoc also the small `eXe` (47 benches) 10 of 10, `eeX` (55) not always. Without scribe errors."
script = "workbench/b0/2026-11-24_lavice/bench_choice.py (entropy, both, opener, nearest)"
commit = "see git log"
verdict = "partly: the bench gallows is for the most part the spelling of the context and of the seam, about 0.2 bit of choice per occurrence remains (language A more, B less); `ch` against `ee` is spelling; the tuft `sh` against `ch` is almost a free choice. An opener no, the ligature `e` + sign + `e` holds for the book and language B; in language A the bench stands where the bare gallows would (no `e` absorbs it). The gallows nearest to place 16: weak; nearest to the sign before: no."
result = "A (bits after all conditions, floor of the rule in brackets): G 0.39 (0.16) from H0 0.71, language A 0.62, B 0.28; CH 0.28 (0.14) from 0.83; SH 0.78 (0.16) from 0.88; which gallows is in the bench: H0 1.54, conditions take at most 0.12 (first line), as for the bare sign (1.43). C ii: book `eXe` −6.60 against opener `eX` −7.04 bit per bench (margin +0.44), k/t +0.60, p/f −0.04, language A wins `X` (−0.31), B `eXe` (+0.23). B: in 216 frames written both ways (7,253 places) benches after `-n/-r/-s` from +14.1, first word of the line from −11.8, even inside a word after `-n/-r/-s` from +4.0. C iii: share of benches t 0.259, f 0.254, p 0.201, k 0.152; agreement with the nearest to the sign before 0.424 against 0.474 dealt (from −3.0)."
facts = ["I383", "I384", "I385"]
files = ["entropy_run.txt", "entropy_first_run.txt", "opener_run.txt", "both_run.txt", "nearest_run.txt", "bench_row_run.txt", "opener_hands_run.txt", "place16_quarters.jpg", "e_in_wheel_words.jpg", "bench_in_wheel_words.jpg"]
data_in_git = true
filled = "subagent of the wheel agent (worktree lavice_1124), 24 Nov 2026"
```

**Question.** RemoteFox on 24 Nov 2026: "the signs in the bench, what they mean and why. e/c on the wheel is maybe something completely different"; on 14 Nov: "you keep ignoring cth and the other benches; they tell you something. a setting, a different disc than normal, another quadrant, something like that"; on 1 Nov: "The c/e on the wheel is also weird. I think it could somehow be relevant to the bench. It really looks like the start of a bench."; on 12 Oct: "Those deviant signs (`cth`, `cph`, `ckh`, `cfh`) are not on the encryption wheel, so it will be some compound, something like 'ae' written as one sign." The question "does the bench carry a choice, or is it spelling?" was put by the wheel agent (S14, S15 in her overview of directions). The bench as an instruction (switch the ring, the quadrant, the disc) is not tried again here (I217, I241, I251, I252, I287, I322, I333, I343, I355).

**Text source.** `box.sources.pages()`: his readings of f49v, f58r, f66r, f85r1, elsewhere ZL; paragraph text; canon (bench gallows one unit, as written; `ch` and `sh` signs of the wheel). 34,841 words, 2,012 benches (`ckh` 863, `cth` 885, `cph` 198, `cfh` 66 by place), 75 bare `c` before a gallows omitted. The profiles `BENCH_BEFORE_9NOV` and `BENCH_BEFORE_7NOV` read the bench as `e`+sign+`e`, so the question disappears in them (the choice is rewritten into letters); measured only in today's canon.

**Places of the choice.** G = the gallows that starts a run of `e`: a bench (1), or a bare `k t p f` with `e`, `ch` or `sh` immediately after it (0); 10,340 places. CH = a run of `e` and `ch` after at least two `e`: contains `ch` (1), or is spelled out (0); 13,711. SH = `ch` or `sh`: crest (1); 14,393.

## A: how much choice remains

The check passed only on the second attempt. The first run had the statistic share `H(everything + frame) / H0` and failed (`entropy_first_run.txt`): for `sh` the rule has an H0 of only 0.33, so the estimator floor of 0.16 bit is 0.80 of it, and the word frame adds bits. The second run, a change after looking, recorded in the registration: absolute bits after the tree, the frame only as a column beside it.

| choice | n | H0 | after sign before | after all conditions | floor of the rule | coin | language A / B |
|---|---|---|---|---|---|---|---|
| bench gallows (G) | 10,340 | 0.711 | 0.509 | **0.391** | 0.161 | 1.053 | 0.623 / 0.282 |
| `ch` against `ee` (CH) | 13,711 | 0.830 | 0.434 | **0.283** | 0.145 | 1.006 | – |
| `sh` against `ch` (SH) | 14,393 | 0.876 | 0.848 | **0.785** | 0.161 | 1.006 | – |
| which gallows in the bench | 2,012 | 1.539 | 1.472 | best 1.418 (first line) | – | – | – |
| which bare gallows with `e` after it | 8,328 | 1.428 | 1.385 | 1.290 (first line) | – | – | – |

- **The bench gallows** is for the most part given by the surroundings: the sign before takes 0.20 bit of 0.71, the rest of the conditions another 0.12. 0.39 bit per occurrence remains, 0.23 above the floor of a pure rule, that is about a quarter of a free bit. In language A more remains (0.62 of 0.90), in B little (0.28 of 0.58). Distant conditions (end of the previous word, position in the line, page) take more than the local surroundings with dealt choices (0.396 against 0.494, from −28.7): the seam of I330 carries a real part.
- **`ch` against `ee`** is spelling: the sign before and the position in the word take almost everything (0.28, 0.14 above the floor).
- **The crest `sh` against `ch`** is hardly determined by the surroundings: 0.78 bit of 0.88 remains. Here is the choice.
- **Which gallows** is not determined by the surroundings either in a bench or outside it (the tree overfits on 2,012 benches, 1.69 above H0). The gallows is content, the bench does not change it.
- **The word itself** (frame) adds nothing over the neighbours (G 0.39 → 0.42, worse): the same word is written with a bench and without according to the surroundings, not according to itself (agrees with I330).

## B: where the rest of the choice sits

1,704 frames of G, 216 written both ways, hold 7,253 places (1,687 benches). The most frequent (`both_run.txt`, bench `*`): `qo[k]y` `qokeey` 303, `qokey` 108, `qokchy` 67, `qockhy*` 18; `[t]y` `cthy*` 104, `cthey*` 48, `tchy` 27, `teey` 17; `ch[k]y` `chckhy*` 136, `chkeey` 13; `[t]ol` `cthol*` 56, `tchol` 16, `teol` 16. On one page: f1r.14 `| cthy*`, f1r.17 `ycho tchey`, f1r.17 `dydyd cthy*`; f17v.5 `dolcheey tchol`, f17v.13 `chol cthol*`; f54v.7 `aiin qotchy`, f54v.10 `dal qocthy*`.

Inside frames (benches dealt inside a frame, 1,000 draws):

| class | n | benches | dealt | z |
|---|---|---|---|---|
| previous word ends in `-n/-r/-s` | 1,760 | 0.427 | 0.335 | +14.1 |
| the same, bench inside the word | 1,377 | 0.318 | 0.294 | +4.0 |
| previous word ends in `-y/-o` | 3,653 | 0.162 | 0.186 | −6.7 |
| the same, bench inside the word | 2,760 | 0.117 | 0.132 | −4.9 |
| first word of the line | 776 | 0.073 | 0.195 | −11.8 |
| first line of a paragraph, not the first word | 1,453 | 0.173 | 0.191 | −2.7 |
| language A / hand 1 | 2,334 | 0.364 | 0.314 | +10.4 |
| hand 3 | 2,366 | 0.142 | 0.177 | −7.4 |

What they have in common is the seam: the rest of the choice goes with the end of the previous word and with the start of a line, and that **even for a bench in the middle of a word** (I330 held only for a word start). The first line of a paragraph by itself almost nothing (−2.7 after leaving out the first word). The pages of hand 1 diverge: f51v, f54v, f54r, f24r by +0.4 above the frame, f49r, f42v by −0.3.

## C (i): place 16 of the row by eye

Crops `place16_quarters.jpg` (ring 2 at 34°, 125°, 210°, 293°), next to `e_in_wheel_words.jpg` (`okeeod`, `okees`, `oteeody`, `ofchey`) and `bench_in_wheel_words.jpg` (`chety`, `tchor`, `sh`, `sheky`). What is visible; the reading is not decided by it:

- 2nd quadrant (125°): a distinct hook of `c` open to the right, whose upper stroke continues in a long, slightly rising bar about twice the width of the hook; the second hook is missing.
- 1st quadrant (34°): without a closed hook; an oblique stroke down to the left and from its upper end a horizontal bar to the right, ending in a drop. The shape of `<` without the lower half, that is an arrow to the left.
- 3rd quadrant (210°): faded; a small hook on the left and a weak bar to the right, the same type as in the 2nd.
- 4th quadrant (293°): a weak hook and a shorter bar obliquely upward to the right.
- The `e` inside the words of the rings (`okees`, `okeeod`, `oteeody`) are small separate hooks without a bar. The left half of the bench in `chety`, `tchor`, `sheky` is a hook whose upper stroke passes into a bar to the second hook: in shape nearest the sign of place 16 in the 2nd to 4th quadrant, with the difference that at place 16 the second hook is missing and the bar is longer.

## C (ii): opener against ligature (I250 again)

**Why I250 failed:** it asked whether the letters after a bench continue the item of the wheel from the gallows. The gallows on the wheel continue into the most frequent letters, so a planted opener could not be told from a dealt wheel (0 of 20). **The new measure** does not look at the wheel. It asks how many `e` the bench absorbs on which side: the opener (sign of place 16 + gallows, nothing after it) has on the right the same neighbours as a bare gallows (n = 0), the ligature `e`+sign+`e` as `ke` (n = 1).

| | X | Xe | Xee | eX | **eXe** | eXee | eeX | wins | ligature margin |
|---|---|---|---|---|---|---|---|---|---|
| book (2,012) | −7.35 | −7.66 | −7.87 | −7.04 | **−6.60** | −7.32 | −9.00 | `eXe` | +0.44 |
| k/t (1,748) | −7.14 | −7.51 | −7.64 | −6.81 | **−6.20** | −6.80 | −8.75 | `eXe` | +0.60 |
| p/f (264) | −8.72 | −8.65 | −9.37 | **−8.61** | −9.25 | −10.79 | −10.67 | `eX` | −0.04 |
| language A (1,020) | **−5.94** | −6.26 | −6.31 | −7.09 | −8.15 | −8.27 | −10.24 | `X` | −0.31 |
| language B (960) | −8.80 | −9.07 | −9.29 | −5.91 | **−5.69** | −6.69 | −6.58 | `eXe` | +0.23 |

Neighbours as a sample (book): `ckh` on the left `ch` 0.28, `^` 0.21, `o` 0.21, `e` 0.16, `sh` 0.11; on the right `y` 0.50, `e` 0.31, `o` 0.11. Bare `k` on the left `o` 0.61; `ek` on the left `ch` 0.39, `sh` 0.22, `e` 0.22, on the right `y` 0.39, `e` 0.22; `kee` on the right `y` 0.38, `d` 0.35. The bench has neighbours like `k` with `e` on both sides: `chckhy` stands where `chekey` would stand.

The check passed, not the shape: the first run (six shapes, sides independently) picked `eX`, the check failed for `eeX`; the second (sides separately, post hoc) showed m = 1 on the left, n = 2 on the right; the third (jointly, nine shapes) is registered and passed. Both changes after looking are recorded in the registration `opener_run.txt`.

## C (iii): which gallows is in the bench

Prediction recorded in the listing before the numbers: H16 wants the share of benches t > f/p > k (distance from place 16: t 5, f/p 7, k 8); Hprev wants agreement of the gallows with the sign nearest in the row to the sign before it more often for benches than for spelled-out ones.

- H16: share of benches t 0.259, f 0.254, p 0.201, k 0.152 (book), language A t 0.42, p 0.39, f 0.45, k 0.21; B t 0.16, p 0.12, f 0.16, k 0.13. The order holds in the book, in A `f` overtakes `t`, in B `p` falls below `k`; only t > k holds. Weak, without a null for the order.
- Hprev: benches with agreement 261 of 616 (0.424), dealt inside the sign before 291.8 ± 10.3, from −3.0: benches agree with the nearest sign less. Ne. It is carried by the `o` before (179 of 363 against 2,899 of 4,853); after `e` it is the other way round (70 of 222 against 50 of 214).

**Result.** The bench gallows is for the most part spelling: the shape of the surroundings and the seam from the previous word. About 0.2 bit per occurrence of choice remains, more in language A, and that remainder goes with the seam even in the middle of a word. `ch` against `ee` is spelling, the crest `sh` against `ch` is almost a free choice (0.78 bit). The bench in the book and in language B absorbs `e` from both sides (the ligature `e`+sign+`e` holds, the opener does not); in language A it stands as a bare gallows. Partly.

**Limits:** the bit estimate has a floor of about 0.15 (sparse cells); the bits above the floor are an estimate of choice only when the real spelling looks like a rule from the cells sign before, sign after, position, seam; unseen conditions (the state of the wheel) can explain the remainder. For language A and B separately the floor is not measured. The measure C ii compares only neighbours, not words; `eXe` has only 119 spelled-out places and passed the checks only post hoc (47 benches, 10 of 10); p/f is on the edge. C iii without a check. B is a listing with a null, without planted text. The crops of place 16 are from unrolled strips, not from a scan at full resolution.

**Files:** `entropy_run.txt` (A, the registered run with the script sha256 `f21a36e4…`: the script in that form is in the commit "the entropy probe as it ran"; the final form `e4f71e31…` differs only in the classes in B), `entropy_first_run.txt` (A, first run, check failed), `opener_run.txt` (C ii), `both_run.txt` (B), `nearest_run.txt` (C iii), `place16_quarters.jpg`, `e_in_wheel_words.jpg`, `bench_in_wheel_words.jpg` (C i). Run from `data/`: `PYTHONPATH=../scripts OMP_NUM_THREADS=1 ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_lavice/bench_choice.py entropy | both | opener | nearest`.

## Addendum 1: `ch` as the sign of place 16 and the `e` after it (C, at the controller's request)

**Question.** From the result of `2026-11-24_e_placeholder` (runs of `e` bounded by the unwritten neighbours of a sign in the row; in B it breaks on `ch`/`sh` + `e` + `d`, `ch_d` 1,508 runs of one `e` against 123 of two). The hypothesis of the subagent there: `ch` is the spelling of the sign of place 16 (`c`), its unwritten right neighbour 172 allows exactly one `e` after `ch`. (1) Does this hold after `ch`, `sh` and a bench as well as after the other signs of the row? Is the crest `sh` 172? (2) Is the bench `cXh` "16 + X" with a limit as the sum of both, and does the share of benches go with the number of unwritten neighbours of the gallows?

**Measure and null** are from `e_placeholder` unchanged (the script took them over, `neighbours()` verbatim): limit of a run between L and R = unwritten neighbours of L and R on the side given by the orientation (left, right, mirror, cross), V = share of runs longer than the limit, null = 17 places of the row rearranged on a circle (the number of written and unwritten holds), 1,000 draws (there 5,000; here because of a run on one core), p corrected = best of four orientations against the best of four in each draw. New: place 16 is written (`ch`), there is no `e` in the row; `sh` = 16 and the crest consumes the first unwritten neighbour on the right; bench axis sum / only X / only 16. Check (box.control, plant `e_placeholder`: runs cut to a secret row in this spelling): plant 9 of 10, base 0 of 10, shifted runs 0 of 10, passed. The prediction and what was seen in the dry run (200 draws) are in the registration `bench_row_run.txt`. Text: his pages (his reading), ZL A, ZL B.

Limits of the f57v row in this spelling: `ch` 0 on the left / 1 on the right (172), `sh` 0 / 0, bench `ckh` 2 / 1, `cth` 1 / 1, `cph`/`cfh` 0 / 2, `k` 2 / 0, `t` 1 / 0, `f/p` 0 / 1, `y` 2 / 0, `o` 1 / 0.

| class of run | text | runs | V left / right / mirror / cross | p best | p corrected |
|---|---|---|---|---|---|
| after `ch` | ZL A | 954 | 0.173 / 0.151 / **0.034** / 0.956 | 0.13 (mirror) | 0.27 |
| after `ch` | ZL B | 3,717 | 0.540 / 0.135 / **0.050** / 0.932 | 0.17 (mirror) | 0.32 |
| after `ch` | his pages | 137 | 0.438 / 0.131 / **0.058** / 0.927 | 0.17 (mirror) | 0.39 |
| after `sh` (crest = 172) | ZL B | 2,008 | 0.526 / 0.943 / 0.526 / 0.943 | 0.34 | 0.71 |
| after a bench, sum | ZL A | 264 | 0.034 / 0.110 / 0.015 / 0.205 | 0.19 | 0.44 |
| after a bench, only X | ZL A | 264 | **0.034** / 0.852 / 0.061 / 0.212 | **0.012** (left) | 0.036 |
| after a bench, sum | ZL B | 297 | 0.084 / 0.047 / 0.013 / 0.199 | 0.23 | 0.48 |
| after other signs | ZL A | 1,138 | **0.105** / 0.924 / 0.320 / 0.189 | **0.002** (left) | **0.005** |
| after other signs | ZL B | 4,438 | 0.112 / 0.958 / 0.654 / 0.202 | 0.019 (left) | 0.055 |

Runs on real words (ZL B, length 1 / 2 / 3): after `ch` before `d` 1,508 / 123 / 0 (`chedy` against `cheedy`), before `y` 607 / 227 / 10, before `o` 568 / 79; after `sh` before `d` 748 / 128; after `ckh` 140 / 9 / 0, after `cth` 88 / 5. Before a bench in B stands almost only `ch` or `sh` + one `e` (`chekh` … `ckh` 121 / 3).

- **(1) One `e` fits after `ch`** (mirror: after the sign its right neighbour 172, V 0.03 to 0.06), but rearranged rows fit almost equally often (p 0.13 to 0.17, corrected 0.27 to 0.39): one unwritten neighbour on the right of place 16 is given by a third of the rearrangements. Moreover it is the opposite orientation to the one that holds for the other signs (left, A p 0.002, corrected 0.005; repeat of `e_placeholder` in this spelling). One row cannot have both. Weak.
- **The crest as 172 no:** after `sh` the limit is then 0, but in B `sh` + one `e` + `d` stands 748 times (V 0.53).
- **(2) The bench "16 + X" with the sum of limits** gives limits so wide that every row satisfies them (V 0.02 to 0.08, p 0.19 to 0.48): undecided, the measure has no power here. **The bench as a bare X** (only the limits of the gallows, orientation left) in A: V 0.034, p 0.012, corrected 0.036 — weak, but consistent with C(ii), where the bench in A stands as a bare gallows.
- **Share of benches and the unwritten neighbours of the gallows:** `k` 0.152 (left 2, right 0), `t` 0.259 (1, 0), `f/p` 0.211 (0, 1); Spearman −0.50 with the left ones, +0.50 with the right ones, among the rearrangements equally or more 0.78 and 0.60. Ne (three points, without power).

**Files:** `bench_row_run.txt`; script `workbench/b0/2026-11-24_lavice/bench_row.py`. One core, 116 s.

## Addendum 2: C (ii) by hands (A against B: language, or hand 1?)

The same measure and check as C (ii) (`bench_choice.form_scores`, `plant_form`), inside each hand 1 to 5 and inside hand 3 separately for A and B (the only hand that writes both). Check: planted shapes X, Xe, Xee, eX (and eXe, where at least 40 benches can be planted), 10 texts per shape; all 18 shape checks passed 10 of 10, the sides too. **`eXe` cannot be planted in any hand** (8 to 16 benches, 119 spelled-out places in the whole book), so inside a hand the measure between `eX` and `eXe` (nothing on the right / one `e`) does not decide and "wins" the sparser reference; what decides is the breakdown into sides. Power (from 100 benches): hands 1 (995), 2 (524), 3 (402), 3 B (371); hands 4 (26), 5 (54) and 3 A (25) without power.

| hand | benches | wins | left m = 0 / 1 / 2 | right n = 0 / 1 / 2 |
|---|---|---|---|---|
| 1 (A) | 995 | `X` | **−2.40** / −3.27 / −5.45 | −3.15 / **−2.75** / −2.87 |
| 2 (B) | 524 | `eX` | −5.18 / **−2.87** / −3.75 | −3.69 / −3.10 / **−2.88** |
| 3 | 402 | `eX` | −4.64 / **−2.93** / −3.79 | −3.81 / −3.23 / **−2.82** |
| 3 B | 371 | `eX` | −4.81 / **−2.92** / −3.79 | −3.86 / −3.32 / **−2.84** |
| 3 A (without power) | 25 | `X` | **−2.33** / −3.66 / −5.14 | −3.34 / **−3.04** / −4.00 |
| 4 (without power) | 26 | `Xe` | **−3.00** / −4.30 / −4.98 | −2.93 / **−2.62** / −3.91 |
| 5 (without power) | 54 | `Xe` | **−3.80** / −4.18 / −4.43 | −3.45 / **−3.18** / −4.01 |

- **The left side divides it:** in hand 1 the bench absorbs nothing on the left (neighbours as for a bare `k`: `o`, word start), in hands 2 and 3 it absorbs one `e` (neighbours `ch`, `sh`, `e`). On the right all hands absorb `e` (n ≥ 1 better than n = 0 everywhere).
- **Language, or hand:** the A pages of hand 3 go with hand 1 (`X`, left m = 0), the B pages of hand 3 with hand 2. That speaks for language, not for hand 1, but A of hand 3 has only 25 benches (without power). Open: it will be decided only by an A text of a hand other than 1 with 100 benches, which is not in the book.
- **Correction to C (ii):** the win of `eXe` in the whole book and in B is a mixture of hands; inside a hand `eX` cannot be told from `eXe`. What holds: the bench absorbs `e` on the right everywhere, on the left only in B (hands 2 and 3).

**Files:** `opener_hands_run.txt`; script `workbench/b0/2026-11-24_lavice/bench_opener_hands.py` (it takes the measure and the plant from `bench_choice.py`). One core, 38 s.
