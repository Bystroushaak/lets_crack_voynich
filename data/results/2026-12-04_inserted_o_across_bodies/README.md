# 2026-12-04 inserted_o_across_bodies

```toml
name = "inserted_o_across_bodies"
date = 2026-12-04
what = "On f66r `-eody` : `-edy` is 0 : 9 on lines .50 to .53 and 7 : 1 on .54 and .55 (I371). Is the inserted `o` before `dy` a setting of a stretch of text (another item of the wheel under the mark, valid for all the words of the stretch), or just a batch of one body written again (`qokeeody qokeody qokeody qokeeody`)? A cheaper explanation that should have fallen first: a batch of one body (I413, I415 after looking)."
question = "Do the words of OTHER bodies nearby also have `o` before `dy` more often than the page and the batches of individual bodies give, near a word that has it?"
measure = "Pattern: the word ends in a run of `e` + (`o`) + `dy`; it has `o` or it does not. Body: the stem N4 of the word after taking out that `o` (`qokeody`, `qokeeody`, `qokedy` = `k y`). Pairs of words with the pattern, of bodies written in the unit both ways, on one page, 1 to 10 words apart; the value `both` = share of pairs in which both words have `o` (\"both without\" is not counted). Main: pairs of DIFFERENT bodies. Separately: pairs of the SAME body. The table by distance and boundary between words, the drops at the boundary of a line and paragraph and the dealing are from the tool of I415 (`ending_common.py`), only the agreement of a pair is changed."
null = "By the same code, bodies stay in place. Null c (verdict for different bodies): nothing is dealt, the order of `o` among the words of each body on a page is rotated by a random number of words of that body; it holds the batches of the body and takes only where the batches of different bodies stand against each other. Nulls by dealing `o` among words of the same body on a page: n (only among words with the same body of the word after; verdict for the same body and on the side of c in every table), a (nothing else), s (position in the line and seam), sn (both neighbours). Null b (shifted boundaries of lines and paragraphs) for the drops. 1,000 draws for the manuscript, 200 for planted texts."
control = "`box.control`, third registration (rule sha256 262642e6…), before measuring the manuscript. PASSED, 10 of 10: planted texts on the words, bodies and shape of B hands 2 and 3, 5 % local errors, 20 of each. Read as a setting: choice per word 0, batch of the body per line 0, per two lines 1, per paragraph 2 of 20; setting per line, per two lines and per paragraph 20, 20 and 20 of 20, kept by half 20, 20 and 20 of 20. The first registration (verdict above null n) failed the check, the second had a wrong size gate; the manuscript was not measured under them."
script = "workbench/b0/2026-12-04_vlozene_o/inserted_common.py (pattern, body, pairs, values, nulls, planted texts), inserted_held.py (registration, parts of the run, gates), inserted_probe.py (strength probes before registration), inserted_show.py (example on words), inserted_beside.py (description after looking), test_inserted_common.py, test_inserted_held.py; from workbench/b0/2026-12-04_konec/ending_common.py the table, drops and the null of shifted boundaries, from workbench/b0/2026-12-04_kmen/stem_common.py the stem, from workbench/b0/2026-12-04_fraze/phrase_common.py the dealing, from workbench/b0/2026-11-24_meze/meze_line_unit.py `pooled`"
commit = "see git log"
verdict = "By the registration UNDECIDED (NOTHING HOLDS) on the main variant (B hands 2 and 3): a setting across bodies is not there and the dose of a body is not seen by the measure either. After viewing, without a verdict: on f66r it is the dose of one body (`k y`), across bodies nothing; the only place in B where `o` is carried by different bodies together is the first paragraph of f57r, the verso of the folio with the wheel."
result = "B hands 2 and 3: of 5,786 pairs of different bodies 52 have `o` in both words, `both` 0.00899 against null c 0.00906 (p 0.555) and null n 0.00896 (p 0.534); a planted setting gives 0.013 to 0.053. Pairs of the same body: 6 of 1,441, 0.00416 against null n 0.00339 (p 0.271). Drops at the boundaries +0.44 sd of null b (p 0.561). On the side, the whole of B (with hand 5, so with f66r and f57r): 115 of 6,316, 0.0182 against c 0.0151 (p 0.025), against n 0.0180 (p 0.416); the word UNDECIDED. After looking: pages of B outside hands 2 and 3 (9 pages) 50 of 297 against c 0.112 (p 0.004); f57r alone 20 of 32 (0.625 against 0.334, p 0.010); f66r alone 3 of 35 (0.086 against 0.100, p 0.678), for the same body 17 of 33 (0.515 against 0.343, p 0.101); hand 5 without f57r and f66r 10 of 127 (p 0.131)."
facts = ["I416"]
files = ["counts_run.txt", "probe_B_hand_2_run.txt", "probe_B_hand_3_run.txt", "probe_B_hands_2_and_3_run.txt", "probe_half_paragraph_run.txt", "probe_second_run.txt", "probe_third_run.txt", "first_registration_plants_1_run.txt", "plants_1_run.txt", "plants_2_run.txt", "plants_3_run.txt", "plants_4_run.txt", "plants_5_run.txt", "manuscript_run.txt", "beside_post_hoc_run.txt", "show_run.txt", "rows_plants-1.json", "rows_plants-2.json", "rows_plants-3.json", "rows_plants-4.json", "rows_plants-5.json", "rows_manuscript.json"]
data_in_git = true
filled = "builder (worktree vlozene_o_1204), 4 Dec 2026"
```

