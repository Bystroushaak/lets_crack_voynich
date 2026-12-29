# 2026-12-04 ending_held_by_stretch

```toml
name = "ending_held_by_stretch"
date = 2026-12-04
what = "Is the ending of a word (`dy` against `y`) a choice per word, or a setting held along a stretch of text that switches by a jump? Hypothesis (the colleague's, unmeasured until then): the ending is a setting (which piece of the item is under the mark), held along a stretch and switched by a jump, not by drift; then there is no message in the ending. A cheaper explanation that had to fall first: the ending goes with the stem of the word after it (I414) and the \"stretch\" is a stretch of the same neighbours."
question = "Do two words of the same stem on a page agree in the ending more often than an ending dealt among words of the same stem with the same stem after it gives; and if so, does that agreement fall at the same distance exactly at the boundary of a line or paragraph (jump), or only with distance (drift)?"
measure = "Pairs of words of the same stem (N4) on one page, 1 to 10 words apart, by what lies between them: the same line / a line boundary within a paragraph / a paragraph boundary. The table and the `pooled` merge are from the tool with which I394 was measured (`workbench/b0/2026-11-24_meze/meze_line_unit.py`), with the stem as a condition. Values: `hold` = share of pairs with the same ending at distance 2 to 10; `line drop` = the same line minus across a line boundary at the same distance; `paragraph drop` = across a line boundary minus across a paragraph boundary (distances 1 to 30 by threes); both drops above the agreement that two words of that stem taken from the page would have; `drops` = the larger of the two in sds of the null; `distance fall` = agreement at 2 to 10 words minus at 21 to 60 words of the same page. Two families of endings are not mixed: main `y` / `dy` (stems written with both), on the side `ain` / `aiin`."
null = "By the same code, stems stay in place. Endings dealt among words of the same stem within a page: (a) nothing else is held; (n) only among words with the same stem of the word after (above it the holding is read); (s) only among words of the same position in the line and the same first unit of the word after; (sn) the same stem before and after. For drops null (b): nothing is dealt, the boundaries of lines and paragraphs of each page are shifted along its words by a random number of words (what holds, holds, and only the place of the boundaries is taken). 1,000 draws for the manuscript, 200 for planted texts; p = (1 + number of nulls ≥ value) / (1 + draws)."
control = "`box.control`, registration before measuring the manuscript (rule sha256 e0dfa775…, every part prints the same). PASSED: planted texts on the words, stems and shape of B hand 2, 5 % local errors, 20 of each. A choice per word with neighbour repetition 0.1 read as a choice in 19 of 20, as held in 0 of 20; a jump per line, per three lines and per paragraph read as a jump in 20, 20 and 20 of 20; drift with the memory of a line, three lines and a paragraph read as drift in 19, 19 and 19 of 20 and as a jump in 1, 1 and 1 of 20."
script = "workbench/b0/2026-12-04_konec/ending_common.py (pairs, table, values, nulls, planted texts), ending_held.py (registration, parts of the run, tables, gate), ending_show.py (example on words), ending_beside.py (post hoc lines), test_ending_common.py; stem and ending by import from workbench/b0/2026-12-04_kmen/stem_common.py and workbench/b0/2026-12-04_uprava/edit_common.py, dealing from workbench/b0/2026-12-04_fraze/phrase_common.py, table and `pooled` from workbench/b0/2026-11-24_meze/meze_line_unit.py"
commit = "see git log"
verdict = "By the registration UNDECIDED on the main variant (B hand 2, N4, `y` / `dy`): holding has p 0.014, so between the threshold \"holds\" (0.01) and \"choice per word\" (0.05). In substance: a setting held along a line or paragraph and switched by a jump it is not. The drop at the boundary of a line or paragraph is not there (p 0.62; a planted jump gives 5 to 13 dispersions of the null, the manuscript 0.3) and the agreement is 1.6 points above the null, not 6 to 13 as with a planted setting. Aside, on both hands B together: drift (holding p 0.001, drop p 0.71, local p 0.001)."
result = "B hand 2, 2,377 pairs: `hold` 0.6012 against null n 0.5849 (p 0.014), null a 0.5835 (p 0.049), null s 0.5869 (p 0.062), null sn 0.6000 (p 0.363; that one moves only 10 % of the words); `line drop` −0.0096 against null b −0.0034 (p 0.584); `paragraph drop` +0.0031 against −0.0034 (p 0.362); `drops` +0.33 (p 0.616); `distance fall` +0.0128 against null n −0.0036 (p 0.015). B hands 2 and 3, 4,155 pairs: `hold` 0.5845 against 0.5670 (p 0.001), `drops` +0.12 (p 0.710), `distance fall` p 0.001. Post hoc (after looking): the whole excess is in pairs within one line up to 4 words in the cell \"same ending and same run of `e`\" (hand 2: 0.407 against 0.360, p 0.001; B: 0.375 against 0.333, p 0.001); \"same ending, different run of `e`\" is not above null (0.238 against 0.247). Switch of the ending between two consecutive words of the same stem: within a line 0.379, across a line boundary 0.396, across a paragraph boundary 0.388."
facts = ["I415"]
files = ["counts_run.txt", "plants_1_run.txt", "plants_2_run.txt", "plants_3_run.txt", "manuscript_run.txt", "beside_post_hoc_run.txt", "show_run.txt", "rows_plants-1.json", "rows_plants-2.json", "rows_plants-3.json", "rows_manuscript.json"]
data_in_git = true
filled = "builder (worktree konec_1204), 4 Dec 2026"
```

