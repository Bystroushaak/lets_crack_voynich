# Third independent review: write-ups I82 to I84 (8 Oct 2026, 8:12 to 8:35)

Task: look for what is wrong, mainly at I84. I read the rows I82 to I84 in `docs/FACTS.md`, their write-ups in `remotefox_analyza_kola_pokusy.md`, the bullets in `CHANGELOG.md` and `EXPERIMENTY.md`, on the page `remotefox_analyza_spojeni_dokumentu.md` the summary "Where it stands (8 Oct, morning)", row 22 of the table of theories and the section "Theory 22", three scripts and their printouts, and the printout `data/results/2026-10-08_f66r_words_from_circles/f66r_words_from_circles_run.txt` (the form of 8:23). I touched no scripts, printouts or documents; this file is the only one that I wrote.

**The line numbers hold for commit `8f48e93`.** My own check counts (ad hoc, `/home/bystrousak/.claude/jobs/18963875/tmp/check3_*.py`; they import functions of the scripts, the source `f66r_counting.py` they modify only in memory) are marked **"own count"**. What is only from reading the code and the printout is marked **"by reading"**.

## In brief

- **I84 holds with a caveat.** The number is computed correctly (I reproduced 0.757 against 0.634) and the null is fair: exact length, words only from labels, the same first or last glyph, nor words with the same pair `ar`/`al`/`ol` change it by an order of magnitude. The wheel f57v is first of 26 circular texts.
- **But it is not a new result next to theory 18 and it is not a "dictionary".** The whole surplus is carried by three words written exactly (`saiin`, `saly`, `dary`; theory 18, I77) and their four siblings one glyph apart. The eight words outside both families and `saiin` lie on the null: 0.669 against 0.640 (25 %).
- **`dar` `y` "backwards" is not a reading against the writing direction.** The script reverses the order of items, but reads each along the direction. On the wheel stands `y` `dar`: along the direction `ydar`, against the direction `rady`. Without this choice it comes out 0.8 % (only along the direction) or 0.3 % (along the direction and truly backwards), with the null from labels 3.2 and 1.3 %.
- **"None of 3,000" is overshot by an order of magnitude.** The construction of families in the drawn columns is programmed correctly, but the derived words are rarer in the book than the real ones (1.36 of 3 against 2 of 3). With fairer constructions 0.07 to 0.33 %. Counted by units (two families, nine words): three with an exact match have 0.6 % of the drawn columns, only along the direction two and 6 %.
- **The power of I84 is thus between 1 : 15 and 1 : 170, not 1 : 5,000,** and the test was built after all three matches were seen.
- **I83:** the null deals counts among occurrences of signs, not among signs; with two other nulls it comes out after all measures 0.6 and 4.2 % (write-up 3.6 %), "a trace on the edge" fits. But the three named pairs stand on both joined items of the end of the ring; with a single one of them 37 %.
- **I82:** I found no error; only by reading.

## Findings, from the most serious

### 1. I84 is theory 18 measured by a softer measure; "a dictionary of the same kind" the numbers do not carry (serious)

**What is wrong.** The write-up, the summary and `CHANGELOG.md` read the result as "the column is a dictionary of the same kind as the wheel" (`remotefox_analyza_kola_pokusy.md:2512`, `CHANGELOG.md:13`, page `:9`, `:72`, `:254`). But the average 0.757 stands on seven words of two families and on `saiin`; the other eight words are not closer to the wheel.

**Evidence (own count,** `check3_b.py`, `check3_d.py`; null of the script, 20,000 drawn columns**).**

| what is taken | column | drawn | that much or more |
|---|---|---|---|
| all 15 words (reproduction) | 0.757 | 0.634 | 0.02 % |
| 8 words outside both families and `saiin` (`qor`, `ykeol`, `qotesy`, `ykaly`, `doly`, `qokal`, `qolsa`, `raral`) | 0.669 | 0.640 | 25.2 % |
| the same 8 against words from labels | 0.669 | 0.666 | 48.5 % |
| the same 8 against words with the same pair `ar`/`al`/`ol`/`or` | 0.669 | 0.676 | 57.7 % |
| all 15 against words with the same pair | 0.757 | 0.677 | 0.28 % |

