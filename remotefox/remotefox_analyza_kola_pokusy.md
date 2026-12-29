# Wheel analysis: write-ups of experiments

New experiments from 26 Oct 2026: [v2](remotefox_analyza_kola_pokusy_v2.md).

Since 2 Nov 2026 the wheel is read differently in two places ([reading table](remotefox_analyza_kola.md#where-we-read-the-wheel-differently-from-the-transcription), lines 12 and 14): the twelfth place of the row and the sign of the fourth ring after `ar` `o` tentatively `s?` instead of `r?`, the `dar` of the fourth ring as `d` `as` (36 items instead of 35). The write-ups here are measured on the reading of their time and have not been recomputed. The same holds for the reading of signs: write-ups before 19 Oct 2026 partly merge `t` into `k` (and `f` into `p`), and those before 1 Nov read `ch` as `ee`; today the canon keeps `k` and `t` apart and reads `ch` and `sh` as signs of the wheel ([alphabet](remotefox_abeceda.md)), and these write-ups have not been recounted in it.

The write-ups are shortened to the data (result, numbers, limits, files). The full text of each write-up is under the same heading in the [archive](docs/archiv/remotefox_analyza_kola_pokusy_2026-10-13.md).

Write-ups of experiments on the wheel on f57v, on the columns of signs on f49v and f66r, and on tests of the wheel theory. What stands on the wheel is on the page [Wheel analysis](remotefox_analyza_kola.md). Abbreviations: **K1** the outer wheel set to the page or sheet, **K2** the inner wheel set by the sign **z₀** at the start of the line and then by the last sign of each word, **K3** an extra wheel that turns one step after each word.

### Columns of letters at the page margins

**Result:** **holds.** The letters repeat, on f49v periodically, so it is not an alphabet; numbering in a cycle is not ruled out.

![Column of signs at the margin of f49v](images/cisla/f49v_sloupec_26.jpg)

**Files:** `docs/archiv/log_08.md`, FAKTA E17

### The circle on f57v

**Result:** **holds.** The [row of 17 signs](docs/pozorovani/rada_znacek.md) stands four times in a row; several of its signs hardly occur anywhere else. What the row means is not known.

**Files:** `images/f57v.jpg`, FAKTA I7

### Are there numerals in the manuscript as special signs?

**Result:** **holds** (there are not). There are three rows of signs: f57v (17 signs four times), f49v (the same six three times, next to Arabic 1-5) and f66r. None demonstrably counts; the strokes `i`, `ii`, `iii` are not numbers. The scan did not confirm that another hand wrote the numerals.

**Files:** `scripts/archive/analysis/numerals_hunt.py`, `docs/pozorovani/cisla.md`, FAKTA E18

### Is the column on f49v the same row as the circle on f57v? And the column on f66r?

**Result:** **a shared stock of forms holds, the order is withdrawn.** The order of the circle came out of the transcription at 7 in 20,000 shuffles, but with identifications that did not hold up on the scans; with certain forms the same match is given by 46% of all orders of the six. The shared forms `p o r y k d`, two forms of `r`, and on f66r `c` and `@172` as the 16th and 17th place of the circle held up (12 steps back against 14.5, 9%).

![Signs from the column on f49v next to the same place of the circle on f57v in the four repetitions](images/cisla/sloupec_kruh_srovnani.jpg)

**Files:** `scripts/archive/analysis/column_f66r.py`, `scripts/archive/analysis/column_ring_order.py`, `data/results/2026-10-02_column_f66r/column_f66r_run.txt`, FAKTA E22

### What does the full-resolution scan of f49v show?

**Result:** the `e` from the column is not a sign of the 16th place of the row (the three legible occurrences are round `c`); the small arc in the row has no counterpart. The numerals have forms like foliation, not like quire marks; the shade does not confirm it (stroke 2.6 to 3.7 points against 3.4 to 4.5 for the column). Who wrote the numerals is open.

![Numerals 1 to 5 from the margin of f49v against the foliation and quire marks](images/znacky/f49v_cislice_proti_foliaci.jpg)

**Files:** `docs/pozorovani/skeny_dluhy.md`, `data/scans/f49v_full.jpg`, FAKTA E18, E22

### Are there further written marks in the transcription or at the margins of the scans?

**Result:** there is no further row of marks. The search finds only f49v and f57v (0 of 1,000 shuffles); `o r y e` does not return vertically. New: the first sign of a line alternates with direction one under another (the same sign one under another 267 times against the expected 492; `q` above `ch` 37 times, the other way round 12 times), it is not a fixed cycle.

**Files:** `scripts/archive/analysis/setting_marks.py`, `data/results/2026-10-02_setting_marks/setting_marks_run.txt`, `docs/pozorovani/znacky_nastaveni.md`, FAKTA E19, E20

### Is the set of signs on the wheel the same as the set of signs that stand at the margin in the book?

**Result:** **holds** (the sets match); the reading "setting alphabet" is **open.** T = 21 of 23 kinds (`a` and `n` do not match); a random subset gives the same match in 0.0098%, one drawn by frequency in 0.0035%; the twelve most frequent signs would give T = 15.
- **Support:** chance under 1% in all 432 combinations of thresholds; there are two independent supports ("last sign of a word", "before a paragraph").
- **Against:** with the marks of the rings T 19 (0.25%); after the correction of the column of marks they do not stand out over other lists (f49v T 14, f66r T 16, labels T 17); the split "full letters against strokes" explains the wheel better (T 22 of 23).

**Limits:** the test sees only the stock G; a planted check is not there.

**Files:** `scripts/archive/analysis/wheel_alphabet.py`, `data/results/2026-10-06_wheel_alphabet/wheel_alphabet_run.txt`, [report](docs/pozorovani/kolo_abeceda_nastaveni.md), FAKTA I44

### The centre of f57v through the eyes of five blind readers: which figure is seen from which side and who points at whom

**Result:** "one figure turned four times" was not confirmed, nor was pointing in a circle. The readers agreed on three figures: top from behind (4 of 5), left from the front (5), bottom from behind (4); the right one is disputed. The hands of the bottom and right figures are next to each other (5 of 5), the top one reaches to the left one (4); mostly they end at the ends of the inscriptions. It comes out as two pairs rather than a circle.

![Centre of f57v without the rings, as the readers got it](images/znacky/f57v_stred_bez_prstencu.jpg)

**Limits:** five runs of the same model; the assignment of the arms is a guess.

**Files:** `scripts/archive/analysis/readers_f57v.py`, `data/results/2026-10-05_readers_f57v/readers_f57v_run.txt`, FAKTA I33

### Does the sign `v` stand anywhere other than on the wheel?

**Result:** **no.** `v` stands fifteen times in the transcription: fourteen times on f57v and once on f3r.9 (`sho vor sheoldam otchody ol`; the form on the scan is a narrower roof, from one occurrence it cannot be told). Wheel signs with at most five occurrences elsewhere: 169, 170, 171, 172 and `v`. Three of the four `v` at the sign 169 lie within two degrees on the axes of the scan.
- **RemoteFox's hypotheses, not measured:** `v` is a separator (it divides the row into 4, 4, 2, 2 signs); `v` is a beak pointing at the word above it.

**Limits:** one cut-out on f3r; the angle of `v` inside `169v`, `vs`, `vo` is a guess. The earlier "twelve times" (I7) is corrected.

**Files:** `scripts/figures/theory_page_figures.py`, `scripts/figures/f57v_quarters.py`, `data/results/2026-10-08_f57v_quarters/f57v_quarters_run.txt`, FAKTA I61

### Is there a line drawn at the start of the rings, and where does the boundary of the quadrants lie?

**Result:** **yes.** In rings 1, 2 and 3 there is a stroke across the band (at about 307°, 304°, 303° to 301°) and those three lie on one straight line that does not aim at the centre of the wheel (it misses it by 179 points of the scan); in the fourth ring there is no stroke. Boundaries of the quadrants 304.3°, 44.7°, 134.1°, 219.1°, widths 100.4°, 89.4°, 85.0°, 85.1°; only the first lies in a gap, the others pass through a word. The earlier "it is not one straight line" is corrected.

**Limits:** the ends of the strokes read by eye to about half a degree; the line stands on three short strokes.

**Files:** `scripts/figures/f57v_quarters.py`, `data/results/2026-10-08_f57v_quarters/f57v_quarters_run.txt`, `images/teorie/f57v_kolo_ctvrtiny.jpg`, FAKTA I62

### What lies on one spoke with the signs of the row and where do the inscriptions of the centre point?

**Result:** The rings are not aligned against each other: the same place of the row does not give the same item in two quadrants even once. Only `aralarar` is written exactly from the centre; the axes of the others miss the centre by 23 to 45 points. Four lines drawn from the sign `d` (3rd place of the row) through the inscriptions of their quadrants meet within 1 to 2 points of the scan (for other places of the row 19 to 229). It is a construction that can be made, not evidence that the scribe made it.
- **Cross:** the lines through the opposite inscriptions enclose 89.8° and cross 30 points from the centre.
- **RemoteFox's reading, not measured:** the centre is a transition graph between the four quadrants ([analysis page](remotefox_analyza_kola.md#transition-graph-of-the-centre)).

**Limits:** no null and no check; a match exactly to the sign is chance at about one in five (estimate).

**Files:** `scripts/figures/f57v_quarters.py`, `data/results/2026-10-08_f57v_quarters/f57v_quarters_run.txt`, `images/teorie/f57v_prechodovy_graf.svg`, FAKTA I63

### Are rings 1 and 3 one text, read from the third?

**Result:** One text: **yes, weakly**, the join holds (the third ends `daro` `v`, the first begins `v` `sa`; the first ends `saiin`, the third begins `daiin`). The order "third, then first": **undecided.** The reason "it did not fit": **no**, the third ring ends with a free gap.
- **Join:** end of the 3rd = start of the 1st at 22 of 1,643 starts (1.3%); words differing by one letter at the join 1 → 3 at 14 of 1,643 (0.9%); both at once at a single one, the real one (0.1%; in the family of all combinations 0.18%).
- **`v`** stands near the start in all three rings with text (at once 0.06%, but with limits on the observed values). RemoteFox's reading, not measured: `v` is a mark of a jump between rings.
- **Place:** the third ring ends with a gap of 10.1° (elsewhere at most 5.2°); the rings of signs have the same, so it may be an edge by a line. The writing widens towards the end (first ring by 30%, 0.4% with a new dealing of words).
- **Side by side:** on one ray only `s y` stands; with a turn it comes out in 5 to 17% of positions.

**Limits:** one folio and one join; I noticed the pairs at the join before counting. No review.

**Files:** `scripts/archive/analysis/f57v_ring_order.py`, `data/results/2026-10-08_f57v_ring_order/f57v_ring_order_run.txt`, `images/teorie/f57v_kolo_prstence_1_3.jpg`, FAKTA I67

### Do the columns of folio f66r follow some ring of the wheel?

**Result:** it is not a finding, honestly **undecided.** A column of words laid on the fourth ring counter-clockwise gives 8 words of 15 that begin or end with their item (on shuffling 4.5 on average; 0.03%, after multiplying by 388 comparisons 11.9%). But the calibration finds an equally rare match on 4.3% of random folios (2.5 to 7.3%) and a planted match of eight words looks like a real folio. Two of the eight matches stand on the same form being read once `r`, once `s`; with a uniform reading 7 of 15 fit (0.28% and 0.76%), that is, commonly.
- **Recomputation of 12 Oct 2026:** the match is the same (8 of 15), rarity 0.0583%, after multiplying 22.6%, random folio 6.3%.
- **A word as a sign of a ring, the centre and a sign from the column** (`rary`, `salf`, `fary`): 4.04%, selected after looking.
- **Signs next to words** against the wheel: 1st ring 0 in common, 3rd ring 1, row 3 (43.2%). Column of signs against the fourth ring 8 of 34 (1.4%).

![Words of the f66r column cut out of the scan next to the items of the fourth ring of the wheel on which they fall](images/teorie/f66r_slova_proti_prstenci4.jpg)

**Limits:** one folio, fifteen words, 388 comparisons; the null changes only the order of the words.

**Files:** `scripts/archive/analysis/f66r_wheel_match.py`, `scripts/archive/analysis/f66r_match_calibration.py`, `data/results/2026-10-08_f66r_wheel_match/f66r_wheel_match_run.txt`, `data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt`, [calibration](docs/pozorovani/spojeni_kalibrace.md), FAKTA I70

### What stands in the column of signs on f66r and where on the wheel does it come from?

**Result:** `169v` from the row are two signs (the row has 17 places, 18 signs). The column of 34 signs has `sh` (on the wheel only in rings 1 and 3) and 169 and 172, which stand in the row and also in the third ring; where it takes them from cannot be decided. As a single sign 28 of 34 stand in the row, among the marks of the third ring 27, in the fourth 27, in the first 23. In the third ring at 173° to 179° it is not `vo` that stands but `v` and a loop from 169. The halves of the column do not agree with the row (46% on shuffling).

![Sign 169 with its v in the four quadrants of the row, two small signs of the third ring, a sign from the f66r column and sign 170](images/teorie/f57v_f66r_znak_169.jpg)

**Limits:** the forms are read from cut-outs, for 169 on the folio the signs are a few points large.

**Files:** `images/teorie/f57v_f66r_znak_169.jpg`, `data/f66r_sloupce.tsv`, FAKTA I71

### Do the quadrants of the wheel differ, and do the inscriptions of the centre go with the quadrants they join?

**Result:** **weak.** The quadrants do not differ more than seven features can bear (lowest p: word ending 3.7%, after multiplying 26%; only the first quadrant stands out, words in `s`), and the inscriptions of the centre do not resemble the words of their quadrants more than foreign ones (3 of 8 are more similar to their own).

**Limits:** 55 words, 64 marks, eight inscriptions; which quadrants an inscription joins is RemoteFox's reading. No review.

**Files:** `scripts/archive/analysis/f57v_quarter_words.py`, `data/results/2026-10-08_f57v_quarter_words/f57v_quarter_words_run.txt`, FAKTA I73

## Experiments on text next to marks

### Does the column of signs on f49v say anything about its lines? (T5)

**Result:** nothing measurable about the content of a line; the row itself is fixed. Profile of endings under the same sign 0.537 against 0.463 (p 0.07), cores p 0.25, first word p 0.62. Lines of f49v begin with `y`, `d`, `s` in 12% (median of the pages of the hand 38%). With the merging of `f` = `p` and `@192;` = `r` the column is the row `p o r y e ɔ` three times exactly.

**Files:** `scripts/archive/analysis/column_f49v.py`, `data/results/2026-10-02_column_f49v/column_f49v_run.txt`, FAKTA E18

### Is f57v a sketch of a disc on which a word is read against a mark?

**Result:** **does not hold** as a table read along a ray; it stands as a list of marks with text. Single signs make up 32% of pieces in the first ring, 35% in the third, 79% in the fourth (other circles median 3%). The rings are not aligned (equally good turns 43, 57 and 99%); the same word against the same mark in two quadrants 0 of 102 pairs.

**Files:** `scripts/figures/ring_strips.py`, `scripts/f57v_drawing.py`, `docs/pozorovani/f57v_kotouc.md`, FAKTA I23, I24

### Is f66r a dictionary? (sign ↔ word)

**Result:** **weak.** It is not a gloss to the text (0 of 15 words in a line next to it) and "one sign = one word" is not either. A word ends with the sign next to it 4 times of 15 (with dealing 1.66; 3.3%), begins with it 1 time; eight measures on fifteen words.

![Column of words and column of signs to the left of the f66r text](images/cisla/f66r_sloupec.jpg)

**Files:** `scripts/archive/analysis/glossary_f66r.py`, `data/results/2026-10-02_glossary_f66r/glossary_f66r_run.txt`, FAKTA I25

### What do the items "marks and word" on f57v say?

**Result:** neither the reading "coordinates in a table" nor "key mark → value" is supported by the items. The word after the marks is not composed of the marks (2 of 20, as a check); the same mark in the same place does not give the same edge of the word (0 of 18 pairs). Marks stand before long words (4.85 signs against 3.73, by chance 0.10%). A group of marks ends with the same sign as the word before it: 3 of 14, with f66r 7 of 29 (0.32%). 75% of marks are from the row, of them 83% from the first seven places.

**Limits:** only relations visible on signs are excluded; no review took place.

**Files:** `scripts/archive/analysis/f57v_items.py`, `data/results/2026-10-05_f57v_items/f57v_items_run.txt`, FAKTA I31

### Are the pairs of marks a substitution, and are they signs from word beginnings?

**Result:** they are not only signs from word beginnings. The second sign of a pair is a word-ending sign in five pairs of eight, the first more often a beginning sign, but not always. As a substitution of one sign at the edge of a word the pairs do not come out: at most `l` → `o` at the beginning (19th to 32nd of 323 to 513) and `s` → `y` at the end (8th to 15th of 190 to 324), and that is because `o-` and `-y` are the most common edges. `ar` stands in the text 331 times, `ol` 531 times.

**Limits:** it does not see rules changing a piece of a word, nor rules valid in one state; no check and no review.

**Files:** `scripts/archive/analysis/f57v_mark_pairs.py`, `data/results/2026-10-06_f57v_mark_pairs/f57v_mark_pairs_run.txt`, FAKTA I37

### The last mark and the first sign of the word after it belong together

**Result:** **holds,** but: the last mark of a group and the first sign of the word after it belong together, but it is carried by four items of thirteen (`k eeety`, `s aiin`, `f o rkedam`, `l o lkeeol`) and the measure cannot tell whether the mark is the end of the previous word or a detached first sign of the same word. Against the seam of the text +0.49 to +0.87 bit, shuffling under 1%; without those four +0.18 to −0.12 remains. Ten items of thirteen go along the seam (`f o rkedam` 4.6×, `s aiin` 5.0×). The first mark of a pair plays no role (74 to 88%); an ordinary seam without a mark comes out weaker (2 to 12%).

**Limits:** thirteen items on one page; it passed the eighth review, which confirmed the number and narrowed the interpretation.

**Files:** `scripts/archive/analysis/f57v_marks_seam.py`, `data/results/2026-10-06_f57v_marks_seam/f57v_marks_seam_run.txt`, FAKTA I38

### Is a group of marks with a word an example of the seam rule, and how is the group read?

**Result:** **weak** (a view without a null, but consistent). The last mark of a group read as the end of the previous word gives the word after the group the most common beginning after such an ending in 12 groups of 14 (hand 1: 11 of 13); in the first ring after a mark 8 of 8, after a word 8 of 19. The readings "first mark" (4 of 9), "frame of the word" (1 of 12) and "list of signs after which nothing is added" do not fit. From text to wheel: of 35 rules 14 have a place on the rings.

**Limits:** eighteen groups, no null and no check; the most common beginning "nothing" fits easily.

**Files:** `scripts/archive/analysis/f57v_mark_readings.py`, `data/results/2026-10-10_f57v_mark_readings/f57v_mark_readings_run.txt`, `scripts/figures/seam_table_figure.py`, FAKTA I90

### Do lone signs in ordinary text stand apart like the marks on the wheel?

**Result:** **partly** (narrowed from "no" after review). Two thirds of lone signs hang on the neighbouring word by an uncertain gap, on the scan narrow as inside a word (0.11 to 0.13 of the line spacing). A third have both gaps certain and stand 0.34 of the spacing from their neighbours against 0.11 inside a word, somewhat tighter than an ordinary word (a certain gap between words 0.41). On f57v the marks stand against the words the same (I60), the distance alone does not distinguish a mark from a short word.

**Limits:** the difference "apart from both sides" (9% against 25%) is mostly the marking of the transcription, not a measurement of the scan.

**Files:** `scripts/archive/analysis/glyph_gaps.py`, `data/results/2026-10-07_glyph_gaps/glyph_gaps_run.txt`, FAKTA I45

### Do the marks on the wheel of f57v stand farther from their neighbours than the words on the wheel?

**Result:** **they do not stand farther.** A mark on the wheel has the same gap from the neighbouring word as a word from a word (ring 1: 2.07° against 2.00°; ring 3: 3.37° against 2.83°); two marks next to each other stand tighter (1.40° and 2.25°). A mark stands like a short word: narrower gap 0.68 (21 marks), short word 0.70, long 0.95 in ring 1; in ring 3 there is no difference. In ordinary text a lone sign comes out at 0.75 and words at 0.82 (I45).
**Limits:** there are few marks (21 and 11), the angles are from one measurement of the scan and a gap in angles is a shorter arc on the inner rings, so it is compared only within a ring.
**Files:** `scripts/archive/analysis/f57v_mark_gaps.py`, `data/results/2026-10-07_f57v_mark_gaps/f57v_mark_gaps_run.txt`, FAKTA I60

### Does a line start avoid the start of the line above it, and which part of it?

**Result:** **holds.** A line does not begin with the same sign as the line above it, for all three hands and strongly: 230 equal pairs of 3,150 (7.3%) against the expected 434, that is −11.4 deviations; by hand −8.2 / −6.8 / −4.5 (hands 1 / 2 / 3). The avoidance belongs to the first sign of a line as such, not to the extra sign: that one avoids only weakly (38 against 50) and whether a line has an extra sign does not alternate one under another (+0.2). Two lines lower the sign returns more often (393 against 345, +3.1). The checks passed (plain dealing +0.7, planted avoidance −23.0).
**Limits:** the null deals values within a page, so it keeps the preference of the page, not the position in the paragraph; without the first lines of paragraphs 215 of 2,495 against the expected 412 comes out, the conclusion holds.
**Files:** `scripts/archive/analysis/line_start_under.py`, `data/results/2026-10-07_line_start_under/line_start_under_run.txt`, FAKTA I46, E20

### Is a word start missing where it would double the sign before it?

**Result:** **holds.** It holds for `o` and `s` in all hands and in all forms of the text, for `y` only in hand 1, for `d` unsteadily; it is not the whole seam rule, equally strong avoidances exist also where doubling is not at issue. Odds ratio after the same sign (hands 2 and 3 / hand 1): `o` after `-o` 0.10 / 0.09 (28 of 227 instead of 117), `s` after `-s` 0.03 / 0.00, `y` after `-y` 0.70 / 0.27, `d` after `-d` 0.34 / 0.73. Outside doubling: `d` after `-r` 0.07, `qo` after `-o` 0.13, `d` after `-y` attracted 11.7 times. Checks: without the rule 0.85 to 1.42, with a planted rule 0.26 / 0.46 / 0.38.
**Limits:** `d` and `s` after `-d` and `-s` have few cases and a wide spread.
**Files:** `scripts/archive/analysis/doubled_start.py`, `data/results/2026-10-07_doubled_start/doubled_start_run.txt`, FAKTA I47

### Is the start of a word fully given by the end of the previous word and the rest of the word?

**Result:** **no.** The start is not fully given: hands 2 and 3 guess the start from the rest of the word at 62.7%, with the end of the previous word at 68.7%, against text without linkage 61.2% (manuscript +7.5 points; planted full rule 94.0%). Hand 1: 68.5 → 68.8% against 67.3% without linkage, linkage weaker but present (+2 to +6 points depending on the form of the text, I57). The rest of the word itself says more about the start.
**Limits:** the most common start is guessed, the state is only the last sign of the previous word, the first words of lines are not measured.
**Files:** `scripts/archive/analysis/start_given_state.py`, `data/results/2026-10-07_start_given_state/start_given_state_run.txt`, FAKTA I55

### Is the word ending given by the rest of the word and the state?

**Result:** The ending is determined neither by the rest of the word nor by the end of the previous word: from a word without its ending a third can be guessed (hands 2 and 3 35.3%, hand 1 40.3%; plain guessing 14.4 and 18.4%), with the end of the previous word 33.7% against 33.5% for the redealt ones, that is, nothing. The start can be guessed from the rest in 63%, the ending in 35%.
**Limits:** a state given by the place in the line, the line or the page is not seen by the test; the dependence of the ending on the place in the line is known (D16).
**Files:** `scripts/archive/analysis/ending_given_state.py`, `data/results/2026-10-07_ending_given_state/ending_given_state_run.txt`, FAKTA I56

### Which state says something about the start and the ending of a word?

**Result:** About the start of a word the previous word says something (hands 2 and 3 +7.2 points, with the page held +5.3), about the ending the page (+3.9 to +4.5); for the start, the difference between pages is made mostly by the hand and the section (the hand alone +2.2). The first sign of the line (−0.5 to +0.6) and the place in the line for hands 2 and 3 say nothing; for hand 1 the first sign of the line has a weak trace for starts +0.5 to +1.1 even with the page held. The state does not carry with the word farther than one word (start of the previous word +1). Planted check: the measure does not see a rule in a tenth of the words, in a half clearly (+9.1 / +18.7), so "nothing" means that the state does not control a quarter of the words and more.
**Limits:** the most common form is guessed, a state changing the meaning of the word and not its form the measure does not see (I42, I50, I51); the first word of a line is not measured.
**Files:** `scripts/archive/analysis/parts_given_states.py`, `data/results/2026-10-07_parts_given_states/parts_given_states_run.txt`, FAKTA I57, H17

### Does the first sign of a line reach across the whole line, or only to the neighbouring word?

**Result:** **open.** For hand 1 the trace of the first sign of the line across all words of the line is outside chance (+0.5 to +0.9 points, 2.4 to 3.2 deviations, none of forty dealings that high, in all five forms) and the seam explains it only partly (with the last sign of the previous word held +0.15 to +0.54 remains, in four forms of five still outside chance). It is about as large as a planted line rule in a quarter of the words (+0.27 and +0.89). Where in the line it sits cannot be said (second word −0.4 to +0.3). For hands 2 and 3 nothing (−0.5 to +0.1). The earlier conclusion "it sits on the second word, it is a chain through the first word" is withdrawn.
**Limits:** the differences are fractions of a point on forty dealings; hand 1 has 1,250 lines, it cannot be decided with this measurement.
**Files:** `scripts/archive/analysis/line_glyph_reach.py`, `data/results/2026-10-07_line_glyph_reach/line_glyph_reach_run.txt`, FAKTA I59, I42, I51

### Short lines and label remnants: two measurements on the sign at the start

- **Extra sign on short lines:** a line of one word has it as often as longer ones (10 of 29, 34%; two words 27.1%, three 23.6%, 4 to 6 words 22.7%, 7 and more 24.1%); corrected, the original "1 of 29" was a measurement error. That labels do not have it (I34) still holds.
- **First sign of a label as a key to the rest:** does not hold. The remnants of labels under the same first sign are more similar to each other (+0.077, +7.8 deviations), but ordinary words in the place of labels the same (+0.088 to +0.136), it is about the construction of words. Match of the last two signs: manuscript +0.010 (0.1 deviations), planted rule +0.043 (6.0).

**Limits:** a key that changes the whole rest of the word beyond recognition the test does not see; 966 labels on 42 pages.
**Files:** `scripts/archive/analysis/label_first_glyph_key.py`, `data/results/2026-10-07_label_first_glyph_key/label_first_glyph_key_run.txt`, FAKTA I48

### Which wheel words stand elsewhere in the book, and where does `dairal` stand?

**Result:** Of 60 different wheel words 24 stand only here, 11 elsewhere at most five times and 25 are common. `dairal` opens neither a paragraph nor a page; at the start of a line it is most likely `airal` with an extra sign. The rare words of the wheel meet on pages with circles, not where `dairal` stands.
- **`dairal`:** four occurrences elsewhere (f66r.68, f67v1.27, f86v6.36, f115v.39), in ordinary text 3, of them 2 as first in the line (67%); `air` first in the line 0 of 64, `dair` 26 of 93 (28%).

**Limits:** no planted check; the cluster may say only "circle texts share a vocabulary", the correct null (another circle text of the book in the place of the wheel) is not measured; the probabilities are from a Poisson count.
**Files:** `scripts/archive/analysis/f57v_words.py`, `data/results/2026-10-08_f57v_words/f57v_words_run.txt`, `scripts/figures/theory_page_figures.py`, `data/results/2026-10-07_theory_page_figures/theory_page_figures_run.txt`, `scripts/figures/f57v_contained_words.py`, `data/results/2026-10-08_f57v_contained_words/f57v_contained_words_run.txt`, `images/teorie/f57v_kolo_stejna_slova.jpg`, `images/teorie/f57v_kolo_slova_v_slovech.jpg`, FAKTA I64, I65, I66

### Is the first quadrant of the third ring a write-up of a rewriting rule with two examples?

**Result:** **weak.** The two examples (`o d` `okeeod`, `l o` `lkeeol`) are the only ones on the wheel; the rule "marks dress the word after them" does not hold for any other group and is not visible in the text of the book. The reading as a write-up of a rule is thereby neither refuted nor confirmed.
- **On the wheel:** the whole frame (the word begins with the first mark and ends with both) fits 2 groups of 15, dealing gives 0.14 (0.51%); "it is not chance" holds only with a frame that takes both orders of marks and was tailored to both examples, with one order it is 25.17% and 9.29%. The word begins with the first mark in only 2 of 22 groups (dealing 1.64).
- **In the book:** words that begin with a glyph from their end are somewhat fewer in all six forms (2090 against 2204, −4.1 deviations in the text as it is written); `o…od` 21 against 28.8, `l…ol` 37 against 80.1.

**Limits:** one folio and two examples; the merging of `k`/`t` was added only after the first run (the canon since 19 Oct keeps `k` and `t` apart; the counts here rest on the merge and were not recounted), 2% is a share among pairs of frames, not a test with a null; a rule changing the word beyond recognition the counts do not see.
**Files:** `scripts/archive/analysis/f57v_rewrite_rule.py`, `data/results/2026-10-08_f57v_rewrite_rule/f57v_rewrite_rule_run.txt`, `images/znacky/f57v_dvojice_tvary.jpg`, FAKTA I68, I31, I37, I38, I45

### Are rings 1 and 3 read right to left?

- **Letters in words backwards:** does not hold. Of 48 words of both rings, 35 stand forward in the paragraph text and 4 backwards, a valid form 31 and 1; the glyph model prefers the forward reading for 43 words of 48 (+18.36 bits per word).
- **Order of items counter-clockwise:** weak. The seam clockwise around zero (−0.07 to +0.06), counter-clockwise −0.55 to −0.34, difference +0.37 to +0.48 (45 to 46 seams; with a new dealing in 1.4 to 3.5%), made by pairs across a group of marks. Text read backwards gives a difference like the wheel at most in 1.6% of samples, so the rings are not text written counter-clockwise.

**Result:** **no.** Letters in words backwards do not work (holds); the order of items counter-clockwise does not have the seam of the text; that the rings are not text read backwards holds, that they have the order clockwise is weak.
**Limits:** one folio, 48 words, 26 and 20 seams; the reversal is by glyphs; the seam clockwise is in absolute value under the median of the check; no independent review.
**Files:** `scripts/archive/analysis/f57v_reading_direction.py`, `data/results/2026-10-08_f57v_reading_direction/f57v_reading_direction_run.txt`, FAKTA I69, I67

### What does the sign before a line do with the text of the line on f66r and f49v?

**Result:** **weak.** The table "sign → what happens" from folios f66r (32 lines) and f49v (26 lines) does not come out: of 147 measures twelve came out under 5% (by chance about 7.4), one under 1% (by chance about 1.5) and the rarest (0.96%) does not survive multiplication by the number of measures.
- **Item of the fourth ring:** words ending with the item of their block number 16 against 27.7 after dealing (3.7%, two-sided 7.4%); partly it stands on `y` at the block `saly`, and wholly on the alignment from I70, which did not hold up (I79).
- **Lines of the same sign on f66r:** less similar than random ones, 50 pairs of words with the same core against 79.4 (1.3%); on f49v the other way round (70 against 42.8).

**Limits:** 32 and 26 lines, only seven signs on the folio have at least two lines; on f49v the column is a fixed row, so the dealing of signs there is not quite a fair null; no independent review.
**Files:** `scripts/archive/analysis/f66r_line_parts.py`, `data/results/2026-10-08_f66r_line_parts/f66r_line_parts_run.txt`, FAKTA I72, I70, I79

### Can the transitions in the text of the same scribe be found on the wheel?

**Result:** The groundwork (starts, cores and endings with counts and heat maps of transitions for hands 1, 2, 3 and 5, 86 pictures in `images/spojeni/`) is done; a diagonal in the row order in the transitions is not there. For the fourth ring the test does not see a planted rule even in half of the pairs (14.3%), so there it is open.

![Hand 1, seam and ending against the start of the next word](images/spojeni/mezi_r1_psan.png)

- **Seam on the diagonal:** for the seam of hand 1 in the row order 20.5% of the excess lies on the best diagonal, a random order gives 21.7%; fourth ring 7.7% against 8.6%. Of 64 combinations none is rarer than 11.8%.

**Limits:** hand 5 has only 476 words; the planted rule "four places farther" distinguishes the number at the row from a random order only from a fifth of the pairs (4.4%); no independent review.
**Files:** `scripts/figures/scribe_transitions.py`, `data/results/2026-10-08_scribe_transitions/scribe_transitions_run.txt`, `docs/pozorovani/spojeni_prechody.md`, `images/spojeni/`, FAKTA I74

### Are the wheel words written like paragraphs, like labels, or like the texts of pages with circles?

**Result:** **holds with a caveat.** The wheel words are built like the words of the book and are not written like the paragraphs of hands 1, 2, 3 and 5; from the texts of hand 4, that is, from what the book writes on pages with circles, they cannot be told apart, and the three rings read most often as its paragraphs. "Like labels" holds only for the nine inscriptions of the centre. The caveat: the test sees the shape of a word, not its role.
- **Paragraphs of hands 1, 2, 3, 5:** the wheel lies from the paragraphs 1.06 to 1.72 bits per word and none of 300 pieces lies that far; even with equally rare words 0.0% in all five forms.
- **Paragraphs of hand 4:** all 11 plain shares of the rings lie within their range, of the labels of hand 4 only 8 to 9; the whole wheel cannot be told from them (22.3 / 12.0 / 0.0 / 20.0 / 21.3%).

**Limits:** four readers and five forms read the same words, they are not independent confirmations; circles, rays and labels were written almost only by hand 4, so mainly the hand is read and the scribe cannot be distinguished from the section; that the wheel was written by hand 1 is from the header of the transcription and is not verified.
**Files:** `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/druh/` (`wheel_kind.py`, `b_not_words.py`, `c_kind.py`, `d_contrasts.py`, `e_rates.py`, `f_position.py`, `h_check.py`, `i_transliteration.py`, `j_rings.py` with printouts, `poznamky.txt`), `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/druh/oponent/`, `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/vysledek.json`, FAKTA I88

### What are the words that stand only on the wheel made of, and where on the wheel do they stand?

**Result:** **holds.** The words that are only on the wheel (24 of 60 different ones) do not differ in the order of glyphs from the words that the book writes once, and plaintext written sign by sign it is not. Weak: these words stand on rings 1 and 3 by the groups of marks, and it stands on reading `vs`, `yf` and `vo` as marks. The pair "plain form and encrypted form" did not come out: neighbouring words have none of the three tried steady relations.
- **Construction:** into the word formula fit 6 of 24 (0.250, median of paragraphs 0.250); the model of neighbouring glyphs 3.390 bits per step, the same or higher lie 11.9% of draws of paragraphs, 66.9% of labels, 32.2% of circles. Latin written sign by sign has 7.26 bits per step.
- **By groups of marks:** a word that the book does not have stands before a group 12 times of 21 (dealing 7.35; 0.5%), after it 9 times of 21 (24.6%); a pull to the marks with an odds ratio of 6 the test would see in 94.2%.

**Limits:** 24 words on one folio; the reading of the wheel enters the measures itself (`vs`, `yf`, `vo` as marks); the pair `okeeod` and `lkeeol` and a conversion changing length the test does not see.
**Files:** `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/stavba/` (`structure.py`, `places.py`, `pairs.py`, `line_edges.py`, `endings_at_edges.py`, `material.py`, `figure.py` with printouts, `poznamky.txt`), `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/stavba/oponent/`, `images/teorie/f57v_vlastni_slova_u_znacek.jpg`, FAKTA I89

### Is the word column of f66r Latin transcribed sign for letter?

**Result:** **no.** In seventeen languages no substitution gives 13 and more words of 15; in Castilian and Aragonese (the largest vocabularies, 51 and 33 thousand words) the column gives 13 of 15 (`dado tant ved fado orien tano gado vesito feno talc veran venta dadan`), by two substitutions that agree in almost nothing. Null: 0 of 19 in all languages, for Castilian 1 of 150 and for Aragonese 0 of 150. Check: 15 of 15.
**Limits:** only a one-to-one substitution, Old French is not in the corpus, the reading of the column according to the ZL transcription; the first run had a faulty solver, the numbers are from the corrected run.
**Files:** `scripts/archive/f66r_column_latin.py`, `data/results/2026-10-12_f66r_column_latin/f66r_column_latin_run.txt`, `scripts/archive/f66r_column_languages.py`, `data/results/2026-10-12_f66r_column_languages/f66r_column_languages_run.txt`, `data/results/2026-10-12_f66r_column_languages_ofr/f66r_column_languages_ofr_run.txt`, `data/results/2026-10-12_f66r_column_bignull_castilian/f66r_column_bignull_castilian_run.txt`, `data/results/2026-10-12_f66r_column_bignull_aragonese/f66r_column_bignull_aragonese_run.txt`, FAKTA I92

### Is the row an alphabet in order, and is the beak of ring 4 a setting?

**Result:** **no, in all three.**
- **The row as an alphabet in order:** the column at most 5 to 6 of 15, pieces of the wheel 2 to 8 (null 1 to 6, check 11 to 15); 9 words of the 15 of the column cannot be read through ring 4.
- **Beak `v` as a setting after a word:** the index of coincidence of the manuscript is at null (f66r 0.090 to 0.124 against 0.086 to 0.135; hand 1 0.079 to 0.114 against 0.078 to 0.121), check 0.15 to 0.24.
- **`v` and `vo` point to ring 1:** a whole item covers 3.4% of the words of the folio, the edges 37%, other circles of the book give a median of 5.4% and 41%.

**Limits:** only the `v` of ring 4 was set; swapping `v` and `vo` is indistinguishable without plaintext.
**Files:** `scripts/archive/f66r_wheel_alphabet.py`, `data/results/2026-10-12_f66r_wheel_alphabet/f66r_wheel_alphabet_run.txt`, `scripts/archive/analysis/f57v_index_setting.py`, `data/results/2026-10-12_f57v_index_setting/f57v_index_setting_run.txt`, `data/results/2026-10-12_f57v_index_setting_34/f57v_index_setting_34_run.txt`, FAKTA I93

### Are the pairs of marks a substitution that can be seen in the vocabulary?

**Result:** The pairs from the wheel are of two kinds and the strongest complementary pairs are not from the wheel. At the front `o d` (3rd of 153, from −7.0) and `o k` (8th, −4.8) do not meet on the remainders, `l o` (+5.5) and `y f` (+5.8) alternate; at the back `l m` (+15.9) and `o d` (+15.0) alternate most strongly (`dal`/`dam` 84×). Most complementary in the book: `o`/`q` at the front (−17.7) and `y` against `n`, `r`, `l`, `m` at the back (−32 to −15).
**Limits:** the measure does not distinguish a replacement from the construction of a word.
**Files:** `scripts/archive/analysis/mark_pairs_inverse.py`, `data/results/2026-10-12_mark_pairs_inverse/mark_pairs_inverse_run.txt`, FAKTA I94

### Does a quadrant of the wheel go forward along the line?

**Result:** **weakly yes,** but it is the place in the line, not a state: of the steps where the class changes, 53.4% go forward (null 50.0 ± 0.3%, from +11; hand 1 56%, hand 2 52.5%, hand 3 53%), against a null holding the seam from +13.5, check 92%. With a null holding the place in the line the tilt disappears (from −2.0 to +0.9), the class of a word depends on its place in the line, not on the words before it.
**Limits:** the classes are rough; from the habit of a hand when filling a line the measure does not distinguish it.
**Files:** `scripts/archive/analysis/quarter_walk.py`, `data/results/2026-10-12_quarter_walk/quarter_walk_run.txt`, `scripts/archive/analysis/quarter_walk_position.py`, `data/results/2026-10-12_quarter_walk_position/quarter_walk_position_run.txt`, FAKTA I95

### Does the count of `e` and the loop of the gallows also go with the place in the line?

**Result:** **count of `e` no, loop yes.** The count of `e` along the line hardly falls (1.42 → 1.37, from +2.2). The share of two loops rises from 30% at the second word to 44 to 45% at the end (from −9.9), in all hands; the check, only `k` against `t`, holds (`t` 27% → 38%, from −8.9). The choice `k`/`t` thus goes with the place of the word in the line, independently of the class of the word.
**Limits:** the measure is a slope over places, not the shape of a row; a wheel clicked per word it does not distinguish from the habit of a hand.
**Files:** `scripts/archive/analysis/line_position_profile.py`, `data/results/2026-10-12_line_position_profile/line_position_profile_run.txt`, FAKTA I96

### Are the words on the rings of the wheel a language transcribed sign for letter?

**Result:** **no.** Ring 3 and ring 4 with the centre do not give 14 of 17 in any language and reading (80 combinations). Ring 1, second half, 14 short words: 11 to 13 of 14 in several languages, but a null gives it in 2 to 8 sets of 10.
**Files:** `scripts/archive/f66r_wheel_languages.py`, `data/results/2026-10-12_f66r_wheel_languages/f66r_wheel_languages_run.txt`, `data/results/2026-10-12_f66r_wheel_languages_ofr/f66r_wheel_languages_ofr_run.txt`, FAKTA I98

### Are the eight inscriptions in the centre of the wheel a language transcribed sign for letter?

**Result:** **no.** In none of the 60 combinations language × reading does a substitution give 6 of 8; null 0 of 100 in 49 combinations, at most 15 of 100; check 10 of 10 everywhere. The f66r column under the reading "family `a` one sign" gives 12 of 15 in all languages, but only short words from the edges fit, not words with `k`, `t`, `e`: it is not a language, it is the length of words after that reading.
**Files:** `scripts/archive/analysis/f57v_centre_languages.py`, `data/results/2026-10-12_f57v_centre_languages/f57v_centre_languages_run.txt`, `data/results/2026-10-12_f66r_wheel_languages_ofr/f66r_wheel_languages_ofr_run.txt`, FAKTA I97

### Is the extra letter at the start of a line the same as the last sign of the word before?

**Result:** **partly.** The seam on the extra pairs saves 0.24 bits (A) and 0.36 (B), null −0.11 and −0.09, ceiling 0.51 and 0.62. After the extra letter `q` never stands (after `-y` inside a line in 33%). On f49v the sign before the line does not predict the first sign (−0.13, null −0.12), on f76r weakly (0.08, null −0.6).
**Files:** `scripts/archive/analysis/line_start_seam.py`, `data/results/2026-10-12_line_start_seam/line_start_seam_run.txt`, FAKTA I99

### Does some setting of the wheel make the word next to a sign by that sign?

**Result:** **no.** Of 825 consistent theories the best has on the folios and the wheel from +3.2 to +3.8 (hits 3 of 19, 1 of 5, 4 of 25, 4 of 15), that is, chance. The book gives up to from +12, but against a wheel with shuffled items only +1.3 to +3.0: the hits are made by the table of the extra letter (E14).
**Limits:** the space of theories is degenerate, 76 theories have on the check from ≥ 3.
**Files:** `scripts/archive/wheel_pair_solver.py`, `data/results/2026-10-12_wheel_pair_solver/wheel_pair_solver_run.txt`, `scripts/archive/wheel_pair_solver_null.py`, `data/results/2026-10-12_wheel_pair_solver_null/wheel_pair_solver_null_run.txt`, FAKTA I100

### Is the transition graph of the centre a step of a machine, and is the word an output of the transition, or of the state?

**Result:** **no.** The kinds of steps differ from the null by 1 to 2 points. Class 0.19 to 0.24 bits, seam 0.11 to 0.23, class + seam 0.28 to 0.46; the class of the word before adds nothing above the seam. The word is an output of the state and the last sign of the word before, not of the transition. `t` grows with the place in the line (0.29 → 0.39), with the place in the run of a class it does not.
**Files:** `scripts/archive/analysis/quarter_graph_walk.py`, `data/results/2026-10-12_quarter_graph_walk/quarter_graph_walk_run.txt`, FAKTA I101

### Is some text on the side only a language transcribed sign for letter, without a cipher?

**Result:** **no.** Of 126 units with 60 and more glyphs, the difference of the share against a shuffled unit has a median of 0.20 (check with a language under a key 0.42); 5 units have 0.35 and more, all up to 181 glyphs, all 22 above 300 glyphs up to 0.29. The winning language is the largest vocabulary, not a language.
**Limits:** on pieces under 120 glyphs the test does not distinguish a language from noise even for the check.
**Files:** `scripts/archive/substitution_climb.py`, `data/results/2026-10-12_substitution_climb/substitution_climb_run.txt`, `scripts/language_model.py`, FAKTA I102

### Do the repeated words of a state hold, and which features of a word are the key and which the content?

**Result:** The repeated words hold to a state almost only by the seam: whole state 0.193 against null 0.172 (from +11.6), only the end of the word before 0.464 against 0.420 (from +16.4), only the quadrant 0.385 against 0.371. The key is the start and the gallows (first glyph 0.194 bits with the end of the word before), the content rather the end; least bound are the last glyph (0.009), the count of `e` (0.006) and the ending (0.023).
**Files:** `scripts/archive/analysis/state_key_content.py`, `data/results/2026-10-12_state_key_content/state_key_content_run.txt`, `data/results/2026-10-12_state_key_content_normalized/state_key_content_normalized_run.txt`, FAKTA I103

### Does the sign before a line on f49v, f76r and f66r say anything about the whole line?

**Result:** **no.** f49v (20 lines): share of words with `e` p 0.014, endings p 0.028, others nothing; f76r and f66r nothing. Two values under 0.05 of twelve tests are chance.
**Files:** `scripts/archive/analysis/leaf_sign_line.py`, `data/results/2026-10-12_leaf_sign_line/leaf_sign_line_run.txt`, FAKTA I104

### Does some glyph behave like a space?

**Result:** **the prediction did not come out.** The prediction that the space interrupts memory most did not come out. Across a space the glyph after it keeps 5.8% of its entropy, across `a` 2.2%, `sh` 3.4%, `t` 3.7%, `k` 4.3%, `p` 5.4%, `ch` 5.6%; `o`, `d`, `y`, `s`, `e` carry memory (10 to 37%).
**Limits:** the measure does not distinguish a hidden boundary from the construction of a word.
**Files:** `scripts/archive/analysis/hidden_space.py`, `data/results/2026-10-12_hidden_space/hidden_space_run.txt`, `data/results/2026-10-12_hidden_space_normalized/hidden_space_normalized_run.txt`, FAKTA I105

### Is the gallows in a bench `e` + gallows + `e`?

**Result:** **fits a compound.** Place in the line: E at the front 0.459 (z −12.6), G at the back 0.532 (z +13.2), B between 0.489 (z −1.9). B equally far from E as from G (0.22 and 0.22). A gallows in a bench drifts like a bare one (0.42 → 0.53 against 0.30 → 0.42). Three quarters of the occurrences have in the book a twin with a bare gallows (`chckhy` ↔ `chky`).
**Limits:** the writing hardly puts `e` before a gallows, `eke` cannot be verified this way.
**Files:** `scripts/archive/analysis/bench_gallows_as_e.py`, `data/results/2026-10-12_bench_gallows_as_e/bench_gallows_as_e_run.txt`, FAKTA I106

### Are the benches `ch` and `sh` runs of `e`?

**Result:** `ch` → `ee` twin for 253 types of 2,412, `ch` → `e` 394; `sh` → `ee` 156 of 3,934, `sh` → `eye` 0 of 1,072. Place in the line E 0.489, C 0.506, S 0.431 (z −9.0). `ch` behaves like `ee` or `e`; `sh` like `ee` or `e` with something extra that pulls the word towards the start of the line; what is written into the bench `sh` cannot be determined from the text.
**Files:** `scripts/archive/analysis/benches_as_e.py`, `data/results/2026-10-12_benches_as_e/benches_as_e_run.txt`, FAKTA I107

### Does the unbound part of a word carry a language, one letter per word?

**Result:** **no.** In all 16 streams the bits after the best substitution equal the shuffled stream (difference up to 0.05; hand 1 last glyph 3.30 against 3.29), the vocabulary share 2 to 8 points above the shuffled. Groups by first sign (30 streams): at most by 0.08; the only large difference (0.58 against 0.10, lines in `q`) is an artefact of Roman numerals in the vocabulary `frm`.
**Files:** `scripts/archive/content_stream_climb.py`, `data/results/2026-10-12_content_stream_climb/content_stream_climb_run.txt`, `data/results/2026-10-12_content_stream_climb/2026-10-12_content_stream_climb_skupiny/content_stream_climb_skupiny_run.txt`, FAKTA I108

### Does the row as an alphabet in order with some turning read folio f66r?

**Result:** **no.** Of 7,040 hypotheses the best on f66r is 3.80 bits (+6.4 sd above the median of the field 5.41), "static, ending only, Italian alphabet from 18 backwards"; all 15 best are static and from endings, no turning. Hand 1 3.76 bits. A language would have 3.0 to 3.3 bits; it is a renaming of the endings `y`/`dy`.
**Files:** `scripts/archive/wheel_brute.py`, `data/results/2026-10-12_wheel_brute/wheel_brute_run.txt`, `data/results/2026-10-12_wheel_brute_ruka1/wheel_brute_ruka1_run.txt`, FAKTA I109

### Does the content of words in order along the line have a construction, without a language?

**Result:** **yes, small and robust.** Above a null holding the seam and the place, distance 1, hands 1/2/3: loops × count of `e` 0.042/0.038/0.050 bits (from +12/+10/+17), ending 0.029/0.051/0.038, core 0.030/0.047/0.046. The coupling flat up to four words in hand 1, two words and then nothing in hands 2 and 3.
**Limits:** a null for all hands together mixes the hands, so the numbers by hand hold; the colour of a line from this null turned out in I112 to be the colour of a page.
**Files:** `scripts/archive/analysis/content_sequence_mi.py`, `data/results/2026-10-12_content_sequence_mi/content_sequence_mi_run.txt`, `scripts/archive/analysis/content_distance_profile.py`, `data/results/2026-10-12_content_distance_profile/content_distance_profile_run.txt`, FAKTA I110

### Is bare `c` a transcription of `e`?

**Result:** **`c` is not `e` in the place of `e`, it is a begun bench.** Bare `c`: 110 occurrences, 48% at the start of a word, 64% right before `t` (37%) or `k` (27%). Closest is the profile of `cth` (0.32), `e` is far (0.65, sample of `e` against `e` 0.07 ± 0.02, from +39). It is the first stroke of a bench without the second stroke.
**Files:** `scripts/archive/analysis/bare_c_as_e.py`, `data/results/2026-10-12_bare_c_as_e/bare_c_as_e_run.txt`, FAKTA I111

### Where does the colour of a line come from: from the line, or from the page?

**Result:** **the colour is the page's.** Page R² 0.22 / 0.26 / 0.27 (loops / `e` / A) against null 0.06; paragraph 0.23 / 0.27 / 0.28. The line above it correlates r +0.25 / +0.30 / +0.30, after subtracting the page mean r +0.04 / +0.05 (z +2) remains. The setting changes by pages, not by lines.
**Files:** `scripts/archive/analysis/line_colour_sources.py`, `data/results/2026-10-12_line_colour_sources/line_colour_sources_run.txt`, FAKTA I112

## Experiments with machines and wheels

Aids built after f57v and the columns, and what they write.

### Are the hooks of the fourth ring, which the transcription reads r and s, one form?

**Result:** **one form; the reading `r`/`s` was not decided by the sheet.** Four blind readers on a sheet of 24 signs agreed on all 24: all six hooks of the fourth ring (including the three read `s`: 24°, 137°, 282°) have a tail; `r` with a known reading 9 of 10 a tail, `s` 7 of 8 a bowl. For I70 one form is enough: with a uniform reading 7 words of 15 fit, read as `r` in 0.28% of shufflings, as `s` in 0.76%.
**Limits:** the readers are runs of one model and the feature was given to them by the author; the bowl may be a way of joining, a freestanding bowl is one.

![The sheet the readers got: 24 signs of the wheel in random order](images/teorie/f57v_hacky_naslepo.jpg)

**Files:** `scripts/archive/analysis/f57v_hook_shapes.py`, `data/f57v_hook_shapes_raters.tsv`, `data/results/2026-10-08_f57v_hook_shapes/f57v_hook_shapes_run.txt`, FAKTA I79

### Are the lines of f66r variants of one sentence and why do they have the same number of words?

**Result:** **weak.** Words in the same place of two lines are more similar than in shuffled lines by 0.2 to 1.2% (cautious cut 11.0%), but f66r is among the pages 27th to 70th of 90 in this. The variance of the number of words in 27 full lines is 0.73 to 1.00 of what a new filling gives (so much or less in 16.5 to 55.7%): the same number of words is given by the width of the line. Lines at the same word of the column are not more similar than at different words (difference −0.052 to +0.011).
**Files:** `scripts/archive/analysis/f66r_lines_alike.py`, `data/results/2026-10-08_f66r_lines_alike/f66r_lines_alike_run.txt`, FAKTA I78

### What do the columns of f66r say about each other, without the lines of text?

**Result:** **weak.** The signs are not variants of a word and the column is not running text; three traces:
- **Variants (14):** forms that are a word of the book, 19 (dealing 17.1; 31.9%); nothing.
- **Running text (15):** the seam between words one under another −2.27 (shuffled −1.02; 71.8%); nothing.
- **Number of signs (16):** all seven words with the template (consonant, `a`/`o`, `r`/`l`, consonant) have exactly two signs; two signs are had by 9 words of 15, with dealing 0.56%.
- **Signs as glyphs of the word (17):** the last glyph of the word is among its signs for 5 of 15 (dealing 2.5; 5.2%), all five have the template (0.4%); four of the five are I25, new is `saly`.
- **Words from the wheel (18):** three words of 15 (`saiin`, `saly`, `dary`) written by the items of the wheel, expected 0.68 (1.76%).
**Limits:** fifteen words and 34 signs; the template and "last glyph among the signs" selected after looking.
**Files:** `scripts/archive/analysis/f66r_column_alone.py`, `data/results/2026-10-08_f66r_column_alone/f66r_column_alone_run.txt`, FAKTA I77

### Does anything happen in the text of the same scribe with the pairs of marks from the wheel?

**Result:** **weak.** The text does nothing with the pairs from the wheel that it would not do with other pairs of similar signs, except that both signs stand in words next to each other (`ol`, `ok`, `od`, `ar`): level 0.74 to 0.79 for hand 1 (p 0.004 to 0.036), 0.74 to 0.77 for hand 2, whole text 0.68 to 0.76. The written order does not differ from the reversed one (p 0.17 to 0.85); the difference of hand 1 against hands 2 and 3 the test does not distinguish.
**Limits:** substitution and dressing were not seen by the check at realistic strength for the wheel; there are ten measurable pairs.
**Files:** `scripts/archive/analysis/mark_pairs_in_text.py`, `data/results/2026-10-08_mark_pairs_in_text/mark_pairs_in_text_run.txt`, `data/results/2026-10-08_mark_pairs_in_text/mark_pairs_in_text_run_first.txt`, `docs/pozorovani/spojeni_dvojice.md`, FAKTA I76

### Does a step along the fourth ring say the seam of hand 1, and does it stand on how the ring is read?

**Result:** **a weak trace.** The trace stands on a single word of the ring: `teodar` stands two places after `y`. When the word of the ring gives its first glyph, shuffled rings come out the same or better in 0.75% (hooks as in the transcription) and 2.25% (as `r`); without that rule 15.30 and 22.45%. Hands 2 and 3: 15.7 to 63.0%.
**Limits:** it is one cell of the family I75, the wheel is one; the check sees a step from 4.2% of seams, hand 1 has 4.0%.
**Files:** `scripts/archive/analysis/wheel_ring4_step.py`, `data/results/2026-10-08_wheel_ring4_step/wheel_ring4_step_run.txt`, `data/results/2026-10-08_wheel_ring4_step/wheel_ring4_step_run_first.txt`, FAKTA I81

### Are the seam row and the fourth ring turned against each other?

**Result:** Of 90 cells two are under 5% (by chance 4.5), the smallest 3.0%; hand 1 does not stand out in any part. A steady turn the test sees from 10 to 20% of words, a step per word from 10%, a state from the first sign of the line from 5%. Below a tenth of the words it remains open.
**Files:** `scripts/archive/analysis/wheel_two_rings.py`, `data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run.txt`, `data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run_first.txt`, `scripts/archive/analysis/wheel_two_rings_hooks.py`, `data/results/2026-10-08_wheel_two_rings_hooks/wheel_two_rings_hooks_run.txt`, `docs/pozorovani/spojeni_dva_prstence.md`, FAKTA I80

### Is the seam a turn of the rings of a real wheel?

**Result:** The seam on the real wheel does not come out better than on a wheel with dealt signs: rare cells 61 of 1,050, shuffled wheels 51.4 on average. A single trace for hand 1: the fourth ring every other place, 908 hits against 582.8 expected on 7,396 seams (shuffled wheels 1.7 to 2.4%), but it stands on the rule "the word of the ring gives the first glyph" (of single signs 17.7 to 35.7%).
**Limits:** traces selected after looking; the test sees two rings against each other only from 37% of words (narrowed in I80); the wheel is one.
**Files:** `scripts/archive/wheel_rotation_search.py`, `data/results/2026-10-08_wheel_rotation_search/wheel_rotation_search_run.txt`, `data/results/2026-10-08_wheel_rotation_search_within/wheel_rotation_search_within_run.txt`, `docs/pozorovani/spojeni_otaceni.md`, FAKTA I75

### Where in the paragraphs of f66r and f49v do the numbered signs stand and what stands at the second lines?

**Result:** **weak.** Signs 169 and 172 stand at the second lines of paragraphs that begin with `t`, but 195 does not stand there: with all three two of three (5.65%), without 195 two of two (2.02%). Lines in `sair` are on the folio all three second lines of paragraphs 1, 4 and 5 (0.20%), in the book outside f66r one second line of 735 (0.14%). The paragraphs are not the same sentence in variants (0.223 against 0.214; 19.2%).
**Limits:** three numbered signs and five paragraphs, features selected after looking.
**Files:** `scripts/archive/analysis/f66r_paragraphs.py`, `data/results/2026-10-08_f66r_paragraphs/f66r_paragraphs_run.txt`, FAKTA I82

### Is the sign of the f66r column a count or an angle on the wheel?

**Result:** **weak.** A single trace at the edge: counted from the end of the first ring, three words of the column of 13 fall on a similar item (`saiin` on `saiin`, `qokal` on `qokar`, `ykeol` on `shkeal`; dealing 0.97%), over all 27 numbers 3.6%; with items according to the transcription 2.5%, the named words disappear. On f49v nothing (1 line of 17, 85.9%). Angle (21) nothing: 0.368 against 0.345 (23.4%). The same sign does not give the same word, it is not a function "sign → word".
**Limits:** thirteen words, a second table and theory 21 added after looking.
**Files:** `scripts/archive/analysis/f66r_counting.py`, `data/results/2026-10-08_f66r_counting/f66r_counting_run.txt`, FAKTA I83

### Are the words of the f66r column closer to what is written on the wheel than equally rare words of the book?

**Result:** **holds with a caveat.** Average resemblance of the column 0.757 against 0.634 for equally rare words of the book (0.03% of drawn columns), but it is carried by three words written wholly on the wheel (`saiin`, `saly`, `dary`) and their siblings; eight words outside the families and `saiin` are not closer to the wheel (0.669 against 0.640; 26.00%). Whole items only 1.46%, the fourth ring alone 1.23%.
**Limits:** there is no check with a known answer; which word of a family to keep was chosen after the first table.
**Files:** `scripts/archive/analysis/f66r_words_from_wheel.py`, `data/results/2026-10-08_f66r_words_from_wheel/f66r_words_from_wheel_run.txt`, `data/results/2026-10-08_f66r_words_from_wheel/f66r_words_from_wheel_run_first.txt`, FAKTA I84

### Is the word column of f66r close precisely to the wheel of f57v, and does the order of the items on the wheel matter?

**Result:** The wheel of f57v is first of 26 circle texts (0.122 above the words for comparison; second f73v 0.074), but with whole items ninth and from the wheel's own words nothing (0.019; 29.72%). The order matters (shuffled rings 0.683 against 0.757; 0.2%), it is carried by `sa` `l` `y` at the start of the first ring (`saly` 0.6%, after counting fifteen words about 2.7%). The gaps between `sa`, `l`, `y` do not decide the reading of that place.
**Limits:** it holds only with our reading of that place as three items; if `saly` is one word, the test of the order says nothing about it.

![Join of the first ring: saiin, the line of the start, the mark v, saly and soeos](images/teorie/f57v_zacatek_prvniho_prstence.jpg)

**Files:** `scripts/archive/analysis/f66r_words_from_circles.py`, `data/results/2026-10-08_f66r_words_from_circles/f66r_words_from_circles_run.txt`, `scripts/archive/analysis/f57v_ring1_start.py`, `data/results/2026-10-08_f57v_ring1_start/f57v_ring1_start_run.txt`, `scripts/archive/analysis/f57v_ring1_gaps.py`, `data/results/2026-10-08_f57v_ring1_gaps/f57v_ring1_gaps_run.txt`, FAKTA I85

### Are the words of the f66r column words from the edges of lines?

**Result:** **the measurement holds, it is not a finding (it is the known A28).** Words of the template shape stand last in the line in 51.1% of occurrences (93 of 182), but three quarters end in `-ry` or `-ly` and other words with these endings stand there in 47.1%; against words with the same last two glyphs the template adds nothing (51.4% against 51.7%). The column as a whole 14.5%, 69% of occurrences are in the middle of a line; words of the wheel do not stand at the edges (9.1% against 12.8%).
**Files:** `scripts/archive/analysis/f66r_column_line_edges.py`, `data/results/2026-10-08_f66r_column_line_edges/f66r_column_line_edges_run.txt`, FAKTA I86

### Do the marks in groups stand apart as items, or as letters of a word?

**Result:** **between the two, closer to items.** On the unrolled rings 1 and 3 the gap between two marks of a group in the first ring is a median 26.9 points, inside words 7.1, between a mark and a word 41.4 and between two words 38.9; nine pairs of marks of ten lie under the median of pairs of words. Groups of marks are thus groups on the scan, closer to each other than other items and farther than the letters of a word; the third ring has three pairs (25.2) and says nothing alone. The exceptions `l g` (3.9) and `f o` (6.3) do not hold: the small number is made by the lower stroke and the loop, between the bodies of the signs it is 19 to 48 points.

**Limits:** the fourth ring is left out, there are only ten and three pairs of marks and the measure mostly just repeats the table of angles of the items (26.9 against 27.0).

**Files:** `scripts/archive/analysis/f57v_mark_gaps.py`, `data/results/2026-10-07_f57v_mark_gaps/f57v_mark_gaps_run.txt`, `scripts/archive/analysis/f57v_ring1_gaps.py`, I87

### Ciphers over a row of seventeen marks (M8 to M11)

**Result:** **fails.** Four ciphers (a wheel with four stops, a sliding strip, a wheel with a pointer, a 17 × 17 table) write in speech order (word linkage 0.42 to 0.92), a word of two letters gives at most 1,156 different words and the spelling comes out at over twice the input. Only the strip at the first sign of the line half fits.

**Files:** `scripts/archive/cipher_marks.py`, `scripts/archive/mark_figures.py`, `data/results/2026-10-03_cipher_marks/cipher_marks_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (M8 to M11)

### Is f57v a literal sketch of discs? (F1 to F3)

**Result:** **does not hold as an aid for text.** The items "marks + word" have no rule, seven of sixteen marks of the row hardly occur in the text, the empty bands are bare parchment and F1 reads only 55% of signs, F2 is not unambiguous, F3 covers six pairs. In favour of a sketch speak the circles from one puncture after the same step (equally regular are 1% of random sets of radii) and the row four times, each repetition above one figure.

**Files:** `scripts/archive/analysis/f57v_device.py`, `data/results/2026-10-03_f57v_device/f57v_device_run.txt`, `docs/pozorovani/f57v_nakres_kotoucu.md`, `docs/archiv/hypotezy_agenti/mechanismus.md` (F1 to F3)

### A wheel built exactly after f57v and a family of machines over it (trial run)

![A wheel built after f57v: what is at which angle and what turns](images/znacky/f57v_kolo.svg)

**Result:** Of 240 interpretations (13 wheels, 9,912 runs) almost none can be read back (median 5%, at least 80% only one, which reads the row of marks itself) and the real wheel does not do better than the control ones: the sieve best interpretation 2.64 against control ones 2.44 to 4.02. Under the seventeen marks there stand in the first ring only 10 to 13 different things. The order of the quadrants by the hands of the figures (1 → 4 → 3 → 2) came out among 24 orders in places 1, 13, 22, 5, 23, 12, 7, 6; marks as coordinates find at most 3 words of 20, the checks the same or more; the column from f49v as a schedule 113 interpretations of 1,970 under five percent.

**Limits:** 240 interpretations of 66 million were tried, the sieve is eight rough numbers on 2,000 words.

**Files:** `scripts/archive/f57v_wheel.py`, `scripts/archive/analysis/f57v_wheels.py`, `data/results/2026-10-05_f57v_wheels/f57v_wheels_run.txt`, `data/results/2026-10-05_f57v_wheels/f57v_wheels.tsv`, `docs/pozorovani/f57v_kola.md`, I32

### An aid after the wheel theory on a short text (quick experiment)

**Result:** The turning of the wheels cuts word linkage ten to twenty times (standing wheels 0.40 to 0.50 for syllables and 0.05 to 0.10 for words, turning 0.015 to 0.038 and 0.004 to 0.011) and the text can be read back; to the level of the manuscript (0.005) only the unit word gets, the syllable stays three to eight times above it. The aid does not make the seam (0.00 to 0.01 against 0.24) and neither the tie of a word ending to the core of the next one (−0.07 to +0.02 against 0.08). A wheel of 68 cells is small for the text (68 different words, 5.9 bits against 8.9, a third to three fifths go back). Into the range B the aid lands 10 to 21 measures of 36, an equally large piece of the manuscript 34 to 35.

One sentence, Latin, unit syllable, own cell:

```
in:  cae sar bel lum gal li cum i c iu li cae sa ris
out: dtam lo sar qo sain qol ain dar daiiin ypchedy okar lkeey tedy yteedy
```

**Limits:** one construction of the wheel of many possible, the division into syllables is rough and at 3,500 words even a piece of the manuscript holds only 18 to 27 measures of 36.

**Files:** `scripts/archive/wheel_device_trial.py`, `data/results/2026-10-06_wheel_device_trial/wheel_device_trial_run.txt`, I39

### An aid with step 2: the start of a word by setting

**Result:** With step 2 (a table of 261 cells "last sign of the word × first sign of the rest → start", copied from form B) the aid has the seam (fixed rule 0.43, loosely 0.14, manuscript 0.24), speech order stays hidden (linkage loosely 0.000 to 0.018) and the text can be read back from 98 to 99%. But the seam is inserted by the table from the manuscript, so it proves nothing; the tie of a word ending to the core of the next did not appear (only with standing wheels 0.075, manuscript 0.082). The vocabulary is too flat (ten most common words 11 to 16% against 23%). Closest is the syllable with wheels little and step 2 loosely, 16 to 18 measures of 36 (manuscript 34 to 36), but the check with standing wheels has 17 to 18.

**Limits:** one construction of many; the table sees only the first sign of the rest. No review.

**Files:** `scripts/archive/wheel_device_step2.py`, `data/results/2026-10-06_wheel_device_step2/wheel_device_step2_run.txt`, I40

### Can the aid be cracked from its own output? (the first cracker)

**Result:** **did not crack it.** The cracker, which gets only the written lines and lays the remainders on the wheel by frequencies, did not crack the aid with step 2: linkage after "decryption" is the same as before it (Latin, syllable, wheels fully 208 → 190 thousandths of a bit) and it reads correctly 2 to 13% of the text (6%, 2%, 3%, 13%, 7%, 6% in six variants). The fault is in the measure: the true wheel gives 8.005 bits, the false one found 7.91, so the false one is "better" than the truth; for the remainder there are in the median 9 turns and 55% is seen only once. The check on shuffled text is clean (2 to 10 thousandths of a bit). Frequencies alone do not determine the wheel, one must search by word linkage (1,067 against 208).

**Limits:** one cracker, one measure, 12,000 words. It passed the eighth review.

**Files:** `scripts/archive/wheel_device_solver.py`, `data/results/2026-10-06_wheel_device_solver/wheel_device_solver_run.txt`, I41

### Would more text be enough for the first cracker?

**Result:** **it would not.** With wheels turned fully more text (12 to 96 thousand words) does not help the first cracker (4 to 6%, cracker 8.56 against the true wheel 8.27 bits at 96 thousand, so the search already fails); with wheels turned little it helps slowly (11 → 21%, linkage of the read units 517 against 474 thousandths of a bit). The evidence per word does not grow with the length of the text (median 7 to 8 turns per remainder). With this cracker it cannot be said how much text would be enough.

**Limits:** one cracker, one language, one dealing. No review.

**Files:** `scripts/archive/wheel_device_solver_scale.py`, `data/results/2026-10-07_wheel_device_solver_scale/wheel_device_solver_scale_run.txt`, I49

### The second cracker: can the aid be cracked from linkage?

**Result:** **partly.** The cracker with a measure on the linkage of neighbouring units reads on unseen lines 35 to 90% of words (Latin little 64.8%, fully 90.4%; Italian little 35.4%, fully 80.1%), but only with a known quarter of the page and around 48 thousand words; at 12 thousand and without the quarter 0.0 to 5.5%. The measure is fine (the wheel can be recognized from linkage, not from frequencies), the search is what stalls; the checks passed. The result is fragile. For the manuscript at 24 thousand words: 27 and 48% for wheels little, 1 to 2% for wheels fully, without the quarter 2%; running it makes no sense.

**Limits:** syllables, our aid with a known rule, parameters chosen with a view of the truth. No review.

**Files:** `scripts/archive/wheel_device_solver2.py`, `data/results/2026-10-07_wheel_device_solver2/wheel_device_solver2_run.txt`, [report](docs/pozorovani/lamac_kola_2.md), I54

### The third cracker: the page shift as another unknown

**Result:** **partly, and unreliably.** The settings of the pages can be found and then the cracker reads without knowing the quarter the same as with it (64.8%, 80.1%, 35.4% at 48 thousand words), but only in 4 cases of 12 and with a random division of lines in one run of four. The same case gives with three divisions of lines 64.8%, 8.1% and 2.4%; a spread of 21 to 62 points (holds retroactively for the second cracker too). The weighted measure did not help. For the manuscript at 24 thousand words only Latin little, 27%; running it makes no sense.

**Limits:** the variance only over the division of lines, the aid is ours with a known rule. No review.

**Files:** `scripts/archive/wheel_device_solver3.py`, `data/results/2026-10-07_wheel_device_solver3/wheel_device_solver3_run.txt`, [report](docs/pozorovani/lamac_kola_3.md), I58

### Does a state change what follows a word? Layers of the theory singly and inside a sheet

**Result:** The single layers for hands 2 and 3 fail: the table by the sign at the start of the line reliably (manuscript −1.4 to +0.8 deviations, a planted table would give 7.6 to 9.9), by the place in the line (+1.4 to +4.7, planted 7.9 to 13.9) and by the sheet (+1.3 to +5.8, planted 4.7 to 5.8) weakly; the seam is not (+0.3 to +3.3). Both wheels at once remain open: a table changed by sheet and seam at once is blind in the test across a whole hand (−1.2) and inside a sheet the test sees it only weakly (+2.2 to +3.7, manuscript +0.1 to +2.1). For hand 1 the test decides almost nothing; the largest number is the line start +3.6 (after cleaning +1.1), a trace, not a finding.

**Limits:** the state is a class of the sign (the four most common and the others), null words only up to a quarter, one dealing of each planted table. After the review of 7 Oct.

**Files:** `scripts/archive/analysis/state_kinds.py`, `data/results/2026-10-06_state_kinds/state_kinds_run.txt`, I42

### How much text would a test of both wheels at once need?

**Result:** For a table by sheet and seam the test would need each sheet to carry at least twice as many words (without null words) and four times as many with a quarter of nulls, with a table that changes wholly with every sheet (19 sheets without nulls: 1× +2.6 and +0.7, 8× +18.6 and +28.7). What decides is the number of words per one setting of the wheel, not the length of the book, so more text does not help. A wheel of four positions at today's length: six dealings +5.0 / +5.5 / +7.3 / +5.4 / +5.1 / +2.8, so the test recognizes it mostly, not every time (corrected against I50).

**Limits:** longer text is the same schedule several times in a row, the numbers between two dealings fluctuate by up to a half. No review.

**Files:** `scripts/archive/analysis/state_kinds_size.py`, `data/results/2026-10-07_state_kinds_size/state_kinds_size_run.txt`, I53

### Is the page wheel some simple division of pages?

**Result:** **fails weakly.** For hands 2 and 3 none of the tried divisions (page by two and four, recto and verso, sheet by two and four, quire, kind of page, hand, sheet) stands out above 16 random divisions into four groups (manuscript up to +1.7, random −1.6 to +1.9); a wheel of four positions that would change the whole table thereby fails. Check of power: without nulls the test recognizes a wheel of five and nine positions; for nineteen sheets (+2.2 to +3.7), a wheel with part of the text and hand 1 it has no power.

**Limits:** a wrong division gave on a planted wheel up to +3.9, the measure fluctuates around ±1. After the review of 7 Oct. (finding 6).

**Files:** `scripts/archive/analysis/state_groups.py`, `data/results/2026-10-07_state_groups/state_groups_run.txt`, `scripts/archive/analysis/state_groups_power.py`, `data/results/2026-10-07_state_groups_power/state_groups_power_run.txt`, `scripts/archive/analysis/state_groups_power2.py`, `data/results/2026-10-07_state_groups_power2/state_groups_power2_run.txt`, I50

### Can the division of sheets be found by search, without guessing?

**Result:** **undecided.** The test on half of the lines is blind (the true division of a planted wheel gives in half +1.8 and +1.2 against +3.6 in the whole text) and the search finds the truth at most partly (agreement +0.22, otherwise around zero; the found division has a measure of 41.1 against the true 33.5, it overfits). In the manuscript −1.9 to +0.7 deviations, agreement of halves −0.08 to 0.00; only the grouping of the sheets of quire T (`T3 T5 T6`) in eight divisions of ten repeats, that is, a difference of hands and sections.

**Limits:** one dealing, the second run is a different dealing than the first. After the review of 7 Oct. (finding 3).

**Files:** `scripts/archive/analysis/state_groups_search.py`, `data/results/2026-10-07_state_groups_search/state_groups_search_run.txt`, I52

### Is there in the text a schedule of settings by lines?

**Result:** For hands 2 and 3 there is no schedule in which the place of the line in a cycle of 2 to 7 itself changes the whole table: manuscript at most +2.3 deviations, planted table +13.4 (without nulls +11.3 to +13.4, with a quarter of nulls +3.0 to +7.7). A cycle together with the seam fails weakly (+2.4 to +4.5 without nulls), a cycle of two −0.8 to +0.6. For hand 1 the test has no power; a cycle of three comes out above random numberings (+2.5 to +3.8, sixty random at most +2.4 to +3.1), but the position on the page cannot be ruled out (a third of the page +2.2 and +1.9). A trace, not a finding.

**Limits:** one dealing of the planted table, six lengths, the forms of the text depend on each other. After the review of 7 Oct. (finding 7).

**Files:** `scripts/archive/analysis/state_line_cycle.py`, `data/results/2026-10-07_state_line_cycle/state_line_cycle_run.txt`, `scripts/archive/analysis/state_line_cycle_hand1.py`, `data/results/2026-10-07_state_line_cycle_hand1/state_line_cycle_hand1_run.txt`, `scripts/archive/analysis/state_line_cycle_power.py`, `data/results/2026-10-07_state_line_cycle_power/state_line_cycle_power_run.txt`, I51

### Is there in the text a setting of a line that is written nowhere?

**Result:** For hands 2 and 3 a setting proper to each line that would control half of the words and more fails: a word does not agree with its own line more than with a neighbouring one (−2.4 to +1.5 deviations), a planted setting in half of the words gives at the start +10.3 to +17.0 and at the first sign +6.9 to +10.2. A seam set by lines is not there. A quarter of the words the test does not see. For hand 1 there is a trace at word starts +1.6 to +2.1; hand 5 (78 lines) +0.6 and −0.4 against +6 to +9.

**Limits:** a slowly changing setting the test does not distinguish from a smooth change of the text along the page (+4.1 to +5.8 for a word). No review.

**Files:** `scripts/archive/analysis/line_setting.py`, `data/results/2026-10-10_line_setting/line_setting_run.txt`, `scripts/archive/line_setting_figure.py`, `data/results/2026-10-10_line_setting_figure/line_setting_figure_run.txt`, `images/teorie/nastaveni_radku.png`, I91

### Is the seam a turn of the wheel? (one division of starts shifted along a circle)

**Result:** **fails reliably: the seam is not one division shifted along a circle.** After different word endings the starts of the next word are unequal in different ways: entropy from 2.21 (`-n`, 3,487 pairs) to 3.19 bits (`-o`, 302 pairs), with an uncertainty of about ±0.05 for frequent endings; a planted shift gives 2.83 to 2.97. The spread is 0.3 to 1.3 bits in all forms and for all hands. The nearest pair of endings `-y` and `-l` (distance 0.03 to 0.09) is not one division even there. Each setting thus has its own table, not the same one turned.

**Limits:** it tries only a pure shift of one division across all starts. After the review of 7 Oct. (finding 9).

**Files:** `scripts/archive/analysis/seam_as_shift.py`, `data/results/2026-10-06_seam_as_shift/seam_as_shift_run.txt`, I43

### Does the wheel say which signs are letters? (word skeletons from the signs of the wheel and from the rest)

**Result:** **failed reliably for both forms of "the skeleton is a letter, the rest filler".** Where the skeleton carries a letter, the linkage after reduction jumps (for hands 2 and 3 from 42 to 76 to 125 to 168 thousandths of a bit per occurrence, 63 to 199 deviations); in the manuscript the reduction lowers it: whole words 37.3, skeleton from the signs of the wheel 23.5, without `o` and `y` 15.8, gallows 5.6, signs outside the wheel 11.4, their counts 5.6. For hand 1 and after a cautious cut the same. About other readings of the wheel it says nothing.

**Limits:** it tries only a reading where one word carries one unit given by the skeleton; the null does not hold the place in the line (F23) and the checks were without null words.

**Files:** `scripts/archive/analysis/wheel_skeleton.py`, `data/results/2026-10-06_wheel_skeleton/wheel_skeleton_run.txt`, I35

### Is the centre of the wheel a guide to rearranging words?

> !! **RemoteFox's clarification (6 Oct 2026, afternoon):** the "chains" are not words in a line. By transposition he meant an edit of the word itself: "I thought you were replacing parts of the word, or adding endings, or something like that", for example `qo-` written as `y-`.

**Result:** A route over 17 positions and 4 quadrants fails; swapping by twos, by fours and a reversed line fail for the table "letter per word" up to 45% of nulls; a free shuffling of words in a line is open and the measurement does not distinguish it from a walk without memory. What is measured is the order of words, the reading of the centre as an edit of a word (step 2) is thereby not measured.

- **Chains by seventeen or four:** a planted route has a peak at a distance of 4 or 17 (46 to 73 thousandths of a bit); the manuscript has up to 24 no more than 16.4 (F26).
- **Swapping by fours or twos:** the cracker with back-swapping gains by −135 to +60 nats differently than on the shuffled one, a table up to 45% of nulls would give 900 to 2,400 more (F30).
- **Shuffling without a fixed pattern:** for hand 3 the order does not differ from the shuffled one more than the test can distinguish (0.9 deviations; table without nulls 5.1, Latin 10.9) (F25).
- **Composition of a line:** a piece of a word with few classes does not carry balancing (manuscript −4.6 to +1.2, carrier 14 to 39 deviations) (F28).

**Files:** `scripts/archive/analysis/tie_by_distance.py`, `data/results/2026-10-06_tie_by_distance/tie_by_distance_run.txt`, `scripts/archive/analysis/line_composition.py`, `data/results/2026-10-06_line_composition/line_composition_run.txt`, `scripts/archive/table_solver.py`, `data/results/2026-10-06_table_solver/2026-10-06_table_solver_twos/table_solver_twos_run.txt`, `data/results/2026-10-06_table_solver/2026-10-06_table_solver_fours/table_solver_fours_run.txt`, `data/results/2026-10-06_table_solver/2026-10-06_table_solver_backwards/table_solver_backwards_run.txt`, F25, F26, F28, F30

### Does the last sign of the previous word turn the table? (state from the seam)

**Result:** For hands 2 and 3 it fails for a table with at most a quarter of null words (manuscript 8.7 thousandths of a bit per triple, 1.4 deviations, against a planted table 66.1 and 10.1; with a quarter of nulls 41.8 and 7.5), with half nulls it fails weakly (21.8 and 3.5). Hand 3 separately 4.7 (0.6), hand 2 13.1 (1.5); for hand 1 the test does not decide (16.3 to 19.7, 1.7 to 2.6 deviations, a planted table there 13.4 to 40.4). A table with a state hides the tie of neighbours, so the measurement of word order (F25) would not see it; this counting sees it. The cracker confirms the counting only for a table without nulls for hands 2 and 3.

**Limits:** the state is a class of the last sign (the four most common and the others), each check is one dealing and the deviations from ten shufflings are rough. It passed the seventh review.

**Files:** `scripts/archive/analysis/state_from_seam.py`, `data/results/2026-10-06_state_from_seam/state_from_seam_run.txt`, `scripts/archive/table_solver.py`, `data/results/2026-10-06_table_solver/2026-10-06_table_solver_state_bench/table_solver_state_bench.txt`, `data/results/2026-10-06_table_solver/2026-10-06_table_solver_state/table_solver_state_run.txt`, I36

### Rules as an inversion: how to confirm it, and the sign `x` in the book

**Result:** no step is finished and neither of the two readings of `x` is decided. The wheel rules read as an inversion ([section on the wheel analysis page](remotefox_analyza_kola.md#substitution-rules-as-an-inversion-what-was-replaced-is-not-in-the-text)) are to be confirmed in three steps from the cheapest, none is finished and for the second there is only a first look by eye: four groups of marks (`v`, `o d`, `sh`, `s y`) stand in the 1st and the 3rd ring and the words around them correspond (`saiin` and `daiin`, `okees` and `okeeod`, `rkedam` and `tedar`; for `s y` the words after the marks resemble each other). The third step: a rule read at one place must predict the second, on the wheel and on f66r.

- **`x` in the book:** 33 places, in words it stands as an ordinary sign (10 times first, 11 times inside, 8 times last, 4 times alone). After it stands `o` or `a` at 23 of 28 places. Hand 1 did not write it once in 112 pages, hand 3 writes it 14 times on 11 of 33 pages, hand 4 nine times (all on rosettes), hand 5 five times (all on f66r), hand 2 five times (f46r, f55r). In the f66r column it belongs to the words `ykeol`, `doly` and `qolsa`, in one dealing of 455 they coincide like this.
- **Two readings, neither decided:** `x` is a proper sign that the cipher emits rarely and not for all hands (the rosettes do not fit, nine on one folio); or it is the side of a rule that is replaced (the rosettes do not fit, and the fact that the places of `x` do not look like the places of any sign or pair).

**Another view (open questions):** the rosettes (nine `x`, four in labels and five in circles; one stands among single signs, `s y o d esha x k r` on fRos.62) and seven places where `x` stands right after `l` or `r` (`lxor`, `salxar`, `cholxy`, `opalxy`, `arxor`, `kedarxy`, `oeesysarx`): is there a gap before `x` on the scan?

**Limits:** 33 places are few; at a threshold of 5% one sign of eighteen passes in the comparison of surroundings even by chance.

**Files:** `data/results/2026-10-10_kolo_jako_navod/hlavni/x_against_other_signs.py` (printout `x_against_other_signs_run.txt`), `x_in_the_book.py` (printout `x_in_the_book_run.txt`).

## Diary

The diary is in the archive.

## Supporting material

- **Analyses:** `docs/pozorovani/rada_znacek.md`, `docs/pozorovani/f57v_kotouc.md`, `docs/pozorovani/f57v_nakres_kotoucu.md`, `docs/pozorovani/skeny_dluhy.md`, `docs/pozorovani/cisla.md`, `docs/pozorovani/znacky_nastaveni.md`, `docs/pozorovani/okraje_skenu.md`, `docs/pozorovani/ocima_kontroly.md`, `docs/pozorovani/f57v_polozky_cteni.md`, `docs/pozorovani/f57v_kola.md`.
- **Reviews:** [second](docs/pozorovani/recenze_2026-10-05_b.md), [third](docs/pozorovani/recenze_2026-10-06.md), [fourth](docs/pozorovani/recenze_2026-10-06_b.md).
- **Machines after f57v:** [F1 to F3, three aids built literally after f57v](docs/archiv/hypotezy_agenti/mechanismus.md#f1-to-f3-three-aids-built-literally-after-f57v) with sketches in `images/stroje/` (for example [chain of figures](images/stroje/f57v_04_retez_postav.svg)), machines M8 to M11, tests T5 and T6 there too, [an exact copy of the wheel with a family of interpretations](docs/pozorovani/f57v_kola.md) (`images/znacky/f57v_kolo.svg`).
- **Extra sign at the start of a line:** [Properties, Line and paragraph](PROPERTIES.md#line-and-paragraph), [normalized corpus](docs/pozorovani/normalizovany_korpus.md), write-ups in `EXPERIMENTY.md` ([T6](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#jdou-zacatky-radku-pod-sebou-po-kruhu-t6), [fixed order](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#jdou-znaky-navic-pred-radky-pod-sebou-v-pevnem-poradi), [two keys](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#dva-klice-naraz-znamena-znak-radku-neco-uvnitr-sve-stranky), [what a line begins with](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#cim-radek-zacina-slovem-se-zacatkem-nebo-holym), [after a drawing](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#zacina-pisar-za-kresbou-znovu-jako-na-zacatku-radku)), [list of moved write-ups](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#kolo-na-f57v-a-sloupce-znacek-na-f49v-a-f66r-prestehovano).
- **Scripts:** `scripts/archive/analysis/column_f49v.py`, `scripts/archive/analysis/column_f66r.py`, `scripts/archive/analysis/column_ring_order.py`, `scripts/archive/analysis/margin_key.py`, `scripts/archive/analysis/numerals_hunt.py`, `scripts/archive/analysis/setting_marks.py`, `scripts/archive/analysis/f57v_device.py`, `scripts/f57v_drawing.py`, `scripts/figures/ring_strips.py`, `scripts/archive/analysis/glossary_f66r.py`, `scripts/archive/cipher_marks.py`, `scripts/archive/mark_figures.py`, `scripts/archive/analysis/f57v_items.py`, `scripts/archive/analysis/readers_f57v.py`, `scripts/archive/f57v_wheel.py`, `scripts/archive/analysis/f57v_wheels.py`, `scripts/archive/analysis/line_initials.py`, `scripts/archive/analysis/todo_mechanism.py` (T5 and T6), `scripts/archive/analysis/marks_order.py`, `scripts/archive/analysis/marks_page.py`, `scripts/archive/analysis/drawing_restart.py`.
- **Data:** `data/f57v_prstence.tsv`, `data/f57v_polozky.tsv`, `data/f66r_sloupce.tsv`, `data/results/2026-10-05_f57v_wheels/f57v_wheels.tsv`, `data/readers_f57v/`, `data/corpus/tokens.tsv`.
- **Literature:** [literature search on f57v, f49v and f66r](docs/reserse/f57v_literatura.md); an idea for an article in the [ideas](docs/clanky/NAMETY.md), number 21.
- **Scans:** `data/scans/f57v.jpg`, `data/scans/f49v.jpg`, `data/scans/f49v_full.jpg`, `data/scans/f66r.jpg`; cut-outs in `images/cisla/` and `images/znacky/`.

### Are the pairs of marks of the wheel primitive rewrite rules?
RemoteFox (13 Oct 2026): "completely primitive moronic rewrite rules": a pair of marks `o d` is the rule `o` → `d`, applied from the start of the word to the ending, both sides, alone and together with further pairs within ±6 cells on the same ring. Measure: of the rewritten words the share of those that are words of the book; null 200 random pairs of the 15 most common glyphs.

**Result:** **no.** The best `d` → `o` 0.50 (20th of 200 random), `s` → `y` 0.55 (12th), `m` → `l` 0.61 (6th, only 105 words); with 24 tests two under 5% are expected. Other pairs 0.01 to 0.28, in the middle of the null (average 0.19). Windows of ±6 cells add nothing.

**Limits:** only a replacement of one glyph by another in the start and the core; a word of the book as the yardstick says what the text knows, not what is readable; ring 4 and the centre not tried.

**Files:** `scripts/archive/analysis/wheel_pair_rules.py`, `data/results/2026-10-13_wheel_pair_rules/wheel_pair_rules_run.txt`, FAKTA I114
