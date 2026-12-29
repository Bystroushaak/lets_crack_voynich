# Transitions in the text of one scribe, laid next to the wheel of f57v (8 Oct 2026)

Material for looking, for hypothesis 7 from the page `remotefox_analyza_kola.md` (RemoteFox: "pull the output of the same scribe and make statistics of transitions, then try to find it in those wheels"). It is not a test: these are tables of what follows what in the text, as pictures, and the same tables with axes in the order of the wheel. The only number with a null is for the diagonal, at the end.

The script `scripts/figures/scribe_transitions.py`, the printout `data/results/2026-10-08_scribe_transitions/scribe_transitions_run.txt` (all tables as numbers, all cores with counts), the pictures `images/spojeni/`. The numbers are copied from the printout. A run takes about two minutes. No independent review.

## How to read the pictures

- **Text:** paragraphs of one hand without the pages f57v and f66r and without the first line of each paragraph. Hand 1 (wrote the wheel) has 8,646 words, hand 2 has 9,277, hand 3 has 8,613, hand 5 (wrote f66r) only 476. The pictures of hand 5 are therefore almost empty.
- **The colour of a cell:** how many times more often the pair stands than the product of the frequencies of its row and column gives. Red more, blue fewer, grey-white as expected; the scale ends at eight times. **The number in a cell** is the count of pairs in the text. A dot or an empty place means that the pair was seen and expected fewer than five times.
- **The order of rows and columns** is computed so that rows that go with the same columns stand together. The construction is then visible as blocks.
- `∅` is the part of a word that is missing (a word without a prefix, without a core, without an ending).
- **Two forms of the text:** as written (files `…_psan.png`) and separate words, i.e. after taking off the sign before a line and cutting fused words (`…_rez.png`).
- Nothing is merged, `k` and `t` and `ch` and `sh` are separate. Only in the pictures in the order of the wheel are `f` and `p` one sign (the ninth place of the row has twice `f` and twice `p`).

## How strong each link is

![Bits that two parts of a word or two neighbouring words say about each other, four hands, two forms of the text](../../images/spojeni/souhrn_vazeb.png)

The strongest links are inside a word: for hands 1 to 3 neighbouring glyphs 1.42 to 1.74 bits and core with ending 0.84 to 0.90. The seam between words is an order of magnitude weaker and for hand 1 the weakest (0.15 bits against 0.27 and 0.25 for hands 2 and 3); across the end of a line there is nothing (up to 0.02). After cutting fused words everything strengthens a little. None of this is new (`docs/FACTS.md` D1, D19, E1, H11, A19); the numbers fit the earlier measurements, which is a check that I count the tables correctly.

## What words are composed of

![Hand 1: starts, the thirty most common cores and endings with counts](../../images/spojeni/casti_r1.png)

Hand 1: seven starts (half the words have none), 18 endings, 1,069 different cores, but the ten most common make half of the words. The blue column is the text as written, the orange dot the same after cutting fused words: cores then remain 503 and words without a core are added. All cores with counts are in the printout.

![Hand 5: starts, cores and endings](../../images/spojeni/casti_r5.png)

Hand 5 of 476 words. The most common endings are `-dy` and `-edy`, i.e. the endings of hands 2 and 3; hand 1 has at the top `-y`, `-ol`, `-aiin` and writes `-edy` five times.

The other hands: [hand 2](../../images/spojeni/casti_r2.png), [hand 3](../../images/spojeni/casti_r3.png).

## Inside a word: start, core, ending

![Hand 1: start and core, core and ending, start and ending](../../images/spojeni/uvnitr_r1_psan.png)

Three tables one under another. **Start → core** are two blocks: `qo`, `o` and `y` go with cores on a gallows (`k`, `t`, `kch`, `ke`), no start goes with cores on `ch` and `sh`, and `d` goes mainly with the empty core (916 of 1,381; `daiin`, `dar`, `dy`). **Core → ending:** cores with `e` take `-ol` and `-or`, the empty core takes `-aiin`, `-l`, `-r`, cores on `o` take `-dy` or nothing. **Start → ending** is almost entirely pale: the start does not know about the ending. This is known (D2, D3, G10); the picture is there so that all pairs can be seen at once.