**Question.** I415 showed that what switches on f66r between lines .53 and .54 is not the ending of the word but the `o` inserted before `dy`. Is it an `o` of a setting of a stretch (then words of other bodies in the stretch have it too), or a batch of one body written again (then it agrees only within the body)?

**Result.** In B hands 2 and 3 there is no setting across bodies: pairs of different bodies with `o` in both words number 52, the null gives 52.4. A planted setting, even kept only by half, the measure found in 20 texts of 20. A batch of the body is not seen there by the measure either (6 pairs of the same body, p 0.27), so the registration's word is "undecided (nothing holds)", not "only a batch of the body". On f66r itself it is after looking a batch of the body `k y` and nothing across bodies. One place, however, behaves like a setting: the first paragraph of f57r.

> !! The registration's verdict holds for B hands 2 and 3, where neither f66r nor f57r is (ZL lists them as hand 5). Everything about f66r, f57r and hand 5 is a description after looking on units far below the size on which the check passed.

## What is measured (written before measuring)

- **Pattern:** a word whose first reading in `box.sources` ends in `e` `d` `y` (without `o`) or in `e` `o` `d` `y` (with `o`). Other words do not have the pattern (`okchody`, `qokeey`, `dy`).
- **Body:** the stem N4 (`stem_common`) of the word after taking out that `o`. `qokeeody`, `qokeody`, `qokedy` → `k y`; `cheody`, `chedy` → `ch y`; `sheody` → `sh y`; `oteeody` → `t y` (test `test_sign_and_body_of_the_words_of_the_question`).
- **Free body:** the unit writes it both with `o` and without. Pairs are made only of words of free bodies.
- **Pair:** two words with the pattern on one page, 1 to 10 words apart; separately pairs of different bodies and pairs of the same body.
- **The word of the verdict** (B hands 2 and 3): "setting across bodies" when `both` of different bodies has p ≤ 0.01 above null c; "only a batch of the body" when it has p > 0.05 and `both` of the same body has p ≤ 0.01 above null n; "undecided (nothing holds)" when both p > 0.05; otherwise undecided.
- **The size gate** is on the unit, not on a row of the table: a unit is measured when it has at least as many pairs of different bodies as the smallest shape (the main unit, every second page of it) on which all registered planted texts were read correctly.

## Counts (`counts_run.txt`; without a look at position)

| unit | words, pages | `-eody` : `-edy` | bodies with the pattern, free | pairs of different bodies within 10 words (line / line boundary / paragraph boundary) | of them with `o` in at least one | pairs of the same body, with `o` |
|---|---|---|---|---|---|---|
| B hand 2 | 10,843, 46 | 75 : 2,220 | 176, 14 | 3,178 (1,353 / 1,663 / 162) | 133 | 974, 36 |
| B hand 3 | 10,967, 28 | 175 : 1,560 | 153, 23 | 2,056 (976 / 788 / 292) | 345 | 464, 60 |
| **B hands 2 and 3** | 21,810, 74 | 250 : 3,780 | 251, 31 | **5,786** (2,553 / 2,736 / 497) | 514 | 1,441, 96 |
| B all hands | 23,179, 83 | 312 : 4,000 | 259, 35 | 6,316 (2,781 / 2,996 / 539) | 677 | 1,563, 155 |

