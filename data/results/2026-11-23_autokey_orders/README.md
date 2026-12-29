# 2026-11-23 autokey_orders

```toml
name = "autokey_orders"
date = 2026-11-23
what = "Autokey onto the plaintext place before with a GIVEN alphabet order on the row, under every human order from a list (family for the pool; the first batch, eight pages and his four pages, finished on 24 Nov)"
question = "The autokey \"I set the disc to the last letter of the previous word\" with the alphabet on the row in an unknown order is not found from a random start; with a given order it is. Is the manuscript read when the order is taken from a bounded list of orders that a person with a candle remembers?"
measure = "Model: a letter lies at a place of the row 0..16 according to the order; place of the letter = row(symbol) + k × place of the preceding letter (mod 17), restarted from each line (the first symbol of a line on the row = the place). The table symbol → row is learned by EM (exact forward and backward sums) from random starts, the language is a bigram of the order language over its classes. Found = best start at least 0.15 bit per symbol above the better of the two starts of the same search on line words in a different order; besides that the margin from the median of the starts and the number of starts at the best level. Found ones go through the battery (box.battery, decrypt.measure with the null words) and the read text is stored."
null = "Words of each line in a different order (the autokey chain broken at every word), by the same code, two starts."
control = "Planted text in the shape of the manuscript (line and word lengths), without filler and without scribe errors: (i) eight orders from the list (not the alphabet in sequence) found and read; (ii) Latin in a random order outside the list found by no member; (iii) shuffled words of the planted texts not found. See below. tests/analysis/test_autokey_reader.py, test_autokey_orders.py"
script = "scripts/analysis/slovo/autokey_orders.py nad scripts/analysis/slovo/autokey_reader.py"
commit = "see git log"
verdict = "no on eight pages, weak no on its four: of 12,224 members none above the threshold (at most +0.090, threshold 0.15, planted from +0.48) and none has two levels of starts; ZL A and B not assigned"
result = "191 orders, 24,448 members, 2,775 parts, ~1,094 core-hours; check: 8 of 8 planted orders from the list found (+0.48 to +0.89 above the null, 0.97 to 1.00 letters back), orders outside the list 0 of 28 members (up to +0.04), shuffled words 0 of 8 (up to +0.006); manuscript in the pool: 12,224 members, found 0, at most +0.090; planted texts of the parts found in 743 of 788 (eight pages 274 of 278, four pages 469 of 510)"
facts = ["I366"]
files = ["autokey_orders_run.txt", "orders_run.txt", "rates_*_run.txt", "check_*_run.txt", "sample_*_run.txt", "probe_run.txt", "probe.json", "probe_zl_a_run.txt", "probe_zl_a.json"]
data_in_git = true
filled = "wheel agent, 23 and 24 Nov 2026"
```

**Question.** RemoteFox on 10 Nov 2026: "what if you simply set something (I will call it a beak …) to the letter you want to encrypt" and "I set the disc to the last letter of the previous word, or something like that"; on 19 Nov: "then brute force over autokeys on X different variants"; on 23 Nov ~10:00 to the wheel agent: "then do the rest". Probes of the wheel agent from 23 Nov (`workbench/b0/2026-11-23_autokey/`): from a random start none of the six searches finds the alphabet order (0 of ~50 starts); with a given order EM finds the table. So here the order is not searched for but taken from a list, and each one is read.

**List of orders** (axes of the wheel agent, not his; the full listing with the origin of each is in `orders_run.txt`): 191 orders after merging those that map onto each other by a turn, mirror or row step (the table with k absorbs them, except for the first symbol of a line).

| axis | what | orders |
|---|---|---|
| a | Latin in sequence under a different merging of 23 letters into 17 classes (i/j, u/v, c/k/q, x, y, z merged or omitted, h omitted, p to k or to b); `a000` = latin17 = the `state_sweep` alphabet (I358), the control link | 22 |
| b | 26 more languages of the battery, alphabet a to z (the corpora are without diacritics): classes latin17, and its own 17 most frequent letters, the others to a neighbour or omitted | 52 |
| c | 27 languages, classes latin17: vowels first (consonants first is the same, turned), and by frequency in the language | 54 |
| d | five special places of the row (`v`, 169v, 170, 171, 172 = places 4, 9, 12, 13, 16 in `box.sources.wheel.row()`): empty and Latin in pairs on 12 written places; or the last five (o r s t u), or the first five (a b c d e) classes of latin17 on the special places; laid by a walk round the row from any place in both directions | 46 |
| e | vowels on the special places, 12 consonants of latin17 on the written ones (latin17 has exactly 5 vowels and 12 consonants) | 17 |