**Hypothesis.** The ending of a word is not a choice per word but a setting of the wheel (which piece of the item is under the mark): it is held along a stretch of text and switches by a jump. Then there would be no message in the ending and it would be a trace of the state of the wheel.

**Result.** As written, the hypothesis did not hold. Words of the same stem near each other have the same ending only 1.6 points more often than an ending dealt by page with the stem of the word after held gives (0.601 against 0.585), and that agreement does not fall at the boundary of a line or paragraph. A planted setting held per line, three lines or paragraph gives an agreement of 0.67 to 0.93 and a drop at the boundary of 5 to 13 sds of the null; the manuscript 0.3. What is held, is held briefly: within four words in a line, and only where the run of `e` also agrees, that is where the word is written again almost whole.

> !! The registration's word is "nerozhodnuto" (p 0.014 lies between the two thresholds). "It is not a setting per line or paragraph" stands on the registered check (planted jump read 20 of 20) and on `drops`; "the whole word is held briefly" is a description after looking, not a measured result.

## What is measured (written before measuring)

- **Word** = (stem, ending) from `stem_common.stem` and `edit_common.parts_of`, the first reading of a word from `box.sources`. `qokeedy` = stem `k y`, ending `dy`; `qokeey` = stem `k y`, ending `y`.
- **Two families of endings, never together:** `y` (the stem ends in `y`: short `y`, long `dy`) and `ain` (short `ain`, long `aiin`). A stem is **free** when the unit writes it with both endings of its family. The main variant is only `y` / `dy`.
- **Pair** = two words of the same free stem on one page, 1 to 10 words apart in reading order. Kind: the same line / a line boundary within a paragraph / a paragraph boundary.
- **What the tool of I394 lacked** and is added on the side (`ending_common.py`, with tests): the condition of the stem, nulls by dealing, the null of shifted boundaries, the table by threes of words for the paragraph boundary, the drop with distance.
- **How the word of the verdict is read** (B hand 2, N4, `y` / `dy`): "choice per word" when `hold` has p > 0.05 above null n; "held along a stretch with a jump" when `hold` p ≤ 0.01 and `drops` above null b p ≤ 0.01; "drift" when `hold` p ≤ 0.01, `drops` p > 0.01 and `distance fall` above null n p ≤ 0.05; otherwise nerozhodnuto.
- **What the words do not say:** a jump whose stretches do not begin with a line, and a setting kept loosely, the measure reads as drift (the rows `hidden` and `hold 0.5` / `0.3` below). "Jump" means a jump at the beginning of a line or paragraph.

## Counts (`counts_run.txt`; only stems, no ending is compared)