- **By hands** (`-eody` : `-edy`): hand 3 175 : 1,560, hand 2 75 : 2,220, hand 5 53 : 145, no hand 9 : 71, hand 4 0 : 4. Hand 5 has `o` in 27 % of words with the pattern, hand 3 in 10 %, hand 2 in 3 %.
- **By bodies:** `k y` 79 : 971, `ch y` 65 : 575, `t y` 51 : 506, `sh y` 32 : 518, `p ch y` 11 : 159, `l k y` 10 : 68, `k ch y` 7 : 93, `o l k y` 5 : 71, `t ch y` 4 : 105, `p sh y` 4 : 13.
- **By pages:** f104r 22 : 44, f66r 21 : 42, f113r 20 : 53, f105r 16 : 61, f86v3 14 : 33, f57r 13 : 11, f113v 12 : 45, f106v 10 : 52, f115r 9 : 71, f115v 9 : 66.
- **One hand is not enough** (probes `probe_*_run.txt`, 6 texts of each, 100 draws, only planted texts): a setting kept by half was read as a setting in 1, 1 and 3 texts of 6 on hand 2 and in 3, 2 and 1 on hand 3; on both hands together in 5, 6 and 4. The main unit is therefore B hands 2 and 3.

## Check (`plants_1_run.txt` to `plants_5_run.txt`)

Planted texts have the words, bodies and shape of B hands 2 and 3 (21,810 words, share of `o` 0.062); a word keeps its body and only gets or loses `o`. Choice = `o` of the word of null n. Batch = every stretch and every body draws separately. Setting = the stretch draws once for all bodies. 5 % of words keep the `o` from the text of the choice (local error). Medians over 20 texts.

| planted | `both` of different bodies / null c / null n | `both` of the same body / null n | read as: setting / batch / nothing / undecided |
|---|---|---|---|
| choice per word | 0.0090 / 0.0091 / 0.0089 | 0.0035 / 0.0034 | **0** / 0 / 20 / 0 |
| batch of the body per line | 0.0048 / 0.0052 / 0.0046 | 0.0318 / 0.0182 | **0** / 19 / 1 / 0 |
| batch of the body per two lines | 0.0040 / 0.0044 / 0.0044 | 0.0381 / 0.0224 | **1** / 18 / 0 / 1 |
| batch of the body per paragraph | 0.0059 / 0.0056 / 0.0057 | 0.0569 / 0.0423 | **2** / 15 / 0 / 3 |
| setting per line | 0.0312 / 0.0081 / 0.0245 | 0.0201 / 0.0135 | **20** / 0 / 0 / 0 |
| setting per two lines | 0.0510 / 0.0122 / 0.0385 | 0.0468 / 0.0295 | **20** / 0 / 0 / 0 |
| setting per paragraph | 0.0532 / 0.0223 / 0.0426 | 0.0389 / 0.0295 | **20** / 0 / 0 / 0 |
| setting per line, by half | 0.0132 / 0.0063 / 0.0112 | 0.0090 / 0.0060 | **20** / 0 / 0 / 0 |
| setting per two lines, by half | 0.0153 / 0.0070 / 0.0127 | 0.0121 / 0.0085 | **20** / 0 / 0 / 0 |
| setting per paragraph, by half | 0.0188 / 0.0091 / 0.0159 | 0.0153 / 0.0104 | **20** / 0 / 0 / 0 |

On the side, without a check:

| planted | read as: setting / batch / nothing / undecided |
|---|---|
| batch of the body kept by half: line, two lines, paragraph | 0 / 11 / 4 / 5; 0 / 15 / 4 / 1; 0 / 10 / 6 / 4 |
| every second page (2,816 pairs): choice; batches | 0 / 0 / 20 / 0; 1 / 17 / 0 / 2, 0 / 19 / 0 / 1, 0 / 19 / 0 / 1 |
| every second page: full settings | 20, 20, 20 as a setting |
| every second page: settings by half (line, two lines, paragraph) | 18, 20, 17 as a setting |