The others: hand 1 after the cut [here](../../images/spojeni/uvnitr_r1_rez.png); hand 2 [written](../../images/spojeni/uvnitr_r2_psan.png), [cut](../../images/spojeni/uvnitr_r2_rez.png); hand 3 [written](../../images/spojeni/uvnitr_r3_psan.png), [cut](../../images/spojeni/uvnitr_r3_rez.png); hand 5 [written](../../images/spojeni/uvnitr_r5_psan.png), [cut](../../images/spojeni/uvnitr_r5_rez.png).

## Inside a word: glyph after glyph and the edges of a word

![Hand 1: a glyph and the next glyph inside a word; the first and last glyph of the same word](../../images/spojeni/glyfy_r1_psan.png)

At the top, what stands right after what inside a word. The table is almost only dark blue and dark red: most pairs are not written at all and a few are written all the time (`a` before `ii`, `i`, `r`, `l`, `m`; `o` before `r`, `l`, `k`, `t`, `d`; `q` before `o`). This is the rigidity below the level of the word. At the bottom the first glyph of a word against the last: pale, the edges of the same word know little about each other.

The others: hand 1 after the cut [here](../../images/spojeni/glyfy_r1_rez.png); hand 2 [written](../../images/spojeni/glyfy_r2_psan.png), [cut](../../images/spojeni/glyfy_r2_rez.png); hand 3 [written](../../images/spojeni/glyfy_r3_psan.png), [cut](../../images/spojeni/glyfy_r3_rez.png); hand 5 [written](../../images/spojeni/glyfy_r5_psan.png), [cut](../../images/spojeni/glyfy_r5_rez.png).

## Between words in a line: ending and start, the seam

![Hand 1: ending and start of the next word; last glyph and first glyph of the next word](../../images/spojeni/mezi_r1_psan.png)

Hand 1. The upper table (ending → start of the next word) is pale. In the seam below three things light up: after a word in `-o` the next begins with `r`, `l`, `k`, `t` (`o` → `r` 50 times, 4.8 would be expected), after `-s` with `a` (50 times against 8.1), and after `-r` and `-n` the next word almost never begins with `r`, `l`, `k`, `t`.

![Hand 2: ending and start of the next word; seam](../../images/spojeni/mezi_r2_psan.png)

Hand 2 has both tables more pronounced: after endings in `-y` comes `qo-` (after `-edy` 508 times, 248 would be expected), after `-aiin`, `-ar`, `-l`, `-r` not; in the seam `r` → `a` (244 times against 64) and `s` → `a`. The system is known (D4, D15); hand 1 has it weaker and with a different centre of gravity (`-o`).

![Hand 5: between words in a line](../../images/spojeni/mezi_r5_psan.png)

Hand 5: even from a few hundred words `r` → `a` and `n` → `o`, `sh` are visible, i.e. the seam of hands 2 and 3, not of hand 1.

**What changes after the cut** ([hand 1](../../images/spojeni/mezi_r1_rez.png), [hand 2](../../images/spojeni/mezi_r2_rez.png)): rows are added for words ending in `e` and `ch` (cut-off pieces like `che` before `k…`), the seam strengthens (hand 1 from 0.149 to 0.172 bits), the picture stays. The new rows are pieces of one word standing next to each other, not a new link between words.

The others: hand 3 [written](../../images/spojeni/mezi_r3_psan.png), [cut](../../images/spojeni/mezi_r3_rez.png); hand 5 after the cut [here](../../images/spojeni/mezi_r5_rez.png).

## Across the end of a line

![Hand 1: the same between the last word of a line and the first word of the next line](../../images/spojeni/radek_r1_psan.png)

The same tables, the same order of axes, but the last word of a line against the first word of the line under it. Pale: the seam breaks at the end of a line (E1). There are seven times fewer pairs than inside a line, so sparse cells are missing.

