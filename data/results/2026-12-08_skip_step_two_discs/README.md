# 2026-12-08 skip_step_two_discs

```toml
name = "skip_step_two_discs"
date = 2026-12-08
what = "A wheel of two discs (`box.wheel.two_discs`) with a copy step that skips a sign from the inner piece: `-edy` as a copy that writes `-eody`, only without `o`. In addition axes of the width of the ray (a nest with a double count, inner only / outer only, tolerance ± half a place of the row), two nulls that move the item `oteeody`, and a second form of the procedure with two pointers (a stem anywhere along the circumference, an inner piece from a narrow window). Description only, without a reader"
question = "Does the turn that writes `qokeody` / `qokeeody` also write `qokedy` / `qokeedy` with the skip step, are thus more words in `-edy` written than on a wheel with dealt items, do neighbouring sections `-eody` and `-edy` differ only by the step at the same turn, and can `o` be predicted from the state of the wheel?"
measure = "sum over sections of the number of words that the best turn of a section writes, and the words in `-edy` and `-eody` among them at the same turn; gain of the step = sum with the step minus sum without the step on the same wheel; for pairs of neighbours the most words that one common turn writes"
null = "same code, 20 draws each: `matched` (items dealt among the places of items of the same number of signs; `oteeody` stands), `slip` (`matched` and ring 4 as a whole shifted by a random angle against ring 3; moves `oteeody`, keeps the widths), `ring` (items dealt in a ring regardless of length; moves `oteeody`, changes the widths of signs), `shift` (section boundaries shifted on a page on the drawn wheel). Nulls of the wheels only for the mark `drawn`"
control = "the component holds the step, the axes of the nest, the tolerance and both nulls in `tests/box/wheel/test_two_discs.py` (16 tests); the map of the probe agrees with the tables of the component in all eight regimes (`test_skip_common.py`), the probe of two pointers with words composed by hand from pieces of the component (`test_two_pointers.py`). A planted text was not run: it is a description, no reader is built"
script = "workbench/b0/2026-12-08_vynech/skip_measure.py (sums), skip_describe.py (tables), skip_show.py (demos), two_pointers.py (two pointers, bench), skip_extra.py (stems, ambiguity, sums with the highest draw), shared skip_common.py; component scripts/box/wheel/two_discs.py"
commit = "see git log"
verdict = "the step as a rule no: the turn that writes `qokeody` and `qokeeody` writes with `o` skipped `qokedy` and `qokeedy` (from the same ray), other words in `-edy` not; neighbouring sections `-eody` and `-edy` do not share a common turn better than a wheel with dealt items and than shifted boundaries; `o` cannot be predicted from the state of the wheel, both forms are written by the same ray. On hands 2 and 3 the drawn wheel with the step writes more words in `-edy` than the dealt wheels, but the whole difference is `qokedy` and `qokeedy`, that is one cut `qok|ar` above `oteeody` (I290) counted a hundred times"
result = "cut by the row, mark `drawn`, tolerance ± half a place: hand 2 (12 pages, 1,071 words in `-edy`) with the step 214 words in `-edy` against 132.8 (`matched`) and 127.0 (`slip`), above 20 of 20 of both; of that `qokedy` 64 and `qokeedy` 57, on the dealt wheels 0; `shedy` 89 against 115.8. Hand 3: 119 against 60.2 and 56.9. f57r + f88v + f66r (56 words in `-edy`): 7 against 9.2 and 8.4. Gain of the step in all words: hand 2 +61 against +30.0 (above 17 of 20), hand 3 +9 against −4.8, 507 words −11 against −6.5. The stem `qok` is given by a cut by the row on the drawn wheel and on 1 of 20 dealt ones"
facts = ["I425"]
files = ["describe_run.txt", "show_standing_run.txt", "show_lines_run.txt", "show_excess_run.txt", "show_state_run.txt", "pointers_run.txt", "stems_run.txt", "ambiguity_run.txt", "sums_run.txt"]
data_in_git = true
filled = "builder (branch vynech_1208), 8 Dec 2026"
```

