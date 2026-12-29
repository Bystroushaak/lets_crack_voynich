# 2026-11-24 line_centre

```toml
name = "line_centre"
date = 2026-11-24
what = "Centre of a line: which position of the word frame a line holds (it is narrower in a line than in a page), how what it holds changes from line to line, and whether the sign of the f66r and f49v column goes with it; text only, no wheel"
question = "Which positions of a word (first unit, choice before a gallows, gallows, length of the run of `e`, `ch`/`sh`, ending) are the setting of a line and which the content? Does the centre change by a step in one position, by drift, or by a jump, and differently at a paragraph boundary? Is the sign of the column related to the centre of the line absolutely, as a change, or on special signs as \"continue\"?"
measure = "(1) share of pairs of words of the same line with the same value of a position against words dealt in the page; held = (line − page) / (1 − page). (2) mode of a position in a line and the word with the smallest mean distance to the others (centre): agreement of modes at a distance of 1, 2, 3, 5 lines and distance of centres against lines of the page in a different order; across a paragraph boundary separately. (3) the same sign of the column → more agreeing modes, the same change, step of the sign along the row against the size of the change, special signs against the others"
null = "words dealt in the page (50 draws); lines wrapped elsewhere; text cut after an inner `l`/`al`; lines of the page in a different order (10 to 20 draws); signs of the column dealt to lines anew (2,000 draws)"
control = "planted text: ZL words dealt in the page, the gallows `k`/`t` of each line set to a hidden setting of the line with probability h, the setting flips between lines with probability 0.3; 10 plantings per strength. (1) finds (z ≥ 3 and the gallows the most held) at h 0.1 2 of 10, 0.2 10 of 10, 0.3 to 0.8 10 of 10; (2) finds (distance 1 above lines in a different order, z ≥ 3) at h 0.2 1 of 10, 0.3 8 of 10, 0.5 and 0.8 10 of 10; text without planting gives nothing (held −0.004 to +0.001)"
script = "workbench/b0/2026-11-24_meze/meze_line_centre.py; meze_line_unit.py and meze_line_state.py (unit, states)"
commit = "see git log"
verdict = "(1) holds: the line holds the gallows and the length of a run of `e`, weakly the choice before a gallows and `ch`/`sh`, almost not at all the first unit and the ending; (2) holds on ZL, weakly: what the line holds changes slowly by a drift without return and jumps at a paragraph boundary; (3) no / open: the sign of the column is unrelated to the centre of the line, only the step of the sign along the row goes weakly with the size of the change of the centre (r +0.33 to +0.37, p 0.06 to 0.10, 30 to 32 lines)"
result = "ZL held: gallows +0.070 (z +18.7), run of `e` +0.081 (z +15.7), choice before a gallows +0.022, `ch`/`sh` +0.021, first unit +0.008, ending +0.009 (hands 1 to 3 the same order); the manuscript corresponds to a planting with strength between 0.3 and 0.5; agreement of the mode of the gallows at a distance of 1 / 2 / 3 / 5 lines 0.509 / 0.487 / 0.486 / 0.482, lines in a different order 0.471 (z +9.0), run of `e` z +5.2; across a paragraph boundary 0.383 and distance of centres 3.07 against 2.59 inside and 2.80 at random; column f66r the same sign −0.051 / −0.076 modes (order / geometry), the same change nothing, step along the row r +0.37 / +0.33, special signs nothing; f49v nothing"
facts = ["I394"]
files = ["line_centre_run.txt", "lag_z_run.txt", "line_unit_run.txt", "line_state_run.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree meze_1124), 24 Nov 2026"
```

**How this question differs from I377 and I378** (written before the numbers, at the reminder of the original wheel agent). I377 and I378 looked for one piece of information per line in the state of the wheel (quadrant, half, ring, turn of a disc per line; I378 with a check without power) and read along the ray. Here there is no wheel and no reading along a ray: only the text is measured, and which POSITION of the word frame a line holds, not which place of the wheel. I am not returning either "sign = the setting of one disc for one line" (I277, I245, I340), or the fact that lines with the same sign share fewer pieces (T158, I72).

Why it is a question: "a setting of the line that changes slowly" comes from three sides: I388 (drift along a line), I390 (the next line closer than the other lines of the page, z +6.9) and I382 (the length of the run of `e` goes in B with the page and the line). His sentences: 24 Nov: "those items of column 66 are quite interesting, because they are almost certainly wheel settings, so they tell you something that is being set and where the encryption happens"; 11 Nov: "it probably changes the setting after every line".

