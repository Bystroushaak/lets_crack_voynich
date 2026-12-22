# Joining the documents: the wheel (f57v) and the folio opposite (f66r)

The write-ups are shortened to the data (result, numbers, limits, files). The full text of each write-up is under the same heading in the [archive](docs/archiv/remotefox_analyza_spojeni_dokumentu_2026-10-13.md).

The wheel on f57v and the folio f66r are one piece of parchment, and the folio uses signs that exist nowhere else than on the wheel. The page tries out theories about how the two belong together. The numbers and limits are in the file [remotefox_analyza_kola_pokusy.md](remotefox_analyza_kola_pokusy.md) and in `docs/pozorovani/`.

From 2 Nov 2026 the wheel is read differently in two places ([reading table](remotefox_analyza_kola.md#where-we-read-the-wheel-differently-from-the-transcription), rows 12 and 14): the twelfth place of the row and the sign of the fourth ring after `ar` `o` provisionally `s?` instead of `r?`, and the `dar` of the fourth ring as `d` `as` (36 items instead of 35). The experiments and theories here are from October and stand on the reading of that time; this concerns most of all "there is no `s` in the row" (experiment 27) and `dary` as `y` `dar` (theory 22: `y` `d` `as` does not give the word `dary`, and the whole words of the column on the wheel have been two since then, `saiin` and `saly`).

## The wheel is a decryption aid: how to use it

The axiom of the page according to RemoteFox: the wheel is an encryption machine, and what is sought is how it is operated.

> !! (RemoteFox, 9 Oct 2026) "As in, `v` is almost certainly not the sign `v`. It's a ^, a beak that points somewhere, or a seam separator or something."

Working hypothesis (a hypothesis, seen by eye in the transcription, not verified on the scan), a machine with two layers: a quarter turn does not change the letters, so the quadrant selects the rule, not the letter; the pairs of letters are Alberti's setting (in the position four places over, `o` stands under `d`, `l` under `o`, `y` under `f`/`p`, `v` under `v`); the words in the centre are sewn together from neighbours (under `otardaly` stand `otal` `daro`).

### Alberti's cipher: how the aid works and what Alberti writes about it

Alberti (*De componendis cifris*): two discs on one pin, a fixed one with 20 capital letters and the numbers 1 to 4, a movable one with 24 scattered small letters; 24 cells around the circumference.

![Alberti's disc: the fixed ring with capital letters and the numbers 1 to 4, the movable one with small letters, the index g set under A](images/teorie/alberti_formula.png)

#### What the aid looks like and how it is operated

A small letter is written under the letter of the message; the setting is changed by an inserted capital letter.

#### Numbers

The letters under the numbers 1 to 4 are empty, change the setting, or in groups of 2 to 4 make the number of a line in a table of 336 sentences.

#### What he writes about other ways of encryption

More signs for a frequent letter, inserted "words" without meaning, shuffling the order of letters in a line.

#### Older rotating wheels

Llull (1289), *Trivia senatoria*, Fontana (around 1430); with Llull the letters go in order, with Alberti they are scattered.

### What from Alberti may be ours

None of this is measured.

- **Two discs:** the row has 17 places in a fixed order, the fourth ring almost the same signs differently; letter for letter gives only a transcription (experiments 2 to 4).
- **Four numbered signs of the row (169 to 172):** two signs of a word under the same number in different quadrants are six words out of fifteen, all under 171; after dealing the signs 28 times out of 2000 ([experiment 7](#experiment-7-letters-under-numbers-and-signs-before-the-lines-of-the-folio)).
- **The sign of the line as a setting** did not work out ([experiment 4](#experiment-4-alberti-s-second-method-step-by-step-on-the-folio)); the sign as a number of words further on ([theory 20](#theory-20-sign-as-a-count)) fits for three words of the column, for seven it does not; reading along a ray across several discs did not work out ([What the turning showed](#what-the-turning-showed)).
- **Not tried:** more signs for one letter, words without meaning at the starts, shuffling within a line, cases instead of tenses.

**Limits:** the row has the alphabet four times; `ch`, `sh`, `a`, `q` are not on the rings of signs at all and `e` only at the sixteenth place of the row, so the inside of a word cannot come from the disc.

### Experiments

The overview of experiments 1 to 28 corresponds to the headings below.

#### Experiment 1: The first line of the folio against the start of the third ring

**Result:** The first line of the folio (sign `y`) and the third ring start with the same three words `daiin`, `otey`, `ofchey` (the folio has a `p` in front in addition, `f` is `p`, a `d` was added before the final `y`); then they diverge. Elsewhere in the book those three words do not stand one after another.
**Files:** `data/kolo_pomucka_2026-10-09/hlavni/ring_parallel.py`, `data/kolo_pomucka_2026-10-09/hlavni/ring_parallel_run.txt`, `data/kolo_pomucka_2026-10-09/hlavni/ring_pairs.py`, `data/kolo_pomucka_2026-10-09/hlavni/ring_pairs_run.txt`

#### Experiment 2: The wheel aligned on `o` and `y`

**Result:** The fourth ring four places clockwise gave for the words of the first lines only a transcription into other signs. A shift by four places is the distance of `k` and `t` in the row.

#### Experiment 3: Only word endings through the fourth ring

**Result:** Of the nine words of a line nine marks of five kinds remain, which the text cannot bear.
**Files (experiments 2 and 3):** `data/kolo_pomucka_2026-10-09/hlavni/wheel_play.py`, `data/kolo_pomucka_2026-10-09/hlavni/wheel_play_oy.txt`, `data/kolo_pomucka_2026-10-09/hlavni/wheel_play2.py`, `data/kolo_pomucka_2026-10-09/hlavni/wheel_play2_run.txt`

#### Experiment 4: Alberti's second method step by step on the folio

**Result:** It shows nothing: `y` is on the fourth ring three times and `l` five times, so it is not clear which place to turn.
**Files:** `data/kolo_pomucka_2026-10-09/hlavni/alberti_walk.py`, `data/kolo_pomucka_2026-10-09/hlavni/alberti_walk_run.txt`

#### Experiment 5: Special signs as marks by which a ring is set

**Result:** The rings turned so that their special signs (`v`, 169 to 172) fall on the same signs of the row: the fourth and the first four places clockwise, the third about eleven places (at once `vo` under `v`, `172` under `172`, `v` under `169v`). How many would fall like this by chance, not tried.
**Files:** `data/kolo_pomucka_2026-10-09/hlavni/registration.py`, `data/kolo_pomucka_2026-10-09/hlavni/registration_run.txt`

#### Experiment 6: RemoteFox's observation on the rotating wheel

**Result:** RemoteFox: if he turns circle 3 so that the beak `v` points at the `y` in circle 2, the beak of circle 1 is on circle 3 at `o`. **It fits** only for the `y` of the third quarter, for the other three `y` it does not.
**Files:** `data/kolo_pomucka_2026-10-09/hlavni/beaks.py`, `data/kolo_pomucka_2026-10-09/hlavni/beaks_run.txt`

#### Experiment 7: Letters under numbers and signs before the lines of the folio

**Result:** RemoteFox's observation (a line from `s` through the centre reaches `sh`) **fits**, both stand under `171`. The finding about `171` holds, the hypothesis "`171` is an index and the sign before the line tells the quadrant" has no support after the opposition review.

![Four rays through the signs 171 of the row and the signs that stand under them](images/teorie/f57v_pod_171.jpg)

- **Two signs of a word under the same number in different quadrants:** six of fifteen words (`rary`, `sals`, `qor`, `saly`, `fary`, `saiin`), all under `171`; after dealing six or more 28 times out of 2000, within a paragraph 10 times out of 2000; another place of the row does not give it.
- **All signs of a word under the numbers of one quadrant:** four of fifteen, after dealing 343 times out of 2000, so nothing.
- **Opponents:** what is odd is the cluster (under four `171` nine signs of seven kinds), not the folio; f49v meets at the same place; the sign does not tell the quadrant (fits for 12 of 34).

**Limits:** I chose the measure only after looking at the folio. Two errors in the script fixed.
**Files:** `scripts/archive/analysis/f66r_signs_under_numbers.py`, `data/results/2026-10-09_f66r_signs_under_numbers/f66r_signs_under_numbers_run.txt`, `scripts/archive/f57v_under_171_figure.py`, `data/results/2026-10-09_f57v_under_171_figure/f57v_under_171_figure_run.txt`

#### Experiment 8: Beaks on the scan

**Result:** All fourteen `v` of the wheel are drawn the same way, tip outwards; they differ in place: the first and fourth rings start with it on the ray of the first sign of the row (`o`), the third ends with it two places before the start line.

![All the v of the wheel f57v cut out of the scan and straightened](images/teorie/f57v_zobacky.jpg)

**Files:** `scripts/figures/f57v_beaks_figure.py`, `data/results/2026-10-09_f57v_beaks_figure/f57v_beaks_figure_run.txt`

#### Experiment 9: `f` and `p` on the folio

**Result:** On the folio `f` and `p` hold by paragraphs, in the book they do not: neighbouring `f` and `p` within a paragraph are the same in 64.3 % of cases, after dealing 64.9 %; paragraphs with four or more such signs number 48 of 148, after dealing 46 on average.
**Files:** `scripts/archive/analysis/f66r_f_and_p.py`, `data/results/2026-10-09_f66r_f_and_p/f66r_f_and_p_run.txt`, `scripts/archive/analysis/f_and_p_paragraphs.py`, `data/results/2026-10-09_f_and_p_paragraphs/f_and_p_paragraphs_run.txt`

#### Experiment 10: The sign before the line as an address from which one reads on

**Result:** For none of the 32 lines does its own sign give more similar words than the places of the other signs of the row; only the first line (`y`) fits.
**Files:** `scripts/archive/analysis/f66r_sign_address.py`, `data/results/2026-10-09_f66r_sign_address/f66r_sign_address_run.txt`

#### Experiment 11: The quadrants say the same thing four times, each time differently

**Result:** **hypothesis.** The four quadrants are four forms of the same thing (`k` or `t`, one `e` or two, the word whole or a skeleton); on the rays through `171` stand in the first ring `okey`, `otey`, `okeey`, `o k`. No quadrant, however, has its own form (the word does not tell the quadrant: 18 to 22 words of 55). The third ring has two positions against the row, the drawn one and +63°; of the marks hanging under the unwritten sign, nine of fourteen are in the second, six in the drawn one.

![The first and third ring as four lines of one table](images/teorie/f57v_ctyri_radky_jedne_tabulky.jpg)

**Files:** `scripts/archive/analysis/f66r_gallows_and_e.py`, `data/results/2026-10-09_f66r_gallows_and_e/f66r_gallows_and_e_run.txt`, `scripts/figures/f57v_virtual_wheel.py`, `data/kolo_pomucka_2026-10-09/kolo-graficky/ctvrtiny/poznamky.txt`, `data/kolo_pomucka_2026-10-09/kolo-graficky/stred/poznamky.txt`, `data/kolo_pomucka_2026-10-09/kolo-alberti/ctvrtina/poznamky.txt`

#### Experiment 12: The sign before the line as a place on the wheel, sharply

**Result:** **Does not hold.** The words of the wheel within fifteen degrees of the line's own sign are no more numerous than from foreign ones; the own sign is at least as good as any other for 11 lines of 25.
**Files:** `scripts/archive/analysis/f66r_lines_from_wheel.py`, `data/results/2026-10-09_f66r_lines_from_wheel/f66r_lines_from_wheel_run.txt`

#### Experiment 13: Sign, line through the centre and reading on

**Result:** The line from `y` under `171` through the centre ends at the beak with which the third ring ends, and after it starts `daiin otey ofchey`, that is the first line. As a procedure for the folio it **does not hold**: for 13 of 25 lines the own sign is as good as the best foreign one.

![The line from y under 171 through the centre ends at the beak with which the third ring ends](images/teorie/f57v_y_pres_stred.jpg)

**Files:** `scripts/archive/analysis/f66r_across_the_centre.py`, `data/results/2026-10-09_f66r_across_the_centre/f66r_across_the_centre_run.txt`, `data/kolo_pomucka_2026-10-09/kolo-171/hledac-ctvrtina/poznamky.txt`, `data/kolo_pomucka_2026-10-09/kolo-171/hledac-ctvrtina/across_figure.py`

#### Experiment 14: What was left of the night wheels after the opponents

**Result:** As a procedure no candidate survived; observations remained:

- **The sign before the line and the first sign of the line as the end and start of a word:** f66r 11 lines of 16, after dealing usually 6.
- **Above `171` in the first ring in all quadrants `o` and a gallows:** shuffled rings once in 300.
- **Paragraphs of the folio and items of the third ring:** the breaks fall on spaces for four to five of five, a turned ring for two to three.
- **The wheel writes `-edy` not once, the folio at every seventh word.**

Fell: a quadrant mark inside a word, the seam as a step along a ring or across the centre, procedures that drive Latin through the wheel as through a table; none of the 22 unfoldings of a word into "letters from a disc" reads in any of nine languages.
**Files:** `data/kolo_pomucka_2026-10-09/kolo-graficky/ctvrtiny/oponent/oponentura.txt`, `data/kolo_pomucka_2026-10-09/kolo-graficky/geometrie/oponent/oponentura.txt`, `data/kolo_pomucka_2026-10-09/kolo-alberti/sev/oponent/oponentura.txt`, `data/kolo_pomucka_2026-10-09/kolo-alberti/latina/oponent/oponentura.txt`

#### Experiment 15: The second position of the third ring

**Result:** The third ring turned by 63.5° clockwise carries under `171` the words of the family `okey` (`otey`, `dkedar`, `chety`); three words of that family under `171` are given by 37 turns of 720, the drawn position by none.
**Files:** `scripts/archive/analysis/f57v_ring3_second_place.py`, `data/results/2026-10-09_f57v_ring3_second_place/f57v_ring3_second_place_run.txt`

#### Experiment 16: The signs of the column in pairs

**Result:** RemoteFox: the signs of the column are pairs of machine settings. The two signs of a pair stand next to each other on the wheel for 12 pairs of 15, but after dealing it is usually 11 and twelve or more comes out 618 times of 2000: no rule comes out of it.
**Files:** `scripts/archive/analysis/f66r_sign_pairs.py`, `data/results/2026-10-09_f66r_sign_pairs/f66r_sign_pairs_run.txt`, `scripts/archive/paper_transcript_pdf.py`

#### Experiment 17: What the wheel does not have on its own from the script of the text

**Result:** The separate signs of the wheel make 72 % of the signs of the text; `ch`, `n`, `i`, `q` and compound signs are missing. With `aiin` and `ar` as one sign the start of the fourth ring is one row without exception (27 items) and so is the column of signs of the folio (34 of 34).
**Files:** `scripts/archive/analysis/f66r_compound_signs.py`, `data/results/2026-10-09_f66r_compound_signs/f66r_compound_signs_run.txt`, `scripts/figures/f66r_compound_signs_figure.py`, `data/results/2026-10-09_f66r_compound_signs_figure/f66r_compound_signs_figure_run.txt`

#### Experiment 18: Empty bands between the rings

**Result:** **hypothesis.** RemoteFox: one wheel is missing and the gaps between the rings are the place where it belonged. It cannot be ruled out. Scan: seven bands of almost the same width, every second one is written (empty 78, 90, 97 points, written 86 to 112); in the empty bands ink under 1 % of the area, in the written ones 9 to 12 %; elsewhere in the book there are no such bands. The column of signs of f66r rolled into a band does not fit (2,275 points against 4,018).

![Three empty bands of the wheel f57v straightened around, by quadrants, with raised contrast](images/teorie/f57v_prazdne_pasy_dokola.jpg)

**Files:** `scripts/archive/analysis/f57v_empty_bands.py`, `data/results/2026-10-10_f57v_empty_bands/f57v_empty_bands_run.txt`, `scripts/archive/f57v_empty_bands_figure.py`, `data/results/2026-10-10_f57v_empty_bands_figure/f57v_empty_bands_figure_run.txt`

#### Experiment 19: Two attested aids that do not need a second wheel

**Result:** Two attested constructions (Meister 1906) read the row other than as an alphabet. A key written backwards one under another from 17 letters is read against itself, and the row of the wheel also has 17 places, the ninth changes between the quadrants (`f`, `f`, `p`, `p`); otherwise the counterparts do not stand together more often than by chance (263 times and 656 times of 2000).

![The row of seventeen of the wheel f57v folded at the ninth place: each place beside the place opposite, in all four quadrants](images/teorie/f57v_rada_prelozena.jpg)

**Limits:** both are younger than the parchment and it is an analogy of a construction, not a source.
**Files:** `scripts/archive/f57v_row_folded_figure.py`, `data/results/2026-10-10_f57v_row_folded_figure/f57v_row_folded_figure_run.txt`

#### Experiment 20: Two wheels of two bands each

**Result:** **hypothesis.** RemoteFox read the drawing at the bottom of f66r (a lying person and two wheels) as an instruction to split the wheel into two of two bands each. It follows that it is turned as one piece and the positions from experiments 5, 6 and 15 hold differently; the interface of the wheels is the row and the third ring. The inner wheel turned by half a degree: as it is drawn, five items stand on a ray against the same outer one (usual position three, one of twenty-six or more, best eight, and that at 253.5° and 309° to 310.5°); the drawn position is not special.

**Limits:** a view without a planted check; what is to be compared while turning is not clear.
**Files:** `scripts/archive/analysis/f57v_two_wheels.py`, `data/results/2026-10-10_f57v_two_wheels/f57v_two_wheels_run.txt`, `scripts/figures/f66r_corner_drawing_figure.py`, `data/results/2026-10-10_f66r_corner_drawing_figure/f66r_corner_drawing_figure_run.txt`

#### Experiment 21: Align the letters, unfold the words, hop along segments

**Result:** RemoteFox's procedure: turn the inner wheel by 89° until the first `o` of the fourth ring stands under the `y` of the row, find the whole word on the third ring and read the sign of the row above it (`daiin` gives `x`); a sign that is not on the wheel is composed from marks. Something comes out at every turn (14 places of the row of 17, elsewhere 12 to 17). In this position four items stand under their own starting sign, the usual turn three, best seven.

![The wheel f57v with the inner wheel turned so that the first o of the fourth ring stands under the y of the row; a red ray through y and o, a green one through daiin of the third ring to the x of the row](images/teorie/f57v_o_pod_y.jpg)

**Limits:** one turn for all pairs of signs before the lines gives the best 6 of 14 (usual 2).
**Files:** `scripts/archive/analysis/f57v_aligned_pair.py`, `data/results/2026-10-10_f57v_aligned_pair/f57v_aligned_pair_run.txt`

#### Experiment 22: Play in tables: sign as a setting and line as a stretch of a ring

**Result:**

- **The sign before the line as a setting of two wheels:** 144 ways, the result is **nothing**; in none do the true signs give a more homogeneous output than signs shuffled between lines (for the best one it is equally good in 20 % of cases). The planted folio is recognised by the test in 121 ways of 144.
- **The line as a stretch of a ring:** a stretch of the third ring is carried by two lines of 32 (lines 1 and 14, both sign `y`, both at the start line); a dealt ring does not give it even once in two hundred. The other thirty lines do not carry a stretch.

**Limits:** `aiin` as one sign changes nothing; about the reading "word for sign" the test says nothing.
**Files:** `scripts/archive/analysis/f66r_setting_by_sign.py`, `data/results/2026-10-10_f66r_setting_by_sign/f66r_setting_by_sign_run.txt`, `scripts/archive/analysis/f66r_ring_stretch_of_line.py`, `data/results/2026-10-10_f66r_ring_stretch_of_line/f66r_ring_stretch_of_line_run.txt`

#### Experiment 23: Decryption by the last sign of the previous word, without knowing the wheel

**Result:** After tagging a word with a state (the last sign of the previous word) the words do not depend on each other any more than before: the manuscript 0.000 to 0.002 bits per word, words dealt again 0.000 to 0.001. The check passed: a language encrypted in this way gives 0.010 to 0.101 bits, for each of the twelve texts at least four times more than the dealt one.

![Two strips of points: what the neighbouring word says in the text, as it is written, and what it adds after decryption by the state; manuscript in red, languages in blue, dealt words in grey](images/teorie/slova_po_desifrovani_stavem.png)

**Limits:** the test does not see a state not written in the text, several written words for one thing, words shuffled in a line, nor a key from a plaintext word; a language with a linkage several times weaker than Latin it would not see.
**Files:** `scripts/archive/analysis/state_tagged_words.py`, `data/state_tagged_words_run.txt`, `scripts/figures/state_tagged_words_figure.py`, `data/results/2026-10-10_state_tagged_words_figure/state_tagged_words_figure_run.txt`

#### Experiment 24: Two lines of a block as the same text through two settings of two wheels

**Result:** **No procedure worked out.** Of 22,154 variants of seven crackers no procedure came out by which one line of a block gives the other through the wheel; the planted folio was found by every cracker, so a complete cipher of these kinds would be seen by the tests. Two lines of a block do not have the same word even once in 158 columns of twenty pairs.

- **swap across the row and the fourth ring:** 11,400 variants, 18 matches of 92 against 12.8; 79 % of shuffled folios come out the same.
- **first and third ring as a template:** 316 variants; only lines 50 and 63 carry the ring.
- **pieces of words on the discs:** 73 variants, 14 matches against 9.6; shuffled equally good in 12 %.
- **groups of marks as a setting or rules:** 317 variants, 5 matches of 50 against 1.7; the checker did not confirm.
- **sign wrapped into a word:** 9,482 variants, 6 matches of 135 against 6.7; the checker did not confirm.
- **the wheel as a table:** 394 variants, 1 match of 39.
- **free hand:** 172 variants, 28 matches of 78; shuffled equally good in 55 %.

![The wheel f57v on the scan with our reading: each ring cut where the quarter of its items ends; four green straight lines from the centre divide the first and the third ring into quarters at once](images/teorie/f57v_ctvrtiny_podle_poctu.jpg)

- **Quarters of the wheel:** they are divided equally only by the number of items (first, third and fourth ring 51, 31 and 35); the cuts of the first and third ring lie on the same rays, by chance 10 times of 5000. Line 50 copies the first quarter of the third ring (`daiin otey ofchey shes o d okeeod l`) with five words.
- **Column of signs:** the signs of a block may say one position of the wheel (107.8°, six blocks of six, by chance 0.4 to 17 %); checker: chosen after measuring.
- **Correction of the blocks:** `salf` belongs to `y` and `f`, the sentence about the double `f` with other text does not hold; the position by the corrected blocks holds for 7 of 8.

**Limits:** the tests do not see a cipher that governs less than a third of the words, a state dependent on written words, nor a unit other than a word, a piece of a word or a sign; nobody read what comes out of the wheel as text.

**Files:** `data/results/2026-10-10_kolo_dve_nastaveni/`, `scripts/figures/f66r_blocks_figure.py`, `data/results/2026-10-10_f66r_blocks_figure/f66r_blocks_figure_run.txt`

#### Experiment 25: Marks as rewrite rules: what comes out of the wheel as text

**Result:** Nothing readable came out: no sentence and no language. Of 17 proposals of three readers none survived as a reading. The row is not the alphabet of a language, so no text can be read through it; the twelve lines of six blocks do not come out in one alphabet (share of identical pairs 0.083 against 0.092 with a random turn).

- **Marks as letters of the text:** 101 signs of one table fit Latin, Italian, German or Czech no better than shuffled ones; true text of the same length the test recognises 24 times of 24.
- **Pairs as a swap of letters:** after the same group, different words stand on the two rings, and no interpretation makes one word of the wheel into another; the copy on the folio does not show the rule (of 11 differences 2 can be written as a pair).
- **Seam rule (the start of a word is glue):** on the folio 193 of 254 words have the most frequent start of their place, shuffled 159 and not once in 2000 so many.
- **The start of the third ring three times:** `daiin otey ofchey` on the wheel, `pdaiin oteedy opchedy` on f66r.50 and `pdaiin qoteedy opchey` on f86v5.7; chance 0.4 to 1.7 %, beyond three words the lines do not agree. Line 63 is not a copy.

![Three crops from the scans one under another: the start of the third ring of the wheel daiin otey ofchey shes, the start of the line f66r.50 pdaiin oteedy opchedy chap and the start of the line f86v5.7 pdaiin qoteedy opchey qopor](images/teorie/zacatek_trikrat.jpg)

**Limits:** the readers did not try more signs per letter, syllables, empty signs, nor a table with a state; they had the blocks of the folio according to the project, not according to the correction from experiment 24.

**Files:** `data/results/2026-10-10_kolo_cteni/`, `scripts/archive/opening_thrice_figure.py`, `data/results/2026-10-10_opening_thrice_figure/opening_thrice_figure_run.txt`, `I90`

#### Experiment 26: The seam rule as given: how the wheel says it and what remains after it

> !! **RemoteFox on experiments 26 and 27 (11 Oct 2026):** "We've got those substitution rules wrong, that other thread was looking for a generator again. It looked for what is in the text, we're looking for the inverse. What was substituted is therefore no longer in the text. And they're pairs, never a single sign."

**Result:** No readable text came out; six hypotheses came out about how the wheel says the seam rule. The reading "the mark and the word are an example of the seam rule" is wrong according to RemoteFox.

![Four crops of the wheel one under another, one for each copy of the row: the first ring and under it the marks of the rows 170 and 171. Above them stand sos and okey, daiir and otey, marks in v r and the word okeey, dydas and marks o k](images/teorie/f57v_spoj_ctyrikrat.jpg)

- **Hypothesis 1, a group of marks stands in for the edge of a word:** four joins of four have the start that the text writes most often after such an ending; by chance 45 of 5000. It does not concern `qo` and an ending `s`, which the table of the wheel does not have; the fourth ring and the column of the folio do not work.
- **Hypothesis 2, f66r.50 goes along the third ring after the first group:** after `ypches` stand `cholpchd` and `okedals` as `o d` and `okeeod`; by chance 0.08 to 0.47 %. The three words in between the ring does not have.
- **Hypothesis 3, rings 1 and 3 are a loop and `dairal` closes it:** f86v6.36 starts `dairal daiin qokar`; both line starts at once by chance 0 of 5000. Only a lean: similar places are elsewhere too and with a null they come out in 1.25 to 7.5 %.
- **Hypothesis 4, the start of a word is not a letter of the word:** the table hits the start for 198 words of 260 of the folio against 163 shuffled; 1.0 to 1.2 bits per word remain.
- **Hypothesis 5, a word without a start is a head with a row of `e` and a tail:** 75 % of the remainders in the book are one such piece (period texts at most 42 %); the head and the tail are however dependent and 27 % of remainders are outside the lists.
- **Hypothesis 6, the wheel writes words short and the text stretches them:** `otey` is written `oteedy` and `qoteedy` in both records, against the habit of the hands; in the book as a whole the number of `e` returns only by chance (58.8 % against 59.4).

**Limits:** the checkers had the assignment before RemoteFox wanted hypotheses instead of judgements; the seam table is computed on the very hands on which it is tested.

**Files:** `data/results/2026-10-10_kolo_cteni_sev/`, `scripts/archive/f57v_join_four_times_figure.py`, `data/results/2026-10-10_f57v_join_four_times_figure/f57v_join_four_times_figure_run.txt`, `scripts/archive/wheel_text_on_pages_figure.py`, `data/results/2026-10-10_wheel_text_on_pages_figure/wheel_text_on_pages_figure_run.txt`, `docs/FAKTA.md` `A14` and `A16`

#### Experiment 27: Seven regularities of the text sought on the wheel and four procedures for how to use the aid

> !! **RemoteFox (11 Oct 2026):** "We've got those substitution rules wrong, that other thread was looking for a generator again. It looked for what is in the text, we're looking for the inverse. What was substituted is therefore no longer in the text. And they're pairs, never a single sign."

**Result:** Seven agents looked on the wheel f57v for one regularity of the text each, an eighth composed four procedures, nine more recomputed the numbers (of 519, 57 differ). No readable text came out: the findings concern only the edges of words and lines, not the way in which plaintext enters.

![The wheel f57v on the scan with the transcription. In green the words before which no written mark stands and which start with d, y, s, t or p; in grey words without a mark that start otherwise; in orange words that stand right after a written mark](images/teorie/f57v_slova_bez_znacky.jpg)

**Procedures of use:**

- **Procedure 1 (rings 1 and 3 are a table of starts):** fits: steps 3 and 4 for 16,394 of 22,974 words of the book (71 %); does not fit: after `-y` and `-l` the wheel does not always give the same, the rest of the word is not determined; after recomputation step 4 gives 9 starts of 10, not 10 (`okedals`).
- **Procedure 2 (the row of seventeen is a list of starts and ends, the pointer goes along the lines):** fits: `pdaiin`, `qokshd`; does not fit: neither `s` nor `sh`, `air`, 164 are in the row (7 to 14 lines of 58), nothing determines the length of the step.
- **Procedure 3 (the finger goes along the third ring, the number of `e` and the loop are read from the place):** fits: `pdaiin`, starts on the wheel go up 3 of 3; does not fit: goes against the assignment; after recomputation the count hits 1 to 3 words of 9, the rule holds 79 steps of 234 (new orders 78.8), it holds only a short row of 3 to 4 words.
- **Procedure 4 (the sign at the edge is a place and the turn of the inner wheel):** fits: `daiin`/`daiir`, `otey` on rays; does not fit: the number across the folio 7 lines of 21 against 6.9 for the third time; after recomputation f66r.50 at 156.8° 3 words of 9, not 6, f86v5.7 3 of 9.

**Hypotheses about parts of the wheel:**

- **Hypothesis 1 (a word without a mark is written as the first word of a line):** fits: 22 words of 37 against 5 of 18, after the line 6 of 6, dealing 95 of 20,000 (counted with 4 of 18, before `kedar` became `tedar`); does not fit: 15 words start otherwise, 5 words after a mark start with the sign of the line, `dkals` and `dkedar` the book does not write at the start of a line.
- **Hypothesis 2 (the wheel writes the seam as the circles of the book, `q` is added by the lines):** fits: 9 groups of 9, 14 words of 14 with `o`, after recomputation a mark in 58 cases of 73; does not fit: `daram qokar`, 10 words without `o`.
- **Hypothesis 3 (the row alternates signs of start and end around the ninth place):** fits: 8 of 10 signs, order 1 of 180; does not fit: `y` at an odd place closes 82 to 91 % of words, there is no `s` in the row, 7 places carry signs with which the book does not write.
- **Hypothesis 4 (on the boundaries of the copies of the row stand words from the end of a line):** fits: `rkedam` 73 %, `daram` 71 %, `saly` 41 %, `dkals` 36 % last in the line (book 11.7 %), the circles of the book end so 19 of 79; does not fit: `saiin` is a line start, the third ring has nothing like that.
- **Hypothesis 5 (`okeeod lkeeol dkedar rkedam` go under `o l d r`):** fits: 4 of 4 in the order of the row, 261 of 20,000, `okeey lkeey` in the book seven times; does not fit: neither `d` nor `r` gives the text before a gallows, the second and third step 0 places.
- **Hypothesis 6 (the third ring says twice the number of `e` 3 3 2 2 1 0):** fits: 12 words of 12, correlation of sheets −0.74, −0.46, −0.72, the row in the book 2 lines of 4,130; does not fit: 6 words of 18 outside the row, without a bench counted as two the row does not come out.
- **Hypothesis 7 (words with `e` beyond the line, with `a` before it):** fits: `e` by quadrants 10/13, 4/11, 4/12, 2/12, dealing 12 of 5000 and 3 of 20,000; does not fit: `saly`, `daiin`, the fourth ring reversed, the centre; the slope is what the words start and end with.
- **Hypothesis 8 (`f` or `p` by the ninth place of the row):** fits: 9 items of 9, before a bench `p`/`f` 3 of 4; does not fit: in the book the half does not hold (64.3 against 64.9 %), f49v 1 of 5; after recomputation 8 of 9 with clear ink.
- **Hypothesis 9 (the loop of a gallows is a state after a stretch):** fits: 39 free signs of 40, first ring 15 of 15 (0.5 %), other circles 0 of 43, f66r.73 to 76 `t` 8 of 8; the reading `tedar` it stands on and the `p` of `pchchy` RemoteFox confirmed on the scan (21 Dec 2026); does not fit: with `f` in `pchchy` 13 % of dealings would give the same.
- **Hypothesis 10 (a gallows selects the sign before it):** fits: after `l` `k` 689 of 742, hand 5 20 of 21; does not fit: after `y` `t` no, the folio after `y` writes `k` 9 of 10.
- **Hypothesis 11 (the sign before the line on f66r is a pointer and determines the end of the line):** fits: 11 lines of 20 against 0 of 38, of the closable 11 of 14 against 0 of 11; does not fit: hangs on the assignment of lines 73 and 74, outside f66r and f49v 4 of 14.
- **Hypothesis 12 (the inner wheel has positions 64° and 157°):** fits: the numbers on the rays of the sign 171, 12 positions of 720; does not fit: a position reaches the same sum at 33 dealings of 300, the proposed positions exclude each other.
- **Hypothesis 13 (the number of strokes in the signs `a` is a setting by stretch):** fits: correlation +0.76 and +0.79, f66r.58 to 62 five lines with `aiir` (6 of 200); does not fit: hand 1 −0.26, forms with `n` do not move on the folio.

**Further hypotheses from the reports:**

- **A quarter of a ring by the number of items is a line:** 6 words of 6 after the cut start with `d`, `s`, `q` (by chance 2.3 %); of the eight items before the cut only `daram` is a line end.
- **Words with a bare gallows stand at the bottom:** 5 of 5, dealing 9 of 5000; against: 4 words with `o` stand there too.
- **Before a gallows there are two classes of starts:** on the wheel 17 words of 24; after `-o` 3 of 3, after `-y` and `-l` half and half.
- **`d` after `-y` in the first ring is a sign like `q` in the lines:** 5 words of 7 (by chance 2 %); in the third ring 0 of 3.
- **A word returns the state in which it arose:** 79 % against 59 %; after recomputation words with a bench do not do it, without them 70 against 46 %.
- **`l`, `r`, `m` stand as a list:** places 2, 4, 8; against: after the `m` of the fourth ring stands `aiin`, which does not start a line.
- **A line is one turn:** fits for `q` (83 against 65.7) and `p`; for `s` it goes the other way (30 against 43.5).
- **The fourth ring is the back half of a word:** 20 of 30 items, none is `q`, `ch`, `sh`, `e`; missing are `al`, `ain`, `am`, `ody`, `os`.
- **A gallows in a bench is the `e` of the row:** 3 quadrants of 4 within 2°, but some of the 17 signs has it in 63 positions of 720; the rings do not write a compound sign at any of the 5 places.
- **`t` in the column opens a stretch with `t`:** f66r.73 to 76 `t` 12 times, `k` 6 times, even where the text forces `k`; f49v does not repeat it.
- **`k` or `t` goes with an item from the wheel, `f` or `p` with a stretch of the folio:** the gallows of the wheel stayed with 5 words of 5, `f`/`p` goes with the stretch for 3 of 3.
- **In a line `k` goes before `t`:** 1,379 pairs against 1,159; with the first word 1,521 against 1,482.
- **Eight signs with which the book does not write are for the middle of a word:** `x` stands at all three words of the column with `ol`; otherwise nothing.

**Limits:** Almost everything seen only after inspecting the wheel of 55 words; hypotheses 4 to 7 read the same words and the procedures are four compositions of the same findings.

**Files:** `data/results/2026-10-10_kolo_jako_navod/`, `scripts/figures/wheel_as_manual_figures.py`, `data/results/2026-10-11_wheel_as_manual_figures/wheel_as_manual_figures_run.txt`

#### Experiment 28: The folio through two wheels with a reduced alphabet

**Result:** Experiment 22 with the alphabet (`ch` `sh` as `e e`, `cth` as `e t e`, the `a` family one sign): the fourth ring carries 94.0 % of the signs of the folio (before 62.2 %), the turn has 12 blocks of 15. One alphabet no (index 0.0848; dealt ones give as much or more in 14.5 %), inversion no (44.4 % against 53.5 % of dealt), the word of the column no (1 block of 12, dealt 35.5 %). Only the coverage remained positive.

**Limits:** The planted folio gives 0.0875 and the dealt ones 5 %, so "one alphabet: no" is weak; one folio, 1,040 signs of output.

**Files:** `scripts/archive/analysis/f66r_reduced_alphabet.py`, `data/results/2026-10-11_f66r_reduced_alphabet/f66r_reduced_alphabet_run.txt`

## Brief for the next model

### What is sought

How the wheel on f57v is used by hand as an aid for encryption and decryption (f66r is most likely an instruction or a demonstration): a procedure of three to five finger steps that gives the same every time; not cracking and not a generator.

### How to think about it (RemoteFox's words)

"I'm not looking for a generator, I'm looking for an encryption/decryption aid"; rewrite rules (start, core, ending) and simple substitutions given by the geometry are expected; 11 Oct: the rules are pairs and are read as an inverse, the third and fourth ring turn.

### What not to do (I did it)

Do not start with statistics, do not look for the whole word on the wheel, do not discard a trace chosen after inspection (record it as a candidate), do not count two shared glyphs as a match, always say from how many cases, do not trust the transcription more than the scan.

### The method he wants

Take a measured regularity of the text (codes from `docs/FAKTA.md`: seam C16 and D6, sign at the start of a line A21 and A23, line end A28, gallows D18), write it as a table "what after what" and look for it on the wheel with all ways of reading.

### Suspicions on the table

The wheel as a seam table; the axis of the quadrant with counterparts (`k`/`t` around the ninth place, `f`/`p` on the axis); the centre as transitions; the fourth ring read every other place as the seam of hand 1; the wheel as a 17 × 4 table.

Further: the folio f66r (sign as a letter of the word, `x` with `ol`), families of words in the sectors, the transcription does not hold for signs read `r`, `s`, `a`, the third and fourth ring turn, the rules are pairs.

### What to work with

`scripts/figures/f57v_virtual_wheel.py` (steps `align`, `ray`, `same`, `word`, `clicks`, `settings`, `show`), straightened quadrants `images/teorie/f57v_ctvrtina_1.jpg` to `4`, `scripts/archive/analysis/f66r_rewrite_rules.py`, `scripts/archive/analysis/f66r_line_decoding.py`, `scripts/archive/analysis/f57v_seam_on_wheel.py`.

### How to hand in

Every finding on this page into the chapter Letter play: one sentence, a picture on the wheel with the transcription, one example step by step and right under it where it does not fit; success is a procedure that fits two independent things at once.

## Where it stands (8 Oct morning)

State as of 8 Oct morning, it changed later: a rule that would make f66r from the wheel was not found (23 theories, eight measurements by agents, five reviews).

Holds: the folio and the wheel share 169, 172 and `sh`; the seven words of the column have one template; `saly` and `saiin` stand next to each other on the wheel; the pairs of marks of the rings are common pairs inside words, offset 27 points (I87); the hooks of the fourth ring read `r` and `s` are one shape.

Fell: the column of words on the fourth ring (4 random folios of a hundred), the sign before the line as a setting (147 measures), the seam as a step along a ring and the row against the fourth ring, "the column is the dictionary of the wheel"; on the edge I81, I82, I83, I85.

## Letter play

A different way of working than measuring: places are collected where something fits on the wheel, and hypotheses about the use by hand, nothing is decided. RemoteFox's assignment from 8 Oct 2026: "Just look for whether anything fits anywhere, because awfully little will fit and there won't be any correlation."

### Rewrite rules

> !! **RemoteFox, 8 Oct evening, a correction of direction:** "Don't expect the whole word to fall out of it. I'm not looking for a generator, I'm looking for an encryption and decryption aid. At the very least I expect those rewrite rules to be there, not just that you find the word somewhere on the wheel."

**Result:** Fifteen pairs of the folio f66r (a word and the signs beside it) as examples of use; in eight words of fifteen at least one sign is directly a letter of the word (`y` in `rary` `saly` `fary`, `s` and `sh` in `sals` and `saly`, `f` in `salf`, `o` in `qor` and `qolsa`). Example `doly` = `d` + `ol` + `y` from the signs `x` and `t`.

- **P1:** the sign passes unchanged; eight words.
- **P2:** `x` gives `ol`; `ykeol`, `doly`, `qolsa`, elsewhere `ol` is not there, on the wheel they do not stand opposite each other.
- **P3:** `t` gives `d` in the first and `y` in the second quadrant; only `doly`, `qokal` does not fit.
- **P4:** `169` gives `d` in the first and `ar` in the second quadrant; only `dary`.
- **P5:** `e` gives `k` and `l` (second quadrant); only `ykaly`.
- **P6:** two consonants give consonant + `al` + consonant; `sals`, `saly`; `salf` half.

**Limits:** Fifteen pairs are few and P3 to P5 each stand on one word; a match of one letter is given by chance, which is why only `doly`, `dary` and `ykaly` are counted. The rules do not give mainly `a` with `r` or `l`, and `q`.

**Files:** `data/results/2026-10-08_f66r_rewrite_rules/f66r_rewrite_rules_run.txt`, `scripts/archive/analysis/f66r_rewrite_rules.py`

### Lines of the folio through the wheel

> ?? **RemoteFox, 8 Oct evening:** "Let's assume `dary` and the letter beside it are some setting, or maybe those two letters are a setting together (align the two letters on circles 2 and 4, something like that). Try to decode the words in the sentence after it…"

**Result:** Of three procedures none came out as a procedure. A line letter by letter through aligned signs: nothing readable for any of the seven words. The wheel from the inside out: `doly` (`ol` remains) and `rary` (`ar` remains), `fary` does not fit, for twelve words nothing. Words of a line as items under the sign of the line: 7 of 72 against about 6 without the influence of the sign; the two cases shown were chosen.

**Limits:** The row is not the alphabet of the text and the fourth ring has no `i`, `n`, `ch`, `sh` nor `q`.

**Files:** `data/results/2026-10-08_f66r_line_decoding/f66r_line_decoding_run.txt`, `scripts/archive/analysis/f66r_line_decoding.py`, I72

### Is the wheel a seam table?

Moved to the page of the wheel analysis, to the parts "Marks and word as an example of the seam rule" and "Neighbouring items of the wheel as a seam"; decryption by the last sign of the previous word is experiment 23.

### Geometry of the wheel

> !! **RemoteFox, 8 Oct evening:** "Above all it will all be given by that geometry and graphics. The middle defines the transition state: where do we use transitions to a state there? Where can you want to pass from one state to another and it will influence something?"

![The wheel f57v: boundaries of the quadrants of the row, the axis at the ninth place, counterparts across the axis and the rays of the centre](images/teorie/f57v_geometrie_ctvrtin.jpg)

**Result:** The alphabet of the row is one, the outputs four, and the quadrant says which applies. The inscriptions of the centre written along an arc lie on the boundaries of the quadrants, those written along a ray point to a place of the row (`aralarar` and `ocfhor okear` at `d`). Around the ninth place the signs stand symmetrically (`k` and `t`, `d` and `y`, `o` and `172`), on the axis `f` and `p`; `aralarar` backwards starts `raral`. The twelfth place of the row is not `r`, but a "rotated two" (RemoteFox on the scan), the transcription writes it elsewhere as `192` (f49v twice, f1r, f72r3); the row has seventeen different signs. The machine search for the shape over 215 scans did not work out; the way in which text enters is not known.

**Files:** `scripts/archive/f57v_geometry_figure.py`, `data/results/2026-10-08_f57v_geometry_figure/f57v_geometry_figure_run.txt`, `scripts/archive/analysis/f57v_sign_search.py`

### Cheat sheet

**Result:** A printout of where each sign beside the column words of f66r stands on the wheel and what stands on the same ray.

**Files:** `data/results/2026-10-08_f66r_letter_play/f66r_letter_play_run.txt`, `scripts/archive/analysis/f66r_letter_play.py`, `scripts/figures/f57v_virtual_wheel.py`, `data/results/2026-10-08_f57v_virtual_wheel/f57v_virtual_wheel_run.txt`

### Where something fits

**Result:** Ten places where something fits on the wheel; a piece of it is chance, because `ar`, `d`, `o` and `y` are abundant on the wheel.

- **1:** `saiin` (signs `o 195 l`) stands above the seam of the row, after the start line `saly`.
- **2:** `dary`, `rary`, `fary` live in a sector of 80° to 106° around the only `ar` of the fourth ring.
- **3:** `dary` a quarter of the wheel aside: under `f 169` stands `d` and before it `ar`.
- **4:** `ykaly` (`e 172`): under `y e 172` the fourth ring has `y l k`.
- **5:** `doly` (`x t`): the only `d o l` of the wheel is in the first ring.
- **6:** two inscriptions of the centre (57° and 226°) point at the `d` of the row and next to them stand all four words with the sign `d`.
- **7:** `ykeol`: `x`, `d` and `air` on the ray 146°, beside `okeely`.
- **8:** `qotesy`: under the `d` of the first quadrant `otey`, of the fourth `qokar`.
- **9:** `okeely` points at the seam of the row and shares with `ykaly` `k`, `l`, `y`.
- **10:** the sector 30° to 57° carries both words on `yk-`.

### What the turning showed

**Result:** The wheel has no position into which it would fall (at most five matches of the row with the fourth ring); signs as a setting compose a whole word only for `dary` (2 settings of 16) and `rary` (4 of 160), for the other words never. The fourth ring by 9° clockwise puts `r` + `ar` + `y` at 98°, but that `r` of the row is the twelfth place.

### Where nothing fits

**Result:** `salf`, `qolsa`, `sals`, `saly` do not fit, nor do the words on `-ary` (no inscription of the centre at the sector); for `doly` it is not measured whether the end of the arc `otardaly` lies above `t` and `x`.

### Hypotheses

- **H1:** the signs beside a word are an address, the word is read from what stands under and above them; fits `saiin`, `dary`, `rary`, `fary`; does not fit the words on `qo-`, `sal-`, `ykeol`, `raral`.
- **H2:** a quarter turn changes what stands under the signs; `dary`, `qotesy`.
- **H3:** with a finger clockwise from a piece of a word to the signs; `doly`, elsewhere not tried.
- **H4:** the sign beside a word is a place of the row at which an inscription of the centre points; `raral`, `ykeol`, `qor`, `qotesy`; does not fit `-ary`, `doly`, `salf`, `qolsa`.
- **H5:** the signs are a setting of the wheel; `dary` (2 of 16), `rary` (4 of 160), the others not.

**Limits:** `raral` in `aralarar` stands on the reading of the fourth sign as `l`.

## What is given

- **Folio:** on the left 15 words, beside them 34 signs, on the right 32 lines of text.
- **The column of words on the fourth ring** gave 8 words of 15 (I70), after the check it is not a finding (theory 3, I79).
- **Three special signs of the wheel in the column of signs:** `sh`, 169, 172; where the column takes them from cannot be decided (28 of 34 signs are in the row, 27 between the marks of the third ring; I71).
- **Seven words have one template** (consonant, `a` or `o`, `r` or `l`, consonant); for none of 116 fifteens of labels, for 0.07 % of random ones.
- **Not given:** that `rary` = `r` `ar` `y`, `fary` = `f` `ar` `y`, `salf` = `s` `al` `f`; it stands on an alignment that did not hold up.

## Theories

Theories without a section of their own:

- **6:** a line is an unfolding of what stands on the ray of its word; **no** (form 7.92 against 8.32, same core 1 against 2.75).
- **7:** the signs beside a word stand above its item after one turn; **no** (row at most 6 signs of 34 at dealing 7.0).
- **8:** lines carry parts of the column word; **no** (middle 25 against 25.5, same start 24 against 19.9; I72).
- **13:** the quadrants of the wheel and the inscriptions of the centre differ so as to give rules; **no** (seven features, the rarest 3.7 %; I73).
- **19:** the lines beside a word are variants of one sentence; **no** (f66r is in the form of lines 27 to 70 of 90 pages; I78).
- **21:** the sign is an angle; **no** (23 to 92 %), what remains is the observation that `saiin` stands above the seam of the row and in the column at `o` 195 `l` (I83).
- **23:** the words of the column are words from the edges of lines; **no as a finding** (words of the shape `dary`, `saly`, `doly` are last in the line in 51 %, but every word on `-ry`/`-ly` does that, 47 % outside the template, A28; I86).

## Theory 1: what a sign does to the lines

**Result:** **no as a rule.** The table "sign → what happens to the line" does not come out (of 147 measures under 5 % twelve, by chance about seven). Lines of the same sign are less similar to each other than random ones (50 pairs of words with the same core against 79.4); the loss of words ending with an item of the fourth ring stayed smaller and weaker (16 against 27.7; 7 %) and stands on an alignment that did not hold up. For nine signs with a single line the test sees nothing.

**Files:** I72, `docs/pozorovani/spojeni_radky.md`

## Theory 2: the seam as a turn of the rings

**Result:** **for hands 2, 3 and 5 not as a step along a ring; for hand 1 a weak trace.** Of 22,594 rules the wheel does not do better than a wheel with the signs dealt again (61 rare cells of 1,050, shuffled 51). A step along a ring it is not for hands 2, 3 and 5; the row and the fourth ring turned against each other also not (under 5 % two of 90 cells, by chance 4.5; I80). The only trace: the fourth ring read every other place says the seam of hand 1 (908 hits against 583), but it stands on the word `teodar` and by reading it comes out 0.75 % to 22 % (I81).

**Limits:** The test does not see a turn governing less than a tenth to a fifth of the words.

**Files:** I75, I80, I81, `docs/pozorovani/spojeni_otaceni.md`, `docs/pozorovani/spojeni_dva_prstence.md`

## Theory 3: is the match with the fourth ring chance?

![The sheet that the readers received: 24 signs of the wheel in random order](images/teorie/f57v_hacky_naslepo.jpg)

**Result:** **no.** An equally rare match is found by the search on 4.3 % of random folios (interval 2.5 to 7.3 %); two of the eight matches stand on a double reading of one hook, with a uniform reading 7 words of 15 fit and that is common. All six hooks of the fourth ring have a tail, they are one shape (four readers blind), but whether `r` or `s` the sheet did not decide (I79).

**Files:** `scripts/archive/analysis/f66r_match_calibration.py`, `data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt`, I79, `docs/pozorovani/spojeni_kalibrace.md`

## Theory 4: what the column words are made of

> !! The columns "item" and "how the word fits" in the tables of this and the next section stand on the alignment of the column of words with the fourth ring, which did not hold up (theory 3).

**Result:** **partly.** Only the template of seven words holds (`rary` `sals` `dary` `saly` `salf` `fary` `doly`): in the paragraphs of the book 0.6 % of words have it, among four-glyph labels 7.5 %. The last place of the template is filled by the sign beside the word (five times of seven), the first place is only another view of the alignment (4 words of 15 start with their item; 11.6 %). `dary` does not fit at all.

**Files:** `scripts/archive/analysis/f66r_column_words.py`, `data/results/2026-10-08_f66r_column_words/f66r_column_words_run.txt`

## Theory 5: where the column lies on the wheel

**Result:** **partly, and only if the alignment from theory 3 holds** (it did not). The column is the first quadrant of the fourth ring without the first two signs (`o`, `v`) and four items under the inscription of the centre `otodaram` (43° to 71°, the last item ends at 71.8°).

## Theory 11: pairs of marks in the text

**Result:** **weak.** Of 56 measures it came out that pairs from the wheel (`ol`, `ok`, `od`, `ar`, `ly`, `sy`) are pieces of words in both orders; whether it is a matter of the scribe of the wheel the test cannot tell, it is not the seam and a swap the test does not see. The marks of groups are offset on the scan: median 27 points, inside words 7, between items around 40 (I87).

**Files:** I76, I87, `docs/pozorovani/spojeni_dvojice.md`

## Theory 12: the scribe's transitions beside the wheel

![Hand 1, seam and ending against the start of the next word](images/spojeni/mezi_r1_psan.png)

**Result:** The groundwork is done, a diagonal in the order of the row is not there: for hand 1 20.5 % of the excess lies on the best diagonal against 21.7 % in a random order, the test saw a planted shift only from a fifth of pairs. Half of the seam does not fit on the row; of the 65 words of the wheel 22 have a core that hand 1 does not write even once.

**Files:** I74, `docs/pozorovani/spojeni_prechody.md`

## Theories 14 to 18: the columns themselves

**Result:** The column of words and the column of signs against each other, without lines of text (I77); of five tests the template of seven words remained.

- **14:** the signs beside a word are its variants; no (19 shapes against 17 at dealing).
- **15:** the column is running text; no, weakly (seam score 25 to 72 %).
- **16:** the number of signs goes with the word; the template yes, on seven words: all seven words of the template have exactly two signs (0.56 %, seen in advance).
- **17:** the signs of a group are glyphs of the word; the last yes for words with the template: the last consonant among the signs for 5 of 7 words of the template (0.4 %, seen in advance; over all 15 words 5.2 %), the first no.
- **18:** the column words are spelled out by the items of the wheel; a trace on the edge: `saiin`, `sa` `l` `y`, `dar` `y` are 3 words where equally rare words of the book give 0.7 (1.8 %).

**Files:** I77, I25

## Theory 22: the column words and the wheel

![The join of the first ring: saiin, the start line, the mark v, saly and soeos](images/teorie/f57v_zacatek_prvniho_prstence.jpg)

**Result:** **three whole words and their siblings, otherwise nothing.** Whole are (`saiin`, `saly` as `sa` `l` `y`, `dary` as `y` `dar`) and four more siblings by a letter beside (`rary` `fary`, `sals` `salf`); the average form of the column with the wheel 0.757 against 0.634 for equally rare words of the book. The eight words outside them are no closer to the wheel (0.669 against 0.640; 25 %). An exact match is had by three units of eleven: that many are had by 0.6 % of randomly drawn columns, without `y` `dar` 6 %. Shuffling the items: exactly `saly` 6 of a thousand (about 3 %).

**Limits:** The gaps between `sa`, `l`, `y` are on the edge (about 18 and 25 points, inside words 7, between items 38); `sal` as one piece was knocked down by the review.

**Files:** I84, I85

## Theory 20: sign as a count

**Result:** **a trace on the edge.** The place of the sign in the row is counted off from the end of the first ring: `saiin` at `o`, `qokal` at `r` (item `qokar`) and `ykeol` at `x` (item `shkeal`) fit, `rary` and `qor` at `y` and `dary` at `f` only by letter, seven words do not fit at all. After dealing three such matches come out in 1 to 2 %, over everything tried 3.6 %, on f49v no (I83).

**Limits:** It stands on the reading of the end of the ring as `saiin` and `dydas`; by the transcription it disappears.

**Files:** I83

## Theories 9 and 10: paragraphs of the folio

- **Theory 9:** the numbered sign is the second sign of a paragraph; **weak, after recomputation weaker.** 169 and 172 stand at the second lines of paragraphs on `t`, 195 does not; with all three 0.60 % (without 195 0.20 %), without the condition on `t` 5.65 %, on f49v only 164.
- **Theory 10:** the paragraphs are the same sentence in variants; **no** (0.223 against 0.214; 19 %). One thing holds: three lines on `sair` or `saiir` are second lines of paragraphs (0.20 %).

**Limits:** The conditions are chosen after inspection.

**Files:** I82

## Diary

The diary is in the archive: `docs/archiv/remotefox_analyza_spojeni_dokumentu_2026-10-13.md`, section "Deník".
- **04:51:** Page founded; three agents received theories 1 to 3, theories 4 to 6 she does herself.
- **04:58:** Theories 4 and 5 have a first result; theory 7 did not work out.
- **05:00:** Theory 6 did not work out; waiting for the agents.
- **05:25:** Calibration fixed: the match of the column with the fourth ring is at the level of chance.
- **05:28:** Theory 8 did not work out; waiting for the agents on theories 1 and 2.
- **05:35:** Theory 1 back: the table sign → what happens does not come out, recorded as I72.
- **05:38:** Paragraphs of the folio: the same sentence by paragraphs did not work out; theories 9 and 10.
- **05:40:** Second round of agents; the quadrants and the inscriptions of the centre she does herself.
- **05:43:** Quadrants of the wheel and inscriptions of the centre: nothing above the number of features tried, I73.
- **06:12:** The scribe's transitions beside the wheel: groundwork done, nothing, recorded as I74.
- **06:31:** Theory 2 back: the seam as a step along a ring no; the trace was not confirmed, I75.
- **06:36:** Theory 11 back: pairs of marks nothing, the test does not see a swap, I76.
- **06:42:** Third round: independent review of I67 to I76 and a narrowed test of two rings.
- **06:47:** Theories 14 to 18 on the columns of the folio do not come out; the template of seven words holds, I77.
- **07:02:** Theory 19 does not come out; counts of signs per word recorded, I78.
- **07:10:** Independent review back: nine places where sentences said more, fixed.
- **07:18:** The shape of the hooks of the fourth ring measured blind; all `r`, recorded as I79.
- **07:22:** The narrowed test of two rings back: they do not make the seam, recorded as I80.
- **07:32:** The trace "a step by two places" holds only with the rule of the first glyph, recorded as I81.
- **07:44:** Theories 9, 10, 20 and 21 recomputed by script, I82 and I83; traces on the edge.
- **07:47:** A section with a table added to theory 20; `-r aiin` strong for all three hands.
- **07:58:** Second independent review of I77 to I81: one wrong null, summary rewritten.
- **08:05:** Theory 22: form instead of exact match; the column closer to the wheel than words of the book, I84.
- **08:33:** Third review of I82 to I84: theory 22 was read more strongly than the numbers carry.
- **08:35:** Last computation I85: the column against 26 circular texts; f57v first, holds one place.
- **08:37:** Picture of the join of the first ring: the gaps suggest the word `saly`.
- **08:42:** Theory 23: the column words are words from the edges of lines, recorded as I86.
- **08:55:** Fourth review: theory 23 is the known A28; the summary counted one observation five times.
- **09:00:** Gaps at the start of the first ring measured in ink; the division was ours.
- **09:03:** Gaps between marks in groups measured in ink, recorded as I87.
- **09:16:** Fifth review of the gap measurement: `sal` is not one piece; fixed.
- **17:13:** New chapter Letter play: places where signs and pieces of words stand together.
- **19:29:** Letter play, second round: the virtual wheel, the centre of the wheel, points 6 to 10, H4 and H5.
- **19:40:** Correction of direction from RemoteFox: an encryption aid and its rewrite rules are sought.
- **19:56:** Lines of the folio through the wheel: three experiments, none gave a procedure.
- **20:07:** Is the wheel a seam table? The four strongest seams stand on the wheel as neighbours.
- **20:11:** Picture of neighbouring items of the wheel that are a strong seam of the text.
- **22:24:** Brief for the next model above; new section Geometry of the wheel with a picture.
- **22:33:** Question on the two `r` on the row; the crop is in the section Geometry of the wheel.
- **22:35:** RemoteFox: the twelfth place of the row is not `r`; paragraph rewritten.
- **22:46:** The twelfth place of the row is neither `r` nor `s`; ninth suspicion added.
- **22:59:** Correction of the reading of the wheel: the sign of the fourth ring is `y`; pictures regenerated.
- **9 Oct, 01:32:** New chapter The wheel is a decryption aid; working hypothesis and six experiments.
- **9 Oct, 02:12:** Axiom of the page and a description of Alberti's cipher with a picture; list of what of it may be ours.
- **9 Oct, 16:56:** Observations carried over into article topics, the TODO and the diary of the file.
- **9 Oct, 17:01:** The rotated 2 from the twelfth place of the row is elsewhere: 192 on f49v, f1r, f72r3.
- **10 Oct, 00:24:** Experiments 18 and 19: empty bands between the rings; aids without a second wheel.
- **10 Oct, 01:01:** Experiment 20: two wheels of two bands each; the cut fits the drawing on f66r.
- **10 Oct, 02:01:** Experiment 21: play on two wheels after RemoteFox's snapshot.
- **10 Oct, 02:19:** Experiment 22: sign as a setting nothing; line as a stretch of a ring only two.
- **10 Oct, 09:30:** Experiment 24: seven crackers did not find a procedure through the two wheels from a block.
- **10 Oct, 09:56:** Experiment 25: marks as rewrite rules do not give readable text.
- **10 Oct, 22:48:** Experiment 26: the seam rule as given; six hypotheses, no readable text.
- **11 Oct, 00:25:** Experiment 27: seven regularities sought on the wheel; no readable text.
- **11 Oct, 02:59:** Recomputation of experiment 27: 57 numbers of 519 differ; three sentences fixed.
- **11 Oct, 18:30:** The fourth ring turns; the substitution rules are pairs, an inverse is sought.
- **11 Oct, 18:37:** RemoteFox specified: the third and fourth ring turn; theories fixed.
- **11 Oct, 19:30:** Experiment 28: the folio through the wheel with a reduced alphabet; one alphabet did not work out.
- **12 Oct, 03:00:** The sign `e` on the wheel: experiment 28 recomputed, coverage 94 %, the reading does not come out.
