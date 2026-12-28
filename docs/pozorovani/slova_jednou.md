# What words written once are

*5 Oct 2026. RemoteFox's question: the words that the manuscript writes only once are the main reason why the project rejects machines with a finite stock of words. Are those words what they look like? Script `scripts/archive/analysis/words_once.py`, printout `data/results/2026-10-05_words_once/words_once_run.txt`, the list of all 1,215 words with place and decomposition `data/results/2026-10-05_words_once/words_once.tsv`, crops from the scans `images/jednou/`.*

> !! **Corrected after an independent review ([review](recenze_2026-10-06_b.md)).** The main sentence of this document, "most words written once arise from the writing of spaces, not from the vocabulary", does not hold as it was written, and the number "41 to 42% after division to the end" is neither a property of the manuscript nor a target for a machine. (1) The same number is given by a text in which the signs of each word are shuffled (38.0 and 41.3%), and by the words of the pattern alone without any division (42.8%). (2) That four corpora come out the same follows from the construction of the cut. (3) The cut takes every word outside the pattern to be fused, so the decrease is its assumption, not a result: an analogous cut lowers the share also in texts of languages where no word once arose from spaces (from 52 to 64% to 37 to 49%). (4) The stock of 574 pieces is not the words of a list but parts of words; a list of whole written words gives 0% of words once, so the reason against machines with whole words does not fall. What stands: 83% of words written once do not fit the pattern of a single word (2,696 of 3,262); a finite set of parts with gluing gives in the written text 70 to 80% of words once (manuscript 66%), so that share does not exclude a machine that composes written words from parts. How much of the share is made by the writing of spaces is not decided: 41 to 63% depending on the cut. The "In brief" points are corrected; at each section below it is stated whether its conclusion holds after the review.