**Positions of a word** (canon units; a word without a gallows is not counted for the gallows positions):

- `start`: first unit;
- `prefix`: units before a gallows in the first three units (`o`, `y`, `qo`, nothing, …);
- `gallows`: that gallows (`k t p f` and benches `ckh cth cph cfh`);
- `erun`: number of `e` immediately after it (0 to 3+);
- `chsh`: which of `ch`/`sh` the word has;
- `ending`: last unit.

**Check first (point 4, mandatory).** Planted text holds the gallows `k`/`t` according to the hidden setting of the line, which flips between lines. It is found like this:

| strength h | (1) found | (2) found | held gallows (range of 10 plantings) | with lines wrapped elsewhere |
|---|---|---|---|---|
| 0.1 | 2 of 10 | 0 of 10 | +0.005 (−0.004 to +0.014) | +0.005 |
| 0.2 | 10 of 10 | 1 of 10 | +0.021 (+0.015 to +0.025) | +0.015 |
| 0.3 | 10 of 10 | 8 of 10 | +0.046 (+0.038 to +0.055) | +0.033 |
| 0.5 | 10 of 10 | 10 of 10 | +0.116 (+0.110 to +0.125) | +0.087 |
| 0.8 | 10 of 10 | 10 of 10 | +0.303 (+0.296 to +0.311) | +0.229 |

At strength 0.8 only the gallows is held (+0.311, other positions −0.005 to +0.001); text without planting gives −0.004 to +0.001 everywhere. The manuscript's holding of the gallows (+0.070) lies between strength 0.3 and 0.5, that is where the check finds (1) 10 of 10 and (2) 8 to 10 of 10. **Limit:** lines wrapped elsewhere leave, even for a planting that holds exactly the line, 75 to 76 % of the holding. So this null hardly tells a line from a stretch of text of the length of a line (the manuscript leaves 85 %).

**(1) Which positions a line holds** (`line_centre_run.txt`, held and z against words dealt in the page):

| text | start | prefix | gallows | erun | chsh | ending |
|---|---|---|---|---|---|---|
| his 4 pages | +0.023 (+4.7) | +0.029 (+2.4) | +0.104 (+5.0) | +0.028 (+0.9) | +0.031 (+3.2) | +0.023 (+3.0) |
| ZL hand 1 | +0.010 | +0.010 | +0.067 (+8.4) | +0.085 (+7.4) | +0.020 | +0.015 |
| ZL hand 2 | +0.003 | +0.022 | +0.059 (+8.3) | +0.091 (+9.3) | +0.016 | +0.005 |
| ZL hand 3 | +0.010 | +0.029 | +0.075 (+12.2) | +0.080 (+11.9) | +0.029 | +0.008 |
| ZL whole | +0.008 (+9.2) | +0.022 (+9.0) | +0.070 (+18.7) | +0.081 (+15.7) | +0.021 (+9.4) | +0.009 (+9.0) |
| ZL cut after `l` | +0.007 | +0.027 | +0.068 (+18.9) | +0.084 (+17.2) | +0.020 | +0.006 |

**Verdict (1): holds.** The setting of a line is the gallows (`k`/`t`/`p`/`f`) and the length of the run of `e` after it: in a line they have 7× to 10× more above the page than the first unit and the ending, in all three hands and also after cutting after `l`. The choice before a gallows and `ch`/`sh` hold weakly (+0.02). The first unit and the ending hardly hold; those belong to the content and the seam. Limits: the holding is a share of agreements, not bits; the null of lines wrapped elsewhere does not tell a line from a stretch; his four pages hold mainly the gallows (+0.104, z +5.0).

**(2) How the centre changes** (agreement of the mode of a position between lines; ZL whole):