**Where the assignment came from.** The builder's hypothesis of two discs from the break of the result `2026-12-07_two_disc_section_reader` (the sequence `e d y` is in no item of the wheel, the endings `-dy` are only from `oteeody`): `-edy` arises by the same copy as `-eody`, only with a step that skips a sign. It is not RemoteFox's thesis. His words are only those about the step according to the state of the wheel (8 Nov 2026): "if there's something here in this circle at the beak, then you take individual signs. if not, then you copy the right part. if yes, then you skip a sign". That it concerns the `o` in `oteeody` is an interpretation; that is why which sign is skipped and when are axes. The second half (two pointers, window, bench as a switch, axes of the nest and of tolerance) is a proposal of the outer reader from the oversight over the component on 8 Dec 2026, not his either. On the bench his sentence from `remotefox/loupani_obalky_teorie.toml` (14 Nov 2026): "you keep ignoring cth and other benches; they're telling you something. a setting, a different disc than normal, another quadrant, something like that. it needs to be evaluated and taken into account"; what the bench does here is an axis. It follows I290, I416 (the inserted `o` as a setting of a section across different bodies: ne), I417, I418.

**Result:** the skip step as a rule of copying ne. The only thing that the drawn wheel with the step can do extra against the dealt wheels is `qokedy` and `qokeedy`: they are written by the same ray (`r` of the fourth quadrant, turn 65) as `qokeody` and `qokeeody`, `qok` from `qokar` + `eody` / `eeody` from `oteeody` without `o`. On hands 2 and 3 this makes a big number (those two words are there 103 and 40 to 80 times), but it is one fact of geometry, not a rule: of the other words in `-edy` the drawn wheel with the step writes `okedy`, `okeedy`, `sheedy`, `otedy` worse than the dealt ones (0 against 2 to 13), `chedy` is written by no wheel, `shedy` in hand 2 worse (89 against 115.8) and in hand 3 better (54 against 42.4), `pchedy` in hand 2 twice against 0.0 (`show_excess_run.txt`); a section as a unit of turn is not visible in it (shifted boundaries give almost the same, section Two pointers) and neighbouring sections of the regime `-eody` and `-edy` do not share one turn. From the state of the wheel (what lies on the ray in ring 1, 3, 4) `o` is not predicted: both forms are written by the same ray in the same state.

**Limits:** only the wheel `12|34`; a word from two pieces; first reading of the word from `box.sources`; nulls of the wheels only for the mark `drawn` (the drawn wheel is computed also for `v3` and `v4`, without nulls); two shapes of copy (a cut by the row, a cut by the sign under the ray); nulls after 20 draws, for the demo of words and state after 5; "above how many of 20" is weak for one measure of many (here 82 rules × 8 regimes × 3 texts). The null `ring` changes the widths of signs (a short item stretched over a long place) and the drawn wheel stands above it almost always; it is reported but does not weigh. There was no planted text, the reader is not built (section Reader).

## What was added in the component

`scripts/box/wheel/two_discs.py`, tests `tests/box/wheel/test_two_discs.py`.

- **Skip step** (`Skip(what, when)`), only on the inner piece. What: `under` the sign of the item under the ray, `first` the first sign of the piece, `o` every `o` of the piece, `beak` the signs of the piece under the centre of the `v` of another ring at the given turn, `row` the signs of the piece equal to the row sign on the ray. When: `always`, or by state `on1 on3 on4 off1 off3 off4` (the ray lies on an item of that ring / in a gap). A sign outside the piece is not skipped, a piece of which nothing remains is not a piece. The settings of a section are two tables (with the step and without).
- **Nest, axis `count`** (point 1 of the oversight, confirmed). For the neighbouring item the ray at its nearer edge was taken, so a distant piece counted all the row signs above the whole item: `place=50, off=+1` gives for `qokar` `row_after=3` and `tail.row` = `kar`. The same from the other side: `qok` from `qokar` is cut by the ray `v` of the fourth quadrant, which does not touch `qokar`. According to the description in the module it is not an error (the count is defined this way), but this is exactly how `qokeody` arose in yesterday's difference. New value `count="edge"`: the neighbour is counted as one row sign from both sides.
- **Nest, axis `nest`** (point 2): `both` / `outer` / `inner`.
- **Tolerance `slack`** (point 3, confirmed): the shape of I290 (`head.without` + `tail.with`) without the nest does not write `qokeeody` at any of the 68 turns and any of the three marks; yesterday's test covered it by uniting two shapes over turns 61 to 66 and is rewritten for each shape separately. `slack=0.5`: the ray of a place is taken also half the way to the centre of the neighbouring row sign on both sides, on each ring separately.
- **Nulls** `Discs.dealt(seed, matched=False)` and `Discs.dealt(seed, slip=True)`.

What each width of the ray does to the line `f66r.54` (cut by the row, mark `drawn`):