The others: hand 1 after the cut [here](../../images/spojeni/radek_r1_rez.png); hand 2 [written](../../images/spojeni/radek_r2_psan.png), [cut](../../images/spojeni/radek_r2_rez.png); hand 3 [written](../../images/spojeni/radek_r3_psan.png), [cut](../../images/spojeni/radek_r3_rez.png); hand 5 [written](../../images/spojeni/radek_r5_psan.png), [cut](../../images/spojeni/radek_r5_rez.png).

## The wheel: where in a word its signs stand

![Hand 1: signs of the row of seventeen and of the fourth ring in the order of the wheel, and where in a word the hand writes them](../../images/spojeni/role_r1_psan.png)

The places of the row of seventeen and of the fourth ring in the order in which they stand on the wheel; under each, how often hand 1 writes it and where in a word. The signs of the row divide into two kinds: `l`, `r`, `m`, `y` end a word (78 to 97 % of occurrences), `o`, `k`, `t` stand inside (71 to 79 %) and `d` begins a word (58 %). Grey places are numbered signs, words and `v`, `x`, `c`, which the hand does not write.

The other hands: [hand 2](../../images/spojeni/role_r2_psan.png), [hand 3](../../images/spojeni/role_r3_psan.png), [hand 5](../../images/spojeni/role_r5_psan.png).

## The wheel: words by parts

![Words of the wheel decomposed into start, core and ending, coloured by how often hand 1 writes that part](../../images/spojeni/kolo_slova_po_castech.png)

Every word of the wheel decomposed into start, core and ending; darker blue means a part that hand 1 writes more often, a white cell a part that it does not write even once. Of the 65 words of the wheel hand 1 writes the whole word for 30 (in bold). For 22 words the core is one that is not in its text: seven of the nine words of the centre (all except `ocfhor` and `okear`) and fifteen words of rings 1 and 3 (for example `rkedam`, `lkeeol`, `dkedar`, `soefchees`). The starts and endings are common for all words of the wheel; only the middle is peculiar.

## The wheel: the seam in the order of the row and the fourth ring

![The seam of hand 1 with axes in the order of the row of seventeen](../../images/spojeni/kolo_rada_sev_r1_psan.png)

The seam of hand 1, rows and columns in the order of the places of the row; after the gap the signs that are not on the row. If the next word began with a sign "a fixed number of places further round the wheel", the red cells would lie on one slanted line. They do not: the framed cells are the best such line (one place further) and it carries 20.5 % of the surplus. Half of the surplus of the seam lies in addition outside the row, at the signs `q`, `ch`, `sh`, `n`, `s`, `a`.

![The seam of hand 1 with axes in the order of the fourth ring](../../images/spojeni/kolo_prstenec4_sev_r1_psan.png)

The same in the order of the fourth ring. A sign that stands on the ring more than once (`l` five times, `r` three times) has more equal rows, so the pattern repeats; that is not a finding. The best line carries 7.7 %.

![The seam of hand 2 with axes in the order of the fourth ring](../../images/spojeni/kolo_prstenec4_sev_r2_psan.png)

Hand 2 in the same order. Around places 20 to 27 (`o r a t l s d y`) there is a piece of red right at the diagonal: `o` → `r`, `r` → `a`, `d` → `y`. The number for it is in the last section.

The other pictures in the order of the wheel (the file name is `kolo_<order>_<table>_r<hand>_<form>.png`):