| distance | start | prefix | gallows | erun | chsh | ending | distance of centres |
|---|---|---|---|---|---|---|---|
| 1 | 0.278 | 0.321 | 0.509 | 0.693 | 0.698 | 0.534 | 2.65 |
| 2 | 0.281 | 0.333 | 0.487 | 0.685 | 0.687 | 0.543 | 2.71 |
| 3 | 0.274 | 0.320 | 0.486 | 0.679 | 0.681 | 0.526 | 2.73 |
| 5 | 0.260 | 0.309 | 0.482 | 0.674 | 0.683 | 0.532 | 2.78 |
| lines in a different order | 0.259 | 0.304 | 0.471 | 0.669 | 0.676 | 0.518 | 2.80 ± 0.01 |
| across a paragraph boundary | 0.214 | 0.266 | 0.383 | 0.686 | 0.626 | 0.521 | 3.07 |
| inside a paragraph | 0.288 | 0.330 | 0.528 | 0.694 | 0.709 | 0.536 | 2.59 |

- Distance 1 against lines in a different order (`lag_z_run.txt`): gallows z +9.0, run of `e` +5.2, ending +4.5, `ch`/`sh` +3.5, choice +3.1, first unit +2.9. On his pages nothing (z −1.2 to +1.8), there is no power for it.
- **Drift without return:** the agreement falls smoothly with distance (0.509 → 0.487 → 0.486 → 0.482) to the random level 0.471. Distance 2 is not above distance 1, so nothing returns or repeats.
- **A jump at the paragraph boundary:** agreement of the gallows 0.383, below the random level; distance of centres 3.07 against 2.59 inside and 2.80 at random. The same in hands 1, 2 and 3.
- **Movement of the central word by one edit** (509 cases on ZL) changes most often the first unit (219) and the ending (165), the gallows and the run of `e` only 102 and 102. The central word thus moves in the content, not in the setting; the setting drifts in modes, not by a step of one position of the central word.

**Verdict (2): holds on ZL, weakly.** What a line holds (gallows, run of `e`) changes from line to line slowly, by drift without return and without a period, and jumps at the paragraph boundary. Limits: at the strength of the manuscript the check has 8 to 10 of 10; his four pages have no power for it; whether it is a drift of one setting or a slowly changing vocabulary, the measure does not distinguish.

**(3) Against the column** (f66r 32 lines by order, 30 geometrically; f49v 26 lines, of which 4 with a sign that the canon reads as empty):

| | f66r by order | f66r geometrically | f49v |
|---|---|---|---|
| (a) the same sign → more agreeing modes | −0.051 (equal or lower 0.108) | −0.076 (0.078) | −0.019 (0.42) |
| (b) the same sign → the same change | −0.020 (equal or higher 0.62) | −0.018 (0.48) | +0.048 (0.17) |
| (b) step of the sign along the row × distance of centres, r | +0.366 (equal or higher 0.060) | +0.331 (0.101) | +0.161 (0.28) |
| (c) special sign (169, `x`, 172, 195) → smaller change | −0.053 (equal or higher 0.62) | +0.181 (0.40) | undefined |

**Verdict (3): no for (a), (b) and (c); open for the step along the row.** Lines with the same sign do not have a more similar centre (rather less, like T158), they do not have the same change and special signs are not "continue". The step of the sign along the row of seventeen goes positively with the size of the change of the centre in both assignments of f66r (r +0.37 and +0.33, p 0.06 and 0.10; equal or higher in 0.060 and 0.101 of draws), on f49v more weakly (+0.16). On 30 lines it is a trace, not a finding.

**(5) Sample `f66r.50` to `.56`** (his reading; in square brackets the sign of the column by order / geometrically):

| line | sign | centre | choice | gallows | run of `e` | `ch`/`sh` | ending | change against the line above |
|---|---|---|---|---|---|---|---|---|
| `f66r.50` | y / y | `opchedy` | `o` | `p` | 0 | `ch` | `y` | |
| `f66r.51` | o / o | `okedy` | `qo` | `k` | 1 | none | `y` | start, choice `o`>`qo`, `p`>`k`, run 0>1, `ch`>none |
| `f66r.52` | s / s | `chedy` | `y` | `k` | 0 | `ch` | `y` | start, choice `qo`>`y`, run 1>0, `ch` |
| `f66r.53` | sh / sh | `chedy` | `qo` | `t` | 1 | none | `y` | start, choice `y`>`qo`, `k`>`t`, run 0>1 |
| `f66r.54` | y / y | `qokeody` | `qo` | `k` | 1 | none | `y` | only `t`>`k` |
| `f66r.55` | d / d | `okeody` | `y` | `k` | 0 | none | `y` | start, choice `qo`>`y`, run 1>0 |
| `f66r.56` | o / o | `sheodaiin` | `o` | `k` | 0 | `sh` | `aiin` | start, choice, `sh`, ending |

