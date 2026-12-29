# 2026-11-07 positions

```toml
name = "positions"
date = 2026-11-07
what = "Step 2 of peeling the last step (item 10 of the thread of the wheel, a plan of six steps; RemoteFox 7 Nov: \"we match the ciphertext to the places of the wheel and look for a pattern in it\", \"it won't go once by 32° and the next time by 84°. it will go by quarters and halves, or by the signs above and below it\"). A section (f58r by paragraphs, f66r by lines and by paragraphs) read at once by VM2, the output a sequence of positions. First a free reading with the position as a choice per letter; the check failed. Then a rule given to the reader as a program: a shift O (a letter x at the place (x + O) mod 68 of the row) holds for k words and then steps. Families separately: R1 one block (a ring and a cut, between them the block I290: one thread, r1 up to the thread + r4 from the thread), R2 blocks per piece by a rule (`word`, `section`, the pair I290 `first_rest`), R3 a piece between the threads. VM2 extended by a reader of books with more rings and by rules of the shift, the center of the wheel as an output."
question = "Does the scribe take the places of the wheel by a rule that holds across a paragraph, with steps in human units (the same sign, a neighbouring sign, a quadrant, a half) and that a dealt wheel and shuffled words do not give? Or as it happened to suit?"
measure = "Free reading: statistics of positions (a) the shared position of neighbouring words, (b) the entropy of steps in human units, (c) the stability of a point, a quadrant and a block, (d) coverage, readings per word, ties (by draw). Rules: 46 rules (k = 1–8 or line × step +1, −1, +17, −17, +34, and static), coverage without filler with the best start per section (`Coverage.written` over the tables of the shift; the VM reads the same, test), the best (configuration, rule) of a family; then the VM under a rule: readings per word and ties against the free reading of the same configuration; greedily a second rule over the remainder; the uncovered words by classes and decompositions of the envelope."
null = "a dealt wheel (`angle_rings.dealt`: the items of rings 1, 3, 4 dealt among the arcs; the center and the row stand) with the same family of rules and the same choice of settings, 20 draws, 50 for the best rule of a family (f66r by paragraphs at R3 20); words shuffled inside the section (the rule depends on the order), 20 draws, greedily 50. A rule holds only above both nulls and above the static rule of the same configuration."
control = "free reading: plants of the shape of f58r (Latin, 4 % of words with a local error, without filler) `held` (the quadrant, the point and the block hold for 4 words, then the quadrant on) and `random` are read the same, failed (a tie decides 52–81 % of the positions, 249–266 of 273 settings write the whole paragraph of the plant). Rules: the plant `held` = the rule k = 4, +17; the true rule first in its configuration and above both nulls in R1, R2, R3; the plant `random` above the shuffled words in no family; the VM under a rule reads exactly as many words as the search counts (test, 4 configurations × 3 rules)"
script = "scripts/bruteforcers/short_programs/positions.py (`control`, `demo`, `rules-control`, `rules`, `rules-greedy`, `rules-uncovered`, `rules-read`, `rules-demo`, `i290`); readers of VM2 reading.py (`blocks_reader`, `offset_reader`, `Coverage.written`), spans.py (`ring_copies_reader`, `offset_span_reader`); the center of the wheel box/wheel/angle_rings.py (`centre`), steps.py (`Wheel(centre=True)`, `thread0`, `ray0`)"
commit = "279e820a"
verdict = "no"
result = "A stepping rule of the shift (±1, ±17, +34 after k words or after a line) does not beat on f58r or f66r the static rule above both nulls in any of the three families; the best is everywhere the static one (one shift and point per section), coverage 0.12–0.41, and even that is above the dealt wheel only for the piece between the threads on f58r (0.169 against max 0.161, p 0.02). Under a rule the reader reads unambiguously (the pair I290 on f66r: median 1 reading per word, 51 % a single one, against 288 and 0 % freely), but it writes only 0.1–0.4 of the words; the uncovered are the same class as in 10a (`qo-`, `ch-`/`sh-`, benches, long words)."
facts = ["I292"]
files = ["control_run.txt", "demo_run.txt", "rules_control_R1R2_run.txt", "rules_control_R3_run.txt", "rules_f58r_paragraph_R1.txt", "rules_f58r_paragraph_R2.txt", "rules_f58r_paragraph_R3.txt", "rules_f66r_line_R1.txt", "rules_f66r_line_R2.txt", "rules_f66r_line_R3.txt", "rules_f66r_paragraph_R1.txt", "rules_f66r_paragraph_R2.txt", "rules_f66r_paragraph_R3.txt", "greedy_f58r_paragraph_R1.txt", "greedy_f58r_paragraph_R2.txt", "greedy_f58r_paragraph_R3.txt", "greedy_f66r_line_R1.txt", "greedy_f66r_line_R2.txt", "greedy_f66r_line_R3.txt", "greedy_f66r_paragraph_R1.txt", "greedy_f66r_paragraph_R2.txt", "greedy_f66r_paragraph_R3.txt", "uncovered_f58r_paragraph_R1.txt", "uncovered_f58r_paragraph_R2.txt", "uncovered_f66r_line_R1.txt", "uncovered_f66r_line_R2.txt", "uncovered_f66r_paragraph_R1.txt", "uncovered_f66r_paragraph_R2.txt", "read_f58r_paragraph_R2.txt", "read_f66r_line_R2.txt", "read_f66r_paragraph_R2.txt", "read_f66r_line_pair.txt", "read_f58r_paragraph_pair.txt", "rules_demo_pair.txt", "rules_demo_R2.txt", "i290_run.txt", "positions_rules.jsonl"]
data_in_git = true
```