- **Reach.** A setting kept at least by half and lasting a line to a paragraph the measure recognizes on B hands 2 and 3 always. A batch of the body kept fully it recognizes in 15 to 19 of 20, kept by half only in 10 to 15: the word "only a batch of the body" therefore has a smaller reach than the word "setting".
- **Size gate:** on half of the pages a setting per paragraph by half is read in 17 of 20, so 5,786 pairs are needed. Measured are B hands 2 and 3 (5,786) and the whole of B (6,316). **B hand 2 (3,178) and B hand 3 (2,056) were not measured.**

### Three registrations (the manuscript was measured only under the third, once)

1. **The first** (rule sha256 2492935a…; verdict above null n, threshold 0.025) **failed the check** already in the first part: a batch of the body per paragraph was read as a setting in 3 of 20 (2 allowed). The output is `first_registration_plants_1_run.txt`. Cause: words written in batches spread the agreement across bodies more than the dealing of `o` shows (p of a batch per paragraph above null n went from 0.005 to 0.995). The tool got null c, which holds the batches.
2. Probes under the larger of the p of both nulls (`probe_second_run.txt`, `probe_third_run.txt`, 20 texts, 200 draws): a setting per line by half only in 14 and 17 of 20. The strength is taken by null n: it moves only words that have on the page another word of the same body with the same body after it (in the manuscript 30 % of the words of the pairs). Above null c alone a setting per line by half has p 0.005 in 20 of 20, a batch per paragraph p 0.14 to 0.99, a choice p 0.20 to 0.92. The verdict is therefore read above null c; null n stands on the side in every table.
3. **The second** (216bcfad…) passed the check, but its size gate compared the unit with the median of pairs of PLANTED texts (around 6,000, a planted setting makes more bodies free), not with the pairs of the shape on which they stood (5,786); it would have rejected the unit on which the check ran. The manuscript was not measured under it.
4. **The third** (262642e6…): only the gate was changed. Planted texts have the same seed and their rows came out to the last digit the same as under the second.

## Manuscript (`manuscript_run.txt`; measured once)

**B hands 2 and 3 (main variant): UNDECIDED (NOTHING HOLDS).**

| value | manuscript | null c (p) | null n (p) | null a (p) | null s (p) |
|---|---|---|---|---|---|
| **`both`, different bodies** (52 of 5,786) | **0.00899** | **0.00906 (0.555)** | 0.00896 (0.534) | 0.00912 (0.548) | 0.00882 (0.452) |
| neighbours in a line, different bodies | 0.01560 | 0.00970 (0.072) | 0.01419 (0.376) | 0.00960 (0.086) | 0.01290 (0.225) |
| `both` of pairs with `o` in at least one | 0.1012 | 0.0951 (0.275) | 0.1003 (0.419) | 0.0959 (0.323) | 0.0958 (0.270) |
| fall with distance | −0.00038 | +0.00039 (0.722) | −0.00010 (0.681) | +0.00051 (0.751) | +0.00037 (0.778) |
| `both`, the same body (6 of 1,441) | 0.00416 | 0.00487 (0.738) | 0.00339 (0.271) | 0.00536 (0.799) | 0.00243 (0.097) |

- Drops of `both` of different bodies at the boundary of a line and paragraph above null b: +0.44 sd (p 0.561).
- Null sn (both neighbours) moves only 5 % of the words and says nothing (p 1.000).
- Without the outermost words of a line (4,157 pairs): 0.00914 against c 0.00967 (p 0.675). Without first lines of paragraphs (4,190): 0.00573 against 0.00638 (p 0.771).

**B all hands (on the side; with hand 5, so with f66r and f57r): UNDECIDED.** `both` of different bodies 0.01821 (115 of 6,316) against null c 0.01511 (p 0.025), null a 0.01515 (p 0.020), null n 0.01802 (p 0.416). The same body 0.02431 (38 of 1,563) against n 0.02121 (p 0.070), and a 0.01791 (p 0.027). Nine pages outside hands 2 and 3 add 63 pairs to 52.