Members: order × k (1 to 16) × cut (`core`, `front`) × text (`eight` the eight pages of `state_sweep`, `four` his four pages `sources.read_pages()`, `zl_a` and `zl_b` the pages to which ZL gives language A or B; everywhere his reading, where he read the page) = 24,448 members.

**Starts.** How many starts for at least one to reach the level of the truth with certainty 0.95, from the share of successful starts on planted Latin (`rates_*_run.txt`, the smaller of the cuts core and front): four pages 7 of 96 (40 starts), eight pages 13 of 48 (10), ZL A and B 20 of 22 (2; a larger text, more starts arrive). Cut `across` (68 symbols): 0 of 24 starts on eight pages (truth −5.28, starts −5.70), so it is not read.

**Check with planted text** (eight pages, `core`, 3,815 symbols; manuscript shape, without filler, without scribe errors; the prediction written in the listing before the numbers; member code `judged`, one thread):

(i) `check_i_*_run.txt`: eight orders from the list, each with a different k, all found.

| order | what | k | above the null | starts at the level | letters back | battery |
|---|---|---|---|---|---|---|
| a006 | latin17, `j` own, `h` omitted | 3 | +0.500 | 6/10 | 0.979 | E 0.65, C z +149; reads "in o c libro con te n t a cui liber dicitur secretum secretorum aristotilis siue liber de regimine princip…" |
| b001 | Italian, own 17 letters | 5 | +0.696 | 6/10 | 0.993 | the Latin solver does not read it (E 0.46), test A Occitan; in classes it reads "de esse rema ngaten epre de ignoransia per pigrisia de scrivere ancene voglio fare" |
| c000 | latin17, vowels first | 7 | +0.495 | 7/10 | 0.974 | E 0.66 (z +50), reads Latin as above |
| c001 | latin17 by frequency | 11 | +0.494 | 6/10 | 0.969 | E 0.65, reads Latin |
| d000 | Latin in pairs, special places empty | 13 | +0.888 | 9/10 | 1.000 (classes) | E 0.42 (z +0.9): the solver does not untangle pairs |
| d001 | latin17, last five on the special places | 2 | +0.479 | 4/10 | 0.985 | E 0.66, reads Latin |
| d002 | latin17, first five on the special places | 9 | +0.487 | 5/10 | 0.977 | E 0.66 (z +44), reads Latin |
| e000 | vowels on the special places | 16 | +0.487 | 4/10 | 0.982 | E 0.66, reads Latin |

(ii) `check_ii_*_run.txt`: Latin (latin17) planted in a random order `7 15 5 4 11 10 2 14 12 13 1 3 0 6 9 8 16` (not on the list), k = 5; it is read by 13 Latin orders from the list at k = 5 and by `a000` at every other k (28 members): margin +0.020 to +0.039, none found, all 10 starts in one level.

(iii) `check_iii_run.txt`: the planted texts from (i) with the words of each line in a different order, read by their own order and k: margin −0.001 to +0.006, nothing found.

So the threshold 0.15 stands between noise (up to +0.04 for a foreign order, up to +0.06 for the manuscript, see below) and a find (+0.48 and more).

**Manuscript sample** (`sample_a000_eight_core_run.txt`, latin17 in sequence = the link to I358, eight pages, `core`, k 1 to 16): best start −3.99 to −4.02 bit per symbol, null −4.04 to −4.06, margin +0.036 to +0.061 (threshold 0.15), all 10 starts in one level for every k; nothing found, the battery did not run. The same at k = 5 on the other texts (`sample_a000_k5_texts_run.txt`): four pages +0.030 (35 of 40 starts in one level), ZL A +0.023, ZL B +0.050. In this model the manuscript stands about 0.9 bit per symbol higher than planted Latin (−4.0 against −4.9): it is more regular than an autokey over Latin would be, and the two levels that a planted text has are not on it.

