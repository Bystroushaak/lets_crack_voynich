# The cast corpus: the manuscript with the fused words split

> !! **Nothing fits, even after splitting the fused words; and the order of machines was rearranged.** The manuscript cast carefully (17.9% of words cut) has in form B 1,894 different words per 20,000 instead of 3,290, four cores make 69% of words instead of 53% and the word linkage is 0.033 instead of 0.005; words written once (63%), preference of a sheet, line margins and word locality hold. Against it the sheet with a word list (S1, S4, S5a, S8) drops out of the four measures of the summary table on four cores (45 to 48% against the band 50 to 74%) and from first place goes to fifth through sixteenth. Into all four bands now fit the grid over syllables (G1, G4), the Naibbe cipher and the scribe's guide; each of them, however, fails elsewhere: the grid and Naibbe have words written once 31 to 43% against 63%, Naibbe a seam of 0.12 against 0.35 and no sheet preference, the scribe's guide returns to its own words (0.18 of an own word per document against 0.01). The check without text (shuffled letters) meets 16 facts of 21, more than any machine over text except one; the number of facts thus still says nothing. The four bands are a coarse measure: the linkage band excludes almost nothing and the order is decided by four cores, for S1 by two points.

*Observation, 4 Oct 2026. RemoteFox's question: machines and ciphers were measured against a manuscript in which a short piece (`l`, `ol`, `r`…) is written together with the next word ([fused words are the writing of spaces](../archiv/EXPERIMENTY_do_2026-10-29.md#jsou-slita-slova-chyba-pisare-nebo-zpusob-psani-mezer), `docs/FACTS.md` A17). Does anything fit when the fused words are split? Scripts `scripts/archive/unglued.py` (corpus, check, properties) and `scripts/archive/analysis/unglued_machines.py` (machines), outputs in `data/unglued/`.*

**What follows from this document.** From the evening of 4 Oct both cuts are a layer of the [normalised corpus](normalizovany_korpus.md) (`data/corpus/tokens.tsv`, read through `scripts/corpus.py`) and the measurement has one route: [How we measure](../distributed/system.md), [corpora](../distributed/korpusy/korpusy.md), [machines](../distributed/korpusy/stroje.md). The files `data/unglued/*.txt` stay, but the new scripts read from `scripts/corpus.py`. The numbers differ slightly: the corpus "carefully split" has in the new system additionally the transcription noise stripped and the extra sign at the beginning of a line and paragraph, so different words per 20,000 in B are here 1,894 and there 1,708 (A22). The comparison of machines below, with four manually chosen bands, is an earlier comparison and stays as a record; the measurement of machines against tables with ranges from halves has finished and is in the [results of machines](../distributed/korpusy/vysledky_stroju.md): a typical machine has in the range of the manuscript 10 to 11 measures of 36, the best ciphers over real text 16 to 20, the scribe's guide 25 to 30; another part of the manuscript (another hand and section) has on the same scale 21 to 28, a sample of the same text 36 (second run of 5 Oct).

## Table 1: properties of the manuscript, as written and cast

Hands 1 / 2 / 3, or form A / B, depending on how each measure is kept in the project. The same function on all three forms. "Carefully" is the main form, "freely" the upper limit of the cut.

