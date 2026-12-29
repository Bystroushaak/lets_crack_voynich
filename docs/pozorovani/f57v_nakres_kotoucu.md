# f57v read as a literal drawing of discs

> !! **Answer.** The page looks like a drawing of a disc, but as an aid for the text of the manuscript it does not work. In favour of the drawing speak the circles from one prick with conspicuously equal spacing (only 1% of random sets of radii are as regular) and the row of seventeen marks four times around, each repetition above one figure. Against speaks everything that can be measured on the content: the items "marks + word" have no rule, seven of the sixteen marks of the row hardly occur in the text of the manuscript (every letter of Latin and Italian has at least 0.8%), the empty bands are bare parchment and the inscriptions at the figures are not one word passed through four settings.

*The assignment from RemoteFox, 3 Oct 2026: is f57v a literal drawing of discs, possibly with labels or examples of what comes out of the enciphering? The measurement of the page so far as a conversion table read along a ray is in `docs/pozorovani/f57v_kotouc.md` and is not repeated here. Script `scripts/archive/analysis/f57v_device.py`, output `data/results/2026-10-03_f57v_device/f57v_device_run.txt`; run from `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/f57v_device.py > f57v_device_run.txt` (about 5 minutes). Sources: `data/f57v_prstence.tsv`, `data/f57v_polozky.tsv`, the scan `data/scans/f57v.jpg`, the drawing `images/cisla/f57v_prepis.svg`.*

Where an aid is drawn (point 6), the page does not say what letters of the input the marks carry. The alphabet of the input I supplied myself: seventeen marks are seventeen letters of the Latin alphabet in order (`A B C D E F G I L M N O P R S T U`; H left out, Q and K written C, X and Z written S, Y and J written I, V written U). The tables in the aids are thus half invented; from the page there is only the order of marks, the fourth ring and the items.

## Summary

| reading | what it predicts | what came out | verdict |
|---|---|---|---|
| 1. An item is an example "input → output", the first mark gives the beginning of the word, the last the end | the same mark in the same ring, the same beginning (end) of the word | in the 1st ring 0 of 3 repetitions of a mark (shuffled words 0.5); in the 3rd ring no mark repeats, so it cannot be measured there | does not hold where it can be measured |
| 1. The word is the input, the marks the output | the same beginning of the word, the same mark | 0 of 10 repetitions (shuffled 0.95) | does not hold |
| 1. The marks are numbers of positions in the row of seventeen | all marks of the items stand in the row; the place is related to the word | 25 of 32 marks in the row, outside it `s` three times, `a`, `g`, `sh`, `ch`; place of the first mark against the length of the word −0.12 (by chance the same or more 67%) | rather no |
| 1. Ring = a setting, the 3rd ring is the 1st turned | for some turn the beginnings of words fit | the best turn 1 of 6 items, the same as after shuffling | does not hold |
| 2. The row of seventeen is the circumference of a disc with front or back pieces of a word | marks = edge signs of pieces | 8 of 10 common marks are an edge sign of a piece; random 10 signs by frequency give 7.4 (the same or more 46%) | does not decide; the row has the signs of individual places of a word and lacks `e a i n ch sh q s` |
| 3. The empty bands are gaps between discs | a score line, prick or trace in the bands | ink 1.9 to 2.6% (bare parchment outside the circle 2.3%), no concentric trace, dots as on parchment | nothing is there |
| 3. Radii in a simple ratio | ratios near 1/2, 2/3, 3/4 | 2 of 7 within 1% (by chance 1.6); equal steps yes (fluctuation 9.5 points, by chance 22; better only 1%) | the same compass step yes, ratios no |
| 4. The fourth ring is a second disc | 17 different marks, the order of the row or a mirror | 28 signs, 16 different, `l` five times; neighbours in the order of the row 0 (shuffled 1.4), in the reversed 1 (1.4) | no |
| 5. The inscriptions are outputs of the same input in four settings | the same pattern of sign repetition, no common beginning | four different patterns; all start with `o`, which for labels of other circular pages comes out in 11 to 19% | no; the similarity is the fashion of labels |
| 7. A chain: a figure passes a word to the next, that sends on another | the same operation in every step, a cycle of length 4 | no operation in all four steps; repeated operations at the level of chance (23%); the second sign `t → p → l → t → t` is not a rule | no |
| 6. Aid 1: a disc of 17 marks against 17 letters | the text of the manuscript read back gives a distribution of letters like a language | 55% of signs and 11% of whole words are read; 12 of 17 letters; the distance of the sorted frequencies from Latin 0.32 (Latin against Italian 0.05, against uniform 0.24) | makes no sense |
| 6. Aid 2: the 2nd ring against the 4th, as it stands | a legible conversion | 17 marks give 11, 9, 6 and 6 different outputs; it reads back 20 to 43% of signs, distance from Latin 0.50 | makes no sense |
| 6. Aid 3: a table of items | writes a Latin text | in the table there are 5.8% of the letter pairs of a Latin text (Italian 9.1%); back: 4.3% of the words of the manuscript are words of the table, almost all `daiin` and `aiin` | makes no sense |

