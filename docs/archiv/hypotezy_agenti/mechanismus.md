# Mechanism: machines that could produce the text of the manuscript

> !! **The [third review](../../pozorovani/recenze_2026-10-06.md) of 5 Oct 2026 changed how to read the conclusions about the machine S1 and about the period test.** The summary below, the synthesis box and "What follows from this" for the machines S1 to S3 are corrected according to it. Left uncorrected as a record: the table "Things tested further" (the grid by sheets is not "invisible" there, the test could not see it; the labels of S1 to S3 are built into the machine, not measured), "What came out, briefly" and the verdict for S1 (the seam between the exceptions is missing: S1 has 0.105 bits against 0.24 to 0.26), point 4 in "What the text says about the aid", the verdict "closest whole" in the summary table, and everywhere the numbers of the measure "ending → next core" (the null does not hold the edges of the line; with a null that holds them the manuscript has 0.054 in A instead of 0.030 and 0.112 in B instead of 0.082, so far only from the review).

RemoteFox's question: what aid with a state will produce a text with the measured properties and with labels where the same word stands by different things and the same thing comes out different every time? This page collects all the machines tried in one place: what the text requires of an aid, each machine with a drawing, an example, a measurement and a verdict, and at the end a summary table. The tests T1 to T7 stand by the machines and properties they test.

The tables inside the machines (which letter or syllable stands on which cell, which words are in the list) are invented: ordered by frequency in the written text, the most frequent onto the most frequent piece of the manuscript. The point is to make the procedure visible and to give the measurement something to measure; they are not estimates of real tables. In all the aids the word *aqua* is written, so that they can be compared. The examples are calculated by the scripts named at each group, so the drawn aid really gives the drawn words.