**Anomaly and a new hypothesis.** On `f66r.51` to `.55` the choice before a gallows and the length of the run of `e` flip together: `qo` goes with run 1, `y` with run 0 (`qo`/1, `y`/0, `qo`/1, `qo`/1, `y`/0). Hypothesis: the choice `qo`/`y` and the length of the run of `e` are one setting of the line, not two. Test: on ZL a table of modes of the choice × modes of the run by lines against lines of the page in a different order. If it holds, the setting of a line is a pair (gallows, `qo`+run / `y`+without run) and the content is the rest of the word.

## Line, or stretch? And state, swap, transitions (second step)

Assignment of the wheel agent through the coordinator: decide the unit before the number of states. The reasoning of the wheel agent (unmeasured): a free choice that a line also holds is the shape of the key of the line. The predictions are in the listings before the numbers.

**Unit** (`line_unit_run.txt`). Measure: two words of the same page, d words apart (d 1 to 10); agreement of the value of a position above the agreement of the pair's own page, separately when they stand in one line, across a line boundary and across a paragraph boundary, at the same d. A line is the unit when at the same distance the agreement within a line is higher than across a boundary. Checks on ZL words dealt in the page: (i) a setting of the gallows `k`/`t` by lines (strength 0.4, flip 0.3 per line), (ii) a drift of the same setting by words regardless of lines (flip 0.3 / 8.5 per word, the same length of stretch), (iii) without planting.

| within a line minus across a line boundary | all words | without the first and last word of a line |
|---|---|---|
| check (i) setting by lines | +0.046 (z +10.3) | +0.052 (z +7.4) |
| check (ii) drift by words | +0.011 (z +2.4) | +0.019 (z +2.7) |
| check (iii) without planting | +0.003 (z +0.8) | +0.012 (z +1.6) |
| ZL gallows | −0.005 (z −1.1) | +0.005 (z +0.7) |
| ZL run of `e` | +0.021 (z +4.7) | −0.006 (z −0.8) |
| hands 1 / 2 / 3, gallows | +0.004 / −0.007 / −0.015 | +0.000 / −0.004 / +0.010 |
| hands 1 / 2 / 3, run of `e` | +0.019 / +0.016 / +0.029 | +0.014 / −0.015 / −0.011 |

- Paragraph boundary (across a line boundary minus across a paragraph boundary, gallows): ZL +0.108 (z +18.0), without the edge words +0.056 (z +6.5); checks +0.000 to +0.011. For the run of `e` the paragraph boundary nothing (+0.009, z +1.1).
- Two lessons from the measure: (a) the comparison against the average page was biased (pairs far apart in one line come from pages with long lines; even dealt text gave −0.033 for the run, z −7.4), so it is measured against the pair's own page; (b) the edge words of a line have their own gallows and runs (I255, I208): "the line holds the run" (+0.021) was made by the edge words, without them nothing.

**Verdict on the unit: holds "stretch", not "line"** (the check distinguishes: a setting by lines +0.05, z 7 to 10; drift +0.01 to +0.02). What holds the gallows and the run of `e` is a stretch of text that changes slowly regardless of the line boundary and is interrupted at a paragraph boundary. "Setting of the line" is a wrong name for it; it is a slowly changing vocabulary / a drift through the text with a break at the paragraph. Limit: drift by words gives in the check +0.01 to +0.02 itself (manuscript +0.005), so a small setting by lines below this level is not excluded by the measure.

**(1) `qo`/`y` + run = one setting?** (`line_state_run.txt`, without first words `line_unit_run.txt`; mutual information of modes by lines above the modes of the run dealt among the lines of the page):

- ZL −0.0017 (z −0.9), without first words −0.0025 (z −1.2); A −1.5, B −0.2; hands −1.0 / 0.0 / −0.9.
- On his four pages without first words +0.052 (z +3.0), but from 45 lines, of which two `y`/1.
- **Verdict (1): no on ZL** (a description with a null; what five lines of f66r had does not return on 1,600 lines).
- In addition `qo`/`y` × gallows: above the dealt modes of lines +0.0115 (z +5.0), above words dealt in the page only +0.0041: that is a tie inside a word (`qo` before `k`), not a setting.

**(2) How many states.** A mixture of products of multinomials (gallows, run, choice, `ch`/`sh`) on half of the pages, likelihood on the other half.