| width of the ray | `qokeeody` | `qokeody` | with `o` skipped |
|---|---|---|---|
| bare ray | turn 65, `r` q4 | at none | `qokeedy` |
| nest, count over the whole item (7 Dec) | 65, `r` q4 | 1, 65, 66, 67 (`v` and `r` q4) | `qokeedy`, `qokedy` |
| nest, neighbour = one row sign | 65, `r` q4 | at none | `qokeedy` |
| nest inner only / outer only | 65 | 66, 67 / 65, 66 | both |
| tolerance ± half a place | 65, `r` q4 | 65, `r` q4 (the same ray) | `qokeedy`, `qokedy` |
| tolerance outer only | 65 | at none | `qokeedy` |

Both words from one ray without a jump by an item is given only by the tolerance (suffices on the inner disc). The shape of I290 gives them with tolerance on the mark `v3` at turn 61.

**Yesterday's numbers with the nest, old and new** (507 words, cut by the row, mark `drawn`, without the step):

| width of the ray | drawn wheel | `matched` mean / at most | above | `slip` | above | boundaries shifted | words in `-eody` (wheel / `matched`) | ambiguous words of the table |
|---|---|---|---|---|---|---|---|---|
| bare ray | 62 | 54.7 / 62 | 19 | 54.0 | 20 | 60.6 | 2 / 3.0 | 0.08 |
| nest, count over the item (7 Dec) | 97 | 87.4 / 93 | 20 | 86.0 | 20 | 97.5 | 11 / 7.8 | 0.68 |
| nest, neighbour = one sign | 91 | 79.5 / 87 | 20 | 77.8 | 20 | 90.0 | 5 / 4.8 | 0.48 |
| nest inner only | 83 | 74.3 | | 74.2 | | 80.8 | 5 / 6.2 | 0.18 |
| nest outer only | 82 | 77.1 | | 76.8 | | 83.1 | 5 / 5.5 | 0.24 |
| tolerance ± half a place | 82 | 73.4 / 80 | 20 | 73.2 | 20 | 81.8 | 7 / 5.2 | 0.40 |
| tolerance inner only | 72 | 65.8 | | 65.7 | | 72.1 | 6 / 4.4 | 0.15 |
| tolerance outer only | 69 | 66.7 | | 65.8 | | 71.0 | 2 / 3.9 | 0.18 |

Yesterday 98 against 87.8 (each wheel its own mark), "the difference is carried by `qokeody` and `qokeeody`". After the fix of the count the difference against `matched` remains (91 against 79.5, above 20 of 20), but the words in `-eody` do not carry it (5 against 4.8). What carries it is that a cut by the row gives on the drawn wheel the stems `qok` and `she` (section Two pointers). The section boundaries in this table (507 words) do nothing in any row; on hands 2 and 3 individual rows stand above the shifted boundaries (`sums_run.txt`, column `shift`; section Two pointers). The columns "at most" and "above" for all widths and texts: `sums_run.txt`; ambiguous words of the table: `ambiguity_run.txt` (mean of the share over 68 turns; three values come out lower than in the table above: nest of 7 Dec 0.674 against 0.68, nest outer only 0.224 against 0.24, tolerance inner only 0.140 against 0.15; the others fit to two places). The sentence of yesterday's README about what carries the difference holds only for the nest with the count over the whole item.

## Skip step: description

`describe_run.txt` (the first table `summary` is everything on one side). Cut by the row, mark `drawn`, step = skip every `o` of the inner piece, at every word (`o always`). Gain = sum with the step minus without on the same wheel; in parentheses above how many of 20 draws the drawn wheel stands.