- **The kind of word explains a third of the surplus** (the expectation rises from 0.634 to 0.677, i.e. by 0.043 of 0.123). The remaining two thirds are two runs (`sa` `l` `y`, `dar` `y`) and their siblings.
- **"One word from each family" does not rule out the families.** The retained `rary` and `sals` have 0.75 precisely thanks to `dary` and `sal` (`data/results/2026-10-08_f66r_words_from_wheel/f66r_words_from_wheel_run.txt:5`, `:6`). The sentence "that is strict for the folio" (`remotefox_analyza_kola_pokusy.md:2506`) holds only half.
- **Among fifteens of labels** those eight words lie 0.029 above their comparison words and equally or higher are 33 fifteens of 54; among 26 circular texts f57v is for them fourth (after fRos, f69r, f71r).
- **The test arose after the matches.** The docstring says so itself (`scripts/archive/analysis/f66r_words_from_wheel.py:38` and `:39`: "Seen beforehand"); the forms (runs of up to four, both directions) are taken from theory 18, which arose over the observation `sa l y`.

**How to fix.** Add to the script and write-up a row "eight words outside the families and `saiin`" and a null from words of the same kind. Rewrite the reading: "three words of the column are written whole on the wheel and two of them have in the column two siblings each; the other eight words are not closer to the wheel". Drop "a dictionary of the same kind", or say that the kind carries a third and says nothing about words outside the families.

**How much it changes the conclusion.** A lot for the reading, little for the number. I84 is not a second, independent piece of evidence next to I77; it is the same triple of matches. In the summary they must not stand next to each other as two things.

### 2. `dar` `y` "backwards" is a third way of reading, not a reading against the writing direction (serious)

**What is wrong.** `forms_of` (`scripts/archive/analysis/f66r_words_from_wheel.py:186` to `:190`) takes the items of a run in reversed order and composes each from glyphs along the direction. For standalone marks that is the same as reading backwards; for `y` `dar` not. The fourth ring has `… s d y dar teodar …`: along the direction `ydar`, against the direction `rady`. `dary` is on the wheel in neither direction of reading. The documents write "`dar` `y` backwards" and "read backwards" (`remotefox_analyza_kola_pokusy.md:2485`, page `:242`, `CHANGELOG.md:13`). On `dary` hang also `rary` and `fary` (0.75 only through this form).

**Evidence (own count,** `check3_b.py`, `check3_j.py`**).**

| forms of the wheel | forms | column | drawn | that much or more | against words from labels | one word from a family |
|---|---|---|---|---|---|---|
| as the script | 704 | 0.757 | 0.634 | 0.02 % | 0.04 % | 2.93 % |
| only along the writing direction | 393 | 0.705 | 0.624 | 0.76 % | 3.18 % | 6.96 % |
| along the direction and truly backwards (glyphs reversed) | 752 | 0.723 | 0.633 | 0.30 % | 1.34 % | 2.47 % |
| only whole items, without runs | 69 | 0.612 | 0.596 | 32.3 % | 55.6 % | 26.8 % |
| without runs composed only of items up to two glyphs | 567 | 0.674 | 0.618 | 4.58 % | 16.6 % | 14.0 % |
| along the direction and without such runs | 319 | 0.624 | 0.611 | 35.5 % | 61.2 % | 25.2 % |
| runs of at most two items | 271 | 0.723 | 0.623 | 0.11 % | 0.85 % | 6.05 % |

- **There are 704 different forms,** not "around a thousand" (`remotefox_analyza_kola_pokusy.md:2514`, `docs/FACTS.md:315`).
- **With whole items only nothing remains;** the new part of the printout of the main relation has it the same (`data/results/2026-10-08_f66r_words_from_circles/f66r_words_from_circles_run.txt`: f57v 9th of 26, and a wheel only of words with runs 0.019 above, 29.72 %).
- **The result thus stands on runs of standalone marks** (`sa` `l` `y`, `d` `o` `l`, `o` `r`) **and on one run with swapped items.** That is RemoteFox's observation literally, no more.

**How to fix.** In the write-up and on the page write "`y` `dar`, items in reversed order". Add to the table of the write-up the rows "only along the direction" and "only whole items". State the main number as a range 0.02 to 0.8 % depending on whether the swapped items are taken.