### After looking (`beside_post_hoc_run.txt`; without a verdict, units under the size of the check)

| unit | pairs of different bodies, with `o` in both | `both` / null c (p) | the same body: pairs, with `o` in both, `both` / null c (p) |
|---|---|---|---|
| B outside hands 2 and 3 (9 pages, 1,369 words) | 297, 50 | 0.168 / 0.112 (0.004) | 116, 32, 0.276 / 0.183 (0.008) |
| hand 5 (7 pages) | 242, 47 | 0.194 / 0.129 (0.003) | 101, 32, 0.317 / 0.209 (0.008) |
| hand 5 without f57r and f66r | 127, 10 | 0.079 / 0.059 (0.131) | 54, 4, 0.074 / 0.088 (0.743) |
| **f57r** (87 words) | 32, 20 | **0.625 / 0.334 (0.010)** | 13, 11, 0.846 / 0.371 (0.010) |
| **f66r** (289 words) | 35, 3 | **0.086 / 0.100 (0.678)** | 33, 17, 0.515 / 0.343 (0.101) |
| f104r | 26, 2 | 0.077 / 0.169 (0.958) | 6, 0 |
| f113r | 52, 6 | 0.115 / 0.136 (0.775) | 5, 0 |
| f105r | 81, 10 | 0.123 / 0.077 (0.087) | 15, 2, 0.133 / 0.088 (0.364) |
| f86v3 | 40, 2 | 0.050 / 0.085 (0.941) | 7, 0 |

Null n says nothing here (on f57r it does not move a single word). Pairs of different bodies with `o` in both words by pages of the whole of B: f57r 37, f105r 14, f66r 12, f104r 6, f113r 6, f115r 4, f41v 4, f66v 4, the others 1 to 3 each (hand 5 59, hand 3 39, hand 2 13).

## Example on words (`show_run.txt`)

`word[body|o]` = a word with the pattern and with `o`, `word[body|-]` = with the pattern without `o`; `P` = first line of a paragraph. In the output f66r from .50 to the end is from his reading from paper, the five pages of B with the most `-eody` by lines (f104r, f113r, f105r, f86v3, f57r; from `box.sources`), windows and items of the wheel. Here the lines that matter.

**f66r.50 to .57** (his reading from paper):

```
P f66r.50  pdaiin oteedy[t y|-] opchedy[p ch y|-] chap chefchy shddy ypches cholpchd okedals                  -eody:-edy 0:2
  f66r.51  sair shekey qokeedar okal okedy[k y|-] qokeedy[k y|-] qokal okedy[k y|-] qokshd                    0:3
  f66r.52  ykshedy[k sh y|-] chady cthdy qokees cheeo okchody chekeey chedy[ch y|-] chckhy                    0:2
  f66r.53  shdy qotedy[t y|-] chdy chedy[ch y|-] qotedal chcpheor ykady dar qotey kolar                       0:2
  f66r.54  qokeeody[k y|o] qokeody[k y|o] qokeody[k y|o] qokar sheky qokeeody[k y|o] okedy[k y|-] kodary      4:1
  f66r.55  ykeeody[k y|o] choekeey okeody[k y|o] chekeody[ch e k y|o] qokeey dyky chctho rotaiin              3:0
  f66r.56  dsheol okaiin sheodaiin                                                                            0:0
P f66r.57  tocpheey dol kaody qokeody[k y|o] qokshy qopaiin dair yko das okyd                                 1:0
```

On lines .54 and .55 `o` is carried six times by the body `k y` and once by `ch e k y` (`chekeody`); `ch y`, `t y`, `sh y`, which stand without `o` on lines .50 to .53, do not occur with the pattern at all on .54 and .55. Different bodies with `o` together f66r has only further down and sparsely: .65 to .68 (`kcheody`, `shckheody`, `psheody`, `okeody`, `cheody` among four `shedy` without `o`), .70 and .71 (`keody keody … sheody … qokeody` next to `shedy`, `kedy`, `chcthedy`).

**f57r** (hand 5, `box.sources`; the verso of the folio on whose recto the wheel f57v is):