| text | width of the ray | without step | with step | gain | gain `matched` | gain `slip` | `-edy` with step | `matched` | `slip` | boundaries shifted |
|---|---|---|---|---|---|---|---|---|---|---|
| 507 words (56 in `-edy`) | bare | 62 | 56 | −6 | −2.4 (0) | −2.0 (0) | 6 | 6.0 (9) | 6.1 (11) | 6.8 (3) |
| | nest 7 Dec | 97 | 81 | −16 | −7.8 (0) | −7.2 (0) | 11 | 13.4 (2) | 12.8 (2) | 11.6 (4) |
| | nest, one sign | 91 | 79 | −12 | −7.7 (0) | −6.8 (2) | 9 | 10.6 (3) | 9.7 (5) | 9.4 (3) |
| | tolerance | 82 | 71 | −11 | −6.5 (3) | −6.3 (0) | 7 | 9.2 (3) | 8.4 (5) | 6.7 (10) |
| hand 2 (1,071 in `-edy`) | bare | 615 | 653 | +38 | +27.0 (13) | +37.4 (10) | 138 | 89.3 (18) | 89.9 (20) | 133.8 (12) |
| | nest 7 Dec | 1,007 | 1,081 | +74 | +52.9 (14) | +51.3 (14) | 239 | 165.1 (20) | 162.9 (19) | 245.8 (4) |
| | nest, one sign | 988 | 989 | +1 | +35.5 (4) | +30.1 (2) | 163 | 149.2 (13) | 141.4 (16) | 167.0 (4) |
| | tolerance | 855 | 916 | +61 | +30.0 (17) | +25.8 (18) | 214 | 132.8 (20) | 127.0 (20) | 203.9 (18) |
| hand 3 (828 in `-edy`) | bare | 636 | 641 | +5 | +13.6 (6) | +12.3 (6) | 62 | 40.5 (17) | 37.6 (18) | 65.3 (7) |
| | nest 7 Dec | 984 | 1,005 | +21 | −0.5 (19) | −5.1 (18) | 129 | 90.0 (20) | 86.2 (19) | 129.8 (7) |
| | nest, one sign | 934 | 923 | −11 | −10.3 (9) | −14.9 (14) | 98 | 70.0 (20) | 66.0 (20) | 93.0 (17) |
| | tolerance | 839 | 848 | +9 | −4.8 (18) | −4.7 (17) | 119 | 60.2 (20) | 56.9 (20) | 109.2 (20) |

Other variants of what is skipped (507 words, nest of 7 Dec; without the step 97): `under` always 87, `first` always 72, `beak` always 97, `row` always 101 (gain +4 against +1.4 on `matched`, above 18 of 20; words in `-edy` 6 against 3.4). None writes `-edy` from `-eody`: `under` and `first` take words away, `beak` and `row` change almost nothing.

The second shape (cut by the sign under the ray, I290), tolerance: hand 2 with the step 123 words in `-edy` against 160.2 on `matched`, hand 3 88 against 110.1. The excess in `-edy` is had only by the cut by the row.

### Answers to the questions of the assignment

**1. Does a turn write `qokeody` with the step also `qokedy` / `qokeedy` and others?** `show_standing_run.txt`. With tolerance the only turn that writes `qokeody` or `qokeeody` is 65 (the mark on the `y` of the fourth quadrant), and it writes both from one ray, without the step and with it:

```
turn 65 (dial on y q4): qokeody qokeeody | qokedy qokeedy
  qokeody   @54  r q4 | r1:qokar r3:daiin r4:oteeody | qok<qokar + eody<oteeody r4  | o kept
  qokeeody  @54  r q4 | r1:qokar r3:daiin r4:oteeody | qok<qokar + eeody<oteeody r4 | o kept
  qokedy    @54  r q4 | r1:qokar r3:daiin r4:oteeody | qok<qokar + eody<oteeody r4  | o out
  qokeedy   @54  r q4 | r1:qokar r3:daiin r4:oteeody | qok<qokar + eeody<oteeody r4 | o out
```

`chedy`, `okedy`, `otedy` are not written with the step by any turn (`ch-` is not on ring 1; `ok` and `ot` never lie above `oteeody`). `shedy` is written by turns 6 to 8 even without the step (`she|r` + `oteeo|dy`, there is no `o` in the piece `dy`); with the step it is made from `sheody` also by turns 2, 9 and 30. How many words in `-edy` are added: the table above. What carries that number (`show_excess_run.txt`, tolerance, step always, words written by the best turn of their section; nulls after 5 draws):

| word | hand 2: in the text | drawn wheel | `matched` | `slip` | hand 3: in the text | drawn wheel | `matched` | `slip` |
|---|---|---|---|---|---|---|---|---|
| `qokedy` | 103 | 64 | 0.0 | 0.0 | 40 | 20 | 0.0 | 0.0 |
| `qokeedy` | 103 | 57 | 0.0 | 0.0 | 80 | 43 | 0.0 | 0.0 |
| `shedy` | 148 | 89 | 115.8 | 121.2 | 72 | 54 | 42.4 | 42.4 |
| `sheedy` | 29 | 0 | 8.0 | 5.4 | 10 | 0 | 3.0 | 2.6 |
| `okedy` | 20 | 0 | 5.0 | 5.2 | 22 | 0 | 9.2 | 13.2 |
| `okeedy` | 24 | 0 | 2.4 | 4.8 | 24 | 0 | 5.6 | 7.2 |
| `otedy` | 29 | 0 | | | 38 | 0 | 2.2 | 0.6 |
| all in `-edy` | 1,071 | 214 | 134.0 | 140.4 | 828 | 119 | 64.8 | 68.4 |

