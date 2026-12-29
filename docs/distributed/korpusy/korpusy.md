# Corpora: six forms of the same text and one study

The second box of the [measurement system](../system.md). The transcription of the manuscript (`data/ZL3b-n.txt`) is never rewritten. All 39,026 words are in one table `data/corpus/tokens.tsv`, each on its own line with its position and with what each edit makes of it. A corpus is then just a list of layers that are switched on. The columns of the table and reading from Python are described in the [normalized corpus](../../pozorovani/normalizovany_korpus.md).

## In short

| corpus | layers | what changes | words of B paragraphs |
|---|---|---|---|
| as written | only without unreadable words | nothing; this is how all experiments read until 3 Oct | 23,084 |
| cleaned | noise, extra signs | words with a rare sign are gone, and so is the sign before the first word of a line and of a paragraph | 22,873 |
| carefully split | plus the careful cut | fused words split where the manuscript itself also writes the piece separately | a sixth more |
| loosely split | plus the loose cut | every word that can be composed of two words of the pattern is split | a quarter more |
| split into standalone words | instead, a cut into words that also stand alone | a word outside the pattern is split only if it is entirely a chain of words written separately at least ten times | 25,695 |
| bucket corpus | a cut into standalone words and pieces attached to the neighbour | every unit is one bucket: after the cut, a piece without a core, which the manuscript mostly writes fused (`l`, `r`, `ol`, `o`, `d` …), is attached to the next word | 23,050 |
| split to the end (study only) | instead, a cut all the way | every word outside the pattern is split into words of the pattern | 29,629 |

