# 2026-11-24 column_state

```toml
name = "column_state"
date = 2026-11-24
what = "The column of signs of f66r (`f66r.16` to `.49`) against the 32 lines of text (`f66r.50` to `.81`): (A) where on the wheel a line takes from and whether this changes on lines with a special sign; first piece of a word (ring 1 / 3, quadrant), endings `-eody` : `-edy`, `f` / `p`; (B) the column as a record of CHANGES with a carried state of the wheel (a special sign chooses a disc, an ordinary sign resets its beak, the other discs hold)"
question = "Does \"where on the wheel a line takes from\" change by a jump on lines with a special sign (169, x, 172, 195) or at block boundaries more than between neighbours? Does a family of a carried state compose the words of a line from items at hand better with the real column than with a shuffled one?"
measure = "A: profile of a word over all decompositions of the envelope (12 cells ring 1/3/4 × quadrant), jump = TV between neighbouring lines minus the jump expected from line lengths. B: words of a line composed entirely from pieces of items at hand from the own state minus the mean from the states of the other 31 lines of the same member (the first measure, the plain count of words from items at hand, failed the check)."
null = "A: classes of jumps relabelled at random (20,000×), jumps against words shuffled between lines (2000×), column assigned to lines in a different order (2000×), wheel dealt `matched` and `matched` across rings 1, 3, 4 (20 draws each). B: best member of the whole family on a column shuffled over its positions (20 draws for the manuscript, 5 for each check); not carried state (each line from the drawn position with only its own signs)."
control = "B: planted text with the lengths of its lines and words, share f of words from items at hand of one member with the real column, the rest from pieces anywhere on rings 1, 3, 4; planted member first at f = 1.0 / 0.5 / 0.3 above the best of the family on shuffled columns; text planted from a shuffled column below the null. A: without planted text."
script = "workbench/b0/2026-11-24_sloupec/column_where.py, column_first.py, column_state.py (common column_common.py; for a run outside workbench merged by make_try.py into one file try_sloupec_state.py, with box.report), column_carry.py (H1), first_line_fp.py (H3 f/p); exploratory probes, not components"
commit = "see git log"
verdict = "no (H1 weak no, H2 no, sector no where the check passed, H3 no; f/p on the first line only with hand and language): B with the true column +19.5 against the best of the family on shuffled columns median +18.5, max +26.1 (p 0.33) with the check passed; A the jump on a special sign no, the opposite (a line with a special sign is closer to the previous one) weakly and also on a dealt wheel, so a property of the letters, not of the wheel"
result = "A: excess jump into lines with a special sign −0.015 against +0.022 (order, p(smaller) 0.011; fewest pieces 0.001; height 0.13 / 0.003), dealt matched −0.017; blocks and paragraphs nothing. The same sign: lines are less similar to each other (quadrant of the first piece −0.050, endings height −0.170), also on the dealt wheel. B: check +167.6 / +79.9 / +46.6 against max +44.2 / +23.8 / +25.5; manuscript +19.5, null median +18.5, max +26.1. Continuation: H1 bigrams f66r +0.055 (p 0.16), f49v −0.044 (p 0.73); H2 + sector ray / ±1 / ±2: manuscript p 0.52 / 0.14 / 0.57, check ±4 and quadrants failed; H3 without first lines lowest p 0.095; f among p/f on first lines 39 of 392, hand 1 21/104, hand 2 1/94. Independent test on f49v: undecided, check 6 and 7 of 10 below the registered 8 of 10. f/p in the halves of the wheel: 9 of 9, p 0.003 to 0.034 depending on the null; the inverted centre depends on the source of the angle."
facts = ["I391", "I392"]
files = ["column_where_run.txt", "column_first_run.txt", "column_state_run.txt", "column_carry_run.txt", "first_line_fp_run.txt", "column_state_window_ray_run.txt", "column_state_window_1_run.txt", "column_state_window_2_run.txt", "column_state_window_4_run.txt", "column_state_window_quarter_run.txt", "column_f49v_run.txt", "fp_halves_run.txt", "fp_centre_run.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree sloupec_1124), 24 Nov 2026"
```