**Operation.** The scribe lays the thread of the letter x at the place (x + O) mod 68 of the row: O = 17q is a copy q (the same sign in another quadrant), O + 1 is a neighbouring sign. The point of the thread in the sign (start, middle, end) holds for the section. O holds for k words (or lines) and then moves by a step. The static rule does not change O. The piece of a letter is taken by a block (a ring and a cut) according to the family:
- R1 one block: a thread on r1, r3, r4 or an arc of the center with the output the whole item, up to the thread or from the thread; the ray of the center whole; block I290 = r1 up to the thread + r4 from the thread as one piece.
- R2 a block per piece by a rule: 13 blocks R1 one per word or per paragraph; the pair I290 `first_rest` (the first piece of the word r1 before the thread, the rest r4 from the thread).
- R3 a piece between the thread of the letter and the thread of the next, one ring or a ring per word or paragraph.

In VM2 the setting and the point are holes, the step is a hole, the moment of the step is the input WORD0, the shift is the state.

**Check of the free reading (failed).** The choice of the quadrant and the point per letter (`any` × 3 points, 12 copies). Plant f58r `held` / `random`, (a) the shared position read against the null of the dealt wheel (5 draws):

| family | truth held / random | read held / random | dealt wheel held / random | ties |
|---|---|---|---|---|
| R1 r4 whole item | 0.205 / 0.054 | 0.24 / 0.164 | 0.277 / 0.164 | 0.81 / 0.77 |
| R3 r1/3/4 by words, step mode between words | 0.703 / 0.07 | 0.148 / 0.085 | 0.078 / 0.07 (p 0.167) | 0.63 / 0.60 |
| NEG r4 `sign` | 0.459 / 0.184 | 0.581 / 0.527 | 0.616 / 0.595 | 0.76 / 0.80 |

The dealt wheel reads the plant R1 and NEG as well as the real one (coverage 0.995 / 0.995 and 1.0 / 1.0). The positions of the free reading therefore say nothing about the scribe and the manuscript was not measured by them.

**Check of the rules (passed).** Plant f58r, the coverage of the true rule (k = 4, +17), max of the dealt wheel / max of the shuffled words (20 draws, p 0.048):