- seam in the order of the row: hand 1 [cut](../../images/spojeni/kolo_rada_sev_r1_rez.png); hand 2 [written](../../images/spojeni/kolo_rada_sev_r2_psan.png), [cut](../../images/spojeni/kolo_rada_sev_r2_rez.png); hand 3 [written](../../images/spojeni/kolo_rada_sev_r3_psan.png), [cut](../../images/spojeni/kolo_rada_sev_r3_rez.png); hand 5 [written](../../images/spojeni/kolo_rada_sev_r5_psan.png), [cut](../../images/spojeni/kolo_rada_sev_r5_rez.png)
- seam in the order of the fourth ring: hand 1 [cut](../../images/spojeni/kolo_prstenec4_sev_r1_rez.png); hand 2 [cut](../../images/spojeni/kolo_prstenec4_sev_r2_rez.png); hand 3 [written](../../images/spojeni/kolo_prstenec4_sev_r3_psan.png), [cut](../../images/spojeni/kolo_prstenec4_sev_r3_rez.png); hand 5 [written](../../images/spojeni/kolo_prstenec4_sev_r5_psan.png), [cut](../../images/spojeni/kolo_prstenec4_sev_r5_rez.png)
- seam across the end of a line: row [1](../../images/spojeni/kolo_rada_sev_radek_r1_psan.png), [2](../../images/spojeni/kolo_rada_sev_radek_r2_psan.png), [3](../../images/spojeni/kolo_rada_sev_radek_r3_psan.png), [5](../../images/spojeni/kolo_rada_sev_radek_r5_psan.png); fourth ring [1](../../images/spojeni/kolo_prstenec4_sev_radek_r1_psan.png), [2](../../images/spojeni/kolo_prstenec4_sev_radek_r2_psan.png), [3](../../images/spojeni/kolo_prstenec4_sev_radek_r3_psan.png), [5](../../images/spojeni/kolo_prstenec4_sev_radek_r5_psan.png)

## The wheel: glyph after glyph and the edges of a word in the order of the wheel

![Neighbouring glyphs inside a word, hand 1, in the order of the row of seventeen](../../images/spojeni/kolo_rada_uvnitr_r1_psan.png)

What stands right after what inside a word, in the order of the row. Most pairs of signs of the row are not written inside a word at all (blue); red are `o` before `l`, `d`, `r`, `k`, `t`.

![Neighbouring glyphs inside a word, hand 1, in the order of the fourth ring](../../images/spojeni/kolo_prstenec4_uvnitr_r1_psan.png)

The same in the order of the fourth ring, where `a` and `s` are added.

![First and last glyph of the same word, hand 1, in the order of the row of seventeen](../../images/spojeni/kolo_rada_kraje_r1_psan.png)

The first glyph of a word against the last glyph of the same word in the order of the row. The table is sparse, because the signs of the row are either signs of the start or of the end, rarely both.

The others: neighbouring glyphs in the order of the row [2](../../images/spojeni/kolo_rada_uvnitr_r2_psan.png), [3](../../images/spojeni/kolo_rada_uvnitr_r3_psan.png), [5](../../images/spojeni/kolo_rada_uvnitr_r5_psan.png), in the order of the fourth ring [2](../../images/spojeni/kolo_prstenec4_uvnitr_r2_psan.png), [3](../../images/spojeni/kolo_prstenec4_uvnitr_r3_psan.png), [5](../../images/spojeni/kolo_prstenec4_uvnitr_r5_psan.png); edges of a word in the order of the row [2](../../images/spojeni/kolo_rada_kraje_r2_psan.png), [3](../../images/spojeni/kolo_rada_kraje_r3_psan.png), [5](../../images/spojeni/kolo_rada_kraje_r5_psan.png), in the order of the fourth ring [1](../../images/spojeni/kolo_prstenec4_kraje_r1_psan.png), [2](../../images/spojeni/kolo_prstenec4_kraje_r2_psan.png), [3](../../images/spojeni/kolo_prstenec4_kraje_r3_psan.png), [5](../../images/spojeni/kolo_prstenec4_kraje_r5_psan.png).

## Pairs of marks from rings 1 and 3

![Hand 1: where in the text the pairs of marks o d, l o, s y, l g, f o, a r, v r, o k, l y, y f and the triple d o l lie](../../images/spojeni/dvojice_r1_psan.png)