## 1. The items as examples "input → output"

There are 20 items (`data/f57v_polozky.tsv`): 12 in the first ring, 8 in the third, 15 from the transcription and 5 added from the scan.

![The unrolled rings of f57v with the items of marks and words, below them the transcription](../../images/cisla/f57v_pasy.jpg)

| ring | marks | places in the row | word | prefix / core / ending |
|---|---|---|---|---|
| 1 | `v` | 5 | `saly` | s / al / y |
| 1 | `o d` | 1 3 | `soefchees` | s / oefchees / - |
| 1 | `f o` | 9 1 | `rkedam` | - / rked / am |
| 1 | `sh` | - | `ofol` | o / f / ol |
| 1 | `s y` | - 15 | `daiir` | d / aii / r |
| 1 | `a r` | - 4 or 12 | `opaiin` | o / p / aiin |
| 1 | `d o l` | 3 1 2 | `shkeal` | - / shke / al |
| 1 | `o k` | 1 7 | `sher` | - / she / r |
| 1 | `y` | 15 | `soeos` | scan |
| 1 | `l g` | 2 - | `sos` | scan |
| 1 | `v r` | 5 4/12 | `okeey` | scan |
| 1 | `s` | - | `aiin` | scan |
| 3 | `o d` | 1 3 | `okeeod` | o / keeod / - |
| 3 | `l o` | 2 1 | `lkeeol` | - / lkee / ol |
| 3 | `s y` | - 15 | `chedaiin` | - / ched / aiin |
| 3 | `k` | 7 | `eeety` | - / eeet / y |
| 3 | `x` | 6 | `deeodal` | d / eeod / al |
| 3 | `ch` | - | `kedar` | - / ked / ar |
| 3 | `‹172›` | 17 | `daiin` | d / - / aiin |
| 3 | `v` | 5 | `daiin` | scan |

**How it is measured.** The rule "mark → piece of a word" can be checked only where the same mark stands several times. The measure: how many items the rule explains above the obvious (for each mark the count of the most frequent piece minus one). The control: the same words shuffled among the items, 20,000 times. A check with a planted signal: words built exactly by the rule (first mark → front piece, last mark → back piece) with the marks as they are on the page.

| | repetitions that can check the rule | explained | shuffled words | the same or more |
|---|---|---|---|---|
| 1st ring, first mark → first sign of the word | 3 | 0 | 0.46 | 100% |
| 1st ring, first mark → prefix | 3 | 0 | 0.67 | 100% |
| 1st ring, last mark → last sign | 2 | 0 | 0.21 | 100% |
| 1st ring, last mark → ending | 2 | 0 | 0.15 | 100% |
| 3rd ring, anything | 0 | | | |
| both rings as one setting, first mark → first sign | 7 | 0 | 0.98 | 100% |
| both rings, last mark → prefix (the best of all twelve connections) | 7 | 3 | 1.89 | 27% |
| planted rule, 1st ring, first mark | 3 | 3 | 0.23 | 0.0% |
| planted rule, 1st ring, last mark | 2 | 2 | 0.19 | 0.8% |