| property | as written | cast carefully | cast freely | what fusion did to it |
|---|---|---|---|---|
| words of paragraph text (hands) | 10,481 / 10,806 / 11,703 | 11,915 / 12,783 / 14,265 | 12,423 / 13,238 / 14,907 | |
| words in the three-part pattern | 77.8 / 74.8 / 69.2% | 90.0 / 92.3 / 90.1% | 96.9 / 97.8 / 97.3% | **a matter of fusion** |
| different words per 20,000 (A / B) | 2,578 / 3,290 | 1,764 / 1,894 | 1,487 / 1,462 | **a matter of fusion** (B 42% less) |
| of them once (A / B) | 67 / 65% | 63 / 63% | 55 / 55% | holds for the careful cut |
| word length in signs (hands) | 3.98 / 4.36 / 4.60 | 3.50 / 3.69 / 3.78 | 3.35 / 3.56 / 3.61 | **a matter of fusion** |
| variance of length | 1.51 / 1.53 / 1.60 | 1.43 / 1.58 / 1.68 | 1.42 / 1.56 / 1.64 | holds |
| four most frequent cores (A / B) | 45 / 53% | 55 / 69% | 58 / 71% | **a matter of fusion** (a piece has an empty core) |
| tie of front and back piece, blocks of 300 words (A / B) | 0.349 / 0.325 | 0.577 / 0.701 | 0.536 / 0.704 | **a matter of fusion** (double) |
| the same over a shuffled page (hands) | 0.559 / 0.744 / 0.584 | 0.705 / 0.897 / 0.766 | 0.558 / 0.824 / 0.674 | rises |
| count of `e` × back piece (hands) | 0.124 / 0.487 / 0.483 | 0.126 / 0.472 / 0.473 | 0.114 / 0.437 / 0.424 | holds |
| front pieces above 1% of words in the pattern | 24 / 17 / 15 | 22 / 15 / 14 | 23 / 15 / 13 | holds |
| the 17 most frequent front / back pieces cover (hand 2) | 86.6 / 95.9% | 89.5 / 96.4% | 87.9 / 96.1% | holds |
| words in cells closed by stops | 3.5 / 1.9 / 3.9% | 2.8 / 1.9 / 3.1% | 10.5 / 7.1 / 9.9% | holds; the free cut produces closed words |
| **word linkage** (A / B) | 0.003 / 0.005 | 0.007 / 0.033 | 0.009 / 0.045 | **in B a matter of fusion** |
| word linkage (hands) | 0.002 / 0.003 / 0.002 | 0.006 / 0.021 / 0.022 | 0.006 / 0.033 / 0.033 | |
| word linkage without the cut-off pieces (A / B) | | 0.004 / 0.006 | | the rise is made only by pieces |
| linkage without all words of the piece type (A / B) | 0.000 / 0.001 | 0.000 / 0.000 | | |
| core linkage (A / B) | 0.000 / 0.003 | 0.002 / 0.011 | 0.001 / 0.012 | rises little |
| ending → next core (A / B) | 0.030 / 0.082 | 0.060 / 0.111 | 0.067 / 0.113 | rises |
| seam, last → first sign (hands) | 0.138 / 0.257 / 0.238 | 0.194 / 0.345 / 0.351 | 0.266 / 0.412 / 0.420 | rises by a third to a half |
| reach of the seam: the next word in `ch` has after `-l` a gallows (hands 2 and 3; in brackets the null) | 16% (26%) and 16% (26%) | 9% (20%) and 8% (18%) | 5% (11%) and 4% (10%) | holds, sharper |
| sheet → back piece (hands) | 0.115 / 0.147 / 0.145 | 0.121 / 0.146 / 0.157 | 0.114 / 0.142 / 0.150 | holds |
| sheet → first sign after the beginning | 0.100 / 0.076 / 0.082 | 0.095 / 0.083 / 0.068 | 0.095 / 0.082 / 0.075 | holds |
| rank correlation of back pieces between sheets | 0.70 / 0.68 / 0.67 | 0.74 / 0.73 / 0.65 | 0.73 / 0.74 / 0.69 | holds |
| the same front piece in neighbours, above a shuffled line (echo) | +0.007 / +0.001 / +0.012 | +0.005 / −0.012 / −0.006 | −0.005 / −0.016 / −0.010 | around zero, slightly below |
| first word of a line without a beginning / inside a line (B) | 21 / 47% | 21 / 53% | 21 / 52% | holds |
| last word of a line without `e` / inside (B) | 76 / 54% | 79 / 62% | 81 / 63% | holds (smaller difference) |
| last word of a line ends in `m` / inside (B) | 18 / 0.6% | 18 / 0.5% | 18 / 0.5% | holds |
| the same first sign one line down, ratio (A / B) | 0.40 / 0.68 | 0.38 / 0.67 | 0.40 / 0.67 | holds |
| own repeated word per document of 90 words (hands) | 0.07 / 0.05 / 0.01 | 0.04 / 0.02 / 0.02 | 0.04 / 0.01 / 0.01 | holds (even less) |
| words tied to a paragraph, ratio to the deal (hands) | 1.13 / 1.15 / 1.08 | 1.05 / 1.10 / 1.09 | 1.16 / 1.07 / 1.09 | holds |
| repeated triples of words, ratio to the shuffled (A / B) | 3.46 / 4.57 | 2.32 / 2.88 | 3.01 / 3.22 | partly a matter of fusion |
| a word every other one (ABA), halves of B | 2.33 / 2.07 | 2.26 / 1.86 | 2.03 / 1.96 | holds |
| bits per sign, halves of B | 1.89 / 1.96 | 1.84 / 1.89 | 1.87 / 1.92 | holds |
| firmness of positions, halves of B | 0.804 / 0.800 | 0.810 / 0.791 | 0.789 / 0.777 | holds |
| word entropy, halves of B (bits) | 8.62 / 9.07 | 7.53 / 7.82 | 7.41 / 7.70 | **a matter of fusion** |
| ten most frequent words, halves of B | 23.4 / 20.0% | 32.1 / 30.3% | 31.7 / 29.5% | **a matter of fusion** |
| different words / words per 9,000, halves of B | 0.192 / 0.245 | 0.117 / 0.144 | 0.097 / 0.116 | **a matter of fusion** |
| halves of B meet of 21 facts of the sieve with the old ranges | 21 and 21 | 18 and 19 | 16 and 16 | |