| unit, N4 | words, lines, paragraphs, pages | stretches with 5+ words of one stem: line / paragraph / page | free stems `y`, words | pairs within 10 words: line / line boundary / paragraph boundary | pairs within 30 words across a paragraph boundary |
|---|---|---|---|---|---|
| B hand 2 | 10,843, 1,228, 169, 46 | 8 / 113 / 46 | 129, 4,619 | 2,377: 1,038 / 1,236 / 103 | 944 |
| B hand 3 | 10,967, 1,100, 285, 28 | 11 / 84 / 26 | 123, 3,680 | 1,776: 921 / 700 / 155 | 1,468 |
| B hands 2 and 3 | 21,810, 2,328, 454, 74 | 19 / 197 / 72 | 214, 8,603 | 4,155: 1,959 / 1,938 / 258 | 2,414 |
| A hand 1 | 10,573, 1,477, 227, 112 | 1 / 73 / 87 | 55, 1,947 | 469: 222 / 236 / 11 | 182 |

- **Lines with five words of one stem number 19 in B** (hand 2 has 8). A line therefore cannot be judged by unanimity and the measure is carried by pairs.
- At N3 hand 2 has 1,410 pairs, the family `ain` 439 (hand 2), 446 (hand 3), 472 (A).
- **How many pairs the measure needs** (planted texts on every, every second and every fourth page of hand 2; read correctly out of 20):

| size | jump line | jump 3 lines | jump paragraph | drift line | drift 3 lines | drift paragraph |
|---|---|---|---|---|---|---|
| 2,376 pairs | 20 | 20 | 20 | 19 | 19 | 19 |
| 1,210 | 19 | 20 | 20 | 16 | 19 | 16 |
| 602 | 13 | 6 | 20 | 7 | 11 | 7 |

All six are correct in 18 of 20 only on the whole of hand 2. By the registration, therefore, only units with at least 2,376 pairs are measured: B hand 2 and B hands 2 and 3. **B hand 3 (1,776), A hand 1 (469), N3 and the family `ain` were not measured.**

## Check (`plants_1_run.txt`, strength `plants_2_run.txt`, size `plants_3_run.txt`)

Planted texts have the words, stems and shape of B hand 2 (10,843 words); the stem stays, the word is rewritten by a word of the hand with the same stem and the desired ending. Median over 20 texts; `drops` in sds of null b.

| planted | `hold` / null n | p of holding | `drops` | read as: choice / jump / drift / nerozhodnuto |
|---|---|---|---|---|
| choice per word (word of null n), ending of the word before repeated at 0.1 | 0.585 / 0.584 | 0.33 | −0.4 | **19** / 0 / 0 / 1 |
| jump per line | 0.669 / 0.606 | 0.005 | +12.7 | 0 / **20** / 0 / 0 |
| jump per three lines | 0.851 / 0.718 | 0.005 | +5.2 | 0 / **20** / 0 / 0 |
| jump per paragraph | 0.927 / 0.802 | 0.005 | +12.6 | 0 / **20** / 0 / 0 |
| drift, line memory (8.8 words) | 0.611 / 0.576 | 0.005 | +0.9 | 0 / 1 / **19** / 0 |
| drift, memory of three lines | 0.654 / 0.604 | 0.005 | +0.8 | 0 / 1 / **19** / 0 |
| drift, paragraph memory (64 words) | 0.676 / 0.625 | 0.005 | +0.6 | 0 / 1 / **19** / 0 |

On the side, without a check (strength):

| planted | read as: choice / jump / drift / nerozhodnuto |
|---|---|
| choice, repetition 0.3 / 0 | 17 / 0 / 0 / 3; 19 / 0 / 0 / 1 |
| jump per 25 words, blind to lines (`hidden`) | 0 / 0 / **20** / 0 |
| jump per line, setting kept at 0.5 / 0.3 | 7 / 6 / 3 / 4; 16 / 0 / 1 / 3 |
| jump per three lines, 0.5 / 0.3 | 0 / 3 / 17 / 0; 9 / 2 / 6 / 3 |
| jump per paragraph, 0.5 / 0.3 | 1 / 18 / 0 / 1; 11 / 1 / 1 / 7 |
| drift with half the swing, line / 3 lines / paragraph | 4 / 0 / 8 / 8; 3 / 0 / 14 / 3; 4 / 0 / 5 / 11 |