- **In the first ring there is no rule.** Three marks stand twice (`o` before `soefchees` and `sher`, `v` before `saly` and `okeey`, `s` before `daiir` and `aiin`) and each time a word with a different beginning follows. A planted rule would be found by the measure in the same places (3 of 3, by chance never).
- **In the third ring it cannot be measured.** Eight items, eight different marks. Any assignment is "consistent" there, because nothing repeats.
- **The other way round (the word is the input, the marks the output):** in both rings together ten pairs of words start with the same sign and none has the same first mark (by chance 0.95). `daiin` stands twice in the third ring, once after `‹172›`, once after `v`.
- **The word contains its marks:** all in 2 of 20 items (`okeeod`, `lkeeol`), by chance 1.76; at least one in 5, by chance 6.45.
- **The marks as numbers of positions:** 25 of 32 marks of the items stand in the row of seventeen; outside it are `s` three times, `a`, `g`, `sh`, `ch`. A pair never repeats within one ring, so the rule "a pair of places → a word" cannot be measured. The place of the first mark is unrelated to the length of the word (−0.12) or to the number of `e` (−0.31, by chance as strong or stronger in 29%).
- **Ring = a setting:** if the third ring were the first with the marks turned by k places, the word under mark m in the third ring would start like the word under mark m + k in the first. The best turn (k = 4) fits 1 of 6 items, the same as the average of the best turn after shuffling.
- **Three common groups:** `[o d]` gives `soefchees` and `okeeod`, `[s y]` gives `daiir` and `chedaiin`, `[v]` gives `saly` and `daiin`. Rewriting one word into the other takes 6, 3 and 3 changes and two of the rewritings have one change in common (random pairs of words from both rings 0.74; the same or more 52%).

## 2. The row of seventeen as the circumference of a disc

The row: `o l d r v x k m p ‹169› t r ‹170› ‹171› y c ‹172›`. Of this there are ten different common signs of the text (`c d k l m o p r t y`, `p` and `f` as one place, `r` in two places), six signs do not occur in the text or almost not (`v`, `x` and four rare shapes), `c` alone stands in 0.07% of signs.

The 17 most frequent front pieces: `ch qok d sh - ok o ot s qot k cth qo t yk yt y`; back pieces: `y dy aiin ol ar al or ain - l o ody r am air s os` (`docs/pozorovani/krouzky.md`).

| of the ten common marks of the row | row | 10 random signs of the alphabet, each equally probable | the same or more | 10 random signs by frequency in the text | the same or more |
|---|---|---|---|---|---|
| the first sign of some front piece | 5 (`o d k t y`) | 4.0 | 34% | 5.6 | 88% |
| the last sign of some back piece | 5 (`o l r m y`) | 2.8 | 6% | 3.9 | 23% |
| one or the other | 8 | 5.6 | 5% | 7.4 | 46% |

- **Against evenly selected signs the row is "edge" (5%), against signs selected by frequency it is not (46%).** The row has the common signs of the text and the common signs stand at the edges of pieces. It cannot be decided: the row corresponds to the pieces of a word exactly as ten common signs would.
- **What is seen more clearly is what is missing.** The row lacks `e` (11.8% of the signs of the text), `a` (8.5%), `ch` (6.7%), `i` (4.5%), `n` (3.9%), `q` (3.6%), `sh` (2.8%), `s` (1.5%). By the places of a word (`docs/pozorovani/krouzky.md`): the beginning has `o d y` and lacks `q s`; the bench has nothing; the gallows has all four `k t p f`; the number of `e`, `a` and the number of `i` it lacks; `d` it has; the final sign has `r l m` and lacks `n s`; `y` it has. So the row contains signs that stand alone in one place of a word and lacks signs that make chains (`ee`, `aiin`, `ch`, `qo`). It is an observation after looking, not a test.
- On the disc there are 55% of the signs of the text. For a disc with front pieces (`qok`, `cth`, `yk`) single signs would not suit; as a numbering of positions they could, but the page shows no connection mark ↔ piece.

**Why four times.**

| repetition | from | to | centre | head of the figure | difference | start from the diagonal |
|---|---|---|---|---|---|---|
| 1 | 308.6° | 46.3° | 357.5° | 12° | 14.5° | −6.4° |
| 2 | 46.3° | 135.2° | 90.8° | 95° | 4.2° | +1.3° |
| 3 | 135.2° | 219.9° | 177.6° | 178° | 0.4° | +0.2° |
| 4 | 219.9° | 308.6° | 264.2° | 273° | 8.8° | −5.1° |

