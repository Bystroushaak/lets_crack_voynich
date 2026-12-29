# Grammar after the cut: does "morphology yes, syntax no" hold even on a text with the merged words split?

> !! **The fifth review (5 Oct 2026) corrected three things in this document.** ([review](../pozorovani/recenze_2026-10-05_e.md), findings 1 to 3; `docs/FACTS.md` P46, P48, C13.) The verdict "morphology yes, syntax no" stands. (1) The coin test is not evidence that merged words are two words without a gap: the manuscript with shuffled words and a preserved seam gives almost the same (variance 2.2 to 2.6 instead of 2.05; one-way 28 to 31% of pairs instead of 25%). The test says only that a merged shape is not a word with a frequency of its own. (2) "The order of classes above the seam is a quarter of the weakest language" holds only among frequent words. Over all words the manuscript after the careful cut has 75 thousandths of a bit and the languages merged and cut 93 to 333; Hebrew and Arabic cut by the rule have 41 and 72, less than the manuscript. What stands: weaker than six languages out of eight. (3) The binding of a piece to the word it was cut from is partly produced by the careful cut itself: a text with signs shuffled inside words has word linkage of 0.022 to 0.027 bits after it, the manuscript 0.031. The box below this and the section Verdict are corrected; the other sections are in the original wording.