- **Reach:** a setting always kept (with 5 % errors) the measure recognizes as a jump always; kept by half only at the paragraph; kept in a third of cases it reads as a choice per word. A weak setting is thus below reach and a jump cannot be told from drift in it.
- **Why the drops have a null of their own.** Three pilots on planted texts before registration (they are listed in it): above the null of dealt endings a jump per three lines was read in 15 of 20 and drift with line memory as a jump in 4 of 20, because what is held clusters agreements and dealing shows a drop narrower than it is. The null of shifted boundaries evened that out.

## Manuscript (`manuscript_run.txt`; measured once)

**B hand 2, N4, `y` / `dy` (main variant), 2,377 pairs.** Null n moves the ending of 46 % of the words, null s 79 %, null sn 10 %.

| value | manuscript | null n (p) | null a (p) | null s (p) | null sn (p) |
|---|---|---|---|---|---|
| `near` (neighbours in a line) | 0.6680 | 0.6455 (0.170) | 0.5858 (0.004) | 0.6239 (0.049) | 0.6733 (0.869) |
| **`hold`** | **0.6012** | **0.5849 (0.014)** | 0.5835 (0.049) | 0.5869 (0.062) | 0.6000 (0.363) |
| `distance fall` | +0.0128 | −0.0036 (0.015) | +0.0028 (0.203) | +0.0069 (0.275) | +0.0110 (0.319) |
| unanimous lines (8 groups) | 0.375 | 0.099 (0.013) | 0.095 (0.029) | 0.132 (0.067) | 0.314 (0.507) |
| unanimous paragraphs (204 groups) | 0.137 | 0.130 (0.317) | 0.121 (0.181) | 0.119 (0.117) | 0.133 (0.273) |

| drop | manuscript | null b (p) |
|---|---|---|
| `line drop` | −0.0096 | −0.0034 (0.584) |
| `paragraph drop` | +0.0031 | −0.0034 (0.362) |
| **`drops`** | **+0.33 sd** | **(0.616)** |

Agreement by distance (share of the same endings / null n / pairs):

| distance | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| the same line | 0.67 / 0.65 / 247 | 0.67 / 0.61 / 227 | 0.60 / 0.57 / 174 | 0.62 / 0.57 / 145 | 0.55 / 0.57 / 93 | 0.71 / 0.63 / 75 | 0.39 / 0.44 / 41 | 0.50 / 0.50 / 20 | 0.46 / 0.40 / 13 | 0.67 / 0.56 / 3 |
| across a line boundary | 0.60 / 0.59 / 10 | 0.54 / 0.55 / 37 | 0.58 / 0.58 / 62 | 0.67 / 0.63 / 110 | 0.57 / 0.59 / 118 | 0.59 / 0.57 / 152 | 0.60 / 0.62 / 174 | 0.55 / 0.57 / 184 | 0.65 / 0.62 / 188 | 0.59 / 0.58 / 201 |

- **The word of the gate: NEROZHODNUTO.** `hold` p 0.014 is neither under 0.01 nor over 0.05.
- The excess sits within one line at a distance of 1 to 4 words (793 pairs). Across a line boundary there are only 219 pairs at that distance, so "it ends with the line" cannot be said from here: `line drop` sees only distances where both groups exist, and there is nothing there.
- Null sn (the same stem before and after) takes the holding away, but moves only a tenth of the words; its silence is weak.

**B hands 2 and 3, N4, `y` / `dy` (on the side), 4,155 pairs: DRIFT.** `hold` 0.5845 against null n 0.5670 (p 0.001), null a 0.5642 (p 0.004), null s 0.5677 (p 0.010), null sn 0.5858 (p 0.718); `drops` +0.12 (p 0.710); `distance fall` +0.0110 against −0.0045 (p 0.001); `near` 0.6499 against 0.6094 (p 0.005). Unanimous lines 5 of 18 (0.278 against 0.148, p 0.055).