```
P f57r.1   poeeockhey odain cheop sheody[sh y|o] shocfhey dy sheep sheody[sh y|o] eodam                       2:0
  f57r.2   daiir air chety cheo ckhy chockhy cheotey sh kchey s odaiin shey                                   0:0
  f57r.3   qokeeody[k y|o] cheooky qokeody[k y|o] sheey okeody[k y|o] cheody[ch y|o] cheeody[ch y|o] cheekeody[ch e k y|o]   6:0
  f57r.4   dchos cheocthy cheody[ch y|o] qoteeody[t y|o] octhody okeeody[k y|o] chteody[ch t y|o] cheody[ch y|o] s           5:0
  f57r.5   qokcho daiin cheeodam                                                                              0:0
P f57r.6   tcheodal okam chckhey okchdy doctho opchey dy kedaiin oforam                                       0:0
  f57r.7   daiis sheedy[sh y|-] qokeedy[k y|-] chetey oteeod shekey tedy[t y|-] okaldg                        0:3
  f57r.8   tair sheedy[sh y|-] ochedy[ch y|-] ckhhhdy[ckh y|-] okchy chedy[ch y|-] dal qokedam                0:4
  f57r.9   adair sheeo ckhy sar al daiidy dcheckhey daiin chedy[ch y|-] cthedy[cth y|-]                       0:2
  f57r.10  qoetchey kedy[k y|-] shedaiin s cheos ykeos qcthhy tcfhy                                           0:1
  f57r.11  dshedy[d sh y|-] ctechy cphedam                                                                    0:1
```

First paragraph: 13 words with the pattern, all 13 with `o`, six bodies (`sh y`, `k y`, `ch y`, `ch e k y`, `t y`, `ch t y`). Second paragraph: 11 words with the pattern, none with `o`, bodies `sh y`, `k y`, `t y`, `ch y`, `ckh y`, `cth y`, `d sh y`. The same bodies (`sh y`, `k y`, `ch y`, `t y`) are in both paragraphs.

**Places where words of at least three different bodies have `o` within 10 words of each other.** In the whole of B there are 7 that do not overlap (ten do not exist); windows with one body are 177, with two 44.

| from where to where, hand | words with `o`, bodies | words | line before / lines of the window / line after |
|---|---|---|---|
| f57r.3 to .4, 5 | 8 of the window, 5 | `okeody cheody cheeody cheekeody cheody qoteeody okeeody chteody` | the whole page above |
| f105r.13 to .14, 3 | 4, 4 | `qoteody keeody oekeody cheody` | `yaiir yteeo dy qoeeody qoeedy kchedy qotchdy otcheey chey teeor ykedy ry` / `dyteey qokdy chedy chedy dal qoked shedy >>qoteody<< cheedy ot` + `kesoar qoeeedy >>keeody<< dlls air shckhy >>oekeody<< >>cheody<< oeey >>qokeeody<< sheo lkeey` / `lksheey ol r aiin okeedy olkeeody lkaiin okeeol oteeol shod daiin aral` |
| f66r.66 to .67, 5 | 3, 3 | `shckheody psheody okeody` | `dorshedy okar shedy kcheody chxar daly fchdar cheor aly ry` / `shor >>shckheody<< dal shedy qokor al shes` + `>>psheody<< cfhol shofol >>okeody<< qokaldy ytarody shedy shedy dair` / `sair ol daiin daiin dal dol cheody dairaly dairal dolar shy dor` |
| f86v3.16 to .17, 2 | 3, 3 | `dcheody skeeody dsheody` | `tshdchey dalkshdy shocfhy saiin or airody chedaly` / `>>dcheody<< >>skeeody<< qokshey cheodain ykched sar aldy` + `>>dsheody<< qokchey dal or odaiin sar` / `pchedaiin dchedy qokchdy qopchol shol sheody solkam` |
| f104r.17 to .18, 3 | 3, 3 | `olkeeody chyteody dcheeokeody` | `ocheoithey qoctheody ykeeodey qoepchy opchey qoty sh tey yteedy shody` / `ykeeshedy >>olkeeody<< qotey qokar chedy qokedy oteechy >>chyteody<< okar ody` + `>>dcheeokeody<< qokain qolar or chockhar otalkshedy` / `toaiin chdar otar shd qotar olkchedy cheokeey kary opair otor airod lshd` |
| f113r.10, 3 | 3, 3 | `pcheody qokeody sheody` | `dchos aiin oteey qokaiin cho okaiin cheodaiin aky le chody chotaiin` / `>>pcheody<< >>qokeody<< cheoar chy kcheeor ety >>sheody<< sheodaiin qoteoar otam otchedy qoty` / `daiin cholchey okecheey chokeo l sheo qoaiin shoo keeeol keody chor chor kal laram` |
| f115r.21 to .22, no hand | 3, 3 | `cheody oeeody psheody` | `lcheod lkchedy chockhy chedy qokchedy qoky chor al alor cheey qol keo r shey` / `yches oaiin or al chy >>cheody<< rodaiin cheockhy >>oeeody<<` + `>>psheody<< chsho tchdy dar chedy okchdar chdor cheedy y?hy cheedy qepchey lkam` / `dchey keey qokeod chody qokcho s checthy qokeeey keeey lol chedy qokchedy ldy` |