The first six are in the measurement system. The machines are measured against the first five; against the bucket corpus, which was added on 6 Oct 2026, not yet. The seventh has a table, but machines are not tried against it: it [did not pass the check](#split-to-the-end-study-only).

In all of them the free variants of signs are also merged (`t`→`k`, `f`→`p`, `sh`→`ch`, `ii`→`i`), as the old scripts did.

## The same lines in all forms

Line f34v.6, hand 2:

| corpus | text |
|---|---|
| as written | `pchedar shear qokchdy qokees cheol ypchdaiin chedy lr ar chedain` |
| cleaned | `chedar shear qokchdy qokees cheol ypchdaiin chedy lr ar chedain` |
| carefully split | `ched ar shear qokchdy qokees cheol y pchdaiin chedy l r ar ched ain` |
| loosely split | `che dar shear qokchdy qokees cheol ypch daiin chedy l r ar che dain` |
| standalone words | `chedar shear qokchdy qokees cheol ypchdaiin chedy lr ar chedain` |
| bucket corpus | `chedar shear qokchdy qokees cheol ypchdaiin chedy lr ar chedain` |
| to the end | `che dar shear qokchdy qokees cheol ypch daiin chedy l r ar che dain` |

Line f50r.4, hand 2:

| corpus | text |
|---|---|
| as written | `tchdy qokas chedy qokchdy qokaiin or ar alol keodaiin ols` |
| cleaned | `chdy qokas chedy qokchdy qokaiin or ar alol keodaiin ols` |
| carefully split | `chdy qokas chedy qokchdy qokaiin or ar al ol keodaiin ol s` |
| loosely split | `chdy qokas chedy qokchdy qokaiin or ar al ol keo daiin ol s` |
| standalone words | `chdy qokas chedy qokchdy qokaiin or ar al ol keo daiin ols` |
| bucket corpus | `chdy qokas chedy qokchdy qokaiin or ar alolkeo daiin ols` |
| to the end | `chdy qokas chedy qokchdy qokaiin or ar al ol keo daiin ol s` |

Line f58v.20, hand 3:

| corpus | text |
|---|---|
| as written | `tolain ar ykeain qokeey otal chol okal ar chhty chkalarol` |
| cleaned | `olain ar ykeain qokeey otal chol okal ar chkalarol` |
| carefully split | `ol ain ar ykeain qokeey otal chol okal ar chkal ar ol` |
| loosely split | `ol ain ar ykeain qokeey otal chol okal ar chkalarol` |
| standalone words | `olain ar ykeain qokeey otal chol okal ar chkal ar ol` |
| bucket corpus | `olain ar ykeain qokeey otal chol okal ar chkal arol` |
| to the end | `ol ain ar ykeain qokeey otal chol okal ar chkal ar ol` |

The examples show each layer: `p` and `t` before the first word disappear, `chhty` drops out as noise, `alol` is split into `al ol`. And also where the forms diverge: the careful cut splits `chedar` into `ched ar`, the loose one into `che dar`, the cut into standalone words leaves it whole (`che` on its own hardly ever stands), and `chkalarol`, which the loose cut left, it splits into three. The bucket corpus starts from the cut into standalone words and attaches pieces without a core to the neighbour: `al ol keo` it glues into `alolkeo` (forward) and the `ol` at the end of the line it attaches backward to `ar`.

## As written

The words of the transcription as read by `q_marker.tokenize`: without comments and marks, from a double reading the first possibility. Only words with an unreadable sign (308) are left out. It is exactly the text that all experiments read before the rebuild, and the test `tests/test_corpus.py` guards that it matches word for word.

## Cleaned

Two layers.

**Transcription noise.** A word with an unreadable sign (308) or with a rare sign and a broken ligature (588) is left out: `g x v b j z u` and a standalone `c` or `h`. Together 2.3 % of the words.

**Extra sign.** Before the first word of a line and of a paragraph there is often a sign after whose removal an ordinary word remains.

- **Which signs:** those that begin the first word of a line at least 1.5 times more often than a word inside a line. For a line `s` (4.9 times), `y` (4.8 times), `t` (3.6 times), `p` (2.7 times), `d` (2.2 times). For a paragraph `p` (93 times), `f` (18 times), `t` (13 times), `k` (3 times).
- **When it is taken off:** when the rest of the word stands inside lines at least five times and at least ten times more often than the whole word. `yshey` → `shey` (inside lines 263 times), `dchar` → `char`, `pcheol` → `cheol`.
- **How many:** 801 of 3,319 first words of a line (24.1 %) and 324 of 712 first words of a paragraph (45.5 %).
- **Check:** the same rule on the second word of a line hits 2.1 %. That is how many false hits there are.
- **Weakness:** it takes off only a sign before an ordinary word. A sign before a rare word stays.

## Carefully split

To the cleaned corpus a cut of fused words is added. A short piece (`l`, `ol`, `r`, `or`, `ar`, `al`, at the back `aiin`, `dy`) is written in the manuscript together with the neighbouring word, depending on which it is: `l` in 90 % of cases, `ol` in 71 %, `ar` in 31 %. The careful cut splits a word outside the pattern only if the cut-off piece is also written separately elsewhere in the manuscript (at least in 5 % of the places where it meets such a word).

- **How many:** 6,929 words, that is 17.9 %.
- **Check:** on texts where the boundaries are known it returns 85 to 90 % of the boundaries to the right place and cuts 1.8 % of the words wrongly.
- **In detail:** [the manuscript with the fused words split](../../pozorovani/odlity_korpus.md).

## Loosely split

Instead of the careful cut, a loose one: every word outside the pattern that can be composed of two words of the pattern is split, at the place with the shortest piece.

- **How many:** 9,297 words, that is 24 %.
- **Check:** 82 to 95 % of the boundaries correct, but 8.9 % of the words cut wrongly. In the examples above it is visible (`she oky`, `che dar`).
- **What it is for:** an upper bound. What holds even after the loose cut is not a matter of spaces.

## Split into standalone words

A careful bound on what the writing of spaces may hide. A word that does not fit the [word pattern](../../../PROPERTIES.md) is split only if it is entirely a chain of words that the manuscript writes separately at least ten times (there are 408 such words); the fewest pieces are taken and, in a tie, the more frequent ones. Otherwise it stays whole. Unlike the careful and the loose cut, it does not stop at two pieces.

- **How many:** 4,522 words of 39,026; in the paragraph text 3,713 of the 8,700 words outside the pattern.
- **Check:** neighbouring words of the pattern glued in twos and in threes and split again. For twos it returns correctly 74.0 %, otherwise splits 9.3 %, leaves whole 12.0 % (4.7 % of the glued ones are themselves a word of the pattern and cannot be recognized). For threes 64.5 / 23.7 / 11.6 %.
- **For a machine:** the words that stand separately are taken from the text of the machine (at least ten times). A machine that does not write the pieces separately is not split.
- **Passed the check with shuffled signs, for words once only just:** the manuscript has 54 % of distinct words written once, the four texts without words 63 to 81 % ([extreme corpora](../../pozorovani/krajni_korpusy.md)). A manuscript run along the machine's route has 60 %, because the words standing separately are then taken only from its 23,000 words; the machine is thereby favoured by a few points in this measure.

## Bucket corpus

A proposal by RemoteFox from 6 Oct 2026 ([wheel theory file](../../pozorovani/bucket_korpus.md#bucket-corpus-the-assignment-and-what-came-out)): a form where every unit is exactly one bucket beginning, core, ending. One rule, two directions. A word of two buckets is split: the finished cut into standalone words is taken, a new one was not written. A piece that is not a bucket is attached to the neighbour.

- **What a piece is:** a word without a core (only an ending, only a beginning, or both) that the manuscript mostly writes together with the next word: at least 20 places where it can be told, and more than 50 % of them fused. It is measured as in `docs/FACTS.md` A17, but for every word. 12 pieces come out: `d` 98 %, `o` 95 %, `l` 89 %, `qo` 87 %, `r` 71 %, `s` 70 %, `ol` 68 %, `sol` 64 %, `sal` 55 %, `al` 55 %, `y` 52 %, `sor` 52 %. Staying words are `dal` 49 %, `qol` 47 %, `dy` 35 %, `or` 32 %, `ar` 29 %, `daiin` 2 %.
- **Where they attach:** forward, to the next unit of the same [stretch of writing](#lines-interrupted-by-a-drawing); several pieces in a row to the same word; at the end of a line or before a drawing backward.
- **How many:** in the paragraph text 3,999 pieces glued into 3,496 units, of which 2,194 across a space and 1,302 inside one written word (there it only returns the cut); 536 pieces went backward. There are 34,730 units; written words 34,390, after the cut into standalone words 38,717.
- **Check on a text with known boundaries** (words of the pattern fused with the manuscript's proportions, as for the careful cut): of the true units it returns 96.8 % whole; of the fused boundaries it finds 78.1 %, of the separately written pieces it attaches 77.7 %, inside a true word it cuts 0.33 % of the words.
- **False hits:** a piece stands before the next written word 1,794 times and the layer glues them; 652 of those pairs the manuscript never writes as one word. A pair with a piece the manuscript elsewhere writes together in 64 %, a pair with a word without a core that stays in 23 %. The pieces `al`, `sal`, `sol`, `sor` behave as words in that check (17 to 40 %); the threshold took them narrowly.
- **Passed the check with shuffled signs:** the manuscript is told from all four texts without words by 12 measures of 36 (cleaned text 11, careful cut 14, loose 16, standalone words 14) and of the eleven measures that hold in the cleaned text, 9 hold. The share of words written once in it, however, does not separate the manuscript from words drawn by two signs (63 % against 65 %), just as in the written and cleaned text.
- **It resembles the written text, not the cuts:** distinct words in 9,000 are 1,418 (written 1,732, standalone words 906), word linkage 0.010 bit (written 0.005, careful cut 0.031), the four most frequent cores 55 % of words (written 54 %, careful cut 70 %).
- **Machine:** pieces are learned from the text of the machine by the same measurement, as are the words standing separately. Machines against this form are not yet measured.
- **Circularity:** what a bucket is, is the model on which the form stands. Whether a word is a bucket cannot be tested on it; what lies between buckets can be tested (state, order, bits per unit).
- **In detail:** [bucket corpus](../../pozorovani/bucket_korpus.md), including why a word with a core (`che`, `cho`) is not a piece and what the threshold does.

## Split to the end (study only)

An upper bound: every word outside the pattern is split into words of the pattern, into the fewest pieces, in a tie into the more frequent ones (the rule from `scripts/archive/analysis/words_once.py`, a test guards that it gives the same word for word).

- **How many:** 10,668 words; in the paragraph text all 8,700 words outside the pattern.
- **Check of the cut:** fused neighbouring words of the pattern are returned correctly in 93.7 % for twos, 88.4 % for threes.
- **Why it is not a measurement corpus:** after this cut the vocabulary measures come out the same for the manuscript and for a text with the signs shuffled inside each word, and for words drawn sign by sign. The share of words written once is 44.8 % for the manuscript and 42.5 to 45.5 % for the four texts without words. The cut grinds anything down to the same thousand pieces. It was found by the [review of 6 Oct](../../pozorovani/recenze_2026-10-06_b.md) and the check `scripts/archive/analysis/extreme_corpora.py earn` confirmed it with all 36 measures ([extreme corpora](../../pozorovani/krajni_korpusy.md)).
- **What it is for:** the layer `pieces` stays in the table and has a [table of measures](tabulky.md); it serves as a bound for measures that are not about the vocabulary.

## Lines interrupted by a drawing

Every line of the table `data/corpus/tokens.tsv` has had four more columns since 5 Oct: `broken` (the line is interrupted by a drawing), `part` (which stretch of writing in the line), `part_place` and `part_length` (the place of the word in the stretch and the length of the stretch). A stretch of writing is a line or part of a line on one side of a drawing; after the drawing the scribe starts again as at the beginning of a line.

- **What counts as an interruption:** the marks `<->` (746 in the paragraph text) and `<~>` (6). What is behind the mark (a drawing, a hole, a wider space) cannot be told from the transcription.
- **How many:** of 4,130 lines of the paragraph text 616 are interrupted, the stretches of writing number 4,882. Herbal 33 % of lines (language A) and 31 % (B), baths 7 %, pharmacy 10 %, recipes and text-only pages 0 %.
- **A word split by a mark:** on f34r.9 there stands `qod<->ar<->ch…`; the reader makes of it three words in three stretches, like the old transcription reader. Stretches with a single word are 193 of 1,368 stretches of interrupted lines.
- **Check of the columns:** the first word after a drawing begins with `d`, `y`, `s` (by glyphs, `sh` is not `s`) in 41.6 %, the first word of a line outside the beginning of a paragraph in 48.3 %, a word inside the same lines in 15.6 %; the review of 6 Oct has by another route 41.5 / 48.5 / 15.7 %.
- **Samples:** the [tables](tabulky.md) have three extra samples: B continuous (lines without interruption in recipes, on text pages and in baths; 18,490 words of the cleaned text), A uninterrupted (7,627) and A interrupted (3,358).
- **Dense text only** (since 6 Oct 2026, for the [bucket corpus](#bucket-corpus)): four more samples take all paragraph lines that no drawing interrupts, on any page: dense B (21,218 words of the cleaned text of 22,873) and dense text of hands 1 / 2 / 3 (6,888 / 9,495 / 11,411 words of 10,246 / 10,711 / 11,591). Of hand 1 thus two thirds of the text remain, of hand 3 almost all. It is a selection of lines, not a layer: every form can be measured on the whole text and on the dense one only.

## What did not become a corpus

**Spaces found again.** The idea: throw the spaces out of the line and find the word boundaries from the text itself, so that the comparison depends neither on the scribe's spaces nor on the word pattern. One model chosen in advance was tried (words drawn independently, a new word spelled sign by sign; `scripts/archive/analysis/found_spaces.py`). The condition for a corpus was set in advance: on the language texts it must return at least 85 % of the boundaries and at least 85 % of the found boundaries must be correct, like the careful cut. On 76 texts (one from each group) it returned 83 % of the boundaries, but only 48 % of the found ones were correct: it cuts words into pieces. It therefore did not become a corpus and stayed as a study ([extreme corpora](../../pozorovani/krajni_korpusy.md)).

**A line as a stream of signs without spaces** cannot carry the word measures; it is only the input of that study.

## What the layers do to the vocabulary

The first 20,000 words of B paragraphs:

| corpus | distinct words | of them once | once of all words |
|---|---|---|---|
| as written | 3,342 | 65 % | 10.9 % |
| cleaned | 3,058 | 65 % | 9.9 % |
| carefully split | 1,708 | 63 % | 5.4 % |
| loosely split | 1,317 | 53 % | 3.5 % |
| standalone words | 1,574 | 57 % | 4.5 % |
| bucket corpus | 2,582 | 63 % | 8.2 % |
| to the end (study only) | 989 | 41 % | 2.0 % |

## What is not yet a layer

Four edits that are themselves a hypothesis about what the scribe did. Each needs its own check before it becomes a corpus (the fifth, the [bucket corpus](#bucket-corpus), has been built since 6 Oct 2026):

- **End of line.** The last word of a line is written once twice as often as a word inside. It may be abbreviation when space runs out. Since 5 Oct the corpus has an auxiliary layer `ends` for the end of the line (columns `end`, `restored`, `careful_restored`, `loose_restored` in `data/corpus/tokens.tsv`): the last word of a line in `-m`, whose form in `-r` or `-l` is common inside lines, it marks, and only in 15 cases of 381 does it decide which sign would be there. It does not belong in the four measurement corpora, because it is not certain that anything changes at the end of the line ([document](../../pozorovani/konec_radku_m.md), `docs/FACTS.md` A30, A31).
- **The number of strokes.** `aiin` against `aiiin`, `ee` against `eee`. It may be an error in counting strokes, but it may also carry content.
- **The spelling of a hand.** Hand 1 writes `ain`, `or`, `cho` where hands 2 and 3 write `aiin`, `ol`, `cheo`.
- **The beginning of a word by the previous ending.** `k`, `ok` and `qok` alternate according to how the word before them ends.