- The repetitions start 0° to 6° from the diagonals and their centres lie 0° to 15° from the heads of the figures. So the four repetitions are laid out for the four figures, not merely written on as long as there was room.
- With the spacing of the first repetition (5.77°) the circumference would hold 62 marks, that is 3.67 repetitions. From the second repetition the scribe compressed (5.27°, 5.03°, 4.87°) so that four would fit. If it were only filling the circumference, it would be enough to write on and stop where the room runs out.
- The four repetitions are not four settings of a disc: they are almost the same (they differ only in `f`/`p` at the 9th place and `I`/`c` at the 16th), and the same scale four times sets nothing. A disc with seventeen positions has seventeen settings, not four. It fits rather "one row for each figure" (sections, hands, persons) than a mechanism.

![The row of seventeen marks on f57v in four repetitions under one another](../../images/cisla/f57v_rada_ctyrikrat.jpg)

## 3. The empty bands

I unrolled each band into a strip (0.2° per column) and subtracted the blurred background. The control is bare parchment outside the circle (radius 1200 to 1275, angles 115° to 250°). A concentric trace: in each section of 10° the darkest row of medians, from the sections the median; drawn circles measured the same way give −6 to −50 grey levels (the outer ones are pale).

| band | ink | concentric trace | share of the depth of a circle | small dots per 100,000 points | surface roughness |
|---|---|---|---|---|---|
| empty 601 to 677 | 1.90% | −2.0 | 8% | 43.8 | 7.97 |
| empty 783 to 871 | 1.96% | −2.6 | 10% | 41.7 | 7.98 |
| empty 971 to 1069 | 2.59% | −2.7 | 10% | 64.6 | 8.31 |
| bare parchment outside the circle | 2.25% | −3.5 | 13% | 41.5 | 7.78 |
| a written ring (for comparison) | 11.9 to 15.2% | | | 51 to 148 | 9.7 to 10.2 |

- **In the bands there is nothing that is not on bare parchment.** There is as much ink as outside the circle (and what is there are the tails of the gallows of the neighbouring rings and show-through from the other side of the folio). A concentric score line would show up as a trace near the depth of a circle; no band has more than the parchment outside the circle. There are slightly more dots in the outermost band (64.6), in the two inner ones the same as on parchment.
- By looking at the unrolled bands with enhanced contrast: no prick, no stroke across, no trace of a pivot or a cutout. The centre: the dot in a small ring in the middle lies 21 points from the common centre of the circles (`docs/pozorovani/f57v_kotouc.md`), so it is not the prick of a compass.
- **Radii:** 514, 601, 677, 783, 871, 971, 1069, 1180; steps 87, 76, 106, 88, 100, 98, 111 (average 95, fluctuation 12%).

| | f57v | random radii (the same range, steps of at least 60 points) | as good or better |
|---|---|---|---|
| radii within 1% of a simple fraction of the outer one (denominator 2 to 6) | 2 of 7 (601 near 1/2, 783 near 2/3) | 1.6 | 53% |
| all radii as multiples of one unit | 0.121 | 0.145 | 21% |
| equal steps (deviation from a regular ladder, points) | 9.5 | 22.2 | 1% |

- **The compass was moved by almost the same step** (about 95 points, that is one band), and written and empty bands are equally wide. That is ruling lines one step at a time, as lines for text are ruled. Simple ratios (a half, two thirds) are not above chance in it.
- For rotating discs an empty band would not be needed: discs are laid on one another and only the edge of each is visible. Equally wide gaps between all the rings correspond rather to writing on every second ruled line.

## 4. The fourth ring

Pieces: `o v l r m aiin d ‹170› c f s y l k x l r ‹171› ar o r a t l s d y dar teodar otodal sheky oteeody x s l`. There are 28 single signs (the transcription has 27, because it writes `‹171›` and `ar` together), 7 words.