Except for f57r, in every window words of the same or other bodies without `o` also stand among the words with `o` (`chedy chedy … shedy` on f105r.13, `chedy qokedy` on f104r.17, `shedy shedy` on f66r.67).

**Items of the wheel in `…eody` / `…ody`** (`box.sources.wheel.rings()` and `centre()`; attached to the new hypothesis, not to the verdict): ring 1, place 34 of 51, `karody`, arc 182.7 to 192.2° (centre 187.4°); ring 4, place 32 of 36, `oteeody`, arc 248.8 to 269.0° (centre 258.9°). On the whole wheel only `oteeody` ends in `…eody`.

## Where it breaks and a new hypothesis

- In B hands 2 and 3 (250 words with `o`) `o` does not go above the null across bodies at all (52 against 52.4) and in the body not either (6 against 4.9 to 7.0).
- On f66r the jump of I371 is a batch of the body `k y`: within the body 17 pairs of 33, across bodies 3 of 35.
- On f57r 13 words of six bodies with `o` stand in the first paragraph and 11 words without `o` in the second, with the same four bodies in both. That is the picture that the hypothesis "setting" predicted, and it is on a single page: on the verso of the folio with the wheel.
- Hand 5 has `o` in 27 % of words with the pattern, hand 3 in 10 %, hand 2 in 3 %; the wheel has a single item in `…eody` (`oteeody`, ring 4).

> ?? Builder's hypothesis (not measured, from one page after looking): the inserted `o` is not a setting that is routinely switched by stretches in B. It is a trace of one item of the wheel, `oteeody` (ring 4, 249 to 269°): a word gets `…eody` when its ending is copied from it, and `…edy` when it is copied from elsewhere. In the first paragraph of f57r it stood under the mark for the whole paragraph (13 of 13, six bodies), in the second not (0 of 11); on f66r.54 and .55 the scribe returned to it only with one body (`qok` + `eeody` / `eody`, I290); in hands 2 and 3 it is visited individually, which is why `o` goes there neither with the body nor across bodies. Test, unchanged by a paragraph further: (1) compose the first paragraph of f57r by one setting of the wheel as a front from an item of the outer ring + `eeody` / `eody` from `oteeody` (`box.wheel`, shape I290) and count how many of the 13 words one turn writes, against a wheel dealt as `matched`; (2) the same turn must not write the words of the second paragraph, those should want another item under the mark; (3) a prediction outside f57r: words with `o` should have before `eody` a run of `e` of length 1 or 2 depending on where the mark lies on `oteeody`, and the body of the word should be the front of an item that stands on ring 1 or 3 above the arc 249 to 269°. If (3) holds for the 250 words of hands 2 and 3 as it does for f57r, `o` is a reading of position, not a sign of the text.

> ?? Second (not measured): `o` before `dy` is a property of the hand and of the sheet, not of a stretch. The share of `o` goes 3 % (hand 2), 10 % (hand 3), 27 % (hand 5) and hand 5 is the one that wrote the folio with the wheel. Test: the share of `-eody` by sheets and quires against dealing pages among sheets; "setting per sheet" predicts a jump between sheets of the same hand, "habit of the hand" does not.