**Question.** RemoteFox on 24 Nov 2026 (wheel agent's chat): "those items of column 66 are quite interesting, because they are almost certainly wheel settings, so they tell you something that is being set and where the encryption happens. special signs like x determine the wheels for you"; "the input letter must enter either on 2 or 4. more likely on 2. the signs that are there and that the book does not write are very interesting; an input alphabet that is erased from the text of the book and is never taken". Earlier, on 29 Oct: "watch out, we also have more rings. it is still possible that one sets the line and the other the page"; on 11 Nov: "it probably changes the setting after every line".

The hypothesis is carried by the wheel agent, not by him: the column is not 34 independent settings, but a record of changes with a carried state. It comes from the anomaly that lines with the same sign share pieces less than by chance (T158, I72).

**Two assignments sign → line** (an axis; both sources verified):
- `order`: the order from the paper transcription, `o` without text are signs 18 and 26;
- `height`: the nearest line on the scan (`data/f66r_sloupce.tsv`); `f66r.77` and `.79` without a sign, two signs at `f66r.67`, `.73`, `.75`, `.78`.

Lines with a special sign:
- `order`: `f66r.58` (169), `.59` (x), `.71` (172), `.72` (x), `.74` (195), `.79` (x);
- `height`: instead of `.79` it is `.78` (o, x).

The paragraphs are `f66r.50`–`.56`, `.57`–`.62`, `.63`–`.66`, `.67`–`.69`, `.70`–`.81`.

**Result.**

- **A, where a line takes from** (`column_where_run.txt`, table by lines):
  - The jump into lines with a special sign is SMALLER than elsewhere. Excess over the jump expected from line lengths (`order`):
    - all decompositions −0.015 against +0.022, p(smaller) 0.011;
    - only decompositions with the fewest pieces p(smaller) 0.001.
  - The assignment `height` gives p(smaller) 0.13 / 0.003.
  - Boundaries of blocks and paragraphs: nothing (p 0.15 to 0.75).
  - On the wheel dealt `matched` the excess is −0.017 (20 draws) and the drawn wheel below all dealt ones is only against 7 of 20 draws. **Continuity is a property of the letters of those lines, not of the drawn wheel.** p 0.011 and 0.001 are computed after looking, not beforehand.

- **First piece of a word** (`column_first_run.txt`):
  - **The envelope does not determine the ring of the first piece for most words.** Over all decompositions the first piece goes for most words from ring 1 as well as 3; only from ring 3 not even one word of 271. At the fewest pieces only from ring 3 0 to 2 words per line, only from ring 1 most `f66r.51` (6) and `.54` (5).
  - The ring of the first piece does not change on lines with a special sign (p 0.48). The quadrant changes less, p(smaller) 0.047, but the dealt wheel gives the same (0.119 against 0.108).
  - **Lines with the same sign of the column are less similar to each other than lines with different ones** (T158 again):
    - quadrant of the first piece (fewest pieces): difference −0.050, p(smaller) ≈ 0.014;
    - endings (`height`): −0.170, p(smaller) ≈ 0.04;
    - on the dealt wheel −0.03 to −0.04.
  - In the unshared `matched` an item stays on its ring, so the numbers "from which ring" are the same there by definition; that is why `matched` across rings is alongside.
  - Endings `-eody` : `-edy`: `f66r.50`–`.53` 0 : 9, `.54`–`.55` 7 : 1. It does not change with the sign of the column (p 0.32).

- **`f` and `p`:**
  - **On the wheel** (`box.sources.wheel`) 9 of 9 hold:
    - items with `f` are only above quadrants 1 and 2: ring 1 `soefchees`, `defo`, `f`, `ofol`; ring 3 `ofchey`, `yf`; ring 4 `f` (q1);
    - items with `p` only above quadrant 3: ring 1 `pchchy`, `opaiin`; ring 4 has no `p`;
    - **the centre is the other way round**: `ocfhor` lies in quadrant 4, `oparairdly` in quadrant 2.
  - **In the text** the words with `f` / `p` are almost only on the first lines of paragraphs: `f` 8 of 48 and `p` 9 of 48 words, elsewhere 2 and 5 of 241.
  - Lines with the sign `f` that are not first (`.64`, `.65`, `.69`): 1 word with `f` of 29 against 1 of 212 elsewhere. A line with the sign `p` (`.80`): 0 of 9. The sample says nothing.

- **B, carried state** (`column_state_run.txt`):
  - **The family has 43,264 members**, axes:
    - assignment, layout `12|3|4` / `1|2|34` / `1|2|3|4`;
    - choice of disc only `x` or `x`+169+172+195, as "next disc" or a fixed disc by the sign (all mappings), and the starting disc;
    - copy of the sign of the row: first / nearest / along the direction / in the half by the last `f`/`p`;
    - `o` without text: reset of everything / nothing / reset of the active one / as an ordinary `o`;
    - paragraph: state carried / reset; row output yes / no.
  - **The first measure failed the check.** The plain count of words from items at hand rewards the size of the set at hand, not its agreement with the line: a text planted from a shuffled column gave 204 words and the planted member at f = 0.5 ended in 906th place. The measure from the assignment would have sold the size of a set as a finding without the check.
  - **Rebuilt measure:** own state minus the mean of the states of the other lines of the same member.
  - **The check on the rebuilt measure passed:** the planted member (`order 12|3|4`, choice of disc by all four special signs "next disc", start disc 3, nearest copy, `o` nothing, carried state) is first (together with members with the same states).

    | f | planted member | best of the family on 5 shuffled columns (median / max) |
    |---|---|---|
    | 1.0 | +167.6 | +37.0 / +44.2 |
    | 0.5 | +79.9 | +21.5 / +23.8 |
    | 0.3 | +46.6 | +20.9 / +25.5 |

    A text planted from a shuffled column and searched with the real column: +33.7, below the null (median +46.5).
  - **Manuscript:** best +19.5 (`height 1|2|34`, `x` fixed to disc 1, start disc 34, copy in the half, `o` resets the active one). Best of the family on 20 shuffled columns: median +18.5, max +26.1, 6 of 20 ≥, p 0.33. Median of a family member on the real column −3.9.
  - State not carried: +6.4. The carried one wins even on shuffled columns, so it is a property of the family, not of the column.
  - **Sample for the best member:**
    - `f66r.58` (169): beak of disc 34 on `169v` q1, at hand ring 1 `soefchees`, `d`, ring 3 `daiin`, ring 4 `sheky`, `oteeody`. 7 of 10 words go.
    - `f66r.59` (x): disc 1 is active, disc 34 holds from `.58`; 4 words.
    - `f66r.71` (172): disc 1 on `172` q1, ring 1 `shkeal`, ring 3 `ofchey`; 3 words.
    - `f66r.54`–`.56`: 0 words. `.54` needs `qokar` (ring 1) and `oteeody` (ring 4) in the fourth quadrant and one ray does not give them.

**Ranges.** For the check and the manuscript the nulls are "best member of the whole family on a shuffled column": the range over draws (median, max) is the range of the best of a selection, not a range of members. The median of a family member (manuscript −3.9) is separate.

**Axes decided by the agent (not him):**
- choice of disc only `x` / also 169, 172, 195;
- the fourth rule for `o` without text ("as an ordinary `o`");
- the copy "in the half by `f`/`p`";
- `sh`, `air` and 195 (when it does not choose a disc) change nothing;
- at hand only the rays of the turning discs, in a gap both neighbouring items;
- row output as an axis;
- rebuilding the measure after the failed check;
- word lengths of the planted text from its lines;
- pieces "anywhere" from rings 1, 3, 4.

**Limits:**
- The row (ring 2) stands in all layouts; four turning discs (also with the row) are not there.
- The beak of disc 34 is the `v` of ring 3 (`box.wheel.thread.beak_ring`), not the `v` of ring 4.
- "At hand" is ONE ray per disc (the item to which the glyph on the ray belongs, in a gap both neighbouring ones); the sector was not tried.
- An ordinary sign sets the beak absolutely onto the sign of the row; a relative step was not tried.
- The shuffles are shortened (20 for the manuscript, 5 for each check), so the smallest attainable p is 1/21 ≈ 0.048 for the manuscript and 1/6 ≈ 0.17 for the checks. The margin of the checks is large.
- Parts A are without planted text.
- The probes are in workbench, without `box.report`; the index of the envelope over the dealt wheel (`dealt_index`) is local, it would belong in `box.wheel.envelope`.

**Files:**
- `column_where_run.txt`: A, profile by lines and jumps;
- `column_first_run.txt`: first piece, quadrants, endings, `f`/`p`, tests and the dealt wheel;
- `column_state_run.txt`: B, check, manuscript, not carried state, states by lines.

## Continuation 24 Nov: H1, H2, sector, H3 (assignment of the wheel agent from the break above)

The hypotheses H1 to H3 and the sector were formulated by the wheel agent and the subagent from the anomalies above, not by him.

**H1, special sign = "the setting does not change, it continues"** (`column_carry_run.txt`; text only, without the wheel).
- The prediction was recorded before the run (it stands at the start of the listing); f49v serves as an independent testimony.
- Measure: similarity of a line with the line above it inside a paragraph. The main one is shared pairs of signs (bigrams), beside it words, distribution of signs and pieces of the cheapest decompositions.
- Nulls: shuffled column and shuffled lines, 5000 each.
- **The check on f66r passed:** a planted text "carries the setting" comes out p 0.003 to 0.090 (4 of 5 below 0.01), a text "without carrying" p 0.48 to 0.98.
- **On f49v the check has no power:** a text with carrying comes out below 0.05 in only 1 of 5. f49v has inside a paragraph only 3 such transitions (`f49v.12`, `.22`, `.30`).
- **Manuscript, f66r, main measure:**
  - `order`: D +0.055, p 0.16;
  - `height`: −0.005, p 0.44.
- On the pieces of decompositions of f66r yes: `order` +0.095, p 0.006; `height` +0.070, p 0.019. But the pieces are the same envelope as in A and A showed that a dealt wheel gives this too.
- **f49v did not confirm the prediction:** bigrams −0.044, p 0.73; pieces +0.024, p 0.34.
- Without transitions from the first line of a paragraph f66r weakens too (bigrams p 0.34, pieces p 0.010).
- Verdict: **weak no**. The shape of a text that counts on a carried setting does not carry it; what remains is only a trace in the pieces of the envelope, which does not distinguish the wheel.

**H2, ordinary sign = RELATIVE step** and **sector instead of ray** (`column_state_window_*_run.txt`).
- **Family B extended to 64,896 members:** extra copies `rel_cw` / `rel_ccw`. The beak of the active disc moves by k places of the row, k = the place of the sign in the row (`o` 1 … 172 17, `f`/`p` 9), along the direction or against it; from the drawn position it counts from place 0.
- **At hand** in five runs: ray, window ±1, ±2, ±4 places of the row around the beak, the whole quadrant of the place of the beak.
- The measure is rebuilt (own state minus the states of the other lines), so it does not reward the size of the set at hand. Check for each width: planted absolute (`nearest`) and relative (`rel_cw`) member, f = 0.3, 5 shuffled columns. Manuscript against 20.
- Five separate runs, one per width (6 to 24 min each).

  | at hand | check nearest: planted / best of the null max, rank | check rel_cw | manuscript, all lines: best / null median (range), p | without first lines, p | only first lines, p |
  |---|---|---|---|---|---|
  | ray | +46.6 / +25.5, 1st | +45.5 / +30.4, 1st | +19.5 / +19.4 (+14.2 to +26.1), 0.52 | 0.86 | 0.71 |
  | ±1 | +26.8 / +21.5, 1st | +23.4 / +19.5, 34th | +21.8 / +18.2 (+12.5 to +26.5), 0.14 | 0.14 | 0.19 |
  | ±2 | +21.5 / +18.1, 11th | +22.2 / +21.0, 55th | +16.1 / +16.6 (+12.1 to +28.0), 0.57 | 0.095 | 0.71 |
  | ±4 | +13.0 / +17.0, 136th (failed) | +19.7 / +17.6, 7885th (failed) | +10.4 / +13.4, 0.86 | 0.095 | 0.43 |
  | quadrant | +13.2 / +16.1, 755th (failed) | +11.0 / +12.6, 20,012th (failed) | +14.5 / +13.1, 0.29 | 0.14 | 0.57 |

  - A text planted from a shuffled column is in all widths below the null or on it.
  - The range in brackets is the range of the **best member** over 20 draws. The median of a family member is a different number (for the ray −2.9).
- **Reading of the table:**
  - The check passed entirely only for the ray and for ±1 for the absolute member.
  - For ±1 relatively and for ±2 the real column wins over the null, but does not find the planted member.
  - **±4 and the quadrant failed the check**: the sets at hand overlap between lines so much that at f = 0.3 the measure distinguishes nothing. I do not judge the manuscript numbers there.
- **Manuscript:** nowhere p < 0.05; the smallest attainable p is 1/21 ≈ 0.048.
- **Touchstone `f66r.54`** (needs `qokar` of ring 1 and `oteeody` of ring 4 above the fourth quadrant):
  - most words from its own state over the family: 7 of 8 (ray, ±1), 8 of 8 (±2, ±4: 3392 members; quadrant: 37,312 members);
  - the best member of the family on all lines writes it 0 (ray), 3 (±1, ±2, ±4) and 8 (quadrant, where the check failed).
  - So the line can be written, but not by the same member that carries the page.
- Verdict: **H2 no** (ray, ±1, check passed); **sector ±2 weak no** (check partly); **±4 and quadrant undecided** (check failed, a measure is missing that distinguishes on a wide window).

**H3, first line of a paragraph as a special class:**
- **B:** the measure separately on lines that are not first (27), and only on first lines (5: `f66r.50`, `.57`, `.63`, `.67`, `.70`), each against its own null. Nothing below 0.05; without the first lines the lowest p is 0.095 (±2, ±4).
- **A:** without transitions that touch the first line (into lines 8, 9, 14, 15, 18, 19, 21, 22): a special sign is still closer to the previous line only for `order` (p(smaller) 0.049, with the fewest pieces 0.006, n = 4); for `height` not (0.30 / 0.033).
- `column_first` (first piece, endings) was not recomputed without first lines.

**`f`/`p` on the first line of a paragraph** (`first_line_fp_run.txt`; 750 paragraphs, ZL; his reading gives the same numbers):
- The first gallows of the first line is `p` 353×, `f` 39×, `t` 207×, `k` 148×.
- Between `p`/`f` the choice is tied to the hand (MI 0.053 bit, p < 0.001; `f`: hand 1 21/104, hand 2 1/94, hand 3 14/173) and the language (0.029 bit, p < 0.001; A 21/106, B 17/282). Weakly to the previous paragraph (0.021, p 0.04: after `f` 4/14, after `p` 10/157).
- Nowhere does this improve the estimate above "always `p`" (0.901): `f` is a minority everywhere.
- On f66r and f49v (8 paragraphs) neither the sign of the column nor the word of the block determines `f`/`p`: `f66r.57` has the column sign `f` and begins with `t`, `f49v.28` has 140 and begins with `f`. The sample is too small for a test.

**New hypotheses from the break:**
- In the column "without first lines" in three widths (±1, ±2, ±4) the relative members `rel_ccw` on `12|3|4`, choice of disc only `x`, reset at the paragraph keep recurring at the top (p 0.14, 0.095, 0.095); in the quadrant `rel_ccw` on `12|3|4` with carried state. It is not a finding (the same text, selection after looking), but it is a shape for an independent test: run the same narrow subfamily on f49v (its own column of 26 signs, a text not examined beforehand without the wheel).
- `f` on first lines goes with hand 1 and language A. Candidate: `f`/`p` is not a setting of the line, but a property of the scribe or a part of the book (the wheel in another position for another section).

**Limits of the continuation:**
- Runs on x86_64 and aarch64 (the listings name the architecture).
- Shuffles: checks 5 each, manuscript 20 each.
- The relative step starts from place 0, not from the beak in the drawn position.
- The sector takes items at the centres of the places of the row in the window, not whole arcs.
- H1 on f49v has no power (check 1 of 5).
- `f`/`p` is read from EVA as written (a bench by its gallows).
- The single-file script `try_sloupec_state.py` is generated (`make_try.py`), the source of truth is `column_common.py` and `column_state.py`.

## Independent test on f49v (subfamily frozen from f66r)

**What is frozen beforehand** (commit `column_f49v` before the run; registration `box.control`, sha256 33694ede… in `column_f49v_run.txt`, recorded before the first line):
- The subfamily that repeatedly got to the top on f66r (without first lines, ±1, ±2, ±4): `rel_ccw` (beak of the active disc back by k places of the row), layout `12|3|4`, the disc chosen only by `x`, reset at the paragraph.
- Widths ray, ±1, ±2, where the check on f66r passed at least partly.
- Free as on f66r: "next disc" / `x` names disc 3 / disc 4, the starting disc, the row as output.
- **Measure:** rebuilt (words from the state of the line minus the mean from the states of the other lines), main on lines that do not open a paragraph (`f49v.2`, `.28`, `.36` left out), beside it on all.
- **Null:** column assigned to lines in a different order (26 signs shuffled), best member of the subfamily on each of 200 shuffles.
- **Success:** p ≤ 0.05.
- **Checks:**
  - planted member found at the top (with the same states) in ≥ 8 of 10 planted texts;
  - above the null in ≥ 8 of 10;
  - text planted from a shuffled column above the null in ≤ 1 of 5.
  - Planted text: shape of f49v, share 0.3, member window ±1 / numeric signs like `x` / next disc / start disc 4.
- Nothing was tuned on f49v.

**Transfer to f49v** (the only choice, kept as an axis, the cost of independence 2 options):
- f49v has no `x`, it has other special signs (140, 192, 164) and a sign stands at EVERY line: the signs are odd loci `f49v.1` to `.51`, the lines even `.2` to `.52`. The rule "a line without a sign holds the state" thus does not occur here.
- Axis: `none` (no sign of f49v chooses a disc, the starting disc keeps moving) / `numbered` (140, 192, 164 do what `x` does). A sign outside the row that does not choose a disc changes nothing.
- The subfamily has 2 × 3 × 2 × 2 × 3 widths = 72 members.

**Result** (`column_f49v_run.txt`, x86_64, 168 s):
- **The check failed**: planted member at the top in 6 of 10, above the null in 7 of 10 (p 0.005 to 0.27, median 0.012).
- The negative check passed (0 of 5).
- **Verdict: undecided, because f49v has no power for this subfamily.** 26 lines (23 without the first) and share 0.3 are just below the registered threshold.
- I therefore do not judge the manuscript number: best +6.5 against the null mean 8.8 (sd 3.9), p 0.71; on all lines p 0.50.

**Not built: a measure for wide sectors.** At ±4 and the whole quadrant the check failed, because the sets at hand of neighbouring states largely coincide and "own minus others" dissolves. A measure that compared only the DIFFERENCES between the states of lines (pieces that the state of a line has at hand and the state of the previous line does not, and the words of the line that go only from them) would cancel both the size and the overlap. Not built, it has not been tried whether it would pass the check.

## `f`/`p` in the halves of the wheel: the null and the inverted centre (`fp_halves_run.txt`, `fp_centre_run.txt`)

On the wheel it was visible by eye, only after looking. The results are therefore after looking, not a prediction.

**What is given:**
- 4 quadrants of the row in the drawn position (starts 308.55°, 46.25°, 135.2°, 219.85°).
- Rings 1 and 3: 6 items with `f` and 2 with `p`. With ring 4: 7 with `f`, 2 with `p`.
- The place of an item is the centre of the arc of its measured glyphs.
- Agreement: an item with `f` in quadrants 1–2 (where the row has `f` at place 9), an item with `p` in quadrants 3–4.

**On the drawn wheel:** 8 of 8 (rings 1, 3) and 9 of 9 (1, 3, 4). Halves turned by a quadrant (`f` in 2–3, `p` in 4–1): 2 of 8 and 2 of 9.

**Nulls** (4000 draws; share of draws with all agreements, then the distribution of the number of agreements in the listing):

| null | 8 of 8 (1, 3) | 9 of 9 (1, 3, 4) | turned halves, share ≥ drawn |
|---|---|---|---|
| `matched` across rings (an item only to the place of an item with the same number of signs) | 0.013 | 0.0075 | 0.89 / 0.95 |
| shuffled along the circumference, each ring separately | 0.0067 | 0.0030 | 0.96 / 0.98 |
| each ring turned by a random angle (the order stays, neighbours stay neighbours) | 0.065 | 0.034 | 0.79 / 0.86 |

Distribution of the number of agreements for 9 of 9:
- `matched` across rings: median 5;
- shuffled: median 5;
- turning: two-peaked. Items with `f` stand close to each other (ring 1 from 3° to 64°, ring 3 at 336° and 71°), so on turning either almost all fall into the half or almost none.

**Verdict: holds weakly.** It is tied to the halves of the row (turned halves nothing) and p is 0.003 to 0.034 depending on the null. The strictest null is the turning, because it holds that items with `f` stand together; under it 9 of 9 occurs in 3.4 % of draws.

**Inverted centre** (only two inscriptions with `f`/`p`: `ocfhor` and `oparairdly`):
- **The result depends on the source of the angle.**
  - `box.sources.wheel.centre()` gives an inscription one angle:
    - `ocfhor` 224° (quadrant 4, 4° beyond the 3/4 boundary);
    - `oparairdly` 124° (quadrant 2, 11° before the 2/3 boundary);
    - both therefore in the "foreign" half.
  - The measured glyphs (`box.sources.wheel.glyphs`) give otherwise:
    - `ocfhor` is a ray at 196 to 212° (quadrant 3, foreign half);
    - `oparairdly` is an arc 123 to 155° with the centre at 140° (quadrant 3, the right half).
  - So only `ocfhor` is certainly inverted, and even that only by one quadrant next to the boundary.
- **How much evidence this is:** two inscriptions both in the foreign half come out by chance with probability 1/4; one of two with 1/2.
- **Hypotheses from the anomaly, not an interpretation.** Both offered ("the centre is the other side of the same disc" and "the centre is read against the row") send the angle t to 2 · 308.55° − t. In position they are therefore not distinguished, they are distinguished only by the direction of writing.

  | map | `ocfhor` one angle / glyphs | `oparairdly` one angle / glyphs | inscriptions that share a pair of signs with an item of ring 1 or 3 within 10° (null: random turns of the centre) |
  |---|---|---|---|
  | drawn | foreign / foreign | foreign / own | 13 (mean of the null 9.5, p 0.16) |
  | mirror / against the row | own / own | foreign / foreign | 8 (p 0.78) |
  | turn by half (check) | own / own | own / foreign | 10 (p 0.47) |

- **What the mirror (the back side of the disc) would predict:** the other inscriptions of the centre would after mirroring lie above the items with which they share pieces. It does not fit: after mirroring 8 sharings against 13 in the drawn position (`otodaram` above `rkedam` / `dkedar`, `okear` above `daram`, `qokar`, `kedar`). The writing on the front side would run against the direction of the rings and the glyphs would be mirrored. That does not fit either: all four arc inscriptions (`otodaram`, `oparairdly`, `olkeedal`, `otardaly`) have glyphs clockwise like the rings and they read as ordinary words.
- **What "reading against the row" would predict:** the same positions as the mirror (sharing 8, does not fit). The arc inscriptions would be written counterclockwise so as to be read that way; they are written clockwise. The ray inscriptions (`aralarar`, `okeely`, `ocfhor`, `okear`, `arkaldy`) have no direction in the data, the angle of the glyphs is almost constant.
- **Verdict: open, rather no.** A map that inverts `ocfhor` also inverts `oparairdly` into the foreign half. The other inscriptions are more related to the items of the rings in the drawn position than mirrored ones (13 against 8, but not even that above the null: p 0.16).
- **What would decide it:**
  1. Which angle of the centre holds: the single angle `centre()` and the measured glyphs differ by 15 to 19° for these two inscriptions, and both lie 4 to 11° from a quadrant boundary.
  2. A look at the scan, whether the glyphs of the centre are mirrored (asymmetric strokes of `k`, `y`, `f`).
  3. The direction of writing of the ray inscriptions (from the centre outward, or inward) against the direction of reading of the rings.

  There are no other inscriptions with `f`/`p` in the centre, so it cannot be decided by counting.

**Commands** (from `data/`, W = `../workbench/b0/2026-11-24_sloupec`):

```
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/column_where.py > results/2026-11-24_column_state/column_where_run.txt
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/column_first.py > results/2026-11-24_column_state/column_first_run.txt
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/column_state.py --shuffles 20 --plant-shuffles 5 > results/2026-11-24_column_state/column_state_run.txt
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/column_carry.py > results/2026-11-24_column_state/column_carry_run.txt
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/first_line_fp.py > results/2026-11-24_column_state/first_line_fp_run.txt
```

Sector: five separate runs, one per width (6 to 24 min each), from `data/` (a single-file script, workbench on the path not needed):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/try_sloupec_state.py --window 2 --plant-copies nearest,rel_cw --plant-shares 0.3 --plant-shuffles 5 --shuffles 20
```

Test on f49v, from `data/` (a single-file script):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/try_sloupec_f49v.py --plants 10 --null-draws 200
```

`f`/`p` in the halves and the centre, from `data/`:

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/fp_halves.py --part halves
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/fp_halves.py --part centre
```