> !! **Re-measured the same day in the evening ([extreme corpora](krajni_korpusy.md), `docs/FACTS.md` A45 to A47).** Division to the end is not a form of the text against which one can measure: a check by all 36 measures confirmed that after it the vocabulary of the manuscript comes out the same as the vocabulary of four texts without words (44.8% of words once against 42.5 to 45.5%). Machines were instead measured in forms that have a check, and discs and lists did not come close to the manuscript: the discs M7 have 11% of words once, the word list S1 27 to 39%, the manuscript 54 to 66%; in range are 1 / 2 / 1 / 0 / 4 machines of 73. When, however, the text of a machine is glued by the habit of the manuscript, all 73 machines exceed the manuscript, and so does the check from shuffled letters (from 3.0 to 76.6%): once fusing is allowed, the share of words once distinguishes nothing. The narrower sentence of the review thus holds from both sides. The column "divided only into words that stand also alone" from the section [What remains](#what-remains-the-number-for-a-machine) has been since the same day a form of the text in the measurement system ([corpora](../distributed/korpusy/korpusy.md#split-into-standalone-words)). A review of the recomputation did not take place.

## In brief

- **How many words written once arise from the writing of spaces is not decided.** When every word that does not fit the [word pattern](../../PROPERTIES.md) is divided into words of the pattern to the end, 619 to 628 words written once remain in the whole paragraph text instead of 1,215 to 3,590 and the share of distinct words falls from 53 to 66% to 37 to 39%. That decrease, however, is made by the cut by definition: it takes every word outside the pattern to be fused. The same share after the cut is given by a text with shuffled signs, and that it comes out the same in all four corpora follows from the construction. What is certain is that 83% of the words written once do not fit the pattern of a single word (2,696 of 3,262); whether they are fused, or long words that the pattern does not know, does not follow from the cut. A cut that has its own check (careful) leaves the share at 63%.
- **It is not a number for a machine.** On the first 20,000 pieces of form B (15,629 written words) 400 to 427 words written once remain, that is 41 to 42% of about a thousand distinct pieces and 2.0 to 2.1% of all pieces, in all four corpora. The same is given by the manuscript with signs shuffled inside words (372 and 414 words once, 38.0 and 41.3%). A machine that wrote random strings of signs would fulfill that number after the cut. Machines are therefore compared on the written text and since the evening of 5 Oct in the form divided into separate words ([result](krajni_korpusy.md#words-written-once-machine-against-the-manuscript)).
- **A finite set of word parts with gluing gives the share of words once by itself; a list of whole words does not.** A text from 574 pieces, glued as often as in the manuscript, has in the cleaned corpus 70% of distinct words written once (manuscript 66%), in the freely divided one 56% (manuscript 53%); in other forms of the model 71 to 80% and 57 to 71%. But the pieces are not the words of a list: `che` stands glued in 97% of occurrences, `ch` in 96%, `l` in 89%, and 29 pieces never stand as a written word. The share of words once in the text as written therefore does not exclude a machine that composes written words from parts. A stock of 716 whole written words without gluing gives 0% and against such a machine the reason holds further. The sentence "it is excluded only by the count after division to the end: 83 words once against 619", which stood here, is by construction: the stock is defined as pieces that stand at least five times.
- **Hypothesis A (a space is missing and nothing more) holds by half.** On the scans there really is no space (23 of 30 long words without a space, 6 with a narrow one). The pieces inside are common words and in the manuscript they stand also side by side with a space. But it is not a randomly omitted space: inside a fused word the pieces follow each other differently than words across a space, and the strings are made of the shortest pieces.
- **Hypothesis B (names that the scribe did not want to divide) failed in three of four predictions.** Around a long word there are no shorter words (they are slightly longer), the same string does not return on a page more often than an ordinary triple of words, and there are fewer long fused words than chance would give, not more. One came out: in labels and at the beginning of a paragraph these words are nine times more frequent than inside a line.
- **Hypothesis C (scribal errors): plausible errors do not produce words once that fit the pattern.** Plausible form swaps give at most 325 such words of 619, even if 40% of words were faulty. The broader sentence "errors do not suffice" does not follow from the test: a word that an error throws out of the pattern is divided by the cut into common pieces and disappears from the count.
- **Hypothesis D (edges of writing) explains few words, but it shows the place.** An extra sign at the beginning of a line explains about 30 words of 618. The strings of the shortest pieces (`araral`, `lolor`, `daldalol`), however, stand in 40% as the last word of a line, where there should be 11%.
- **What remains after the division looks like rare assemblies of common parts.** 89% of the remaining words once have both a front and a back part that is written five times and more in the text. A text that draws the parts independently gives words once 36 to 37% of distinct words, the manuscript 38%. That agreement has no weight: the same share after the cut is given also by a text with shuffled signs.

## Why it matters

A machine with a finite stock of words (a disc, a table, a list) can write only the words it has. When it writes for a long time, it repeats each of its words and has few words written once. The manuscript has 53 to 65% of distinct words once, machines in the project 2 to 52%. On this number the rejection of most machines stands.

RemoteFox objected that those words need not be words. His proposal: spaces are not word boundaries but a chopping of the text into pieces of about 4.7 signs, and a long word written once is a place where the scribe did not want to chop, say a name.

## What those words look like

Text: paragraphs of the whole manuscript, the freely divided corpus (fused words divided in two, free variants merged). It has 42,401 words, 2,277 distinct, 1,215 written once. Before counting I read them. They fall into four kinds.

| kind | how many | examples |
|---|---|---|
| a string only of pieces of one or two signs | about 100 | `araral` (`ar ar al`), `lolor` (`l ol or`), `daldalol` (`dal dal ol`), `rorarol`, `larorol`, `dalaldam`, `chkaidararal` |
| a common word with a short piece or two | about 500 | `rolchedy` (`r ol chedy`), `okeeylchedy` (`okeey l chedy`), `chedykeokain`, `qolchedar`, `chorcholsal` |
| one word of the pattern, a rare assembly | 444 | `okchoy`, `ypcheey`, `qokary`, `qockhes`, `ykeeos`, `okeeesy` |
| remainder after the free cut | 174 | `chds` (from `dolchds`), `ochsy`, `dched`, `qockhod`, `ckhi` |

The first two kinds (597 words, 49%) do not fit the word pattern and can be divided entirely into three and more words of the pattern. The free cut of the corpus divides only in two, so it left them whole. They recall counting on fingers or an incantation: a few short pieces (`ol`, `or`, `ar`, `al`, `l`, `r`, `dal`, `dar`) one after another. The twelve most frequent pieces make 43% of all pieces in strings; the same pieces make 21% of the words of the text. A piece in a string has on average 2.35 signs, a word of the text 3.48.

Length by that: words once have most often 6 signs (average 5.92), all words 4 (average 3.48).

### The quick count "a string of common words" says nothing

*After the review: holds as written. The last sentence of the section introduces the cut "to the end"; its limits are in the notice at the top.*

A quick measurement before this work said that 1,110 of the 1,215 words once can be written as a string of words that are written ten times and more. I repeated the numbers and they fit (329 as two, 613 as three, 141 as four, 27 as more, 105 cannot). The check, however, showed that it is not a property of the words written once:

| group | words | can be composed of two or three common words |
|---|---|---|
| words written once | 1,215 | 78% |
| of them one word of the pattern (gluing is not possible) | 618 | 77% |
| the same words with the signs in a different order | 1,215 | 25% |
| words written two to four times | 482 | 90% |
| words written ten times and more (of the other such) | 394 | 94% |

Almost every word of the manuscript can be composed from the common words, even the most frequent ones. It says that words are a construction kit of few parts, not that words once are glued. That is why I count differently further on: a word that **does not fit the pattern** I divide into words of the pattern to the end.

## Hypothesis A: a space is missing and nothing more

*After the review: the conclusion "holds by half" stands as written. The review did not recompute the section. It points out that the planted text is entirely of words of the pattern, so the cut on it only returns what was glued; whether that changes the numbers about the seam was not tried.*

Prediction: the pieces inside a fused word relate to each other like neighboring words in the text.

**What came out for.**

- The pieces are words. 80% of the strings are only of pieces that are written ten times and more.
- Pairs of neighboring pieces from a string stand in the manuscript also with a space in 57.8% of cases. An ordinary word after the same front piece in 58.6%, a random word in 41.9%. In the planted text, where I omitted the spaces myself and the answer is known, 57.9 / 67.2 / 39.1% came out.
- There is no surplus of long fused words. Words fused of three pieces are 662 in the manuscript. If each space dropped out by itself according to the piece before it, there would be 1,103 of them; with the rule "after a fused piece one fuses less" 776.
- On the scans there really is no space (below).

**What came out against.**

- The seam inside a fused word is different from the seam across a space. After `l` across a space `ch` follows 34%, `o` 19%, `d` 13%, `k` 9%. Inside a string `k` 22%, `ch` 22%, `o` 20%. After `r` across a space `ch` 34%, `o` 25%, `a` 17%; inside `a` 40%, `o` 38%, `ch` 12%. The distance between the two distributions is 0.29 to 0.57; for neighboring words glued by me and divided by the same function 0.08 to 0.16, in the planted text 0.12 to 0.16.
- Fusing goes by both pieces, not only by the front one. A model that omits a space only by the piece before it gives words once of length 7.0 signs; the manuscript 5.9.

**Conclusion: holds by half.** It is writing without a space, but not a random omission. The scribe fuses certain short pieces with certain beginnings (`l` before `k`, `r` before `a` and `o`). That is a habit already described by the [cast corpus](odlity_korpus.md); here it can be seen that the same habit makes also long words written once.

**Limit.** The pieces are determined by my function, not by the manuscript. Words on `l-` (`lkaiin`, `lchedy`) the pattern does not know and it divides them into `l` and the remainder; `l` is therefore the most frequent "piece" (132 times). The string `qokeey l kain` is perhaps just `qokeey lkain`.

## Hypothesis B: names that the scribe did not want to divide

*To the assumption below (word length as for chopping) an independent result was added on the evening of 5 Oct: the scribe's spaces are not chopping into pieces of equal length (a model without knowledge of the script finds 85% of spaces and 68% of its boundaries are spaces; a language chopped at 4.7 signs 55 and 30%). It does not document names, though: spaces are found equally well in words drawn sign by sign (96 to 98% and 58 to 64%), so it shows a rigid shape of the word, not words of a language ([extreme corpora](krajni_korpusy.md#spaces-thrown-out-and-found-again), A47).*

*After the review: prediction 2 stands. For predictions 1 and 3 "does not hold" is by the project's rules only "weak": the planted equalization tried the strongest possible form (the shortest word of the line after 30% of long words) and not a weaker one, and the three numbers at prediction 3 (1.31, 1.38 and 1.57 times) are from one run without variance, so from the printout it cannot be told whether 1.31 differs from 1.57.*

Four predictions and an assumption.

**Assumption: is the length of words as narrow as chopping would make it?** The variance of length divided by the length: manuscript 0.36. Texts of languages (518 texts in Latin script) 0.52, nine of ten between 0.43 and 0.61. The same texts with a space placed about every 4.7 signs at an allowed place 0.17 (0.16 to 0.19). The manuscript is narrower than languages and twice as wide as chopped text. It lies in between; chopping alone it is not.

**1. Equalization: after a long word shorter words.** Does not hold. The word after a long word once (7 signs and more, 556 places) has 4.63 signs, in a shuffled line 4.50 (+2.3 deviations, thus rather longer). The word before it 4.60. The planted check (after 30% of such words the shortest word of the line) gave 4.05 and −7.3 deviations; the test would see equalization. The other words in the lines with a string are not shorter: hands 1 / 2 / 3 have 3.81 / 4.18 / 4.39 against 3.73 / 4.24 / 4.43 in the other lines. The lengths of neighboring words go together (+0.20; shuffled in the line +0.11), not against each other; in the chopped text the coupling is −0.01.

**2. They stand where names stand.** Holds.

| place | written words | carries a string written once | carries another word once |
|---|---|---|---|
| inside a piece of writing | 24,913 | 1.1% | 1.3% |
| first word of a line | 3,360 | 1.4% | 1.8% |
| first word of a paragraph | 740 | 10.0% | 3.4% |
| first word after a drawing | 731 | 0.8% | 2.6% |
| last word of a line | 4,100 | 4.1% | 2.4% |
| last word before a drawing | 715 | 2.8% | 2.8% |
| labels | 1,119 | 9.3% | 3.3% |
| rays | 341 | 5.6% | 4.7% |
| circles | 2,280 | 3.3% | 2.6% |

A piece of writing is a line or part of a line on one side of a drawing (A35). It is not the length: a word of the same length is in a label a word once two to four times more often than inside a line (6 signs 16% against 4%, 7 signs 28% against 8%, 8 signs 56% against 21%). By sections: recipes 2.3%, baths 1.3%, herbal 1.2%.

**3. A name is mentioned again.** Does not hold. Almost the same string (at most one piece different, fused or with spaces) is on the same page for 33.2% of strings, by chance according to the other pages of the hand for 25.2%, thus 1.31 times. An ordinary triple of neighboring words 1.38 times. The planted check (10% of strings written on a page once more) 1.57 times. A repetition in a tenth of cases the test would see; a rarer one not.

**4. Pieces may repeat.** Holds weakly. Two signs twice in a row (`arar`, `olol`) are had by 45 words once, all in strings; the same pieces in a different order give 26 (+8.5 deviations). The same piece twice in a row is at 2.5% of seams in strings, across a space at 0.9%. But it is the same habit by which the manuscript repeats whole words (`daiin daiin`), just without a space.

**Conclusion: in the form in which it was stated, it does not hold.** Spaces are not chopping into equal pieces, a long word nowhere "works off" shorter neighbors and does not return. Against a name speaks also the composition: a string is not a piece of ordinary text without spaces, it is of the shortest pieces. Prediction 2 remains and it is strong: something makes the words in labels and at the beginning of a paragraph more unique. The data do not distinguish whether it is a name, a heading, or a habit of writing the beginning differently (the first word of a paragraph is special also otherwise: an ornamental gallows, average length 5.08 against 4.30).

## Hypothesis C: errors of the scribe or of the transcription

*After the review: the conclusion is narrower than written below. It is counted after the cut to the end, and that swallows the faulty words: a word that an error throws out of the pattern is divided into common pieces. In the cleaned text form swaps at 40% of words add 907 words once (3,229 → 4,136) and after the cut 242 of them remain (83 → 325). The test thus says "plausible errors do not produce 619 words once that fit the pattern", not "errors do not suffice". In the written text the stock without errors already gives as many words once as the manuscript (3,229 against 3,262), so there errors cannot be separated from gluing.*

I took the 574 words that after division to the end are written five times and more, replaced all rarer words by them, glued spaces as often as the manuscript and into a given share of words planted one error. The text went through the same cut. Three tables of errors: form swaps (`a`/`o`, `o`/`y`, `r`/`s`, `r`/`n`, `l`/`r`, `s`/`d`, `m`/`r`, `m`/`l`, `k`/`p`, `ch`/`ee`, one `e` more or less), strokes (a sign doubled or omitted), an arbitrary sign changed, added or omitted.

| text | faulty words | words once after division | written twice | words once within one sign of a word of the stock |
|---|---|---|---|---|
| manuscript | | 619 | 229 | 89% |
| stock without errors | 0% | 83 | 10 | 98% |
| form swaps | 10% | 256 | 68 | 98% |
| form swaps | 40% | 325 | 139 | 97% |
| strokes | 40% | 294 | 112 | 97% |
| arbitrary sign | 20% | 508 | 156 | 99% |
| arbitrary sign | 40% | 672 | 206 | 99% |

**Conclusion: errors are not the main source.** Swaps that make sense on the page saturate at a half (325 of 619), because the swapped word is often again a word of the stock. The count of the manuscript is given only by an arbitrary change of a sign in every third word; that is no longer an error, it is a way in which words arise. And the manuscript has 11% of words once farther than one sign from the stock, a text with errors 1%.

**Limit.** An individual word once may be an error and the test cannot tell. A share of errors around 2 to 5% adds according to the table of errors 65 to 200 words once and nothing in the data excludes it.

## Hypothesis D: edges of writing

*After the review: stands as written, as a reading; the review did not check the section by computation.*

**An extra sign at the beginning.** The layer `letters` already takes off the sign before the first word of a line and a paragraph when the remainder is a common word. What remained: of the words once that are one word of the pattern, 59% begin with `y`, `d`, `s`, `k`, `p` at the beginning of a line (36 of 61), 70% at the beginning of a paragraph (14 of 20), 68% after a drawing (13 of 19), 31% elsewhere (131 of 421). After taking off the sign the remainder is a known word in 69 to 72% of cases everywhere the same, even inside a line. Taking it off thus proves nothing by itself; only the surplus belongs to the edge, about 30 words of 618. After a drawing the surplus is the same as at the beginning of a line, which fits A35, and the layer does not take off the sign there.

**`m` at the end.** Words once in `-m` that end a piece of writing are 20. A form in `-r` or `-l` is known for 70%; for 13 words in `-m` elsewhere for 85%. Nothing that would belong to the edge (A30 holds as it is: a swap is not proven).

**Endings `-s` and `-d`.** Among words once there are 12.5% and 8.3% of them, among all words 2.8% and 2.5%. It is not the edge (a piece of writing ends with 16% and 27% of them). Nor is it the first sign of the next word: of 65 words in `-s` before a next word the remainder and `s` + the next word give known words in 14 cases, with the previous word instead of the next in 10. After taking off `s` a word is known in 52%, with another ending (`y` 42%, `r` 35%, `l` 32%) in 83%. They are common stems with a rare ending; a rare ending on a common stem gives a word once by itself.

**Strings at the end of a line.** I saw this when reading the list and then counted it.

| words | how many | last in a line | first in a line |
|---|---|---|---|
| fused of three and more pieces, each at most 2 signs | 133 | 39.8% | 6.0% |
| other fused of three and more pieces | 556 | 24.6% | 21.8% |
| all written words | 34,390 | 11.9% | 11.9% |

Words of the same length stand last in 11.0%. Almost a half of long fused words thus stand at the edge of a line, where a quarter of words are. Strings of the shortest pieces belong to the ends of lines.

**Conclusion: the edge does not explain the words, it explains the places.** How many words would drop out if the ends of lines were read differently, I do not know: I have no rule that could be verified.

## Hypothesis E: rare assemblies of common parts

*After the review: the conclusion "holds" does not stand. That the manuscript has after the cut the same share of words once as a draw of parts (38% against 36 to 37%) says nothing: after the same cut the manuscript with signs shuffled inside words (on the first 20,000 pieces of form B 41.3 and 38.0% against 41.0%) and a text from signs drawn by the previous sign (41.7 and 42.2%) do not differ from the manuscript either. The descriptive numbers below (parts, occupied places) hold.*

A word of the pattern can be read as a front part + a number of `e` + a back part. After division to the end the text has 43,806 words, 1,624 distinct, 619 once; front parts are 69, back parts 74.

- 89% of words once have both a front and a back part that is written five times and more; 84% ten times and more.
- A word once has 4.27 places of the pattern occupied, the average word of the text 3.15.
- A text of the same length that draws the front part, the number of `e` and the back part independently with the frequencies of the manuscript has 2,416 distinct words and 894 once (37.0%). When it draws the front part separately and `e` with the back part together, 1,997 and 726 (36.3%). The manuscript 1,624 and 619 (38.1%).

**Conclusion: holds.** Words once after the division are what comes out when common parts are composed freely: longer and rarer assemblies. The manuscript composes them somewhat less freely than a draw (it has fewer distinct words), the share of words once the same.

## What is visible on the scans

*After the review: the counts stand, but they show only that the transcription reads spaces faithfully. They do not say that a word is fused: a long word of a language is without a space too. The judging was blind only by half (the crop carries a number instead of a name, but the script on it is legible and the judge was the same reader who made the crops), and it cannot be checked: of 60 crops 9 are stored and there is no table of verdicts by piece.*

For 68 pages the positions of lines on the scan are known. I chose at random 30 long words written once (7 signs and more) and 30 pairs of common neighboring words of the same total length, cut out the line around them, marked the place by estimate and judged them under numbers, without my knowing which was which.

| | without a space | narrow space | distinct space | could not tell |
|---|---|---|---|---|
| long word written once (30) | 23 | 6 | 1 | 0 |
| pair of common words (30) | 1 | 4 | 24 | 1 |

The transcription thus reads the page faithfully: where it writes one word, there is no space. A comma, by which the transcription marks an uncertain space, is read in all layers as a space (2,407 of 30,261 spaces inside lines), so fused words do not arise from it. If it were read as no space, words once in the cleaned corpus would increase from 3,262 to 4,061 and after division to the end there would be 637 instead of 619.

![chkaidararal on f115v: twelve signs without a space](../../images/jednou/chkaidararal_f115v.png)

`chkaidararal` (f115v, inside a line): one continuous word between the red marks, neighboring words have ordinary spaces.

![chedyteokain on f111r: two words written close together](../../images/jednou/chedyteokain_f111r.png)

`chedyteokain` (f111r): `chedy` and the next word touch, no space.

![dalaldam on f58r](../../images/jednou/dalaldam_f58r.png)

`dalaldam` (f58r): one of six cases with narrow spaces inside; it could also be read `dal al dam`.

![alkeedym at the end of a line, f111v](../../images/jednou/alkeedym_f111v_konec_radku.png)

`alkeedym` (f111v): the end of a line at the edge of the page, the words are compressed.

![folorarom at the beginning of a paragraph, f113v](../../images/jednou/folorarom_f113v.png)

`folorarom` (f113v): the first word of a paragraph after an asterisk, with a large gallows. Of the thirty chosen words eight stood first in a line and four of them like this.

![the pair daiin sheody on f107r](../../images/jednou/dvojice_daiin_sheody_f107r.png)

For comparison an ordinary pair `daiin sheody` (f107r) with a distinct space.

![the pair cthdy qokees on f66r](../../images/jednou/dvojice_cthdy_qokees_f66r.png)

And the only pair where I did not see a space: `cthdy qokees` (f66r). The transcription writes it as two words.

Thirty words are few for shares; it suffices for the fact that fused words are not an invention of the transcription.

## What remains: the number for a machine

> !! **After the review this section does not hold as a target for a machine.** The column "divided to the end" does not distinguish the manuscript from a text in which the signs of each word are shuffled: manuscript 990 distinct pieces and 41.0% once, shuffled signs 1,003 and 41.3% (second run 979 and 38.0%). That "almost the same comes out from all four corpora" is by construction: both the careful and the free cut are parts of the cut to the end and the cleaned and the freely divided text have after it to the word the same number of pieces (43,806). The cut to the end distinguishes only a text whose words are all from a small stock of words of the pattern (12 to 23% below) from everything else (around 40%). I leave the tables as they were; of them the middle column holds ("divided only into words that stand also alone", 45 to 58%), where the corpora do not converge, and the column "as it is".

The first 20,000 words of paragraphs of form B (the column "divided to the end" takes the first 20,000 pieces, that is the first 15,629 written words). In each column: distinct words, written once, share of distinct, share of all words.

| corpus | as it is | divided only into words that stand also alone | divided to the end |
|---|---|---|---|
| as written | 3,290 / 2,132 / 64.8% / 10.7% | 1,765 / 1,027 / 58.2% / 5.1% | 1,038 / 424 / 40.8% / 2.1% |
| cleaned | 3,058 / 1,986 / 64.9% / 9.9% | 1,574 / 897 / 57.0% / 4.5% | 989 / 409 / 41.4% / 2.0% |
| carefully divided | 1,708 / 1,071 / 62.7% / 5.4% | 1,361 / 764 / 56.1% / 3.8% | 970 / 400 / 41.2% / 2.0% |
| freely divided | 1,317 / 696 / 52.8% / 3.5% | 1,156 / 524 / 45.3% / 2.6% | 1,021 / 427 / 41.8% / 2.1% |

- **Divided to the end** was meant to be the most that fusing can explain: every word outside the pattern is divided into words of the pattern. As a limit or as a target it does not serve (the box above). Almost the same comes out from all four corpora, so the number does not depend on which cut one started with. By hands on 10,000 words: 408 / 289 / 344 words once, 45 / 46 / 43%.
- **Divided only into words that stand also alone** is a careful limit: a word outside the pattern is divided only when it is entirely of written words that are written ten times and more. Here the corpora do not converge.
- The difference between the two columns is made by words like `chekedar`, `polor`, `chypchey`, `olchep` (in form B there are 711 of them). They do not fit the pattern and their pieces (`che`, `p`, `chy`) hardly stand as words by themselves. Are they fused words, or words that the pattern does not know? From the text I cannot decide.
- An extra sign at the beginning of writing would take off about a twentieth from the number. I do not subtract it, because the rule applies equally often inside a line.

On 5 Oct it stood here that a machine should give after division to the end about 410 words once per 20,000, 41% of distinct. That does not hold: the same number is given by a text with shuffled signs. What stocks that went through the same path give (the whole text, 43,806 pieces, manuscript 619 of 1,624, 38%):

| text | distinct | once | share |
|---|---|---|---|
| stock of 574 pieces in the order of the manuscript, glued | 670 to 695 | 80 to 104 | 12 to 15% |
| the same stock drawn | 825 to 840 | 182 to 192 | 22 to 23% |
| three parts drawn independently, glued | 2,121 to 2,147 | 776 to 791 | 36 to 37% |

What follows from this table after the review. The first two rows are by construction: the stock is defined as pieces that stand at least five times and rarer ones are replaced by them, so few words once after the cut is a definition, not a measurement. The third row (36 to 37%) does not differ from the manuscript, but a text with shuffled signs does not differ from it either. What decides about machines is therefore the comparison on the written text, and there this comes out: a finite set of parts with gluing gives 70 to 80% of words once (manuscript 66%), a list of 716 whole written words without gluing 0%. A machine that composes a written word from parts thus does give the share of words once; a machine with whole words in cells does not, and the original comparison (machines 2 to 52% against 53 to 65%) holds against it further. All 73 machines have been since the evening of 5 Oct measured in forms with a check and with gluing by the habit of the manuscript; the same came out from both sides ([extreme corpora](krajni_korpusy.md#words-written-once-machine-against-the-manuscript)).

## What the data do not say

- **Whether a fused word is one word or three.** The scans say that there is no space; they do not say what the scribe meant.
- **Where the pattern ends.** The numbers "to the end" stand on the pattern from `scripts/archive/analysis/slot_rings.py`. Words on `l-` and words with `e` before a gallows (`cheky`) it takes as fused.
- **Whether the words in labels and at the beginning of a paragraph are names.** They are more unique, more the data do not say.
- **How many errors there are.** A few percent of errors hide.
- **Why strings stand at the end of a line.** Compression at the edge, filling of the line, or a different text at the end: not distinguished.
- **Whether words outside the pattern are fused or long.** The cut to the end assumes it and does not verify it; the function has no output "this is one word that the pattern does not know". A check on a text where no word once arose from spaces is missing; the review made it on 14 texts of languages with a coarse syllable pattern and the share fell there too.
- I did not run the project's machines through the cut to the end and after the review it makes no sense: the cut to the end gives for a text with shuffled signs no different number than for the manuscript, even with a check by all measures (A45). Machines went through the form divided into separate words ([extreme corpora](krajni_korpusy.md#machines)). The table above has only three simple stocks from this script.

## What was preserved of the unfinished script

The script ran after the interrupted agent and its numbers fit; I kept it. I corrected the place in the line (it counted only the edge of the line, not the drawing), the check "a space every 4.7 signs" (it took also texts in another script, where it does not know the vowels), and I renamed the classes of edges in the list of words so that they do not say more than section D can bear. I added the repetition of the quick count with checks, the reading of the uncertain space, the place of strings of short pieces and the length of words once for the planted texts.