Turn 65 is taken in hand 2 by 16 paragraphs of 62, in hand 3 by 14 of 157. On 507 words `qokedy` is once and `qokeedy` twice, that is why there is no excess there.

**2. Do `-eody` sections differ from the neighbouring `-edy` only by the step at the same turn?** No. The step as a setting of a section (`o section`: the section as a whole skips, or not), tolerance, 507 words: 83 words against 82 without the step; the step is taken by 2 sections of 20 (`f57r.6–11` and the block `fary`) and neither thereby writes a word whose piece has `o`. Pairs of neighbours at one common turn (17 pairs, sum): each its own 142, together 122, cost 20; on `matched` the cost is 15.7 (the drawn wheel cheaper only against 1 of 20), with shifted boundaries 18.6 (against 4 of 20). With the nest of 7 Dec: 172 and 153, cost 19 against 16.1 and 17.2. In place:

```
f57r.1-5 | f57r.6-11: own best 4 + 5, at one turn 8 (turns 7,8,19,30,65)
    f57r.1-5   -eody 13 -edy  0 | own best turns 8,30,65 (copies)      | at turn 7: copies, writes 3: dy shey daiin
    f57r.6-11  -eody  0 -edy 11 | own best turns 7,19,20,21            | at turn 7: leaves out, writes 5: dy dal sar al daiin
f66r.52-53 sals | f66r.54-56 qor: own best 2 + 4, at one turn 5 (turns 8,65)
```

The block `qor` has a single best turn 65 (`qokeeody`×2, `qokeody`×2). At the same turn the neighbouring block `rary` writes with the step only `qokeedy` (`show_lines_run.txt`, part B), `sals` nothing in `-edy`, `f57r.6–11` (11 words in `-edy`) nothing in `-edy`.

**3. Can `o` be predicted from what lies on the ray?** No. Word by word at turn 65 (`show_lines_run.txt`):

| line | word | place of the row | ring 1 | ring 3 | ring 4 | pieces | in the text | rule by state |
|---|---|---|---|---|---|---|---|---|
| `f66r.54` | `qokeeody` | `r` q4 | `qokar` | `daiin` | `oteeody` | `qok` + `eeody` | `o` is there | the same state |
| `f66r.54` | `qokeody` (2×) | `r` q4 | `qokar` | `daiin` | `oteeody` | `qok` + `eody` | `o` is there | the same state |
| `f66r.51` | `qokeedy` | `r` q4 | `qokar` | `daiin` | `oteeody` | `qok` + `eeody` without `o` | `o` is not there | the same state |
| `f57r.3` | `qokeeody`, `qokeody` | `r` q4 | `qokar` | `daiin` | `oteeody` | `qok` + `eeody` / `eody` | `o` is there | the same state |
| `f66r.51` | `okedy` (2×), `f66r.54` `okedy` | | | | | not written | `o` is not there | |
| `f66r.55` | `ykeeody okeody chekeody` | | | | | not written | `o` is there | |
| `f57r.3–4` | `okeody cheody cheeody qoteeody okeeody chteody` | | | | | not written | `o` is there | |
| `f57r.6` | `tcheodal okchdy kedaiin` … | | | | | not written | | |

All four words of the family are written by one ray at one turn, in rings 1, 3 and 4 the same thing lies on it every time; the rule "something lies in ring X → skip" therefore gives all four the same answer. For a rule by state to write both, a section `-edy` would have to stand differently, and `qok` above `oteeody` has no other turn. In numbers (`show_state_run.txt`, words in `-edy` / `-eody` that the turn of their section writes): hand 2, ray on an item of ring 1 / 3 / 4: `o` kept 45 / 38 / 45, `o` skipped 170 / 170 / 169; in a gap 0 / 7 / 0 and 0 / 7 / 2. No row is one-sided. Rules by state on 507 words (nest of 7 Dec): `on3` 93 words (without the step 97), `-edy` 11 and `-eody` 6 against 12.7 and 6.5 on `matched`; `off3` 97, `-edy` 8 and `-eody` 2 against 9.9 and 7.1.

**4. How much freedom costs.** The step writes more words on a dealt wheel too. Each wheel takes its best rule of all 82 (both shapes, everything what / when), mark `drawn`:

