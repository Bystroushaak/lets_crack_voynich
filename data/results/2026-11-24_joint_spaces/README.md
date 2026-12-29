# 2026-11-24 joint_spaces

```toml
name = "joint_spaces"
date = 2026-11-24
what = "Joint (a pair inside a word that no item of the wheel has; I344, I347, I348) against the space: are they the same pairs and the same transition, once written with a space and once without? And is a space placed after a completed item of the wheel, not after a stand-alone mark (`l`, `r`, `s`)?"
question = "Follows `../2026-11-24_spaces_rule/`: the places where the space rule fails (`l·ch`, `l·o`, `l·d`, `l·sh`, `y·k`) look like the most frequent joints of I344. Is a joint (the boundary of two pieces of the wheel inside a word) the same thing as a space, once written and once not? The second hypothesis (the reader agent): `l`, `r`, `s` are on the wheel the ends of items (`okal`, `qokar`, `soeos`) and also stand-alone marks; the space is after the end of an item, not after a mark."
measure = "pairs: by pairs of signs how many times inside a word, how many times across a space, whether it lies inside an item, errors of the pair rule (false / omitted space, learned on half of the pages); the table \"what follows a sign\" in a joint against in a seam (I90): distance (half the sum of differences of shares, weighted by the joints of the left sign). ends: a line fused into a stream is cut into the fewest pieces of the wheel (rule `windows.fewest` over the whole stream); space rules from the cutting (at each piece boundary; after a piece that completes an item of two or more signs; the same also after a mark) against the pair rule; after `l al r s ar` the bits of the space per place on held-out pages (summing 0.5) from the sign, the sign and the next sign, and with the kind of piece (end of a longer piece / piece of one sign / inside a piece)."
null = "Null 1: words of each line in a different order (changes the seams, not the joints), 20. Null 2: wheel with the signs of each item in a new order (changes which pairs an item has), 20 and 3. Null 3: wheel with items of two or more signs replaced by words of the text of the same number of signs, drawn by frequency (items end as words end: the heretic's reservation), 20 and 3. The wheel `matched` (`box.wheel.dealt_items`) is not a null here: it moves whole items to places of the same length, so the runs inside items (and thus the joints and the cutting) stay the same; verified (`joints_matched_run.txt`: 305 runs, the same sha)."
control = "Planted text written as a stream of pieces (pieces of the cut manuscript and their order as a chain of pairs) with a space after each completed item: the pair rule on it 0.915 / 0.914 (manuscript 0.845 / 0.867), Latin by its own letters 0.792 / 0.346 (the same code). The measure distinguishes \"a space after a completed item\" from \"a space is the boundary of a unit of the plaintext\"; the planted text is cleaner than the manuscript and has the shape of the failure only in part."
script = "`workbench/b0/2026-11-24_zdi/joint_spaces.py pairs | ends | show | plant | matched [--dealt]` (a probe, not a component; takes `spaces_rule.py` alongside)"
commit = "see git log"
verdict = "the link is partly an unwritten space: it holds for links after `l` (table as seam, distance 0.25), in general weak (0.548 against 0.571 for seams with shuffled words); the space after a finished item no: the drawn wheel gives nothing extra against a wheel assembled from words of the book"
result = "Pairs of joints stand elsewhere across a space in 0.607 (pairs inside an item 0.053); false spaces of the pair rule are 70 % on joints (measure 0.223 against 0.014). Table after a sign in a joint against a seam 0.548; null 1 0.571 (0.546 to 0.597, 1 of 20 that close), null 2 0.731 (0 of 20), null 3 0.623 (0 of 20); after `l` 0.25, after `y` 0.64 (`k` 0.54 in a joint, `q` 0.28 in a seam). Space after a completed item 0.739 / 0.879 without learning; wheels from words of the book 0.720 (0.630 to 0.813) / 0.859 (0.808 to 0.942), at least as high 5 and 8 of 20; wheels with shuffled signs 0.15 to 0.31 / 0.26 to 0.36; pair rule 0.845 / 0.867. After `l al r s ar` (16,926 places): the sign 0.905 bit, with the sign after it 0.798, with the kind of piece in addition 0.748; with the kind of piece from a false wheel 0.728 to 0.786."
facts = ["I374", "I375", "I376"]
files = ["joints_pairs_run.txt", "joints_ends_run.txt", "joints_show_run.txt", "joints_plant_run.txt", "joints_matched_run.txt", "l_cut_run.txt", "l_apart_run.txt", "l_plant_run.txt", "y_rests_run.txt", "y_lines_run.txt", "y_plant_run.txt"]
data_in_git = true
filled = "subagent of thread b0 (worktree `zdi_1124`), 24 Nov 2026; FAKTA is written by the wheel agent"
```