Every pair of marks at four places of the text of hand 1 (seam, inside a word right after each other, edges of the same word, seam across the end of a line), as they stand on the wheel and reversed; in a cell how many times it is seen and how many times expected. Almost all pairs are strong **inside a word**: `od` 712 times against 231, `ol` (marks `l o` reversed and `o l` from the triple) 1,586 times against 460, `ar` 400 times against 146, `ok` 1,080 times against 349. At the seam two stand out: `o` → `l` (39 times against 4.1; the second strongest cell of the seam of 121) and `o` → `k` (70 times against 23.8; the fifth). `s y` and `l y` stand out nowhere; `l g`, `f o`, `v r`, `y f` have so few occurrences in the text that the picture says nothing about them. The rank of each cell among the others is in the printout; how the pairs behave in detail is measured by another script (`scripts/archive/analysis/mark_pairs_in_text.py`).

The other hands: [hand 2](../../images/spojeni/dvojice_r2_psan.png), [hand 3](../../images/spojeni/dvojice_r3_psan.png), [hand 5](../../images/spojeni/dvojice_r5_psan.png).

## What is visible against the wheel and what is not

**The diagonal is not there.** The number: of the surplus of the seam between signs of the row (the weight of pairs that stand more often than expected) lies for hand 1 on the best shifted diagonal 20.5 %. When the same signs are dealt randomly along the row, the average is 21.7 % and that much or more in 54.6 % of dealings. In the order of the fourth ring 7.7 % against 8.6 % (that much or more in 64.8 %). For no hand, table or form of the text is the best diagonal rarer than 11.8 % of dealings (64 numbers).

**What the number can bear.** The rule "the next word begins with the sign four places further", written into the seam of hand 1, the number for the row names already from a twentieth of pairs, but distinguishes from a random order only from a fifth (4.4 % of dealings). For the fourth ring it names it from a tenth, but does not distinguish from a random order even at half of the pairs (9.5 to 14 %), because the signs stand at more places and every cell lies on many diagonals. So it is weak: a strong rule along the row would be seen, a weak one or one along the fourth ring not. The search of rules and turns is done by `scripts/archive/wheel_rotation_search.py`; this is only a companion to the pictures.

**The seam largely does not lie on the row at all.** Between signs of the row there is for hand 1 only 46 % of the surplus of the seam, for hands 2 and 3 only 22 and 28 %. The strongest pairs of the seam (`y` → `q`, `n` → `ch`, `s` → `a`, `r` → `a`) have at least one sign that is not on the row. That fits with the row not having `q`, `ch`, `sh`, `n`.

**What deserves attention:** in the order of the fourth ring lies for hands 2, 3 and 5 close to the diagonal (at most one place away) about twice as much of the surplus of the seam as in a random order: 14.7 % against 7.2 % for hand 2 (that much or more in 3.5 % of dealings), for hands 3 and 5 similarly (5.1 % and 2.4 %). The same for neighbouring glyphs inside a word (hands 2 and 3: 3.1 % and 2.8 %). It is carried by the pairs `r` → `a`, `d` → `y`, `a` → `r`, `o` → `l`: the stretch `o r a t l s d y` of the fourth ring has next to each other signs that stand next to each other in the text too. For hand 1, which wrote the wheel, it is not there (45 % and 32 %). Limits: it is ten numbers under 5 % of 64 (nine of them this band at the fourth ring), they are not independent (the same hand in two forms), it is carried by three or four cells and for the band I did not do a check with a planted rule. I read it as "neighbours on the fourth ring are partly neighbours in the writing", similarly to I38 for the marks of rings 1 and 3, not as a rule of a shift.

**Pairs of marks look like pieces of ordinary writing.** `od`, `ol`, `ar`, `ok` are pairs that hand 1 writes inside words about three times more often than the product of frequencies gives, and `o` → `l` and `o` → `k` belong to the strongest cells of its seam.

**What is not visible:** no band or shifted line in the order of the row; nothing across the end of a line; nothing that would distinguish hand 1 as the scribe of the wheel (its seam is on the contrary the weakest and it does not have the band at the fourth ring).