| text | width of the ray | drawn: without step → with step | gain | `matched`: gain mean / at most | above | `slip` | above |
|---|---|---|---|---|---|---|---|
| 507 words | bare | 62 → 63 | +1 | +2.4 / +5 | 0 | +2.8 | 0 |
| | nest 7 Dec | 97 → 101 | +4 | +7.2 / +13 | 1 | +7.5 | 1 |
| | tolerance | 85 → 88 | +3 | +3.8 / +7 | 4 | +3.8 | 3 |
| hand 2 | bare | 615 → 658 | +43 | +39.3 / +108 | 11 | +45.2 | 9 |
| | nest 7 Dec | 1,007 → 1,103 | +96 | +86.3 / +131 | 10 | +75.5 | 16 |
| | tolerance | 924 → 985 | +61 | +61.8 / +102 | 12 | +64.8 | 9 |
| hand 3 | bare | 636 → 663 | +27 | +27.9 / +51 | 9 | +28.2 | 7 |
| | nest 7 Dec | 984 → 1,042 | +58 | +48.5 / +79 | 15 | +42.0 | 18 |
| | tolerance | 983 → 1,023 | +40 | +56.9 / +100 | 1 | +53.1 | 5 |

As soon as each wheel may choose a rule, the gain of the drawn wheel cannot be told from the dealt ones. The excess from the first table is the excess of one rule (`o` always, cut by the row) on one pair of words.

## Two pointers

`pointers_run.txt`, `two_pointers.py`. The outer stem and the inner piece need not lie on the same ray: the first pointer walks along the circumference and takes the stem (the head of an item of ring 1 on its ray, or a row sign), the second is a narrow window and under it stands the inner disc turned once per section. Two forms.

**Window by places of the row** (1 to 5 places from the start of the row, place 0; turn of the inner disc = setting of the section; place in the window = second letter; cut by the row). Hand 2, tolerance:

| width of the window | step | drawn wheel | `-edy` | `matched` mean / at most | above | `slip` | above | boundaries shifted | above |
|---|---|---|---|---|---|---|---|---|---|
| 1 | without | 744 | 10 | 615.1 / 719 | 20 | 607.8 | 20 | 742.8 | 12 |
| 1 | always | 783 | 152 | 626.2 / 733 | 20 | 615.6 | 20 | 781.3 | 10 |
| 1 | setting of the section | 791 | 147 | 639.5 / 735 | 20 | 629.7 | 20 | 788.2 | 13 |
| 3 | setting of the section | 963 | 276 | 767.0 / 922 | 20 | 760.6 | 20 | 956.2 | 18 |
| 5 | setting of the section | 1,045 | 207 | 855.1 / 990 | 20 | 885.4 | 20 | 1,034.3 | 18 |

507 words: window 1 without the step 68 against 58.2 (above 20 of 20), boundaries shifted 68.2; window 5 with the setting of the section 90 against 75.8 (19), boundaries 88.0. Hand 3: window 1 without the step 722 against 653.6 (18), boundaries 713.8.

The drawn wheel stands here above the dealt ones by a fifth, even without the step. Section boundaries do little and not everywhere the same: hand 2 at width 1 nothing (744 against 742.8, above 12 of 20), but hand 2 at width 5 without the step 978 against 968.3 (above 20 of 20) and hand 3 at width 1 without the step 722 against 713.8 (above 20 of 20); of the 30 rows of hands 2 and 3 (width × step, tolerance) these two stand above all 20 shifts, the difference is about 1% of the words. The difference against the dealt wheels is in the stems (`stems_run.txt`): a cut by the row gives on the drawn wheel 25 different stems (with tolerance 27) and among them `q`, `qo`, `qok` (above `qokar` lie three row signs, `l d r` of the fourth quadrant) and `sh`, `she`; on the 20 wheels `matched` the stem `qok` is on one and `she` on three (`slip` the same, `ring` on one and on five). In hand 2 `qok` begins 706 words of 4,481. So it is once again one item: `qokar` lies so that the count on the row cuts it after `qok`.

Unambiguity of the reading back (share of words of the table of one turn that write more pairs letter of the first pointer × place in the window): a cut by the row 0.27 (window 1) to 0.39 (window 5), with tolerance 0.56 to 0.82; a cut by the sign 0.07 to 0.15 and 0.59 to 0.80; row sign + end 0.00 to 0.14 and 0.00 to 0.60. With tolerance the reader mostly cannot tell the second letter.