## Table 2: machines against the cast manuscript, the first twelve

The output of a machine does not change; it is cut by the same function as the manuscript (pieces of the manuscript, words of the machine) and measured against the manuscript cast carefully. "In the band" counts four measures like the old table: word linkage −0.013 to 0.053, four cores 50 to 74%, at least 1,151 different words, spelling length up to 2.0. In brackets is the same measure on the text as the machine wrote it, against the manuscript as written, on the same texts; the old place is from the [summary table of 74 machines](../archiv/hypotezy_agenti/mechanismus.md#summary-table-of-all-machines-against-the-manuscript-as-it-is-written). Medians over texts.

| new place | old | machine | texts | words cut | in the band (before) | word linkage (before) | four cores (before) | different words per 20,000 (before) | of them once (before) | facts of 21 (before) | what it fails on now (before) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | **manuscript cast carefully, B (A)** | | 17.9% | 4 | 0.033 (A 0.007) | 69% (A 55%) | 1,894 (A 1,764) | 63% | 21 (A 14) | |
| 1 | 12 | G1 square, word in a window | 13 | 29% | 4 (3) | 0.049 (0.028) | 56% (27%) | 1,389 (2,451) | 32% (33%) | 10 (7) | words once, word locality (period) |
| 2 | 36 | G4 grid by sheet | 13 | 30% | 4 (2) | 0.052 (0.031) | 57% (27%) | 1,348 (2,425) | 31% (32%) | 10 (6) | words once, word locality (linkage) |
| 3 | 17 | pair, both circles turn | 10 | 21% | 3 (2) | 0.036 (0.014) | 61% (34%) | 420 (487) | 0% (0%) | 14 (12.5) | vocabulary (trace) |
| 4 | 51 | only the first syllable | 10 | 27% | 3 (1) | 0.250 (0.284) | 58% (31%) | 1,884 (3,205) | 37% (37%) | 12.5 (10) | linkage (linkage) |
| 5 | 1 | S1 sheet with a list, grid by sheets, copying | 25 | 10% | 3 (4) | 0.011 (0.000) | 48% (44%) | 1,565 (2,093) | 33% (34%) | 12 (13) | cores (words once, sheet) |
| 6 | 3 | S4 large sheet (1,016 cells), grid by sheets | 25 | 6% | 3 (4) | 0.006 (0.000) | 46% (43%) | 2,238 (2,781) | 37% (38%) | 12 (13) | cores (words once, sheet) |
| 7 | 4 | S8 sheet as a complete glossary, appendage = batch | 25 | 8% | 3 (4) | 0.001 (0.000) | 48% (43%) | 2,850 (4,410) | 50% (63%) | 12 (12) | cores (word locality) |
| 8 | 50 | running key for half of the words | 10 | 33% | 3 (1) | 0.055 (0.032) | 50% (18%) | 2,662 (4,699) | 44% (42%) | 11.5 (9.5) | linkage (cores) |
| 9 | 7 | G2 square from halves | 13 | 0% | 3 (3) | 0.001 (0.001) | 53% (53%) | 783 (783) | 11% (11%) | 11 (11) | vocabulary (vocabulary) |
| 10 | 20 | running key for three quarters of the words | 10 | 35% | 3 (2) | 0.021 (0.000) | 44% (10%) | 3,156 (5,502) | 42% (40%) | 11 (12) | cores (cores) |
| 11 | 46 | M6 A syllables, disc per sheet | 10 | 29% | 3 (1) | 0.400 (0.611) | 56% (27%) | 2,080 (3,554) | 41% (40%) | 11 (9.5) | linkage (linkage) |
| 12 | 53 | line skipping | 10 | 29% | 3 (1) | 0.154 (0.163) | 56% (27%) | 2,107 (3,580) | 41% (41%) | 11 (9) | linkage (linkage) |

The whole table of 66 machines is in `docs/archiv/hypotezy_agenti/mechanismus.md`. Outside the old table:

| outside the old table | texts | words cut | in the band | word linkage | four cores | different words per 20,000 | of them once | facts of 21 | ending → core | seam | own words | what it fails on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| scribe's guide (`gen_e`), three runs | 3 | 19% | 4 | 0.025 | 71% | 1,391 | 52% | 20 | 0.121 | 0.337 | 0.18 | words once, word locality |
| Naibbe, the author's tables | 11 | 20% | 4 | 0.051 | 61% | 2,007 | 43% | 12 | 0.093 | 0.121 | 0.00 | words once, sheet |
| check: shuffled letters (cipher family) | 25 | 15% | 3 | 0.019 | 70% | 416 | 1% | 16 | 0.057 | 0.414 | 0.00 | vocabulary |
| Naibbe, table copied from neighbours (p = 0.9) | 10 | 20% | 3 | 0.093 | 60% | 2,080 | 42% | 14 | 0.102 | 0.126 | 0.02 | linkage |
| check: S1 over shuffled words of the input | 25 | 10% | 3 | 0.008 | 48% | 1,573 | 34% | 12 | 0.051 | 0.150 | 0.00 | cores |
| check: S8 over shuffled words of the input | 25 | 8% | 3 | 0.000 | 48% | 2,865 | 50% | 11 | −0.005 | 0.128 | 0.00 | cores |
| check: S5a over shuffled words of the input | 25 | 4% | 3 | 0.009 | 45% | 2,619 | 42% | 10 | 0.042 | 0.139 | 0.00 | cores |

## How it is cut

Raw EVA is cut; free shapes are merged only by the reading function as always (`lines.voynich_paragraphs` and `pages.voynich_pages`: `t→k`, `f→p`, `cth→ckh`, `cfh→cph`, `sh→ch`, `ii→i`; `label_pages.read` and `machines_labels.read_rows` nothing). The corpus is stored in the format of the transcription (`data/unglued/careful.txt`, `loose.txt`, `rest.txt`): page headers and locus marks unchanged, the new cut is a dot. It is read by `unglued.pages(form)` and `unglued.paragraphs(language, form)`; `unglued.read_as_manuscript(form)` slips it into every old reading function.

- **The careful form.** A word outside the pattern front piece + count of `e` + back piece is cut into two when the shorter part is a *piece* and the longer part stands in the transcription at least twice by itself. A piece is a word that (1) stands alone in at least 0.1% of words (39 times of 38,718) and (2) is written separately with the same neighbour in at least 5% of the places where they meet; the front and the back are counted separately. Of several possible cuts the one with the most frequent parts wins. When a cut into two does not hold, a piece is cut off from the rest that can be cut into two.
- **The free form.** The rule from `scripts/archive/analysis/glued_words.py`: every word outside the pattern that can be cut into two words in the pattern is cut at the shortest piece.
- **The rest (`rest`).** The careful form without the cut-off pieces: text only from "full" words.

Condition (2) was added after the first look at the data, before measuring the properties. Condition (1) alone cut `chek+y` (66 times), `chd+ar`, `qo+daiin`, `o+daiin`, that is, words that the manuscript almost never writes separately.

**Pieces** (102 of 158 candidates; at the front with the word after it, at the back as an appendage):

| piece | stands alone | fused | separately with the same neighbour | share separately | taken |
|---|---|---|---|---|---|
| `l` at the front | 188 | 1,135 | 131 | 10% | yes |
| `ol` at the front | 561 | 881 | 289 | 25% | yes |
| `r` at the front | 169 | 315 | 88 | 22% | yes |
| `or` at the front | 390 | 169 | 181 | 52% | yes |
| `ar` at the front | 403 | 119 | 124 | 51% | yes |
| `al` at the front | 261 | 194 | 70 | 27% | yes |
| `aiin` at the back | 504 | 477 | 105 | 18% | yes |
| `ar` at the back | 403 | 466 | 123 | 21% | yes |
| `al` at the back | 261 | 379 | 100 | 21% | yes |
| `dy` at the back | 275 | 373 | 94 | 20% | yes |
| `o` at the front | 200 | 1,313 | 26 | 2% | no |
| `y` at the back | 306 | 721 | 4 | 1% | no |
| `cho` at the front | 79 | 657 | 27 | 4% | no |
| `d` at the front | 67 | 331 | 2 | 1% | no |
| `qo` at the front | 52 | 301 | 5 | 2% | no |

The whole list is in `data/unglued/corpus_run.txt`.

**How much is cut.** The careful form 17.9% of words (6,649 into two, 280 into three), by hands 1 / 2 / 3 13.0 / 17.8 / 21.1%. The free 24.0%, by hands 18.5 / 22.5 / 27.4%. With the threshold "stands alone" 0.05 to 0.2% and "separately" 2.5 to 10% the careful cuts 16.3 to 19.7% of words. A pair that arose by the cut also stands separately in the manuscript for 51% of the words cut carefully and for 5% of the words that only the free form cuts.

**What cannot be cut.**

| | careful | free |
|---|---|---|
| words outside the pattern that stay whole | 3,860 (10.0%), 2,684 different, 87% once | 1,492 (3.9%), 1,324 different, 93% once |
| two words of the pattern, but no part is a piece | 64% (`odaiin` 66, `choky` 40, `choty` 39, `cheeky` 25) | |
| three words of the pattern in a row | 10% | 58% (`lodaiin`, `raraiin`, `lcheckhy`, `rcheky`) |
| a rare sign or a broken ligature (`g`, `x`, `v`, `c`, `ckhh`) | 14% | 39% |
| `e` between a bench and a gallows (`cheky` 66, `checkhy` 48, `sheky` 34) | 11% | |
| other | 1% | 3% |

The three percent of words that cannot be cut even freely are thus a good half triple fusions and two fifths rare signs and transcription noise; nothing else systematic is in them. The ten percent that the careful form leaves are systematic: shapes with `o` or `e` before a gallows (`choky`, `cheky`, `odaiin`), which the three-part pattern does not describe and which the manuscript does not write separately.

## Check of the function

A text where we know the boundaries, and in it short pieces fused with a neighbour with the same shares as in the manuscript. The function learns the pieces from the text it gets.

| | careful | free |
|---|---|---|
| **check 1:** words of the pattern of hands 2 and 3 (16,182 words), 1,169 words fused; 70 of them (6%) fall into the pattern and cannot be seen by any rule | | |
| visible boundaries returned correctly | 85.2% | 95.2% |
| cut elsewhere | 1.8% | 4.8% |
| missed | 13.0% | 0.0% |
| whole words cut extra | 0 of 13,844 (by construction) | 0 of 13,844 (by construction) |
| vocabulary: truth 1,504 different and 47% once; fused 2,296 and 61% | back 1,609 and 52% | back 1,537 and 47% |
| **check 2:** the careful corpus fused again (20,000 words, 3,906 fused) | | |
| visible boundaries returned correctly | 90.2% | 81.7% |
| cut elsewhere | 2.4% | 11.4% |
| whole words cut extra | 1.8% | 8.9% |

In check 1 all whole words are in the pattern and those are not cut, so the zero "cut extra" says nothing; and its text is easier than the manuscript (after fusion it has outside the pattern 7% of words, the manuscript 25 to 31%, because pieces that hardly ever stand separately are not fused in it). Check 2 is for the careful form circular (the truth is its own output); it shows how many words that the careful form holds as one the free one cuts. Both checks fuse by the model "piece + neighbour". They do not say whether `odaiin` and `choky` are one word, nor whether the cut "word + appendage" (`ched+ar`, `qoked+aiin`) is right; that one rests on `ched` and `qoked` being attested words, and is more uncertain than the cut of the front piece. The careful form does not cut the remainder after a cut further, even if it does not fall into the pattern by itself (`salched`, `airorlchy`); there are thus about a twentieth fewer cuts than the rule would give when repeated.

## What follows from the properties

- **The size of the vocabulary was a matter of spaces.** Form B has after the careful cut 1,894 different words per 20,000, not 3,290 (the same number of words, thus a shorter stretch of text). Words of languages have a median of 3,442, syllables 1,114; the cast manuscript lies between them.
- **Words written once hold for the careful cut** (63%), for the free they fall to 55%. The difference is made by a tenth of words that the careful form leaves whole and that are 87% written once. The figure 46 to 57% from A17 holds for the free cut.
- **The zero word linkage in B was a matter of fusion.** A cut-off piece is a word with a strong tie to the next word: 0.005 → 0.033 bits (hands 2 and 3: 0.021 and 0.022). Among full words it stays at 0.006. The manuscript as written hides this tie inside the word. Form A rises only to 0.007.
- **The four cores and the tie of pieces rise,** because a piece has an empty core and an empty front piece: 53 → 69% and 0.325 → 0.701 bits.
- **The seam strengthens** (0.25 → 0.35) and so does its reach to a gallows: `l` before a word in `ch` almost excludes a gallows.
- **The sheet, line margins, stops, word locality, a word every other one, bits per sign and firmness of positions do not change.**

## The sieve for the cast manuscript

The ranges of the 21 facts are in `scripts/archive/facts.py` given from the halves of the fused form B. For the cast form each range was shifted by the shift of the centre of both halves (cast minus fused), widened where a half would fall out, and a limit that is a natural boundary of a share (0 or 1) stayed. The largest shifts for the careful form: ratio of different words 0.12 to 0.26 → 0.03 to 0.17; word entropy 8.4 to 9.6 → 7.2 to 8.4; ten most frequent words 18 to 28 → 28 to 38%; tie at the word boundary 0.15 to 0.45 → 0.24 to 0.54; tie inside a line 150 to 600 → 256 to 706; word linkage −0.020 to 0.025 → −0.001 to 0.044; words once 0.58 to 0.74 → 0.55 to 0.71. Form A meets 15 old facts and 14 new ones. That the halves of the cast B meet all 21 new ranges is given by how the ranges are made; and the shift by the same piece loosened the lower limits (ratio of different words from 0.03 at values 0.12 and 0.14). The number of facts met is for the cast sieve an even coarser measure than for the old one.

## Machines and ciphers against the cast manuscript

**How it is measured.** The old script of a machine is run unchanged (the same text, the same seed) and the text is taken from it at the place where it builds the sieve. The row "as the machine wrote" in the output repeats the old numbers: S1 13 facts, linkage 0.000 and 2,093 words (old table 2,108 on fifty texts), O10 and O2 exactly. The text is then cut by pieces of the manuscript with the words of the machine as remainders. The sieve has ranges shifted for the cast manuscript.

**How much is cut for machines.** S1 10% of words, S4 6%, S5a 5%, S8 8%; chains (O10, O2, M7 B) and discs with seventeen pieces nothing. Ciphers over syllables 27 to 35%, Naibbe 20%, grid over syllables 29%, the check with shuffled letters 15%: their tables of cores are read off the fused manuscript (`lk`, `lch`, `olk`), so they write fused words even though they glue nothing. For S5a 14% of words stay outside the pattern: its appendages `che`, `she`, `ch` the manuscript does not write separately, and so they are not cut in the manuscript either.

**What changed.**

- **The sheet with a word list (S1, S4, S5a, S8) dropped out of the band of four cores.** After the cut it has 45 to 48% against 55% (A) and 69% (B). The vocabulary, on the contrary, fits better than before: S4 2,238 and S1 1,565 against 1,894 (before 2,790 and 2,108 against 3,290). Words written once still do not fit: 33 to 42% against 63%; S8 50%, but with locality 0.08 against 0.01. The hole in words once was not closed by splitting the fused words, because with the careful cut the manuscript holds its 63%.
- **Chains (O10, O2, M7 B) did not change themselves, the target changed.** The vocabulary of O10 (1,313) is now in the band, the vocabulary of O2 and M7 B (987 and 853) is not; O10 and O2 have four cores 45 and 46%. Words once they have 2 to 22%.
- **The grid over syllables (G1, G4) is first in all four bands,** and that because its words get cut (29%) and the four cores thereby rise from 27 to 56%. Words once it has 32%, an own repeated word 0.16 per document and a seam of 0.06; the [period test](../archiv/hypotezy_agenti/mechanismus.md#period-test-can-a-grille-be-recognised) did not find it in the manuscript.
- **Naibbe is closer after the cut than anything from the cipher family:** four cores 61% (before 48%), 2,007 words, linkage 0.051, ending → core 0.093 (manuscript 0.111). The seam rose from 0.005 to 0.121, because a cut-off piece `l` or `ol` stands before its word; the manuscript has 0.348. Words once 43%, sheet preference 0.000, it meets 12 facts. With the table copied from neighbours the linkage is 0.093, outside the band.
- **The scribe's guide (`gen_e`)** meets 20 facts of 21 and all four bands, but is tuned against the manuscript and its tables are the manuscript itself. It fails where it failed before: own repeated word 0.18 (manuscript 0.01), ratio of tied words 1.46 (1.05), words once 52%.
- **W8** has a variance of word length of 2.63 (manuscript 1.64) and a locality of 0.77.

**Checks.** Shuffled letters: 16 facts of 21, four cores 70%, seam 0.41; vocabulary 416 words. All of this is done by tables read off the manuscript, there is no text behind it. S1, S5a and S8 over shuffled words of the input come out the same as over text in everything except locality (ratio of tied words 1.0 instead of 1.24 to 1.35) and sheet preference (0.00 instead of 0.04 to 0.05): text gives the machine only these two things.

**Where the circularity is.** The sheet, pieces, appendages, the seam table and the line rules are read off the manuscript as written, with the fused words. The word shape, the share outside the pattern, the seam and "attested in B" therefore come out from the tables before the cut and after it. The cut of machines uses the pieces of the manuscript, so a machine is cut where the manuscript would be cut, not where the machine glues itself.

**The free form** (only the first seventeen machines and checks): the band of four cores 53 to 76%, the sheet with a word list stays just below it (47 to 50%) and has words once 23 to 28% against 55%; the scribe's guide is the only one in all four bands. The picture is the same.

**Predictions.** What came out: S1 (four cores 48%, 1,565 words, 33% once), S8 (2,850 words, 50% once), no sheet in all four bands, chains without a cut, nothing fits everything. What did not: S5a is cut in 5% of words, not 20%; Naibbe and the grid are cut by a fifth to a third and Naibbe got into the band of four cores; shuffled letters are cut too (15%) and meet 16 facts; the own words of S8 fell to 0.08.

**Limits.**

- The word linkage band (−0.013 to 0.053) is wide, because A has 0.007 and B 0.033; of the machines that earlier had zero it excludes none. The order at the top is decided by four cores and S1 is below the band by two points. "In the band" is computed from medians.
- S1, S4, S5a and S8 are on every second of fifty texts, and that selection has four cores two to three points higher than all fifty; that is why in brackets there is the value from the same selection, not from the old table. The other machines are on 4 to 13 texts.
- The spelling length is taken from the old table (the cut does not change it); Naibbe (around three signs per letter), the scribe's guide and the checks do not have it counted.
- The grids may write a text shorter than 20,000 words and their vocabulary is not recomputed as in the old script.
- Not re-measured: P4 (it is the same as M7 A) and seven machines that were never measured on these measures (M2, M3, M4, M5, F1, F2, F3). The free form only for the first seventeen.
- An independent review of the scripts took place before the machines finished; its findings are incorporated (sheet S2 and S3, selection of texts, limits of the check). The summary of machines itself did not pass a review.

**What has been completed from the limits since (evening of 4 Oct).**

- **Manually chosen bands:** replaced by ranges from halves of the same text, for each measure and each of the four corpora (`docs/distributed/korpusy/tabulky.md`). Both the tables of the manuscript and the measurement of machines against them are done ([results of machines](../distributed/korpusy/vysledky_stroju.md)).
- **The free form only for seventeen machines:** the new measurement took all machines against all four corpora, so also against the freely split one (822 runs, 68 machines and ciphers, five checks). Against the freely split text the scribe's guide has 30 measures of 36 in the range, Naibbe 17, S5a 15, S1 14, the check with shuffled letters 17; another part of the manuscript (a half of language B against the range from the other half, that is, another hand and section) has 25 and 21, a sample of the same text 36, language A against the range of B 17 (second run of 5 Oct).
- **Words written once that no machine has:** analysed separately. For the most part they are the fused words that the careful cut left, and transcription noise, and they stand at the line margins (A20).
- **Transcription noise and the extra sign at the beginning of a line:** they are made layers of the normalised corpus (A21, A22).
- **Excluded classes of ciphers and the period after the cut:** gone through again. Nothing came back into play, three exclusions stand on a different reason, a grid of fixed size is uncertain and four classes were not re-measured ([SIFRA](../archiv/SIFRA_2026-10-13.md#co-je-jako-sifra-vyloucene), C10).

Still holds: the summary of machines did not pass an independent review and the tables of machines are read off the fused manuscript (circularity).