**Text.** Signs `joints.signs_of` (`ch`, `sh` one unit, family `a` by letters), a bench as a bare gallows; his four pages and ZL language A and B without them (34,500 words); a break by a drawing divides the line. Wheel: rings 1 to 4 (`box.wheel.windows.ring_items`), 66 pairs inside items, 305 runs.

**1. Joint against space** (`joints_pairs_run.txt`).

| space inside a word | spaces | share of their pairs elsewhere across a space | false space of the pair rule |
|---|---|---|---|
| pair inside an item | 104,967 | 0.053 | 1,435 (0.014) |
| joint | 14,742 | 0.607 | 3,283 (0.223) |

Omitted spaces of the rule: on a pair that is inside a word a pair of an item, 2,253 (`o|k`, `o|l`, `o|d`, `o|r`, `l|k`: a space after a stand-alone `o` or `l`), on a joint 1,654 (`y|k`), on a pair that the word does not write inside, 36.

What follows a sign in a joint and in a seam (last sign of a word, first of the next; I90):

| left sign | joints | seams | distance | after it in a joint | after it in a seam |
|---|---|---|---|---|---|
| `l` | 2,508 | 4,803 | 0.25 | `ch` 0.28 `o` 0.20 `d` 0.16 `a` 0.12 `sh` 0.12 | `ch` 0.22 `o` 0.19 `sh` 0.12 `d` 0.12 `q` 0.08 |
| `k` | 2,078 | 75 | 0.35 | `ch` 0.46 `o` 0.36 `sh` 0.10 | `ch` 0.29 `o` 0.21 `sh` 0.17 |
| `ch` | 2,052 | 21 | 0.66 | `d` 0.36 `a` 0.22 `k` 0.19 | `o` 0.29 `y` 0.19 `k` 0.19 |
| `sh` | 1,427 | 30 | 0.63 | `o` 0.65 `y` 0.18 | `o` 0.27 `k` 0.13 `d` 0.13 |
| `y` | 1,164 | 12,145 | 0.64 | `k` 0.54 `ch` 0.19 `sh` 0.08 `p` 0.07 | `q` 0.28 `o` 0.18 `ch` 0.13 `d` 0.09 |
| `r` | 463 | 4,713 | 0.56 | `y` 0.44 `ch` 0.25 | `o` 0.26 `ch` 0.21 `a` 0.18 |

Overall 0.548 (pairs inside items against a seam 0.671); null 1 0.571 (1 of 20 that close), null 2 0.731 (0 of 20), null 3 0.623 (0 of 20). The joints of the drawn wheel are closer to a seam than the joints of false wheels, but overall they are far from a seam; only the joint after `l` looks like a seam (and after `k`, which hardly ends a word). After `y` a joint is the opposite of a seam: inside a word a gallows (`ykeody`), across a space `q` and `o` (I347).

**2. Space after a completed item** (`joints_ends_run.txt`; precision / recall / whole words):

| rule | drawn wheel | null 3 (20 wheels from words), at least as high | null 2 (3 wheels) |
|---|---|---|---|
| at every piece boundary | 0.402 / 0.907 / 0.180 | 0.444 / 0.911; 20 and 10 of 20 | 0.24 to 0.30 / 0.71 to 0.80 |
| after a completed item | 0.739 / 0.879 / 0.617 | 0.720 (0.630 to 0.813) / 0.859 (0.808 to 0.942); 5 and 8 of 20 | 0.15 to 0.31 / 0.26 to 0.36 |
| after a completed item and after a mark | 0.634 / 0.881 / 0.526 | – | 0.15 to 0.31 / 0.26 to 0.36 |
| pair rule (learned, for comparison) | 0.845 / 0.867 / 0.683 | | |

Without learning, "a space after a completed item" gives almost as much as the learned pair rule, but a wheel composed of random words of the book gives just as much: the heretic's reservation holds, it is because the items are words, not because of the drawn geometry. Adding a space also after a mark worsens the precision (0.634).

After `l al r s ar` (16,926 places; share with a space after it):

| sign | piece of one sign | end of a longer piece | inside a piece |
|---|---|---|---|
| `l` | 0.285 (1,452) | 0.652 (4,029) | 0.256 (1,043) |
| `al` | 0.613 (160) | 0.701 (1,878) | 0.301 (272) |
| `r` | 0.555 (668) | 0.827 (2,371) | 0.510 (418) |
| `ar` | 0.842 (303) | 0.872 (1,563) | 0.727 (755) |
| `s` | 0.304 (583) | 0.777 (570) | 0.333 (861) |