### Post hoc (`beside_post_hoc_run.txt`; after looking, without a verdict)

**B hands 2 and 3 without the outermost words of a line** (3,231 pairs): `hold` 0.5927 against null n 0.5708 (p 0.001); `drops` +1.06 (p 0.262). **Without first lines of paragraphs** (3,208 pairs): `hold` 0.5850 against 0.5685 (p 0.006); `drops` −0.48 (p 0.903). The holding is not made by the outermost words (a lesson of I394) nor by the first lines of paragraphs (I395). The main script left out the same two rows for hand 2 alone: it applied the size gate to every row, not to the unit (1,771 and 1,998 pairs); on hand 2 they were not measured.

**Where the holding sits: the ending together with the run of `e`.** Pairs of the same free stem; share of pairs in the row of the table, in brackets null n and p.

| pairs | count (hand 2 / B) | same ending and `e` | same ending, different `e` | different ending, same `e` | the same word whole |
|---|---|---|---|---|---|
| the same line, 1 to 4 words, hand 2 | 793 | **0.407 (0.360; 0.001)** | 0.238 (0.247; 0.820) | 0.172 (0.182; 0.897) | 0.270 (0.242; 0.002) |
| the same line, 1 to 4 words, B | 1,465 | **0.375 (0.333; 0.001)** | 0.248 (0.253; 0.747) | 0.196 (0.205; 0.916) | 0.241 (0.218; 0.002) |
| the same line, 5 to 10, hand 2 | 245 | 0.351 (0.335; 0.208) | 0.212 (0.217; 0.631) | 0.208 (0.209; 0.592) | 0.241 (0.232; 0.345) |
| across a line boundary, 1 to 4, hand 2 | 219 | 0.338 (0.336; 0.495) | 0.283 (0.265; 0.218) | 0.119 (0.130; 0.807) | 0.247 (0.224; 0.122) |
| across a line boundary, 1 to 4, B | 307 | 0.326 (0.318; 0.368) | 0.290 (0.264; 0.088) | 0.156 (0.165; 0.759) | 0.215 (0.198; 0.149) |
| across a line boundary, 5 to 10, hand 2 | 1,017 | 0.336 (0.338; 0.575) | 0.257 (0.253; 0.385) | 0.182 (0.184; 0.617) | see the output |

A setting of the ending would add pairs with the same ending regardless of `e`. It is added only by the cell where both the ending and the run of `e` agree; part of them has the same prefix too (the same word), part another (hand 2: 0.137 against 0.118, p 0.008).

## Example on words (`show_run.txt`; description)

f66r is from his reading from paper (`box.sources.f66r.lines("paper")`, file `papir_prepis.txt`), f75r as `box.sources` gives it (ZL). `[ending]` after a word; `*` = an ending different from that of the last word of the same stem N4 higher on the page; `P` = first line of a paragraph. Whole pages are in the output; here the lines that matter.

**f66r, lines 50 to 55** (I371):

```
P f66r.50  pdaiin[aiin] oteedy[dy] opchedy[dy] chap chefchy[y] shddy[dy] ypches cholpchd okedals            dy:y 3:1, -eody:-edy 0:2
  f66r.51  sair shekey[y] qokeedar okal okedy[dy] qokeedy[dy] qokal okedy[dy] qokshd                        dy:y 3:1, -eody:-edy 0:3
  f66r.52  ykshedy[dy] chady[dy] cthdy[dy] qokees cheeo okchody[dy] chekeey[y] chedy[dy] chckhy[y]          dy:y 5:2, -eody:-edy 0:2
  f66r.53  shdy[dy] qotedy[dy] chdy[dy] chedy[dy] qotedal chcpheor ykady[dy] dar *qotey[y] kolar            dy:y 5:1, -eody:-edy 0:2
  f66r.54  qokeeody[dy] qokeody[dy] qokeody[dy] qokar sheky[y] qokeeody[dy] okedy[dy] kodary[y]             dy:y 5:2, -eody:-edy 4:1
  f66r.55  ykeeody[dy] choekeey[y] okeody[dy] chekeody[dy] *qokeey[y] dyky[y] chctho rotaiin[aiin]          dy:y 3:3, -eody:-edy 3:0
```