- Best K: ZL 17, A 8, B 17, hands 6 / 8 / 8.
- The checks, however, show that the method does not return the number: words dealt in the page (no states of lines) → K 17; planted 2 states → K 17 (strength 0.3) and 8 (0.5); 4 states → 17; 17 states → 17. It also grows with the differences between pages.
- **Verdict (2): undecided, the method has no resolution.** Moreover the unit is not the line, so I do not judge the number of states of a line as instructed. The gain of the manuscript over dealt text (omitted likelihood K 1 → 17: +0.68 against +0.27 per line) says only that the lines are not from words of the page dealt blindly.

**(3) Swap?** Each line by swapping `k`↔`t` and runs 1↔2 aligned to the distribution of its page.

- ZL: types 7,095 → 7,136; with swapping according to another line 7,159 ± 11, at random 7,204 ± 5; repetition of types between lines 0.438 → 0.442 (another line 0.433, at random 0.427).
- **The check failed:** a text whose lines swap `k`↔`t` by a hidden bit did not lose types after aligning (7,143 → 7,184, the same as without planting +43). The repetition rose only a little (0.434 → 0.444), because swapping runs 1↔2 makes new types.
- **Verdict (3): undecided, the check failed.** The manuscript is therefore not judged.

**(4) Transitions** (states K 17 from (2), only as a description).

- A neighbouring line holds the state 0.182 against 0.162 ± 0.005 in a different order (z +3.8); dealt text 0.215 against 0.211 (z +0.8).
- The first lines of a paragraph have the most frequent state in 0.195 against 0.145 in all lines: no hard reset into one state, but the paragraph boundary is real (gallows +0.056, z +6.5 without edge words, see Unit).
- The column with the new description: step of the sign along the row × distance of shares of neighbouring lines r +0.135 (f66r by order, equal or higher 0.28), −0.108 (geometrically, 0.66), +0.143 (f49v, 0.30). The earlier trace r +0.33 to +0.37 did not return with the new measure.
- For r 0.35 to decide, 32 pairs of neighbouring lines with a sign on the row are needed (p 0.05 two-sided), 53 (p 0.01) and 62 for 80 % power; f66r has fewer than 30.
- **Verdict (4): weak.** A slow drift of state yes (z +3.8), a reset to one state at a paragraph no, but a break yes; the column nothing and there are too few lines to decide.

**(5) Sample** (`line_state_run.txt`, the alignment only for illustration, because (3) failed):

- State (K 17): `f66r.50` 12, `.51` 6, `.52` 14, `.53` 13, `.54` 6, `.55` 14, `.56` 8.
- Lines `.51` and `.54` are in the same state (8× `k`, `qo` 4 and 5), likewise `.52` and `.55`. The alternation 6, 14, 13, 6, 14 coincides with the alternation of `qo`/`y` from the first step.
- The alignment rewrites `f66r.53` `qotedy … qotey kolar` to `qokedy … qokey tolar` (swapped `k`↔`t`) and in `f66r.52` shortens `qokees` to `qokes`.

**Axes decided by me:**
- distances 1 to 10 words;
- agreement above the own page;
- edge words out as a second reading;
- planting strength 0.4 and flip 0.3 per line, drift with the same length of stretch;
- vector of a line (`k t p f`, run 0 to 3+, `qo o y` / none / other, `ch`/`sh`);
- K 1, 2, 3, 4, 6, 8, 17;
- division of pages into even and odd;
- swap only `k`↔`t` and run 1↔2;
- distance of states as L1 of shares.

**New hypothesis from the anomaly.** A gallows is not interrupted across a line boundary, but it is across a paragraph boundary (+0.056 to +0.108). The paragraph is thus the unit of the setting and inside it the setting changes slowly by words, not by lines. Test: agreement of the gallows by distance from the start of the paragraph in words (not in lines), and whether the first words of a paragraph (an extra sign `p`/`f`, I255) predict the gallows of the rest of the paragraph more than the page gives.

**Files.** `line_centre_run.txt` (points 1 to 5 and power), `lag_z_run.txt` (z of distance 1 by positions), `line_unit_run.txt` (line, or stretch; point 1 without first words), `line_state_run.txt` (one setting, states, swap, transitions, sample). Run from data/: `PYTHONPATH=../scripts python3 ../workbench/b0/2026-11-24_meze/meze_line_centre.py`, one thread, ~6 min.