**How much it changes the conclusion.** From 1 : 5,000 it is 1 : 130 to 1 : 330 at a defensible reading of the direction and 1 : 30 to 1 : 75 against words from labels.

### 3. "None of 3,000" with families in the drawn columns is overshot by an order of magnitude (medium)

**What is wrong.** The code (`scripts/archive/analysis/f66r_words_from_wheel.py:126` to `:137`) does what the write-up says and I reproduced its number (drawn 0.625, standard deviation 0.037, highest 0.748; z = 3.6). But the siblings derived by substituting a glyph are mostly non-words: of a triple there are in the book on average 1.36 words, in the column 2 of 3 (`dary` 21 times, `saly` 3 times). And the anchor of a family is drawn from the class of the rarer `rary` and `sals`, not of the more common `dary` and `saly`.

**Evidence (own count,** `check3_d.py`, `check3_k.py`; 3,000 and 20,000 columns**).**

| construction of families in the drawn columns | drawn | that much or more | only along the direction |
|---|---|---|---|
| as the script | 0.625 | 0 of 3,000 | 0.83 % |
| anchor drawn from the class of `dary` and `saly`, siblings by derivation | 0.632 | 0.07 % | 1.33 % |
| only anchors whose sibling at `d-` or `-y` is in the book (400 and 620 words) | 0.637 | 0.07 % | 2.13 % |
| as the script, words from labels | 0.648 | 0.07 % | 2.30 % |
| anchor from the class of `dary` and `saly`, words from labels | 0.656 | 0.33 % | 4.60 % |
| as the script, words with the same pair `ar`/`al`/`ol`/`or` | 0.667 | 0.37 % | – |

- **By units:** two families and nine words are eleven units; an exact match on the wheel is had by three. In the drawn columns with families it is on average 0.48 and three or more has 0.58 % (from labels 0.70 %). Only along the direction the folio has two and that many has 6.4 %.
- **The difference between 0.6 % and 0.02 %** is an echo: a match that falls into a family is counted two and a half times in the average over fifteen words.

**How to fix.** Instead of "none of 3,000" write "0.07 to 0.33 % depending on the construction of families" and add the number of units with an exact match. The sentence "Families do not explain it" (page `:252`) should read "families explain it largely: by units it is 1 : 170".

**How much it changes the conclusion.** The direction holds, the power drops by one to two orders of magnitude.

### 4. "Second of 55" among labels stands on the same two runs (medium)

**What is in order.** `above` (`scripts/archive/analysis/f66r_words_from_wheel.py:153` to `:158`) is right; I reproduced 0.122, the average 0.036 and one fifteen higher. It also holds with a null only from words of labels (0.098 against the average 0.012; one higher) and with sliding windows (4 of 538). Labels have families too: pairs of words one glyph apart f66r has 6, a fifteen of labels on average 3.7 and nine of them have six or more.

**What is wrong (own count,** `check3_f.py`**).**

| forms of the wheel | f66r above its words | fifteens equal or higher |
|---|---|---|
| as the script | 0.122 | 1 of 54 |
| only along the writing direction | 0.081 | 8 of 54 |
| only whole items | 0.016 | 30 of 54 (average of labels 0.033) |
| as the script, 8 words outside the families and `saiin` | 0.029 | 33 of 54 |

- **The fifteen from f75v that is higher** consists of six standalone marks (`s` `l` `l` `o` `r` `s`, each 1.00) and nine words; it is higher trivially.
- **A slight asymmetry:** the counts of words of labels contain their own occurrence, the counts of words of the column do not (f66r is removed from the book). After subtracting the own occurrence one fifteen stays higher (f75v 0.145).

**How to read.** "Second of 55" says "labels are closer to the wheel by 0.036 and f66r has in addition two runs". It is a resolution of 1 : 27 and it is not independent of I77.

### 5. The printout against circular texts: f57v is first of 26, for the same reason (for information)

**What follows from** `data/results/2026-10-08_f66r_words_from_circles/f66r_words_from_circles_run.txt`**.** The column is closer to the wheel f57v than to any other circular text (0.122 against 0.074 for f73v). That is evidence that it is not a property of circular texts in general; it is a different test than the null from words of the book and I84 passed it.

**Limits (own count,** `check3_c.py`, `check3_e.py`; 80 comparison words per word**).**