- **I371 is not a switch of the ending.** `-eody` : `-edy` is 0 : 9 on lines 50 to 53 and 7 : 1 on lines 54 and 55, exactly as the fact says; the ending `dy` : `y` is by lines 3:1, 3:1, 5:2, 5:1, 5:2, 3:3. What switches on line 54 is the `o` before `dy`, and the rule of stem N4 counts that into the stem (`k e o y` against `k y`), not into the ending. The jump from which the hypothesis arose is real, but lies in another part of the word.
- On the whole of f66r (32 lines) the ending `y` / `dy` within the same stem switches in 25 words; on f75r (53 lines) in 67.

**f75r, lines 11 to 14:**

```
  f75r.11  qokeedy[dy] qokair oly[y] qokeedy[dy] dy[y] qokal okar *shedy[dy] dor chekam                     dy:y 3:2
  f75r.12  ssheckhy[y] qokal oly[y] *shey[y] r ol *cheey[y] shey[y] dy[y] olshedy[dy] *qoky[y]              dy:y 1:7
  f75r.13  pchedy[dy] *keedy[dy] qokedy[dy] qokedy[dy] qokedy[dy] qokedy[dy] qokain[ain] olshedy[dy]        dy:y 7:0
  f75r.14  sain[ain] al keishy[y] qokain[ain] dy[y] olshedy[dy] qokain[ain] chckhy[y] qokain[ain] otar aly[y]   dy:y 1:4
```

Line 12 is almost all `y`, line 13 all `dy` (four times `qokedy`), line 14 `y` again. This is what "a line holds" looks like; in the count over the whole hand, however, it does not stand above the null.

**Ten longest stretches in B where words of the same stem hold the same ending** (family `y`; in brackets the share of the long ending of that stem in B):

| words | stem, ending | from where to where | lines, paragraphs | words |
|---|---|---|---|---|
| 17 | `k y`, `y` (0.55) | f103v.20 to .35 | 12, 4 | `qokeey qokey keey ykeey qokeey qokeey okeey okeey ykeey qokeey okeey qokeey qokeey qokeeey okey ykeey okeey` |
| 15 | `t y`, `dy` (0.58) | f76v.5 to .22 | 8, 3 | `otedy oteedy otedy otedy oteedy qoteedy qotedy qoteedy otedy otedy qoteedy otedy qoteedy qotedy teedy` |
| 14 | `sh y`, `dy` (0.61) | f75r.27 to .46 | 11, 2 | see the output |
| 13 | `k y`, `dy` | f76v.2 to .8 | 6, 1 | `keedy qokeedy qokeedy qokeedy kedy okedy okeedy okeedy qokedy qokeedy qokeedy okeedy okeedy` |
| 13 | `k y`, `dy` | f76v.11 to .23 | 10, 2 | `qokedy qokedy qokeedy okeeedy qokeedy qokedy qokedy qokedy qokedy qokeedy qokeedy qokedy qokeedy` |
| 13 | `k y`, `dy` | f78r.11 to .24 | 8, 1 | `okeedy qokedy kedy okedy kedy kedy qokedy okedy kedy okeedy okeedy qokeedy kedy` |
| 13 | `k y`, `y` | f103r.24 to .32 | 8, 3 | `oky okeeey okeey okeey qokeey qokeey qokeey okeey qokeeey qokeey qokeey qokey okeey` |
| 12 | `k y`, `dy` | f26r.3 to .9 | 7, 2 | `ykeedy qokedy qokedy qokeedy qokedy qokedy qokedy qokeedy qokeedy qokedy okedy okeedy` |
| 12 | `k e o y`, `dy` (0.95) | f66r.54 to .72 | 7, 4 | `qokeeody qokeody qokeody qokeeody ykeeody okeody qokeody okeody keody keody qokeody ykeeody` |
| 12 | `k y`, `dy` | f75r.37 to .41 | 5, 1 | see the output |