Beware of the anchor of the window: at place 0 a cut by the row of `oteeody` yields only `ody`, never `eody` (another count of row signs above the item than in the fourth quadrant), so a window of one place does not write `-eody` there. The anchor is an axis that is not measured.

**Window by items** (the reader's wording: 1 to 5 neighbouring items of ring 3 or 4, the start of the window = setting of the section, the cut of an item free, stem any head of an item of ring 1). Without rays. On ring 4 the long items really lie side by side: `… d as teodar otodal sheky oteeody x s l` (above row places 42 to 46, 48 to 52, 54 to 56, 59 to 61).

| text | width | step | drawn wheel | `-edy` | `-eody` | `matched` | above | `ring` | above | boundaries shifted | above |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 507 words | 1 | without | 87 | 7 | 25 | 87.0 | 0 | 87.0 | 0 | 86.3 | 12 |
| | 1 | setting of the section | 94 | 17 | 25 | 94.0 | 0 | 94.0 | 0 | 89.6 | 19 |
| | 3 | setting of the section | 123 | 16 | 24 | 131.2 | 0 | 126.2 | 6 | 119.0 | 17 |
| hand 2 | 1 | without | 718 | 86 | | 718.0 | 0 | 718.0 | 0 | 715.0 | 13 |
| | 1 | always | 906 | 496 | | 906.0 | 0 | 906.0 | 0 | 906.4 | 10 |
| | 3 | setting of the section | 1,420 | 403 | | 1,612.5 | 4 | 1,421.8 | 10 | 1,418.3 | 12 |
| hand 3 | 1 | setting of the section | 975 | 232 | 13 | 975.0 | 0 | 975.0 | 0 | 979.7 | 6 |
| | 3 | setting of the section | 1,503 | 194 | 7 | 1,614.6 | 5 | 1,481.2 | 13 | 1,497.2 | 12 |

A window of one item is the same on every wheel (the items are the same, geometry does not enter), so the nulls of the wheels say nothing; with the step it writes almost half of the words in `-edy` of hand 2 (496 of 1,071), but that is only "the word can be composed from the head and the end of `oteeody` without `o`". A wider window is **worse** on the drawn wheel than on the dealt ones (hand 2, width 3: 1,420 against 1,612.5): the neighbours of `oteeody` on ring 4 (`sheky`, `x`) add less than random neighbours. That the long endings lie together on ring 4 does not help the procedure. Unambiguity: 0.02 (width 1) to 0.12 (width 5), the reader would recognise the pair, but the table has 238 to 1,094 words per setting.

The only place where section boundaries do something is the step as a setting of a section on 507 words: 94 against 89.6 (above 19 of 20), window 4: 137 against 132.5 (20 of 20). That is the known clustering of `-eody` / `-edy` by sections (I417), not a new link. In place (window of 3 items): `f57r.1–5` window `otodal sheky oteeody`, `o` kept, 9 words, of those 7 in `-eody`; `f57r.6–11` the same window, `o` skipped, 9 words, 5 in `-edy`; `f66r.50–51` the same window, `o` skipped, 6 words, 4 in `-edy`; block `qor` the same window, `o` kept, 8 words, 5 in `-eody`. But the window is the same for 12 sections of 20, so the setting of a section is not the window, only the step.

**Bench as a switch.** A word with a bench (`cth ckh cph cfh`) is read without it (`shckheody` as `sheody`). Hand 2, window by places, tolerance, width 1 (209 words with a bench):

| what the bench does | words | of those with a bench | marks elsewhere: words mean / at most | above | with a bench mean | above |
|---|---|---|---|---|---|---|
| nothing (step setting of the section) | 856 | 67 | 856.0 | | 38.6 | 20 |
| switches the step and stays | 807 | 68 | 814.8 / 818 | 0 | 36.6 | 20 |
| a word with a bench takes the second setting | 851 | 62 | 849.6 / 856 | 12 | 32.3 | 20 |
| a new turn from the bench | 983 | 69 | 998.5 / 1,015 | 0 | 54.4 | 20 |

Words with a bench read without it can be written more often than other words (67 against 38.6), in every row including "nothing"; the switch adds nothing to it: switching the step takes words away (807 and 851 against 856), a new turn from the bench gives less than a new turn from a random word (983 against 998.5). Hand 3 and the window by items the same (hand 2, items, width 1: 980 / 891 / 976 / 1,100 against 1,115.0). On the middle of `f66r` (window of 5 items): block `fary`, `o` kept: `shedy[KO] … shckheody*[K] dal shedy[KO]`. `shedy` next to `shckheody` does not need a switch of the step: `shedy` is `she` + `dy` and in the piece `dy` there is no `o`, so both settings write it.

## Reader

Not built. The assignment ties it to the bound procedure writing distinctly more than the nulls. The window by places stands above the nulls of the wheels, but (a) the whole difference is the stem `qok` (one item, on 1 of 20 dealt wheels), (b) it does not stand against shifted boundaries, so a turn per section that a reader would look for is not visible in the text, (c) it writes 17 to 23% of the words and with tolerance 56 to 82% of the words of the table are ambiguous; the unambiguously readable share comes out below the range (5 to 16% of the words) at which yesterday's reader did not find planted Latin. A strength probe for this encipherer was not run, it is an estimate from yesterday, not a measurement.

## Where it breaks

- **The step writes only what one ray already wrote.** `-edy` from `-eody` by skipping comes out where `-eody` stands: above `oteeody`, and above it lies a single stem, `qok`. `shedy` (148 in hand 2) does not need the step and with the step the drawn wheel writes it less than the dealt one (89 against 115.8). `chedy` (128), `okedy`, `otedy`, `okeedy`, `sheedy` it does not write: `ch-` is not on ring 1, `ok` and `ot` do not lie above `oteeody` and `shee` does not arise as a head.
- **In `f57r.1–5` `-eody` has seven different stems** (`sheody qokeeody qokeody okeody cheody qoteeody chteody`) and one ray writes two of them. Two pointers get around that break only at the price that the stem binds nothing any more, and then the drawn wheel is distinguished from the dealt one again only by `qok`.
- **A section as a unit of turn is hardly visible** in any of the forms (one ray, window by places, window by items without the step): shifted boundaries give the same or a little less (most the window by places, hand 2 width 5: 978 against 968.3; hand 3 width 1: 722 against 713.8, both above 20 of 20). A section is visible only in whether the words have `o`.
- **Tolerance costs unambiguity.** Both words of `f66r.54` from one ray are given only by the tolerance ± half a place, and with it 40% of the words of the table are ambiguous (bare ray 8%).

## What follows from it (the builder's hypotheses, not measured)

> ?? `qokar` is the only item of the wheel in `q` and lies exactly so that the count on the row cuts it after `q`, `qo` and `qok` (above it three row signs `l d r`) and under its `r` stands at one turn `oteeody`; a dealt wheel has this one time in twenty. If this is not chance, then `qok-` is not a stem like the others but one fixed place of the wheel: the words `qok…` would always be written from the same ray (`r` of the fourth quadrant) and only what stands under it on the inner disc would change. A prediction that can be tried in place: the endings of words in `qok-` (`-eedy`, `-edy`, `-ain`, `-aiin`, `-al`, `-ar`, `-eey`, `-y`) should be endings of items of rings 3 and 4 that get under the `r` of the fourth quadrant by turning, in the order in which they lie on the disc; and the words in `ok-` and `ot-`, which have the same endings, would have to have their own fixed place for them, which the wheel does not have as an item (`ok` is the head of `okal` and `okees`, `ot` only of `otey`).

> ?? `-edy` and `-eody` do not differ by a step of the copy but by what is copied: `e d y` is in no item and skipping `o` writes only the `qok-` words. What remains is that `-edy` is composed of two pieces with a seam between `e` and `dy` (`she|dy`, `oke|dy`, `ote|dy`: a head ending in `e` + `dy` from `oteeody`), whereas `-eody` is one piece `eody` from `oteeody`. The difference between the regimes would then be in where the seam stands (before `e`, or after it), not in `o`.

**Files:** `stems_run.txt` (stems of a cut by the row on the drawn and dealt wheels, words in `q-`, `qo-`, `qok-`, `sh-`, `she-`), `ambiguity_run.txt` (ambiguous words of the table by widths of the ray), `sums_run.txt` (sums without the step: mean of the null, highest draw, above how many of 20; from `sums.npz`), all three from `skip_extra.py`; `describe_run.txt` (summary, rules, cost of freedom, pairs of neighbours, switching, sections), `show_standing_run.txt` (the turn of `qokeody` with the step), `show_lines_run.txt` (lines word by word, A own turn of a section, B turn 65), `show_excess_run.txt` (which words in `-edy` carry the difference), `show_state_run.txt` (state of the wheel × `o`), `pointers_run.txt` (two pointers, windows, unambiguity, bench). The sums `sums.npz` (11 MB) are not in git, `skip_measure.py` makes them (~25 min).