| what is taken | rank of f57v | f57v | second |
|---|---|---|---|
| all 15, forms as the script | 1st of 26 | 0.126 | f73v 0.074 |
| all 15, only along the direction | 1st | 0.085 | f73v 0.079 |
| one word from a family | 1st | 0.076 | fRos 0.076 |
| 8 words outside the families and `saiin` | 4th | 0.037 | first fRos 0.097 |

- **A word of the column written exactly is had by 16 circular texts of 26:** `saiin` six (with f57v), `dary` four (f57v, f69r, f68v2, f67v1), `saly` three (f57v, f73v, f68v1). Three different words have f57v and fRos (`doly`, `qokal`, `raral`; but fRos has three times as many forms).
- **What is peculiar about f57v is that it has `saly` and `dary` at once,** and those are exactly the words with families. First place of 26 is itself 1 : 26.

### 6. Sentences in the documents against the numbers

| where | sentence | what the numbers carry |
|---|---|---|
| page `:9` | "But one thing came out…: the words of the column are a dictionary that stands on the wheel." | three words of fifteen are written whole on the wheel; findings 1 and 2 |
| page `:13` | "mainly in the first ring: `saiin`, `sa l y` and `dar y` are there whole" | `dar` `y` is in the fourth ring and only with swapped items |
| page `:13`, `:72`, `:252` | "none of 3,000", "Families do not explain it" | 0.07 to 0.33 %; by units 0.6 %; finding 3 |
| page `:254`, `remotefox_analyza_kola_pokusy.md:2512`, `CHANGELOG.md:13` | "the column is a dictionary of the same kind as the wheel" | the kind carries a third; eight words outside the families nothing; finding 1 |
| page `:72` | "yes for a dictionary, no as a rule" | "no as a rule" fits; "yes for a dictionary" not |
| `remotefox_analyza_kola_pokusy.md:2479`, `docs/FACTS.md:315`, `EXPERIMENTY.md:591` | "holds even with families", "2nd of 55" | the numbers fit the printout; missing is that both stand on runs of marks and on `dar` `y` |
| `remotefox_analyza_kola_pokusy.md:2514` | Limits: "runs read against the writing direction are a choice (`dary`)" | honest, but imprecise: it is not a reading against the direction; and it did not get into the summary |
| `remotefox_analyza_kola_pokusy.md:2479` | "It is carried by the first ring" | fits (only along the direction: 0.07 %; one word from a family 1.15 %; eight words outside the families 7.0 %) |

The distinction "dictionary" against "rule" is led correctly in that no rule is claimed. Missing is the third possibility that the numbers carry best: **three exact matches and their siblings,** i.e. the same as theory 18.

**A proposal for the summary.** Do not throw I84 out of "What holds", but rewrite it: "Three words of the column are written whole on the wheel (`saiin` as an item, `saly` as `sa` `l` `y`, `dary` as `y` `dar` with items in reversed order) and `saly` and `dary` have in the column two siblings each, one glyph apart. That many exact matches have 0.6 % of the drawn columns, without `dar` `y` 6 %; no other circular text of the book has it. The other eight words are not closer to the wheel." Merge the bullet of theory 18 in "Traces on the edge" with it.

### 7. I83: the null deals counts among occurrences, not among signs; the named pairs stand on two joined items (medium)

**What is wrong.** `orders` (`scripts/archive/analysis/f66r_counting.py:101`) shuffles 29 counts among 29 places of the column. In the data the same sign has the same count everywhere: 13 words stand at 7 different signs (`y` three times, `f`, `x`, `d`, `o` twice). The write-up has it in the limits ("the same sign stands at different words"), the null does not hold it.

**Evidence (own count,** `check3_h.py`, 20,000 dealings**).**

| null | 5 of 13 (begins or ends) | 5 of 27 (first word of a line) | 3 words similar at least 60 % | all 27 numbers at once |
|---|---|---|---|---|
| script: counts among 29 occurrences | 0.3 % | 4.1 % | 0.97 % | 3.6 % |
| counts among 11 different signs | 0.1 % | 3.1 % | 2.13 % | 0.6 % |
| random order of the whole row of seventeen | 0.3 % | 8.3 % | 2.04 % | 4.2 % |