## Limits

- The registration's verdict is "undecided (nothing holds)". "There is no setting across bodies in hands 2 and 3" stands on the registered check (20 of 20 even by half); "only a batch of the body" the registration did not say.
- The verdict for different bodies is read above null c, not above null n, which the brief set as the main one. Null n is in every table; on the main variant both say the same (p 0.555 and 0.534).
- Null c holds the batches of the body, but not the seam; the seam is carried by the planted choice (0 of 20). It reads a batch per paragraph as a setting in 2 of 20, at the edge of what is allowed.
- All nulls deal within a page: a setting that holds a whole page is not visible.
- f66r, f57r and hand 5 are after looking, on 32 to 297 pairs; the check passed on 5,786. f57r is one page chosen of 83 by what it showed.
- A setting kept less than by half and shorter than a line was not tried.
- B hand 2 and B hand 3 alone were not measured (size gate). A was not measured: `dy` after `e` is almost not there (I406).
- All pages except his readings are ZL; f66r is in the units from `remotefox/cteni`, in the example from paper.

## How to run it

From `data/`, one process; each part within 10 minutes on one core, the whole about 45 minutes (the probes another 30):

```
cd data
export PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze:../workbench/b0/2026-12-04_konec:../workbench/b0/2026-12-04_vlozene_o
R=results/2026-12-04_inserted_o_across_bodies
W=../workbench/b0/2026-12-04_vlozene_o
timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest $W -q
~/voynich_venv/bin/python3 $W/inserted_held.py --part counts > $R/counts_run.txt
~/voynich_venv/bin/python3 $W/inserted_probe.py --unit "B hands 2 and 3" > $R/probe_B_hands_2_and_3_run.txt
~/voynich_venv/bin/python3 $W/inserted_held.py --part plants-1 > $R/plants_1_run.txt
~/voynich_venv/bin/python3 $W/inserted_held.py --part plants-2 > $R/plants_2_run.txt
~/voynich_venv/bin/python3 $W/inserted_held.py --part plants-3 > $R/plants_3_run.txt
~/voynich_venv/bin/python3 $W/inserted_held.py --part plants-4 > $R/plants_4_run.txt
~/voynich_venv/bin/python3 $W/inserted_held.py --part plants-5 > $R/plants_5_run.txt
~/voynich_venv/bin/python3 $W/inserted_held.py --part manuscript > $R/manuscript_run.txt
~/voynich_venv/bin/python3 $W/inserted_beside.py > $R/beside_post_hoc_run.txt
~/voynich_venv/bin/python3 $W/inserted_show.py --wheel > $R/show_run.txt
```

The parts `plants-*` save rows into `rows_plants-*.json`; the part `manuscript` loads them, verifies the registration, and when the check failed or the unit does not have enough pairs, it does not measure the manuscript. The probes of hands 2 and 3 are run the same way with `--unit "B hand 2"` and `--unit "B hand 3"`; one kind on 20 texts `--texts 20 --draws 200 --kind "setting paragraph:0.5"`.

**Files:** `counts_run.txt` (counts of `-eody` and `-edy` by units, hands, bodies and pages, pairs), `probe_B_hand_2_run.txt`, `probe_B_hand_3_run.txt`, `probe_B_hands_2_and_3_run.txt` (strength probe before registration, 6 texts of each), `probe_half_paragraph_run.txt` (the weakest kind on 20 texts, threshold), `probe_second_run.txt`, `probe_third_run.txt` (probes with null c after the first registration), `first_registration_plants_1_run.txt` (first registration, the check failed), `plants_1_run.txt` (registration; choice and three batches), `plants_2_run.txt` (three full settings), `plants_3_run.txt` (three settings by half), `plants_4_run.txt` (choice, batches and settings on every second page), `plants_5_run.txt` (settings by half on every second page, batches by half), `manuscript_run.txt` (size gate, manuscript, tables by distance, checks, gate of the verdict), `beside_post_hoc_run.txt` (after looking: pages outside hands 2 and 3, hand 5, individual pages), `show_run.txt` (f66r from paper, five pages, windows of three bodies, items of the wheel), `rows_*.json` (rows of the parts for the gate).