The direction fits (after the end of a longer piece a space is more frequent than after a lone mark), but on held-out pages this carries little: the sign 0.905 bit, with the sign after it 0.798, with the kind of piece in addition 0.748; the kind of piece from a false wheel gives 0.728 to 0.786 (null 2) and 0.741 to 0.775 (null 3). The residual uncertainty after `l r s` does not fall by the kind of piece any more than it falls after an arbitrary cutting. I did not find the heretic's numbers (1,576 places, 0.995 and 0.700 bit) written down; here it is the whole text and other numbers, the direction the same.

**3. Sample f66r lines 5 to 7** (`joints_show_run.txt`; his reading; `|` piece boundary with a space, `.` without a space, `_` space inside a piece; `+` the pair rule adds a space, `-` omits it; bench `cth` as `t`):

```
f66r.54  qok.eeody|qok.eody|qok.eody|qokar|sheky|qok.eeody|oke.dy|k.odar.y
                                                             -      +
f66r.55  y.k.eeody|ch.oe.keey|ok.eody|ch.ek.eody|q.okeey|dy.ky|ch.t.o_r.ot.aiin
                                                                - +
f66r.56  dsh.eol|ok.aiin|sh.eo.daiin
```

Pieces and their items: `qok` (`qokar`), `eeody` / `eody` (end of `oteeody`), `oke` (`okey`), `dy` (end of `dshdy`), `odar` (end of `teodar`), `keey` (end of `okeey`), `eol` (end of `lkeeol`). Every space of lines 54 and 56 stands at a piece boundary; joints without a space are `qok.eeody` (start of `qokar` + end of `oteeody`, I290), `oke.dy`, `k.odar.y`. The only space inside a piece is `chcthor otaiin`: `or` is the item `tchor`, the scribe writes a space between `o` and `r`. The pair rule errs at `okedy kodary` (omits, `y|k`), `kodar y` (adds) and `chcthor otaiin`.

**4. Check** (`joints_plant_run.txt`): planted text from pieces with a space after a completed item gives by the pair rule 0.915 / 0.914 / 0.805 whole words (window 0.944 / 0.935), manuscript 0.845 / 0.867 / 0.683, Latin 0.792 / 0.346. The most errors of the planted text: false `r|o`, `r|a`, `y|t`, `y|d`, omitted `l|k`, `o|l`, `o|t`, `o|r`, `o|k`; the manuscript false `l|ch`, `r|a`, `l|o`, `l|d`, `r|o`, `y|t`, `l|sh`, omitted `y|k`, `l|k`, `s|a`. Common are `r|o`, `r|a`, `y|t`, `l|k`; the planted text does not have the manuscript's `l|ch`, `l|o`, `l|d`, `l|sh` (there it always puts a space, because `…l` completes an item) or `y|k`.

**Anomaly and a new hypothesis.** The model "a space after a completed item" explains the manuscript except for two places, and those are opposite: (a) after `l` that ends an item (`okal`, `ofol`, `dal`), the manuscript does not write a space in 35 to 40 %, and what follows it has the table of a seam (distance 0.25): `olchedy`, `dalchedy`, `qokalchedy` are two words written without a space, a joint after `l` is an unwritten space; (b) `y` before a gallows (`ykeody`) is conversely a joint that is not a seam (0.64; `k` instead of `q`/`o`): `y` at the front stands at the place of the prefix `o`/`qo`, it is the start of a word, not the end of the previous one. A hypothesis to measure: cut the manuscript at the joints after `l` and verify that both halves are words of the book as often as words themselves (and after `y` not); and planted text that omits the space after `…l` with the share of the manuscript must get the shape of the failure `l|ch`, `l|o`, `l|d`.

**5. A word with `l` in the middle: two words without a space?** (probe `l_joints.py`; a word of the book = a type written as a word at least twice, 2,153 of 6,861 types)

A cut at the first joint of a given kind (`l_cut_run.txt`; share of cuts where both halves are a word of the book):

| after | cuts | both halves a word | (a) the same word cut elsewhere | (c) two words of a page glued, cut the same way |
|---|---|---|---|---|
| `al` | 503 | 0.877 | 0.398 | 0.764 |
| `ol` | 1,104 | 0.899 | 0.355 | 0.801 |
| `l` (other) | 876 | 0.892 | 0.272 | 0.646 |
| `ar` | 164 | 0.738 | 0.402 | 0.758 |
| `r` | 295 | 0.807 | 0.235 | 0.741 |
| `s` | 282 | 0.571 | 0.090 | 0.643 |
| `y` | 1,155 | 0.840 | 0.224 | 0.745 |