"A trace on the edge" fits under all three; "at a dealing of counts it comes out in 1 %" (`CHANGELOG.md:15`) is at both other nulls 2 %.

**The second thing (own count,** `check3_i.py`, 5,000 dealings, null of the script**).** The count is from the end of the first ring and exactly there lie both items that the reading joins (`s,aiin` → `saiin`, `dy,das` → `dydas`; `scripts/f57v_reading.py:28`).

| items of the end of the 1st ring | 5 of 13 | 3 words from 60 % | average form | all 27 numbers at once |
|---|---|---|---|---|
| both joined (write-up) | 5 (0.3 %) | 3 (0.97 %) | 0.268 (1.06 %) | 3.6 % |
| only `saiin` | 2 (15.6 %) | 2 (4.18 %) | 0.208 (8.3 %) | 37.4 % |
| only `dydas` | 2 (11.4 %) | 2 (4.18 %) | 0.194 (7.8 %) | 38.0 % |
| none (items of the transcription) | 2 (49.9 %) | 2 (8.0 %) | 0.294 (0.22 %) | 2.5 % |

Without the joining `o`–`saiin`, `r`–`qokar` and `x`–`shkeal` disappear and `o`–`aiin` and `r`–`okal` come in with a different measure. The trace "something at the end of the first ring" holds, the named triples not. The write-up of I83 does not have this in the limits.

**How to fix.** Add a null by signs and a row "items according to the transcription"; in the summary (page `:29`) do not name three pairs as a finding, or add "under the reading of `saiin` and `dydas` as one item".

**How much it changes the conclusion.** It does not; "a trace on the edge" stays, only it is more fragile than the write-up says. The family sum over 27 numbers (`:138` to `:144`) is right. The code of theory 21 (angles) and f49v I only read.

### 8. I82 (by reading)

I found no error. Three hypergeometric numbers I recounted by hand: 2 of 3 numbered at 5 second lines of 32 is 280/4,960 = 5.65 %; at two lines of paragraphs on `t` 30/4,960 = 0.60 %; three lines at `sair` at five second lines 10/4,960 = 0.20 % (`data/results/2026-10-08_f66r_paragraphs/f66r_paragraphs_run.txt:27`, `:28`, `:36`). The write-up says that the features are chosen after looking, and 195 it takes. `paired_off`, the division into paragraphs and f49v I did not verify.

## What was not confirmed

- **The null `comparable` does not favour the column by length.** The average best form of the types of the book is flat over lengths (3 glyphs 0.614, 4 glyphs 0.606, 5 glyphs 0.606, 6 glyphs 0.602); with exact length it comes out 0.634 and 0.01 %.
- **Garbage of the transcription** (580 types of 8,261 with `?` or a number, form 0.38) makes up at most 6 % of comparison words; without it 0.639 and 0.01 %.
- **Words only from labels** (845 types): 0.659 and 0.04 %; with exact length 0.653 and 0.05 %.
- **The same first or last glyph** (length ±1): 0.636 and 0.631, at most 0.01 %.
- **The code:** `likeness`, `nearest`, `comparable`, the construction of families and `above` I read whole and the numbers of the printout I reproduced with my own code (0.757; 0.634; 2.93 %; 2.2 %; 0 of 3,000; 0.122; 1 of 54). I found no error in the code.
- **The joining of `saiin` and the cut `sal` → `sa` `l`** have no influence on I84: the forms are also runs of items, so `saiin` and `saly` come out exactly even from the items of the transcription.

## How deep I went in what and what was not reached

- **I84:** the code whole, my own matrix of forms of 8,266 words × 704 forms, nine other nulls and a null from words of the same kind, thirteen subsets of forms, six constructions of families, the calibration in twelve variants, 26 circular texts in my own recount.
- **I83:** the code whole except `at_angle`, two other nulls and three other readings of items by own count.
- **I82:** code and printout by reading, three numbers by hand.
- **Not reached:** the second ring and the centre as forms of the wheel; I84 by forms of the corpus (only the raw transcription is measured); whether the table of angles `f57v_prstence.tsv` orders the items of the fourth ring in the writing direction (I take it from I81 and from the script); the script `f66r_words_from_circles.py` I read, did not run; a check with a planted answer for I84 does not exist and I did not build it.