> !! **It holds.** After splitting the merged words none of the verdicts of the [synthesis of the grammar](SYNTEZA.md) changed. Neither the ending nor the beginning sorts a word into a class, the word classes remain classes of shape, and the order of classes above the [seam](../../PROPERTIES.md#seam-between-words) is weaker than in six of the eight comparison languages, even when the languages are damaged in the same way as the manuscript (among frequent words 93 against 380 to 703 thousandths of a bit, over all words 75 against 93 to 333). Three things changed. Short pieces (`ol`, `l`, `ar`, `or`, `r`, `ain`) are after the cut a quarter of all words and form classes of their own. Between a piece and the word it was cut from there is a binding that was not visible before the cut; but partly the cut produces it itself. And it is newly measured that a merged shape does not behave like a long word of a language: the same pair piece + word stands once merged and another time separately almost as a coin toss would give. But the same is given by a text in which the written words are shuffled and only the seam remained; the test thus says that a merged shape is not a word with a frequency of its own, not that it is a matter of gaps. The grammar cannot catch hold of this: pieces say about the next word half of what short words do in the weakest language, and the order of whole written words did not change at all with the cut.

*Measurement, 5 Oct 2026. RemoteFox's question: the attempts at a grammar read words as they are written. Since then we know that a fifth of the "words" may be two words written together ([manuscript with the merged words split](../pozorovani/odlity_korpus.md), `docs/FACTS.md` A17, A18). Do the verdicts hold on a text where the merged words are split?*

## What was measured and on what

Four forms of the same text from `scripts/corpus.py` ([corpora](../distributed/korpusy/korpusy.md)), always side by side:

| form | layers | words of paragraphs B | distinct | cut written words |
|---|---|---|---|---|
| as written | only without illegible words | 23,084 | 3,729 | 0 |
| cleaned | noise, extra signs before a line | 22,873 | 3,434 | 0 |
| **carefully split** (main) | cleaned + careful cut | 27,485 | 2,146 | 4,478 |
| loosely split (upper bound) | cleaned + loose cut | 28,621 | 1,663 | 5,748 |

The counts are with free forms merged. I did not use the cut "to the end", it [does not distinguish the manuscript from shuffled signs](../pozorovani/recenze_2026-10-06_b.md).

Every written line before the cut and after it:

| place | as written | carefully split | loosely split |
|---|---|---|---|
| f34v.6 | `pchedar shear qokchdy qokees cheol ypchdaiin chedy lr ar chedain` | `ched ar shear qokchdy qokees cheol y pchdaiin chedy l r ar ched ain` | `che dar shear qokchdy qokees cheol ypch daiin chedy l r ar che dain` |
| f50r.4 | `tchdy qokas chedy qokchdy qokaiin or ar alol keodaiin ols` | `chdy qokas chedy qokchdy qokaiin or ar al ol keodaiin ol s` | `chdy qokas chedy qokchdy qokaiin or ar al ol keo daiin ol s` |
| f58v.20 | `tolain ar ykeain qokeey otal chol okal ar chhty chkalarol` | `ol ain ar ykeain qokeey otal chol okal ar chkal ar ol` | `ol ain ar ykeain qokeey otal chol okal ar chkalarol` |
| f75r.13 | `pchedy keedy qokedy qokedy qokedy qokedy qokain olshedy` | `chedy keedy qokedy qokedy qokedy qokedy qokain ol shedy` | the same |
| f106r.30 | `ycheeo lkaiin cho ror sheo l kain shor sar aiiry sheo al kairam` | `cheeo l kaiin cho r or sheo l kain shor sar aiiry sheo al kair am` | the same |
| f107r.9 | `okaiin sheey tcheol kain okeey chedy okeedy chdykchedy chey kain an` | `okaiin sheey tcheol kain okeey chedy okeedy chdy kchedy chey kain an` | `… okeedy chd ykchedy chey kain an` |
| f111v.39 | `dsheey qokal chedy chcthy qokain chedy lkeey shey qokain chedy lchdy` | `sheey qokal chedy chcthy qokain chedy l keey shey qokain chedy l chdy` | the same |
| f3r.3 | `ochor qocheor chol daiin cthy` | unchanged | unchanged |
| f84v.8 | `qokedy okedy qokeedy okeedy shedy qoky` | unchanged | unchanged |
| f113r.38 | `daiin sheor qoteey daiin okchedy sheos aiin` | unchanged | unchanged |

On f106r.30 it can be seen why the cut matters: the scribe wrote `lkaiin` together and `l kain` separately on one line. On f34v.6 it can be seen where the two cuts diverge (`ched ar` against `che dar`).

**How it was measured.** I did not rewrite the old tests. The script `scripts/archive/analysis/cut_grammar_tests.py` only feeds them the words from `scripts/corpus.py`. The form "as written" is, to the word, the text of the old reader (5,352 loci, 0 read differently) and its printout is, to the sign, the printout of the original scripts, so a difference in another form is the cut and not the wrapper. The new questions have scripts of their own and for each a check with a known answer.

**Check on languages.** Eight texts from `data/period` of 24,000 words each (a Latin medical treatise, an Italian herbal, Middle English surgery, a German herbal, an Old Czech bible, a Hungarian codex, a Hebrew commentary, an Arabic medical treatise) in five forms:

- **as written**: function words are there, that is the known answer;
- **merged**: short words (up to three letters) stuck to the next word with the shares that the pieces of the manuscript have, so that 18% of the written words are merged, as in the manuscript;
- **merged and cut by a rule**: the rule sees only the merged text. It returns 44 to 86% of the boundaries (Hebrew 8%), the manuscript careful cut 85% on its check; the analogy is thus coarser than the original;
- **merged and cut with the errors of the careful cut**: 85% of boundaries right, 1.8% of whole words cut wrongly. That is exactly the same damage by construction;
- **not merged, only cut**: nothing was merged, the cut here makes two words of one (`et+iam`, `de+inde`, `s+i`, `je+ho`). It shows what the cut produces by itself from the interior of words.

## Table of the claims of the synthesis

Columns: as written / after the careful cut / after the loose cut / check. The claims are ordered by sections of the [synthesis](SYNTEZA.md); for each it is stated whether the cut could change it.

| claim of the synthesis | could the cut change it? | as written | carefully | loosely | check | does it hold? |
|---|---|---|---|---|---|---|
| Five classes by shape; the share of B words in class P (bits) | yes, the cut makes the pieces independent | 11.4% | 26.5% | 25.2% | a description, it has no check | classes hold, the weights shifted |
| The residual group of words in `l-`, `r-` before a core (`lchedy`, `lkain`; in the synthesis "undecided") | yes | 17.6% of words outside the five classes | 5.3% | 5.0% | — | **decided: it is a cut-off piece** |
| `chol daiin` for hand 1 is a seam `-l` → `d-`, not word order (P9) | little, hand 1 has the cut for 13% of words | `chol` before / after `daiin` 21 / 5; a word in `-l` 90 / 47 (shuffled 58 / 50) | 25 / 7; 99 / 65 (70 / 67) | 24 / 10; 99 / 75 (80 / 80) | shuffling in a fifth of lines | holds, the tendency weakens |
| A label has the shape of a word with nothing after it (P10) | yes, the cut divides labels too | `-y`: label / end of a line / inside 27 / 26 / 11%; `o-` 63 / 29 / 22% | 24 / 30 / 10%; 69 / 27 / 21% | 25 / 30 / 9%; 66 / 26 / 20% | — ; of one-word labels 54 of 99 remain | holds |
| Word classes do not spread differently over pages (P11) | little | 0.93 / 0.93 / 0.90 | 0.94 / 0.93 / 0.90 | 0.93 / 0.95 / 0.90 | random placement 1.03 | holds (the test sees only a strong signal) |
| The ending does not sort a word into a class: similarity of the surrounding left / right (P12), B | yes, the cut cuts endings off | 1.10 / 1.47 (shuffled 1.03 / 1.04) | 1.07 / 1.39 (1.00 / 0.98) | 1.10 / 1.40 (1.01 / 1.00) | languages on the left 1.20 to 2.08, after merging and cutting 1.13 to 2.22; planted signal 1.09 to 1.20 | **holds** |
| the same with a fixed beginning of the word, left, B | yes | 0.98 (0.96) | 0.88 (0.93) | 0.84 (0.88) | languages 1.28 to 2.74 (Hebrew 0.95) | holds |
| The beginning of a word does not sort a word into a class (new mirror test): similarity of the surrounding on the right, B | yes | 1.01 (0.97) | 1.02 (1.00) | 1.00 (0.98) | languages 1.24 to 1.94 | holds |
| `-edy` in B is not the stuck `d` from A (P13): sum of free and stuck `d`, last fifth of pages / first | yes, the loose cut divides `che dar` | 1.91 | 1.58 | 1.59 | at the same sum 0.92 to 1.09 | holds, weaker |
| In the recipes a word does not stick to a paragraph (P14) | little | 391 against 384 ± 19 | 449 against 440 ± 18 | 461 against 473 ± 19 | Latin herbal 1,318 against 854; a word planted in a quarter of paragraphs +3.0 / +4.8 / +3.9 deviations | holds |
| Words do not link to each other: gain of the best twenty classes (`class_search.py`), B | **yes** | 0.046 | 0.193 | 0.249 | see the next row | **changed**, see the section on order |
| Order of classes above the seam, thousandths of a bit (new measure, only among frequent words), B | yes | 58 (cleaned) | 93 | 112 | languages 334 to 759; after merging and cutting 380 to 703; shuffled line 0 | holds: a quarter of the weakest language |
| of which the order of whole written words | no | 58 | 49 | 50 | languages after merging and cutting 277 to 648 | **unchanged** |
| Classes of every other word (`hidden_class.py`), hands 1 / 2 / 3, thousandths of a bit | yes | −4.0 / 5.6 / −0.4 | 2.4 / 13.5 / 7.4 | 2.8 / 6.6 / 6.0 | the method does not find a planted text | says nothing, neither before the cut nor after it |
| Endings do not have silent directions like a letter cipher (`stable_classes.py`), B | little | 6 of 15 | 8 of 15 | 7 of 15 | — | holds |
| There are few parallel places: places of weight at least 24, text / shuffled pages | yes | 73 / 23 | 52 / 27 | 60 / 19 | shuffled pages of the same form | holds, after the cut there are not more of them |
| … and they are not literal: matching words literally identical | yes | 53% (shuffled 50%) | 63% (59%) | 65% (64%) | — | holds: the increase is had by the shuffled text too |

## Word classes

**Classes by shape.** After the cut the five classes of the synthesis do not fall apart, only the weight flows over. Class P (a bare ending or one sign) has in form B 26.5% of words instead of 11.4%: `ol` 1,416 times, `l` 1,236 times, `ain` 1,088 times, `ar` 658 times, `or` 594 times, `al` 562 times, `r` 390 times. Words that belonged to no class (`lchedy` 155 times, `lkain` 87 times, `olkain`, `olchedy`) almost vanish: from 17.6% to 5.3%. The row of the synthesis "`l-`, `r-` before a core: undecided" thereby gets an answer. Classes K, C, X and D hardly move (K 39.0 → 35.5%, C 22.3 → 23.0%, D 5.5 → 6.4%).

**Classes by surrounding.** A search for twenty classes in which neighbours know the most about each other gives after the careful cut five classes almost purely from pieces: `ar al am air`, `l qol sol`, `ol`, `or r s`, `ain oin`. Before the cut there were three (`or ar s r`, `ol l y`, `ain air`). So pieces made a class by surrounding even before; the cut enlarged it.

How much the found classes follow the classes of shape (0 nothing, 1 the same division):

| form B | real text | search on a text where only the seam remained | search on a shuffled line |
|---|---|---|---|
| as written | 0.54 | 0.50 and 0.51 | 0.41 and 0.43 |
| carefully | 0.73 | 0.66 and 0.67 | 0.39 and 0.43 |
| loosely | 0.70 | 0.65 and 0.67 | 0.38 and 0.45 |

The agreement rose after the cut, but it rises almost as much on a text where words are rearranged so that only the seam remained. **Classes by surrounding are to a large extent classes by the first and last sign.** And even a shuffled line, where there is no surrounding, gives 0.4: the measure is coarse, only the difference is read.

Do the same words fall together before the cut and after it? The agreement of two divisions between the cleaned and the carefully split text is 0.25. But two searches on the same text with a different random start agree only at 0.22 to 0.45 as well. So the search itself is so unstable that "the same words together" can be neither confirmed nor refuted by this tool. **Weak.**

**Do pieces behave as function words of a language?** Four features of a function word, beside short words of languages:

| | pieces, B as written | pieces, B carefully | short words of languages, as written | languages merged and cut with cut errors | languages not merged, only cut |
|---|---|---|---|---|---|
| share of words | 10.5% | 25.7% | 23 to 47% | 21 to 44% | 25 to 57% |
| two side by side, against the shuffled line | 1.43 | 1.06 | 0.61 to 0.97 | 0.64 to 0.97 | 0.77 to 1.03 |
| what it says about the class of the next word above the seam (bits per pair) | +0.085 | +0.093 | +0.16 to +0.53 | +0.17 to +0.47 | +0.17 to +0.40 |
| what it says about the class of the word before it above the seam | +0.071 | +0.049 | +0.10 to +0.30 | +0.12 to +0.28 | +0.12 to +0.28 |

Pieces are frequent and short like function words. But about the next word they say about half of what short words do in the weakest of the eight languages (Arabic 0.16, Czech 0.18), and a fifth of what they do in the strongest. And they do not stand "between words": two pieces side by side are as frequent as in a shuffled line (`l r ar`, `or ar al ol` on the examples above), whereas short words of languages mostly avoid each other. The check passed: the same damage as for the manuscript does not erase the function words of languages (the fourth column is almost the same as the third). At the same time, however, the last column is no different either, so **this measure does not distinguish a function word from a piece of a word that the cut made independent.** Words of class D (`dain`, `dar`, `dal`, `dy`) say nothing about the next word above the seam (−0.024 after the cut, −0.032 before it).

## Order

The measure: how much the class of a word says about the class of the next word on the half of the text on which the classes were not searched. Beside it four shufflings. The decisive one is the one that keeps the seam (the words of a page are swapped only between places with the same first and last sign); what is above it is the order above the seam. Thousandths of a bit, only among frequent words:

| text | shuffled line | seam only | real text | above the seam | of which the order of whole written words |
|---|---|---|---|---|---|
| B as written | 88 | 252 | 327 | +75 | +75 |
| B cleaned | 88 | 253 | 311 | +58 | +58 |
| **B carefully** | 53 | 363 | 456 | **+93** | +49 |
| B loosely | 54 | 404 | 515 | +112 | +50 |
| A cleaned | 223 | 283 | 322 | +39 | +39 |
| A carefully | 126 | 286 | 338 | +52 | +37 |
| A loosely | 127 | 318 | 373 | +55 | +10 |
| eight languages, as written | 89 to 329 | 390 to 772 | 734 to 1,267 | +334 to +759 | the same |
| languages merged | | | | +179 to +759 | |
| languages merged and cut by a rule | | | | +325 to +701 | +237 to +665 |
| languages merged and cut with cut errors | | | | +380 to +703 | +277 to +648 |
| languages not merged, only cut | | | | +254 to +592 | +35 to +579 |

The last column is the same against a shuffling that swaps whole written words together with their cut: what remains above it is the order of written words, not the interior of a word that the cut opened.

What follows from the table:

1. **The cut raised the order, but only a little.** In form B from 58 to 93 thousandths of a bit (loose cut 112). The weakest language has 334, and when damaged in the same way as the manuscript, 380. The manuscript after the cut has a quarter.
2. **The whole increase is inside written words.** The order of whole written words is 49 to 50 thousandths after the cut, 58 before it. The cut between written words uncovered nothing. Counted also the second way, only over pairs of neighbours across a written gap (all words, not only frequent): 40 before the cut, 46 and 43 after it.
3. **Languages bear the same damage.** Merging lowers the order for some languages (Hebrew from 455 to 179), for others hardly; the cut returns it almost entirely (380 to 703 against 334 to 759). If the manuscript were a language with merged function words, the cut should show hundreds of thousandths of a bit. It showed 35.
4. **The binding after the cut is not the seam in another disguise.** It is above the shuffling that keeps the seam. It is a relation between a piece and the word it was cut from, deeper than the first sign: after an `ol` cut off, the remainder starts with a gallows in 48% of cases and with `ch` in 25%; after `ar` the remainder is a piece again in 79%.

The old test of searching classes (`class_search.py`) shows the same more coarsely: gain 0.046 → 0.193 → 0.249 bits per word in B and −0.009 → 0.011 → 0.043 in A. That one, however, does not subtract the seam.

One thing changed numerically in the table of claims and belongs here: what the ending of a word says about the ending of the word before it when the beginning of the word is known (P12, measure in bits). Before the cut 54 thousandths above shuffling, after the careful cut 116, after the loose one 129; languages have 36 to 190. But when I rearrange the written words and leave the cut, 89 of 116 remain (loose 102 of 129). So it is again the interior of a written word, not the neighbours.

## Ending and beginning

Test P12: do words with the same ending and a different core have a similar surrounding? In a language mainly on the left (what stands before a word determines its kind). In the manuscript mainly on the right, which is the seam.

After the cut the picture did not change. In form B the similarity on the left is 1.07 against 1.00 in the shuffled text and on the right 1.39 against 0.98. When I rearrange the written words and leave the cut, on the left 0.99 remains, that is nothing, and on the right 1.32. Eight languages have on the left 1.20 to 2.08 and after merging and cutting 1.13 to 2.22. With a fixed beginning of the word the manuscript has on the left 0.88 (shuffled 0.93), languages 1.28 to 2.74.

**Form A has a small signal on the left,** which grows slightly with the cut: 1.13 → 1.20 → 1.22 against 1.06 to 1.08 in the shuffled text, that is three to four deviations. It is at the level of the two weakest languages (Hebrew 1.20 against 1.07, Arabic 1.33 against 1.15), for which "the last two letters" hardly capture the ending. With a fixed beginning of the word nothing remains of it (0.92 against 0.94) and on rearranged written words 1.11 remains. **Weak; I do not consider it a class,** but it is the only place where something moved toward a language with the cut.

**The beginning of a word** (the new mirror test: the same beginning, a different core). Here the seam is on the left, so the right side would reveal a class. In form B on the right 1.01 → 1.02 → 1.00 against 0.97 to 1.00; languages 1.24 to 1.94. The beginning does not sort a word into a class, neither before the cut nor after it. With a fixed end of the word something jumps on the right after the cut (1.29 against 0.82), but on rearranged written words there is even more of it (1.63), so it is the cut that does it.

## Parallel places

**Are more of them found after the cut?** No. The same search as in the [parallel places](PARALELY.md) on four forms, always against shuffled pages of the same form (the form "as written" gives into the number the table from `PARALELY.md`):

| weight at least | 20 | 24 | 28 |
|---|---|---|---|
| as written: text / shuffled | 213 / 133 | 73 / 23 | 14 / 1 |
| carefully | 206 / 119 | 52 / 27 | 14 / 3 |
| loosely | 190 / 97 | 60 / 19 | 13 / 3 |

Literally identical words among the matching ones are more numerous after the cut (53 → 63 → 65%), but they equally increase in shuffled pages (50 → 59 → 64%); a smaller vocabulary does it. The weights between forms are not entirely comparable (a rare long word falls apart with the cut into two more common ones), so I read only the ratio to the shuffled text, and that does not grow.

**Merged here, separate there: this cannot be measured in the parallels.** Among 332 places with weight at least 18 there is a single case where one member has `XY` and the other `X Y`: `ykaiin` (f58v.11) against `y kaiin` (f23r.3), and even that in a weak place; a random pairing of members gives 0.5 ± 0.7. So I cannot give twelve examples, there are none. But that zero means nothing. When I artificially cut one member in 129 places (131 words), the search found not a single case among them and lost 82 places entirely: a merged word is rare and it is precisely what the search finds a place by. **The test has no power; from the parallels nothing follows about "merged, not long".**

**The same across the whole text: a coin toss.** I took every pair piece + word that meets in the text at least five times, whether merged (the cut divides it) or separately (it stands as two neighbouring words). If merging is a habit in writing gaps that does not look at the pair, the number of merged occurrences of a pair is a coin toss with the share of its piece. Variance 1 means a coin; "one way" is the share of pairs always merged or always separate.

| text | pairs | places | variance (coin 1.0) | one way (coin) | variance when the share is taken by the piece and the first sign of the next word |
|---|---|---|---|---|---|
| **B carefully** | 268 | 3,605 | **2.05** | 25% (20%) | 1.08 |
| B loosely | 294 | 3,999 | 2.35 | 30% (24%) | 1.07 |
| A carefully | 78 | 673 | 0.90 | 30% (31%) | 0.33 |
| A loosely | 91 | 855 | 1.98 | 38% (33%) | 0.35 |
| languages merged by a coin and cut with cut errors | | | 0.81 to 2.90 | 17 to 49% (10 to 50%) | 0.11 to 1.39 |
| languages merged by a habit that looks at the first letter of the next word | | | 1.71 to 5.62 | | 0.12 to 2.04 |
| languages not merged, only cut (`XY` is a word of its own there) | | | **5.63 to 32.5** | **75 to 97%** | 4.45 to 34.5 |

The manuscript lies between "merged by a coin" and "merged by a habit by the next sign" and far from the third row. If `olkeedy` were a long word of its own and not `ol` + `keedy`, pairs would almost always stand one way, like `et+iam` in Latin. They do not: `l` + `chedy` 115 times merged and 11 times separately, `ol` + `chedy` 45 / 25, `ol` + `shedy` 24 / 29, `or` + `aiin` 25 / 49, `ar` + `aiin` 9 / 27, `r` + `aiin` 59 / 18. And when the share is taken also by the first sign of the next word, the variance is 1.08, that is a coin: **what remains above the coin is a habit that looks at the next sign.** That is direct evidence for "merged, not long", for pairs that return. The exceptions are visible too: `ched` + `aiin` 40 times merged and never separately, `s` + `aiin` never merged and 35 times separately.

A second view of the same (whether after a piece written separately follows the same kind of word as after a piece cut off) came out in the same direction, but weaker: the difference in form B is 69 thousandths of a bit, languages merged by a coin have 18 to 91, merged by a habit 72 to 164, only cut 49 to 239. The ranges overlap; that test would not decide by itself.

## What the cut cannot decide

1. **Whether a piece is a word.** The cut makes a class from pieces and a binding of a piece to the remainder out of anything that has a regularity inside words. The check "not merged, only cut" language shows it: cut-off beginnings of real words (`de+inde`, `je+ho`) come out in the measure "what it says about the next word" the same as real function words. That the manuscript pieces are merged and not a part of a long word is said only by the coin test, and that speaks only about pairs seen at least five times (268 pairs in 3,605 places in B). About a word merged once it says nothing.
2. **Whether the binding piece → remainder is syntax or orthography.** It is above the seam of the first sign, but that is all. It is equally well a rule of what is written together with what (a seam two signs deeper, `docs/FACTS.md` D15 and "How deep the seam reaches" in `EXPERIMENTY.md`), as a relation of word to word. Against syntax speak the size (half of the weakest language) and the fact that pieces stand side by side without restriction.
3. **Which boundary the cut missed.** The careful cut returns 85% of boundaries; the rest are merged words that look like one. The check with languages cut with the same error rate shows that this does not change the result (the order returns almost entirely), but only under the assumption that the manuscript is merged the way the cut models it: piece + neighbouring word.
4. **The search for classes is unstable.** Two searches agree at 0.2 to 0.45. What is said above about classes stands on differences against shuffling at the same classes, not on which words ended up together.
5. **Measures that failed the check remain without power even after the cut:** classes of every other word (`hidden_class.py`; after the cut moreover "every other" often means former neighbours, so the seam leaks into the measure) and the share of pieces in classes of their own (it comes out 94%, but even a search on a shuffled line gives 80%).

## Verdict

**"Morphology yes, syntax no" holds even after the cut,** careful and loose.

- The ending does not sort a word into a class and the beginning does not either. Languages continue to show it after the same damage.
- The order of classes above the seam is among frequent words 93 thousandths of a bit against 334 to 759 in languages as written and 380 to 703 after the same damage. Over all words it is 75 against 93 to 333, and Hebrew with Arabic cut by a rule have 41 and 72. So the manuscript is below six languages out of eight, not below all (fifth review). The order of whole written words did not change with the cut (58 → 49).
- A noun cannot be told from a verb still: K and C take after the cut the same endings as before it, only a part of those endings now stands separately.

**What the grammar could catch hold of, and why it is not enough.** After the cut there is in the text a layer of short pieces, a quarter of the words, with classes of their own by surrounding and with a binding to the word after them. Outwardly it looks like prepositions or articles. Three things do not fit: the binding is half of the weakest language; pieces chain (`l r ar`, `or ar al ol`), which prepositions and articles do not do; and which piece stands before which word is to a large extent governed by the sign with which the word starts. The most economical reading is that pieces are parts of the spelling of a word, sometimes written separately, as the synthesis said about class P, only there are twice as many of them as was visible.

What is new, but weaker than what stood here: **a merged shape is not a word with a frequency of its own.** The synthesis claimed from examples (`otar am` = `otaram`) that merging is a habit in writing gaps. The coin test distinguishes the manuscript from long words of a language, but not two words without a gap from one word with a freely combining beginning: the manuscript with shuffled words and a preserved seam comes out almost the same (fifth review, P48).

## What I verified and what I infer

**Verified by computation with a check:** the table of claims (old tests on four forms, the form "as written" identical with the original printouts to the sign); the order of classes above the seam against four shufflings and eight languages in five forms; ending and beginning; the number of parallels; the coin test.

**I infer:** that the binding piece → remainder is orthography, not syntax (from the size and from chaining, not from a test that would distinguish it); that the small signal on the left in form A is not a class.

**Could not be done:** to count in the parallels the cases "merged here, separate there" (the search is blind to them); to run `class_seam.py` on the split text (it straightens the gaps itself by a vote of the surrounding signs, which undoes the cut; `cut_classes.py` replaces it); to verify the stored numbers of `hidden_class.py` and `stable_classes.py` (the printouts in `data/` are not there; the form "as written" reads the same text). The analogous cutting rule for languages is weaker than the manuscript one (44 to 86% of boundaries, Hebrew 8%), so beside it stands the form with the error rate given directly. Only front pieces are merged; the manuscript sticks the back ones too (`-aiin`, `-dy`).

## What I found in the original scripts

- `scripts/archive/analysis/grammar_tests.py`, function `spread` (T7): the condition `elif not core` never holds, because `word_parts.parts` returns `"-"` for an empty core. The class "no core" is never printed and words without a core fall into "the rest". The verdict P11 is not changed by this (the three printed classes came out the same), but class D and P are missing in the test.
- `docs/FACTS.md` P12 states "binding ending → ending of the previous word B about 35 thousandths of a bit". The script gives 278 against 224, that is 54 (column "prev ending | start"). One of the numbers is from another run or another column; it would be worth comparing.
- `scripts/archive/analysis/class_seam.py` and `scripts/archive/unglued.py` (`depth`) call `order_beyond_seam.respace`, which rewrites the gaps by a vote of the surrounding signs. On a split text that partly undoes the cut; `unglued.py` knows it and works around it, `class_seam.py` does not.
- `scripts/archive/analysis/parallels.py` is not wrong, but it is blind to merged words (see above); the sentence "copying with variation it is not" in `PARALELY.md` does not stand on this, it stands on planted copied series.

## Proposed changes of sentences

I touched none of the documents.

**`docs/gramatika/SYNTEZA.md`**

- Table 1.1, the row "`l-`, `r-` before a core … undecided" → "a cut-off piece `l`, `r`, `ol` of the previous spelling, written together with the next word; after splitting the merged words a third of such words remains (17.6 → 5.3% of words of B) (`docs/gramatika/po_rezu.md`)".
- Section 2, class P: after the first paragraph add "After splitting the merged words, bits are a quarter of all words of B (26.5% instead of 11.4%). That they are merged and not part of a longer word is measured: the same pair piece + word stands merged and separately almost as in a coin toss (variance 2.05; real long words 5.6 to 32)."
- Appendix, after the last paragraph: "**After splitting the merged words** (`docs/gramatika/po_rezu.md`) the verdict does not change. T1, T2, T4, T5, T6 and T7 came out the same on the carefully and loosely split text. The order of classes above the seam rose from 58 to 93 thousandths of a bit, entirely inside written words (piece → remainder); eight languages have 334 to 759 and after the same damage 380 to 703."

**`docs/archiv/KARTA_2026-10-29.md`**, "What is excluded"

- "**Grammar of a language:** morphology yes, syntax no; a noun cannot be told from a verb, the ending does not sort a word into a class." → "**Grammar of a language:** morphology yes, syntax no; a noun cannot be told from a verb, neither the ending nor the beginning sorts a word into a class. It holds also [after splitting the merged words](docs/gramatika/po_rezu.md): the order of classes above the seam is a quarter of the weakest of eight languages and among whole written words it did not change with the cut."
- Sentence 1 ("After splitting the merged words the binding of a short piece to the word after it is visible in form B (0.033 bits, texts at least 0.020)") compares a split manuscript with unsplit texts. I propose: "… the binding of a short piece to the word after it. Measured the same way on the manuscript and on languages merged and split in the same way, it is a quarter of what the weakest language has (93 against 380 thousandths of a bit above the seam); among full words it stays what it was."

**`HYPOTHESES.md`**

- "**A grammar will not come out of this.** The ending does not sort a word into a class, no group of words has a place of its own or forms of its own" → add "… and this holds even after splitting the merged words (`docs/gramatika/po_rezu.md`). Short pieces after the cut form a class of their own and bind to the word after them, but half as strongly as short words of the weakest language, and they chain."

**`PROPERTIES.md`**

- The paragraph "Splitting the merged words shifts that contradiction, but does not abolish it": after the sentence "Linkage in form B is no longer zero, but it is made only by cut-off short pieces; whole words still do not link to each other." add "Eight languages merged and split in the same way keep their order (380 to 703 thousandths of a bit above the seam against 93 in the manuscript), so merging itself does not hide the linkage of a language."
- For the merged words (the section on gaps): "Merging is a habit in writing gaps, not long words: the pair piece + word stands merged and separately almost as in a coin toss and what remains above the coin is explained by the first sign of the next word."

## Proposed rows for `docs/FACTS.md`

The codes will be assigned by the main session.

| fact | numbers | check / script |
|---|---|---|
| The verdicts of the grammar (P9 to P14) hold also after splitting the merged words | as written / carefully / loosely: `chol` before and after `daiin` 21 and 5 / 25 and 7 / 24 and 10; similarity of the surrounding at the same ending on the left B 1.10 / 1.07 / 1.10 (shuffled 1.03 / 1.00 / 1.01); sum of `d` last / first fifth 1.91 / 1.58 / 1.59; words bound to a paragraph 391 against 384 / 449 against 440 / 461 against 473 | `cut_grammar_tests.py`; the form "as written" identical with the original printouts to the sign; languages on the left 1.20 to 2.08, after merging and cutting 1.13 to 2.22 (`cut_endings.py`) |
| The beginning of a word does not sort a word into a class | similarity of the surrounding on the right at the same beginning, B: 1.01 / 1.02 / 1.00 (shuffled 0.97 to 1.00), A 1.02 / 1.01 / 0.97 | eight languages 1.24 to 1.94; `cut_endings.py` |
| After the cut the order of classes above the seam rises, but only inside written words, and remains a quarter of the weakest language | thousandths of a bit among frequent words, B: 58 (cleaned) → 93 → 112; order of whole written words 58 → 49 → 50; A 39 → 52 → 55 | eight languages 334 to 759, merged 179 to 759, merged and cut with the errors of the careful cut 380 to 703; shuffled line 0; `cut_classes.py`; classes searched on half of the text, the search is unstable (agreement of two runs 0.2 to 0.45) |
| Short pieces are after the cut a quarter of the words and form classes of their own by surrounding; about the next word they say half of what short words of the weakest language do | class P in B 11.4 → 26.5% of words, words outside the five classes 17.6 → 5.3%; five of the twenty found classes from pieces (before the cut three); piece → class of the next word above the seam 0.093 bits per pair (before the cut 0.085), languages 0.16 to 0.53; two pieces side by side 1.06 times against the shuffled line, languages 0.61 to 0.97 | `cut_classes.py`, `cut_texts.py`; the measure does not distinguish a function word from a piece of a word made independent by the cut (language not merged, only cut: 0.17 to 0.40) |
| Merging is a habit in writing gaps, not long words | pairs piece + word seen at least five times, B carefully: 268 pairs, 3,605 places, variance of merged occurrences against a coin 2.05 (loosely 2.35; A 0.90 and 1.98), always one way 25% (coin 20%); with the share by the first sign of the next word 1.08 | languages merged by a coin 0.81 to 2.90, merged by a habit by the first letter 1.71 to 5.62, not merged and only cut 5.63 to 32.5 and 75 to 97% one way; `cut_parallels.py`; says nothing about words merged once |
| After the cut parallel places do not increase | weight at least 24, text / shuffled pages: 73 / 23 → 52 / 27 → 60 / 19; literally identical words 53 → 63 → 65% (shuffled 50 → 59 → 64%) | `cut_parallels.py`; the cases "merged here, separate there" in the parallels cannot be counted: of 131 planted searches it found none |

## Files

- `scripts/archive/cut_texts.py`, `data/results/2026-10-05_cut_texts/cut_texts_run.txt`: four forms of the manuscript, classes of shape, languages merged and cut, shuffling; how many boundaries the rules return on languages.
- `scripts/archive/analysis/cut_grammar_tests.py`, `data/results/2026-10-05_cut_grammar_tests/cut_grammar_tests_run.txt`: old tests on four forms.
- `scripts/archive/analysis/cut_classes.py`, `data/results/2026-10-05_cut_classes/cut_classes_run.txt`: classes, order, pieces as function words, a piece separately against a piece cut off.
- `scripts/archive/analysis/cut_endings.py`, `data/results/2026-10-05_cut_endings/cut_endings_run.txt`: ending and beginning, manuscript and languages.
- `scripts/archive/analysis/cut_parallels.py`, `data/results/2026-10-05_cut_parallels/cut_parallels_run.txt`: parallels after the cut, planted check, coin test.
- `data/cut_cache/`: stored intermediate results (an interrupted run continues where it ended; by deleting a file the block is computed again).