The longest stretches go across 2 to 4 paragraphs and lie on pages with a preponderance of one ending (`dy` : `y` on f76v 154 : 84, on f78r 106 : 43, on f103v 84 : 156, on f103r 110 : 186). The share of the page is held by all the nulls, because they deal within a page; a long stretch alone therefore says nothing above the null.

**Where the ending switches** (two consecutive words of the same stem on a page, the whole of B):

| between them | switch out of pairs | share |
|---|---|---|
| nothing, the same line | 591 of 1,559 | 0.379 |
| line boundary | 1,073 of 2,710 | 0.396 |
| paragraph boundary | 844 of 2,173 | 0.388 |

Family `ain`: 0.366 / 0.351 / 0.355. The ending switches between two words of the same stem in four cases out of ten, whatever lies between them.

**Ten jumps among the longest stretches** (family `y`; the word after the jump opens a line in none of the ten):

| stem | before → after | line boundaries between | paragraph boundary | the line of the jump begins with a gallows | line before / line of the jump |
|---|---|---|---|---|---|
| `sh y` | 7× `y` → 14× `dy`, f75r.25 → .27 | 2 | yes, first line of a paragraph | yes (`pdalshor`) | `dain ol sheol dain ol qoly dar ajy` / `pdalshor shtol qoty pshar >>shedy<< okaldy dar otar otody dy rol` |
| `k y` | 7× `y` → 7× `dy`, f81v.11 → .12 | 1 | no | no (`qol`) | `yshey qokeey okeey oky ykeey qoky oky lky olchy ky dsholyd` / `qol ol chdy shedy >>qokedy<< ytedy chetedy lkedey ytedy` |
| `ch y` | 9× `dy` → 6× `y`, f104v.16 → .17 | 1 | no | no (`ycheechy`) | `… chdy qokchedy olkchy qokain dadam` / `ycheechy >>cheey<< cheos ais otkchedy …` |
| `ch y` | 9× `dy` → 6× `y`, f111v.42 → .46 | 4 | yes | no (`sol`) | `pollaiin okain sheal pchedain opchey …` / `sol >>chey<< lkeey rolkeey chckhy …` |
| `k y` | 6× `y` → 7× `dy`, f108v.28 → .29 | 1 | no | no (`dar`) | `paror aiin shedy qokey qol eees aiin …` / `dar chey o cheol chedeey >>qokeedy<< chea?` |
| `t y` | 6× `y` → 6× `dy`, f79r.28 → .32 | 4 | yes | no (`sol`) | `polshey oltshedy sheol ykeey okeey …` / `sol cheedy >>qoteedy<< okaiin ol olaiin …` |
| `t y` | 6× `y` → 6× `dy`, f81r.8 → .9 | 1 | no | no (`qoteesy`) | `pchedy qokeey oty qotey oteey oly` / `qoteesy >>qotedy<< qokeedy chcphey` |
| `ch y` | 5× `y` → 9× `dy`, f111v.38 | 0 | no | no (`ycheey`) | `ycheey o aiin checkhey otain qotl chear >>chedy<< qokeey okeedy lkeey` |
| `ch y` | 7× `dy` → 5× `y`, f76r.24 → .25 | 1 | no | no (`qoloin`) | `… olain chedy shecthy qokey lor` / `qoloin >>chey<< qokeey lchedy chckhy chey ky chey …` |
| `k y` | 5× `dy` → 6× `y`, f115r.10 → .20 | 10 | yes | no (`lcheod`) | `pcheodain qokchey qotchedy …` / `lcheod lkchedy chockhy chedy qokchedy >>qoky<< …` |

Five of the ten jumps lie exactly on one line boundary (f81v.11 → .12 is the cleanest: seven words of the stem `k y` with the ending `y` on one line, from the next line `dy`). These are selected places; in the count over all switches (the table above) the line boundary adds nothing.

## Where it breaks and a new hypothesis

- The holding is short (within 4 words), sits in a line and is carried only by a pair with the same ending and the same run of `e`.
- Lines where five words of one stem stand are few (8 in hand 2, 18 in B), but they are unanimous three times more often than the null gives (3 of 8 against 0.10; 5 of 18 against 0.15): f81v.11, f75r.13.
- The jump from I371 is in the `o` before `dy`, so in the stem by N4, not in the ending.