**What is measured against here.** The manuscript numbers on this page are from the text as it is written, i.e. with merged words not split; the exception is the [table against the cast manuscript](#summary-table-against-the-cast-manuscript) near the end. Since 4 Oct 2026 the measurement has one route with four forms of the manuscript and a table of measures for each of them: [How we measure](../../distributed/system.md). All the machines went through this route (second run 5 Oct): a typical machine has in the range of the manuscript 10 to 11 measures of 36, the best ciphers over a real text 16 to 20, the scribe's guide 25 to 30; another part of the manuscript (another hand and section) has 21 to 28 on the same scale, a sample of the same text 36 ([machine results](../../distributed/korpusy/vysledky_stroju.md)). Both summary tables at the end are earlier comparisons and stay as a record.

## Summary

- **A word** is a front piece, a number of `e` and a back piece. The front piece has about seventeen ordinary settings, the back about fifteen, but the parts are bound (0.56 to 0.74 bits) and the closed combinations form classes that three stops describe.
- **The vocabulary** is a vocabulary of words, not of syllables: 3,290 distinct words per 20,000, two thirds only once. This holds for the text as it is written: after a careful splitting of the merged words there are 1,894 distinct words, the vocabulary is as large as for syllables (in the first 10,000 words 995, syllables 545 to 1,362) and it corresponds to words only by the vocabulary continuing to grow, and by the share of words written once (A19, C10; `docs/pozorovani/odlity_korpus.md`). Even that is weak after the second review: the same is given by a stream of syllables where a few percent of neighbours are merged, and what the words written once are is being checked since 5 Oct. The word length is meanwhile narrow (variance 1.56 characters); the second piece of the word is a short appendage, not another syllable.
- **The line and the paragraph set nothing.** The [sheet](../../../PROPERTIES.md#page-sheet-forms-a-and-b) changes the frequencies of the pieces, not their order. Between the words runs a [seam](../../../PROPERTIES.md#seam-between-words) of one link, which breaks at the end of the line. The first word after a drawing in the middle of a line behaves like the first word of a line (`docs/FACTS.md` A35), so the unit is a continuous piece of writing, not a line of the page. A [label](../../../PROPERTIES.md#labels-and-pictures) is a word without a neighbour.
- **The manuscript has at once zero word linkage (0.005 bits) and unequal frequencies of cores** (the four most frequent make 45 to 53% of the words). Both are measured on the text as it is written: after a careful splitting of the merged words the linkage in form B is 0.033 (between full words 0.006) and four cores make 69% of the words (A19). A cipher written in the order of speech fails on linkage; a state changed after every word hides the order, but either leaves a trace (the ending betrays the next core) or flattens the cores.
- **In the earlier comparison of four bands the closest were the machines with a chain with an end stop** (O10, O2, M7 B): all four measures in the band of the manuscript at a spelling of 1.4 characters per input letter. They fail on the vocabulary, which they have three to four times smaller.
- **Shuffling whole words through a grid** knocks the linkage down without a trace of state (W3, W8, G1), but the [period test](../EXPERIMENTY_do_2026-10-29.md#je-v-textu-videt-kolo-s-periodou) does not find a 3 × 3 to 6 × 6 grid in the manuscript, and it does not repair the word length. A grid of fixed size is thus excluded only weakly (the test finds it only when the number of words did not change in copying) and a grid whose size changes by sheets the test, as it ran, could not see.
- **A [row of marks](../../pozorovani/rada_znacek.md)** (the column on f49v, the circle on f57v, the columns on f66r) leads nowhere as a key: the ciphers over it (M8 to M11), three aids built literally after f57v (F1 to F3) and the test T5 all fail.
- **As a description of word structure** three parts on one axis with stops (P6) and a rest position for the label (P2) hold up. As a cipher none of the 74 machines of the overview fits (P4 is the same as M7 A and seven machines were not measured on the summary measures; the remaining 66 went through the one measurement route, two forms of the Naibbe cipher, the scribe's guide and four controls).
- **Against the manuscript with split merged words** (`docs/pozorovani/odlity_korpus.md`, the table [at the end](#summary-table-against-the-cast-manuscript)) nothing fits either: S1 and its improvement drop out on the four cores, a grid over syllables fits into four bands by the median (after texts G1 for 8 of 13, G4 for 7 of 13; the order at the top thus cannot be determined after the cut). The points above and below are against the manuscript as it is written.
- **A chart with a word list and an abbreviation in one cell, a grid changed by sheets and rules of copying (S1, group h)** hides the order of speech, and that is the only thing it has from the mechanism. The core frequencies, the word length, the edges of the line and the labels it has from tables and rules read off the manuscript, and the same machine over shuffled words of the input comes out the same. It does not fulfil the seam even with a seam table copied from the manuscript (0.105 bits against 0.24 to 0.26); it lacks the words standing once (34% against 65%) and the sheet preference (a third). As the "closest whole", as we wrote it on 3 Oct, it does not hold after the [third review](../../pozorovani/recenze_2026-10-06.md).

> !! **No machine produces the whole manuscript.** Each fails on at least one of four things: the order of speech (word linkage), the frequencies of cores, the vocabulary size, the length of the spelling or of the word. The machines that fulfil the first two have a small vocabulary (discs with seventeen pieces manage about 860 words); the machines with a vocabulary of words have a different word length. The line, the paragraph, the label and the mark in the margin set nothing in the manuscript. In the measurement by one route (36 measures against four forms of the text) a typical machine has in the range of the manuscript 10 to 11 measures and nearly all fail on the seam and on the words written once. Whether the share of words written once holds up as a reason against a finite stock of words (discs, lists) is being checked since 5 Oct.

## What the text requires of an aid

The numbers are from measurements of the manuscript, [hands 1 / 2 / 3](../../../SCRIBES.md) of the paragraph text, unless said otherwise; the bits are over the same text shuffled within a larger unit. Details are at the groups of machines below and in `docs/pozorovani/krouzky.md`.

The table measures the text as it is written, with merged words not split. The splitting changes the rows on vocabulary size, word length, boundness of parts, word linkage, core frequencies and the seam; the sheet, the edges of the line and the stops hold (`docs/pozorovani/odlity_korpus.md`, table 1). Today's measurement route is in [How we measure](../../distributed/system.md); of this table only a part is in it so far (the seam, the coupling of pieces, the sheet in blocks of 300 words).

| property of the text | measured | what the aid must have |
|---|---|---|
| word structure | front piece (beginning, bench, gallows): 17 settings above 1% of words, covering 82%; back piece (everything after `e`): 15 settings, the 17 most frequent cover 94%; number of `e` none / one / two, without `e` 59 to 78%; 69 to 78% of words fall into the pattern | three parts: a disc with 15 to 25 positions in front, a disc at the back, a small counter of `e` |
| the parts are bound | front × back piece 0.56 to 0.74 bits, number of `e` with the pieces 0.12 to 0.49; a word carries 7.8 to 8.5 bits, three free parts would give 9.5 to 9.9, ten free places 12.5 to 13.1 | the parts must not be set each separately; ten rings do not produce the bond (M7b) |
| stops | table 17 × 3 × 17: 60% of cells used, of 555 promising 274 closed; three stops cover 78% of the closed with a precision of 87%; 3.1% of words fall into the closed ones; the closed cells form classes (variance 2.9, 60% in common) | stops between the parts by classes: the counter of `e` locked at a bare front piece, after `e` only back pieces on `o`, `d`, `y`, `s`, a bare final sign only after a bare front piece (P6) |
| word budget | information splits 1.4 + 5.3 + 2.2 bits (beginning, core, ending; FAKTA A11); the beginning is the whole state, of the ending 0.85 bits belong to the core | for the input at most five to six bits per word remain |
| vocabulary size | 3,290 distinct words per 20,000 ([form B](../../../MANUSCRIPT.md#two-forms-of-the-text-a-and-b)); words of languages median 3,442, syllables 1,114 | thousands of settings per word; a disc 17 × 3 × 17 (867 settings) is not enough |
| one-off words | 65 to 68% of distinct words only once; words of languages 57%, syllables 32% | the written word corresponds to a word of the text, not to a syllable |
| word length | variance 1.56 characters (words written by syllables 3.71); words from 1 / 2 / 3 pieces 57 / 27 / 4%, each further piece adds about one character (a syllable three and a half) | one setting per word and at most a short appendage (`o`, `y`, `l`, `d`, `s`) |
| [sheet](../../../PROPERTIES.md#page-sheet-forms-a-and-b) | sheet → back piece 0.126 / 0.131 / 0.120 bits, → front piece 0.156 / 0.143 / 0.087; by levels (hands together): quire 0.064, sheet 0.049, page 0.045, paragraph 0.042; real texts on a sheet 0.049 | a change of the preference for both ends of the word, in size like a change of topic; no special part per sheet |
| order of shares between sheets | rank correlation of the shares of back pieces of two sheets 0.68 to 0.75; the sorted shares change by 0.105 to 0.132; a turned disc gives a correlation of 0.07, a swapped one 0.00 | nothing is turned or swapped; what changes is how often which piece is written, not what it means |
| line | a line within a paragraph carries at most 0.027 bits; the first sign of the line → the pieces of the further words of the line −0.007 to 0.017 (a machine with a line key gives 0.09 to 0.16) | no line key, no counter, no strip by lines |
| [letter at the start of the line](../EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic) | an empty beginning of the first word 18 / 18 / 14% against 50 / 39 / 45% inside; extra `y`, `s`, `d`; the same value under each other 5.5 / 9.2 / 12.4% against 13.6 / 15.9 / 15.8%; a weak direction `d` → `q` → `y`, a fixed successor explains 26 to 31% of the steps | a rule of the scribe: a letter by the word it sticks to, and a different one than one line above (O10) |
| end of the line | last word without `e` 90 / 79 / 78% against 75 / 60 / 57%; ends in `m` 10 / 14 / 23% against 2 / 1 / 1%; as many distinct last words as inside | a form "before a pause" (without `e`, `-m`), not a special word or filler; no machine produces it other than by filler |
| first line of a paragraph | the first word begins with `p` 40 / 53 / 57%, `t` 22 / 20 / 24%; nothing about the paragraph (−0.015 to 0.005) | an ornamental beginning, not a paragraph key |
| [seam](../../../PROPERTIES.md#seam-between-words) | last sign → first sign of the next word 0.133 / 0.254 / 0.236 bits within a line; the word two further around zero; across a line break −0.015 to 0.004 | the state for the next word is read from the end of the word just written, one link, at the end of the line a return to rest |
| [word linkage](../../pozorovani/poradi_slov.md) | the previous word says about the next 0.005 bits, a core about a core 0.000 to 0.003, an ending about the next core 0.030 (A) to 0.082 (B) | the order of speech hidden; the state must not leave a stronger trace at the word boundary |
| core frequencies | the four most frequent cores make 45% (A) and 53% (B) of the words | unequal frequencies together with zero linkage |
| [echo](../EXPERIMENTY_do_2026-10-29.md#ozvena-vraci-se-stejne-jadro) | neighbours with the same front piece 10.4 / 8.7 / 11.2% against 9.8 / 8.9 / 10.1% in a shuffled line | no part that holds until the input moves it |
| [labels](../../../PROPERTIES.md#labels-and-pictures) | beginning `o-` before a gallows 80 to 90%; the first letter says nothing about the kind of thing (+0.005 bits, p 0.13); the end like the last word of a line (without `e` 90 and 84%) | a label is an ordinary word of the machine in the state "nothing before it" |
| length of the spelling | condition of the assignment: a scribe who saves parchment and ink does not write a spelling longer than about twice the input | at most about 2 characters per input letter |

## The word AQUA in all the aids

The length is the number of characters of spelling per input letter: the median of the measurement where there is one; an asterisk means it is calculated only on the sentence `AQUA VITAE BIS IN DIE`.

| machine | input | AQUA comes out | length | reads back |
|---|---|---|---|---|
| M1 disc with three circles | letters in pairs | `cham otar`, on the next sheet `chey qoty` | 1.81 | yes, whoever knows the position of the disc |
| M2 headword abbreviation | headword | `y`, on another sheet `eey` | below 1 | no: every word beginning with a vowel and ending with a vowel gives the same |
| M3 table cell | item number (34) | `okaiin` | below 1 | only with a list |
| M4 seam as a key | letters, two digits each | `dkeedy otain aedy qokal char qool okey oaiin` | 9.8* | yes, with a table |
| M5 net with a wreath | letters | `kol teedy char kar` | 3.8* | yes, with the net |
| M6 A syllables, disc per sheet | syllables | `ar cheokar` | 1.79 | yes, with a table |
| M6 B syllables, turns after a word | syllables | `al alkal` | 1.92 | yes, with a table |
| M6 C syllables, running key | syllables | `cheosar alchr` | 2.02 | with a table and the text of the key |
| M7 A two discs and a counter of `e` | syllables | `chor tey`, on the next sheet `cham teain` | 1.38 | yes, except for eight words |
| M7 B the same, turns after a word | syllables | by the word before it | 1.39 | yes, except for eight words |
| M7b a prism, a syllable as a number | syllables | `qo am` | 0.97 | yes, with a list |
| M7b b prism, a syllable by pieces | syllables | `e otii` | 1.25 | 98% of words |
| M8 wheel with four stops | letters in pairs | `otal okchey` (`okal kedy` when the scribe writes `k`) | 2.16 | yes |
| M9 sliding strip | letters in pairs | `rolky kcheal` on a line with the mark `r`, `pokal kedy` with the mark `p` | 2.18 | yes |
| M10 wheel with a pointer | letters in pairs | `okd okchey` at the start of a line | 2.21 | yes |
| M11 chart 17 × 17 with headwords | words | `ofol` (headword), spelled out `okal kedy` | 2.11 | yes, with the chart |
| F1 disc of seventeen marks of f57v | letters | `o d ‹172› o`, setting 4 `v k r v` | 1.0* | yes; the text of the manuscript only from 55% of the signs |
| F2 second ring against the fourth | letters | `v r l v` (quadrant 1), `otodal sheky o otodal` (quadrant 4) | 1.0* | no: 17 marks give 6 to 11 outputs |
| F3 table of items of f57v | letters in pairs | `okeeod` + missing (UA is not in the table) | | only 6 pairs |
| O1 a line mark sets the disc | syllables | `ochdy tes` | 1.40 | 94 to 99% of words |
| O2 chain with an end stop | syllables | `chor deaiin` | 1.37 | 94 to 99% |
| O3 strip by lines | syllables | `chor teaiin` | 1.37 | 94 to 99% |
| O4 paragraph key | syllables | `ksor eaiin` | 1.38 | 94 to 99% |
| O5 column as a second message | syllables | `ychor teaiin` | 1.37 | 94 to 99% |
| O6 filler at the margins | syllables | `y chor teaiin oly` | 1.71 | 94 to 99% |
| O7 seam as a check sign | syllables | `or pcheaiin` | 1.43 | 94 to 99% |
| O8 line counter | syllables | `chor teaiin` | 1.41 | 94 to 99% |
| O9 check word | syllables | `chor teaiin dal` | 1.52 | 94 to 99% |
| O10 chain and margin habits | syllables | `pchor deaiin` | 1.40 | 94 to 99% |
| P1 a label sets the disc | syllables | `chody teal` (drawing `ot…`), `cham teain` (drawing `ok…`) | 1.38 | yes |
| P2 rest position | syllables | `dy chcther` | 1.46 | yes |
| P3 swapped disc | syllables | `char teody`, on the next sheet `chody tel` | 1.38 | yes |
| P4 turned disc (= M7 A) | syllables | `chor tey`, `cham teain` | 1.38 | yes |
| P5 the front disc does not return | syllables | `chdy ter` at the start of a line, `otdy sher` inside | 1.39 | yes |
| P6 stops | syllables | `chdy teeos` | 1.35 | 82% of syllables |
| P7 grid on a table | syllables | `chol teel`, on the next sheet `chdy teeal` | 1.42 | 87% |
| P8 `e` as a carry | syllables | `chor teey`, `cham teeain` | 1.46 | yes |
| P9 sheet list | words | `cheeair`, on the next sheet `ctheeair` | 1.44 | yes |
| P10 two sets of discs | syllables | `chol kcheos` (hand 1), `qoky ykeam` (hand 2) | 1.44 | yes |
| W1 syllables of a word in a row | words | `chortear` (`chamteody`) | 1.46 | 3% of words unambiguously, the rest with the language |
| W2 turn after a word | words | `chortear` | 1.46 | with the language |
| W3 grid of words | words | `chortear`, elsewhere in the square | 1.46 | with the language and the grid |
| W4 abbreviation of a word | words | `chalqoeaiin` (`chrqoel`) | 1.21 | with the language |
| W5 list and spelling out | words | `yal` (`yr`) | 1.39 | 87% unambiguously |
| W6 syllables by disc | words | `chortear` | 1.46 | with the language |
| W7 nomenclator and abbreviation | words | `yal` (`yr`) | 1.17 | 97% unambiguously |
| W8 nomenclator, abbreviation, grid, seam | words | `yal`, elsewhere in the square | 1.17 | seam stripped in 90% of words |
| G1 square, a word in the window | syllables | `or cheokor`, in the square at the 3rd and 6th place | 1.7 | yes, with the grid |
| G2 square from halves of words | syllables | `chain ter` | 1.4 | 97% of words |
| G3 strip over two lines | syllables | `or cheokor` at the 2nd and 4th place of the upper line | 1.7 | yes |
| G4 grid by sheet | syllables | as G1 | 1.7 | yes |
| S1 chart, grid by sheets, copying | words | `kar` (in the list), in copying `ykar` after a word in `-y` | 0.89 | words of the list yes, abbreviations with the language |
| S2 chart with doubles | words | `kar`, `pkar` at the start of a paragraph | 0.91 | words of the list yes, abbreviations with the language |
| S3 chart on a chain | words | `kar` at the start of a line, in the middle by the word before it | 0.94 | 57% of words |

For M1 and M7 A the same word comes out different on every sheet, for M2 only a single ending remains of *aqua*, for M4 four letters take eight words.

## Machines

**How it is measured.** The machine writes the comparison texts from `data/period` (one from each language group; the number of texts is given at each group), 20,000 words from each, and the spelling is measured in the same way as the manuscript. The numbers are medians over the texts.

- **facts out of 21:** how many properties of the manuscript from the sieve `scripts/archive/facts.py` the spelling fulfils;
- **word linkage:** how many bits the previous word says about the next (the manuscript, as written, 0.005);
- **core linkage:** the same only on the cores of words (the manuscript 0.000 to 0.003);
- **ending → core:** how many bits the ending of a word says about the core of the next word over the same text shuffled in blocks of 300 words; a trace left by a state driven by the word just written (the manuscript 0.030 in A, 0.082 in B);
- **four cores:** the share of words made by the four most frequent cores (the manuscript 45% in A, 53% in B);
- **distinct words per 20,000** (manuscript B, as written, 3,290) and **words attested in B:** the share of written words that stand in the manuscript of form B;
- **length:** characters of spelling per input letter.

The limit for the length is a condition of the assignment: a spelling several times longer than the input would not be written by a scribe saving parchment.

## (a) Discs and tables from the original idea (M1 to M7b)

The figures are drawn by `scripts/archive/mechanism_figures.py` and every example in them is computed by the code; the samples in code blocks are computed by the same script (for M7b `scripts/archive/machine_prism.py examples`). The widths of the sectors of the outer disc in M1 are measured shares of cores. The samples in M1, M4 and M5 are on the sentence `AQUA VITAE BIS IN DIE` (water of life twice a day).

### M1. Cipher disc with three circles, turned once per sheet

![cipher disc: a fixed circle of letters and cores, a rotating disc of endings with beginnings; the spelling of the word AQUA on two sheets](../../../images/mechanismus/m1_kotouce.svg)

**What it starts from.** A word has a beginning, a core and an ending and each part behaves differently. The core is not governed by anything in the surroundings, so a fixed circle letter → core. The ending has a preference by sheets common to all cores, so a disc letter → ending, turned once per sheet; frequent letters then fall on different endings on every sheet and the "fashion of the sheet" arises by itself. The beginning does not carry the message and is governed by the last sign of the word before it ([seam](../../../PROPERTIES.md#seam-between-words)): the beginnings are printed on the same disc under the endings. The form without input (a palette that only produces words) is the "[procedure without readable content](../HYPOTHESES_2026-10-29.md#procedure-without-readable-content)" in `HYPOTHESES.md` and `scripts/archive/gen_e.py`; the checks in test T1 aim at it. RemoteFox's objection: whoever makes such an aid encrypts something with it; hence the disc here as a cipher.

**The aid.** A fixed circle of letters and cores and a rotating green disc of endings with beginnings; two circles of parchment on a pivot, one movable part. An alphabet of 18 letters (K and Q are written as C, V as U, Y as I, X and Z as S). The cores and endings are the eighteen most frequent in the manuscript, the layout of the letters is invented.

**Input.** Letters in pairs.

**State.** The position of the green disc (once per sheet) and the end of the last word.

**Step.**
1. Find the first letter of the pair on the outer circle; under it is the core.
2. Find the second letter on the outer circle; go inwards to the green disc, there is the ending.
3. Before the core `k` and `t` write the beginning that stands on the disc under the ending of the last word.
4. On a new sheet turn the disc.

**Example.** AQUA is `cham otar` on one sheet and `chey qoty` on the next. The whole sentence on two sheets:

```
cham otar otdy shar al oko kedy pchdy y
chey qoty qoto shy dy qokain okar pcho ol
```

Back (computed by the same script): `ACUAUITAEBISINDIEH`; an odd number of letters is padded with the letter H.

**What it produces.** A word structure of three parts, the seam, the preference of endings by sheets across cores, the same word by different things and the same thing different every time, a text that the [substitution of a sign for a letter](../HYPOTEZY_2026-10-13.md#zamena-pismen-kazde-pismeno-jazyka-ma-svuj-znak) does not break. A word of two letters can have at most 18 × 18 = 324 distinct words.

**What was measured.** 574 comparison texts were written with the disc (`scripts/archive/disc_cipher.py`, `data/results/2026-10-02_disc_cipher/disc_cipher_run.txt`). How much the core of a word says about the core of the next word: median 0.088 bits, at least 0.008, for 5% of texts up to 0.027, at most 0.574; the manuscript 0.000 (A) to 0.003 (B) and no text got that low. The same letters shuffled before the writing give 0.000, so the measure measures the order of letters. In the family of ciphers (section g, "pairs of letters", 63 texts): facts 13, word linkage 0.151, cores 0.055, ending → core 0.022, four cores 50%, length 1.81.

**Test T1: is the "weather" of the sheet a position on the circle?** The disc expects that the sheets described by the shares of the 16 endings lie in the plane of the first two principal axes on a ring and that there is one circular order of the endings in which every sheet has raised endings in one continuous arc. A text without content (`gen_e`, `gen_d`) expects independent preferences, i.e. a cloud without a ring and without an order. Measured by `scripts/archive/analysis/todo_mechanism.py t1`, printout `data/results/2026-10-02_todo_mechanism/todo_mechanism_run.txt`: the strength of the axes against words dealt at random, the ring (the variance of the distance from the centre divided by the mean distance; the ring is low, a cloud about 0.5), the arc (the share of held-out sheets whose raised endings form one arc in the order found on the other half) and neighbours on the circle (correlation of the preferences). Next to the manuscript three planted forms with the same sizes of units and the same variance: a disc with a window of 4, families (four groups of endings with a common preference), habits (each ending separately). In brackets the standard deviation of ten runs, after the slash the deviations above the random orders.

| | axis 2 / axis 1 | ring | arc | neighbours |
|---|---|---|---|---|
| hand 1, herbal A, 23 sheets | 0.44 | 0.35 | 0.09 / +2.0 | 0.20 / +3.4 |
| planted disc | 0.61 (0.09) | 0.35 (0.05) | 0.24 / +6.0 | 0.21 / +4.0 |
| planted families | 0.54 (0.18) | 0.49 (0.08) | 0.25 / +6.7 | 0.35 / +5.2 |
| planted habits | 0.66 (0.12) | 0.48 (0.06) | 0.03 / +0.3 | 0.03 / +1.1 |
| words dealt at random | | 0.58 (0.09) | 0.07 / 0.0 | −0.03 / +0.4 |
| hand 2, 28 pages of 8 sheets | 0.34 | 0.50 | 0.04 / +0.4 | 0.14 / +3.4 |
| planted disc | 0.61 (0.17) | 0.25 (0.05) | 0.18 / +6.2 | 0.10 / +1.9 |
| hand 2, 11 sheets | 0.31 | 0.13 | 0.10 / +2.6 | 0.29 / +3.0 |
| planted disc | 0.59 (0.21) | 0.26 (0.09) | 0.27 / +9.1 | 0.21 / +2.8 |
| hand 3, 22 pages of 6 sheets | 0.42 | 0.32 | 0.00 / −0.4 | −0.01 / +0.4 |
| planted disc | 0.57 (0.15) | 0.31 (0.11) | 0.08 / +2.0 | −0.01 / +0.4 |
| hand 3, 7 sheets | 0.48 | 0.41 | 0.00 / −0.2 | −0.06 / −0.2 |

`gen_e` and `gen_d` give axis 2 / axis 1 0.71 to 0.91, ring 0.42 to 0.53, arc 0.00 to 0.05, neighbours −0.07 to −0.01. 82 real texts in blocks of the size of the sheets of hand 1: ring median 0.55 (5% 0.39), below 0.35 only 2 texts, arc above chance 3 texts of 82, neighbours at least 2 deviations above chance 20 texts.

Result: **undecided, a pure disc was not confirmed.** Against many independent habits speak hands 1 and 2 (the preferences of endings hold together, neighbours 0.14 to 0.29 against 0.00 to 0.03 for habits). For the disc speaks only the ring at hand 1 (0.35, like the planted disc); the arc 0.09 lies at the border of chance, the disc gives 0.24. For hand 3 the test has no power. Closest to the numbers is "a few groups of endings with a common preference": the order found at hand 1 (`ey eey dy - eedy edy n ain y or am r l ar al ol`) puts next to each other the endings with `e` and the endings with `o` and `a`. Limits: the column of the widest empty sector is not distinguished and does not enter the conclusion; the ring of hand 1 lies exactly at the border of 0.35; a disc with a different window was not tried. From the other side this is confirmed by the measurement "turn, or swap of the disc" in group (d): a turned disc would break the order of shares between sheets, the manuscript holds it.

**Verdict: makes no sense.** Two letters in a row go in the order of speech and it is visible in the cores (0.088 against at most 0.003), the vocabulary has at most 324 words and the turning of the disc by sheets was not confirmed by T1.

### M2. Headword abbreviation, where the state chooses an interchangeable form

![conversion of a headword into a core and a class of ending, with examples](../../../images/mechanismus/m2_zkratka.svg)

**What it starts from.** From scribal abbreviation: a word cut off after the beginning and a mark for the class of the end (`-us`, `-um`, `-orum`), Tironian notes with a main sign and a sign of the ending, and Italian ciphers from the beginning of the 15th century with several interchangeable signs for a frequent letter (the Mantuan cipher of 1401). The historical details are from memory, unverified. The state (sheet preference, seam) chooses which of the equivalent forms is written.

**The aid.** A small table beginning of the headword → core and five classes of endings, each with several forms; a list of a few fixed marks for common words. One chart, nothing moves.

**Input.** A headword (a name, an ingredient, a property). Common words (conjunctions, prepositions) are written by one of the fixed marks.

**State.** Which form of the ending is worn on the sheet, the last sign, the place in the line.

**Step.**
1. Beginning of the headword → core (several letters to one core).
2. End of the headword → class of the ending.
3. Within the class take the form that is worn on the sheet and fits the next word.
4. The beginning of the word by the seam; `k` or `t`, as the hand goes.
5. Common word → mark (candidates `chedy`, `ol`, `daiin`, `aiin`, `or`).

**Example.** Beginning `c`, `g`, `q` → `k`; `r`, `l` → `lk`; `p`, `b`, `f` → `ch`. End in `-r`, `-s` → class R with the forms `ar`, `or`, `edy`; end in a vowel → class Y with the forms `y`, `ey`, `eey`. AQUA is `y` on a sheet where `y` is worn and `eey` where `eey` is worn. The headword *calor* on the sheet "ar": after a word in `-y` `qokar`, after a word in `-n` `okar`, as a label `okary`; on the sheet "edy" `qokedy`, `okedy`. The headwords *color*, *cor*, *guttur*, *crater* give the same. The line of a recipe `aqua et calor in gutture pone rosam cum melle ter die`:

```
sheet "ar":   y daiin okar ol oky chy qolkar chedy dy qotar oty
sheet "edy":  eey daiin okedy ol okeey cheey qolkedy chedy deey qotedy qoteey
```

It cannot be read back: `qokar` is *calor*, *color*, *cor*, *guttur*, *crater* and every other word from `c`, `g`, `q` ending in a consonant. It is a fingerprint, not a spelling: different things come out the same, because the conversion throws away almost everything, and the same thing elsewhere different, because the state supplied the form.

**What it produces.** The word structure, zero linkage (the common words are marks), a heavy head of the vocabulary from marks. It does not produce four cores as half of the words and clusters by sheets instead of by pictures (FAKTA H5, H6). Of the headword it carries about three to five bits from the core and two from the class of the end, i.e. one to two letters of five to six.

**What was measured.** Median 17 of 21 facts over 63 language groups; but the same score is given by the abbreviation also over noise without a language, and in the cores the order of the headwords remains (`HYPOTHESES.md`, section "[Headwords in abbreviation](../HYPOTEZY_2026-10-13.md#hesla-ve-zkratce)"). A rare headword written more fully or two headwords without a space repair the share of one-off words and break other things.

**Test T2: words that do not follow the fashion of their ending.** M2 expects a small fixed set of marks that cluster in blocks of 200 words less than their parts predict (frequency of the core times frequency of the ending), the same in hands 2 and 3. Measured by `scripts/archive/analysis/todo_mechanism.py t2` on the 60 most frequent words of each hand; a "mark" is a word that is evenly spread and at the same time at least 2 deviations below the prediction.

| | evenly spread of 60 | below the parts | marks |
|---|---|---|---|
| hand 1 | 49 | 0 | 0 |
| hand 2 | 35 | 1 (`ol`) | 0 |
| hand 3 | 49 | 5 | 5: `chedy` (1.17 against 2.06), `ol` (0.85 against 1.58), `chckhy`, `air`, `okair` |
| `gen_e` | 49 | 2 | 2: `ain`, `chody` |
| `gen_d` | 48 | 2 | 2: `ol` (1.38 against 2.59), `chckhy` |
| hand 3 shuffled | 55 | 0 | 0 |
| abbreviation M2, Latin / Italian | 57 / 54 | 3 / 3 | 3 / 3 |

Hands 2 and 3 have no common mark; in hand 2 `chedy` and `ol` go with their ending (correlation +0.57 and +0.51), in hand 3 not (+0.29 and +0.05). Hand 2 has among the 20 most frequent words an unusually small number of evenly spread ones (0.25; of 409 texts 8 are as low). The check of planted marks in the abbreviation M2 failed; after the repair (`docs/pozorovani/dluzne_testy.md`, section 5) the test finds fixed marks in only 13 of 48 cases and falsely marks nothing. Result: **undecided.** The five marked words of hand 3 correspond to a text with four to eight fixed marks, but `gen_d` without content marks two of them (`ol`, `chckhy`) and the test has little power.

**Test T4: do the endings have classes?** M2 expects that the same rare core has on different sheets an ending of the same class, and that after merging the endings into 4 to 6 classes the agreement jumps from 0.28 to 0.35 above 0.5. Measured by `scripts/archive/analysis/todo_mechanism.py t4` (cores of at least three characters with 2 to 6 occurrences, the classes searched on half of the cores and measured on the other; in brackets the 95% of random partitions). Variant (b) takes only 12 full endings.

| | pairs | without merging | 4 classes | 5 classes | 6 classes |
|---|---|---|---|---|---|
| (a) hand 1 / 2 / 3 | 768 / 481 / 592 | 0.34 / 0.35 / 0.31 | 0.63 / 0.67 / 0.65 (0.42 to 0.48) | 0.61 / 0.52 / 0.58 | 0.58 / 0.49 / 0.54 |
| (a) `gen_e` | 436 | 0.29 | 0.48 (0.38) | 0.46 | 0.45 |
| (b) hand 1 / 2 / 3 | 454 / 317 / 436 | 0.30 / 0.23 / 0.23 | 0.47 / 0.34 / 0.40 (0.30 to 0.40) | 0.45 / 0.29 / 0.37 | 0.39 / 0.23 / 0.27 |
| (b) `gen_e` | 356 | 0.26 | 0.29 (0.33) | 0.25 | 0.24 |
| (b) hand 3 + planted classes 100 / 50 / 25% | 436 | 0.34 / 0.17 / 0.15 | 1.00 / 0.31 / 0.23 | | |

Real texts have a median of 0.77 without merging, 0.85 with 5 classes. The numbers in (a) are made by a partition "almost everything in one class and `n`, `r`, none separately"; in (b) it is above chance, but it does not reach the band of the texts. The common classes of hands 2 and 3 are `al ar am ain`, `ey edy`, `eey eedy`: endings with the same beginning, not interchangeable forms of one class of the end of a headword. The check after the repair (`docs/pozorovani/dluzne_testy.md`, section 5): where the rare core is one headword, the search for a class finds it (0.57 and 0.86), the manuscript has 0.38 to 0.49. Result: **the form M2 where the core is the whole headword in one shape and the ending its class is excluded;** the form where the core is the beginning of an inflected word the test does not decide.

**Verdict: makes no sense.** The form with the whole headword in the core is excluded by T4, the machine does not produce four cores as half of the words, and in addition it is improbable: a "fingerprint" of a whole book that cannot be read, nobody made at that time.

### M3. A word as a number or a cell of a table

![table core times ending as item numbers](../../../images/mechanismus/m3_tabulka.svg)

**What it starts from.** From numerical notations and tables: Cistercian numerals compose a number from one mark with four places, Greek and Hebrew numerals have their own letters for every place, the Tacuinum sanitatis has a thing in the row and the nature, degree and use in the columns (from memory). The word here is the number of an item, a value or the address of a cell; it is the only form of "the label is a coordinate or a value".

**The aid.** A table core × ending and a list of items. One chart, nothing moves.

**Input.** The number of an item in the list, a value (a degree, a dose) or the address of a cell.

**State.** Where counting starts from (page, sheet); otherwise none.

**Step.** The higher place or row of the table → core; units or column → ending; the seam and the line marks as an additional scribal layer.

**Example.** Under the number 34 in the list stands *aqua*: AQUA = `okaiin`. A series of items 34, 31, 32, 12, 47, 34, 58, 26, 35, 34:

```
okaiin okal okar oar chy okaiin shdy otor okol okaiin
```

Ten women on f80r as items 31 to 35 of a local list: the same "tens" `k`, different "units" `aly`, `ary`, `ar`, `an`, `olo`. Back, the word is found in the table and the list shows what is under the number; without the list a series of numbers remains.

![f80r: ten labels above a row of women in baths, numbered](../../../images/popisky/f80r.jpg)

**What it produces.** What no language has: 1.8 to 2.0 bits per sign, few endings on a stem, zero linkage, 9 bits per word (measured on [Roman numerals](../EXPERIMENTY_do_2026-10-29.md#text-z-cisel-psanych-rimskymi-cislicemi), FAKTA section L, `scripts/archive/numerals.py`). The same word by different things is a matter of course for numbers, frequent small numbers give a heavy head.

**What was measured.** Against: labels repeat within one ring (`okaly` three times in the ring of f72r2) and do not count even with an unknown beginning and direction (I15, I18); neighbouring words do not count (F19); the core knows 0.85 bits about the ending, the places of a number know nothing about each other (G10); a favourite ending of a sheet across cores would mean the same units from all the tens; there is nothing for a seam in numbers. The text of the page does not refer to the rare labels: of 24 rare labels of figures none stands on its own page (I13). Test T7 (group d) expects for classes or values more agreements between the labels of one drawing than a draw from the page gives; fewer came out.

**Verdict: makes no sense.** Labels repeat and do not count, the core and the ending are bound and T7 did not find agreements of classes; what holds is only the idea that the word is a notation, not a spelling of sounds.

### M4. Seam as a key

![square 5 × 5, a table of beginnings by the seam and the spelling of the word RE](../../../images/mechanismus/m4_sev.svg)

**What it starts from.** From the seam: the beginning of a word is governed by the last sign of the word before it, only within a line and forwards, also for words that stand once in the manuscript (FAKTA D1, D2, D5 to D7). Here that sign is the key: a row of a table in which the digit of the message is converted into a kind of beginning. The idea of a setting written directly into the text is in Alberti (1467; from memory); the basis is in `docs/archiv/hypotezy_agenti/koder.md` (family 4).

**The aid.** A square 5 × 5 (letter → two digits) and a table of five rows (last sign `y`, `n`, `l`, `r`, `s`, other, start of a line) and five columns (digits) with the kind of beginning in the cell (`qo-`, `o-`, a bare gallows, `ch-`, `d-`, `a-`, `l-`). One chart.

**Input.** Digits 1 to 5; a letter is two digits.

**State.** The last sign of the previous word; the scribe chooses it himself by what ending he took before, and it is visible.

**Step.** The row of the table by the last sign, the column by the digit, in the cell the kind of beginning of the next word; the rest of the word is free as in M1.

**Example.** After `-y`: 1 `qo`, 2 `o`, 3 `ch`, 4 `d`, 5 `l`; after `-n`: 1 `ch`, 2 `o`, 3 `d`, 4 `a`, 5 `qo`. The letter R = (2, 2): `okeedy` (2 at the start of a line), `otain` (2 after `-y`). `AQUAVITAE` are the digits 1 2 4 1 2 3 1 2 4 3 1 3 1 4 1 2 1 1; AQUA is the first eight words:

```
dkeedy otain aedy qokal char qool okey oaiin akeedy chtain chedy chkal oar dol okey oaiin chkeedy qotain
```

Back (computed by the same script): `AQUAVITAE`. For 9 letters 18 words are needed, 9.8 characters per input letter.

**What it produces.** The seam exactly in its peculiarities: the sign decides, not the word, the direction is forward, it holds also for one-off words, it breaks at the end of the line. At most one letter per two words, in the whole manuscript about 17 thousand letters.

**What was measured.** A pure table (every row only rearranges the same columns) asks for the same ordered shares of beginnings after every ending; but the most frequent beginning has 31% after `-y`, 41% after `-n`, 43% after `-s`, 24% after `-r` (D15). Hand 1 hardly has a seam (H11), a third of the book would carry nothing.

**Test T3: de-keying the seam.** Every word within a line is a pair (key = class of the last sign of the previous word, carrier = one of 8 kinds of beginning). For every key a relabelling of the carriers into digits with the largest gain from the previous digit and from the digit one back is searched on odd pages and measured on even ones. Against that: the seam chain within a page, words shuffled in the line, `gen_e` and a planted key (Latin and Italian through a square 5 × 5, pure and with a fifth of the words wrong). Measured by `scripts/archive/analysis/todo_mechanism.py t3`.

A preliminary step, the distance of the ordered shares from the common profile (in brackets what a selection gives: mean, maximum): hand 1 531 (34, 66), hand 2 821 (31, 64), hand 3 686 (33, 59), `gen_e` 1334; planted key pure 6 and 15, with a fifth of errors 47 and 79.

| gain in bits on the held-out pages | from the previous | one back | within a pair | across pairs | without relabelling |
|---|---|---|---|---|---|
| hand 1 | +0.002 | −0.010 | −0.017 | +0.009 | +0.006 |
| hand 2 | +0.046 | +0.002 | +0.037 | +0.054 | +0.056 |
| seam chain, hand 2 | +0.014 | −0.013 | +0.003 | +0.010 | +0.023 |
| hand 3 | +0.038 | −0.002 | +0.032 | +0.024 | +0.048 |
| seam chain, hand 3 | +0.003 | −0.015 | −0.002 | −0.008 | +0.006 |
| `gen_e` | +0.022 | +0.001 | +0.018 | +0.014 | +0.016 |
| planted key, Latin / Italian | +0.105 / +0.138 | +0.029 / +0.011 | +0.443 / +0.500 | +0.034 / +0.026 | +0.022 / +0.023 |
| the same, a fifth of the words wrong | +0.064 / +0.065 | +0.003 / −0.003 | +0.185 / +0.179 | +0.013 / +0.020 | +0.012 / +0.015 |

The test reads the planted key in 85 and 94%, with a fifth of errors in 81%. Result: **M4 does not hold.** The pure table fails on the preliminary step (531 to 821 against at most 79). The manuscript has no difference between the alignments (planted key 0.18 to 0.50 within a pair against 0.01 to 0.03 across pairs) and the relabelling lowers its gain instead of raising it; hand 1 has nothing. A side finding: for hands 2 and 3 the kind of beginning predicts the kind of beginning of the next word by 0.03 to 0.04 bits more than the seam explains, and shuffling in the line gives zero. Limits: the tried form has 5 digits, 8 kinds of beginning and an alignment from the start of the line; a letter crossing the end of the line would erase the difference of the alignment and only the argument with the relabelling would remain.

**Verdict: makes no sense.** The spelling is ten times longer than the input, the ordered shares of beginnings after different endings differ ten times more than a table allows, and the de-keying found nothing.

### M5. A net with a rotating wreath of endings

![a net of three circles and eight directions with a wreath of endings, the spelling of the word AQUA by letters](../../../images/mechanismus/m5_sit.svg)

**What it starts from.** From RemoteFox's idea: the scouts' "spider web" and a square with windows, only instead of letters cores and endings and turning by endings.

**The aid.** A net of three circles and eight directions, in each cell a letter; around it a rotating wreath with eight endings. One movable part.

**Input.** A letter.

**State.** The position of the wreath; it is driven by the ending of the word just written, it is visible in the text.

**Step.** Find the letter in the net; the circle in which it lies gives the core. Go from the letter outwards to the wreath: the ending that stands there is the ending of the word. Then turn the wreath until the ending just used is at the top by the mark.

**Example.** AQUA comes out `kol teedy char kar`: the same A first `kol`, then `kar`. `AQUAVITAE`:

```
kol teedy char kar chedy tedy chol kol ky
```

Back (computed by the same script): `AQUAVITAE`. A spelling of 3.8 characters per input letter.

**What it produces.** The same letter different every time, a text that cannot be broken by substitution. The net can make only 24 different words.

**What was measured** (`scripts/archive/analysis/rotating_web.py`, 635 texts written by the net in two layouts of letters and with three rules of turning). How much an ending says about the ending of the next word: the manuscript 0.034 to 0.048 bits, a net with letters dealt evenly 0.030 to 0.032; this measure does not exclude the net (it would exclude only a net with letters by frequency, 0.10 to 0.48). The endings after turning come out evenly (0.97 to 1.00 of the highest diversity), the manuscript 0.84 to 0.94. But on the neighbouring word the manuscript reacts mainly with the beginning: the last sign says about the beginning of the next word 0.2 to 0.36 bits, about the ending 0.03 to 0.05, and the latter is for the most part the colour of the line (an equally strong agreement of endings is at every other word; FAKTA P30). A wreath turned after a word would smear the preference for endings that holds for the whole sheet.

**Verdict: makes no sense.** The net can make 24 words against thousands in the manuscript, and what in the text follows the end of the previous word is the beginning (M4), not the ending.

### M6. A syllable cipher in three forms

![syllable cipher: splitting into syllables and three ways of shift](../../../images/mechanismus/m6_slabiky.svg)

**What it starts from.** From RemoteFox's idea: when two letters per word give a small vocabulary, take a syllable as the unit.

**The aid.** A table of cores (1,494 rows, that many different cores has [form B](../../../MANUSCRIPT.md#two-forms-of-the-text-a-and-b), ordered by frequency) and a disc of endings with 18 places. A chart and a disc; both the table and the disc move.

**Input.** A syllable, divided into the first half (everything up to and including the vowel: `qua`, `ca`, `lo`) and the second half (what remains: `r` or nothing).

**State.** The shift of the table and of the disc. The three forms differ in who determines the shift:
- **A:** the disc of endings turned once per sheet, the table stands (M1 with a syllable);
- **B:** the table is moved by the ending of the word just written, the disc by its core; the state is visible in the text;
- **C:** both shifts are determined by a syllable of another text read in parallel (a running key, in the figure *pater noster qui es*); the state is not visible in the text.

**Step.**
1. Split the word into syllables and the syllable into two halves.
2. The first half has a row in the table; add the shift and write the core.
3. The second half has a place on the disc; add the shift and write the ending.
4. Before a core in `k` and `t` write the beginning by the end of the last word.
5. By the form set the shift for the next word.

**Example.** AQUA is in A `ar cheokar`, in B `al alkal`, in C `cheosar alchr`. The sentence `aqua vitae bis in die`:

```
A  ar cheokar arar pcheosar pchdn lkeey chckhhar
B  al alkal okeeol pcheokar cheedain chekaiiin aikhor
C  cheosar alchr pchdn cheoekr okchodn lkor roiar
```

The tables are ordered by the syllables of a Latin herbal (`data/period/latin_herbarium_egerton747.txt`) as in `scripts/archive/cipher_family.py`.

**What it produces.** A vocabulary that is sufficient in size (there are thousands of syllables), a word from a core and an ending, about two characters per input letter, in B and C the same word different every time.

**What was measured** (50 texts written in the Latin alphabet, medians; the rows "syllables", "syllables, both circles turn" and "syllables, running key" in section g). A: word linkage 0.636, cores 0.521, 10 facts. B: linkage 0.001, cores 0.000, but ending → core 0.205 and four cores 15%, 11 facts. C: all three measures 0.000, four cores 9%, 12 facts.

**Verdict: makes no sense.** A writes in the order of speech, B leaves a trace of the state and flattens the cores, C flattens the cores; no form gives at once a heavy head of cores and a zero order.

### M7. Two discs of seventeen and a counter of e

![two discs of seventeen pieces and a counter of e between them; the spelling of the word AQUA by syllables on two sheets](../../../images/mechanismus/m7_dva_kotouce.svg)

**What it starts from.** From the measurement of the word shape in `docs/pozorovani/krouzky.md`: a word behaves as a front piece (everything before `e`: `qok`, `ch`, `ot`), a number of `e` and a back piece (everything after `e`: `aiin`, `dy`, `ol`). Across hands 1, 2 and 3 the front piece has 17 settings above 1% of words and the back 15. M7 divides the word where the measurement of the couplings divides it.

**The aid.** Three layers on one pivot: a front disc (17 front pieces `ch qok d sh ∅ ok o ot s qot k cth qo t yk yt y`, covering 82% of words in the pattern), a fixed small ring (17 beginnings of syllables on the outer track and 51 remainders of syllables in three tracks of the counter of `e`) and a back disc (17 back pieces `y dy aiin ol ar al or ain ∅ l o ody r am air s os`, covering 94%). Two parchment discs and a ring, two movable parts. The pieces are real, the layout of the syllables is invented (the most frequent part of a syllable of the Latin herbal onto the most frequent piece).

**Input.** A syllable: the beginning (consonants before the first vowel) and the remainder (from the first vowel). The Latin herbal has 49 beginnings and 190 remainders; the 17 most frequent beginnings cover 96% of syllables, the 51 most frequent remainders 92%. The rarer ones are written by a substitute syllable.

**State.** The position of the discs. **A:** the back disc turned once per sheet, the front one stands. **B:** the front disc is turned by as many places as the ordinal of the back piece just written, the back one by as many as the ordinal of the front piece.

**Step.**
1. Split the word into syllables and the syllable into a beginning and a remainder.
2. Find the beginning of the syllable on the outer track; one cell outwards is the front piece.
3. Find the remainder in the three tracks of the counter; the track gives the number of `e`.
4. Go from the remainder inwards to the back disc; there is the back piece.
5. Write the front piece, `e` and the back piece.
6. On a new sheet (A) or after every word (B) turn the discs.

**Example.** AQUA are the syllables *a* and *qua*: on the first sheet `chor tey` (*a* without a beginning gives `ch`, the remainder `a` in the outer track above `or`; *qua* gives `t`, the remainder `ua` in the middle track above `y`), on the next sheet with the back disc turned by 7 places `cham teain`. The sentence `aqua vite bis in die`:

```
chor tey kal qokain cthr chs ees
cham teain kr qokair cthaiin chal eeal
```

Back: `a qua vi te bis in die`; on this sentence 1.6 characters per input letter.

**What it produces.** Words of the shape that three quarters of the words of the manuscript have, a short spelling (median 1.38), in A back pieces changed by sheets, in B the same word different every time. The discs have 867 settings; eight words can be composed in two ways (`ol` is ∅ + `ol` and also `o` + `l`; likewise `or`, `os`, `ody`, `dy`, `y`, `o`, `s`) and the setting (∅, no `e`, ∅) writes nothing, so there are about 860 distinct words.

**What was measured** (50 texts written in the Latin alphabet, 20,000 words from each, medians; `scripts/archive/cipher_family.py`, `data/results/2026-10-02_cipher_family/cipher_family_run3.txt`):

| | A, per sheet | B, per word | manuscript |
|---|---|---|---|
| word linkage | 0.277 (at least 0.067) | 0.003 | 0.005 |
| core linkage | 0.032 | 0.002 | 0.000 to 0.003 |
| ending → core | 0.026 | 0.072 | 0.030 to 0.082 |
| four cores | 51% | 51% | 45 to 53% |
| distinct words per first 10,000 | 723 | 823 | 2,378 (A), 1,807 (B) |
| distinct words per 20,000 | 797 | 855 | 3,290 (B) |
| of them only once | 8% | 2% | 65 to 68% |
| facts out of 21 | 10 | 9 | |
| length | 1.38 | 1.39 | |

- **B has all four measures on which the other ciphers failed in the band of the manuscript.** It fails on the vocabulary (the share of one-off words, distinct words per 9,000, the coverage by the ten most frequent words), on bits per sign, on the preference for endings by sheets and on clusters of frequent words.
- **The vocabulary is about four times smaller than in the manuscript** and almost no word stands once.
- **The heavy head of cores comes for free here.** `qok`, `ok`, `k`, `yk` all have the core `k`, `qot`, `ot`, `t`, `yt` the core `t`, six pieces none; even with an even choice of all settings four cores make 32% of the words. The inequality is in the list of pieces, not in the text.
- **The front and back piece see each other in the manuscript** (0.56 to 0.74 bits); in form B they are moved by the previous word, so they should have nothing in common. In this run that is not measured.

Form A is the machine P4 in group (d) (the sheet measures for it are there), form B with a return to rest at the start of a line is O2 in group (c).

**Verdict: makes no sense.** A writes in the order of speech; B fits on four measures, but has a vocabulary about four times smaller and almost without one-off words. A fixed stepping by word that drives at least half of the words is moreover excluded by measurement: the search for wheel periods in the manuscript found no period from 2 to 40 and finds a planted wheel with 4 to 17 positions every time (`docs/pozorovani/periody_kol.md`).

### M7b. A prism with threaded rings

![a prism with ten rings at rest, the spelling of the word AQUA in two forms step by step and the result with a longer sentence](../../../images/mechanismus/m7b_hranol.svg)

**What it starts from.** A word can be decomposed into ten places and on each stands one of a few possibilities or nothing (`scripts/archive/analysis/slot_rings.py`, `data/results/2026-10-02_slot_rings/slot_rings_run.txt`, `docs/pozorovani/krouzky.md`); 69 to 78% of words fall into the decomposition. The number of sides of a ring is the number of possibilities above 2% of words, hence only the sizes 2, 3 and 6.

| place | sides of the ring | nothing: hand 1 / 2 / 3 | when counting it turns |
|---|---|---|---|
| beginning | nothing, `o`, `qo`, `d`, `y`, `s` | 45 / 36 / 42% | 1st |
| bench | nothing, `ch`, `sh` | 70 / 75 / 75% | 7th |
| gallows | nothing, `k`, `t`, `p`, `cth`, `ckh` | 58 / 50 / 47% | 4th |
| bench 2 | nothing, `ch` | 88 / 93 / 92% | 10th |
| number of `e` | nothing, `e`, `ee` | 78 / 61 / 59% | 6th |
| a/o | nothing, `a`, `o` | 35 / 58 / 47% | 3rd |
| number of `i` | nothing, `ii`, `i` | 84 / 84 / 79% | 9th |
| `d` | nothing, `d` | 94 / 71 / 78% | 8th |
| final sign | nothing, `l`, `n`, `r`, `s`, `m` | 40 / 50 / 46% | 2nd |
| `y` | nothing, `y` | 71 / 53 / 59% | 5th |

**The aid.** A wooden rod and ten rings of wood or bone (hexagonal, triangular, a tablet), the sides written in ink; ten movable parts, plus a chart with a list. There are 139,968 settings.

**Input.** A syllable, in two forms. **a, syllable as a number:** the syllables stand in the list from the most frequent and for each the setting of the rings is counted as on a counter (the fastest is the beginning, then by the last column of the table); the settings that write nothing or an ambiguous word (3,976) are left out. **b, syllable by pieces:** the beginning sets the four front rings (210 settings), the vowels three counts (26), the end the three back ones (24); the Latin herbal fits into them from 100, 99.9 and 99.99%.

**State.** None; the same syllable always comes out the same.

**Step.**
1. Split the word into syllables (in b further the syllable into a beginning, vowels and an end).
2. Find the syllable (in b each piece) in the list.
3. Turn the rings into the setting from the list; since the last word on average 2.7 (a) or 3.6 (b) rings turn.
4. Copy the sides facing you from left to right and leave out the empty ones.

**Example** (`scripts/archive/machine_prism.py examples`, lists from the Latin herbal):

```
a, syllable as a number
  a      2nd in the list              beginning on qo                          qo
  qua    65th in the list             a/o on a, final sign on m                am
b, syllable by pieces
  a      beginning nothing 1st, vowels a 3rd, end nothing 1st     number of e on e     e
  qua    beginning q 14th, vowels ua 9th, end nothing 1st         o, t, ii             otii

aqua vite bis in die
  a   qo am sal r sta s dtan          back: a qua vi te bis in die
  b   e otii yko oa skon or yaii      back: a qua vi te bis in die
AQUA with lists from another text (Legenda aurea):  a  dn sks    b  e skeeii
```

**What it produces.** Short words that all fall into the decomposition into ten places; in form a, for the most frequent syllables, one-character and two-character bits (`o`, `qo`, `d`, `y`, `s`, `l`, `ol`). Back: form a always, form b for a median of 98.3% of words (48 words can be written in two ways).

**What was measured** (50 texts written in the Latin alphabet, medians; `scripts/archive/machine_prism.py`, `data/results/2026-10-03_machine_prism/machine_prism_run.txt`):

| | a, number | b, by pieces | manuscript |
|---|---|---|---|
| facts out of 21 | 4 (at most 7) | 4 (at most 9) | |
| word linkage | 0.939 | 0.863 | 0.005 |
| core linkage | 0.028 | 0.317 | 0.000 to 0.003 |
| ending → core | 0.048 | 0.168 | 0.030 to 0.082 |
| place in the line → ending | 0.000 | 0.000 | 0.026 (A), 0.045 (B) |
| four cores | 61% | 40% | 45 to 53% |
| attested in B | 55% | 28% | |
| length | 0.97 | 1.25 | |
| distinct words per 10,000 / 20,000 | 838 / 1,114 | 810 / 1,062 | 2,378 (A) and 1,807 (B) / 3,290 (B) |
| of them only once | 32% | 30% | 65 to 68% |
| nothing in the place: beginning / bench / gallows | 13 / 100 / 71% | 21 / 99 / 57% | 36 to 45 / 70 to 75 / 47 to 58% |
| nothing in the place: number of `e` / a/o / number of `i` | 100 / 59 / 100% | 56 / 26 / 92% | 59 to 78 / 35 to 58 / 79 to 84% |
| nothing in the place: `d` / final sign / `y` | 100 / 26 / 97% | 99 / 60 / 94% | 71 to 94 / 40 to 50 / 53 to 71% |
| strongest coupling of two front / two back places | 0.004 / 0.014 | 0.017 / 0.037 | 0.36 to 0.40 / 0.59 to 0.66 |
| bits per word (if the places were free) | 7.9 (8.1) | 7.9 (9.7) | 7.8 to 8.5 (12.5 to 13.1) |

The coupling is the number of bits that two places of the same word share above the same after shuffling the second place among the words of the page (for a cipher of a block of 300). A check on hand 2: places shuffled each separately give 0.000 to 0.001; words from free rings with the shares of hand 2 too; a planted rule "`y` stands exactly when the final sign is at rest" gives a coupling of 1.000 only for that pair.

- **The order of speech is visible** (0.86 to 0.94 bits), more than for any cipher in the family.
- **The places of the word are almost independent:** the strongest coupling 0.04 (a) and 0.14 (b), in the manuscript 0.59 to 0.66.
- **Different rings turn:** a Latin text manages with the four or five fastest, the bench, `e`, `d`, `i` and `y` in form a hardly leave rest. The agreement in bits per word (7.9) only repeats what the syllables of Latin carry.

**Verdict: makes no sense.** Every ring carries its part of the input, so the places of the word come out independent, whereas the manuscript has them bound so that the back places behave as one piece with fifteen to seventeen positions, i.e. the disc from M7.

## (b) Ciphers over a row of marks (M8 to M11, F1 to F3)

In three places of the manuscript it looks as if the scribe wrote down a row of marks in a fixed order: the column before the lines of f49v (`p o r y e ɔ` three times), the circle of seventeen marks on f57v (`o l d r v x k m p @169 t r @170 @171 y c @172` four times round) and the columns on f66r. All three places are analysed in `docs/pozorovani/rada_znacek.md`, f57v as a sketch of the discs in `docs/pozorovani/f57v_nakres_kotoucu.md`. Here are the machines that use the row as a setting, and the test T5.

**Common to M8 to M11.**

- **An alphabet of 17 letters**, one under each mark: A B C D E F G I L M N O P R S T U (K and Q are written C, V and W as U, J and Y as I, X and Z as S, H is not written).
- **A word of the spelling is two letters of the input.** The first gives the front piece, the second the back piece. The pieces are real: seventeen front ones (`ch qok ok ∅ k s chckh yk lch lk olk qo qokch okch kch ol r`) and seventeen back ones (`dy y ain ar al ol l r or am n o s d ary aly ody`), chosen from the most frequent pieces of [form B](../../../MANUSCRIPT.md#two-forms-of-the-text-a-and-b) so that every composed word can be decomposed in one way. Of the 867 words that the pieces with zero to two `e` compose, 421 stand in form B.
- **The counter of `e`** is written off the top of the head between the pieces and says where the word of the input ends: no `e` = it does not end here, `e` = it ends after the pair, `ee` = it ends between the two letters, `eee` = the second letter is filler.
- **The layout is invented.** From the pages there is only the row of marks, its order and where it repeats. In the figures the layout is chosen so that AQUA gives readable words; in the measurement the most frequent letter of the text gets the most frequent piece.

The figures and examples are computed by `scripts/archive/mark_figures.py`, the measurement by `scripts/archive/cipher_marks.py`, printout `data/results/2026-10-03_cipher_marks/cipher_marks_run.txt` (63 texts, one from each language group, 20,000 words from each, medians). The samples are on the sentence `AQUA VITAE BIS IN DIE`; back they read as `ACUA UITAE BIS IN DIE`.

### M8. A wheel with four stops, switched by the gallows

![a wheel with a row of seventeen marks and a rotating disc with four stops k, t, p, f; the spelling of the word AQUA in two positions of the disc](../../../images/mechanismus/m8_kolo_se_zastavkami.svg)

**What it starts from.** On f57v the row stands four times round, each repetition above one figure. Here the four repetitions are four positions of the disc, i.e. four alphabets. It is switched by the gallows: the manuscript has four (`k`, `t`, `p`, `f`) and they stand almost only in the front piece.

**The aid.** A fixed circle with seventeen marks and letters and a rotating disc with front and back pieces and with four stops `k`, `t`, `p`, `f`. Two circles of parchment or thin wood on a pivot, one movable part.

**Input.** Letters in pairs.

**State.** The stop of the disc; it is told by the gallows of the last word, the form of which the scribe chose.

**Step.**
1. Find the first letter on the fixed circle; under it is the front piece.
2. Find the second letter on the fixed circle; under it is the back piece.
3. Between the pieces write the counter of `e`.
4. If the front piece has a gallows, write it as `k`, `t`, `p` or `f`, as you like, and turn the disc to that stop.

**Example.** AQUA is written A C U A. The disc stands at `k`: AC gives `ok` and `al`, the scribe writes the gallows as `t`, so `otal`; the disc is turned to `t` and UA gives `okchey`. AQUA = `otal okchey`; with `k` in the first word `okal kedy`, with `p` `opal qoen`, with `f` `ofal qokcher`. A sentence with gallows in the order t, k, p, k, f, t, k, k:

```
otal okchey pain qokn cheeary qofel otcheo qokam cheeey
```

**What it produces.** Four simple substitutions alternating by words according to the scribe's choice.

**What was measured.** Word linkage 0.419 (at least 0.061), cores 0.127, ending → core 0.147, four cores 32% (four alphabets spread the frequent letters over more pieces), distinct words 1,145, facts 6 (at most 10), length 2.16.

**Verdict: makes no sense.** The switching knocks the linkage down from the bare table (0.957) to 0.419, two orders are missing to reach the manuscript; in addition a small vocabulary and flat cores.

### M9. A sliding strip, the mark before the line is its position

![a fixed strip with marks and letters, below it a sliding strip with pieces of the word and six marks from the column of f49v; the spelling of the word AQUA at the start of a line](../../../images/mechanismus/m9_pasek_radku.svg)

**What it starts from.** From the column before the lines of f49v (`p o r y e ɔ | k s | p o 2 y e ɔ | @164 | p o 2 y e ɔ | d y e k y`): six marks repeat three times and at the second to sixth stand the digits 1 to 5. Here those are the six positions of the aid. Elsewhere a mark is written as the first sign of the line, which hardly repeats under itself (`docs/pozorovani/znacky_nastaveni.md`).

**The aid.** A fixed strip with seventeen marks and letters and under it a sliding strip with front and back pieces and with six marks `p o r y e ɔ` at the margin. Two strips of parchment, the narrower threaded through slits in the wider; one movable part.

**Input.** Letters in pairs.

**State.** The position of the strip 0 to 5; with a new line one cell further, at the start of a paragraph back to `p`.

**Step.**
1. On a new line move the strip and write the mark as the first sign of the line (`ɔ` the transcription does not know, it is written `s`).
2. Under the first letter is the front piece, under the second the back piece.
3. Between the pieces write the counter of `e`.

**Example.** AQUA at the start of the third line (the strip at `r`): `rolky kcheal`; with the marks `p`, `o`, `y`, `e`, `ɔ` `pokal kedy`, `okchd okeary`, `yokchody olked`, `echo okchey`, `srain cheody`. A sentence as the start of a line with the mark `p` and with the mark `y`:

```
pokal kedy kain dy cheeary qokel qokeor okchain cheeey
yokchody olked olkor kchd qokeey ykedy yker olor qokeeeain
```

**What it produces.** An extra sign at the start of the line that is never repeated one line below, and within the line one simple substitution.

**What was measured.** Word linkage 0.436 (at least 0.051), cores 0.098. Ending → core 0.068 is a defect of the measure: shuffling in blocks of 300 words carries the words to lines with a different shift; the check over shuffled letters has −0.105. The first sign of the line stands one line below again 0.00 times as often as chance gives (the manuscript 0.38 in A and 0.68 in B), two lines below 1.33 times (the manuscript 1.15 and 1.35); the second number follows from the eight-line paragraph and the cycle of six marks. Distinct words 1,710 (thanks to the mark glued to the first word), four cores 35%, facts 7, length 2.18.

**Verdict: makes no sense.** It writes in the order of speech and has a small vocabulary; as a rule for the first sign of the line it is the closest of the four, but a fixed cycle is stricter than the manuscript.

### M10. A wheel with a pointer: marks as digits, counting goes on

![a wheel with a row of seventeen marks and with pieces of the word under a fixed pointer; the spelling of the word AQUA by letters](../../../images/mechanismus/m10_kolo_s_ukazatelem.svg)

**What it starts from.** The row on f57v is written round; the marks are the digits 1 to 17 and a letter is the number of steps along the circle from the place where it ended last time.

**The aid.** One wheel on a pivot with three circles (marks, front pieces, back pieces) and a fixed pointer on a base; one movable part.

**Input.** Letters in pairs.

**State.** The mark at which the wheel stands; at the start of a line the last mark of the row (`@172`), otherwise the one at which the back piece of the last word ended.

**Step.**
1. The first letter: turn the wheel by as many marks as is the ordinal of the letter; under the pointer read the front piece.
2. The second letter: turn further; under the pointer read the back piece.
3. Between the pieces write the counter of `e`. Do not return the wheel.

**Example.** At the start of a line: A by 1 step (`ok`), C by 3 further (`d`), the word does not end: `okd`; U by 17 (the whole wheel, `okch`), A by 1 (`y`): `okchey`. AQUA = `okd okchey`; in the middle of a line after a word in `r`, `p` or `y` `chain qokealy`, `lks qokcher`, `ary kcheal`. A sentence, under it the same without turning (a bare table):

```
okd okchey chs lchs okeeal ykealy keor sody ykeeeol
okal kedy kain dy cheeary qokel qokeor okchain cheeey
```

**What it produces.** A front piece dependent on the back piece of the word before it; it was meant to hide the order of speech.

**What was measured.** Word linkage 0.579 (at least 0.116), cores 0.201, ending → core 0.362 and it stays even over shuffled letters (0.144): the state is written in the text. Four cores 28%, distinct words 786, facts 6, length 2.21.

**Verdict: makes no sense.** The back piece is counted from the front piece of the same word, so the word itself betrays its second letter and with the position of the wheel also the next front piece; the order is not hidden.

### M11. A chart with a table 17 × 17 and a column of headwords

![a sheet of parchment with a table 17 times 17 headed by the marks of the row and with a column of seventeen headwords; the spelling of the word AQUA by a headword and by spelling out](../../../images/mechanismus/m11_tabulka_s_hesly.svg)

**What it starts from.** On f66r beside the column of 34 marks stands a column of 15 words built like a table (`rary dary fary`, `sals salf saly`); the word ends with the mark at which it stands, 4 times of 15. In the first and third ring of f57v the marks stand in twos or threes and after them a word. Here it is a chart: a table whose rows and columns are the marks of the row, and a column of headwords.

![a column of marks and a column of words beside the text on f66r](../../../images/cisla/f66r_sloupec.jpg)

**The aid.** One chart: a table 17 × 17 (row = first letter, column = second, in the cell a front and back piece) and seventeen headwords, the most frequent words of the input, each with a word from the column of f66r (`sals dary salf fary qotesy doly saiin qolsa raral`) or from the rings of f57v (`soefchees rkedam ofol daiir opaiin shkeal sher okeeod`). Nothing moves.

**Input.** Words; a headword by the whole word, the others by pairs of letters.

**State.** None.

**Step.**
1. Is the word among the headwords? Write the word that stands by it.
2. Otherwise copy the cells for the pairs of letters and insert the counter of `e` between the pieces; fill an odd letter with filler (`eee`).

**Example.** In the Latin herbal *aqua* is the twelfth most frequent word and `ofol` stands by it; spelled out it would be `okal kedy`. The headwords in the figure: *et* `sals`, *in* `dary`, *est* `salf`, *cum* `fary`, *de* `qotesy`, *contra* `doly`, *ex* `saiin`, *ad* `qolsa`, *vel* `raral`, *eius* `soefchees`, *quod* `rkedam`, *aqua* `ofol`, *alii* `daiir`, *etiam* `opaiin`, *valet* `shkeal`, *si* `sher`, *per* `okeeod`. A sentence, under it with a chart where *aqua* and *in* are not among the headwords:

```
ofol kain dy cheeary qokel dary okchain cheeey
okal kedy kain dy cheeary qokel qokeor okchain cheeey
```

**What it produces.** Seventeen fixed frequent words and the rest as a bare table.

**What was measured.** Word linkage 0.922 (at least 0.370), cores 0.368, ending → core 0.415, four cores 41%, distinct words 532, facts 7 (at most 11), length 2.11.

**Verdict: makes no sense.** Without a state it fails as a bare table; headwords shorten the spelling, they do not hide the order of speech.

### Ciphers over the row of seventeen: comparison

The bare table is the chart 17 × 17 without headwords and without a state, from which M8 to M11 start. The checks (on every third text, 21 texts) run over the letters of the same text in random order.

| cipher | texts | facts out of 21 | word linkage | core linkage | ending → core | four cores | distinct words per 20,000 | attested in B | length |
|---|---|---|---|---|---|---|---|---|---|
| bare table 17 × 17 | 63 | 8 | 0.957 | 0.258 | 0.454 | 46% | 518 | 71% | 2.11 |
| M8 wheel with stops | 63 | 6 | 0.419 | 0.127 | 0.147 | 32% | 1,145 | 58% | 2.16 |
| M9 sliding strip | 63 | 7 | 0.436 | 0.098 | 0.068 (defect of the measure) | 35% | 1,710 | 56% | 2.18 |
| M10 wheel with a pointer | 63 | 6 | 0.579 | 0.201 | 0.362 | 28% | 786 | 55% | 2.21 |
| M11 chart with headwords | 63 | 7 | 0.922 | 0.368 | 0.415 | 41% | 532 | 64% | 2.11 |
| bare table without the counter of `e` | 21 | 8 | 0.626 | 0.120 | 0.279 | 64% | 258 | 81% | 1.78 |
| check: bare table / M8 / M9 / M10 / M11, shuffled letters | 21 | 9 / 8 / 7 / 8 / 10 | 0.000 to 0.003 | 0.001 to 0.016 | 0.012 / 0.008 / −0.105 / 0.144 / 0.017 | 27 to 46% | 859 / 1,299 / 2,147 / 866 / 891 | 55 to 69% | 2.13 to 2.23 |
| **manuscript** | | | 0.005 | 0.000 to 0.003 | 0.030 to 0.082 | 45 to 53% | 3,290 (B) | | |

- **All four write in the order of speech** (0.42 to 0.92). Four or six positions are not enough; M10 has a state after the word, but the word betrays its second letter.
- **The vocabulary is small:** two letters and the counter give at most 1,156 words; more comes out only thanks to added signs (the gallows in four forms in M8, the line mark in M9). The share of one-off words is not met by any cipher on any text.
- **The counter of `e` adds order:** the ends of words go regularly in speech (with it 0.957, without it 0.626). Without the counter the spelling is shorter (1.78) and four cores 64%.
- **Four cores in the band only the bare table has (46%),** and that by the layout: the most frequent letters got the most frequent front pieces. Every state that scatters the letters knocks the share down.
- **Length 2.1 to 2.2** is above the limit; for the larger part the counter may be responsible.
- **Checks:** over shuffled letters the ciphers satisfy 7 to 10 facts, more than over the real text; the number of facts thus does not say whether there is a text behind the spelling. In M10 ending → core stays even without a language (0.144): it is a trace of the aid.

Limits: the pieces and their count are from form B and the layout under the marks is set by letter frequency, which helps with four cores and harms with linkage. The order of speech and the small vocabulary no other layout will repair, because they follow from the word being two letters.

### F1 to F3. Three aids built literally after f57v

The page f57v looks like a sketch of a disc (circles from one puncture at the same step, a row of seventeen four times above four figures); the analysis of the page is in `docs/pozorovani/f57v_nakres_kotoucu.md` (script `scripts/archive/analysis/f57v_device.py`, printout `data/results/2026-10-03_f57v_device/f57v_device_run.txt`). The three aids take literally what the page offers. The alphabet of the input is supplemented: seventeen marks are seventeen letters of the Latin alphabet in order (`A B C D E F G I L M N O P R S T U`; H left out, Q and K as C, X and Z as S, Y and J as I, V as U); from the page there is only the order of the marks, the fourth ring and the items. The [sieve](../EXPERIMENTY_do_2026-10-29.md#sito-faktu) from the family of ciphers is not run on them: all three fail earlier, on the stock of signs.

#### F1. A disc with seventeen marks

![A disc of seventeen marks of the second ring of f57v rotating against a fixed circle of seventeen letters; the spelling of the word AQUA in four steps and another setting](../../../images/stroje/f57v_01_kotouc_sedmnact.svg)

**What it starts from.** The row of seventeen marks is the only thing on the page that looks like a scale; the four repetitions above the figures are four settings.

**The aid.** A fixed circle with 17 letters and a rotating disc with 17 marks in the order of the row; two circles of parchment on a pivot, one movable part.

**Input.** Letters of the Latin alphabet.

**State.** The turn of the disc 0 to 16; how much, the page does not say.

**Step.**
1. Set the disc (for the whole text, or by the figure).
2. Find the letter on the fixed circle.
3. Copy the mark that stands under it.

**Example.**

```
setting 0: A=o B=l C=d D=r E=v F=x G=k I=m L=p M=‹169› N=t O=r2 P=‹170› R=‹171› S=y T=c U=‹172›
AQUA -> A C U A -> o d ‹172› o
setting 4: AQUA -> v k r v
'aqua vitae est medicina omnium infirmitatum' (setting 0) ->
  o d ‹172› o . ‹172› m c o v . v y c . ‹169› v r m d m t o . r2 ‹169› t m ‹172› ‹169› . m t x m ‹171› ‹169› m c o c ‹172› ‹169›
```

Back on the text of the manuscript (setting 0; `r` read as D; the dot is a sign that is not on the disc):

```
f1r.1   fachys ykal ar ataiin shol shory cthres y kor sholdy
        L··S· SG·B ·D ·N··· ·AB ·ADS ·D·· S GAD ·ABCS
f58r.1  kor cholfy shofchy otoralchy chofchol sholy otaly dal m
        GAD ·ABLS ·AL·S ANAD·B·S ·AL·AB ·ABS AN·BS C·B I
```

**What it produces.** One mark per letter, words as long as the Latin ones and full of rare signs.

**What was measured.** The whole text of the manuscript read back: signs read 55% (Latin and Italian 100%), whole words 11%, distinct letters 12 of 17, the most frequent A 27%, 7 letters below 0.1%. The distance of the ordered frequencies from Latin 0.32 (two halves of Latin 0.01, Latin against Italian 0.05, against even 0.24).

**Verdict: makes no sense.** Half of the signs of the manuscript are not on the disc and seven marks of the disc (`v x c` and four rare shapes) hardly stand in the text; a language of seventeen letters would write each at least in 0.8%.

#### F2. The second ring against the fourth, as they stand on the page

![Three bands: letters, the marks of the second ring and under each mark what stands on the page in the fourth ring; the spelling of the word AQUA and the third quadrant](../../../images/stroje/f57v_02_dva_kotouce.svg)

**What it starts from.** The second and fourth ring have the same stock of marks (24 of 28). They are read literally as two discs in the drawn position: under each mark of the row is read off what stands in the fourth ring at the same angle. The setting is the quadrant (the figure).

**The aid.** Three circles of parchment on a pivot (letters, marks, the fourth ring), two movable parts.

**Input.** Letters. **State.** Quadrant 1 to 4.

**Step.**
1. Choose the quadrant.
2. Letter → mark of the row (as F1).
3. Copy what stands under the mark in the fourth ring.

**Example.**

```
quadrant 1: o>v l>l d>r r>r v>m x>m k>aiin m>aiin p>aiin ‹169›>d t>‹170› r2>c ‹170›>f ‹171›>s y>y c>l ‹172›>l   (11 distinct outputs)
quadrant 3: o>s l>s d>d r>y v>y x>dar k>dar m>dar p..‹170›>teodar ‹171›..‹172›>otodal   (6)
AQUA: quadrant 1 -> v r l v; quadrant 2 -> k x l k; quadrant 3 -> s d otodal s; quadrant 4 -> otodal sheky o otodal
'aqua vitae est medicina omnium infirmitatum' (quadrant 1) ->
  v r l v . l aiin l v m . m y l . d m r aiin r aiin ‹170› v . c d ‹170› aiin l d . aiin ‹170› m aiin s d aiin l v l l d
```

**What it produces.** Single signs and in the second half of the circle whole words; different letters give the same (`teodar` = L, M, N, O or P).

**What was measured.** Back on the whole text the output is 31, 43, 20 and 21% of the signs (quadrants 1 to 4), as a whole word 1 to 4% of the words. Quadrant 1 reads 32% of the signs, 9 letters of 17, the distance from Latin 0.50.

**Verdict: makes no sense.** The conversion cannot be read back (17 marks, 6 to 11 outputs) and from the text of the manuscript it reads a third of the signs.

#### F3. A table of items

![A table of groups of marks from the first and third ring with words, a column for each ring; the spelling AQUA: AQ is found, UA is missing in the table](../../../images/stroje/f57v_03_tabulka_polozek.svg)

**What it starts from.** The items "marks + word" in the first and third ring as a codebook: a group of marks (letters) → a word, column = ring = setting.

**The aid.** One chart, no movable part. **Input.** Letters in twos. **State.** The column.

**Step.**
1. Split the word into pairs of letters.
2. Each letter → mark of the row.
3. Find the line with the group of marks and copy the word from the chosen column.

**Example.** AQUA → AC UA → `[o d] [‹172› o]` → column of the 3rd ring `okeeod` + missing, column of the 1st ring `soefchees` + missing. Of 21 pieces of a longer sentence the table writes two:

```
'aqua vitae est medicina omnium infirmitatum', column of the 1st ring ->
  soefchees [UA?] . [UI?] [TA?] saly . [ES?] [T?] . [ME?] [DI?] [CI?] [NA?] . [OM?] [NI?] [UM?] . [IN?] [FI?] [RM?] [IT?] [AT?] [UM?]
```

**What it produces.** A word per pair of letters only for six pairs (AC, AG, BA, LA, ED, EO) and five letters.

**What was measured.** In a Latin text 5.8% of the pairs of letters are in the table, in an Italian one 9.1%. Back, the words of the table make 4.3% of the words of the manuscript, of which 3.7% `daiin` and `aiin`. The words of the items are not more often words of the text than other words of the circles (53% against 54%).

**Verdict: makes no sense.** It does not write most pairs of letters; as an enumeration "mark and word" it holds up, but there is no rule in it.

**Variant: marks as numbers of positions of two discs with pieces of the word.** The first mark is the position of the front piece, the second of the back (the assignment by frequency, the page does not show it). From the text 57% of words are read as two letters, the ordered frequencies of the front "letters" are 0.09 from Latin and of the back 0.14, the front and back share 0.65 bits (a Latin pair of letters 0.67). But that is a property of the words of the manuscript (M7), not of the page: the page does not give a connection of a mark with a piece, and two letters per word of five signs are a spelling 2.5 times longer than the input.

### Test T5: does the line key on f49v lead anywhere?

> !! **A row of marks as a line key leads nowhere.** The mark at the margin says nothing about the words of its line, neither on f49v, nor in general at the start of lines, and all three machines that use a line key (M9, O1, O8) leave traces that the manuscript does not have. What remains open is only why the marks are there (`docs/pozorovani/rada_znacek.md`).

![f49v, the upper half of the column: on the left pale digits 1 to 5, beside them a column of signs, on the right the text](../../../images/cisla/f49v_sloupec_nahore.jpg)

![f57v, circles; the second ring from the outside is a row of single signs](../../../images/cisla/f57v_kruhy.jpg)

**What is tested.** On f49v before each of the 26 lines stands one sign (FAKTA E18, `docs/pozorovani/cisla.md`). A mechanism with a setting by lines expects that the lines under the same sign are closer to each other (common cores, the profile of endings, the first word of the line); without a setting nothing. The same on f66r and f76r.

**Result.**

1. **Lines under the same sign** (`data/results/2026-10-02_todo_mechanism/todo_mechanism_run.txt`, section t5). On f49v they have a somewhat more similar profile of endings (0.537 against 0.463, p 0.07); the cores (p 0.25) and the first word (p 0.62) do not. On 26 lines the test has little power: it sees a planted influence of the sign with certainty only when it determines at least half of the words of the line. On f76r nothing (p 0.99 and 0.89); on f66r the signs cannot be paired with lines (34 signs beside 20 lines).
2. **Is the column a letter from the start of the line, written aside?** (`scripts/archive/analysis/margin_key.py`, `data/results/2026-10-02_margin_key/margin_key_run.txt`). The lines of f49v begin with `y`, `d` or `s` in only 12% (pages of the same hand median 38%, lower only 5 of 88), a stricter measure does not show a difference (46% against 47%).
3. **Does the mark say something about the content of the line?** (`scripts/archive/analysis/column_f49v.py`, `data/results/2026-10-02_column_f49v/column_f49v_run.txt`). Nothing: the best agreement (`oke` in the first word of 4 of 5 lines under `y`) comes out equally strong with shuffled marks in 600 of 5,000 cases.
4. **The mark as the end of the previous word** for the first word of the line: does not hold, the test had a power of 59 to 93% (`docs/pozorovani/dluzne_testy.md`, test 1).
5. **Lines of the manuscript by the first letter** do not differ after the first word (group c, "Lines by the first letter").
6. **The shapes of the marks** of the column against the circle of f57v on a scan in double resolution: neither `e` nor the small arc are in the row of seventeen (`docs/pozorovani/skeny_dluhy.md`).

![marks e and ɔ from the column of f49v against places of the circle of f57v and the column of f66r](../../../images/cisla/sloupec_kruh_e_obloucek.jpg)

After merging `f` = `p` and `@192;` = `r` the column is the row `p o r y e ɔ` exactly three times, with an insert `k s`, one rare sign and the remainder `d y e k y`; the cycles do not respect paragraph boundaries. The Arabic digits 1 to 5 stand at `o r y e ɔ`, `p` has no number: whoever added them read the row as the mark `p` and five numbered places.

| line-key machine | how it keys | what it would leave in the text | manuscript | verdict |
|---|---|---|---|---|
| M9 sliding strip | mark = shift of the strip, written as the first sign of the line | the same sign two lines below 1.33 times, one line below never | 1.15 and 1.35; 0.38 and 0.68 | makes no sense |
| O1 a line mark sets the disc | a letter at the start of the line sets the disc of endings | mark → endings of the line 0.158 bits | −0.007 to 0.003 | makes no sense |
| O8 line counter | the first sign of the line is the number of the line in a cycle | direction 51 sd, fixed circle 77% | 2.0 to 5.8 sd, 26 to 31% | makes no sense |

## (c) Machines from the margins of the line and the chain (O1 to O10)

> !! **The line and the paragraph set nothing.** A mark before the line, the gallows of the paragraph, the number of words or the shape of the last word say nothing measurable about the words of the line (at most 0.003 bits; a machine that keys this way gives 0.09 to 0.20). The setting happens once per [sheet](../../../PROPERTIES.md#page-sheet-forms-a-and-b), and for both ends of the word. Between the words runs a chain one link long, which breaks at the end of the line. A letter at the start of the line is a prefix chosen by the beginning of the word, not a setting. Of ten machines only two built on a chain with an end stop and a return to rest hold up (O2, O10): they are the only ones to hide the order of speech (0.007 and 0.010), but they have a small vocabulary (987 and 1,359 distinct words against 3,290).

Script `scripts/archive/machines_edges.py`, printout `data/results/2026-10-03_machines_edges/machines_edges_run.txt`, intermediate results in `data/results/2026-10-03_machines_edges/`. The numbers are bits above shuffling, [hands 1 / 2 / 3](../../../SCRIBES.md), paragraph text (hand 1 10,481 words in 27 sheets, hand 2 10,806 in 11, hand 3 11,703 in 8).

### What turns how often: the ladder (measured)

For each part of the word: how many bits about it are said by the sheet, the page within the sheet, the paragraph within the page, the line within the paragraph and the neighbouring word in the line (only words within a line), each step over words shuffled within the superior unit; beside it the place in the line (first, inside, last). The parts: beginning (`qo`, `o`, `q`, `d`, `y`, `s` or nothing), front piece, number of `e`, back piece by `scripts/archive/analysis/slot_rings.py` (words outside the pattern, 22 to 31%, are not counted for them), the first and last sign for all words.

| part | sheet | page | paragraph | line | neighbour | place in the line |
|---|---|---|---|---|---|---|
| beginning | 0.061 / 0.071 / 0.019 | 0.028 / 0.021 / 0.017 | 0.006 / 0.019 / 0.025 | −0.002 / −0.015 / 0.016 | 0.004 / 0.020 / 0.007 | 0.046 / 0.050 / 0.092 |
| front piece | 0.156 / 0.143 / 0.087 | 0.050 / 0.052 / 0.038 | 0.024 / 0.043 / 0.070 | 0.011 / 0.000 / 0.025 | 0.094 / 0.179 / 0.162 | 0.123 / 0.118 / 0.151 |
| number of `e` | 0.094 / 0.039 / 0.034 | 0.015 / 0.018 / 0.017 | 0.007 / 0.017 / 0.022 | 0.014 / 0.016 / 0.011 | 0.008 / −0.002 / 0.011 | 0.012 / 0.010 / 0.010 |
| back piece | 0.126 / 0.131 / 0.120 | 0.067 / 0.050 / 0.046 | 0.029 / 0.046 / 0.067 | 0.018 / 0.015 / 0.016 | 0.026 / 0.044 / 0.072 | 0.075 / 0.082 / 0.090 |
| first sign | 0.105 / 0.103 / 0.050 | 0.042 / 0.032 / 0.034 | 0.012 / 0.018 / 0.042 | 0.027 / 0.007 / 0.025 | 0.043 / 0.061 / 0.057 | 0.086 / 0.115 / 0.153 |
| last sign | 0.073 / 0.061 / 0.035 | 0.046 / 0.017 / 0.020 | 0.013 / 0.022 / 0.027 | 0.020 / 0.000 / 0.005 | 0.000 / 0.006 / 0.015 | 0.056 / 0.043 / 0.072 |

A check (hand 2, the back piece replaced by an invented value with eight possibilities): words shuffled across the hand give everywhere −0.003 to 0.008; one value per sheet shows only at the sheet (0.271), one per line at the line (0.228), a value copied from the neighbour at the neighbour (0.271) and at the line (0.293), an own value at the start of the line only in the place in the line (0.113). A chain thus shows even at the level of the line, not the other way round: the small number at the line in the manuscript is really small.

- **It changes most by sheets** and moves both ends of the word (back piece 0.12 to 0.13, front 0.09 to 0.16). The page within the sheet carries 0.015 to 0.067, the paragraph for hand 3 almost as much as the page.
- **The line within the paragraph at most 0.027:** the line sets nothing.
- **The neighbouring word** says about the front piece 0.09 to 0.18 bits, about the back 0.03 to 0.07, about the number of `e` nothing: one link of the chain sets mainly the beginning of the next word.

### The memory of the chain and the seam (measured)

| part | n+1 | n+2 | n+3 | across the line break | the first word under the first | the last under the last |
|---|---|---|---|---|---|---|
| beginning | 0.005 / 0.021 / 0.006 | −0.002 / 0.011 / 0.004 | 0.001 / −0.008 / 0.008 | 0.001 / −0.001 / 0.014 | 0.142 / 0.095 / 0.014 | −0.037 / −0.026 / −0.033 |
| front piece | 0.089 / 0.177 / 0.163 | 0.005 / −0.006 / −0.010 | −0.020 / 0.009 / −0.004 | 0.016 / 0.024 / −0.008 | −0.013 / 0.139 / 0.006 | −0.104 / −0.039 / −0.050 |
| number of `e` | 0.007 / −0.002 / 0.011 | −0.005 / 0.001 / 0.004 | −0.003 / 0.001 / −0.001 | −0.003 / 0.005 / 0.010 | −0.022 / 0.022 / 0.006 | −0.008 / −0.004 / 0.001 |
| back piece | 0.027 / 0.046 / 0.072 | −0.001 / 0.011 / 0.002 | 0.006 / 0.004 / −0.005 | −0.010 / 0.018 / 0.004 | −0.045 / 0.008 / 0.006 | −0.127 / −0.072 / 0.047 |
| first sign | 0.042 / 0.063 / 0.056 | 0.005 / 0.004 / 0.011 | 0.001 / −0.002 / 0.005 | 0.003 / −0.008 / −0.008 | 0.147 / 0.124 / 0.034 | −0.056 / −0.002 / −0.020 |
| last sign | 0.002 / 0.007 / 0.014 | −0.001 / 0.000 / 0.002 | 0.002 / −0.001 / −0.003 | 0.004 / 0.006 / 0.003 | −0.055 / 0.010 / 0.000 | −0.053 / 0.009 / 0.006 |

| seam | within a line | across the line break |
|---|---|---|
| last sign → first sign of the next word | 0.133 / 0.254 / 0.236 | −0.015 / −0.008 / 0.004 |
| last sign → beginning | 0.039 / 0.158 / 0.132 | −0.007 / −0.016 / 0.001 |
| back piece → beginning | 0.055 / 0.171 / 0.167 | 0.049 / −0.010 / −0.009 |
| back piece → front piece | 0.140 / 0.250 / 0.253 | 0.006 / 0.008 / −0.002 |
| front piece → front piece | 0.065 / 0.161 / 0.150 | 0.031 / 0.013 / 0.004 |
| back piece → back piece | 0.029 / 0.024 / 0.059 | −0.012 / 0.018 / 0.009 |
| back piece → number of `e` | 0.001 / 0.012 / 0.019 | 0.002 / 0.028 / 0.027 |

The chain reaches one word (n+2 around zero) and across the line break nothing goes; the state for the next word is read from the end of the word just written. The [seam](../../../PROPERTIES.md#seam-between-words) across the end of the line is broken completely even in further forms of the target and an extra letter does not replace it (`docs/pozorovani/dluzne_testy.md`, test 3). Edge pairs are about a thousand per hand, the columns at the edges fluctuate by about ±0.05; positive and stable are only the first sign and the beginning of the first word under each other for hands 1 and 2.

### Margins of the line: the first word, the first word of the paragraph, the last word (measured)

- **The first word of the line** (from the second line of the paragraph): empty beginning 18 / 18 / 14% against 50 / 39 / 45%; extra letter `y` 17% against 5% (hand 1), `s` 15% against 3% (hand 2), `d` 24% and `y` 22% against 3% (hand 3). The front piece differs from the inside by 1.1 / 1.4 / 2.2 bits, the back by 0.2 / 0.2 / 0.3, the number of `e` not at all.
- **The first word of the paragraph:** first sign `p` 40 / 53 / 57%, `t` 22 / 20 / 24%; back piece `ol` and `or` more often, `y` less.
- **The last word of the line:** without `e` 90 / 79 / 78% against 75 / 60 / 57%; ends in `m` 10 / 14 / 23% against 2 / 1 / 1%; begins with `d` 33 / 16 / 10% against 15 / 8 / 3%. For hand 1 `-l` decreases, for hands 2 and 3 `-r`. 33 / 41 / 49% of the last words do not fall into the word pattern against 19 / 22 / 28% inside.
- **Diversity:** of the first 1,209 / 1,038 / 888 words at the end of a line stand 658 / 508 / 569 distinct, inside 579 / 463 / 488, at the start 611 / 476 / 482; the ten most frequent make at the end 23 / 16 / 12%, inside 21 / 23 / 16%. The margin words are not from a short list.

### Does the margin word set the line? (measured)

How many bits a part of the margin word says about the parts of all the words inside the same line (or paragraph), within each page separately; the marks are shuffled between the lines of the same page and the line stays whole.

| margin part → parts of the line | beginning | front piece | number of `e` | back piece | first sign | last sign |
|---|---|---|---|---|---|---|
| first sign of the line | 0.000 / −0.001 / 0.003 | 0.017 / 0.002 / 0.015 | −0.006 / −0.002 / 0.003 | 0.001 / −0.006 / 0.006 | 0.009 / −0.005 / 0.012 | −0.003 / 0.002 / 0.003 |
| beginning of the first word | −0.006 / −0.002 / 0.005 | −0.001 / −0.009 / −0.006 | −0.003 / −0.002 / −0.004 | 0.001 / −0.013 / −0.014 | −0.010 / −0.008 / −0.001 | 0.001 / 0.000 / −0.007 |
| back piece of the last word | −0.007 / −0.006 / 0.000 | −0.007 / 0.021 / −0.009 | 0.006 / 0.002 / −0.003 | 0.009 / −0.006 / 0.012 | −0.010 / 0.004 / −0.001 | 0.001 / 0.006 / 0.006 |
| last sign of the line | 0.002 / 0.005 / 0.002 | −0.003 / −0.003 / 0.007 | −0.002 / 0.000 / 0.001 | 0.017 / −0.002 / −0.002 | 0.005 / 0.001 / 0.001 | 0.016 / −0.002 / −0.001 |
| first sign of the paragraph | 0.002 / −0.002 / 0.000 | −0.006 / −0.020 / 0.002 | 0.000 / −0.001 / 0.003 | −0.005 / −0.009 / −0.001 | 0.003 / −0.005 / −0.003 | 0.002 / −0.006 / 0.001 |

The shuffled manuscript gives −0.005 to 0.010; the machines that key by a mark 0.141 (O8), 0.158 (O1) and 0.092 (O4), the machines without a line key −0.005 to 0.008. The measure can find a mark and finds none in the manuscript. Last sign of the line → number of words in the line: −0.005 / 0.014 / 0.049 (O9 gives 2.244). An older version of the measure, which shuffled the words of the line instead of the marks, gave 0.020 to 0.029 even to machines without a key, because the words of one line are similar to each other; only the numbers in the table hold.

### Lines by the first letter (measured)

Do the words in a line differ by the letter with which the line begins? The lines of the paragraph text (at least three words) are divided by the first sign; in each group it is counted how often the words AFTER the first word have the most frequent endings, cores and the beginnings `qo-` and `o-`, against all lines of the same hand. Redistribution: the first signs are dealt again a thousand times among the lines of the same page. Script `scripts/archive/analysis/line_groups.py`, printout `data/results/2026-10-03_line_groups/line_groups_run.txt`. Hand 1:

```
     group  lines      -y    -dy   -edy  -aiin   -ain    -ol    -or    -al    -ar      -      k      t     ch     sh    qo-     o-  words
     all     1435     19%     6%     0%    11%     2%    14%     8%     3%     4%    17%     6%     4%     9%     4%     9%    15%    7.3
     y        211     18%     5%     0%    10%     2%    15%     9%     3%     4%    18%     7%     4%     9%     3%     8%    19%    6.9
     d        219     17%     6%     0%    11%     2%    15%     9%     3%     3%    19%     6%     3%    10%     4%     9%    16%    7.6
     s         86     18%     6%     0%    11%     2%    15%     7%     2%     4%    14%     7%     3%    11%     5%     8%    13%    7.2
     o        255     18%     5%     0%    13%     2%    14%     8%     3%     4%    19%     6%     4%    11%     4%     7%    16%    7.1
     q        201     21%     5%     0%    12%     2%    12%     8%     3%     4%    20%     6%     4%    11%     3%     9%    12%    7.0
     ch        70     18%     3%     0%    12%     3%    16%     9%     2%     3%    16%     5%     3%    14%     4%     6%     9%    6.5
     sh        96     19%     6%     0%    15%     2%    16%     7%     2%     4%    18%     4%     4%     9%     5%     8%    10%    6.8
     k, t     179     17%     7%     0%    10%     2%    13%     9%     4%     4%    14%     6%     4%     6%     6%    11%    18%    7.9
     p, f      92     24%     6%     0%    10%     1%    12%     7%     4%     6%    14%     2%     4%     5%     7%     9%    18%    7.9
     how much the groups differ from the rest: 5.878; first glyphs dealt again among the lines of the page: as much or more in 1 of 1000
```

A check where the letter really shifts the endings of the words after the first word (the same lines, the endings shifted by a key according to the first sign): the difference 57.5 instead of 5.9 and the endings of the groups are visible in the table at first sight (in the printout).

| the same large difference after redistribution | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| all groups | 1 of 1,000 | 42 of 1,000 | 0 of 1,000 |
| without lines beginning with a gallows (`p`, `f`, `k`, `t`) | 700 of 1,000 | 537 of 1,000 | 243 of 1,000 |
| only `y`, `d`, `s`, `o` (an extra letter) | 697 of 1,000 | 524 of 1,000 | 252 of 1,000 |
| check with a key by the first sign | 0 of 1,000 | 0 of 1,000 | 0 of 1,000 |

The lines differ only when they begin with a gallows: the lines on `p`/`f` are mainly the first lines of paragraphs and have different cores (fewer `k` and `ch`) and one word more (FAKTA E13). Lines beginning with an extra letter or `q`, `ch`, `sh` do not differ more than by chance. The measurement does not concern the first word itself (about that the next two sections) nor an influence on a few percent of words.

### Why a letter at the start of the line (measured)

- **The letter and the first word are strongly related** (FAKTA E14): before a word in `t` stands `y` in 93%, before `k` `y` in 75%, before `l` `o` in 84%, before `a` `s` in half of the cases, before `sh` `d` in 44%.
- **The letter does not reach the rest of the line** (the previous section).
- **It behaves as the end of the previous word only for `s` and `o`** (`docs/pozorovani/dluzne_testy.md`, test 2). For `y` and `d`, which make 51 to 65% of the cases, not: after a word in `-y` the next word begins with `qok`/`qot`, after the letter `y` at the start of a line directly with `k`/`t` (`ykal`, not `yqokal`). `y` stands in place of `qo`: the words in `yk-`/`yt-` have in 79 to 87% a twin in `ok-`/`ot-`.
- **It is neither a check sign nor a line counter:** the machines O8 and O9 leave traces that the manuscript does not have.

### Does the letter set the first word? (measured)

**It does not.** The base of the first word (the word without the extra letter) is an ordinary word from the inside of a line with no trace of the letter and the letter is chosen for it by its first one or two signs, with a freedom between two or three letters that nothing else governs.

If the letter set the aid for the first word, it would leave a trace in the base also outside its beginning (ending, number of `e`, length). Script `scripts/archive/analysis/line_letter.py`, printout `data/results/2026-10-03_line_letter/line_letter_run.txt`; hands 1, 2, 3 separately, lines of at least three words. The letter + base is read by the criterion from `scripts/archive/analysis/extra_letter.py` (the first word begins with `y`, `d`, `s` or `o` and the word without the first sign occurs inside lines at least three times and more often than the whole word); the ending is the back piece by `scripts/word_parts.py`. The base is compared with words inside the line with the same first sign: the base `kal` after `y` against the words `kal…`, not against `qokal`/`okal` (from words without a prefix it is 0.19 / 0.16 / 0.16 away, from the words `qo-`/`o-` + the same beginning 0.44 / 0.36 / 0.38). The criterion itself selects by the ending (`daiin` is more frequent inside than `aiin`, so `d` + `aiin` is not read), hence the comparison (iii) decides: the base at the start of the line against the base inside the line read by the same criterion, with the same letter and first sign. A planted signal shifts the endings of the bases by a key according to the letter, for all or for a quarter.

**1. The base against words inside.** The distance of the distribution of endings over a redistribution of the marks "first word" and "inside" among words of the same page with the same first sign; in brackets how many times of 1,000 at least as much comes out.

| | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| first words read as a letter + base | 426 | 367 | 353 |
| the base against words inside with the same first sign | +0.114 (0) | +0.072 (0) | +0.079 (0) |
| check: first words of lines on `q`, `ch`, `sh` against words inside | +0.062 (18) | +0.073 (26) | +0.142 (0) |
| check: bases of words inside the line read by the same criterion (843 / 921 / 520) | +0.081 (0) | +0.066 (0) | +0.075 (0) |
| **(iii) the base at the start against the base inside** | **+0.030 (187)** | **+0.021 (56)** | **+0.053 (9)** |
| (iii), number of `e`, of 1,000 | 522 | 76 | 307 |
| (iii), length, of 1,000 | 195 | 474 | 435 |
| (iii) with a planted signal, all bases | +0.062 (0) | +0.099 (0) | +0.110 (0) |
| (iii) with a planted signal, a quarter of the bases | +0.033 (127) | +0.017 (6) | +0.058 (32) |

The large difference against words inside comes out the same also for words inside read by the same criterion: it is made by the criterion and the vocabulary. With the same letter and first sign the base at the start of the line does not differ in hands 1 and 2 and in the number of `e` and length nowhere. Hand 3 has a small shift of endings (at the start more `-aiin`/`-ain`, 26 against 14%, fewer `-edy` and `-al`/`-ar`), in size about a quarter of the bases with a shifted ending; with three hands and three properties it can be chance. A shift in all bases the test sees in all hands, a shift in a quarter only in hand 2. The first word of the line has even without the letter a somewhat different shape (in hand 1 fewer `e`, 14 against 34%); that belongs to the start of the line, not to the letter.

**2. Does the base depend on the letter also outside the beginning?** The difference of groups by the letter over a redistribution of letters among lines of the same hand with the same first sign of the base, per one base; endings, in brackets the length. The number of `e` does not differ by letter in any hand.

| | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| bases at the start of a line | 0.027 (0.024) | 0.026 (0.029) | 0.041 (0.035) |
| check: bases inside the line | 0.053 (0.066) | 0.066 (0.105) | 0.039 (0.080) |
| planted signal, all bases | 0.083 (0.078) | 0.093 (0.077) | 0.105 (0.071) |
| planted signal, a quarter of the bases | 0.026 (0.026) | 0.014 (0.008) | 0.022 (0.000) |

The differences by letter are real, but equally large or larger come out inside the line. A base on `a` after `d` ends at the start of a line in `-ar` in 93 / 50 / 75%, after `s` in `-aiin` in 37 / 34 / 40%, and inside the line the picture is the same: `dar` and `daiin` are words, `saiin` hardly. It is the vocabulary, not a setting.

**3. What governs the letter.** Lines with a letter above which there is another line: 439 / 379 / 354. The bits that the letter shares with the thing in the row of the table above beyond the first sign of the base, over a redistribution; in brackets how many times of 200 at least as much comes out.

| | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| the same base twice at the start of a line, the same letter | 38% of 1,768 pairs | 58% of 2,175 | 61% of 1,537 |
| the same after redistribution | 36% | 56% | 56% |
| a fixed letter planted for every base | 100% (46%) | 100% (72%) | 100% (81%) |
| the whole base | +0.047 (6) | +0.047 (3) | +0.053 (8) |
| the first two signs of the base | +0.065 (0) | +0.046 (1) | +0.055 (1) |
| the letter or first sign of the line above | +0.069 (0) | +0.024 (29) | +0.005 (81) |
| the last sign of the line above | −0.043 (199) | −0.005 (113) | −0.013 (146) |
| page | +0.026 (33) | +0.051 (2) | +0.035 (21) |
| a fixed letter planted for the base: the whole base | +0.77 (0) | +0.44 (0) | +0.42 (0) |
| a fixed letter planted for the page and first sign: page | +0.47 (0) | +0.41 (0) | +0.40 (0) |

The letter belongs to the beginning of the word, not to the word: the whole base adds as little as the first two signs (about 0.05 bits), a fixed letter for a word would give eight to sixteen times more, and the same base gets elsewhere a different letter in 40 to 60%. Outside the word the letter governs nothing: the end of the line above nothing, the page 0.03 to 0.05 against 0.4 for a planted one, the line above only in hand 1 (+0.07, the known avoidance under each other). The data fit the order "first the word, then the letter for it by the beginning, with freedom"; the opposite direction they do not exclude, but nothing supports it. The measurement rests on the criterion letter + base, so the words that the criterion does not read (`daiin` at the start of a line) are not in it.

**Result for reading the letter:**

- **A set of prefixes chosen by the word: fits.** The letter is chosen by the first one or two signs of the word from two or three possibilities, the word stays unchanged.
- **A setting of the aid for the first word: does not fit.** A setting that changes only the first sign and leaves no trace in the ending, the number of `e`, the length or the rest of the line cannot be told from the choice of a prefix; as a part of an aid it does nothing.
- **An initial value of the chain: does not fit.** The end of the line above says nothing about the letter and `y` and `d` do not correspond to the seam table.
- **A check sign, a line counter, a line key: do not fit** (O1, O8, O9, T5).

### Stepping of the first sign of the line and test T6 (measured)

The first sign of the line against the first sign of the line under it (lines of one paragraph, `f` read as `p`; elaborated by `docs/pozorovani/znacky_nastaveni.md`, point 3). Measures: how many pairs have the same sign (against lines shuffled in the paragraph); asymmetry (the sum of |a above b − b above a|) against flipping the pairs by a coin and against signs dealt again among the lines at the same place of the paragraph; the share of steps to the most frequent successor (a fixed circle would have almost 100%).

| group | steps | the same sign (shuffled) | asymmetry (coin; of 1,000 equal) | place in the paragraph kept (of 300) | best circle |
|---|---|---|---|---|---|
| hand 1, from the 2nd line | 1,023 | 5.5% (13.6%) | 253 (153 ± 19; 0) | 153 ± 16; 0 | 31% |
| hand 2, from the 2nd line | 896 | 9.2% (15.9%) | 208 (150 ± 16; 1) | 143 ± 13; 0 | 29% |
| hand 3, from the 2nd line | 598 | 12.4% (15.8%) | 140 (113 ± 14; 28) | 124 ± 13; 36 | 26% |
| hand 1, from the 4th line | 598 | 5.5% (14.4%) | 157 (114 ± 14; 6) | 103 ± 14; 0 | 31% |
| hand 2, from the 4th line | 595 | 8.7% (16.0%) | 149 (119 ± 14; 15) | 112 ± 13; 2 | 30% |
| hand 3, from the 4th line | 226 | 11.5% (15.5%) | 72 (70 ± 8; 430) | 60 ± 8; 29 | 29% |
| hand 1 / 2, line 2 → 3 | 225 / 157 | 5.8 / 8.3% | 116 / 80 | 111 ± 5; 61 / 72 ± 5; 17 | 37% |
| herbal (H) | 1,074 | 5.8% (13.4%) | 254 (163 ± 19; 0) | 163 ± 17; 0 | 30% |
| baths (B) | 563 | 9.1% (16.8%) | 124 (104 ± 13; 82) | 100 ± 13; 13 | 35% |
| recipes (S) | 561 | 12.8% (16.2%) | 139 (109 ± 13; 11) | 118 ± 12; 19 | 26% |
| pharmacy (P) | 136 | 5.1% (12.4%) | 47 (44 ± 7; 401) | 43 ± 6; 71 | 35% |

- **Every hand has the avoidance, the direction only hands 1 and 2,** and it holds also from the fourth line. On the second and third line of the paragraph the direction is explained for the most part by the place in the paragraph.
- **The direction is the same for all hands:** `q` above `ch` 28:13, 21:10, 6:1; `o` above `q` 78:46, 31:20, 17:6; `d` above `q` 40:24, 56:35, 18:5; `q` above `y` 32:12, 28:15, 8:6; `y` above `d` 39:26, 34:17, 35:27. The circle `d` → `q` → `y` → `d` has 111 / 118 / 61 steps with the direction and 62 / 67 / 38 against; the circle is chosen only after looking at the pairs, it is a description.
- **It is not a fixed circle:** the best successor explains 26 to 31% of the steps (after shuffling 20 to 27%). Three equal signs under each other 3 / 10 / 3, expected 2.4 / 6.2 / 5.4. The second word of the line has neither a direction nor avoidance.
- In more detail (`docs/pozorovani/dluzne_testy.md`, test 4): the direction survives a check that holds the composition by the position in the paragraph (131 against 74 ± 10), but two lines lower the step does not continue, no cycle length stands out, and after detaching the extra letter the direction deep in the paragraph disappears: it belongs to what is visible at the start of the line.

**Test T6: do the starts of lines under each other go along a circle?** A disc turned by a line expects one circular order of signs in which the transitions are concentrated on a step of one and two places and which holds on a held-out half; mere avoidance expects the missing same sign and the others even. Measured by `scripts/archive/analysis/todo_mechanism.py t6`: lines from the second, the 8 most frequent first signs, all 5,040 circular orders on half of the paragraphs, the measure (the share of transitions by one or two places above the frequencies) on the other half.

| | language A (1,014 transitions) | language B (1,314) | `gen_e` |
|---|---|---|---|
| the same sign under each other (by frequencies) | 5.9% (15.3%) | 12.2% (15.7%) | 11.4% (15.1%) |
| total coupling | 0.235 bits | 0.144 bits | 0.034 bits |
| **a step along the circle, held-out half** | **+0.100** | **+0.064** | −0.013 |
| lines shuffled | +0.016 ± 0.018 (at most +0.076) | +0.013 ± 0.015 (at most +0.051) | +0.006 ± 0.014 |
| avoidance only | +0.005 ± 0.016 (at most +0.039) | +0.002 ± 0.012 (at most +0.027) | −0.001 ± 0.013 |
| planted circle, whole coupling | +0.191 ± 0.022 (a step in 27% of lines) | +0.159 ± 0.013 (21%) | |
| planted circle, half | +0.076 ± 0.027 | +0.063 ± 0.021 | |
| random preferences of pairs without a circle | +0.097 ± 0.030; 18 runs of 40 at least like the manuscript | +0.087 ± 0.027; 32 of 40 | |

The best order: A `o s q y ch d t sh`, B `d s q sh ch o y t`; the strongest transitions A `q→ch` 2.8×, `o→q` 2.0×, B `q→ch` 3.2×, `q→sh` 2.4×. Result: **the circle was not confirmed, but mere avoidance is not enough.** The manuscript has more than avoidance (coupling 0.235 and 0.144 bits against 0.034 for `gen_e`), but the same step is given by random preferences of pairs without a circle. A disc carrying the whole coupling is 4 and 7 deviations above the manuscript, so excluded; a disc at half strength cannot be told from the preferences of pairs. A more economical description is a few favourite pairs (`o→q`, `q→ch`, `y→o`) and avoidance of the same sign, i.e. a rule of the eye on a finished page, not a state of the aid. The same circle test, run on neighbouring words instead of line starts, came out the same: the manuscript is above the shuffled text, but equally high come out random preferences of pairs of neighbouring words without a circle (`docs/pozorovani/periody_kol.md`).

### The common base of machines O1 to O10

The body is M7: a syllable is divided into a beginning and a remainder; the beginning chooses a front piece of seventeen (`ch qok d sh ∅ ok o ot s qot k cth qo t yk yt y`); the remainder lies in one of three circles of seventeen, the circle gives the number of `e` and the place the back piece (`y dy aiin ol ar al or ain ∅ l o ody r air s os d`; `am` left out, because two machines write it only at the end of a line); the disc of back pieces is turned once per sheet (30 lines). Only the part that comes from the margin or from the seam changes. A line has 7 to 12 words, a paragraph 3 to 8 lines. The samples are on the tables of the Latin herbal with the green disc turned by 5 cells (another sheet by 12), the sentence `aqua vite bis in die` on two lines.

Every machine wrote 20,000 words from nine texts written in the Latin alphabet (Albanian, Basque, Castilian, Finnish, Hawaiian, Kannada, Leonese, Maltese, Middle Dutch; the first nine from every third language group, more did not fit into the time); the numbers are medians over nine texts and on more texts they can shift by one fact. The measures are those from the family of ciphers and to them the measures of the margins computed by the same function on the manuscript and on the machines. Reading back by brute force (all syllables and marks in the state known to the reader): 94 to 99% of words unambiguously for all machines.

#### O1. A disc that is set at the start of a line by a mark

![O1: a disc with line marks; the spelling AQUA](../../../images/stroje/okraje_01_znacka_radku.svg)

**What it starts from.** From the [extra letter at the start of the line](../EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic) and from the fact that the first sign does not repeat under itself. If the letter were a key, it is five positions (∅, `y`, `d`, `s`, `o`), a setting per line, and the scribe has to write it so that the reader knows it.

**The aid.** A base with the beginnings of syllables, circles of remainders and front pieces, a rotating disc of back pieces with a slider for the sheet, five marks near the centre; two discs of parchment on a peg, one movable part. **Input.** Syllables. **State.** The position of the disc: sheet + line mark (0, 3, 6, 9, 12 cells).

**Step.**
1. At the start of a line choose a mark different from the one a line above and turn the disc to it.
2. Write the syllables by the body.
3. Before the first word write the mark; if it begins with `q`, the mark ∅.

**Example.**

```
aqua: ochdy tes            (another sheet: och tear)
   a     o + ch + ∅ + dy  = ochdy     mark o, the disc 12 cells further
   qua   ∅ + t + e + s    = tes
   ochdy tes ky qokaiin
   dcthdy chol eear       mark d
```

**What was measured.** Mark → back pieces of the line 0.158 bits (manuscript −0.007 to 0.003); line → back piece 0.171 (0.012 to 0.018); avoidance 7.1% against 13.6%, no direction (−0.1 sd, manuscript 2.0 to 5.8); the first sign of the line differs from the inside by 0.61 bits (0.50 / 0.90 / 1.59). Word linkage 0.196, four cores 45%, length 1.40, facts 10.

**Verdict: makes no sense.** A mark as a line key would leave in the back pieces a trace ten times stronger than the manuscript tolerates.

#### O2. A chain with an end stop

![O2: three circles, both inner ones turn after every word by the word just written; the spelling AQUA](../../../images/stroje/okraje_02_retez_s_dorazem.svg)

**What it starts from.** From the seam (back piece → front piece 0.13 to 0.26 bits), from a chain one word long and from the break at the line break. A part that after every word runs up to the end just written and at the end of the line returns to rest; the scribe records the return by a stroke `m`.

**The aid.** A base with the beginnings of syllables and circles of remainders, a rotating circle of front pieces and a rotating disc of back pieces with the order written in small writing; three circles of parchment on an axis, two movable parts. **Input.** Syllables. **State.** The turn of both circles (given by the word just written) and the setting of the sheet.

**Step.**
1. At the start of a line put both circles to rest.
2. Write the syllable by the body.
3. Turn the circle of front pieces by as many cells as is the ordinal of the back piece just written, and the disc of back pieces by as many as is the ordinal of the front piece just written.
4. If the last word of the line ends in `r`, write a stroke `m` instead of `r`.

**Example.**

```
aqua: chor deaiin          (another sheet: chair qotel)
   a     ∅ + ch + ∅ + or  = chor      from rest; then the stop: the front circle by 6, the back by 0
   qua   ∅ + d + e + aiin = deaiin
   chor deaiin qoain saiin
   cthr qo qoeeo
```

**What was measured.** The seam within a line 0.106 bits (manuscript 0.133 / 0.254 / 0.236), across the break −0.002; back piece → front piece 0.348 (0.134 to 0.256), so stronger; the word two further 0.001. Word linkage 0.007 (8 texts of 9 up to 0.025; one 0.086), cores 0.002, ending → core 0.065, place in the line → ending 0.017, four cores 46%: everything in the band of the manuscript. `m` at the end of the line 24% (manuscript 10 to 23%). Words without `e` at the end of the line 80% as inside (manuscript 78 to 90% against 57 to 75%); the first word of the line differs from the inside by only 0.30 bits. Length 1.37, facts 10 (7 to 10); it fails on the vocabulary (987 distinct words), the share of one-off words, bits per sign, the preference for endings by sheets and the clusters of frequent words. Without the return to rest it is M7 B (9 facts).

**Verdict: makes sense as a skeleton:** the only kind of machine that hides the order of speech and leaves the seam only within a line; alone it is not enough, it has a vocabulary three times smaller and does not produce the end of the line without `e`.

#### O3. A strip moved by lines

![O3: fixed strips and a sliding strip of back pieces; the spelling AQUA](../../../images/stroje/okraje_03_pasek_po_radcich.svg)

**What it starts from.** The start of a line behaves like a place where the aid is set; the simplest aid without a written mark is a strip moved with every line by a cell, at a new paragraph again.

**The aid.** Fixed strips (beginnings with front pieces, three strips of remainders) and a sliding strip of back pieces; strips of parchment or wooden rulers, one movable part. **Input.** Syllables. **State.** Sheet + number of the line in the paragraph.

**Step.** At the start of a sheet set the strip, at the start of a paragraph return it; with each further line move it by a cell; write the syllables by the body.

**Example.**

```
aqua: chor teaiin          (another sheet: chair tel)
   chor teaiin kal qokain
   cthair chos eed        the strip a cell further
```

**What was measured.** Line → back piece 0.174 bits (manuscript 0.012 to 0.018); the first sign of the line 0.006 bits from the inside (0.50 to 1.59). Word linkage 0.214, four cores 46%, length 1.37, facts 9.

**Verdict: makes no sense.** A shift by lines would be visible ten times in the back pieces and does not explain the margins of the line.

#### O4. A paragraph key by a gallows

![O4: a table of front pieces with four rows p, t, k, f and a sliding strip; the spelling AQUA](../../../images/stroje/okraje_04_klic_odstavce.svg)

**What it starts from.** From the first word of the paragraph (`p` 40 to 57%, `t` 20 to 24%) and from the fact that for hand 3 the paragraph carries almost as much as the page. A paragraph key with four positions, announced by a gallows.

**The aid.** A table on a chart (columns the beginnings of syllables, four rows `p`, `t`, `k`, `f` with front pieces shifted by four cells), strips of remainders and a sliding strip of back pieces; one movable part. **Input.** Syllables. **State.** The row of the table (per paragraph), the shift of the strip (per sheet).

**Step.** At the start of a paragraph choose a row of the table and write its sign before the first word; read the front piece in that row, the remainder by the body.

**Example.**

```
aqua: ksor eaiin           (another sheet: ksair el)
   a     k + s + ∅ + or   = ksor      paragraph in the row k
   qua   ∅ + ∅ + e + aiin = eaiin
   ksor eaiin qokal qotain
   dr ss qoeeos
```

**What was measured.** Sign of the paragraph → front pieces of the paragraph 0.092 bits (manuscript −0.015 to 0.005). Word linkage 0.094, four cores 49%, length 1.38, facts 7.

**Verdict: makes no sense.** The gallows of the paragraph in the manuscript says nothing about the paragraph.

#### O5. Two passes: the column of beginnings is a second message

![O5: a disc and a table 5 × 5 for the column of marks; the spelling AQUA](../../../images/stroje/okraje_05_dva_pruchody.svg)

**What it starts from.** The coupling of the first signs goes vertically (0.12 to 0.15 bits for hands 1 and 2): the column of beginnings read from top to bottom could carry its own message written in a second pass. A letter is two marks under each other from a table 5 × 5 without the diagonal.

**The aid.** A body disc and a small slip with a table 5 × 5; one movable part. **Input.** Syllables for the words, a second text for the column. **State.** The disc; the place in the second message.

**Step.** First pass: syllables by the body. Second pass: find the letter of the second message in the table; the row is the mark for this line of the text, the column for the next; write it before the first word.

**Example.**

```
aqua: ychor teaiin         (another sheet: ychair tel)
   ychor teaiin kal qokain      mark y
   cthr chs eeos                mark ∅; y above ∅ is the cell 5, i.e. the letter R
```

**What was measured.** Avoidance weak (12.3% against 15.6%), no direction (0.2 sd); the table without the diagonal forbids three equal marks under each other, the manuscript has 3 / 10 / 3 of them (expected 2.4 / 6.2 / 5.4). Word linkage 0.265, four cores 44%, length 1.37, facts 10.

**Verdict: makes no sense.** A column as a message does not produce a direction and the manuscript has three equal beginnings under each other as often as chance gives.

#### O6. A message only inside the line, filler at the margins

![O6: a disc and two lists of fillers for the start and end of a line; the spelling AQUA](../../../images/stroje/okraje_06_vypln_na_okrajich.svg)

**What it starts from.** The first and last word of the line have a different shape from the words inside; the margin words would carry nothing and would pad the line.

**The aid.** A body disc and two lists of eight words at the edge of the base (start `daiin saiin dain sain y sol sar dar`, end `dam am daiin dy dal oly otam aiin`); one movable part. **Input.** Syllables. **State.** The disc; the word with which the line above began.

**Step.** At the start of a line write a word from the list of starts different from the one a line above, the syllables by the body, close the line with a word from the list of ends.

**Example.**

```
aqua: y chor teaiin oly    (another sheet: y chair tel oly)
   y chor teaiin kal qokain oly
   daiin cthr chs eeos aiin
```

**What was measured.** Eight words at the margins; the manuscript has at the end of a line 658 / 508 / 569 distinct words of 1,209 / 1,038 / 888, as inside. `m` at the end 38% (10 to 23%), without `e` at the end 100% (78 to 90%), place in the line → ending 0.262 (0.026 and 0.045). Word linkage 0.184, four cores 57%, length 1.71, facts 9.

**Verdict: makes no sense.** The margin words of the manuscript are as diverse as the words inside, they are not fillers from a short list.

#### O7. The seam as a check sign

![O7: a disc with coloured dots and a table 3 × 3; the spelling AQUA](../../../images/stroje/okraje_07_sev_kontrolni_znak.svg)

**What it starts from.** From the seam and from the fact that the beginning of the word does not carry the message: a check sign computed from the previous word recognises a dropped word; the first word of the line takes the sign from the first word of the line above.

**The aid.** A disc with bare cores, each cell of both circles with one of three coloured dots, and a small slip 3 × 3 (dot × dot → ∅, `o`, `qo`); one movable part. **Input.** Syllables. **State.** The dots of the last word and of the first word of the line above.

**Step.** Write the syllable with a bare core; if the core begins with `k`, `t`, `l`, `p` or `r`, write before it a sign from the table by the dots of the last word.

**Example.**

```
aqua: or pcheaiin          (another sheet: air opchel)
   or pcheaiin cthal kain
   lchr s sheeos
```

**What was measured.** Seam 0.028 bits (0.13 to 0.25): the sign depends on the whole last word, and the fact "the last sign predicts better than the whole word" fails in all 9 texts. Four cores 30%, word linkage 0.360 (the worst of ten), length 1.43, facts 8.

**Verdict: makes no sense.** The seam of the manuscript follows the last sign of the word, a check sign from the whole word does not produce it.

#### O8. The start of a line as a line counter

![O8: a disc and a tablet with five holes and a peg; the spelling AQUA](../../../images/stroje/okraje_08_pocitadlo_radku.svg)

**What it starts from.** From the direction of the stepping (`q` above `ch` 55:24, the circle `d` → `q` → `y`): a counter that steps in a fixed order and shifts the endings.

**The aid.** A body disc and a tablet with five holes and a peg (or a string with five knots) with the marks ∅, `y`, `d`, `s`, `o`; two movable parts. **Input.** Syllables. **State.** The position of the peg; disc = sheet + 3 × position.

**Step.** With each line move the peg a hole further, turn the disc by three cells and write the mark before the first word; syllables by the body.

**Example.**

```
aqua: chor teaiin          (another sheet: chair tel)
   chor teaiin kal qokain       peg at ∅
   ycthos chy eedy              peg at y, the disc 3 further
```

**What was measured.** Direction 51 sd above the coin (manuscript 2.0 to 5.8), best circle 77% of steps (26 to 31%); mark → back pieces of the line 0.141 bits, line → back piece 0.200. Word linkage 0.209, four cores 46%, length 1.41, facts 9.

**Verdict: makes no sense.** A counter gives a fixed circle and a trace in the endings; the manuscript has a weak direction and the endings of the line do not depend on the mark.

#### O9. A check word at the end of the line

![O9: a disc and five pebbles with endings; the spelling AQUA](../../../images/stroje/okraje_09_kontrolni_slovo.svg)

**What it starts from.** The last word of the line more often begins with `d` and has no `e`; among the most frequent last words of hand 1 are `daiin`, `dy`, `dar`, `dal`, `dam`. A family `d` + ending as a check word about the number of words of the line.

**The aid.** A body disc and five pebbles with the endings `am aiin al ar y`; one movable part. **Input.** Syllables. **State.** The pebble at which the scribe stands.

**Step.** For every word advance by a pebble; at the end of the line write `d` and the ending at which you stand.

**Example.**

```
aqua: chor teaiin dal      (another sheet: chair tel dal)
   chor teaiin kal qokain dy     four words
   cthr chs eeos dar             three words
```

**What was measured.** Last sign → number of words in the line 2.244 bits (manuscript −0.005 / 0.014 / 0.049); place in the line → ending 0.161. Word linkage 0.224, four cores 52%, length 1.52, facts 10.

**Verdict: makes no sense.** The last word of the line says nothing about the length of the line and the final words are diverse, not five shapes.

#### O10. A chain with an end stop and margin habits

![O10: three circles with an end stop and a table of letters before the line; the spelling AQUA](../../../images/stroje/okraje_10_retez_a_zvyky.svg)

**What it starts from.** From all the measurements of the margins together: the key is only in the setting of the sheet and in the chain (O2); the margins are fixed rules of the writing: a letter before the first word of the line by the word it sticks to (E14), different from the one a line above, before `q` nothing; the first word of the paragraph `p` (two thirds) or `t`; the last word of the line ending in `r` ends with `m`.

**The aid.** As O2 and in addition a table of letters before the line (`t`, `k`, `ch` → `y`; `l`, `e` → `o`; `a` → `s`; `sh` → `d`; a simplification of E14, not a measured table); two movable parts. **Input.** Syllables. **State.** As O2; the letter before the line above.

**Step.**
1. As O2, steps 1 to 4.
2. Before the first word of the line write a letter by its first sign; if it is the same as a line above, write `d` instead of `y` and `y` instead of the others; before `q` nothing.
3. Before the first word of the paragraph write `p` or `t`.

**Example.**

```
aqua: pchor deaiin         (another sheet: pchair qotel)
   a     p + ch + ∅ + or  = pchor     first word of the paragraph
   qua   ∅ + d + e + aiin = deaiin
   pchor deaiin qoain saiin
   cthr qo qoeeo
```

**What was measured.** Facts 11 (10 to 12, the most of the ten). Word linkage 0.010 (once 0.085), cores 0.003, ending → core 0.040, four cores 45%. Seam within a line 0.109, across the break −0.002. The first sign of the line differs from the inside by 0.60 bits (manuscript 0.50 / 0.90 / 1.59); the same value under each other 16.3% against 19.7% shuffled (ratio 0.83; manuscript 0.40 / 0.58 / 0.77); direction 1.6 sd (5.8 / 3.3 / 2.0); best circle 32% (26 to 31%); mark → words of the line 0.005; `m` at the end 24%. Length 1.40. It fails on the vocabulary (1,359 distinct words), bits per sign, one-off words, the preference for endings by sheets and clusters; words without `e` at the end of the line do not increase. The avoidance in the manuscript is stronger, so the scribe avoided what stands a line above more than the rule assumes.

**Verdict: undecided as a whole aid, makes sense for the margins and the chain:** the rule of choosing a letter by the word and not taking the same as a line above produces the avoidance and also a weak direction without a key; the vocabulary and the end of the line do not fit.

### Summary of O1 to O10

| machine | property | met? | word linkage | four cores | length | facts | verdict |
|---|---|---|---|---|---|---|---|
| O1 line mark | extra letter, avoidance | avoidance yes; trace 0.158 (up to 0.003) | 0.196 | 45% | 1.40 | 10 | makes no sense |
| O2 chain with an end stop | seam, break, `m` | yes: seam 0.106, break −0.002, `m` 24% | 0.007 | 46% | 1.37 | 10 | skeleton |
| O3 strip by lines | start of a line as a setting | no: line 0.174 (up to 0.018) | 0.214 | 46% | 1.37 | 9 | makes no sense |
| O4 paragraph key | `p`/`t` in the paragraph | no: 0.092 (up to 0.005) | 0.094 | 49% | 1.38 | 7 | makes no sense |
| O5 second message | vertical coupling | no: direction 0.2 sd | 0.265 | 44% | 1.37 | 10 | makes no sense |
| O6 filler | shape of the margin words | no: 8 words against 508 to 658 | 0.184 | 57% | 1.71 | 9 | makes no sense |
| O7 check sign | seam | no: 0.028 (0.13 to 0.25) | 0.360 | 30% | 1.43 | 8 | makes no sense |
| O8 line counter | direction of stepping | no: 51 sd, circle 77% | 0.209 | 46% | 1.41 | 9 | makes no sense |
| O9 check word | `d` + ending at the end | no: 2.244 (up to 0.049) | 0.224 | 52% | 1.52 | 10 | makes no sense |
| O10 chain and habits | everything from the margins | yes except the end without `e` | 0.010 | 45% | 1.40 | 11 | undecided |
| **manuscript** | | | 0.005 | 45 / 53% | | | |

The aid according to the margins **does not have** a part set by lines, a paragraph key, fillers or check words. It **has** a setting once per sheet, which moves both ends of the word, and a chain of one link: after a written word it runs up to a stop by its end and at the end of the line returns to rest. Physically three circles of parchment on one axis. The margins of the line are rules of the scribe (a prefix by the word, different from the one a line above; `p` or `t` at the start of a paragraph; `m` at the end of a line). Open remain the vocabulary and the end of the line without `e`, which none of the ten machines produces other than by filler.

## (d) Machines from labels, sheet and grammar (P1 to P10)

The measurements and the machines are computed by `scripts/archive/machines_labels.py`, the printout of the measurements is `data/results/2026-10-03_machines_labels/machines_labels_run.txt`, the rows of machines by texts `data/machines_labels_rows.jsonl`, the samples `scripts/archive/machines_labels.py samples`. The word is divided as in `scripts/archive/analysis/slot_rings.py`: the front piece (beginning, bench and gallows), the number of `e` and the back piece; for words that do not fit the pattern the front piece is taken from the front and the back from the back.

### Does the first letter of a label set anything? (measured)

> !! **No.** The first letter of a label says nothing about the kind of thing, about the place in the drawing or about the neighbouring label, and it "sets" the page exactly as little as the page sets the first letters of words in an ordinary text. It is the default beginning of a word with nothing before it: `o-` before a gallows, just as after a word ending in a consonant.

[918 labels](../../../PROPERTIES.md#labels-and-pictures) of two or more signs, the first word of each; bits above the same first letters shuffled within a page (or section and hand), 300 shuffles; a planted signal means that 30% of the labels get a first letter determined by what is being tested.

| what the first letter might say | manuscript, bits above shuffling | p | planted signal |
|---|---|---|---|
| the kind of thing (figure, star, a piece of a plant, vessel), within a page | +0.005 | 0.13 | +0.059 (+11.5 sd) |
| the kind of thing, within a section | +0.014 | 0.007 | +0.076 |
| a third of the page | +0.005 | 0.12 | +0.165 |
| a quadrant of the ring | +0.011 | 0.19 | +0.27 to +0.32 |
| the label opens a ring or continues in it (zodiac) | +0.014 | 0.06 | +0.09 |
| the last sign of the previous label (762 pairs) | +0.035 | below 0.001 | +0.21 |
| the first letter of the previous label | −0.016 | 0.86 | +0.19 |
| the most frequent back piece of the text of the same page | +0.022 | 0.003 | +0.09 |
| page | +0.081 | below 0.001 | +0.29 |
| sheet | +0.032 | below 0.001 | |

- The first letter of a label: `o` 62.9%, `d` 9.4%, `y` 7.7%, `ch` 5.7%, `s` 4.5%; it carries 1.86 bits (the first letter of a word inside a line 2.25).
- The number for the kind of thing within a section disappears when shuffling within a page: it is made by different kinds of things on different pages.
- The [seam](../../../PROPERTIES.md#seam-between-words) between neighbouring labels is weak (0.035 bits, in the text 0.135 to 0.261): the labels are not a chain of words written in a row.
- The page says about the first letter of labels +0.081 bits, about the first letter of words of the text +0.082 (hand 1) and +0.051 (hand 2): labels carry the fashion of the page (FAKTA P15), nothing more.
- The first letter is bound to the gallows of the same word as in the text (+0.333, in the text of hand 1 +0.348), because `o-` belongs before `k` and `t`.

### Which place in the text does a label resemble (measured)

The Jensen–Shannon divergence of the distribution of a part of a label from the same part of the words at a given place of the text (both samples reduced to the same size); in brackets the difference of two samples of the same place.

| hand | first letter | beginning | front piece | number of `e` | back piece |
|---|---|---|---|---|---|
| 1 (pharmacy) | last word of the line 0.216 (0.034) | last word 0.169 (0.009) | last word 0.291 (0.078) | last word 0.006 (0.005) | last word 0.195 (0.070) |
| 2 (baths) | last word 0.250 (0.051) | last word 0.196 (0.021) | last word 0.342 (0.112) | last word 0.011 (0.011) | after `-y` 0.196 (0.085) |
| 4 (zodiac, sky, rosette) | after `-n` 0.094 (0.019) | after `-n` 0.054 (0.010) | after `-n` 0.192 (0.052) | after `-l` 0.003 (0.002) | after `-r` 0.107 (0.034) |

- The back piece and the number of `e` of a label are the shape of the last word of the line: without `e` 90% (hand 1) and 84% (hand 2), for the last words of the line 92 and 82%, inside the line 77 and 62%.
- The beginning of a label is no place in the text: even the nearest is ten times further than the sample size gives. Labels begin with `o-` in 54, 64 and 68% (hands 1, 2, 4), last words of the line in 15, 29 and 36%, first words of the line in 18, 9 and 43%.
- Before a bare gallows the labels have `o-` in 80 to 90%. The nearest rows of the seam table are "after `-s`, `-r`, `-n`", the farthest "start of the line" and "after `-y`": a label is a word as if a word ending in a consonant stood before it, or nothing.

### How often what turns: levels and the sheet (measured)

How many bits about a part of the word each unit knows in addition against the unit one step larger (the part shuffled within the larger unit; the spread of shuffling 0.000 to 0.008). Hands 1 to 3 together, 32,990 words in 19 quires, 46 sheets, 189 pages, 690 paragraphs and 3,891 lines. For real texts blocks of 4,400, 1,100, 275, 70 and 10 words stand for the levels. The same by individual hands is in [group (c), "The ladder"](#what-turns-how-often-the-ladder-measured).

| part | bits in total | quire | sheet | page | paragraph | line | all levels |
|---|---|---|---|---|---|---|---|
| beginning | 2.12 | 0.024 | 0.024 | 0.019 | 0.016 | 0.004 | 0.087 |
| front piece | 4.61 | 0.061 | 0.055 | 0.044 | 0.041 | 0.031 | 0.232 |
| number of `e` | 1.23 | 0.036 | 0.010 | 0.013 | 0.014 | 0.012 | 0.086 |
| back piece | 3.99 | 0.064 | 0.049 | 0.045 | 0.042 | 0.025 | 0.225 |
| the whole word | 10.16 | 0.162 | 0.087 | 0.063 | 0.031 | 0.011 | 0.354 |
| real texts, the last two letters (median 63) | | 0.030 | 0.049 | 0.070 | 0.070 | 0.002 | |

Checks: a back piece shuffled across the whole hand gives −0.003 to +0.001; a planted [sheet preference](../../../PROPERTIES.md#page-sheet-forms-a-and-b) shows at the sheet (+0.099) and in the quire (+0.041), a paragraph preference at the paragraph (+0.096) and the page (+0.046).

- **The front piece changes with the sheet in the same way as the back** (0.055 against 0.049). The number of `e` changes mainly with the quire and its order never: on all sheets the most frequent is "no `e`", the order of shares has a correlation of 0.96 to 1.00 between sheets.
- **No level stands out.** The sheet preference is in size such as every text with a change of topic has. Only the line differs: manuscript 0.025 to 0.031, texts median 0.002 (95% 0.079); what that does at the line is shown by [group (c)](#c-machines-from-the-margins-of-the-line-and-the-chain-o1-to-o10): it is a chain between neighbours, not a setting of the line.

**A turn, or a swap of the disc?** Sheets of 300 and more words, the shares of the 17 most frequent back pieces. "Order" is the mean rank correlation of the shares of two sheets, "same first" the share of pairs of sheets with the same most frequent piece, "sorted" the difference of shares sorted by size (a turned or swapped disc does not change them), "bits" sheet → back piece.

| | order | same first | sorted | bits |
|---|---|---|---|---|
| hand 1, 20 sheets | 0.73 | 65% | 0.131 | 0.195 |
| pieces dealt to sheets at random | 0.85 | 100% | 0.066 | 0.088 |
| a planted disc turned anywhere | 0.07 | 6% | 0.069 | 0.538 |
| a planted disc turned by one place or not at all | 0.62 | 32% | 0.075 | 0.204 |
| a planted different disc on every sheet | 0.00 | 6% | 0.065 | 0.611 |
| a planted swap of four pieces | 0.55 | 72% | 0.070 | 0.220 |
| a planted same disc, only different preferences of pieces | 0.69 | 72% | 0.145 | 0.148 |
| hand 2, 11 sheets | 0.68 | 67% | 0.132 | 0.165 |
| hand 3, 8 sheets | 0.75 | 39% | 0.105 | 0.132 |

For hands 2 and 3 the planted forms give the same. A turn anywhere and a swap of the disc are excluded (order 0.00 to 0.07, manuscript 0.68 to 0.75); a turn by one place or a swap of several pieces leave the sorted shares in place (0.04 to 0.08, manuscript 0.105 to 0.132). Only "the same disc, different preferences" fits: the sheet does not change what each piece means, but how often it is written. This form is planted from the shares of the manuscript itself, so the sorted shares fit it by definition; excluded are only the turn and the swap.

**Are the hands the same machine with a different set of discs?** Half of the sum of the differences of the shares, pieces in place / shares sorted by size.

| | front piece | number of `e` | back piece |
|---|---|---|---|
| hand 1 against hand 2 | 0.291 / 0.179 | 0.161 / 0.161 | 0.383 / 0.107 |
| hand 1 against hand 3 | 0.320 / 0.102 | 0.153 / 0.153 | 0.330 / 0.091 |
| hand 2 against hand 3 | 0.180 / 0.119 | 0.050 / 0.050 | 0.140 / 0.122 |
| odd against even pages of the same hand | 0.055 to 0.094 / 0.039 to 0.058 | 0.010 to 0.020 | 0.045 to 0.072 / 0.032 to 0.051 |

Hand 1 and hand 2 differ mainly in which pieces they write, less in the steepness of the distribution. But hand 1 uses the number of `e` differently (without `e` 77.6% against 61%), and that a swap of discs does not explain.

### Grammar: what may stand beside what (measured)

The rules from `docs/gramatika/KATALOG.md` and `docs/gramatika/SYNTEZA.md` and what they would mean mechanically:

| rule (multiple of the independent expectation) | mechanically |
|---|---|
| `q` + `l` never (0×), `q` + nothing 3.5× | a stop: the beginning `q` holds the ending at "nothing" |
| `d` + `ey`, `eey`, `eedy`, `l` 0.2× to 0.3×; `s` + `eey`, `eedy`, `l` the same; `y` + `l` 0.2× | a bare beginning does not let the counter of `e` through (stop 1) |
| `o` + `r` 2.2×, `o` + `l` 2.7× | a bare beginning and a bare final sign (stop 3) |
| `qo` + `eedy` 2.5×, `eey` 1.7× | no stop, only a preference |
| cores in `ch`, `sh` almost without `qo-`, `o-` (3,578 of 4,039 bare) | the beginning turns only at an empty bench |
| `chckh` takes in 311 of 445 cases `-y`, the grid is 14% full | after an embedded gallows only `-y` |
| the core `s` takes in 330 of 349 cases nothing | a stop |
| `che`, `ke`, `kee` take `-ol`, `-or`; `cho`, `cheo`, `keo` nothing or `-dy` | after `e` stands `o` (stop 2) |
| `ai` + `r` 229 of 258, `i`, `oi` + `n` | the number of `i` and the final sign turn together |
| `ched`, `ked`, `chd` take `-ain`, `-ar`, `-al`, nothing, not endings with `e` | after `d` there is no `e` |
| the [occupancy of the grid](../../gramatika/KATALOG.md#how-full-the-grid-is) prefix × ending: `k` 66%, `ch` 61%, `chckh` 14%, `s` 10% | lists of allowed positions of different lengths for different cores |

The table front piece × number of `e` × back piece (17 × 3 × 17 = 867 cells, hands 1 to 3, words that fit the pattern exactly):

- 521 cells used (60%). The margins promise at least five words in 555 cells and 274 of them (49%) are closed or almost closed (at most a fifth of the promise).
- Three stops: **(1)** the number of `e` can be set only after a front piece with a bench or a gallows (0.06 of the promise), **(2)** after `e` stands only a back piece in `o` or `d`, or `y` or `s` (0.15 of the promise), **(3)** a bare final sign or nothing stands only after a bare front piece (0.14 of the promise). They cover 213 of 274 closed cells (78%); of the 245 cells that they close, 213 are closed (87%). 3.1% of words fall into the cells closed by stops. The stops are chosen by the same table, so it is a description, not an independent test.
- The largest closed cells outside the stops: `ch` + `aiin` (47 words instead of 247), `qok` + `dy` (3 instead of 226), likewise `ok`, `ot` + `dy`, `sh` + `aiin`, `ain`, `al`.
- **The forbidden combinations are stops by classes.** The manuscript closes for the front pieces 1 to 12 back pieces (variance 2.9) and two front pieces have 60% of closed pieces in common. Linked discs (diagonals) give a variance of 0.0 and 25%, two classes with stops 2.3 and 56%, a random scatter 1.8 and 35%.

The number of `e` × back piece, multiple of the promise (read by columns):

| | `y` | `dy` | `aiin` | `ol` | `ar` | `al` | `or` | `ain` | nothing | `l` | `o` | `ody` | `r` | `am` | `air` | `s` | `os` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| without `e` | 0.5 | 0.1 | 1.5 | 1.0 | 1.4 | 1.4 | 1.1 | 1.5 | 1.4 | 1.5 | 0.8 | 0.6 | 1.5 | 1.4 | 1.5 | 0.4 | 0.6 |
| `e` | 1.4 | 2.9 | 0.0 | 1.3 | 0.3 | 0.3 | 1.1 | 0.1 | 0.1 | 0.0 | 1.4 | 2.1 | 0.0 | 0.2 | 0.0 | 1.3 | 2.0 |
| `ee` | 2.7 | 2.4 | 0.0 | 0.4 | 0.1 | 0.1 | 0.5 | 0.0 | 0.1 | 0.0 | 1.4 | 1.2 | 0.0 | 0.1 | 0.0 | 3.6 | 1.2 |

### Echo: does the front piece hold until something changes it? (measured)

**No.** Neighbouring words in a line have the same front piece in 10.4 / 8.7 / 11.2% (hands 1 / 2 / 3), words shuffled in the line in 9.8 / 8.9 / 10.1%; the back piece 14.9 / 17.2 / 14.3% against 13.5 / 16.1 / 12.6%. A run that has lasted two or three words continues as in a shuffled line. A planted "the front piece is held in 15% of words" gives 23% against 13.7% (+31 sd). Against words shuffled over the whole page the same front piece is 1.5 to 2.5 points more frequent one or two words further and then it vanishes: the echo is the colour of the line and the nearest surroundings, not inertia. Real texts rather avoid a repetition of the first two letters in the neighbourhood (median −0.012).

### Test T7: are the labels of one drawing siblings more than a small stock gives?

The same word stands by a woman, a pipe, a star and a root and the same thing comes out different every time. A label with a core in a gallows is in 92% `ok-` (FAKTA D9), two thirds of the labels in the baths have a core in a gallows (P10), `k` and `t` are one sign (B1) and there are sixteen endings: ten labels of one drawing have six to seven words of the shape `ok` + ending even without a relation between them (the row `okaly okary okar okan okolo` on f80r). The labels carry the endings of the text of their page (f84r `-edy`, f80r `-al`/`-ar`/`-ain`; P15) and between pages they are hardly shared (I11, I18). They are not ordinal marks: labels repeat in a drawing (`okaly` three times in the ring of f72r2, `daldy` and `dal` twice each on f75v; I15) and do not count (I18). There are 1,037 labels and 801 distinct words (`docs/popisky/SLOVA.md`).

![labels by the bathing women on f80r, ten labels in the upper row](../../../images/popisky/f80r.jpg)

**What is tested.** For every drawing with at least five labels the share of pairs with the same core, the mean distance of the labels and the number of literally equal pairs, against a draw of the same number of words from four sources. The same as a draw from the same page: a label is a word in the state of the page. More similar: the labels are derived from one another (a row). Fewer agreements: the scribe distinguished things (names). More agreements: classes or values (M3). Measured by `scripts/archive/analysis/todo_mechanism.py t7`; 62 groups, 3,117 pairs, 300 draws. Format: manuscript | mean of the draws (deviations).

| source of the draw | groups | same core % | distance | same pairs |
|---|---|---|---|---|
| labels of the section | 62 | 3.66 \| 2.84 (+1.5) | 0.68 \| 0.70 (−3.2) | 22 \| 10.2 (+3.4) |
| line ends of the page, shape with `o-` | 33 | 3.36 \| 2.95 (+0.7) | 0.71 \| 0.76 (−6.3) | 6 \| 17.5 (−3.1) |
| line ends of another page of the sheet | 35 | 3.43 \| 2.76 (+1.3) | 0.70 \| 0.76 (−5.9) | 6 \| 15.6 (−2.4) |
| words of the text of the page of the same length | 58 | 3.65 \| 4.89 (−1.8) | 0.67 \| 0.66 (+0.7) | 21 \| 41.2 (−3.0) |

| checks (against all labels made in this way) | same core % | distance | same pairs |
|---|---|---|---|
| names, each once in a group | 0.22 \| 0.36 (−1.1) | 0.88 \| 0.88 (+0.5) | 0 \| 5.7 (−2.4) |
| Roman numerals from 1 | 2.34 \| 10.12 (−11.8) | 0.65 \| 0.61 (+4.2) | 0 \| 242.6 (−15.2) |
| Roman numerals random | 8.15 \| 7.41 (+1.1) | 0.59 \| 0.59 (+0.5) | 115 \| 103.7 (+1.2) |
| ten classes, equal chances | 19.96 \| 19.99 (0.0) | 0.51 \| 0.50 (+0.1) | 579 \| 577.5 (0.0) |
| ten classes, two favourite per group | 25.99 \| 18.01 (+6.8) | 0.48 \| 0.54 (−4.8) | 729 \| 465.2 (+8.4) |

By sections: baths (8 groups) against the labels of the section nothing, against the words of the page same core 6.83 against 15.79% (−2.6); zodiac (26 groups) against the labels of the section same pairs 15 against 6.4 (+2.9); pharmacy (21 to 22 groups) against the words of the page same core 0.96 against 2.87% (−2.0).

Result: **the labels of one drawing are not siblings more than the state of the page gives.** Against the labels of the whole section they are somewhat closer (22 equal pairs against 10), but that inclination is entirely explained by the page: against the words of the text of the same page of the same length the distance comes out the same (0.67 against 0.66). They are neither names one by one nor ordinal numbers and there are fewer agreements than classes would give (M3). Literally equal pairs are fewer than in a draw from the text of the page (21 against 41); between "the scribe avoided agreements" and "labels are rarer words than ordinary text" the printout does not distinguish. Limits: the checks are only against a draw from the whole and use a different cut of the core.

Into a label thus fit three to five bits about the thing and there are over eight hundred things; that the same word stands by different things is necessary with this budget. A label carries at most a mark that is understood by the one who knows the name; it cannot carry the name (RemoteFox's objection "a name is written by the picture" holds).

### Machines P1 to P10

All write a syllable as one word: the beginning of the syllable (up to the first vowel) chooses the front piece, the remainder of the syllable the number of `e` and the back piece, as M7. They differ in what moves when. The discs carry the 17 most frequent front and back pieces of the manuscript. Measured as a family of ciphers on 50 texts written in the Latin alphabet (20,000 words, lines of 10 words, paragraphs of 8 lines, a "sheet" of 300 words, a "page" of 150), plus the measures of the property from which the machine starts, computed by the same function on the machine and on the manuscript (the manuscript in blocks of 300 words within sheets). "Reads back" is the share of unambiguously readable syllables. Every figure has the aid at rest, the spelling of AQUA by syllables and a result with two settings. The sentence is always `aqua vite bis in die`.

#### P1. A label says how the disc is turned

![P1: a wheel with a green disc, the label of the drawing says where to turn the disc; the spelling of the word AQUA](../../../images/stroje/popisky_01_popisek_nastavuje.svg)

**What it starts from.** From RemoteFox's impression that the first letter of a label sets something, and from the fact that labels carry the fashion of the page. A disc with one position per drawing, which the label records by its first piece.

**The aid.** A board with written circles and on a peg a disc of back pieces with a red mark; one movable part with 17 positions, reset for every drawing (in the machine per 150 words).

**Input.** Syllables; for a drawing the first syllable of the name of the thing. **State.** The turn of the disc, recorded in the label.

**Step.**
1. At a new drawing turn the disc and begin the label with the front piece to which the mark points; after it the number of `e` and the back piece of the first syllable of the name.
2. The beginning of the syllable gives the front piece, the remainder the number of `e` and the back piece from the disc.

**Example.**

```
drawing with a label ot…  (label of a vessel with water: otody)
  aqua vite bis in die  chody teal ko qokr cthy chol eeol
drawing with a label ok…  (label of a vessel with water: okam)
  aqua vite bis in die  cham teain kr qokair cthaiin chal eeal
```

**What it produces.** Labels of one drawing with the same beginning.

**What was measured.** Pairs of labels of a page with the same first sign 96% (manuscript 33% hand 1, 53% hand 2); first sign of the label → fashion of the page 2.306 bits (manuscript 0.038 and 0.045); labels on `o` 19% (manuscript 54 and 64%). Facts 9, word linkage 0.231, cores 0.026, ending → core 0.032, four cores 51%, length 1.38, distinct words 800.

**Verdict: makes no sense.** The labels of one page would almost always have the same beginning and the first sign would predict the fashion of the page by two bits; in the manuscript both are at the level of ordinary text.

#### P2. A label is a word written from the rest position

![P2: a wheel without movable parts and a seam table; the spelling of the word AQUA and a label for a rose](../../../images/stroje/popisky_02_klidova_poloha.svg)

**What it starts from.** The beginning of a label corresponds to the row of the seam table "after `-n`, `-r`, `-s`", the ending to the end of a line. The aid needs a part that writes the beginning by the end of the word before it, with the rest position "nothing before it = `o-`", a special row for the start of a line and a shape before a pause.

**The aid.** A board with circles and a glued-on disc of back pieces (in the blue circle the middle of the word without a beginning) and a seam table on parchment (rows "start of a line", "after `-y`", "after `-n`", "after `-r`", "after `-l`", "nothing before it"; columns `o-`, `qo-`, `y-`, nothing). No movable part.

**Input.** Syllables. **State.** The last sign of the word just written and whether it is the start of a line.

**Step.**
1. The beginning of the syllable gives the middle of the word, the remainder the number of `e` and the back piece.
2. If the middle begins with a bare gallows, write before it the beginning from the row of the seam table; at the start of a line the row "start of a line", in a label `o-`.
3. At the end of a line and in a label add after `-ar`, `-al`, `-ol`, `-or` sometimes `-y` (in the machine 30%).

**Example.**

```
aqua vite bis in die   dy chcther chckhy qokaiin opain o sheeo
the same syllables as labels: dy chcther chckhy okaiin opain o sheeo
rosa at the start of a line  tol tchdy;   after the word chedy: qotol;   label: otol
```

**What it produces.** The seam between words, labels in `o-`, endings of labels as at the end of a line.

**What was measured.** Labels in `o` before a gallows 100% (manuscript 80 and 90%); seam 0.135 bits (manuscript 0.139 hand 1, 0.258 hand 2); the same first sign of the labels of a page 30% (33 and 53%). Facts 10, word linkage 0.563, cores 0.292, ending → core 0.285, four cores 36%, length 1.46, distinct words 1,274.

**Verdict: makes sense as a description of labels and the seam, not as a cipher:** a cipher by syllables leaves a linkage of 0.563 and a beginning governed by the previous word a trace of 0.285.

#### P3. A disc of back pieces swapped on every sheet

![P3: a wheel with a swappable disc; beside it the disc for the next sheet; the spelling of the word AQUA](../../../images/stroje/popisky_03_vymeneny_kotouc.svg)

**What it starts from.** From the preference for endings by sheets (H3 to H6) in the form "a different disc on every sheet": the same back pieces in a different order.

**The aid.** A board with circles and several discs of parchment, one is put on for a sheet; one swappable part, once per sheet. **Input.** Syllables. **State.** The disc put on.

**Step.** On a new sheet put on the disc of the sheet; the beginning of the syllable gives the front piece, the remainder the number of `e` and the place on the disc.

**Example.**

```
first sheet  aqua: char teody   aqua vite bis in die: char teody kain qokal cthdy chaiin eeaiin
next sheet   aqua: chody tel    aqua vite bis in die: chody tel kain qokor cthdy chair eeair
```

**What was measured.** Rank correlation of the back-piece shares of two blocks 0.00 (manuscript 0.67 to 0.70); sorted shares 0.043 (0.047 to 0.061); block → back piece 0.365 bits (0.115 to 0.147). Facts 9, word linkage 0.113 (two texts out of 50 up to 0.025), core 0.020, ending → core 0.016, four cores 51 %, length 1.38, distinct words 794.

**Verdict: does not make sense.** The replaced disc breaks the order of the shares between sheets and gives a threefold preference; in the manuscript the height of the shares changes, not which piece is the most frequent.

#### P4. Back-piece disc turned on every sheet (= M7 A)

![P4: wheel with a green disc turned once per sheet; spelling of the word AQUA](../../../images/stroje/popisky_04_pootoceny_kotouc.svg)

**Where it comes from.** From the same preference in the form "the disc is turned on the sheet"; it is M7 A (the cipher "syllables, two discs" in `scripts/archive/cipher_family.py`), here with the sheet measures.

**Aid.** A board with rings and a disc of back pieces on a peg; one moving part with 17 positions, once per sheet. **Input.** Syllables. **State.** The turn of the disc.

**Step.** As in P3, only the disc is turned.

**Example.**

```
first sheet  aqua: chor tey     aqua vite bis in die: chor tey kal qokain cthr chs ees
next sheet   aqua: cham teain   aqua vite bis in die: cham teain kr qokair cthaiin chal eeal
```

**What was measured.** Rank correlation 0.00, sorted shares 0.041, block → back piece 0.367 bits. Text according to `data/results/2026-10-02_cipher_family/cipher_family_run3.txt` (not measured again): facts 10, word linkage 0.277, core 0.032, ending → core 0.026, four cores 51 %, length 1.38, distinct words 797.

**Verdict: does not make sense.** A turn to anywhere is, at the sheet level, the same as a replacement; a turn by one place would keep the correlation but leaves the sorted shares unchanged. A fixed stepping per word that drives at least half of the words is moreover excluded by measurement: the search for wheel periods in the manuscript found no period from 2 to 40, and it finds a planted wheel with 4 to 17 positions every time (`docs/pozorovani/periody_kol.md`).

#### P5. The front disc does not return

![P5: wheel with a rotating blue disc on the edge that is turned again after every word; spelling of the word AQUA](../../../images/stroje/popisky_05_setrvacnost.svg)

**Where it comes from.** From the echo of the core within three or four words, interpreted as inertia: the front piece holds until the input moves it. The beginning of the syllable says by how much to turn the front disc; the most frequent beginning (a vowel) does not turn it.

**Aid.** Three parchment discs on a peg (a board with syllable beginnings, a blue disc of front pieces on the edge, a disc of remainders and back pieces); one moving part, after every word, home at the start of a line. **Input.** Syllables. **State.** The front piece of the word before.

**Step.**
1. Above the beginning of the syllable, on the blue disc, as it currently stands, is the front piece.
2. The remainder of the syllable gives the number of `e` and the back piece.
3. Turn the blue disc until the written front piece is under the pointer; at the start of a line, return it home.

**Example.**

```
at the start of a line  aqua: chdy ter   aqua vite bis in die: chdy ter oy otaiin qokain qoko okeeo
inside a line           aqua: otdy sher  aqua vite bis in die: otdy sher ty ykaiin sain so qoeeo
```

**What was measured.** Neighbours with the same front piece above the shuffle in the line 0.077 (manuscript +0.001 to +0.012); four cores 64 %. Facts 6, word linkage 0.383, core 0.024, ending → core 0.031, length 1.39, distinct words 852.

**Verdict: does not make sense.** A front piece that holds is visible at once and raises the four cores to 64 %; the echo of the manuscript is the colour of the line.

#### P6. Three small rings on a rod with stops

![P6: rod with three small rings and pegs between them; table row with closed positions; spelling of the word AQUA](../../../images/stroje/popisky_06_zarazky.svg)

**Where it comes from.** From the grammar: the closed cells form classes and three stops cover 78 % of them. Three parts on one axis with stops between them.

**Aid.** A wooden rod with three small rings (17, 3 and 17 sides) and pegs between them that do not let some positions through; two lists on parchment (beginnings and remainders of syllables in order). Three moving parts. **Input.** Syllables. **State.** None; the stops are fixed.

**Step.**
1. The beginning of the syllable has a place in the list; turn that many sides of the front ring toward you.
2. The remainder of the syllable has place n in the list; turn the `e` ring and the back ring and count only the positions that the stops let through; set the n-th one.
3. Copy the three sides.

**Example.**

```
with stops     aqua: chdy teeos   aqua vite bis in die: chdy teeos ky qokaiin cthain cham am
without stops  aqua: chdy ter     aqua vite bis in die: chdy ter ky qokaiin cthain cho eeo
```

**What was measured.** Words in cells closed by the stops 0 % (manuscript 2 to 4 %, other machines 18 to 33 %); cells used 44 % (manuscript 40 to 46 %, other machines 50 to 98 %); words whose back piece takes `e` almost always or almost never 36 % (manuscript 28, 66 and 70 %, other machines 0 to 13 %); number of `e` ~ back piece 0.133 bits (manuscript 0.12 to 0.42). 82 % of syllables read back. Facts 8, word linkage 0.660, core 0.095, ending → core 0.142, four cores 68 %, length 1.35, distinct words 378.

**Verdict: makes sense as a description of word construction** (the only machine that produces both the closed cells and the tie of `e` to the back piece), **not as a cipher:** the order of speech stays visible (0.660) and the stops take away positions, so it reads back worse.

#### P7. A grille with windows laid on the table

![P7: table on a folio and a grille with windows laid differently on every sheet; spelling of the word AQUA](../../../images/stroje/popisky_07_mrizka.svg)

**Where it comes from.** The table is two thirds full and the [sheet](../../../PROPERTIES.md#page-sheet-forms-a-and-b) has a preference that concerns all front pieces: a grille with windows, laid on differently on every sheet, covers a third of the table, a different third on every sheet.

**Aid.** A table on a folio (a row for the front piece, columns of back pieces three times for none, one and two `e`) and a second folio with cut-out windows; one moving part, once per sheet. **Input.** Syllables. **State.** The shift of the grille.

**Step.** On a new sheet, lay the grille shifted to the place of the sheet; the beginning of the syllable selects the row, the remainder says which visible cell to copy.

**Example.**

```
first sheet  aqua: chol teel    aqua vite bis in die: chol teel kdy qokar cthody chr edy
next sheet   aqua: chdy teeal   aqua vite bis in die: chdy teeal kdy qokol ctho cham air
```

**What was measured.** Rank correlation 0.52 (manuscript 0.67 to 0.70), sorted shares 0.023 (0.047 to 0.061), block → back piece 0.078 bits (0.115 to 0.147). 87 % reads back. Facts 10, word linkage 0.134, core 0.020, ending → core 0.034, four cores 59 %, length 1.42, distinct words 806.

**Verdict: does not make sense,** but of the machines changed with the sheet it is the closest: it keeps the order of the shares partly, gives a weaker preference and the order of speech stays visible.

#### P8. Number of `e` as a carry from the back disc

![P8: wheel with a green disc with a mark and two pebbles; spelling of the word AQUA](../../../images/stroje/popisky_08_prenos_e.svg)

**Where it comes from.** From the question whether the number of `e` is a counter that adds one when the back disc overflows over its beginning. P4 with a mark on the disc: if the remainder of the syllable lies beyond the mark, one `e` is added.

**Aid.** A board with rings, a disc of back pieces with a mark and two pebbles; one moving part, once per sheet. **Input.** Syllables. **State.** The turn of the disc and with it the place of the carry.

**Step.**
1. As in P4.
2. If the remainder lies, clockwise from the pointer, beyond the mark, add a pebble, one `e` more; after two `e` counting starts again.

**Example.**

```
first sheet  aqua: chor teey     aqua vite bis in die: chor teey kal qokain cthr chs ees
next sheet   aqua: cham teeain   aqua vite bis in die: cham teeain kr qokair ctheaiin cheal al
```

**What was measured.** Number of `e` ~ back piece 0.067 bits (manuscript 0.121 hand 1, 0.41 to 0.42 hands 2 and 3); words with a back piece that takes `e` almost always or almost never 12 % (28 to 70 %); words in closed cells 33 % (2 to 4 %). Facts 9, word linkage 0.330, core 0.043, ending → core 0.027, four cores 43 %, length 1.46, distinct words 818.

**Verdict: does not make sense.** The carry gives every back piece all the counts of `e`; the manuscript has pieces that take `e` almost always (`dy`, `ody`, `os`) and others almost never (`aiin`, `ain`, `ar`, `al`, `l`, `r`): the number of `e` is a stop, not a carry.

#### P9. List of the sheet and the wheel

![P9: list of forty words written for the sheet and a wheel for the other words; spelling of the word AQUA](../../../images/stroje/popisky_09_seznam_archu.svg)

**Where it comes from.** The sheet knows 0.087 bits about the whole word, more than about any part, and the vocabulary has a heavy head. A nomenclator: the most frequent words have a ready spelling in a list written anew for every sheet, the others are written by syllables.

**Aid.** A list of forty words on parchment (front piece, `ee`, back piece) and a wheel without `ee`, so that a word from the list can be recognised. No moving part, the list changes per sheet. **Input.** Words. **State.** The list of the sheet.

**Step.** Is the word in the list of the sheet? Copy its spelling; otherwise write it by syllables.

**Example.**

```
first sheet  aqua: cheeair    aqua vite bis in die: cheeair ky qokaiin cthain qokees o
next sheet   aqua: ctheeair   aqua vite bis in die: ctheeair ky qokaiin cthain deer o
```

**What was measured.** Block → whole word 0.323 bits (manuscript 0.057 to 0.151); words from the list 24 %. Facts 8, word linkage 0.577, core 0.072, ending → core 0.108, four cores 52 %, length 1.44, distinct words 756.

**Verdict: does not make sense.** The list of the sheet gives a several times stronger preference for whole words and the words written around it carry the order of speech.

#### P10. Two sets of discs, one for each hand

![P10: wheel of hand 1 and pieces of the wheel of hand 2; spelling of the word AQUA by both](../../../images/stroje/popisky_10_dve_sady.svg)

**Where it comes from.** Hand 1 and hand 2 write different front and back pieces with a partly similar distribution: the same machine, each scribe with his own pieces. Nothing turns, so it is also a test of what a fixed machine gives.

**Aid.** Two wheels of the P4 construction with a glued-on disc, each with the pieces of its hand; no moving part. **Input.** Syllables. **State.** Which hand writes.

**Step.** As in P4 without turning, each scribe with his own wheel.

**Example.**

```
wheel of hand 1  aqua: chol kcheos  aqua vite bis in die: chol kcheos ky daiin qotody chr seer
wheel of hand 2  aqua: qoky ykeam   aqua vite bis in die: qoky ykeam kdy chaiin qool qokor oeeor
```

**What was measured.** Attested around hand 2 in B 52 %, around hand 1 in A 54 %. Without turning, rank correlation 0.69, sorted shares 0.012, block → back piece 0.026 bits: that much preference across sheets is given by the topic of the input alone. Facts 8, word linkage 0.820, core 0.093, ending → core 0.145, four cores 65 %, length 1.44, distinct words 615.

**Verdict: does not make sense as a cipher** (a fixed wheel leaves the order whole); it shows, however, that a fixed machine has the order of shares like the manuscript and a preference only about five times weaker, so what is missing is an amplification of the preference, not a turn.

### Summary of P1 to P10

| machine | property it is based on | satisfies it | word linkage | four cores | length | facts | verdict |
|---|---|---|---|---|---|---|---|
| P1 label sets the disc | first letter of the label | no: same beginning 96 % (33 to 53 %) | 0.231 | 51 % | 1.38 | 9 | does not make sense |
| P2 rest position | beginning of the label as after a consonant | yes: `o-` 100 % (80 to 90 %), seam 0.135 | 0.563 | 36 % | 1.46 | 10 | yes as a description |
| P3 replaced disc | preference across sheets | no: order of shares 0.00 (0.7) | 0.113 | 51 % | 1.38 | 9 | does not make sense |
| P4 turned disc | preference across sheets | no: order of shares 0.00 | 0.277 | 51 % | 1.38 | 10 | does not make sense |
| P5 inertia | echo | no: neighbours 0.077 (up to 0.012) | 0.383 | 64 % | 1.39 | 6 | does not make sense |
| P6 stops | closed cells | yes: 0 % in closed cells, `e` tied 36 % | 0.660 | 68 % | 1.35 | 8 | yes as a description |
| P7 grille on the table | preference and fullness of the table | partly: order 0.52, preference 0.078 | 0.134 | 59 % | 1.42 | 10 | does not make sense |
| P8 `e` as a carry | number of `e` | no: `e` tied 12 % | 0.330 | 43 % | 1.46 | 9 | does not make sense |
| P9 list of the sheet | preference for whole words | no: 0.323 (0.06 to 0.15) | 0.577 | 52 % | 1.44 | 8 | does not make sense |
| P10 two sets | difference of hands | partly: attested 54 and 52 % | 0.820 | 65 % | 1.44 | 8 | does not make sense |
| manuscript | | | 0.005 | 45 and 53 % | | | |

Labels and the sheet need no special part of the aid: a label is a word without a neighbour and the sheet changes frequencies, not the position. Only the grammar of the word points to an aid (three parts on one axis with stops, P6). All ten machines leave 0.1 to 0.8 bits between words. Limits: the sheet measures for the machines are on blocks of 300 words, for the manuscript on blocks inside sheets, so the size of the preference for P7 and P10 is compared only roughly; for hand 4 the words are from rings and rays, not from paragraphs.

## (e) Written word = word of the text (W1 to W8)

> !! **It fits the vocabulary, not the word length.** The share of once-only words (manuscript 65 %, words of languages 57 %, syllables 32 %) and the number of distinct words both correspond to words, not syllables. A word composed from disc settings by syllables, however, has a median length spread of 3.7 characters, the manuscript 1.56: in the manuscript every further piece of the word adds only about one character, in a word made of syllables three and a half. None of the eight machines satisfies word length, vocabulary and zero linkage at the same time. The vocabulary and the linkage are here from the text as it is written; after splitting the merged words the vocabulary is as large as for syllables and the linkage in form B is 0.033 (A19, C10).

Measured by `scripts/archive/machines_words.py`, output `data/results/2026-10-03_machines_words/machines_words_run.txt`, intermediate results in `data/results/2026-10-03_machines_words/`. A piece is one setting of the two discs from M7 (front piece, number of `e`, back piece); such a disc can produce 859 distinct words. Every word is decomposed into the smallest possible number of pieces. The manuscript is the paragraph text of [hands 2 and 3](../../../SCRIBES.md#who-wrote-what), as transcribed (22,509 words); the comparison texts are groups written in Latin script with a text over 400 kB (50 texts, 20,000 words from each; Czech from the largest Old Czech text). "Spelling word by word" is machine W1.

### Word length (measured)

| | characters per word | spread | words of 1 / 2 / 3 / more pieces | cannot be decomposed | characters in words of 1 / 2 / 3 pieces |
|---|---|---|---|---|---|
| manuscript, hands 2 and 3 | 4.49 | 1.57 | 57 / 27 / 4 / 0 % | 12 % | 4.0 / 5.1 / 6.3 |
| manuscript, hand 1 | 3.98 | 1.51 | 55 / 26 / 5 / 0 % | 15 % | 3.3 / 4.8 / 5.9 |
| Latin (herbal), word by word | 8.31 | 4.68 | 29 / 33 / 23 / 15 % | 0 | 3.4 / 7.4 / 10.9 |
| Italian (Boccaccio) | 7.12 | 4.16 | 41 / 29 / 20 / 10 % | 0 | 3.6 / 7.1 / 10.3 |
| Old Czech | 6.29 | 3.84 | 48 / 35 / 13 / 5 % | 0 | 3.3 / 7.3 / 11.3 |
| Middle High German (Herbort) | 4.67 | 2.43 | 64 / 29 / 6 / 1 % | 0 | 3.8 / 7.2 / 10.7 |
| median of 50 texts | 6.28 | 3.71 | 48 / 30 / 14 / 5 % | 0 | |

- **The number of pieces would fit a language with short words:** at least as many one-piece words as the manuscript are in 13 texts out of 50 (Middle High German 64 %, 1.45 syllables per word).
- **The length in characters fits none:** a spread lower than the manuscript is in only one text out of 50 (an almost monosyllabic language); the lengths would have to change for 38 % of the words.
- **The second piece of a manuscript word is short:** 4.0 → 5.1 → 6.3 characters, whereas a syllable adds three and a half (3.4 → 7.2 → 10.8). It is a short appendage (`o`, `y`, `l`, `d`, `s`), not another setting of a whole syllable.

Checks: with shuffled characters in the words, 9 % of the words can be written as one piece and 49 % cannot be decomposed; 3,000 glued pairs of one-piece words are decomposed as two pieces in 99 % of cases.

### Are rare words compounds of two common ones? (measured)

A once-only word is a compound if it can be cut into two words that occur at least five times; compared with random strings of the same length from the same pieces.

| | words once | compound | random strings | ratio |
|---|---|---|---|---|
| manuscript, hands 2 and 3 | 2,882 | 54.0 % | 44.1 % | 1.22 |
| manuscript, hand 1 | 2,041 | 45.3 % | 33.4 % | 1.35 |
| median of 50 texts, word by word | | 6.5 % | 6.4 % | 1.18 (0.75 to 33.8) |
| median of 50 texts, words alone | | 4.8 % | 1.9 % | 2.57 |

The measure "word = word of the text" neither confirms nor refutes: a ratio of 1.18 is given by any language written word by word. A planted twentieth of glued neighbours is visible on Latin (12 times), on the manuscript it changes almost nothing, because 57 % of the neighbouring pairs in the manuscript are two common words. Two neighbouring manuscript words written together give an existing word in 7.1 %, two random ones in 3.4 %: the word boundary is unstable (FAKTA P4).

### Frequency curve (measured)

| | slope (300 most frequent) | ten most frequent | occurring once | distinct words per 20,000 |
|---|---|---|---|---|
| [manuscript B](../../../MANUSCRIPT.md#two-forms-of-the-text-a-and-b) (free variants merged) | −1.04 | 22 % | 65 % | 3,290 |
| manuscript A (11,231 words) | −0.96 | 20 % | 67 % | 2,578 |
| hands 2 and 3, as transcribed | −0.91 | 15 % | 68 % | 4,261 |
| words of the texts, median 50 | −0.94 (−1.25 to −0.39) | 22 % | 57 % (19 to 89) | 3,442 |
| syllables of the texts, median 50 | −1.01 (−1.90 to −0.71) | 24 % | 32 % (17 to 55) | 1,114 |

The share of those occurring once is closer to the manuscript for words than for syllables in 49 texts out of 50, the number of distinct ones in 37 out of 50; the slope and the ten most frequent do not tell them apart. The vocabulary of the manuscript is a vocabulary of words, not syllables; this holds for the text as it is written (after splitting the merged words see C10). Small discs with one setting per syllable give 794 distinct words and 13 % once, a disc without turning with a word of the text 3,425 and 57 % (`scripts/archive/analysis/vocabulary_of_discs.py`, `data/results/2026-10-03_vocabulary_of_discs/vocabulary_of_discs_run.txt`).

### Labels as names (measured)

| | words | of more than one piece | pieces | characters |
|---|---|---|---|---|
| labels, all occurrences | 1,164 | 70 % | 1.82 | 4.91 |
| paragraph text, all occurrences | 34,863 | 44 % | 1.42 | 4.33 |
| labels, every distinct word once | 837 | 84 % | 2.08 | 5.40 |
| text, every distinct word once | 7,022 | 93 % | 2.21 | 5.51 |
| text, words occurring once | 4,776 | 98 % | 2.43 | 5.83 |
| labels that occur nowhere in the text | 447 | 100 % | 2.60 | 6.19 |

Labels are more complex than an ordinary occurrence of a word only because they are rare; among equally rare words they are rather simpler (84 against 92 %, draws at most 95 %). The longest are the labels that are not in the text (2.6 pieces, 6.2 characters), which fits [names of things](../HYPOTEZY_2026-10-13.md#popisky-jako-jmena-cisla-nebo-nazvy) that do not fall in speech.

### Machines W1 to W8

All have the disc from M7: a base plate with 17 syllable beginnings and tracks of remainders (51 in three tracks, for the machines with a list 34 in two), a blue ring of 17 front pieces and a green disc of 17 back pieces, turned once per sheet (300 words). Beginnings and remainders beyond the seventeenth and fifty-first place fall by wrapping around onto a foreign cell. Every machine wrote 20,000 words from four texts (a Latin herbal, Italian, Old Czech, Middle High German; more did not fit into the time on a fully loaded machine), in lines of ten words; the numbers are medians of the four texts. The [seam](../../../PROPERTIES.md#seam-between-words), the line edges and the labels are not part of the discs (for W8 the seam is a layer in the copying); a label is a word written as a word of the text. The samples are on the sentence `aqua vitae bis in die`.

**Turning per sheet splits every word of the text into up to seventeen forms.** A disc without turning gives 3,425 distinct words per 20,000 words, W1 with turning 8,012. Therefore all machines have the ten most frequent words on only 2 to 9 % of the text (manuscript 15 to 22 %), the preference of endings across sheets 290 to 700 mbit (manuscript 70 to 200) and clusters of frequent words 4.4 to 5.0 (manuscript 1.25 to 2.0).

#### W1. Syllables of one word written one after another

![W1: disc, spelling of the syllables a and qua and the resulting word chortear](../../../images/stroje/slova_01_slabiky_za_sebou.svg)

**Where it comes from.** From the vocabulary: words of the text by syllables give a vocabulary of the size and shape of the manuscript. One setting per syllable, the settings of a word one after another, a space after the word.

**Aid.** A base plate and two parchment rings on a small peg; one moving part (the green disc). **Input.** Words by syllables. **State.** Position of the green disc on the sheet.

**Step.**
1. Split the word into syllables, a syllable into a beginning and a remainder.
2. The beginning gives the front piece, the track of the remainder the number of `e`, the direction toward the centre the back piece.
3. Write the next syllable of the same word right after it without a space; a space after the word. On a new sheet, turn the disc.

**Example.**

```
aqua              a-qua                     chortear   (another sheet chamteody)
a    ch + ∅ + or
qua  t + e + ar
this sheet:     chortear kalqokee cthr chair eeair
another sheet:  chamteody krqokees cthaiin char eear
back:           a-qua (and three more splittings) | vi-tae (and more) | bis / bo-dis | in / o-din | die / dui-din / ...
```

A written word can be split unambiguously in only 3 % of words; the reader selects the splitting that gives a word.

**What was measured.** Word linkage 0.168, core 0.085, ending → core 0.072, four cores 23 %, attested in the manuscript 35 %, length 1.46, 8,012 distinct words and 72 % once, spread of word length 4.09, words of 1 / 2 / 3 pieces 44 / 32 / 16 %, facts 4.5.

**Verdict: does not make sense.** It writes in the order of speech and the words are two to three times more spread in length.

#### W2. Discs turned after every word

![W2: spelling of AQUA and the position of the discs after the finished word](../../../images/stroje/slova_02_otoceni_po_slove.svg)

**Where it comes from.** From the zero linkage: a state changed after every word hides the order (M7 B); here both rings turn after the word.

**Aid.** Three rings on an axis, two moving parts. **Input.** Words by syllables. **State.** Position of both rings, given by the last setting of the previous word.

**Step.** As W1 in the current position; after the word turn the blue ring by as many cells as there are pieces on the green disc before the last written back piece, and the green one by as many as there are on the blue ring before the last front piece.

**Example.**

```
this sheet:     chortear ykdyokeear yty chr yeeair
another sheet:  chamteody lqoeeody okair ykl teedy
```

**What was measured.** Word linkage 0.000, core 0.000, but ending → core 0.117; 11,520 distinct words and 90 % once, ten most frequent 2 %; spread of length 3.85; seam 0.160 (manuscript 0.248) arises by itself from the trace of the state; facts 7.

**Verdict: does not make sense.** It hides the order, but scatters the vocabulary (nine words out of ten once) and leaves a trace of the state. A fixed stepping per word that drives at least half of the words is moreover excluded by measurement: the search for wheel periods in the manuscript found no period from 2 to 40, and it finds a planted wheel with 4 to 17 positions every time (`docs/pozorovani/periody_kol.md`).

#### W3. Words written through the windows of a rotating grille

![W3: 4 × 4 grille on a folio, four positions and the copied square](../../../images/stroje/slova_03_mrizka_slov.svg)

**Where it comes from.** A grille does not change the words, only shuffles their order: the vocabulary stays, the order is lost.

**Aid.** The disc from W1 and a 6 × 6 square of stiff parchment with nine windows, cut so that two words written one after another do not stand side by side; two moving parts. **Input.** Words. **State.** Position of the grille (four) and of the disc (sheet).

**Step.**
1. Write the word as in W1 into the next free window.
2. When the windows are full, turn the grille by a quarter turn; after four positions copy the square by lines.

**Example.** A sentence of sixteen words in a 4 × 4 grille:

```
eeair            chair            chortear         qookeal
kalo             kalqokee         shaindalqotain   cthr
oteeokos         cheeocth         chl              shoraldam
chair            dteos            chl              chdyteos
```

**What was measured.** Word linkage 0.008, core 0.001, ending → core 0.002, four cores 23 %; neighbours of the text are never neighbours of the spelling; vocabulary, length and pieces as W1 (7,956 distinct, spread 4.10); seam 0.000; facts 5.5.

**Verdict: does not make sense.** It hides the order completely, but leaves the shape and length of the words as W1.

#### W4. Abbreviation: first and last syllable

![W4: spelling of AQUA and of the word RECIPE abbreviated to re and pe](../../../images/stroje/slova_04_zkratka_prvni_posledni.svg)

**Where it comes from.** From the narrow band of lengths: abbreviating a word to the first and last syllable (scribal suspension) limits the word to two settings.

**Aid.** The disc from W1, one moving part. **Input.** Words; of a word of three or more syllables only the first and the last. **State.** Position of the disc.

**Step.** If the word has more than two syllables, omit the middle one; otherwise as W1.

**Example.**

```
aqua              chalqoeaiin   (another sheet chrqoel)
this sheet:     chalqoeaiin kqokee cthody chair sheear
another sheet:  chrqoel ksqokees cthdy char sheeody
back:           a-qua | vi-tium | bis (and more) | in / i-rin | die (and more)
```

`vitae` is read as `vi-tium`: the remainder `ae` is rare and falls onto the cell `ium`.

**What was measured.** Word linkage 0.176, core 0.071; spread of length 2.48; words of 1 / 2 pieces 44 / 56 %; 7,060 distinct words, 66 % once; four cores 24 %; length 1.21; facts 5.

**Verdict: does not make sense.** It pulls the length down only halfway and leaves the order of speech.

#### W5. A list of frequent words and spelling out the others

![W5: folio with a list, AQUA from the list, VITAE spelled out](../../../images/stroje/slova_05_seznam_a_hlaskovani.svg)

**Where it comes from.** 57 % of the words of the manuscript have no `e` and most words are of one piece: the most frequent words get one setting without `e`, the others are spelled out with settings with `e`.

**Aid.** A folio with a 16 × 17 table with the 272 most frequent words and a disc with two tracks of remainders (`e`, `ee`); one moving part. **Input.** Words. **State.** Position of the disc, valid for the list and the spelling alike.

**Step.** A word from the list: the front piece of its column and the back piece at which the disc points for its row. Otherwise spell out by syllables with the remainders in the tracks with `e`.

**Example.**

```
aqua              yal   (from the list; another sheet yr)
this sheet:     yal cthealcheeam keody qokal otam
another sheet:  yr cthercheeol kedy qokr otol
back:           aqua | vi-tae / vi-to-lus | bis | in | die
```

**What was measured.** Word linkage 0.058, core 0.007; four cores 39 %; words of 1 / 2 / 3 pieces 67 / 14 / 13 %, but spread of length 5.06, the widest of all; 6,225 distinct words, 79 % once; attested 51 %; unambiguously splittable 87 %; length 1.39; facts 5.5.

**Verdict: does not make sense.** There are enough short words, but spelled-out rare words are long, the spread of length is threefold and the order remains.

#### W6. Syllables in the order in which they run along the disc

![W6: syllables of the word written in the order of the front pieces on the ring](../../../images/stroje/slova_06_slabiky_podle_kotouce.svg)

**Where it comes from.** From the fixed order of signs in a word (positional rigidity 0.80): pieces of the word written in the order given by the disc.

**Aid.** The disc from W1, one moving part. **Input.** Words by syllables. **State.** Position of the disc.

**Step.** Prepare the settings of all syllables of the word; go around the blue ring from the pointer and write them in the order in which you come across their front pieces.

**Example.**

```
syllables:      a-qua tae-vi bis in die
this sheet:     chortear qokeekal cthr chair eeair
```

**What was measured.** Positional rigidity 0.79 (W1 0.78, manuscript 0.80); the rest as W1 (linkage 0.212, spread of length 4.12); facts 5.5.

**Verdict: does not make sense.** The manuscript has a fixed order of signs even without it and the rearrangement changes nothing else.

#### W7. Nomenclator on a folio and abbreviation of the remainder

![W7: AQUA from the list, RECIPE abbreviated to re and pe](../../../images/stroje/slova_07_nomenklator_a_zkratka.svg)

**Where it comes from.** From the narrow band of lengths and the share of one-piece words: a frequent word is one setting (the list from W5), the others at most two (the abbreviation from W4).

**Aid.** A folio with 272 words and a disc with two tracks; one moving part. **Input.** Words. **State.** Position of the disc.

**Step.** A word from the list as in W5; abbreviate another to the first and last syllable and write it from the disc with `e` or `ee`.

**Example.**

```
aqua              yal   (another sheet yr)
this sheet:     yal ctheqokees keo qokal otam
another sheet:  yr cthesqokeeal key qokr otol
back:           aqua | vi-tom | bis | in | die
```

**What was measured.** Words of 1 / 2 pieces 67 / 33 %, spread of length 2.86; word linkage 0.069, core 0.009; ending → core 0.016; four cores 39 %; 5,771 distinct words, 74 % once; attested 52 %; unambiguously 97 %; length 1.17; facts 5.5.

**Verdict: does not make sense.** The number of pieces fits, but the order of speech remains and the length is almost twice as spread.

#### W8. Nomenclator, abbreviation, grille and seam in the copying

![W8: list, abbreviation, 4 × 4 grille and the square copied with a seam](../../../images/stroje/slova_08_nomenklator_mrizka_sev.svg)

**Where it comes from.** From everything at once: the list and abbreviation (W7) for the narrow band of lengths, the grille (W3) for zero linkage with preserved frequencies, the seam as a layer in the copying (after `-y` `qo-`, after `-n`, `-l`, `-r` `o-`).

**Aid.** A folio with a table, a disc and a 6 × 6 grille; two moving parts. **Input.** Words. **State.** Position of the disc (sheet) and of the grille.

**Step.**
1. Write the word as in W7 into a window of the grille; when the windows are filled, turn the grille.
2. Copy the full square by lines; a word on `k` or `t` gets its beginning according to the end of the word before it (after `-y` `qo`, after `-n`, `-l`, `-r`, `-s`, `-m` `o`), at the start of a line nothing.

**Example.** A sentence of sixteen words, 4 × 4 grille, copied with a seam:

```
otam             qokal            yal              ykl
qoor             ctheqokees       sheorqoteor      okeo
oeerctheear      cheerkeain       chal             shealdeair
qokal            okol             chal             ys
```

**What it produces.** The words of W7 without the order of speech; the reader first takes off the seam (correct in 90 % of words), then lays on the grille.

**What was measured.** Word linkage 0.001, core 0.000, ending → core 0.000, four cores 40 %; words of 1 / 2 pieces 67 / 33 %, spread of length 2.85; 5,743 distinct words, 74 % once, ten most frequent 6 %; seam 0.041 (manuscript 0.248); attested 53 %; length 1.17; facts 7.5 (fails on bits per sign, spread of length, ratio of distinct words to length, word entropy, ten most frequent, sign tie across the word boundary and inside the line, ratio of lengths of the twenty most frequent, preference of endings across sheets and clusters).

**Verdict: does not make sense in this form, of the W machines it is the closest:** it brings the order and the trace of the state to the level of the manuscript, it fails on word length, on a weak seam (only words on `k` and `t` get it) and on turning per sheet, which splits frequent words into many forms.

### Summary of W1 to W8

Manuscript: linkage 0.005, four cores 45 to 53 %, spread of length 1.56, pieces 58 / 27 / 4 %.

| machine | property | satisfies it? | word linkage | four cores | spread of length | pieces 1 / 2 / 3 | length | facts | verdict |
|---|---|---|---|---|---|---|---|---|---|
| W1 syllables one after another | vocabulary of words | no, turning doubles it (8,012) | 0.168 | 23 % | 4.09 | 44 / 32 / 16 % | 1.46 | 4.5 | does not make sense |
| W2 turn after the word | zero linkage | yes, but trace 0.117 and 90 % once | 0.000 | 23 % | 3.85 | 44 / 31 / 16 % | 1.46 | 7 | does not make sense |
| W3 grille of words | linkage with preserved frequencies | yes (0.008) | 0.008 | 23 % | 4.10 | 44 / 32 / 16 % | 1.46 | 5.5 | does not make sense |
| W4 abbreviation | narrow band of lengths | halfway (2.48) | 0.176 | 24 % | 2.48 | 44 / 56 / 0 % | 1.21 | 5 | does not make sense |
| W5 list and spelling out | words without `e`, one-piece | share yes, length no | 0.058 | 39 % | 5.06 | 67 / 14 / 13 % | 1.39 | 5.5 | does not make sense |
| W6 syllables by disc | fixed order of signs | changes nothing | 0.212 | 24 % | 4.12 | 44 / 32 / 16 % | 1.46 | 5.5 | does not make sense |
| W7 nomenclator and abbreviation | band of lengths, one-piece | pieces almost, length no | 0.069 | 39 % | 2.86 | 67 / 33 / 0 % | 1.17 | 5.5 | does not make sense |
| W8 nomenclator, abbreviation, grille, seam | W3 and W7, seam | order yes, seam weakly, length no | 0.001 | 40 % | 2.85 | 67 / 33 / 0 % | 1.17 | 7.5 | does not make sense, closest |

Word = word of the text needs a machine that writes every word with one setting and only exceptionally adds a short appendage (with 859 settings, therefore a list of words, not spelling out), a key that does not change all the words of a sheet at once, and hiding the order by shuffling whole words: only that (W3, W8) brought the linkage down to the level of the manuscript without a trace of the state.

## (f) Rotating grille (G1 to G4)

> !! **A grille over words is not visible in the manuscript.** A grille over whole words scatters the order of speech and leaves the frequencies (word linkage 0.60 → 0.016, four cores unchanged). The [period test](../../pozorovani/periody_kol.md), which finds a 3 × 3 to 6 × 6 grille in a text of 11,000 words with a certainty of 95 to 100 % and found nothing in shuffled texts, gives for hands 1, 2 and 3 at no alignment (hand, page, paragraph, line) more than z 6.2; the threshold of a finding is 12. This holds if a cell of the grille is a word of the transcription and the squares begin with a page, a paragraph or a line. The grille does not produce the [seam](../../../PROPERTIES.md#seam-between-words) or the marks at the line edges.

Code: `scripts/archive/machines_grille.py` (machines, examples, measurements, output `data/results/2026-10-03_machines_grille/machines_grille_run.txt`), `scripts/archive/analysis/grille_test.py` (period test, output `data/results/2026-10-03_grille_test/grille_test_run.txt`), `scripts/archive/grille_figures.py` (figures). The tables of syllables and pieces are the same as for M6 A and M7 A; the grilles are cut randomly so that every cell comes under a window exactly once.

**What kind of aid it is.** A square of parchment or thin sheet metal divided into cells, a quarter of the cells cut out as windows. The grille is laid on a folio with the same square and one writes into the windows by lines; then it is turned by a quarter turn and one writes on. After four positions the square is full and is copied by lines into the book. Of the four cells that the turning maps onto each other, exactly one is cut out; with an odd size the middle cell remains alone and is written into only in the first position. The usual sizes according to RemoteFox are 3 × 3 up to at most about 6 × 6. A rotating grille is associated in the literature with Fleissner (1881), Cardano's grille (1550) does not turn; no evidence of a rotating grille from the time of the manuscript (radiocarbon 1404 to 1438) is known (from memory, unverified). The grille does not produce words, it only determines where each goes: every machine has a table that makes the words and a grille that shuffles them. For the square to be turnable, it must have square cells; a 6 × 6 square of words would be as tall as six lines and as wide as a line.

### G1. Square, a whole word in every window

![G1: 4 × 4 square at rest, in four positions and copied by lines](../../../images/stroje/mrizka_01_ctverec_slova.svg)

**Where it comes from.** From the contradiction on which a family of ciphers failed: the manuscript has no word linkage and yet unequal frequencies of cores. Rearranging words changes only the order, not how many times each word occurs: a table without a state and a grille with four positions.

**Aid.** A 6 × 6 square (4 × 4 in the figure) of parchment with 9 windows and a mark in the corner, made in an afternoon with a knife and a ruler; one moving part. Together with it a syllable table on a folio.

**Input.** Text by syllables. **State.** Position of the grille (1 to 4) and how many windows are filled.

**Step.**
1. Translate the syllable by the table into a word.
2. Write the word into the next free window (by lines from left to right).
3. When the windows of the position are full, turn the grille by 90° clockwise.
4. Copy the full square by lines and lay the grille on a new square.

Two forms: windows random, and windows such that no two words written one after another stand next to each other in a line.

**Example.** AQUA is the syllables `a` and `qua`, the table gives `or` and `cheokor` from them; in a 4 × 4 square they fall on the 3rd and 6th place, with two words from other syllables between them.

```
G1, square 4 x 4; windows cut at (row, column): (1,3) (2,2) (2,4) (4,1)
   syllables: a qua vi tae bis in die re ci pe ra di cem et fo lia
   words:     or cheokor aror pcheosor pchdl lkaiin chckhhor aior dor chkor kaior chedor keoain kar kchoor olkor
   position 1           .          .       [or]          .
                        .  [cheokor]          .     [aror]
                        .          .          .          .
               [pcheosor]          .          .          .
   position 2     [pchdl]          .         or          .
                        .    cheokor   [lkaiin]       aror
                        .          .          . [chckhhor]
                 pcheosor          .     [aior]          .
   position 3       pchdl          .         or      [dor]
                        .    cheokor     lkaiin       aror
                  [chkor]          .    [kaior]   chckhhor
                 pcheosor   [chedor]       aior          .
   position 4       pchdl   [keoain]         or        dor
                    [kar]    cheokor     lkaiin       aror
                    chkor   [kchoor]      kaior   chckhhor
                 pcheosor     chedor       aior    [olkor]
   copied out by rows: pchdl keoain or dor kar cheokor lkaiin aror chkor kchoor kaior chckhhor pcheosor chedor aior olkor
   read back through the grille: a qua vi tae bis in die re ci pe ra di cem et fo lia
```

A longer sentence in a 6 × 6 square:

```
G1, square 6 x 6; windows cut at (row, column): (1,1) (1,5) (2,3) (2,6) (4,1) (4,3) (4,5) (5,2) (6,3)
   syllables: re ci pe ra di cem et fo lia sal viae et co que in vi no al bo us que ad con sum ptio nem me die ta tis et da bi be re ma
   copied out by rows: aior chckhhor alkn kalchor dor pcheosor lor kar chkor pchl kchdl kaior kchor loor loor r lkaiin kchaiin chedor kar keoain cheekor kar pchdor ckhain kchoor aror rolkor cheesor kalor aior checkhain olkor oor n por
   read back through the grille: re ci pe ra di cem et fo lia sal viae et co que in vi no al bo us que ad con sum ptio nem me die ta tis et da bi be re ma
```

**What it produces.** The words of the syllable cipher shuffled in blocks of 36 words; 1.7 characters per letter of input; back without loss (12 texts read exactly).

**What was measured** (12 texts, every second language group written in Latin script, medians):

| | word linkage | core linkage | ending → core | four cores | neighbours from the input side by side |
|---|---|---|---|---|---|
| syllables in the order of speech (without grille) | 0.604 | 0.532 | 0.048 | 24 % | 100 % |
| G1, windows random | 0.042 | 0.014 | 0.007 | 24 % | 22 % |
| G1, windows never side by side | 0.016 | 0.001 | 0.001 | 24 % | 0 % |
| manuscript | 0.005 | 0.000 to 0.003 | 0.030 to 0.082 | 45 to 53 % | |

Facts 7 (best 8), attested in B 51 %, distinct words per 20,000 2,731, of them once 36 %. Four cores are at 24 % because of the syllable table. Random windows leave a fifth of the neighbours side by side (0.04 bits); windows without neighbours give 0.016 (10 of 12 texts under 0.025), still threefold the manuscript, because the neighbours stand every other place or two places apart.

**Verdict: undecided as an idea, does not make sense in this form.** Rearranging in blocks is the only tested thing that resolves the contradiction of the family of ciphers, but the residual linkage is threefold and the period test does not find such a grille in the manuscript.

### G2. Square of halves: front and back piece from different syllables

![G2: grille over halves of words, in four positions](../../../images/stroje/mrizka_02_casti_slova.svg)

**Where it comes from.** A word is front piece + number of `e` + back piece and the pieces can be cut apart; a grille over cells the size of half a word shuffles the pieces. Two discs from M7 A and a 6 × 6 grille of halves, columns of halves alternating.

**Aid.** A 6 × 6 square of halves (4 × 4 in the figure), 9 windows; on the folio three words per line of two halves each. One moving part (the grille), two paper discs do not turn. Every position has windows over both left and right halves.

**Input.** Text by syllables. **State.** Position of the grille and two queues of pieces.

**Step.**
1. Translate every syllable into a front and a back piece and write them into two queues (on a wax tablet).
2. The window over a left half gets the next front piece, the one over a right half the next back piece.
3. After a position is filled, turn the grille; copy the full square, two halves side by side are a word.

**Example.** AQUA: `a` gives `ch` and `dy`, `qua` gives `t` and `er`; the written words are `chain` (front from `a`, back from `bis`) and `ter`.

```
G2, square 4 x 4 half cells (8 words); windows cut at: (1,1) (1,3) (3,2) (4,3)
   syllables: a qua vi tae bis in die re
   pieces:    ch|dy t|er k|y qok|ain cth|ain ch|o -|eeo sh|aiin
   position 1:    ch     .     t     . /     .     .     .     . /     .    dy     .     . /     .     .     k     .
   position 2:    ch     .     t    er /     .     y     .     . /   qok    dy     .   ain /     .     .     k     .
   position 3:    ch   ain     t    er /     .     y   cth     . /   qok    dy     .   ain /     .     o     k   eeo
   position 4:    ch   ain     t    er /    ch     y   cth  aiin /   qok    dy     -   ain /    sh     o     k   eeo
   copied out by rows: chain ter chy cthaiin qokdy ain sho keeo
   read back through the grille: ch|dy t|er k|y qok|ain cth|ain ch|o -|eeo sh|aiin
```

**What it produces.** Words from pieces of two different syllables, 1.4 characters per letter; the reader cuts a written word correctly in 97 % of words.

**What was measured** (12 texts). Word linkage 0.000, core 0.000, ending → core 0.001, four cores 52 %, attested in B 55 %, facts 11.5 (best 13). Distinct words per 20,000 only 808 and once 7 %.

**Verdict: does not make sense.** It hides the order and the cores fit, but the vocabulary is four times smaller, the same flaw as for M7; the grille does not enlarge the vocabulary.

### G3. Strip across two lines, flipped and turned

![G3: strip across two lines in four positions](../../../images/stroje/mrizka_03_pasek.svg)

**Where it comes from.** The line is a unit in the manuscript and the word is wide: a rectangle also has four positions without overlap (as it lies, turned by 180°, turned over, both). A strip of 2 × 8 cells for two lines, 4 windows.

**Aid.** A strip of parchment the width of a line and the height of two lines with a mark in the corner; one moving part, it need not be square. **Input.** Text by syllables. **State.** Position of the strip.

**Step.**
1. Translate the syllable by the table into a word and write it into the windows by lines.
2. After it is filled, turn the strip end first, then turn it over, then end first again.
3. Copy the two full lines into the book.

**Example.** AQUA: `or` and `cheokor` at places 2 and 4 of the upper line.

```
G3, strip 2 x 8; windows cut at (row, column): (1,2) (1,4) (1,8) (2,6)
   syllables: a qua vi tae bis in die re ci pe ra di cem et fo lia
   position 1           .       [or]          .  [cheokor]          .          .          .     [aror]
                        .          .          .          .          . [pcheosor]          .          .
   position 4         dor         or      pchdl    cheokor      chkor   [keoain]      kaior       aror
                   lkaiin      [kar]     chedor   [kchoor]   chckhhor   pcheosor       aior    [olkor]
   copied out by rows: dor or pchdl cheokor chkor keoain kaior aror lkaiin kar chedor kchoor chckhhor pcheosor aior olkor
   read back through the grille: a qua vi tae bis in die re ci pe ra di cem et fo lia
```

**What was measured** (12 texts). Word linkage 0.019 (9 of 12 under 0.025), core 0.002, ending → core 0.002, four cores 24 %, facts 7, distinct words 2,694, 1.7 characters per letter.

**Verdict: does not make sense.** It is measured like G1 and the line it is based on gives it nothing: the copied lines of the strip have neither a first nor a last word that differs from the others.

### G4. A grille of a different size on every sheet

![G4: four grilles of different sizes and two sheets](../../../images/stroje/mrizka_04_velikosti.svg)

**Where it comes from.** The sheet has favoured endings, so something is set on the sheet; for a grille most simply the size. Four grilles (3 × 3 to 6 × 6) in a case and a note on the margin of the sheet.

**Aid.** Four interchangeable parchment grilles, one lies in place. **Input.** Text by syllables and the choice of a grille for the sheet. **State.** Which grille lies, its position and how full it is.

**Step.** At the start of the sheet select a grille and note it on the margin; write as in G1; copy the squares of the sheet one after another.

**Example.** AQUA in a 4 × 4 square as in G1; on a sheet with a 5 × 5 grille a sentence of 25 syllables goes into 7 windows in the first position (with the middle one) and 6 in each of the others.

**What was measured** (12 texts). Word linkage 0.017 (9 of 12 under 0.025), core 0.001, ending → core 0.002, four cores 24 %, facts 8; block 9 to 36 words.

**Verdict: does not make sense.** Numbers as for G1; the period test sees it worse, which gives the aid nothing, and a note on the margin of the sheet would have to be visible in the manuscript.

### Period test: can a grille be recognised?

![Folding over the period: text from a grille at the correct and wrong N, the manuscript at the best N found, and the lumpiness by N](../../../images/stroje/mrizka_05_slozeni.svg)

**How it works.** The grille puts the neighbours from the input every time on the same two places of the square. If the text is cut into pieces of N words and for every place in a piece and every shift d it is summed up how much the word at that place and the word d further belong together, then at the correct N some places light up, at a wrong one it is smeared out.

**Procedure** (`scripts/archive/analysis/grille_test.py`):
1. A table of neighbours from the same text: by how much more often the second word stands 1 to 24 places after the first than the frequencies give (logarithm of the ratio, the pair being evaluated is left out of its own count), arranged into rows and columns.
2. Every place p and shift d gets the value of the pair (word at p, word at p + d).
3. Folding: the values are summed by p modulo N, the mean is subtracted from every piece; the measure is the chi-square of the profile against a flat one in deviations (lumpiness z).
4. Spectrum: the same values as a periodogram; the power in the first six lines at multiples of 1/N.
5. N from 8 to 200. A finding is when the highest z stands at the correct N and is at least 12; the threshold is above everything that texts without a grille gave (shuffled at most 8.8, one text with a real period in the source 10.4; spectrum on a shuffled text up to 12.6).

**Power.** 20 texts, from each 11,000 units written by a randomly cut grille, and the same texts shuffled inside pages of 300 words; input as ordinary words of the text, or as words of a syllable table (linkage 0.6 bits). "Correct N found", in brackets "shuffled text: something found".

| block | folding, words of the text | folding, syllable table | spectrum, words of the text | spectrum, syllable table | z at the correct N, median and lowest |
|---|---|---|---|---|---|
| 9 (3 × 3) | 95 % (0 %) | 100 % (0 %) | 95 % (0 %) | 100 % (0 %) | 29.3; 10.7 |
| 16 (4 × 4) | 95 % (0 %) | 95 % (0 %) | 90 % (0 %) | 95 % (0 %) | 32.6; 14.4 |
| 25 (5 × 5) | 100 % (0 %) | 100 % (0 %) | 100 % (0 %) | 100 % (0 %) | 36.1; 17.4 |
| 36 (6 × 6) | 100 % (0 %) | 100 % (0 %) | 60 % (10 %) | 30 % (0 %) | 34.0; 13.1 |
| 64 and 100 (supplement) | | 100 % (0 %) | | 50 and 25 % (0 %) | |

Folding is more sensitive than the spectrum: for larger blocks the spectrum picks out a divisor, because the sharp pattern of the grille splits the power into many lines.

![Spectrum: text from a 6 × 6 grille and three hands of the manuscript](../../../images/stroje/mrizka_06_spektrum.svg)

**When the test goes blind** (10 texts, syllable table, folding, N in steps of four):

| case | found | z, median |
|---|---|---|
| pages of 150 to 350 words, last square unfinished, page beginnings known | 100 % | 33 to 96 |
| the same, page beginnings unknown | 0 % | 4 to 5 |
| windows filled by columns | 100 % | 27 to 71 |
| in every second square a word is lost in copying | 0 % | 4 to 5 |
| G2 measured on whole words | 1 of 10 | 4.8 |
| G2 measured front piece against back | 10 of 10 (N = 18) | 78.5 |
| G3 | 10 of 10 (N = 16, sometimes 8) | 88.0 |
| G4 | 0 of 10 | 7.4 |

The test needs the counting of places not to change (no lost, added or space-split word) and it needs to be known where the squares begin.

**Manuscript.** [Hands 1, 2 and 3](../../../SCRIBES.md) separately (10,481, 10,806 and 11,703 words of paragraph text), N from 8 to 200, squares across the whole hand, or from every page, paragraph or line. The highest z:

| | whole words | words without the beginning | the same pages shuffled |
|---|---|---|---|
| hand 1 | 4.2 to 5.5 | 4.1 to 5.8 | 1.4 to 4.7 |
| hand 2 | 3.7 to 5.8 | 4.4 to 5.9 | 4.1 to 4.8 |
| hand 3 | 3.7 to 6.2 | 3.6 to 7.2 | 2.5 to 4.7 |

At sizes 9, 16, 25, 36 the z is at most 5.5 and the best N jumps without order. Front piece against back gives in paragraphs and on lines of hands 2 and 3 a z of 8 to 19, but raised across all N at once; without the first line of the paragraph it falls to 4.5 to 6.9 and with blocks from the second word of the line to 6.0 to 9.9: it is the first line of the paragraph and the first word of the line, not a period. A grille with different beginnings, with a size changed per sheet, with cells that merge and split in copying, or a grille over signs or syllables inside a line is not excluded by this test; those are in `TODO.md`.

**Against the earlier measures.** The [old measure of the gain from a word](../EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) 1 to 300 places back (`scripts/archive/analysis/word_distance.py`, F16) gives on texts from a grille at distances 1 / 2 / 3 / 4: without a grille 0.884 / 0.377 / 0.182 / 0.115, 3 × 3 grille 0.144 / 0.076 / 0.066 / 0.034, 6 × 6 grille 0.070 / 0.047 / 0.021 / 0.025; the manuscript at distances 2 to 4 at most 0.004. A grille over words with a strong linkage would therefore be seen by it as well. The period test moreover finds a grille filled by columns, determines the size of the square and also works with the weak tie of ordinary words.

### Wheel periods: the same construction over the pieces of a word (measured)

The same approach (folding over the period and the spectrum) searched, over the front piece, the number of `e` and the back piece, for a wheel stepped per word, per line, per sheet and only in lines with the same first letter, for 2 to 40 positions (`docs/pozorovani/periody_kol.md`, script `scripts/archive/analysis/wheel_periods.py`, output `data/results/2026-10-03_wheel_periods/wheel_periods_run.txt`). **Nothing in the manuscript:** the highest score 4.1 at a threshold of 5, controls without a wheel give up to 4.5. Power: the test finds a wheel stepped per word that drives at least half of the words every time (4 to 17 positions, even two wheels at once); a wheel stepped per line only when it drives every line; a wheel per sheet the test does not decide, there are few sheets. A ring shifted according to the content turned out like T6: the manuscript is above the shuffled text, but random preferences for pairs of neighbouring words are just as high.

### What a grille cannot do (measured)

- **Seam.** Last sign of a word → first sign of the next (over a shuffled page): manuscript 0.138 / 0.257 / 0.238, text from a grille 0.000 for all four machines. The seam arises only through a layer in the copying (`-y` → `qo-`, `-n`, `-l`, `-r` → `o-` for words on `k` and `t`): G1 0.265, G3 0.253, G4 0.259 bits, word linkage rises only from 0.016 to 0.020 and the layer can be taken off in 99.9 % (for G2 only in 89 % and the seam almost does not arise, 0.021).
- **Marks on the line edges.** The first word of a line begins with `y`, `d` or `s` in 36 to 44 % of lines, inside 7 to 24 % of words; in G1 with a seam 3.9 % at the beginning and inside alike. Place in the line → ending: manuscript 0.026 and 0.045, all four machines 0.000.
- **Sheet.** A grille does not make the favoured endings of the sheet; a disc turned once per sheet makes them.

| machine | property | satisfies it | word linkage | four cores | length | verdict |
|---|---|---|---|---|---|---|
| G1 windows random / never side by side | linkage with unequal frequencies | halfway: 0.042 / 0.016, frequencies unchanged | 0.042 / 0.016 | 24 % (table) | 1.7 | does not make sense; as an idea undecided |
| G2 square of halves | word from a front and a back piece | yes: 0.000 and 52 % | 0.000 | 52 % | 1.4 | does not make sense (808 words) |
| G3 strip 2 × 8 | line as a unit | no: lines without edges | 0.019 | 24 % | 1.7 | does not make sense |
| G4 grille by sheet | sheet as a setting | no | 0.017 | 24 % | 1.7 | does not make sense |
| manuscript | | | 0.005 | 45 to 53 % | | |

A grille can therefore at most be the middle layer: the table gives the words and frequencies, the grille erases the order, the seam and the line marks are added only in the copying, and between the layers there is no tie that could be measured.

## (g) Family of economical ciphers

RemoteFox's question: could the manuscript be [produced by an economical cipher built on three parts of a word](../EXPERIMENTY_do_2026-10-29.md#muze-rukopis-vyrobit-usporna-sifra-na-trech-castech-slova), that is, one that is not longer than about twice the input? The ciphers wrote one text from every language group in `data/period` (63 texts; the ciphers with syllables and the cipher without vowels 50 texts written in Latin script), 20,000 words from each. Computed by `scripts/archive/cipher_family.py` (prism `scripts/archive/machine_prism.py`); outputs `data/results/2026-10-02_cipher_family/cipher_family_run1.txt` (batch 1), `data/results/2026-10-02_cipher_family/cipher_family_run2.txt` (batch 2), `data/results/2026-10-02_cipher_family/cipher_family_run3.txt` (batch 3), `data/results/2026-10-03_machine_prism/machine_prism_run.txt` (batch 4). Medians across texts.

| cipher | batch | texts | facts of 21 | word linkage | core linkage | ending → core | four cores | length |
|---|---|---|---|---|---|---|---|---|
| pairs of letters (M1): the first gives the core from a fixed ring, the second the ending from a disc turned per sheet | 1 | 63 | 13 | 0.151 | 0.055 | 0.022 | 50 % | 1.81 |
| syllables (M6 A): the beginning of a syllable with a vowel gives the core, the remainder the ending | 1 | 50 | 10 | 0.636 | 0.521 | 0.046 | 25 % | 1.79 |
| triples of letters: one for the core, one for the ending, one for the beginning | 1 | 63 | 7 | 0.112 | 0.014 | 0.009 | 45 % | 1.38 |
| consonants: vowels omitted, consonants in pairs | 1 | 50 | 12 | 0.065 | 0.013 | 0.013 | 54 % | 1.81 |
| pairs, both rings turn: the ring of cores is turned by the written ending, the disc of endings by the written core | 1 | 63 | 13 | 0.011 | 0.003 | 0.255 | 34 % | 1.89 |
| syllables, both rings turn (M6 B) | 1 | 50 | 11 | 0.001 | 0.000 | 0.205 | 15 % | 1.92 |
| syllables, step per line: the rings shift by a place with every word of the line, anew on a new line | 1 | 50 | 10 | 0.099 | 0.040 | 0.051 | 16 % | 1.87 |
| syllables, running key (M6 C): the rings are set by another text read in parallel | 1 | 50 | 12 | 0.000 | 0.000 | 0.000 | 9 % | 2.02 |
| syllables, key from the input: the rings are set by the syllable written just before, as it stood in the input | 1 | 50 | 9 | 0.239 | 0.260 | 0.058 | 10 % | 2.02 |
| check, shuffled letters: pairs of letters over the letters of the same text in random order | 1 | 63 | 14 | 0.004 | 0.000 | 0.000 | 50 % | 1.81 |
| indicator: a word is one letter; the scribe chooses the core from a few favourites and uses it to say which alphabet the ending is in | 2 | 63 | 14 | 0.042 | 0.039 | 0.004 | 76 % | 3.3 |
| syllables, running key on a quarter of the words | 2 | 50 | 9 | 0.198 | 0.119 | 0.020 | 21 % | 1.9 |
| syllables, running key on half of the words | 2 | 50 | 10 | 0.032 | 0.010 | 0.007 | 17 % | 1.9 |
| syllables, running key on three quarters of the words | 2 | 50 | 12 | 0.000 | 0.000 | 0.001 | 9 % | 2.0 |
| syllables with filler: after every second syllable a word without meaning from the favourite cores | 2 | 50 | 11 | 0.082 | 0.099 | 0.011 | 45 % | 2.4 |
| syllables, line in a jumble (even first, then odd) | 2 | 50 | 9 | 0.164 | 0.090 | 0.014 | 25 % | 1.8 |
| only the first syllable of every word | 2 | 50 | 10 | 0.279 | 0.129 | 0.017 | 32 % | 1.7 |
| two discs and an `e` counter, back disc per sheet (M7 A) | 3 | 50 | 10 | 0.277 | 0.032 | 0.026 | 51 % | 1.4 |
| two discs and an `e` counter, both turn (M7 B) | 3 | 50 | 9 | 0.003 | 0.002 | 0.072 | 51 % | 1.4 |
| prism, syllable as a number (M7b a) | 4 | 50 | 4 | 0.939 | 0.028 | 0.048 | 61 % | 0.97 |
| prism, syllable by pieces (M7b b) | 4 | 50 | 4 | 0.863 | 0.317 | 0.168 | 40 % | 1.25 |
| **manuscript** | | | | 0.005 | 0.000 to 0.003 | 0.030 (A), 0.082 (B) | 45 (A), 53 % (B) | |

- **A cipher that writes in the order of speech fails on word linkage.** Ciphers without a state changed per word leave 0.07 to 0.94 bits between neighbouring words. A shift that merely counts the words in a line, is governed by the previous syllable of the input, shuffles the line or writes only the first syllables does not hide the order.
- **A state changed after every word hides the order, but pays something for it.** When it is determined by the word just written, the linkage drops to 0.001 to 0.011, but the previous ending gives away the next core (0.2 bits against 0.03 to 0.08); when it is determined by something outside the text (a running key), no trace remains, but the frequencies of the cores flatten out (9 %).
- **Between "the order is visible" and "the frequencies are flat" there is no position that would fit.** The larger the share of words the key covers, the less the order is visible and the flatter the cores are: a quarter 0.198 and 21 %, a half 0.032 and 17 %, three quarters 0.000 and 9 %. Filler repairs the frequencies (45 %), does not hide the order (0.082) and lengthens the writing.
- **Closest of the first two batches is the indicator:** it has unequal cores for free, because the scribe chooses them, satisfies 14 facts, linkage 0.042 (lowest 0.028); still eight times more than the manuscript and a spelling three times longer than the input.
- **M7 B is the first cipher with unequal cores (51 %) and without order (0.003),** but the unequal frequencies come from the list of seventeen front pieces, not from the text, and the cipher fails on the vocabulary (855 distinct words per 20,000, 2 % once; in detail in the section on M7).
- **Two letters per word are not enough for the vocabulary** (at most 18 × 18); the unit must be a syllable or something larger.
- **Check:** the same letters shuffled give linkage zero and 14 facts of 21, more than any cipher over a real text (4 to 14). The number of satisfied facts therefore does not say whether there is a text behind the spelling.

None of the 21 ciphers gives both unequal frequencies of the cores from the text and no order of speech at a spelling at most twice as long as the input. These are 21 tried ciphers, not a proof about the whole family; what remains unmeasured is a state that is not visible in the text and yet does not flatten the frequencies of the cores.

## (h) Synthesis: what follows for the aid

> !! **A folio with a list of words whose words are shuffled by a grille changed per sheet, with copying rules (S1), hides the order of speech; it has nothing else of the mechanism.** It satisfies the four measures of the [summary table](#summary-table-of-all-machines-against-the-manuscript-as-it-is-written) by the median across 50 texts (word linkage 0.000, four cores 41 %, 2,108 distinct words, 0.89 characters per letter); by texts it satisfies them in 14 of 50. The frequencies of the cores, the word length, the line edges and the [labels](../../../PROPERTIES.md#labels-and-pictures) it has from tables and rules read off the manuscript, and the same machine over shuffled words of the input comes out the same. It does not satisfy the [seam](../../../PROPERTIES.md#seam-between-words) even with a seam table copied from the manuscript: 0.105 bits against 0.24 to 0.26 for hands 2 and 3. The [period test](#period-test-can-a-grille-be-recognised), as it ran, did not find the grille, but it could not see it: it folded across the whole text with a single size. Folded from the beginning of the sheet it sees it for S1; it did not run that way on the manuscript. It fails on the share of words occurring once (34 % against 65 %), on the vocabulary (2,108 distinct words against 3,290; without the drawn beginning of the word 1,046 against 2,363) and on the sheet preference, which is three times weaker. Doubles of words (S2) do not hide the order of speech, a chain over the folio (S3) leaves a trace and flattens the cores. A wheel stepped per word over half of the words and a wheel per line over every line are not in the text; a sheet and weaker wheels the test does not decide. Corrected according to the [third review](../../pozorovani/recenze_2026-10-06.md); it used to say here that S1 is closest to the manuscript and also satisfies the seam.

It holds against the text as it is written. Against the manuscript with the merged words split, S1 drops out of the band of four cores and loses first place ([table against the cast manuscript](#summary-table-against-the-cast-manuscript)).

The section has three parts: which of the unfinished things could be tested to the end, what each conclusion says about the physical aid, and three machines composed of what worked in the individual machines.

### Things tested to the end

Of 65 machines and the tests T1 to T7, fifteen things remained unfinished: the notes "not measured", "measured only on N texts", "undecided" and "the test does not exclude this". Nine could be tested to the end by the same measurement, for six it cannot be done or other work does it. Measured by `scripts/archive/machines_synthesis.py` (modes `extra` and `period`), output `data/machines_synthesis/run.log`, lines by texts `data/machines_synthesis/extra.jsonl`, `data/machines_synthesis/runs.jsonl` and `data/machines_synthesis/period.jsonl`.

**New measure: the tie of the front and back piece.** How many bits the front piece of a word (with the beginning) says about its back piece, over back pieces shuffled in blocks of 300 words. Manuscript 0.35 (language A) and 0.32 (B); it is a different cut of the word than the number 0.56 to 0.74 above, therefore it is compared only with this. Check: M7 B, where both pieces are shifted by the previous word, should give almost zero, and gives 0.026.

| what was unfinished | how tested | result |
|---|---|---|
| M7 B and O2: "the front and back piece see each other in the manuscript; in form B they should have nothing in common, not measured" | tie of pieces and folio measures on 13 texts (every fourth group) | **confirmed, B destroys the tie:** M7 B 0.026, M7 A 0.061, manuscript 0.32 to 0.35; in closed cells M7 B 20 % of words (manuscript 2 to 4 %), number of `e` about the back piece 0.000 bits (manuscript 0.12 to 0.42). Discs turned separately do not produce the construction of a word, even if they hide the order |
| W8 measured on only four texts | the same machine on 17 texts (every third group) | the numbers hold: linkage 0.001 (15 of 17 up to 0.025), four cores 42 %, 4,705 distinct words, spread of length 2.68, seam 0.039, facts 8 |
| O10 on nine texts, "undecided as a whole aid" | the same machine on 17 texts | the numbers hold: linkage 0.011 (15 of 17), ending → core 0.032, four cores 46 %, 1,352 distinct words, facts 10; it still fails on the vocabulary |
| end of line without `e`: "no machine produces it other than by filler" | a copying rule in S1 to S3: the line breaks after a word without `e` when it is almost full (8 to 11 words) | **the break rule suffices, but overshoots:** last word without `e` 95 % against 59 % inside (manuscript 76 to 87 % against 54 to 74 %); `-m` at the end 22 % against 3 % inside (manuscript 11 to 18 % against 1 to 2 %) |
| W8: weak seam, "only words on `k` and `t` get it" | a seam slip read off the manuscript for all words (S1 to S3) | seam 0.105 to 0.152 bits (manuscript 0.136 hand 1, 0.26 and 0.24 hands 2 and 3; W8 0.039); the beginning can be taken off in reading in one way for 90 % of words |
| G1 "undecided as an idea"; the period test "does not exclude a grille with a size changed per sheet" | S1 is a grille over whole words of the folio, 3 × 3 to 6 × 6 per sheet; period test on 7 texts | **a grille per sheet is not seen by a test folded across the whole text (sizes 9 and 25 were not tried):** highest score 3.8 to 9.0 (threshold 12), best N never 9, 16, 25 or 36; the same test on S2 without a grille gives 2.9 to 10.2. Word linkage 0.000 on all 50 texts |
| "what remains unmeasured is a state that is not visible in the text and yet does not flatten the frequencies of the cores" (family of ciphers) | S2: free doubles of the words of the list, no state in the text | **it does not hide the order:** linkage 0.177 (lowest 0.033, no text up to 0.025); doubles only dilute the order |
| P10: "what is missing is an amplification of the preference, not a turn" | S2: the scribe chooses a double with an ending that is the fashion of the sheet (2.5 times more often) | **it does not amplify:** sheet → back piece 0.041 as without a fashion (S1 0.042), manuscript 0.110 to 0.154; only the sixty most frequent words have doubles and that is not enough for the endings of the sheet |
| P2 "makes sense as a description of labels" | labels of S1 to S3 written with the seam row "nothing before" | `o-` before a gallows 100 % (manuscript 80 and 90 %), labels on `o` 52 % (54 and 64 %) |

**What cannot be tested to the end or other work does it:**

- **T1, a disc with a different window** (M1). Not needed: both the turn and the replacement of the disc per sheet are excluded by the measurement of the order of shares in group (d) (rank correlation 0.00 against 0.67 to 0.75 in the manuscript) and that holds for every window, because any window moves the pieces to other places.
- **T2, marks for ordinary words** (M2, "the test has little power"). The power grows only with the number of words of one hand and that is given; another test on the same data would have the same limit.
- **T4, the form "the core is the beginning of an inflected word".** That form is held by precisely the abbreviations of machines S1 to S3 (first syllable → cell, word ending → prefix), but T4 looks for the ending class in the ending, not in the prefix; for the prefix a new test would be needed and there is none here.
- **T6, a disc at half strength** (stepping of the first sign of the line). The search for wheel periods (`docs/pozorovani/periody_kol.md`): a wheel stepped per line that would drive the first word of every line is not in the manuscript; a wheel that drives only some of the lines the test does not exclude, so half strength remains open.
- **T7, "the scribe avoided coincidences", or "labels are rarer words".** To tell them apart one needs a source of rare words with the same frequency as the labels, which the manuscript does not have; with 1,037 labels it cannot be decided.
- **M9, the flaw of the measure ending → core.** It is a flaw of the measure for a machine that fails on the order of speech (0.436), a correction would not change the verdict.

### What the text says about the aid

Every row of the table "[What the text requires of the aid](#what-the-text-requires-of-an-aid)" (above) translated into a physical thing, in one sentence:

| property of the text | what follows from it for the aid |
|---|---|
| word construction | a word is taken from one cell of a table whose rows are front pieces and whose columns are the number of `e` with the back piece; the three parts of a word are three edges of one folio, not three wheels |
| parts are tied | the cell is selected whole, not by two discs set each separately; the tie lies in which cells are filled in |
| stops | the table has crossed-out cells according to three rules and the scribe writes only into the open ones; a stop is a property of the folio, not a peg on an axis |
| word budget | the beginning of the word (1.4 bits) carries no message and is supplied only by the copying; five to six bits remain for the cell, that is, a folio of a few hundred open cells |
| vocabulary size | a few hundred cells for 3,290 distinct words are not enough; the vocabulary must grow by what is added to the cell (prefix, beginning) |
| once-only words | the written word belongs to one word of the text, not to a syllable; a rare word of the input gets a rare form |
| word length | one cell per word and at most a short prefix (`l`, `ol`, `r`), never two full settings one after another |
| sheet | nothing is turned or replaced on the sheet; the sheet preference comes from the input (topic) or from the habit of the scribe, who chooses between equivalent forms |
| order of shares between sheets | the same folio holds for the whole book; what changes is how often which cell is used, not what it means |
| line | a line has no position of the aid; the beginning of a line is only the place where the seam returns to rest |
| letter at the beginning of a line | a slip of prefixes for copying (by the first sign of the word, different from the one a line above), outside the cipher |
| end of line | the "before a pause" form is made by the copying: the line breaks after a word without `e` and the final `r` is written as `m` |
| first line of a paragraph | an ornamental `p` or `t` before the first word of the paragraph, a rule of the script |
| seam | the beginning of a word (`qo`, `o`, `d`, `y`, `s` or nothing) is chosen in copying by the last sign of the word before it in the same line; a slip with a seam table, one link |
| word linkage | a fixed folio leaves the order of speech whole, so whole words must be shuffled, or a state that breaks the order without a trace |
| frequencies of cores | the inequality of the cores is in the folio (frequent words of the input stand on frequent cells); neither a state nor shuffling may change which cell a word gets, at most choose between equivalents |
| echo | nothing holds a position across several words |
| labels | a label is a word from the folio written with the seam row "nothing before" (`o-` before a gallows) |
| length of spelling | a cell per word gives about one character per letter of input, far below the limit |

From this follows an aid of two to three parts and with copying rules:

1. **A folio with a table** front piece × (number of `e`, back piece) with crossed-out cells; one cell per word of the text.
2. **A list of frequent words on the cells** (nomenclator): the most frequent word of the input on the most frequent cell.
3. **An abbreviation for the other words by one cell:** the beginning of the first syllable selects the row, the remainder of the first syllable the open cell in the row, the end of the word a short prefix; the prefix also says that the word is not from the list.
4. **Nothing changes per line or per sheet and nothing is fixedly stepped per word:** a wheel stepped per word that would drive at least half of the words would be found by the search for wheel periods, and it found nothing (`docs/pozorovani/periody_kol.md`).
5. **The order of speech is hidden without a trace and without evening out the frequencies:** by shuffling whole words, or by a choice between equivalent forms of the same word.
6. **Copying rules:** the beginning of the word by the seam, a prefix of the first word of a line, `p`/`t` at the start of a paragraph, a line break after a word without `e`, final `r` as `m`; a label with the seam row "nothing before".

The table and lists in machines S1 to S3 are invented in the same way as elsewhere on the page: cells are open where the manuscript has the given form at least three times, and arranged by frequency in the manuscript; the most frequent word of the input gets the most frequent cell.

### Machines S1 to S3

**Predictions, written down before the measurement.** All three have the same folio and the same copying rules, so they should satisfy alike the word length (spread around 1.6 to 1.9, words of one and two pieces), the seam (0.13 to 0.25 bits), line prefixes, end of line without `e`, labels on `o-`, four cores 45 to 53 % and a spelling length of about one character per letter. I expect a vocabulary of 2,500 to 3,500 distinct words. The sheet preference will be weaker than in the manuscript because nothing is turned (P10: about five times), the order of preference among sheets will remain. They differ in how they hide the order of speech:

- **S1 (grille per sheet):** word linkage 0.005 to 0.02, trace ending → core under 0.03, the period test will find nothing because the size of the grille changes per sheet.
- **S2 (doubles):** doubles only dilute the order; linkage 0.03 to 0.08, that is above the manuscript. The sheet fashion at the choice of a double strengthens the sheet preference and leaves the order of preference.
- **S3 (chain):** linkage under 0.02, but the trace ending → core 0.06 to 0.2 and a weaker tie of the front and back piece, because both rings turn separately; a larger vocabulary, more words once.

**What came out, briefly.** The common parts came out as expected, except for four cores (41 % for S1, not 45 to 53 %) and the vocabulary (2,000 to 2,700 distinct words and only 34 to 40 % once). For S1 the prediction came out whole, for S2 worse (linkage 0.177), for S3 the trace is stronger still (0.366) and the tie of pieces on the contrary holds, because the chain falls only on open cells.

#### Common: folio and copying

**Folio.** Parchment with a table: 20 rows are cores (front piece without the beginning: nothing, `k`, `ch`, `t`, `sh`, `kch`, `tch`, `cth`, `pch`…), 60 columns are the number of `e` with the back piece (`aiin`, `edy`, `y`, `ar`, `ol`, `ey`, `eey`…). 514 cells are open (where the manuscript has the given form at least twice), the others are crossed out. On the upper half of the open cells (by frequency) stand the words of the list: the most frequent word of the input on the most frequent cell. With the folio come two slips: of prefixes (word ending → `l` or `ol`, otherwise nothing) and of the seam (the beginning of a word by the last sign of the word before it and the first sign of the new word, with shares from the manuscript). In an afternoon: the folio and two slips with a pen and a ruler, no moving part.

**Abbreviation.** A word that is not in the list is written by one cell: the beginning of the first syllable (consonants up to the vowel) selects the row, the remainder of the first syllable selects one of the free open cells of the row (those where a word of the list does not stand), and the second or third most frequent final letter of the text adds the prefix `l` or `ol`. The reader recognises an abbreviation by the cell not being in the list; the abbreviation is completed by the language (first syllable and ending class), it is unambiguous for 5 % of abbreviations.

**Copying.** (1) The beginning of the word (`qo`, `o`, `d`, `y`, `s` or nothing) by the seam slip, only inside a line. (2) The first word of a line gets a beginning from the row "beginning of line", different from the first sign of the line above. (3) The first word of a paragraph gets `p` or `t`. (4) The line breaks after a word without `e` when it has at least a word fewer than the scribe wanted (8 to 11 words), at the latest a word later; the final `r` of the last word is written as `m`. (5) Label: a word with the row "nothing before", `o` before a gallows. The beginning carries no message, so the folio does not have it.

**How it is measured.** Like the family of ciphers ([section g](#g-family-of-economical-ciphers)): 50 texts, one from every language group written in Latin script (the first file of the group over 400 kB), 20,000 words from each, medians. In addition the word-shape measures from group (e), the sheet, `e` tie and label measures from group (d) computed by the same function on the manuscript (blocks of 300 words inside sheets), line edges, seam and tie of pieces by the same function on language A and B. Script `scripts/archive/machines_synthesis.py`, output `data/machines_synthesis/run.log`, lines `data/machines_synthesis/runs.jsonl`, manuscript `data/machines_synthesis/reference.json`, samples `data/machines_synthesis/examples.json`, figures `scripts/archive/synthesis_figures.py`.

| | S1 grille per sheet | S2 doubles | S3 chain | manuscript |
|---|---|---|---|---|
| facts of 21 | 13 (most 16) | 11 | 11 | |
| word linkage | **0.000** (50 of 50 up to 0.025) | 0.177 (0 of 50) | 0.060 (4 of 50) | 0.005 |
| core linkage | 0.000 | 0.066 | 0.091 | 0.000 to 0.003 |
| ending → core | −0.031 | 0.106 | 0.366 | 0.030 to 0.082 |
| four cores | 41 % | 39 % | 18 % | 45 and 53 % |
| distinct words per 20,000 | 2,108 (1,275 to 2,684) | 2,022 | 2,722 | 3,290 |
| of them once | 34 % | 35 % | 40 % | 65 to 68 % |
| attested in B | 47 % | 44 % | 42 % | |
| spread of word length | 1.43 | 1.46 | 1.38 | 1.56 |
| words of 1 / 2 / 3 pieces, cannot be decomposed | 60 / 18 / 4 %, 17 % | 57 / 19 / 6 %, 18 % | 40 / 24 / 6 %, 29 % | 57 / 27 / 4 %, 12 % |
| seam | 0.105 | 0.114 | 0.152 | 0.136 / 0.26 / 0.24 |
| tie of front and back piece | 0.44 | 0.51 | 0.59 | 0.35 (A), 0.32 (B) |
| number of `e` about the back piece | 0.36 | 0.38 | 0.35 | 0.12 / 0.42 / 0.41 |
| words in crossed-out cells | 10 % | 12 % | 23 % | 2 to 4 % |
| first word of a line without a beginning, against inside | 42 / 53 % | 41 / 52 % | 42 / 54 % | 21 to 23 / 47 to 52 % |
| last word without `e`, against inside | 95 / 59 % | 94 / 57 % | 95 / 58 % | 76 to 87 / 54 to 74 % |
| last word on `-m`, against inside | 22 / 3 % | 22 / 3 % | 20 / 3 % | 11 to 18 / 1 to 2 % |
| same first sign one under another (ratio to shuffle) | 0.41 | 0.41 | 0.42 | 0.39 (A), 0.67 (B) |
| sheet → back piece | 0.042 | 0.041 | 0.010 | 0.110 / 0.154 / 0.147 |
| rank correlation of sheet shares; sorted shares | 0.73; 0.011 | 0.71; 0.010 | 0.74; 0.003 | 0.67 to 0.70; 0.044 to 0.064 |
| labels: `o-` before a gallows; on `o` | 100 %; 52 % | 100 %; 55 % | 100 %; 52 % | 80 and 90 %; 54 and 64 % |
| length of spelling | 0.89 | 0.91 | 0.94 | |

Sheet → back piece and sorted shares are over pieces dealt randomly to sheets, the manuscript by hands 1 / 2 / 3. The seam of the manuscript is the same measure by hands.

#### S1. A folio with a list of words, a grille per sheet and copying rules

![S1: folio with a table and the words of the list, slip of prefixes and seam, parchment grille; spelling of AQUA in four positions of the grille and the copy](../../../images/stroje/synteza_01_seznam_a_mrizka.svg)

**Where it comes from.** From all the rows of the table of requirements at once: a word is one cell of the folio (construction, tie, stops, length), frequent words have their own cell (the heavy head of the vocabulary), the order of speech is hidden only by shuffling whole words (W3, W8, G1), and so that the period test does not see it, the size of the grille changes per sheet (G4). The seam, line edges and labels are copying rules (O10, P2).

**Aid.** A folio with a table and two slips (above) and four grilles of stiff parchment 3 × 3, 4 × 4, 5 × 5 and 6 × 6 with windows cut with a knife; one moving part, the grille. The size is taken by the order of the sheet (first sheet 3 × 3, second 4 × 4…), so the reader knows it without a note. Evidence of a rotating grille from the time of the manuscript is missing ([section f](#f-rotating-grille-g1-to-g4)).

**Input.** Words of the text. **State.** The grille of the sheet, its position and how many windows are full; nothing is derived from what is written.

**Step.**
1. Find the word in the list; if it is there, copy its cell. Otherwise the abbreviation: row by the beginning of the first syllable, free cell by its remainder, prefix by the last letter.
2. Write it into the next window of the grille; when the windows are full, turn the grille by a quarter turn, after four positions copy the square by lines onto a wax tablet.
3. Copy into the book with the copying rules (beginning by the seam, line prefix, `p`/`t` of the paragraph, break after a word without `e`, `-m`).

**Example** (`scripts/archive/machines_synthesis.py examples`, tables of the Latin herbal; *aqua* is the 16th most frequent word in it):

```
aqua    in the list: row k, column ar              -> kar
        the 3 × 3 grille (first sheet) puts it at the 3rd place; for a word on -y the copying adds y -> ykar
sentence aqua vitae bis in die recipe radicem et folia salviae et coque in vino albo
  after the grille:  et recipe aqua in vitae folia radicem bis die albo salviae in et coque vino
  cells:             aiin tcheody kar l pchody kair tcham olchckhd keed eaiin ch l aiin kcheody cheey
                     (recipe, vitae, radicem, bis, albo, salviae are abbreviations; bis has the prefix ol)
  copy:              taiin tcheody ykar ol pchody kair tcham dolchckhd / keed seaiin ch ol daiin okcheody cheey
```

**What it produces.** Words of one cell and a short prefix without the order of speech; the same word every time with a different beginning; the seam only inside a line; labels on `o-`.

**What was measured.** The table above. All four measures of the summary table in the band; the period test on 7 texts finds nothing ([tests to the end above](#things-tested-to-the-end)). It fails on the share of words occurring once (34 %; in the facts "hapax share" on all 50 texts), on the vocabulary (2,108 against 3,290), on bits per sign and the sign tie across the word boundary, on the sheet preference (0.042 against 0.11 to 0.15, sorted shares four times smaller) and on clusters of frequent words (1.19, manuscript 1.25 to 2.0). Four cores 41 % are at the edge of language A (45 %): words of the list have 60 %, abbreviations fall onto rare cells. The first word of a line has a beginning more often than in the manuscript (42 % without a beginning against 21 to 23 %) and the end of line without `e` overshoots (95 %).

**Verdict: makes sense as the closest whole, undecided as an aid of the manuscript:** the only machine that satisfies order, frequencies, word length, seam, edges and labels at once; the vocabulary is a third smaller and words once are half, because an abbreviation by one cell merges rare words, and the sheet preference without turning is not enough.

#### S2. A folio with a list where frequent words have doubles

![S2: folio where the word et stands on many cells; spelling of AQUA and the result on two sheets with different fashion](../../../images/stroje/synteza_02_seznam_s_dvojniky.svg)

**Where it comes from.** From the open question of the family of ciphers: a state that is not visible in the text and yet does not flatten the frequencies of the cores. The choice between doubles (historically the homophones of nomenclators) is such a state; the doubles lie on frequent cells, so the frequencies stay. The sheet fashion at the choice of a double is a test of whether the sheet preference can be a habit of the scribe (P10).

**Aid.** A folio as for S1; the list has half of the words and the upper cells fall to the sixty most frequent words as doubles according to how often the word is written (on the Latin herbal *et* gets 130 cells). No moving part.

**Input.** Words. **State.** None; the sheet fashion (two favoured endings) in the head of the scribe.

**Step.**
1. A word from the list: choose one of its cells, preferably (2.5 times) one whose end is the fashion of the sheet. Other words as the abbreviation in S1.
2. Copying as in S1, without the grille.

**Example.**

```
aqua    in the list, one cell: row k, column ar -> kar; first word of a paragraph -> pkar
sentence  kar tched olpoly l kched pchal pchar ody kair ch par kom l cheey eaiin
          (et once as ody, the second time as par)
copy      pkar tched dolpoly l okched ypchal pchar sody kair ch / opar kom ol cheey qeaiin
```

**What it produces.** The same word differently every time; the order of speech diluted.

**What was measured.** Word linkage 0.177 (lowest 0.033), core 0.066, ending → core 0.106; the rest as S1. The sheet fashion does not strengthen the sheet preference (0.041).

**Verdict: does not make sense.** Free doubles do not hide the order, only dilute it, and are not enough for the sheet preference; the remaining question of the family of ciphers therefore has the answer "no, at least in this form".

#### S3. A folio on a chain with a stop (a wheel with two rings)

![S3: folio, seam slip and a wheel with two rings (cores and columns of the folio); spelling of AQUA and the turn after a word](../../../images/stroje/synteza_03_seznam_na_retezu.svg)

**Where it comes from.** From O2 and O10, the only machines that hid the order by a state, transferred to a folio with words: instead of syllables, the cell of the whole word is shifted along the chain. The stops of the folio (crossed-out cells) are to keep the tie of pieces that M7 B destroys.

**Aid.** The folio and slips as for S1 and a wheel of two parchment rings on a pivot: the inner ring of cores has 34 places (frequent cores several times: nothing eight times, `k` five times, `ch` three times), the outer ring 60 columns of the folio. Two moving parts.

**Input.** Words. **State.** The turn of both rings, given by the word just written; at the start of a line rest.

**Step.**
1. Find the cell of the word (list or abbreviation as in S1).
2. Read the row that many places further on the inner ring, the column that many further on the outer one, as the turn shows; if it falls on a crossed-out cell, go to the next open one in the row.
3. Turn the inner ring by as many places as the number of the written column, the outer one by as many as the place of the written core. At the start of a line return both to rest.
4. Copying as in S1.

**Example.**

```
aqua    first word of a line, rest: row k, column ar -> kar; then the inner ring by 3, the outer by 8
sentence  kar pod olchckhol eeor keed shckhedy cthes eor chkaly am teol shckhedy aiiin keey al
copy      tkar pod solchckhol seeor okeed shckhedy cthes yeor chkaly dam / daiin okcheody tcheos okeey sal
```

**What it produces.** Words of the folio shuffled by the chain; the tie of pieces stays (0.59), because one writes only into open cells.

**What was measured.** Ending → core 0.366, four cores 18 %, word linkage 0.060 (O2 over syllables 0.007: a line of ten words starts from rest and frequent words are then visible), words in crossed-out cells 23 %, sheet → back piece 0.010; unambiguously back only 57 % of words, because several columns of a line arrive at the same open cell.

**Verdict: does not make sense.** A chain over a folio leaves a strong trace, flattens the cores and erases the sheet preference; it keeps only the tie of pieces.

#### What follows from this

- **The order of speech is hidden without a trace only by shuffling whole words.** A state after a word (S3, M7 B, O2) leaves a trace or flattens the cores, doubles (S2) only dilute the order, and a fixed stepping per word that would drive at least half of the words is excluded by the wheel periods. For S1 the grille hides the order: without it the same machine has word linkage 0.13 to 0.14.
- **Word length, line edges and labels can be put into a machine by copying rules and a table; the seam cannot be put in this way (0.105 against 0.24 to 0.26):** one cell per word, a short prefix and the copying rules give them for all three machines, independently of how the order is hidden. What is put in is not explained, though: the cells are words of the manuscript without the beginning and the label rule (`o` before a gallows) is written into the machine hard, so the 100 % for labels is from the construction, not from measurement. The copying rule "beginning by the last sign" produces about 40 % of the seam of the manuscript; the rest sits in the body of the word.
- **Two things remain that none of the 74 machines satisfies:** a vocabulary with two thirds of words occurring once (an abbreviation by one cell merges rare words, spelling out by syllables gives long words) and a sheet preference without turning (a fixed folio gives a third). Both could have a common cause that the folio does not have: rare words written every time a little differently according to the sheet. That is the next question, not a result. What the words occurring once are has been under examination since 5 Oct: after a free splitting of the merged words about 1,215 of them remain in the paragraph text and a quick count says that 1,110 of them can be written as a chain of two to four ordinary words. It is not a finished result; until then the first of those two things holds only with a caveat.
- **The circle.** Of the 15 measures that S1 has in the unified measurement path in the range against the text as it is written, the grille makes two (word linkage, repeated pairs), the text of the input two and the rest the table. The same machine over shuffled words of the input has 13 / 17 / 15 / 13 measures of 36, S1 itself 15 / 15 / 15 / 14. S1 therefore shows that a machine can be built that hides the order and does not spoil the tables of the manuscript; it is not a machine that would make from the text something that the manuscript has ([third review](../../pozorovani/recenze_2026-10-06.md)).

### Machines S4 to S8: a large folio, an appendage and long discs

> !! **A two-layer vocabulary does not close the hole of S1.** A larger folio and an appendage carrying the end of a word (S5a) add vocabulary (3,064 words against 2,108) and spread of length, but words occurring once are 42 % against 65 to 68 %. All the rare words are held only by a full glossary (S8: 4,750 words, 64 % once), and that brings back words tied to a place in the text, which the manuscript does not have. The sheet preference is for all machines only the topic of the input and stays at a third.

**Where it comes from.** From the two layers of the vocabulary (`docs/FACTS.md` A16): into the pattern front piece + number of `e` + back piece fall 72 % of words and only 1,397 distinct ones; the remaining 28 % carry two thirds of the vocabulary and 81 % of them can be cut into two words in the pattern, typically `l` or `ol` before an ordinary word. S1 has 514 cells and a prefix only for abbreviations. RemoteFox's question: how much of its hole is made by the size of the folio, how much by the appendage and whether longer discs would help.

**Predictions, written down before the measurement** (in the docstring of `scripts/archive/machines_appended.py`). S4: 2,800 words, 40 % once. S5a: 3,200 words, 45 %, spread of length 1.55, a fifth of the words with an appendage. S5b: 4,500 words and 55 % once, the same over a shuffled input; the preference for the back piece will not change, the preference for the first sign will at least double. S6: linkage 0.03, trace 0.25, four cores 22 %, 3,500 words. S7: four cores 45 %, 1,800 words, tie of pieces 0.25. S8: 5,500 words, 62 % once, own words 0.3 per document and a ratio of tied words of 1.45.

**What came out, briefly.** S4, S5a and S8 as predicted. For S5b the sheet preference did not arise from the choice of the appendage at all. S6 turned out worse than expected: linkage 0.330 instead of 0.03 and the vocabulary did not grow. For S7 the tie of pieces came out the opposite way (0.77).

#### Common: large folio and appendages

**Large folio.** The table of S1 with every cell open where the manuscript has the given form at least once: 49 rows (cores), 156 columns (number of `e` with the back piece), 1,016 open cells. The number 1,397 from A16 counts words including the beginning, which the folio does not have and the copying supplies.

**Appendages.** Short pieces that the manuscript glues before a word, read off from words outside the pattern cut into a piece of up to two signs and a word in the pattern, by the first sign of that word: before `k` `l` 355, `ol` 315, `che` 112, `she` 71; before `ch` `l` 276, `ol` 128, `r` 40; before `a` `r` 134, `ol` 85, `or` 74; before `o` `ch` 405, `l` 140, `sh` 121. At most six per sign. Only an appendage with which the word falls out of the pattern may be used, otherwise it would be read as another cell (`ch` + `ol` = `chol`).

**How it is measured.** Like S1 to S3: 50 texts, 20,000 words, medians, the same functions. In addition the locality of words (`docs/FACTS.md` P43: own repeated word per document of 90 words and the ratio of words tied to the paragraph, words without the beginning), the share of words outside the pattern, the sheet preference on the first sign after the beginning and readability back. **Circle check:** the same machine over the same text with the words of the input shuffled. Script `scripts/archive/machines_appended.py`, summary `data/results/2026-10-03_machines_appended/summary_run.txt`, tables and examples `data/results/2026-10-03_machines_appended/tables_run.txt`, lines `data/results/2026-10-03_machines_appended/runs.jsonl`.

| | S1 | S4 | S5a | S5b | S6 | S7 | S8 | manuscript |
|---|---|---|---|---|---|---|---|---|
| facts of 21 | 13 | 12 | 12 | 10 | 10 | 14 | 12 | |
| word linkage | 0.000 | 0.000 | 0.000 | 0.000 | 0.330 (0 of 50 up to 0.025) | 0.000 | 0.000 | 0.005 |
| ending → core | −0.031 | −0.028 | −0.030 | −0.032 | 0.652 | −0.029 | −0.024 | 0.030 to 0.082 |
| four cores | 41 % | 41 % | 40 % | 31 % | 36 % | 33 % | 41 % | 45 and 53 % |
| distinct words per 20,000 | 2,108 | 2,790 | 3,064 | 4,550 | 2,096 | 1,988 | 4,750 | 3,290 (merged), 4,261 (as in the transcription) |
| of them once | 34 % | 38 % | 42 % | 50 % | 30 % | 41 % | 64 % | 65 to 68 % |
| attested in B | 47 % | 46 % | 43 % | 41 % | 40 % | 34 % | 45 % | |
| spread of word length | 1.43 | 1.41 | 1.60 | 1.60 | 1.21 | 1.50 | 1.51 | 1.56 |
| words outside the pattern | 12 % | 8 % | 22 % | 31 % | 1 % | 26 % | 15 % | 27.5 % |
| tie of front and back piece | 0.44 | 0.48 | 0.45 | 0.29 | 0.60 | 0.77 | 0.34 | 0.35 (A), 0.32 (B) |
| words in crossed-out cells | 10 % | 8 % | 5 % | 8 % | 20 % | 17 % | 6 % | 2 to 4 % |
| seam | 0.105 | 0.101 | 0.099 | 0.105 | 0.117 | 0.078 | 0.098 | 0.136 / 0.26 / 0.24 |
| sheet → back piece | 0.042 | 0.054 | 0.056 | 0.053 | 0.007 | 0.050 | 0.047 | 0.110 / 0.154 / 0.147 |
| sheet → first sign after the beginning | 0.026 | 0.027 | 0.026 | 0.025 | 0.001 | 0.029 | 0.057 | 0.100 / 0.076 / 0.082 |
| own repeated word per document | 0.02 | 0.04 | 0.06 | 0.07 | 0.00 | 0.05 | 0.28 | 0.07 / 0.05 / 0.01 |
| ratio of words tied to the paragraph | 1.27 | 1.33 | 1.36 | 1.31 | 1.04 | 1.26 | 1.38 | 1.13 / 1.15 / 1.08 |
| input determined unambiguously | 69 % | 80 % | 81 % | 80 % | 2 % | 19 % | 100 % | |
| length of spelling | 0.89 | 0.88 | 0.94 | 0.96 | 0.88 | 0.97 | 0.91 | |

Line edges and labels came out for all as for S1 (the copying does them). The input texts themselves: 3,442 distinct words, 57 % once, own words 0.33, ratio of tied 1.45.

**What is put in and what is a test.** The cells, appendages, seam and line rules are read off from the manuscript, so the shape and length of the word, seam, edges, labels, closed cells, "attested in B" and the share outside the pattern come out largely for free. The test is words once, vocabulary, sheet preference, locality, linkage, trace and four cores. Check with a shuffled input: the vocabulary and words once come out the same for every machine (they are made by the frequencies of the words of the input and the table, not by the order); the sheet preference drops for all to 0.000 and locality to a ratio of 1.00, so both are the topic of the input and the machine adds nothing to it; the linkage of S6 stays 0.267, the chain makes it.

#### S4. Large folio

**Where it comes from.** From the question how much of the hole of S1 is made by the size of the folio. **Aid.** The folio of S1 with 1,016 open cells; on the upper half the words of the list, the rest for abbreviations. Slips and grilles as S1. **Input, state, step.** As S1.

**Example** (tables of the Latin herbal):

```
aqua    in the list: row k, column ar -> kar; in the copy qokar
sentence after the grille:  in aqua recipe et vitae die bis radicem folia in salviae albo et vino coque
cells:                      l kar tchaly aiin cthan kshey pcheeody keain kair l chiin cthes aiin cheey ail
copy:                       pl qokar tchaly daiin cthan qokshey qopcheeody okeain okaim / l chiin cthes aiin cheey dail
```

**What it produces.** The same as S1 with a larger list (77 % of words from the list instead of 68 %). **What was measured.** 2,790 distinct words (1,571 to 3,611), 38 % once, input unambiguous for 80 % of words. The rest as S1.

**Verdict: does not make sense as a repair of S1.** A double folio adds a third of the vocabulary and four points of words once; the hole is elsewhere.

#### S5. Large folio and appendage

**Where it comes from.** From the second layer of the vocabulary: a quarter of the words have a short piece before an ordinary word. Two forms of what the piece carries.

**Aid.** The folio of S4 and a slip of appendages by the first sign of the cell. **Input.** Words. **State.** The grille of the sheet; for S5b in addition the sheet fashion in the head of the scribe.

**Step S5a.** A word outside the list gets, instead of a prefix, an appendage by the last letter: the most frequent last letters none, the next the first, the second… an appendage that is allowed before the cell. The appendage also says that the word is not from the list.

**Step S5b.** S4, and before 26 % of the words without a prefix the scribe glues on an appendage at will, 2.5 times more often one of the two that he favours on the sheet. It carries nothing, the reader takes it off.

**Example.**

```
aqua    S5a and S5b: kar (in the list, without an appendage)
S5a     recipe -> ol + tchaly = oltchaly, vitae -> she + cthan = shecthan, salviae -> r + chiin = rchiin
        copy: tl kar doltchaly daiin shecthan okshey qopcheeody ykeain kaim / ol rchiin cthes aiin cheey dail
S5b     et once aiin, the second time olaiin; salviae lchiin
        copy: pl qokar tchaly dolaiin cthan ykshey qopcheeody ykeain okair ol / olchiin cthes aiin cheey dail
```

**What was measured.** S5a: appendage on 21 % of words, 3,064 distinct words (1,604 to 4,166), 42 % once, spread of length 1.60, outside the pattern 22 %, closed cells 5 %, input unambiguous for 81 %. Sheet preference 0.056, ratio of tied words 1.36. S5b: 4,550 words and 50 % once, over a shuffled input 4,532 and 50 %; preference for the first sign 0.025 (S4 0.027), from the scribe's fashion alone 0.007 (manuscript 0.076 to 0.100); four cores 31 %, a word is decomposed in one way in only 72 %.

**Verdict: S5a makes sense as an improvement of S1, does not close the hole; S5b does not make sense.** S5a is closer to the manuscript than S1 in the vocabulary, word length and share outside the pattern and loses nothing; words once are 42 % and the sheet preference a third. Free filler inflates the vocabulary by a die roll, spoils the cores and does not produce the sheet preference at this strength.

#### S6. Long discs with stops and a chain

**Where it comes from.** From A16: there are more than seventeen pieces, and from the chain with a stop (M7 B, O2, S3). **Aid.** Two discs on a pivot, no list: the front one with 49 cores on 154 places, the back one with 156 counts of `e` and back pieces on 347 places (a frequent piece several times), closed combinations as stops. A disc with 347 places is, with legible script, over half a metre across. **Input.** Words. **State.** The turn of both discs according to the word written.

**Step.**
1. The beginning of the first syllable sets the front disc, its remainder the back one; on a closed combination go to the next open one.
2. Read on by the turn.
3. Turn the front disc by the place of the written back piece, the back one by the place of the written core; at the start of a line rest.
4. Copying as S1, without the grille.

**Example.**

```
aqua    first word of a line, rest: core nothing, column aiin -> aiin; then the discs by 0 and 0
sentence  aiin kchol keel al kail chy y ky ey aly chy tal shcthdy shtaiin aiin
copy      taiin qokchol okeel dal okail chy dy / dy ar pshod chl kal shcthal cheor okoin
```

**What was measured.** Word linkage 0.330 (lowest 0.158, no text up to 0.025) and 0.267 even over a shuffled input; ending → core 0.652; 2,096 words, 30 % once; spread of length 1.21; closed cells 20 %; sheet preference 0.007; back 2 % of words can be determined, because several settings land on the same place and words with the same first syllable merge.

**Verdict: does not make sense.** Longer discs do not repair the vocabulary, the chain over them leaves a trace eight times stronger than the manuscript and the text cannot be read.

#### S7. Long discs, appendage, grille per sheet

**Where it comes from.** S6 without the chain. Two discs with stops without turning are the same as a folio, so it differs from S5a only in not having a list of words. **Aid.** The discs of S6 at rest, a slip of appendages, the grilles of S1. **State.** The grille of the sheet.

**Step.** The first syllable sets the discs as in S6; the last letter gives the appendage as in S5a (a quarter of the words); grille and copying as S1.

**Example.**

```
aqua    core nothing, column aiin -> aiin; in the copy saiin
sentence  y chckhedy aiin oley kchol cthar chckhaiin chcthody tail raly cheo oley y kar lkchol
copy      ty chckhedy saiin doley qokchol cthar chckhaiin chcthody tail oraly / cheo soley dy qokar olkchol
```

**What was measured.** 1,988 words (818 to 4,028), 41 % once, four cores 33 %, tie of pieces 0.77, attested in B 34 %, closed cells 17 %, seam 0.078, back 19 %.

**Verdict: does not make sense.** Without a list, words with the same first syllable merge and the frequent words of the input tie both discs twice as strongly as in the manuscript.

#### S8. Large folio as a full glossary

**Where it comes from.** From the upper limit: how much of the input a cell with an appendage can hold when every word has its own form. **Aid.** The folio of S4 and a glossary of all the words of the text arranged by frequency (for 20,000 words about 3,400 entries): the first batch on bare cells, the next on the same cells with the first, second… appendage. Grilles and slips as S1. A glossary of thousands of entries from the 15th century is not attested.

**Step.** Find the word in the glossary, write the cell and the appendage of its batch; grille and copying as S1.

**Example.**

```
aqua    16th most frequent word: row k, column ar -> kar; in the copy qokar
        recipe (not among the first 1,016) -> al + kair = alkair
copy    paiin dalkair qokar ol setchol okair okeain opcheeody okshey cthes / qetchdy ol aiin dail cheey
```

**What was measured.** 4,750 words (1,840 to 10,081), 64 % once, appendage on 14 % of words, input unambiguous for 100 % (for texts with a vocabulary above the capacity of the folio less). Own repeated word 0.28 per document (manuscript 0.01 to 0.07, bare input 0.33), ratio of tied words 1.38 (manuscript 1.08 to 1.15).

**Verdict: does not make sense as an aid, holds as a limit.** Words occurring once can be made only by giving a rare word of the input its own form; but then it stays visible what the text is about, and the manuscript does not show that.

#### What follows from S4 to S8

- **The hole of S1 is in the abbreviation, not in the size of the folio.** A double folio adds four points of words once, an appendage another four; a full glossary thirty.
- **Words once and locality work against each other.** A machine that merges the rare words of the input (S1, S4, S5a) has few words once; a machine that holds them (S8) has the own words of a document like the text. The manuscript has both at once: 65 to 68 % of words once and almost no own repeated words.
- **The sheet preference is not in the machine.** For all machines it is entirely from the input (over a shuffled input 0.000) and stands at a third of the manuscript; the choice of the appendage by fashion gave, at the strength tried, 0.007 bits.
- **A chain over long discs is worse than over short ones.**
- The batch has not passed an independent review.

## Machines against the manuscript with the merged words split

> !! **Against the manuscript with the merged words split nothing fits either, only differently.** The cast manuscript has a smaller vocabulary (1,894 words per 20,000), four cores make up 69 % of the words and the word linkage in B is 0.033. The folio with a list of words (S1, S4, S5a, S8) therefore drops out of the band of four cores (45 to 48 %) and loses first place; into all four bands fits a grille over syllables (G1, G4), apart from the table Naibbe and the scribe's manual. Words written once (63 % for the careful cut) are not had by any machine.

A short piece (`l`, `ol`, `r`…) is written in the manuscript together with the next word (`docs/FACTS.md` A17) and all the machines were measured against this merged form. `docs/pozorovani/odlity_korpus.md` has the manuscript with the merged words split, its properties side by side and the remeasured machines; here is only the new summary table. A machine is cut before the measurement by the same function as the manuscript. The bands of the four measures are from the cast manuscript: word linkage −0.013 to 0.053, four cores 50 to 74 %, at least 1,151 distinct words, length up to 2.0. In brackets is the same measure on the text as the machine wrote it, against the manuscript as it is written and on the same texts (those are a selection from the texts of the old table, therefore the numbers differ slightly from it). Script `scripts/archive/analysis/unglued_machines.py`, outputs `data/unglued/machines_summary_run.txt` and `data/unglued/machines_table_run.txt`, lines `data/unglued/machines_runs.jsonl`.

### Summary table against the cast manuscript

The table measures against the manuscript cast carefully (`data/unglued/careful.txt`), with four bands chosen by hand. It is an earlier comparison from the night of 4 Oct 2026 and stays as a record. Today's measurement path is in [How we measure](../../distributed/system.md): machines against the tables of four corpora with ranges from halves; the result is in the [results of the machines](../../distributed/korpusy/vysledky_stroju.md): a typical machine has 10 to 11 of 36 measures in range, another part of the manuscript 21 to 28, a sample of the same text 36. The corpus "carefully split" has there in addition the noise taken off and the extra sign at the beginning of a line and paragraph, so its numbers differ slightly from the ones here (distinct words per 20,000 in B 1,708 instead of 1,894).

| new rank | old | machine | texts | words cut | in band (before) | word linkage (before) | four cores (before) | distinct words per 20,000 (before) | of them once (before) | facts of 21 (before) | what it fails on now (before) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | **manuscript cast carefully, B (A)** | | 17.9 % | 4 | 0.033 (A 0.007) | 69 % (A 55 %) | 1,894 (A 1,764) | 63 % | 21 (A 14) | |
| 1 | 12 | G1 square, word in a window | 13 | 29 % | 4 (3) | 0.049 (0.028) | 56 % (27 %) | 1,389 (2,451) | 32 % (33 %) | 10 (7) | words once, locality of words (period) |
| 2 | 36 | G4 grille by sheet | 13 | 30 % | 4 (2) | 0.052 (0.031) | 57 % (27 %) | 1,348 (2,425) | 31 % (32 %) | 10 (6) | words once, locality of words (linkage) |
| 3 | 17 | pairs, both rings turn | 10 | 21 % | 3 (2) | 0.036 (0.014) | 61 % (34 %) | 420 (487) | 0 % (0 %) | 14 (12.5) | vocabulary (trace) |
| 4 | 51 | only the first syllable | 10 | 27 % | 3 (1) | 0.250 (0.284) | 58 % (31 %) | 1,884 (3,205) | 37 % (37 %) | 12.5 (10) | linkage (linkage) |
| 5 | 1 | S1 folio with a list, grille per sheet, copying | 25 | 10 % | 3 (4) | 0.011 (0.000) | 48 % (44 %) | 1,565 (2,093) | 33 % (34 %) | 12 (13) | cores (words once, sheet) |
| 6 | 3 | S4 large folio (1,016 cells), grille per sheet | 25 | 6 % | 3 (4) | 0.006 (0.000) | 46 % (43 %) | 2,238 (2,781) | 37 % (38 %) | 12 (13) | cores (words once, sheet) |
| 7 | 4 | S8 folio as a full glossary, appendage = batch | 25 | 8 % | 3 (4) | 0.001 (0.000) | 48 % (43 %) | 2,850 (4,410) | 50 % (63 %) | 12 (12) | cores (locality of words) |
| 8 | 50 | running key on half of the words | 10 | 33 % | 3 (1) | 0.055 (0.032) | 50 % (18 %) | 2,662 (4,699) | 44 % (42 %) | 11.5 (9.5) | linkage (cores) |
| 9 | 7 | G2 square of halves | 13 | 0 % | 3 (3) | 0.001 (0.001) | 53 % (53 %) | 783 (783) | 11 % (11 %) | 11 (11) | vocabulary (vocabulary) |
| 10 | 20 | running key on three quarters of the words | 10 | 35 % | 3 (2) | 0.021 (0.000) | 44 % (10 %) | 3,156 (5,502) | 42 % (40 %) | 11 (12) | cores (cores) |
| 11 | 46 | M6 A syllables, disc per sheet | 10 | 29 % | 3 (1) | 0.400 (0.611) | 56 % (27 %) | 2,080 (3,554) | 41 % (40 %) | 11 (9.5) | linkage (linkage) |
| 12 | 53 | line in a jumble | 10 | 29 % | 3 (1) | 0.154 (0.163) | 56 % (27 %) | 2,107 (3,580) | 41 % (41 %) | 11 (9) | linkage (linkage) |
| 13 | 15 | S7 long discs, appendage, grille | 10 | 12 % | 3 (2) | 0.041 (0.001) | 43 % (32 %) | 1,490 (1,922) | 40 % (41 %) | 11 (13.5) | cores (vocabulary, tie of pieces) |
| 14 | 52 | running key on a quarter of the words | 10 | 31 % | 3 (1) | 0.149 (0.188) | 53 % (23 %) | 2,419 (4,243) | 43 % (43 %) | 10.5 (9) | linkage (linkage) |
| 15 | 6 | S5b large folio, appendage by the fashion of the sheet | 10 | 22 % | 3 (3) | 0.008 (0.000) | 49 % (31 %) | 2,614 (4,528) | 49 % (51 %) | 10.5 (10.5) | cores (cores, sheet) |
| 16 | 2 | S5a large folio, appendage carries the end of the word, grille | 25 | 5 % | 3 (4) | 0.011 (0.000) | 45 % (43 %) | 2,631 (2,963) | 42 % (42 %) | 10 (12) | cores (words once, sheet) |
| 17 | 13 | G3 strip across two lines | 13 | 30 % | 3 (3) | 0.060 (0.045) | 56 % (27 %) | 1,417 (2,509) | 31 % (32 %) | 10 (6) | linkage (period) |
| 18 | 8 | O10 chain and edge habits | 9 | 0 % | 3 (3) | 0.011 (0.010) | 45 % (45 %) | 1,313 (1,359) | 22 % (23 %) | 9 (11) | cores (vocabulary) |
| 19 | 21 | M6 B syllables, turn after every word | 10 | 30 % | 3 (2) | 0.020 (0.002) | 45 % (15 %) | 2,430 (4,067) | 42 % (41 %) | 9 (11) | cores (cores) |
| 20 | 10 | M7 B two discs, turn after every word | 25 | 0 % | 3 (3) | 0.004 (0.004) | 52 % (52 %) | 853 (853) | 2 % (2 %) | 8 (9) | vocabulary (vocabulary) |
| 21 | 5 | W8 nomenclator, abbreviation, grille, seam | 13 | 2 % | 3 (4) | 0.017 (0.004) | 44 % (43 %) | 3,871 (4,133) | 71 % (71 %) | 7 (8) | cores (word length) |
| 22 | 37 | triples of letters | 10 | 15 % | 3 (2) | 0.120 (0.124) | 62 % (47 %) | 1,376 (1,736) | 9 % (8 %) | 6 (7) | linkage (linkage) |
| 23 | 11 | W2 turn after the word | 4 | 11 % | 3 (3) | 0.004 (0.000) | 35 % (23 %) | 8,078 (11,520) | 89 % (90 %) | 4.5 (7) | cores (vocabulary) |
| 24 | 62 | M7b a prism, syllable as a number | 10 | 0 % | 3 (1) | 0.955 (0.955) | 57 % (57 %) | 1,248 (1,248) | 32 % (32 %) | 4.5 (3.5) | linkage (ties) |
| 25 | 18 | M1 disc with three rings | 10 | 15 % | 2 (2) | 0.149 (0.165) | 70 % (52 %) | 414 (484) | 2 % (1 %) | 15 (13) | linkage, vocabulary (linkage) |
| 26 | 19 | consonants | 10 | 14 % | 2 (2) | 0.085 (0.070) | 70 % (54 %) | 402 (472) | 2 % (2 %) | 15 (13) | linkage, vocabulary (linkage) |
| 27 | 45 | filler | 10 | 19 % | 2 (1) | 0.060 (0.079) | 65 % (47 %) | 1,776 (2,878) | 44 % (44 %) | 12 (11) | linkage, length (linkage) |
| 28 | 44 | M6 C syllables, running key | 10 | 35 % | 2 (1) | 0.022 (0.000) | 44 % (10 %) | 3,084 (5,491) | 42 % (41 %) | 11 (11) | cores, length (cores) |
| 29 | 49 | syllables, step per line | 10 | 33 % | 2 (1) | 0.099 (0.091) | 49 % (16 %) | 2,273 (3,891) | 44 % (41 %) | 10.5 (10) | linkage, cores (linkage) |
| 30 | 48 | P7 grille on the table | 10 | 0 % | 2 (1) | 0.115 (0.115) | 56 % (56 %) | 829 (829) | 5 % (5 %) | 10.5 (10) | linkage, vocabulary (sheet) |
| 31 | 23 | S3 folio on a chain with a stop | 10 | 10 % | 2 (2) | 0.075 (0.055) | 26 % (19 %) | 1,716 (2,706) | 31 % (40 %) | 10 (11) | linkage, cores (trace, cores) |
| 32 | 33 | O6 filler on the edges | 9 | 0 % | 2 (2) | 0.184 (0.184) | 57 % (57 %) | 749 (749) | 9 % (9 %) | 10 (9) | linkage, vocabulary (diversity) |
| 33 | 26 | O9 check word | 9 | 0 % | 2 (2) | 0.224 (0.224) | 52 % (52 %) | 755 (755) | 8 % (8 %) | 10 (10) | linkage, vocabulary (end of line) |
| 34 | 47 | P2 rest position | 10 | 0 % | 2 (1) | 0.560 (0.560) | 36 % (36 %) | 1,342 (1,342) | 26 % (26 %) | 9.5 (9.5) | linkage, cores (linkage) |
| 35 | 58 | P10 two sets of discs | 10 | 0 % | 2 (1) | 0.833 (0.833) | 63 % (63 %) | 652 (652) | 13 % (13 %) | 9.5 (8) | linkage, vocabulary (linkage) |
| 36 | 9 | O2 chain with a stop | 9 | 0 % | 2 (3) | 0.007 (0.007) | 46 % (46 %) | 987 (987) | 7 % (7 %) | 9 (10) | cores, vocabulary (vocabulary) |
| 37 | 22 | S2 folio with doubles of words | 10 | 12 % | 2 (2) | 0.247 (0.191) | 46 % (40 %) | 1,399 (1,996) | 35 % (35 %) | 9 (11) | linkage, cores (linkage) |
| 38 | 25 | O5 column as a second message | 9 | 3 % | 2 (2) | 0.255 (0.265) | 46 % (44 %) | 1,186 (1,520) | 27 % (36 %) | 9 (10) | linkage, cores (direction) |
| 39 | 57 | P6 stops | 10 | 0 % | 2 (1) | 0.638 (0.638) | 67 % (67 %) | 388 (388) | 6 % (6 %) | 9 (8) | linkage, vocabulary (linkage) |
| 40 | 35 | P9 list of the sheet | 10 | 0 % | 2 (2) | 0.547 (0.547) | 51 % (51 %) | 781 (781) | 5 % (5 %) | 9 (8) | linkage, vocabulary (sheet) |
| 41 | 16 | S6 long discs on a chain | 10 | 0 % | 2 (2) | 0.312 (0.312) | 36 % (36 %) | 2,126 (2,136) | 30 % (30 %) | 8 (10) | linkage, cores (linkage, trace) |
| 42 | 24 | O1 line mark | 9 | 2 % | 2 (2) | 0.199 (0.196) | 46 % (45 %) | 1,191 (1,459) | 25 % (31 %) | 8 (10) | linkage, cores (mark) |
| 43 | 34 | O8 line counter | 9 | 3 % | 2 (2) | 0.213 (0.209) | 47 % (46 %) | 1,272 (1,624) | 27 % (36 %) | 7 (9) | linkage, cores (circle) |
| 44 | 41 | W4 abbreviation | 4 | 22 % | 2 (2) | 0.206 (0.176) | 40 % (24 %) | 3,737 (7,060) | 64 % (66 %) | 6.5 (5) | linkage, cores (linkage) |
| 45 | 61 | W6 syllables by disc | 4 | 12 % | 2 (1) | 0.257 (0.212) | 34 % (24 %) | 5,804 (7,882) | 71 % (71 %) | 6.5 (5.5) | linkage, cores (linkage) |
| 46 | 40 | W7 nomenclator and abbreviation | 4 | 2 % | 2 (2) | 0.084 (0.069) | 39 % (39 %) | 5,366 (5,771) | 74 % (74 %) | 6 (5.5) | linkage, cores (linkage) |
| 47 | 60 | P5 front disc does not return | 10 | 0 % | 2 (1) | 0.362 (0.362) | 61 % (61 %) | 854 (854) | 1 % (1 %) | 6 (6) | linkage, vocabulary (inertia) |
| 48 | 42 | W1 syllables one after another | 4 | 13 % | 2 (2) | 0.223 (0.168) | 34 % (23 %) | 5,596 (8,012) | 71 % (72 %) | 5.5 (4.5) | linkage, cores (linkage) |
| 49 | 14 | W3 grille of words | 4 | 13 % | 2 (3) | 0.084 (0.008) | 35 % (23 %) | 5,514 (7,956) | 71 % (72 %) | 5 (5.5) | linkage, cores (word length) |
| 50 | 39 | W5 list and spelling out | 4 | 1 % | 2 (2) | 0.062 (0.058) | 39 % (39 %) | 6,067 (6,225) | 79 % (79 %) | 5 (5.5) | linkage, cores (word length) |
| 51 | 43 | M7b b prism, syllable by pieces | 10 | 0 % | 2 (2) | 0.887 (0.887) | 37 % (37 %) | 1,172 (1,172) | 31 % (31 %) | 5 (3.5) | linkage, cores (ties) |
| 52 | 32 | O3 strip by lines | 9 | 0 % | 1 (2) | 0.214 (0.214) | 46 % (46 %) | 787 (787) | 8 % (8 %) | 10 (9) | linkage, cores, vocabulary (line) |
| 53 | 64 | syllables, key from the input | 10 | 33 % | 1 (0) | 0.189 (0.216) | 43 % (11 %) | 3,026 (5,253) | 43 % (39 %) | 9.5 (9) | linkage, cores, length (linkage) |
| 54 | 27 | M7 A two discs per sheet (= P4) | 10 | 0 % | 1 (2) | 0.249 (0.249) | 50 % (50 %) | 818 (818) | 6 % (6 %) | 9 (9) | linkage, cores, vocabulary (linkage) |
| 55 | 30 | P3 replaced disc | 10 | 0 % | 1 (2) | 0.101 (0.101) | 49 % (49 %) | 822 (822) | 6 % (6 %) | 9 (9) | linkage, cores, vocabulary (sheet) |
| 56 | 31 | P8 `e` as a carry | 10 | 0 % | 1 (2) | 0.297 (0.297) | 42 % (42 %) | 834 (834) | 4 % (4 %) | 9 (10) | linkage, cores, vocabulary (`e`) |
| 57 | 29 | P1 label sets the disc | 10 | 0 % | 1 (2) | 0.188 (0.188) | 48 % (48 %) | 821 (821) | 5 % (5 %) | 8.5 (8.5) | linkage, cores, vocabulary (labels) |
| 58 | 54 | bare table 17 × 17 | 10 | 15 % | 1 (1) | 0.937 (1.024) | 65 % (48 %) | 410 (522) | 9 % (11 %) | 8.5 (8) | linkage, vocabulary, length (linkage) |
| 59 | 56 | O7 check sign | 9 | 15 % | 1 (1) | 0.293 (0.360) | 44 % (30 %) | 1,062 (1,458) | 17 % (17 %) | 8 (8) | linkage, cores, vocabulary (seam) |
| 60 | 66 | M8 wheel with four stops | 10 | 21 % | 1 (0) | 0.407 (0.466) | 53 % (32 %) | 837 (1,126) | 12 % (11 %) | 8 (6) | linkage, vocabulary, length (linkage) |
| 61 | 59 | M11 folio with headwords | 10 | 17 % | 1 (1) | 0.938 (1.016) | 61 % (42 %) | 426 (530) | 11 % (12 %) | 8 (7) | linkage, vocabulary, length (linkage) |
| 62 | 55 | bare table without an `e` counter | 10 | 16 % | 1 (1) | 0.591 (0.622) | 84 % (66 %) | 188 (252) | 3 % (4 %) | 8 (7.5) | linkage, cores, vocabulary (linkage) |
| 63 | 38 | O4 paragraph key | 9 | 0 % | 1 (2) | 0.094 (0.094) | 49 % (49 %) | 1,117 (1,151) | 23 % (24 %) | 7 (7) | linkage, cores, vocabulary (paragraph) |
| 64 | 65 | M9 sliding strip | 10 | 22 % | 1 (0) | 0.445 (0.515) | 54 % (36 %) | 1,129 (1,682) | 30 % (33 %) | 6.5 (7) | linkage, vocabulary, length (linkage) |
| 65 | 63 | indicator | 10 | 4 % | 0 (0) | 0.057 (0.046) | 81 % (76 %) | 408 (480) | 6 % (5 %) | 16 (14) | linkage, cores, vocabulary, length (length) |
| 66 | 67 | M10 wheel with a pointer | 10 | 25 % | 0 (0) | 0.597 (0.694) | 50 % (28 %) | 590 (788) | 5 % (4 %) | 7 (6) | linkage, cores, vocabulary, length (linkage) |

The table has 66 machines; P4 is the same as M7 A and seven machines from the end of the old table (M2, M3, M4, M5, F1, F2, F3) were not measured on these measures. Outside the old table:

| outside the old table | texts | words cut | in band | word linkage | four cores | distinct words per 20,000 | of them once | facts of 21 | ending → core | seam | own words | what it fails on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| scribe's manual (`gen_e`), three runs | 3 | 19 % | 4 | 0.025 | 71 % | 1,391 | 52 % | 20 | 0.121 | 0.337 | 0.18 | words once, locality of words |
| Naibbe, the author's tables | 11 | 20 % | 4 | 0.051 | 61 % | 2,007 | 43 % | 12 | 0.093 | 0.121 | 0.00 | words once, sheet |
| check: shuffled letters (family of ciphers) | 25 | 15 % | 3 | 0.019 | 70 % | 416 | 1 % | 16 | 0.057 | 0.414 | 0.00 | vocabulary |
| Naibbe, table copied from neighbours (p = 0.9) | 10 | 20 % | 3 | 0.093 | 60 % | 2,080 | 42 % | 14 | 0.102 | 0.126 | 0.02 | linkage |
| check: S1 over shuffled words of the input | 25 | 10 % | 3 | 0.008 | 48 % | 1,573 | 34 % | 12 | 0.051 | 0.150 | 0.00 | cores |
| check: S8 over shuffled words of the input | 25 | 8 % | 3 | 0.000 | 48 % | 2,865 | 50 % | 11 | −0.005 | 0.128 | 0.00 | cores |
| check: S5a over shuffled words of the input | 25 | 4 % | 3 | 0.009 | 45 % | 2,619 | 42 % | 10 | 0.042 | 0.139 | 0.00 | cores |

When the bands tie, the number of facts of the sieve with the ranges shifted for the cast manuscript decides. Shuffled letters satisfy 16 facts, so more than all the machines over a text except the indicator; the order inside a group with the same number of bands therefore says almost nothing. The linkage band excludes no machine that had zero before, and S1 is under the band of four cores by two points.

## Summary table of all machines against the manuscript as it is written

The table measures against the manuscript as it is written (merged words not split, free variants merged), with four bands chosen by hand. It is an earlier comparison and stays as a record; today's measurement path with ranges from halves is in [How we measure](../../distributed/system.md) and its result in the [results of the machines](../../distributed/korpusy/vysledky_stroju.md): a typical machine has 10 to 11 of 36 measures in range, another part of the manuscript 21 to 28, a sample of the same text 36.

Sorted by closeness to the manuscript: the column "in band" counts how many of the four measures the machine satisfies (word linkage up to 0.025, four cores 40 to 58 %, at least 2,000 distinct words per 20,000, length up to 2.0), when tied the number of facts decides. Machines that were not measured on these measures are at the end. The facts are medians from different sets of texts (family of ciphers and M 50 to 63 texts, O 9 texts, W 4 texts, G 12 texts), so between groups they are comparable only roughly. The check with shuffled letters is not a machine and is missing from the table. Aid: disc (rings on a pivot), strip, table (folio), grille, prism.

| machine | based on | aid | in band | word linkage | four cores | distinct words per 20,000 | length | facts of 21 | verdict | what it fails on |
|---|---|---|---|---|---|---|---|---|---|---|
| **manuscript** | | | 4 | 0.005 | 45 / 53 % | 3,290 | | 21 | | |
| S1 folio with a list, grille per sheet, copying | synthesis | table, grille | 4 | 0.000 | 41 % | 2,108 | 0.89 | 13 | closest whole, undecided | words once, sheet |
| S5a large folio, appendage carries the end of the word, grille | two layers of the vocabulary | table, grille | 4 | 0.000 | 40 % | 3,064 | 0.94 | 12 | improvement of S1, undecided | words once, sheet |
| S4 large folio (1,016 cells), grille per sheet | size of the folio | table, grille | 4 | 0.000 | 41 % | 2,790 | 0.88 | 12 | does not make sense as a repair | words once, sheet |
| S8 folio as a full glossary, appendage = batch | upper limit of the vocabulary | table, grille | 4 | 0.000 | 41 % | 4,750 | 0.91 | 12 | does not make sense (as a limit yes) | locality of words |
| W8 nomenclator, abbreviation, grille, seam | word = word of the text | table, disc, grille | 4 | 0.001 | 40 % | 5,743 | 1.17 | 7.5 | does not make sense | word length |
| S5b large folio, appendage by the fashion of the sheet | sheet preference without turning | table, grille | 3 | 0.000 | 31 % | 4,550 | 0.96 | 10 | does not make sense | cores, sheet |
| G2 square of halves | word construction | grille, disc | 3 | 0.000 | 52 % | 808 | 1.4 | 11.5 | does not make sense | vocabulary |
| O10 chain and edge habits | seam, line edges | disc | 3 | 0.010 | 45 % | 1,359 | 1.40 | 11 | undecided | vocabulary |
| O2 chain with a stop | seam | disc | 3 | 0.007 | 46 % | 987 | 1.37 | 10 | makes sense as a skeleton | vocabulary |
| M7 B two discs, turn after every word | word construction | disc | 3 | 0.003 | 51 % | 855 | 1.39 | 9 | does not make sense | vocabulary |
| W2 turn after the word | zero linkage | disc | 3 | 0.000 | 23 % | 11,520 | 1.46 | 7 | does not make sense | vocabulary |
| G1 square, word in a window | linkage with unequal frequencies | grille | 3 | 0.042 / 0.016 | 24 % | 2,731 | 1.7 | 7 | undecided as an idea | period |
| G3 strip across two lines | line as a unit | grille | 3 | 0.019 | 24 % | 2,694 | 1.7 | 7 | does not make sense | period |
| W3 grille of words | zero linkage | disc, grille | 3 | 0.008 | 23 % | 7,956 | 1.46 | 5.5 | does not make sense | word length |
| S7 long discs, appendage, grille | longer discs | disc, grille | 2 | 0.000 | 33 % | 1,988 | 0.97 | 14 | does not make sense | vocabulary, tie of pieces |
| S6 long discs on a chain | longer discs, chain | disc | 2 | 0.330 | 36 % | 2,096 | 0.88 | 10 | does not make sense | linkage, trace |
| pairs, both rings turn | zero linkage | disc | 2 | 0.011 | 34 % | | 1.89 | 13 | does not make sense | trace |
| M1 disc with three rings | preference across sheets | disc | 2 | 0.151 | 50 % | at most 324 | 1.81 | 13 | does not make sense | linkage |
| consonants | economy | disc | 2 | 0.065 | 54 % | | 1.81 | 12 | does not make sense | linkage |
| running key on three quarters of the words | zero linkage | disc, table | 2 | 0.000 | 9 % | | 2.0 | 12 | does not make sense | cores |
| M6 B syllables, turn after every word | zero linkage | disc, table | 2 | 0.001 | 15 % | | 1.92 | 11 | does not make sense | cores |
| S2 folio with doubles of words | hidden state without flattening the cores | table | 2 | 0.177 | 39 % | 2,022 | 0.91 | 11 | does not make sense | linkage |
| S3 folio on a chain with a stop | chain over words | table, disc | 2 | 0.060 | 18 % | 2,722 | 0.94 | 11 | does not make sense | trace, cores |
| O1 line mark | letter at the start of a line | disc | 2 | 0.196 | 45 % | | 1.40 | 10 | does not make sense | mark |
| O5 column as a second message | vertical tie of beginnings | disc, table | 2 | 0.265 | 44 % | | 1.37 | 10 | does not make sense | direction |
| O9 check word | end of line | disc | 2 | 0.224 | 52 % | | 1.52 | 10 | does not make sense | end of line |
| M7 A two discs per sheet (= P4) | word construction, sheet | disc | 2 | 0.277 | 51 % | 797 | 1.38 | 10 | does not make sense | linkage |
| P4 turned disc (= M7 A) | preference across sheets | disc | 2 | 0.277 | 51 % | 797 | 1.38 | 10 | does not make sense | sheet |
| P1 label sets the disc | first letter of the label | disc | 2 | 0.231 | 51 % | 800 | 1.38 | 9 | does not make sense | labels |
| P3 replaced disc | preference across sheets | disc | 2 | 0.113 | 51 % | 794 | 1.38 | 9 | does not make sense | sheet |
| P8 `e` as a carry | number of `e` | disc | 2 | 0.330 | 43 % | 818 | 1.46 | 9 | does not make sense | `e` |
| O3 strip by lines | beginning of a line | strip | 2 | 0.214 | 46 % | | 1.37 | 9 | does not make sense | line |
| O6 filler on the edges | shape of edge words | disc | 2 | 0.184 | 57 % | | 1.71 | 9 | does not make sense | diversity |
| O8 line counter | direction of stepping | disc | 2 | 0.209 | 46 % | | 1.41 | 9 | does not make sense | circle |
| P9 list of the sheet | preference for words across sheets | table, disc | 2 | 0.577 | 52 % | 756 | 1.44 | 8 | does not make sense | sheet |
| G4 grille by sheet | sheet | grille | 2 | 0.017 | 24 % | | 1.7 | 8 | does not make sense | linkage |
| triples of letters | economy | disc | 2 | 0.112 | 45 % | | 1.38 | 7 | does not make sense | linkage |
| O4 paragraph key | first word of a paragraph | table, strip | 2 | 0.094 | 49 % | | 1.38 | 7 | does not make sense | paragraph |
| W5 list and spelling out | one-piece words | table, disc | 2 | 0.058 | 39 % | 6,225 | 1.39 | 5.5 | does not make sense | word length |
| W7 nomenclator and abbreviation | length and pieces of a word | table, disc | 2 | 0.069 | 39 % | 5,771 | 1.17 | 5.5 | does not make sense | linkage |
| W4 abbreviation | word length | disc | 2 | 0.176 | 24 % | 7,060 | 1.21 | 5 | does not make sense | linkage |
| W1 syllables one after another | vocabulary | disc | 2 | 0.168 | 23 % | 8,012 | 1.46 | 4.5 | does not make sense | linkage |
| M7b b prism, syllable by pieces | ten places of a word | prism | 2 | 0.863 | 40 % | 1,062 | 1.25 | 4 | does not make sense | ties |
| M6 C syllables, running key | zero linkage | disc, table | 1 | 0.000 | 9 % | | 2.02 | 12 | does not make sense | cores |
| filler | unequal cores | disc, table | 1 | 0.082 | 45 % | | 2.4 | 11 | does not make sense | linkage |
| M6 A syllables, disc per sheet | vocabulary | disc, table | 1 | 0.636 | 25 % | | 1.79 | 10 | does not make sense | linkage |
| P2 rest position | labels, seam | disc, table | 1 | 0.563 | 36 % | 1,274 | 1.46 | 10 | does not make sense (as a description yes) | linkage |
| P7 grille on the table | preference across sheets | table, grille | 1 | 0.134 | 59 % | 806 | 1.42 | 10 | does not make sense | sheet |
| syllables, step per line | zero linkage | disc, table | 1 | 0.099 | 16 % | | 1.87 | 10 | does not make sense | linkage |
| running key on half of the words | zero linkage | disc, table | 1 | 0.032 | 17 % | | 1.9 | 10 | does not make sense | cores |
| only the first syllable | economy | disc, table | 1 | 0.279 | 32 % | | 1.7 | 10 | does not make sense | linkage |
| running key on a quarter of the words | zero linkage | disc, table | 1 | 0.198 | 21 % | | 1.9 | 9 | does not make sense | linkage |
| line in a jumble | zero linkage | disc, table | 1 | 0.164 | 25 % | | 1.8 | 9 | does not make sense | linkage |
| bare table 17 × 17 | row of marks | table | 1 | 0.957 | 46 % | 518 | 2.11 | 8 | does not make sense | linkage |
| bare table without an `e` counter | row of marks | table | 1 | 0.626 | 64 % | 258 | 1.78 | 8 | does not make sense | linkage |
| O7 check sign | seam | disc, table | 1 | 0.360 | 30 % | | 1.43 | 8 | does not make sense | seam |
| P6 stops | closed cells | prism | 1 | 0.660 | 68 % | 378 | 1.35 | 8 | does not make sense (as a description yes) | linkage |
| P10 two sets of discs | difference of hands | disc | 1 | 0.820 | 65 % | 615 | 1.44 | 8 | does not make sense | linkage |
| M11 folio with headwords | row of marks, f66r | table | 1 | 0.922 | 41 % | 532 | 2.11 | 7 | does not make sense | linkage |
| P5 front disc does not return | echo | disc | 1 | 0.383 | 64 % | 852 | 1.39 | 6 | does not make sense | inertia |
| W6 syllables by disc | order of signs | disc | 1 | 0.212 | 24 % | | 1.46 | 5.5 | does not make sense | linkage |
| M7b a prism, syllable as a number | ten places of a word | prism | 1 | 0.939 | 61 % | 1,114 | 0.97 | 4 | does not make sense | ties |
| indicator | unequal cores | disc | 0 | 0.042 | 76 % | | 3.3 | 14 | does not make sense | length |
| syllables, key from the input | zero linkage | disc, table | 0 | 0.239 | 10 % | | 2.02 | 9 | does not make sense | linkage |
| M9 sliding strip | column f49v | strip | 0 | 0.436 | 35 % | 1,710 | 2.18 | 7 | does not make sense | linkage |
| M8 wheel with four stops | row f57v | disc | 0 | 0.419 | 32 % | 1,145 | 2.16 | 6 | does not make sense | linkage |
| M10 wheel with a pointer | row f57v | disc | 0 | 0.579 | 28 % | 786 | 2.21 | 6 | does not make sense | linkage |
| M2 abbreviation of a headword | scribal abbreviations | table | | | | | under 1 | 17 | does not make sense | legibility |
| M3 word as a number | numerical notations | table | | | | | under 1 | | does not make sense | labels |
| M5 net with a garland | turning per word | disc | | | | at most 24 | 3.8 | | does not make sense | vocabulary |
| M4 seam as a key | seam | table | | | | | 9.8 | | does not make sense | length |
| F1 disc of seventeen marks | row f57v | disc | | | | | 1.0 | | does not make sense | signs |
| F2 second against the fourth ring | rings of f57v | disc | | | | | 1.0 | | does not make sense | legibility |
| F3 table of items | items of f57v | table | | | | | | | does not make sense | coverage |

The table has 74 machines (P4 is the same as M7 A; the last seven were not measured on these measures). Two make sense as a description of a part of the text (P2 labels and seam, P6 word construction), two as a skeleton or a whole that remains undecided (O2, O10), the grille G1 as an idea and S1 as a machine that hides the order of speech, but has everything else from the tables of the manuscript and does not satisfy the seam (group h; the verdict "closest whole" in the table is from 3 Oct and after the [third review](../../pozorovani/recenze_2026-10-06.md) does not hold); as a cipher that produces the whole manuscript none fits.