| family, configuration of the plant | held | rank in the configuration / family | null | random: the best rule |
|---|---|---|---|---|
| R1 block I290 | 0.322 (static 0.217) | 1 / 1 | 0.268 / 0.225 | static 0.201, p 0.24 / 1.0 |
| R2 pair I290 | 0.44 (static 0.271) | 1 / 2 (first 13 blocks by words, the same step, 0.464) | 0.397 / 0.349 | k = 2, +34 0.252, p 0.33 / 0.14 |
| R3 by words | 0.877 (static 0.544) | 1 / 2 (first r4, the same step, 0.89) | 0.536 / 0.566 | k = 1, −17 0.496, p 0.048 / 1.0 |

The plant `random` R3 is above the dealt wheel, because it is written by the real wheel. The dealt wheel thus measures the agreement of the text with the wheel and the rule measures the shuffled words.

**Manuscript, the best rule of a family.** The dealt wheel and the shuffled words after 50 draws, f66r by paragraphs at R3 after 20:

| text | family | best | coverage | static | dealt wheel p (max) | shuffled p |
|---|---|---|---|---|---|---|
| f58r | R1 | static | 0.271 | 0.271 | 0.18 (0.327) | 1.0 |
| f58r | R2 | static | 0.346 | 0.346 | 0.24 (0.416) | 1.0 |
| f58r | R3 | static | 0.169 | 0.169 | 0.02 (0.161) | 1.0 |
| f66r by line | R1 | static | 0.247 | 0.247 | 0.59 (0.331) | 1.0 |
| f66r by line | R2 | k = 6, +34 | 0.411 | 0.404 | 0.33 (0.463) | 0.69 |
| f66r by line | R3 | k = 1, −17 | 0.150 | 0.139 | 0.078 (0.153) | 0.63 |
| f66r by paragraphs | R1 | static | 0.181 | 0.181 | 0.69 (0.279) | 1.0 |
| f66r by paragraphs | R2 | static | 0.282 | 0.282 | 0.59 (0.408) | 1.0 |
| f66r by paragraphs | R3 | k = 5, −17 | 0.118 | 0.101 | 0.095 (0.118) | 0.71 |

A step over the static rule adds at most 0.017. Shuffled words do not change the static rule, hence p 1.0 for it. The second rule over the remainder (greedily) is everywhere the static one: f58r R2 together 0.45, f66r by line R2 0.547, all within the band of the nulls. In the pair I290 the best on f66r by line is a step by a neighbouring sign after each word (k = 1, +1): 0.286 against the static 0.275.

**Under a rule against the free reading** (coverage, median readings per word, share of words with a single reading, ties):

| text, configuration, rule | under a rule | freely |
|---|---|---|
| f66r by line, pair I290, k = 1, +1 | 0.286, 1, 0.512, 0 | 0.638, 288, 0, 0.514 |
| f58r, pair I290, static | 0.172, 3, 0.141, 0 | 0.582, 212, 0, 0.581 |
| f58r, R2 13 blocks by words, static | 0.338, 15, 0.079, 0.585 | 0.885, 1001, 0.003, 0.55 |
| f66r by line, R2 13 blocks by words, k = 6, +34 | 0.411, 9, 0.076, 0.383 | 0.882, 1001, 0, 0.469 |

**What the rules do not cover.** f58r, R2 static, the share of words written in a class:

| class | words | written |
|---|---|---|
| all | 373 | 0.338 |
| `qo-` | 28 | 0 |
| `ch-` / `sh-` | 104 | 0.106 |
| benches | 11 | 0 |
| ≤ 3 glyphs | 97 | 0.608 |
| ≥ 7 glyphs | 54 | 0.019 |
| start of a line | 41 | 0.39 |