- **Signs:** 16 different. `l` five times, `r` and `s` three times, `o d y x` twice, the others once. 24 of 28 stand in the row of seventeen, outside it `s` (three times) and `a`. Missing from the row are `‹169›` and `‹172›`.
- **Sections between words:** `o v l r m` (5) | `d ‹170› c f s y l k x l r ‹171›` (12) | `o r a t l s d y` (8) | `x s l` (3). The first seventeen signs have only 14 different ones, a second disc with seventeen positions would have 17.
- **Neither the order of the row nor a mirror:** the places in the row go `1 5 2 4 8 3 13 16 9 - 15 2 7 6 2 4 14 1 4 - 11 2 - 3 15 6 - 2`.

| | fourth ring | shuffled order | the same or more | a ring repeating the row (control) |
|---|---|---|---|---|
| neighbours in the order of the row | 0 | 1.43 | 100% | 27 of 27 |
| neighbours in the reversed order | 1 | 1.44 | 78% | |
| longest increasing stretch | 3 | 3.26 | 91% | 17 |
| pairs that repeat | 1 (`l r`) | 0.86 | 63% | |

The fourth ring is a stock of the same marks in an order that does not come from the row and does not itself repeat. It is not a second disc.

![The fourth ring of f57v, single marks and words](../../images/cisla/f57v_ctvrty_prstenec.jpg)

## 5. The figures, the centre and the inscriptions

**What the figures do** (by looking at the scan, positions of palms from `docs/pozorovani/f57v_kotouc.md`; angle clockwise from the upper edge):

| figure | head | where it looks | hands |
|---|---|---|---|
| upper | 12° | the face is not visible (the head is a tuft of ruffled hair, rather from behind) | the right one stretched to the inner circle at 37°, the left hanging, the palm at 310° by the ray `arkaldy` |
| right | 93° | down, to the lower figure | holds a round object at 119°, towards the centre |
| lower | 182° | to the left (clockwise, to the left figure) | one raised to the object of the right figure (palm at 137°, 18° and 19 points from the object), the other stretched to the left along the circle (215°) |
| left | 270° | down to the centre (uncertain) | stretched down to the lower figure, palm at 236°, 21° from the palm of the lower figure |

The centre is a lobed outline with a small ring and a dot. No figure has a pointer in its hand or reaches to the second ring.

![The centre of f57v: four figures, a lobed outline in the middle and inscriptions between the figures](../../images/cisla/f57v_stred.jpg)

**Eight [inscriptions](../popisky/f57v.md)** (four along the circumference at the figures, four rays in the gaps):

| inscription | signs | prefix / core / ending | pattern of sign repetition |
|---|---|---|---|
| `otodaram` | 8 | o / todar / am | 1.2.1.3.4.5.4.6 |
| `oparairdly` | 10 | o / parairdl / y | 1.2.3.4.3.5.4.6.7.8 |
| `olkeedal` | 8 | o / lkeed / al | 1.2.3.4.4.5.6.2 |
| `otardaly` | 8 | o / tardal / y | 1.2.3.4.5.3.6.7 |
| `arkaldy` | 7 | - / arkal / dy | |
| `ara?arar` | 8 | - / ara?ar / ar | |
| `okeely` | 6 | o / keel / y | |
| `ocfhor okear` | 4 + 5 | o / cfh / or; o / ke / ar | |

The control: labels and rays of other pages with circles (sections C, A, Z; words of five or more letters; 736 words on 26 pages), nine random ones 20,000 times; separately nine random ones of the same length (±1 sign) and nine from one page.

| | f57v | nine random | as similar or more | nine of the same length | | nine from one page | |
|---|---|---|---|---|---|---|---|
| average distance of two inscriptions (0 the same, 1 nothing in common) | 0.719 | 0.759 | 21% | 0.752 | 22% | 0.713 | 48% |
| share starting with `o` | 0.78 | 0.58 | 20% | 0.63 | 29% | 0.60 | 36% |
| pairs with the same last sign | 0.25 | 0.30 | 59% | 0.26 | 49% | 0.30 | 61% |
| pairs with the same last two | 0.11 | 0.07 | 26% | 0.08 | 29% | 0.08 | 31% |