**Manuscript in the pool** (`autokey_orders_run.txt`; the first batch, parts 0 to 787 = eight pages and his four pages, 12,224 members, ~330 core-hours, finished on 24 Nov 2026): found 0. No member stands 0.15 bit per symbol above its null and none has a margin of the best start from the others above 0.15 (the two levels that every found planted text has).

| axis | eight pages: median, maximum | four pages: median, maximum |
|---|---|---|
| a | +0.044, +0.070 | +0.036, +0.073 |
| b | +0.050, +0.076 | +0.038, +0.072 |
| c | +0.049, +0.088 | +0.037, +0.081 |
| d | +0.045, +0.090 | +0.037, +0.083 |
| e | +0.042, +0.065 | +0.033, +0.059 |

The maximum is `d021 k7 front eight` +0.090. The whole top of the list is the cut `front` (word start) and almost all of it axis d (Latin in pairs, 12 classes): it is the same trace of the seam as in the sample, a little higher on the smaller alphabet, not a reading (reading of the wheel agent; the battery did not run anywhere, because nobody crossed the threshold).

Planted text of the first member of each part: found in 743 of 788 parts. Eight pages 274 of 278 (not found `d028 k13 core`, `b037 k5 front`, `d017 k15 front`, `e015 k15 front`). Four pages 469 of 510; not found by axis: a 4 of 59, b 5 of 139, c 3 of 144, d 17 of 122, e 12 of 46. So on four pages the "ne" is weaker, noticeably for axes d and e: 40 starts miss the truth there in every seventh to fourth case, not in every twentieth as expected from the share of starts on latin17.

ZL A and B (parts 788 to 2774, ~760 core-hours) not enrolled: the eight pages have a check of 274 of 278 and nothing, the sample on ZL A and B at k = 5 gave +0.023 and +0.050, and a model with one table for the whole text has no reason to come out better on a larger text from more wheel configurations.

**Task path trial** (`run` with a checkpoint, one thread): part 0 (`probe_run.txt`, `probe.json`, two members, eight pages): the first member +0.061, not found; its planted text +0.493 above the null, 0.973 letters back, battery (part 0 is every 25th) E 0.66 (z +92), reads "in hoc libro contenta cui liber dicitur secretum secretorum aristotilis siue liber de regimine principum regum et dominorum"; the first member with everything 490 s, the second 59 s. Part 788 (`probe_zl_a_run.txt`, `probe_zl_a.json`, the first part of ZL A): member +0.020, its planted text +0.523, 0.988 back, battery does not run; 248 s both. The version of `probe.json` is just before the fix because of which the battery ran on every planted text (part 0 is not changed by it).

**Cost** (`orders_run.txt`, member times on one x86 core from `sample_*_run.txt` and the checks: eight pages ~65 s, four ~115 s, ZL A ~160 s, ZL B ~220 s; battery ~7 min; a part ~25 min and in addition the planted text of the first member, every 25th part with the battery on it): job file `data/autokey_orders_jobs.txt`, 2,775 lines, ~1,094 core-hours in total. By texts (job file lines in this order): eight pages 278 parts, ~117 core-hours (lines 0 to 277); four pages 510 parts, ~214 (278 to 787); ZL A 764 parts, ~309 (788 to 1551); ZL B 1,223 parts, ~454 (1552 to 2774). Numpy without `OMP_NUM_THREADS=1` takes ~1.5 cores.

**Limits.**
- One table for the whole text; a page as a section with its own table (wheel configuration per page) is not built: there are only eight anchors, a page-sized section would give the table nothing to learn from.
- A keyword before the alphabet is not built: there is no small bounded list of words.
- Axes d and e only in Latin; axis c only in the classes latin17.
- The solver and the dictionary of the battery are Latin: for other languages and for the 12 classes in pairs (d) the margin from the null and the text read in the letters of the classes decide, not the battery (planted Italian: reads "de esse rema ngaten epre de ignoransia per pigrisia de scrivere", the Latin solver nonsense; planted pairs: classes back 1.000, battery E 0.42, z +0.9).
- The battery runs on the first 4,000 places of the reading (on eight pages ~7 minutes, on the whole of ZL B it would be almost an hour).
- The recursion model starts every line anew (place before = 0); orders that differ by a shift therefore differ on the first symbol of a line.