After `l` a word at the joint falls apart into two words of the book in 0.88 to 0.90, more than the same word cut elsewhere (0.27 to 0.40) and more than two truly glued words of the same page (0.65 to 0.80). My prediction "after `y` not" failed: after `y` it is 0.84, so the falling apart into two words by itself does not tell `l` from `y` (the words of the manuscript are composable, a joint lies at a piece boundary in general). The most frequent: `lchedy` = `l` + `chedy` 116, `lchey` = `l` + `chey` 49, `olaiin` = `ol` + `aiin` 43, `lshedy` 40, `lor` 38, `lol` 37, `olchedy` = `ol` + `chedy` 36, `olor` 27, `oldy` 27, `olchey` 25, `ldy` 24, `olshedy` 22, `lo` 20, `lchdy` 18, `daldy` = `dal` + `dy` 17, `lshey` 16, `olol` 15, `olshey` 13, `laiin` 13, `lcheey` 13. After `al`, `ol`, `l` 958 types (2,214 words) fall apart this way: as separate types they would vanish, 6,861 → 5,903 types (−14 %); there would be 2,214 more words (+6 %). After `r` 144 types, after `ar` 64, after `s` 86, after `y` 374.

Glued against side by side (`l_apart_run.txt`; 957 pairs of words of the book whose glued form after `l` the book writes): glued 2,190, side by side with a space 771 (0.740 glued). By position in the line: first word 0.760, middle 0.701, last word 0.848. By hand: 1 0.644, 2 0.715, 3 0.820, 5 0.831; language A 0.691, B 0.755. Pairs: `l chedy` 116 : 11, `ol chedy` 36 : 22, `ol shedy` 22 : 24, `qol chedy` 11 : 15, `ol cheey` 11 : 11, `chol daiin` 3 : 33. Every space after a sign at a pair that the text writes both inside a word and across a space, share without a space by fifths of the line (by signs):

| after | 1st | 2nd | 3rd | 4th | 5th fifth |
|---|---|---|---|---|---|
| `l` | 0.446 | 0.380 | 0.386 | 0.416 | 0.632 |
| `r` | 0.185 | 0.134 | 0.177 | 0.188 | 0.424 |
| `y` | 0.310 | 0.077 | 0.088 | 0.083 | 0.128 |
| all | 0.806 | 0.742 | 0.744 | 0.745 | 0.792 |

Gluing after `l` and `r` increases towards the end of the line (0.38 to 0.42 in the middle, 0.63 in the last fifth; after `r` 0.13 to 0.19 → 0.42) and differs by hands: that is the scribe's place and habit, not the procedure. In the middle of a line, however, `l` omits the space even so in 38 to 42 %. After `y` the gluing is at the start of the line (0.31, `y` as a prefix of the first word) and low elsewhere.

Planted text (`l_plant_run.txt`): pieces with a space after a completed item, after an item ending in `l` the space omitted in the share of the manuscript (0.348 of 4,029 places after `l` that ends a longer piece): pair rule 0.859 / 0.906 / 0.751 (without the omission 0.925 / 0.900 / 0.791; manuscript 0.845 / 0.867 / 0.683) and the most frequent errors false `l|ch` 503, `l|o` 445, `l|d` 332, `l|sh` 266 as in the manuscript (709, 496, 408, 292). The shape of the failure after `l` is thereby explained; what remains is the omitted space `y|k` (manuscript 568, planted text none), that is `y` at the end of a word before a word beginning with `k`.