> ?? Builder's hypothesis (not measured): the ending is not a setting of a stretch of text but a property of the item on which the finger stands at the moment. When a word of the same stem returns within four words, it is written again almost whole (ending and run of `e`, often the prefix too): the mark on the item stayed as it was. As soon as the finger goes round more items in the meantime, the mark is laid again and the ending is free again (it switches in 4 cases out of 10). A "stretch" is then a batch of returns to the same item, not a line or a paragraph. Test: for pairs of the same stem within 4 words, divide by how many words of OTHER stems lie between them (0, 1, 2, 3). "The mark stays on the item" gives agreement of the whole word even across foreign words and a drop with the number of foreign stems, not with distance in words; "the finger stands" (babble) gives it only at 0. And separately: whether the batch ends with a line; in hand 2 there are 219 pairs for it, in the whole of B 307, it needs B and A together and a planted text of its own.

> ?? Second (not measured): what I371 saw as a switch is an inserted `o` before the ending (`qokeody` against `qokedy`). Level N4 counts it into the stem. The question of the stretch should be asked again for `o` before `dy`: is it held along lines (f66r.54 and .55 against .50 to .53) and does it switch by a jump? There are fewer stems with both forms, counts first.

## Limits

- The registration's verdict is "nerozhodnuto"; the threshold of "holds" (0.01) was missed by the main variant by 0.004.
- Null n moves the ending of 46 % of the words, so against it only about half of what is held is visible.
- A setting kept in a third of cases and a jump that does not begin with a line are below reach: the first is read as a choice, the second as drift. "It is not a jump" holds for a setting kept at least by half and aligned to a line or paragraph.
- B hand 3, A hand 1, N3 and the family `ain` / `aiin` were not measured (too few pairs). The rows "without outermost words" and "without first lines" for hand 2 alone were not either; for B together they are post hoc.
- Drift on B together is a row on the side, not a verdict; hand 3 is not judged separately in it.
- The thresholds of the shape (0.05 for a choice, no band between a jump and drift) were set after three pilots on planted texts, before the manuscript; it is in the registration.
- All pages of B except f66r are ZL; f66r is in the units from `remotefox/cteni`, in the example from paper.
- The ending is read from the first reading of a word; stem N4 merges `-ey` and `-eey` with `-y`, so "`y`" here means `qoky`, `qokey` and `qokeey`.

## How to run it

From `data/`, one process, each part within 10 minutes on one core (about 20 minutes together):

```
cd data
export PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze:../workbench/b0/2026-12-04_konec
timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_konec/test_ending_common.py -q
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_held.py --part counts > results/2026-12-04_ending_held_by_stretch/counts_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_held.py --part plants-1 > results/2026-12-04_ending_held_by_stretch/plants_1_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_held.py --part plants-2 > results/2026-12-04_ending_held_by_stretch/plants_2_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_held.py --part plants-3 > results/2026-12-04_ending_held_by_stretch/plants_3_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_held.py --part manuscript > results/2026-12-04_ending_held_by_stretch/manuscript_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_beside.py > results/2026-12-04_ending_held_by_stretch/beside_post_hoc_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_show.py > results/2026-12-04_ending_held_by_stretch/show_run.txt
```

The parts `plants-*` save rows into `rows_plants-*.json`; the part `manuscript` loads them, verifies the registration, and when the check failed or the unit does not have enough pairs, it does not measure the manuscript.

**Files:** `counts_run.txt` (counts of stretches and pairs, only stems), `plants_1_run.txt` (registration and seven checked planted texts of 20 each), `plants_2_run.txt` (strength: weaker setting, blind jump, weaker drift), `plants_3_run.txt` (size: every second and fourth page), `manuscript_run.txt` (gate of counts, manuscript, tables by distance, gate of the verdict), `beside_post_hoc_run.txt` (post hoc: without outermost words, without first lines, ending with the run of `e`), `show_run.txt` (f66r and f75r by lines, longest stretches, switches, jumps with context; both families), `rows_*.json` (rows of the parts for the gate).