The envelope decomposes the uncovered words into 2.6–2.7 pieces, the covered into 1.6. The pieces of the uncovered are more often cuts (a whole item 0.34–0.41 against 0.46–0.57). `qo-` starts 12–25 % of them and `ch-`/`sh-` 33–44 %. Examples (the cheapest decomposition):
- `cholfy` = `cho` (r3 t·cho·r) + `l` + `f` + `y`;
- `shofchy` = `sh` + `ofch` (r3 ofch·ey) + `y`;
- `chofchol` = `ch` (r1 soef·ch·ees, pch·ch·y) + `ofch` + `ol`;
- `otoralchy` = `oto` (r4 oto·dal) + `r` + `al` + `chy` (r1 pch·chy).

The second rule takes on f58r rather the words `ch-`/`sh-` (0.15 against 0.10 overall). Neither the start nor the end of a line, the end of the previous word nor the sign of the f66r column tell the first from the second or from the uncovered clearly. The labels of f66r (54, `kind L`, each separately, without order) are written by the static rule from 0.87. f58r has no labels. The numbers above are purely continuous text.

**f66r l. 4** (`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`):
- The pair I290 under the rule k = 1, +1, the wheel as drawn: `qokeody` = r1 `qok` (the thread on `d`, place 53, the start of the sign) + r4 `eody` (the thread on `169v`, place 60). The second `qokeody` goes from the same two threads, the shift is by 1 further and the same threads carry other letters (k → x, 171 → 170). `qokar` = r1 the whole `qokar` (the thread on `r`, place 54), `sheky` = r1 `she` (`e`, place 66) + r4 `ky` (`x`, place 56). `qokeeody`, `okedy`, `kodary` the rule does not write.
- Freely under the setting I290 (cut 12|34, disc −33.75°): `qokeeody` = r1 `qok` (`d` 53, start) + r4 `eeody` (`l` 52, middle), `qokeody` the same with the thread at the end of `l`. The difference of one `e` is the point of the thread in the same sign.
- `sign` (r4 the sign under the thread) does not write the words `qo-` and reads `okedy` by glyph from the marks of r4.

The statistics (a), (b) of the free reading under the setting I290 (pair I290, block I290, `sign`; 20 draws of the dealt wheel, 10 shufflings) lie in the band of the nulls: of 24 tests one p 0.048 (step mode between words, f66r by line), which does not come out with the shuffled words. The pair writes freely 0.58–0.64 of the words, `sign` 0.60–0.62, block I290 0.05–0.06.

**Limits:**
- The free reading failed the check and its statistics (a) to (c) were not measured on the manuscript.
- `first_rest` is only the pair I290. Over 13 blocks the table of the block SEGMENT in VM2 would have billions of entries.
- The coverage of the rules 0.1–0.4 is a piece of the outer layer, not a rule of the scribe. A rule of the scribe must without filler write ≥ 0.95 and the condition holds for all rules of the outer layer together.
- The point holds for the section. The step is only in the shift, one of five values after k words or after a line. The setting is chosen from the 3 best by coverage with free choices (for the piece between the threads from 1).
- The static rule does not tell the shuffled words apart.
- The null of the dealt wheel leaves the center and the row in place.
- The decompositions of the uncovered words are only for R1 and R2.
- Reading with `ch` and `sh` as signs of the wheel (T139), his reading.

**Files:**
- `control_run.txt`: check of the free reading;
- `demo_run.txt`: free reading, l. 4 and f58r in four families;
- `rules_control_*_run.txt`: check of the rules;
- `rules_<text>_<family>.txt`: a search of the 46 rules with nulls, 20 draws;
- `greedy_<text>_<family>.txt`: the first and the second rule, nulls of 50 draws, switching;
- `uncovered_<text>_<family>.txt`: classes and decompositions of the uncovered words, labels;
- `read_*.txt`: under a rule against the free reading;
- `rules_demo_pair.txt`, `rules_demo_R2.txt`: a demonstration under a rule;
- `i290_run.txt`: the setting I290;
- `positions_rules.jsonl`: the sequence of positions under a rule, a line per letter (place of the row, quadrant, point, ring, output, piece, setting, tie).