**Verdict 5.** A word with `l` in the middle is two words without a space: holds (falling apart into two words of the book 0.88 to 0.90, the table after `l` like a seam 0.25, the same pair written also with a space, gluing increases towards the end of the line and differs by hand, planted text with the omission gives the shape of the manuscript's failure). The falling apart into two words by itself does not tell `l` from `y`, what decides is the seam and the place in the line. For the number of words: 2,214 more words and 958 fewer types (14 %); the unit of transcription is a piece of the wheel and the space after `l` is the scribe's (optional), not a step of the procedure.

**6. `y` before a gallows: the final `y` of the previous word skipped across a space?** (probe `y_joints.py`; gallows `k t p f ch sh`, a bench as a bare gallows; omitted space `y|k` 568 places, `okedy kodary` at f66r line 5)

(1) Words on a gallows after a word in `-y` (`y_rests_run.txt`; 3,464) are mainly `ch`/`sh` words (`chedy` 0.040, `chol` 0.027, `shedy` 0.027, `chey` 0.022), the remainders of words in `y` + gallows without `y` (1,312) are gallows words (`keey` 0.040, `kaiin` 0.035, `taiin` 0.030, `kar` 0.024, `keedy` 0.022, `teedy` 0.021). The distance of the two distributions 0.607 (words on a gallows after another ending against the remainders 0.691, after `-y` against after another ending 0.383): a word in `k…` after `-y` is NOT the same as `ykeody` without `y`.

(2) The cut-off first sign (`y_rests_run.txt`): the remainder is a word of the book after `y` in 0.832, after `o` 0.834, `l` 0.897, `ch` 0.909, `d` 0.897; `y` is not special in that. The remainders after `y` are nearest to the remainders after `o` (distance 0.419; after `l` 0.593, `ch` 0.684, `d` 0.802, `t` 0.862): `ykeey`, `ykaiin`, `ytaiin`, `ykar` are `okeey`, `okaiin`, `otaiin`, `okar` with `y` instead of `o`. End of the previous word × start of the next:

| next word | words | previous ends in `y` / `n` / `r` / `l` | previous + `y` is a more frequent word |
|---|---|---|---|
| `y` + gallows | 757 | 0.357 / 0.229 / 0.185 / 0.106 | 0.034 |
| bare gallows | 10,699 | 0.324 / 0.203 / 0.168 / 0.209 | 0.017 |
| other | 18,267 | 0.460 / 0.145 / 0.152 / 0.136 | 0.019 |

Before a word in `y` + gallows the previous word does not lose `y` (it ends in `y` in 0.357, more than before a bare gallows) and a "missing `y`" is rare there (0.034).

(3) Lines (`y_lines_run.txt`; 4,035 lines): the first word of a line begins with `y` in 0.145 (in `y` + gallows 0.116), a word inside a line in 0.036, so four times more often at the start. The last word of a line ends in `-y` in 0.391, a word inside 0.423. Before a line that begins with `y` the previous line ends in `-y` in 0.361, before the others in 0.392: a difference of 0.03, no overflow of `y` over the end of a line.

(4) Check (`y_plant_run.txt`): planted text from pieces (a space after a completed item, after `…l` omitted in 0.348) in which the final `y` skips to the next word on a gallows with the share of the manuscript (0.179 = words in `y` + gallows among all encounters `-y` · gallows). Table (2) then turns around: the previous word before `y` + gallows ends in `d` in 0.393 and `e` in 0.173, in `y` only 0.072, and "previous + `y` is a more frequent word" 0.538 (without the skip 0.032; manuscript 0.034). The measure recognises the skip; the manuscript does not have it. The omitted space `y|k` is not given by the planted text even with the skip (0; `y|t` 419, manuscript `y|k` 568, `y|t` 244), so the shape of the failure `y|k` is not explained by it.

**Verdict 6.** `y` before a gallows is not the final `y` of the previous word skipped across a space or across the end of a line: no (the check passed: a skip would turn the table of endings to 0.538 of "missing `y`", the manuscript has 0.034 like the other words). `y` at the front is the start of a word at the place of `o` (remainders after `y` nearest to the remainders after `o`, 0.419; I347); the omitted space `y|k` is thus the boundary of two words `-y` · `k…`, which the pair rule confuses with the frequent `yk` at the start of a word, not an unwritten joint. A new hypothesis: `y` and `o` (and `qo`) at the start of a word are one position with a choice that is determined by something outside the word (place in the line: `y` at the start of a line four times more often).

**Limits.** One cutting (the fewest pieces, then the longest, `windows.fewest` over the whole stream) of all the possible ones; "completed item" = a piece that is the end of some item of two or more signs anywhere on the wheel, not necessarily the one from which the scribe took it. Family `a` by letters, `al` / `ar` distinguished by `a` before `l` / `r`. The distance of the tables is a description; null 1 separates from reality by only 0.023. The planted text takes the pieces and their order from the manuscript (a chain of pairs), so it inherits its shape; it is a check of the measure, not a model of the scribe. Without the canon: signs `joints.signs_of`, not the units of `box.sources`, so as to be able to measure against I344 and `windows`.

**Files.** `joints_pairs_run.txt` (1), `joints_ends_run.txt` (2), `joints_show_run.txt` (3), `joints_plant_run.txt` (4), `joints_matched_run.txt` (wheel `matched`), `l_cut_run.txt`, `l_apart_run.txt`, `l_plant_run.txt` (5), `y_rests_run.txt`, `y_lines_run.txt`, `y_plant_run.txt` (6); probes `workbench/b0/2026-11-24_zdi/joint_spaces.py`, `l_joints.py` and `y_joints.py`, run from `data/`.