- **The inscriptions are not more similar to one another than labels of one page tend to be.** Nine labels from one page are on average equally similar (0.713 against 0.719).
- **All four labels of the figures start with `o`.** For labels of other circular pages 58% start with `o`, so four of four come out by chance in 11%. That is the known fashion of labels (`ot-`, `ok-`, `op-`, `ol-`), not a trace of an aid.
- **Four settings of the same input would look different.** A control: the word AMICUS written by a disc of seventeen at settings 0, 4, 8, 12 gives four words with the same pattern of repetition (1.2.3.4.5.6 four times) and each time with a different first sign, because the turned disc changes every sign. The labels of the figures have four different patterns and the same first sign, so exactly the opposite.
- Of the 64 signs of the inscriptions 42 are in the row of seventeen; the others (`a`, `e`, `cfh`) are not in it, so the inscriptions cannot be the output of a disc with the marks of the row.

## 6. An attempt at use

Three aids built literally from what the page offers (a disc with seventeen marks, the second ring against the fourth, a table of items) and a variant with the marks as numbers of positions of two discs are described and measured as [F1 to F3](../archiv/hypotezy_agenti/mechanismus.md#f1-to-f3-three-aids-built-literally-after-f57v) in `docs/archiv/hypotezy_agenti/mechanismus.md`, group (b). All three make no sense: F1 reads back 55% of the signs from the text of the manuscript and seven of its marks hardly stand in the text, F2 cannot be read back (17 marks give 6 to 11 outputs), F3 writes 5.8% of the letter pairs of a Latin text.

## 7. A chain: a figure passes a word to the next figure

RemoteFox's reading: the page looks as if one figure "threw" a word to another and that sent others on. The test: the same word passes through four settings.

![Four figures on f57v, between them the circumferential and ray inscriptions, arrows clockwise and at each arrow the shortest rewriting of one circumferential inscription into the next](../../images/stroje/f57v_04_retez_postav.svg)

In each gap between figures lies one circumferential and one ray inscription: upper → right `otodaram` / `ara?arar`; right → lower `oparairdly` / `okeely`; lower → left `olkeedal` / `ocfhor okear`; left → upper `otardaly` / `arkaldy`.

**(a) The shortest rewritings clockwise** (x→y substitution, −x deletion, +y insertion; in brackets the shift in the row of seventeen where both signs are in the row):

```
along the circumference
otodaram   -> oparairdly  7 changes of 10: t→p(+15) o→a d→r(+1) +i +d a→l m→y(+7)
oparairdly -> olkeedal    8 changes of 10: −p −a r→l(+15) a→k i→e r→e l→a y→l(+4)
olkeedal   -> otardaly    5 changes of 8:  −l k→t(+4) e→a e→r +y
otardaly   -> otodaram    5 changes of 8:  −a r→o(+14) +r l→a y→m(+10)
rays
ara?arar   -> okeely      8 changes of 8:  −a −r a→o ?→k a→e r→e a→l r→y(+11)
okeely     -> ocfhorokear 7 changes of 9:  +o +cfh +r k→o(+11) e→k l→a y→r(+6)
ocfhorokear-> arkaldy     8 changes of 9:  −o −cfh o→a o→k(+6) k→a e→l a→d r→y(+11)
arkaldy    -> ara?arar    5 changes of 8:  +a k→? l→r(+2) d→a y→r(+6)
```

By pieces: the first sign of the circumferential inscriptions is `o` four times, the second `t p l t`, the number of `e` 0, 0, 2, 0, the ending `am`, `y`, `al`, `y`, the length 8, 10, 8, 8. Counterclockwise these are the same steps backwards, the measures below do not change; the direction of the chain does not follow from the text.

**(b) The control** by the same measures on random labels of other circular pages, each of the same length as the inscription of f57v at its place (±1 sign), 5,000 times; separately from all pages and from one page:

| measure | along the circumference | random | as regular | rays | random | as regular | circumference and ray alternately (8) | random | as regular |
|---|---|---|---|---|---|---|---|---|---|
| average step (share of the rewritten word) | 0.69 | 0.75 | 23% | 0.82 | 0.74 | 81% | 0.68 | 0.75 | 16% |
| operations in two or more steps | 2 (`−a`, `l→a`) | 0.88 | 23% | 2 (`r→y`, `y→r`) | 0.94 | 25% | 9 | 4.94 | 5% |
| the same at the same place of the word | 1 | 0.15 | 12% | 0 | 0.27 | 100% | 2 | 1.40 | 40% |
| all start with the same sign | yes | 0.19 | 19% | no | | | no | | |
| different second signs | 3 | 3.23 | 62% | 3 | 3.18 | 64% | 6 | 5.09 | 91% |
| substitutions that are one shift in the row | 2 | 1.64 | 56% | 3 (+11) | 1.51 | 5% | 3 | 2.43 | 41% |

- **No operation is in all four steps** in any of the three versions of the chain. In two steps what repeats is what also repeats for random quartets of labels (23 to 25%).
- Two numbers are on the edge: the alternation circumference/ray has 9 repeated operations (by chance 4.9; the same or more 5%, from one page 7%) and the rays have a shift of +11 three times (5%). That is 18 measurements, so one or two around 5% come out even by chance. The repeated operations for the alternation are common substitutions of endings (`r→y`, `a→l`, `o→a`), not one and the same.
- That the four circumferential inscriptions start with the same sign, have at most three different second signs and an average step of 0.69 or less comes out for random quartets of the same length in 7.9%.
- **The second sign `t → p → l → t` is not a rule:** as "sign → next sign" `t` gives once `p` and once `t` (`otardaly` → `otodaram`). In the row of seventeen these are the places 11, 9, 2, 11, the steps 15, 10, 9, 0; it is not a constant shift.
- **A check with a planted chain:** AMICUS written by a disc at settings 0, 4, 8, 12 has an average step of 1.00 (every sign changes) and 15 of 24 substitutions are the same shift. A chain through a turned disc thus gives completely different words, but with a constant operation; the inscriptions of f57v on the contrary are similar and do not have a constant operation.

**(c) The operation as a rule of the machine.** Since a common operation did not come out, there is nothing to apply four times around. In general: a disc with seventeen positions does not return after four equal turns (17 is not divisible by four; it returns only after seventeen). A cycle of length 4 would need a disc of 4, 8, 12 or 16 positions. Pairs from the 1st and 3rd ring: `soefchees` → `okeeod` 6 changes (`−s −e f→k ch→e e→o s→d`), `daiir` → `chedaiin` 3 changes (`+ch +e r→n`), `saly` → `daiin` 3 changes (`s→d l→ii y→n`); one common operation among them (random pairs 0.74, the same or more 52%).

**(d) The direction of passing.** The palms meet in two gaps: the right figure holds an object at 119° and the lower raises a hand to it (137°); the lower stretches a hand to 215° and the left to 236°. In the gap left → upper there is only the hanging hand of the upper figure (310°), in the gap upper → right only the stretched hand of the upper figure (37°). The views: the right looks down (clockwise), the lower to the left (clockwise), the left down to the centre (rather counterclockwise), the upper cannot be told. So passing between neighbours is drawn in two gaps of four and both point to the lower figure or from it; one direction all the way around does not follow from the hands or from the views. The inscriptions lie in the gaps where the hands meet, so as "what the figures pass to one another" they can be read, but not as one word changed by an always identical step.

## What I am not sure about

- **The alphabet of the input** in the aids is mine. Another order of letters changes only which letter comes out; the number of signs read, the number of outputs and the stock of signs do not depend on it.
- **The items:** the division into marks and a word is by the scan (`docs/pozorovani/f57v_kotouc.md`, point 8); `f o` may be the word `fo` and `s aiin` the word `saiin`. In the first ring three repetitions can be checked, in the third none; the page gives no more.
- **The row as a circumference (point 2):** the result depends on what it is compared with. Against evenly selected signs 5%, against signs by frequency 46%. The second comparison is in my view the more correct.
- **The views of the figures** I read off by eye; for the upper figure the face is not visible, for the left one I am not sure whether it looks to the centre or down to the lower figure.
- **The empty bands:** the scan is a JPEG; a fine blind score line without ink (a stylus) might not show on it. On a scan in raking light it would be visible; we do not have that.
- **Radii:** within 1% of a simple fraction of the outer radius there are 2 of 7 (601 near 1/2, 783 near 2/3), by chance 1.6; that says nothing.
- **Point 7:** 18 measures on three versions of the chain, two around 5%; I take it as chance from many attempts.
