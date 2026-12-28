# Numbers in the Voynich manuscript: where they could be and whether they behave so

*Observation, 2 Oct 2026. RemoteFox's question: "Can we find numbers there? For numbers I would expect different signs, or something like that." Transcription `data/ZL3b-n.txt`, scans `data/scans/`, period texts `data/period/`. Script `scripts/archive/analysis/numerals_hunt.py`, table of rare signs `data/results/2026-10-02_numerals_hunt/numerals_hunt.tsv`.*

Run from the directory `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/numerals_hunt.py` (the whole thing about 3 minutes; individual parts: add `rare`, `columns`, `words` or `strokes`).

## Verdict

1. **A special set of signs for digits in ordinary text does not exist.** Rare signs are mostly one-off slips of the pen scattered over the whole book. In the recipes and baths, where doses and counts should be densest, there are the fewest.
2. **[Three places behave like a row, a key or a marking](rada_znacek.md#three-places), not like text:** the circle on f57v, the column at the margin of f49v and the column on f66r. They are the best candidates for "something like numbers". None of them, however, counts in a way that I could prove.
3. **The only real digits in the original text are on f49v: `1 2 3 4 5` in ordinary Arabic digits** next to the column of signs, at its second to sixth sign. They are not Voynich script; the ink on the scan does not differ from the column. Whether the scribe wrote them or a later reader, I cannot tell from the scan.
4. **[Number words written out](#3-number-words) can be neither found nor excluded in this way.** In real recipe books number words 2–12 make up only 0.3–2% of words and my blind search finds them in 2 of 35 real texts. That it found nothing in the Voynich manuscript therefore says almost nothing.
5. **[The number of strokes](#4-counting-by-strokes) `i` and the number of `e` are not the numbers 1–3.** Three strokes are everywhere around 2%; in Roman numerals `iii` is almost as frequent as `ii`. `daiin` does not stand at the place of a dose.
6. **[A cycle of seven](#cycle-of-seven) (days of the week) is nowhere.** The only row that repeats in a fixed order in the whole manuscript is the seventeen on f57v.

So what it is not: it is not a book where next to the text stand digits in a different script, as in Latin recipe books (`ʒ ii`, `ana lib. iii`). If there are numbers in it, they are written with the same signs as everything else.

## 1. Other signs

### What I looked for

Digits should form a small closed set (ten signs, or a few signs composed like Roman `i v x`), stand alone or in groups, and be dense in recipes and at diagrams. I made an inventory of all rare signs of the transcription: 85 codes `@NNN;` and the rare letters `g x v b j z u`. For each the count, pages, kind of locus and place in the word. The whole table is in `data/results/2026-10-02_numerals_hunt/numerals_hunt.tsv`.

### What I found

93 rare signs, 427 occurrences. Of the 85 codes `@NNN;` **51 occur once** in the whole manuscript. That is the opposite of a closed set: digits would return.

| sign | occurrences | pages | alone / at the beginning / inside / at the end of a word / in a ligature | where | what it most likely is |
|---|---|---|---|---|---|
| `g` | 151 | 91 | 14 / 2 / 9 / 126 / 0 | 95× in the last word of a line | a final shape at the end of a line (known, E4) |
| `x` | 41 | 17 | 11 / 10 / 12 / 8 / 0 | fRos 9, f57v 7, f66r 5 | a sparse letter; alone only in the rows on f57v and f66r |
| `v` | 15 | 2 | 8 / 3 / 0 / 4 / 0 | f57v 14, f3r 1 | a sign of the row on f57v |
| `b` | 15 | 14 | 0 / 0 / 0 / 15 / 0 | herbal | a final shape, always at the end of a word |
| `j` | 13 | 10 | 0 / 1 / 8 / 4 / 0 | various | a variant inside a word |
| `@133;` | 11 | 11 | only in a ligature | various | a variant of gallows in the bench `c…h` |
| `@132;` | 10 | 10 | only in a ligature | various | the same |
| `z` | 9 | 8 | 0 / 2 / 6 / 1 / 0 | various | a variant inside a word |
| `u` | 8 | 8 | 1 / 0 / 0 / 7 / 0 | 5× line end | a final shape |
| `@172;` | 6 | 2 | 6 / 0 / 0 / 0 / 0 | f57v 5, f66r 1 | a sign of the row on f57v |
| `@175;` | 6 | 4 | 0 / 0 / 0 / 6 / 0 | 5× line end | a final shape (the transcription alternates it with `m`) |
| `@169;` `@170;` `@171;` | 5 + 5 + 5 | 1–2 | alone | f57v, `@169;` also f66r | signs of the row on f57v |
| `@140;` `@192;` `@164;` | 4 + 4 + 1 | 1–3 | alone | column of f49v | signs of the column on f49v |
| `@243;` | 3 | 3 | 3 / 0 / 0 / 0 / 0 | f19r, f20r, f49v | a sign like a two, see below |
| the other 70 codes | 1–4 | 1–4 | mainly the beginning of a word or a ligature | various, mainly herbal | one-off shapes |

Rare signs per 1000 signs of text by section:

| section | rare signs | per 1000 signs |
|---|---|---|
| cosmology | 83 | 8.7 |
| astronomy | 22 | 5.3 |
| herbal | 171 | 3.6 |
| pharmacy | 32 | 2.8 |
| zodiac | 13 | 2.0 |
| **recipes** | 62 | **1.1** |
| **baths** | 21 | **0.7** |

Recipes and baths have the fewest rare signs. Cosmology is pulled up by a single page: f57v has 43 rare signs, by the size of the page it should have 1.1.

Where rare signs meet (three or more in one locus): only f57v (circles), f18r.3, f58v.3 and f68r2.31. On f68r2 there stand at the end of a circular text four one-off signs in a row (`@231;@232;@233;@234;`) as one word; it is a single occurrence, so nothing can be measured with it.

Pages with the most rare signs: f57v 43 (expected 1.1), fRos 19 (6.0), f49v 10 (1.6), f66r 9 (3.7). Three of them are exactly the pages with columns and rows from section 2.

### A sign like a two (`@243;`)

The only rare sign that stands alone more than once in ordinary text. Twice at the end of a line after a word on `-aiin` (f19r.5 `… daiin @243;`, f20r.5 `… shosaiin @243;`), once in the middle of a line (f49v.46).

![f19r, the end of the fifth line: after the word daiin stands a separate sign like a two](../../images/cisla/f19r_243.jpg)

![f20r, the end of the fifth line: the same after the word shosaiin](../../images/cisla/f20r_243.jpg)

On the scan it is a hook like today's "2" with a downward stroke. The same shape is in the column on f49v (there the transcription marks it `@192;`). Against a digit speaks: three occurrences in the whole book, all in the herbal, and the shape is close to the ordinary `r` and `s`. A word of a single `s` is in the text 310× and a word of a single `r` 139×, so a separately standing sign of this shape is nothing special. I take it as a variant of `r`/`s`, not a digit.

### Check

If digits were ordinary signs used alone, it would show on one-sign words. Those make up 3.3% of the words of the text (1163 of 34,977) and they are `s` 310, `y` 258, `l` 165, `o` 146, `r` 139, `d` 46. Five signs cover 91%. That is a known phenomenon (an extra letter at the beginning of a line E3, pieces of words divided by a space F14), not a set of ten digits.

## 2. Columns and circles of single signs

Loci of a single sign are in the transcription on five pages: f49v (26), f66r (33), f76r (9), f75v (6), f69r (5). In addition the circle on f57v.

### f57v: a row of seventeen signs, four times around

![f57v, circles; the second ring from the outside is a row of single signs](../../images/cisla/f57v_kruhy.jpg)

The second ring has 68 single signs. It is a row of 17 signs four times in succession:

`o l d r v x k m f @169;v t r @170; @171; y c @172;`

Agreement at a shift by 17 places: 49 of 51 positions. Two deviations: in the first two repetitions `f` stands, in the third and fourth `p`; in the first `I`, then `c`. The pair `p`/`f` the project knows as freely interchangeable (B1).

![f57v, detail of the row: from the left v, x, k, m, f, the zigzag sign @169;v, t, r, the dotted @170;, the large ornamented @171;, y](../../images/cisla/f57v_rada.jpg)

What I see on the scan: the signs stand singly with large gaps, among the ordinary letters (`o l d r k m f t y`) there are shapes that are not found elsewhere: a caret (`v`), a caret with a foot (`x`), a zigzag line, a small hook with a dot, a large ornamented sign with loops.

Is it numbering? **For:** it is the only place in the manuscript where a fixed row of different signs stands in a fixed order and repeats. That is exactly what a scale or an order looks like (1–17 four times, one section for each of the four figures in the middle). The special signs moreover correspond to what RemoteFox expected. My [blind search for groups (section 3)](#blind-search-and-its-power) finds this row by itself as the strongest group in the texts of the circles (score 0.94 against 0.36 when shuffled), so the search can work in the Voynich manuscript.
**Against:** seventeen is not a number that would mean anything in a calendar or astronomy, and 68 neither. In the transcription `r` occurs twice in the row and `v` twice; ordinal numbering would not repeat a sign. (A correction by the scan: the two `r` are not the same, at the 4th place there is a "question mark" and at the 12th a "two", so only the caret `v` repeats, and as a part of a compound sign at the 10th place.) The signs do not compose (no "ten and one"), so it is neither a Roman nor a positional notation. Nine of the seventeen are ordinary letters of the text. The fourth ring of the same page has the same signs in a different, non-repeating order (`o v l r m … d @170; c f s y l k x l r @171;`), which does not suit ordinal numbers.
**Reading:** rather an alphabet or a key (a list of signs) than numbers. Letters as ordinal marks (a, b, c… instead of 1, 2, 3) were, however, common in the 15th century, so "[a row of marks for sections of the circle](rada_znacek.md)" is not excluded. It cannot be decided: the row stands next to nothing that could be counted.

### f49v: a column of signs at the lines, with digits 1–5 next to it

![f49v, the upper half of the column: on the left pale digits 1 to 5, next to them a column of signs, on the right text](../../images/cisla/f49v_sloupec_nahore.jpg)

![f49v, the lower half of the column](../../images/cisla/f49v_sloupec_dole.jpg)

The page has 26 lines of text and before each stands separately one sign (26 signs, exactly one per line):

`f | o r y e ɔ | k s | p o r y e ɔ | @164; | p o r y e ɔ | d y e k y`

(`ɔ` is a small arc sign, in the transcription `@140;`; the second and third `r` has the shape of a two, in the transcription `@192;`, and on the scan it is a different shape from the `r` in the first six.)

**The six `p o r y e ɔ` stand in the column twice whole and the third time with the beginning `f` instead of `p`** (again the pair `p`/`f`). When I shuffle the same 26 signs, the longest twice-repeated stretch has on average 1.9 signs; a stretch of length 6 did not come out once in 2000 attempts. So the repetition is not chance.

To the left of the column there are at lines 2–6 the digits `1 2 3 4 5`, so exactly at the five `o r y e ɔ` at its first occurrence.

![f49v, digits 1 to 5 next to the second to sixth sign of the column](../../images/cisla/f49v_cislice.jpg)

What I see on the scan: the digits are equally brown and equally saturated as the signs of the column next to them (measurement in [the section "The column on f49v and the circle on f57v", point 2](#2-digits-1-to-5); the earlier statement "paler and more rusty" does not hold). They differ only in appearance. The shapes are ordinary Western Arabic digits of the late Middle Ages ("4" with a closed eye, "5" as a hook). It is not Voynich script.

Is it numbering? **For:** someone wrote 1–5 at the second to sixth sign of the column, so read them as a row and did not count the first sign into it. The column really contains a repeated row in a fixed order. There are signs in it with which a line does not usually start (`e` is in 99% in the middle of a word), so they are not just detached first letters of lines.
**Against:** the column does not number the lines consecutively: after the six comes one or two other signs and the six starts again, and the boundaries of the sixes do not fit the boundaries of paragraphs (those are after the 13th and 17th line). The gaps between the sixes are once two signs, once one, so it is not a clean cycle either (neither six nor seven). The digits 1–5 are Arabic, not Voynich; the ink on the scan does not differ from the column, so I do not know whether it was added by the scribe or by a reader who noticed the repetition.
**Reading:** a word or a short row written three times under one another, one sign per line, rather a key or a mark than counting. But it is the firmest "row in a fixed order at the lines" in the whole manuscript.

### f66r: a column of signs and a column of words next to the text

![f66r, the left margin: on the far left a column of words, next to it a column of single signs, on the right text](../../images/cisla/f66r_sloupec.jpg)

To the left of the text there are two columns: 15 words (`rary`, `rals`, `qor`, `dary`, `ykeol`, `saly`, `salf`, `fary`…) and next to them 34 single signs:

`y o s sh y d o f @169; x air d sh y f f y o d s f c @172; x t o @195; l r t o x p d`

The page has 32 lines of text, so a sign falls roughly on every line and a word on every second. On the scan the signs stand in one vertical, separately from the text, and some are larger and more ornamented than the writing of the text (a sign like a large A with feet, large gallows).

Is it numbering? **For:** it looks like a table: a word, a sign, a line of text. Four signs are common with the row on f57v and are hardly found elsewhere (`@169;`, `@172;`, `x`, `c`), so the separately standing signs make up one stock across pages.
**Against:** no order. 16 different signs repeat irregularly (`o` 5×, `y d f` 4× each, `x` 3×). The longest stretch that returns has 2 signs, which is exactly as many as shuffling gives (as long or longer in 1757 of 2000 attempts). The ordinal numbers of lines would not repeat; a cycle would repeat regularly.
**Reading:** marks at the lines whose values repeat irregularly. That would suit a datum at each line (say an amount or a day), but equally well letters of words written vertically. Without a second such page it cannot be distinguished.

### f76r, f75v, f69r

![f76r, the left margin: nine signs at the first long paragraph](../../images/cisla/f76r_okraj.jpg)

The signs face the gutter on both pages. Their placement relative to the writing differs. The readings below follow the individual records in [ZL](../../data/ZL3b-n.txt).

- **f76r** has nine marks to the left of the first long paragraph. The records at .4, .7, .10, .14, .18, .22, .27, .31 and .37 give `s d q s o l k r s`. The gaps between marked text lines are 2, 2, 3, 3, 3, 4, 3 and 5 lines. The three occurrences of `s` rule out a distinct ordinal for each marked line. Section markers remain a possibility.
- **f75v** has [six signs at the right ends of the first five lines](../../images/znacky/f75v_znaky_za_radky.jpg). The transcription note above the page reads `slors`. The individual records at .2, .4, .6, .8, .9 and .11 give `s l l o r s`. The crop shows two similar signs on successive lines and the `o` and `r` side by side near the fourth line. Their alignment alone does not establish a separate vertical reading.
- **f69r:** six signs around the star in the middle of the diagram (`y d o l s` and `ed`), one at each ray. Each different, no repetition. It may be a marking of six parts, but it is a single occurrence.

![f69r, the centre of the diagram: six separate signs around the star](../../images/znacky/f69r_stred_znaky.jpg)

### Cycle of seven

I searched the whole transcription for a stretch of 2 to 20 different words or signs that immediately repeats in the same order: in the words of loci, in the first words of lines by pages and in labels by pages. Only the row on f57v was found (period 17, serves as a check that the search works) and six random pairs of the type `A B A B`. **Period 7 nowhere, period 12 neither.** Days of the week or months as a repeated row of seven or twelve marks are not in the manuscript.

## 3. Number words

### How number words behave in real texts

I took 272 texts from `data/period/` with at least 8000 words in six languages (Latin, Italian, German, Castilian, French, Czech) and counted the words for 2–12 and Roman digits `ii`–`xii` written by letters. "One" I count separately, because in Romance languages and German it is at the same time the article.

| text | words | "one" % | 2–12 % | of which Roman % | clusters | the next number word within 10 words (shuffled) | length against average |
|---|---|---|---|---|---|---|---|
| a Castilian pharmacist's work (`castilian_compendio_boticarios_saladino`) | 34,958 | 0.72 | 1.58 | 0.27 | 2.89 | 0.44 (0.14) | 0.83 |
| an Italian cookery recipe book (`italianmed_lvii_ricette_…`) | 9,380 | 1.19 | 2.12 | 1.07 | 2.10 | 0.40 (0.19) | 0.74 |
| an Italian recipe book (`italianmed_ricettario_galante_sec16`) | 17,236 | 2.78 | 1.45 | 0.12 | 1.35 | 0.32 (0.13) | 0.91 |
| the Latin *Practica* (`latin_platearius_practica`) | 40,741 | 0.03 | 0.44 | 0.28 | 1.48 | 0.15 (0.04) | 0.61 |
| the Latin *Trotula* | 15,990 | 0.09 | 0.54 | 0.29 | 1.30 | 0.23 (0.06) | 0.70 |
| the Latin *Macer floridus* (a herbal in verse) | 14,123 | 0.07 | 0.33 | 0.08 | 0.92 | 0.04 (0.04) | 0.80 |
| a Czech herbal (`oldczech_herbar_se_zdravovedou`) | 16,231 | 0.20 | 0.25 | 0.02 | 1.25 | 0.15 (0.03) | 0.79 |
| Czech medical books 1502 | 25,029 | 0.25 | 0.77 | 0.04 | 1.97 | 0.29 (0.06) | 0.80 |
| Czech astronomy | 22,565 | 0.23 | 1.02 | 0.13 | 12.35 | 0.64 (0.12) | 0.77 |
| Castilian astronomical books | 257,261 | 0.82 | 1.19 | 0.30 | 2.02 | 0.26 (0.11) | 0.79 |
| a Castilian lunar calendar (`castilian_repertorio_tiempos_lunario`) | 18,743 | 0.45 | 2.75 | 2.17 | 2.16 | 0.33 (0.24) | 0.70 |

"Clusters" is the variance of the count of number words in pieces of 60 words divided by the same after shuffling (1 = evenly). "The next number word within 10 words" is the share of number words after which within ten words another one stands.

What follows from this:

- **There are few number words.** The median of all 272 texts is 0.29% of words; recipe books and astronomy 0.5–2.7%. A herbal has the fewest number words (0.25–0.33%). In the Voynich recipes (11,600 words) that would be 60 to 250 words, in herbal A (8000 words) 20 to 30.
- **The frequency falls.** The sum over texts: two 19,069, three 11,453, four 6,800, five 2,330, six 4,831, seven 3,313, eight 2,681, nine 2,153, ten 1,469, eleven 817, twelve 2,203. The fall is not smooth (five is weak because I left out Roman `v` for ambiguity; twelve is stronger than eleven).
- **Number words keep together.** In the 191 texts with at least 0.2% of number words the median of clusters is 1.49 and the next number word is within ten words in 17% (after shuffling 5%).
- **They are short.** The median length is 0.80 of the average word.

### Blind search and its power

In the Voynich manuscript I cannot look for "a word after a unit", because [the previous word does not hint at the next](../archiv/EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) (F1). What remains is to look for **a small group of words that keep together in the text**: for the 150 most frequent words I count the occurrences in pieces of 60 words and look for an eight whose counts rise and fall most together.

A check on real texts, where every word is replaced by a code (35 texts that have at least three number words among the 150 most frequent words):

| what is measured | result |
|---|---|
| the best eight found is at least half number words | **2 of 35** |
| at least one of the three best eights | 3 of 35 |
| number words keep together more than random equally frequent words (more than 3 sd) | 20 of 35 |

So number words form clusters in half of the texts, but blindly I almost never find them, because words of one topic cluster equally (names of diseases, herbs, planets). They were found only in the Paris diary (`frm_journal_dun_bourgeois_de_paris`) and in the Liegnitz law book (`enhg_liegnitzer_stadtrechtsbuch_a`); in no recipe book.

A second check, a planted signal: into the Voynich recipes I inserted, at the places where a real text has number words, the marks `N2`–`N12`. Of 39 texts the search found the planted number words in **5** (Czech astronomy, a Castilian book on star images, *De proprietatibus rerum*, *Poridat de las poridades* and the Liegnitz law book; the number words in them stand in dense enumerations). In no recipe book or medical text.

**The power of the search is thus about 6–13%.** The negative result below is weak.

### What the search found in the Voynich manuscript

| part | words | best eight | score | shuffled whole | shuffled inside pages |
|---|---|---|---|---|---|
| recipes (hand 3) | 11,603 | `qokeey qokeedy qokedy otedy okeedy qokey okedy lkedy` | 0.243 | 0.127 ± 0.006 | 0.214 ± 0.012 |
| baths (hand 2) | 6,251 | `qokedy otedy tedy olkedy keedy dshedy otey dor` | 0.233 | 0.193 ± 0.012 | 0.216 ± 0.009 |
| herbal A (hand 1) | 8,020 | `daiin cthor otaiin chodaiin qotol qotor choiin ytor` | 0.197 | 0.178 ± 0.011 | 0.204 ± 0.011 |
| circles and rays | 2,721 | `k m t @170; @171; @172; f @169;v` | 0.936 | 0.364 ± 0.027 | |

- **Recipes:** the best eights are words on `-edy`/`-eey` with the prefix `qok-`/`ok-`. Against shuffling the whole section it is strong, but when I shuffle words only inside pages, 2.4 sd remain. The group thus keeps together mainly because some pages have more of those words. That is the known [shift of vocabulary by pages](../archiv/EXPERIMENTY_do_2026-10-29.md#slovnik-stranek-pomaly-drift-nebo-obsah), not number words: eight forms of one pattern that make up 5% of the words of the section is too many for number words (real recipe books 0.5–2%) and they are not short.
- **Baths and herbal A:** the best eights do not differ from shuffling inside pages (1.9 sd and less than 0).
- **Circles:** the search finds the row from f57v by itself. That is the only place where a group clearly stands out.

**A candidate for number words among the words is thus not there.** But according to the checks the search would find number words there only in roughly one case of ten, so it does not follow that they are not there.

## 4. Counting by strokes

The question: are `ain`, `aiin`, `aiiin` and `e`, `ee`, `eee` the numbers 1, 2, 3 like Roman `i`, `ii`, `iii`?

### Distribution of counts

| part | words | words on `-a(i)n` % | i : ii : iii (%) | e : ee : eee (%) | `dain` / `daiin` / `daiiin` (count) |
|---|---|---|---|---|---|
| recipes, hand 3 | 11,142 | 18.5 | 35 : 63 : 2 | 60 : 37 : 4 | 48 / 123 / 3 |
| herbal, hand 1 | 8,020 | 14.3 | 15 : 84 : 2 | 70 : 26 : 4 | 81 / 387 / 9 |
| baths, hand 2 | 6,251 | 12.9 | 53 : 45 : 2 | 71 : 28 : 1 | 40 / 81 / 2 |
| herbal, hand 2 | 2,359 | 14.4 | 19 : 78 : 3 | 77 : 21 : 2 | 6 / 55 / 3 |
| pharmacy, hand 1 | 2,318 | 12.4 | 15 : 84 : 2 | 70 : 28 : 3 | 12 / 96 / 2 |
| text, hand 2 | 1,787 | 17.3 | 26 : 68 : 6 | 73 : 24 : 3 | 11 / 16 / 0 |

Three things speak against numbers:

- **A three almost is not there.** Three strokes have 2% of the words on `-a(i)n` in all parts, three `e` 1–4%. In real texts Roman digits written by strokes are in the ratio `ii` 3266 : `iii` 2705 : `iiii` 1880, so a three has 83% of a two. In the Voynich manuscript it has 2–9%.
- **There are too many.** Words on `-a(i)n` make up 12–18% of all words; `daiin` alone 4.8% of herbal A. Number words 2–12 together have in real herbals 0.3%.
- **In the recipes the distribution is not "more numeric" than elsewhere.** It differs [by hand](../../SCRIBES.md) (hand 1: 15 : 84 : 2 in both the herbal and the pharmacy), which the project already knows (B4).

One thing, however, does not quite fit "[it is just the scribe's habit](../archiv/EXPERIMENTY_do_2026-10-29.md#je-pocet-carek-i-ain-aiin-zvyk-pisare)": **the same hand 2 writes in the baths one stroke in 53%, in the herbal in 19%.** It holds also for one stem: `dain`/`daiin` 40/81 in the baths against 6/55 in the herbal. So the number of strokes depends also on the section or on what is being written. It does not say that these are numbers (in the baths almost everything differs from the herbal), but B4 would be worth remeasuring by sections.

### Where `daiin` stands

A dose in a recipe would stand in a fixed place (typically toward the end of an item or after the name of an ingredient). The share of the word at the given place, in brackets the deviation from the share in the whole part:

| part | `daiin` in total | the first word of a line | the last word of a line | the last word of a paragraph |
|---|---|---|---|---|
| recipes (292 paragraphs) | 1.11% | 5.8% (+13 sd) | 0.2% (−2.5 sd) | 1.4% (+0.4 sd) |
| baths (87 paragraphs) | 1.30% | 2.6% (+3.0 sd) | 1.2% (−0.1 sd) | 0.0% (−1.1 sd) |
| herbal A (179 paragraphs) | 4.83% | 4.0% (−1.2 sd) | 7.2% (+3.5 sd) | 11.7% (+4.3 sd) |

- **In the recipes `daiin` does not stand at the end of a paragraph** more often than anywhere else. It stands at the beginning of a line, which is the known [extra letter before the first word of a line](../archiv/EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic) (E3: `d` + `aiin`).
- **A paragraph without a single word on `-aiin`:** in the recipes 5 of 292 (when shuffled 1.8 ± 1.3). "Every recipe has its dose" does not follow from this in either direction; with 18% of words, `-aiin` is in almost every paragraph even by chance.
- **The word before `daiin`/`aiin`:** in the recipes most often `or` (20×, by chance 2.6), `r`, `ar`, `s`. Those are the known pieces of divided words (`or ain`, F14), not units of measure.
- **Herbal A:** a paragraph ends with the word `daiin` in 11.7% (21 of 179), twice as often as a random place. Partly it is the line end (7.2%; F15 knows that `dain` increases toward the line end). It is the only place where `daiin` stands where a final dose could stand, but equally well an ordinary final word of a sentence can stand there.
- **The same stem with two counts of strokes in one line** (`dain … daiin`): 128 lines, when shuffled inside pages 121 ± 10. No excess; lines "one of this, two of that" are not formed.

## The column on f49v and the circle on f57v: is it the same row?

> !! **High priority.** The column on f49v and the ring on f57v are the only two places in the manuscript where a row of single marks stands in a fixed order, so they are the main candidates for a written-down setting of an aid (see `docs/archiv/hypotezy_agenti/mechanismus.md`, [link](../archiv/hypotezy_agenti/mechanismus.md)).

*An observation on scans, 2 Oct 2026. Scans `data/scans/f49v.jpg` (1500 × 1926) and `data/scans/f57v.jpg` (3028 × 3769), transcription `data/ZL3b-n.txt`. A script for the order: `scripts/archive/analysis/column_ring_order.py`, run from the project root `uv run python scripts/archive/analysis/column_ring_order.py`. A sign is 15 to 30 points on f49v, 40 to 80 points on f57v, so the circle is legible much better than the column.*

**A short answer.** The stock of shapes is common: five of the six signs of the row `p o r y e ɔ` have a sign of the same shape in the ring, and even a subtlety that I did not expect fits (the column and the ring both distinguish the "question mark" `r` and the "two" `@192;` as two different signs). That it is the same row, however, the scans do not show: the small arc `ɔ` has nothing corresponding in the ring, the common signs in the ring do not stand next to each other (places 1, 4 or 12, 9, 15, 16) and the agreement of order "four of five" comes out for 46% of all possible orders of the six.

**Two identifications on which the computation in `docs/pozorovani/rada_znacek.md` stands** ([link](rada_znacek.md); there it comes out that `o r y e ɔ` goes exactly by places 1, 4, 15, 16, 17 of the circle):

- **(a) `e` of the column of f49v = the sign `c` at the 16th place of the circle: cannot be told, rather no.** Both are an arc open to the right. But the sign of the circle has a long straight upper stroke and is twice as wide as high; the `e` in the column is round, about as wide as high, and does not have a long upper stroke in any of the three legible occurrences. On f49v the sign is only about 10 points, so I cannot even exclude it.
- **(b) the small arc `@140;` = `@172;` at the 17th place of the circle: no.** `@172;` is a fork with three arms, the small arc is an arc open to the left. It fits neither `@170;` (a low hook with two dots) nor `@171;` (a large ornamented sign). The small arc has no partner in the circle.
- **On f66r, on the contrary, both hold:** `c` and `@172;` in the column of f66r are the same shapes as the 16th and 17th place of the circle and stand right after each other in the same order.

Of the exact agreement of five places there thus remains, after the check on the scan, `o r y` for certain (places 1, 4 or 12, 15), `e` possibly and `ɔ` no. In detail in point 7.

### 1. The column on f49v sign by sign

![f49v, all 26 signs of the column, enlarged six to seven times; above each the number of the line and the transcription](../../images/cisla/f49v_sloupec_26.jpg)

| line | transcription | what I see | certainty | does the transcription fit? |
|---|---|---|---|---|
| 1 | `f` | a gallows with one foot, at the top a square head with a loop on the right, on the left a large hook pulled down; it stands higher and is larger than the others | medium | the kind of sign yes, `f` against `p` I cannot decide |
| 2 | `o` | a small ring | certain | yes |
| 3 | `r` | a "question mark": at the top an open hook, below a thick foot on the left | certain | yes, it is the ordinary `r` of the text |
| 4 | `y` | a "nine" | certain | yes |
| 5 | `e` | a pale dot about 6 points, the shape cannot be told | **uncertain** | I do not know; the place is occupied |
| 6 | `@140;` | a thin arc open to the left, like a right parenthesis | certain that it is an arc | yes |
| 7 | `k` | two feet, a loop at the upper right | certain | yes |
| 8 | `s` | a small closed loop at the upper left, from it a hook and a tail down | medium | probably yes; it is neither the `r` of line 3 nor the two of line 11 |
| 9 | `p` | one foot, two loops on the bar, on the left a hook | certain | yes |
| 10 | `o` | a small ring | certain | yes |
| 11 | `@192;` | a "two": an arc from above and separately a straight horizontal stroke below | certain | yes |
| 12 | `y` | a "nine" | certain | yes |
| 13 | `e` | a small `c` | certain | yes |
| 14 | `@140;` | a tiny rusty sign, an arc to the left with a notch in the middle, almost like a small three | **uncertain** | rather yes |
| 15 | `@164;` | at the top a closed loop, below it a hook open to the right; like an unfinished eight | medium | the only occurrence, nothing to compare with |
| 16 | `p` | the same as line 9 | certain | yes |
| 17 | `o` | a small ring | certain | yes |
| 18 | `@192;` | a "two" with a straight stroke below, the same as line 11 | certain | yes |
| 19 | `y` | a "nine"; on its left two or three dark dots | certain | yes |
| 20 | `e` | a small `c`, pale | medium | yes |
| 21 | `@140;` | darker and larger than in lines 6 and 14; an arc to the left, inside one more stroke, so it looks almost closed | medium | yes, but it is the least "clean" arc of the three |
| 22 | `d` | an "eight" | certain | yes |
| 23 | `y` | a "nine" with a long tail | certain | yes |
| 24 | `e` | a small `c`, pale | medium | yes |
| 25 | `k` | a pale sign with two feet and a loop on the right | medium | `k` or `t`, I cannot decide |
| 26 | `y` | a "nine" | certain | yes |

So the transcription fits in all 26 lines, with a caveat at lines 1, 5, 14 and 25, where the scan is not enough for a decision.

**Is `@192;` the same shape as the `r` in the third line? No.** Both recall a two, but the `r` in line 3 is a "question mark" with a foot at the lower left (that is how the `r` looks in the text next to it), whereas `@192;` in lines 11 and 18 has below a separate straight stroke and is really the shape of today's "2". Lines 11 and 18 are the same as each other. The row is thus not three times the same: the first time `p o r y e ɔ`, the second and third time `p o 2 y e ɔ`. Either the scribe wrote the same sign in two ways, or they are two signs; the ring on f57v speaks for the second possibility (point 3).

**Is the first sign `f` and the later `p` the same kind of sign? Yes, the kind is the same:** one foot, a head, a hook on the left. Lines 9 and 16 are the same as each other and have clearly two loops. The first sign is larger, has a square head and a much longer hook on the left. Whether it has one loop (`f`) or two (`p`), I cannot tell from the scan. It stands above the first line of a paragraph, where the first sign tends to be ornamented, so the difference may be just ornament.

**The small arc `@140;`** is in its three occurrences three times slightly different: in line 6 a clean thin arc, in line 14 a tiny one with a notch, in line 21 dark and almost closed. They have in common only that they open to the left, opposite to `e`. That it is three times the same sign I take from the place in the row, not from the shape.

**`@164;`** is a loop with a hook under it. By shape it is nearest to the `s` of line 8 and to the sign at the 12th place of the ring in its first repetition (point 3), but the certainty is small.

### 2. Digits 1 to 5

![f49v, the first six lines: on the left digits 1 to 5, next to them the column, on the right text](../../images/cisla/f49v_cislice_radky.jpg)

- **They stand at lines 2 to 6**, so at the signs `o r y e ɔ`. At the first sign (`f`) there is no digit. The heights fit to a few points: "1" at height 325 and `o` 327, "2" 361 and `r` 360, "3" 415 and `y` 415, "4" 460 and `e` 454, "5" 493 and `ɔ` 488. The digits stand about 85 points to the left of the column.
- **Counting thus starts at `o`, not at `p`.** Whoever wrote the digits took the first sign as something other than a member of the row (say as an ornamental beginning of a paragraph) and read the row `o r y e ɔ`.
- **Lower in the column there is no further digit.** I went through the margin to the left of the column in the whole height with enhanced contrast. There is only a dark dot to the left of line 14 and two or three dots to the left of line 19; none of them has the shape of a digit. At the second and third repetition of the row there are no digits.
- **Ink: I do not see a difference against the column.** I measured the colour of the darkest points: the digits are 43 to 77 grey levels darker than the parchment around, the signs of the column in the same lines 31 to 82, the text next to them 60 to 70. The shade of brown is the same. The width of the stroke is also similar (about 3 points). The earlier claim of this document that the digits are paler and more rusty thus does not hold; around the "1" there is a pinkish stain that creates that impression. Only the appearance itself is different: they are Arabic digits, not Voynich signs. The "4" is upright and closed like today's, the "5" has a long flag, the "1" has a hook at the top. Whether the same hand wrote them or a later one, I cannot decide from the scan.

### 3. Shapes: column against ring

![f57v, the second ring unrolled into lines: seventeen places of the row in four repetitions](../../images/cisla/f57v_rada_ctyrikrat.jpg)

![Comparison: on the left signs from the column of f49v, on the right the sign from the same place of the ring of f57v in all four repetitions](../../images/cisla/sloupec_kruh_srovnani.jpg)

| sign of the column | the same shape in the ring? | place in the row | certainty |
|---|---|---|---|
| `p` | yes: one foot, loops, a hook on the left | 9th (transcription `f f p p`) | certain |
| `o` | yes | 1st | certain |
| `r` ("question mark", line 3) | yes: a question mark with a foot | 4th | certain |
| `@192;` ("two", lines 11 and 18) | yes: a two with a stroke below; the transcription writes it here `r` | 12th | medium to certain; in the second repetition the agreement is complete, in the first the sign has a loop at the top |
| `y` | yes | 15th | certain |
| `e` | rather yes: the sign transcribed `c` is also a `c` open to the right, only larger and with a long straight upper stroke (in the first repetition almost a lying stroke with a hook) | 16th | medium |
| `ɔ` (`@140;`) | **no** | none | certain |

- **`e` and `c` at the 16th place:** the same basic shape, a different size and a different upper stroke. In the column the `e` is so small and pale that more cannot be said.
- **The small arc and `@172;` (17th place):** `@172;` is a fork, the shape "Y" laid on its side, with three arms. It is not an arc. **`@170;`** (13th place) is a low hook with two dots, **`@171;`** (14th place) a large ornamented sign. None of them is the small arc. The only caveat: the small arc in line 14 has a notch in the middle and is so small that anything could be under it.
- **The ring has two "r" and they are not the same.** The transcription writes `r` at the 4th and 12th place. On the scan at the 4th place there is a question mark and at the 12th a two, in all four repetitions. The same difference is made by the column between line 3 and lines 11 and 18. That is the firmest agreement of the two places: both know the two as a separate sign that hardly occurs in ordinary text.
- **Other common signs outside the six:** `k` (column lines 7 and 25, ring 7th place) and `d` (line 22, 3rd place). The `s` of line 8 and `@164;` of line 15 have a loop at the top and a hook below, like the 12th place of the ring in the first repetition; that is a weak resemblance, not an agreement.
- The column has 11 different shapes (`p/f o r 2 y e ɔ k s @164; d`). Of them the ring certainly has 7 (`p o r 2 y k d`), one probably (`e`), three not (`ɔ`, `s`, `@164;`). From the other side: 9 of the 17 places of the ring are not in the column (`l v x m @169;v t @170; @171; @172;`).

### 4. Order

The row of the ring with the numbers of places and under it the six from the column, aligned to the places of the same shapes:

| place | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ring | `o` | `l` | `d` | `r` | `v` | `x` | `k` | `m` | `p` | `@169;v` | `t` | `2` | `@170;` | `@171;` | `y` | `c` | `@172;` |
| column, 1st six | `o` | | | `r` | | | | | `p` | | | | | | `y` | `e` | |
| column, 2nd and 3rd six | `o` | | | | | | | | `p` | | | `2` | | | `y` | `e` | |

The column reads `p o r y e ɔ`, so the places **9, 1, 4, 15, 16** (the first six) and **9, 1, 12, 15, 16** (the second and third). The small arc has no place.

- **In the same order are four of five:** `o r y e` (places 1, 4 or 12, 15, 16 go ascending). Out of order is `p`: in the column it stands first, in the ring only after `o` and `r`. When the ring is read from the 9th place around, `p 2 y e` is in agreement and `o` is out of order. All five at once do not fit at any start.
- **It is not a continuous piece.** Between the common signs there lie in the ring 2, 4 or 7, 5 or 2 and 0 other signs. Only `y` and `e` (15th and 16th place) stand right next to each other in both rows.
- **How often it comes out by chance** (the script goes through all 720 orders of the six and for each looks for the best start of reading the ring):

| how the shapes are paired | common | in agreement | equally good or better orders |
|---|---|---|---|
| by the scan (`r` at the 4th place, or `2` at the 12th place) | 5 of 6 | 4 | 330 of 720, so 46% |
| freely (`r` may be the 4th and the 12th place) | 5 of 6 | 4 | 480 of 720, so 67% |
| if the small arc were `@172;` (the scan does not support it) | 6 of 6 | 5 | 180 of 720, so 25% |

The agreement of order thus proves nothing: almost every second random order is equally good. It is given by the ring being a circle and by there being only five common signs. The order itself says neither "the same row" nor "another row".

One thing is worth recording: the digits start at `o`, and the row without the first sign (`o r y e`) is in agreement with the ring entirely, and when read from its own beginning (place 1 is `o`). It does not escape chance (four signs in agreement at a free start are not rare), but it is the simplest description of what connects the two records: **`o … r … y e` in this order, starting with the sign `o`.**

### 5. Does `o r y e` stand anywhere else?

From the transcription, I looked at the scan only for the fourth ring of f57v.

- **f66r, a column of 34 signs** (`y o s sh y d o f @169; x air d sh y f f y o d s f c @172; x t o @195; l r t o x p d`): `r` is there once, `e` not at all. The only piece is `c @172;` side by side, which is the 16th and 17th place of the ring in the right order (the transcription itself notes it). The pair `y o` is there twice, but in the opposite order from the column of f49v. The row `o r y e` is not there.
- **f76r** (`s d q s o l k r s`): `o … r` in this order, between them `l k`. In the ring the order is `o l d r … k`, here `o l k r`. Nothing.
- **f75v** (`s l l o r s`): `o r` side by side. But those are line ends, not a column of marks, and the pair `or` is common in text.
- **f69r** (`y d o l s`, `ed`): nothing.
- **The fourth ring of f57v** (locus `f57v.5`): on the scan I read from the beginning `o ʌ l r m aiin d @170; c f r y l k x l r @171; ar o ? y t l r d y dar …`. Two places:

![f57v, the fourth ring, two cutouts unrolled into a line: at the top the signs @170;, c, f, r, y; at the bottom o, a pale sign with a dot, y, t, l, r](../../images/cisla/f57v_ctvrty_prstenec.jpg)

  - **`c f r y`** right after each other (the upper cutout). `f r y` is `p r y` of the column without `o`; the `r` here has the shape of a question mark, not of a two. `c` (that is `e`) stands before them, not after them.
  - **`o ? y`** (the lower cutout): a small ring, then a pale stroke with a dark dot at the top, which the transcription reads `r`, then a sign about which the transcription is not sure (`[a:?]`) and which on the scan looks like `y`. If the middle sign were `r`, there would stand `o r y` as in the column. But the middle sign is not a question mark with a foot; uncertain.
  - The fourth ring does not repeat the row, so at most it is short pieces.

The whole row `o r y e` thus does not stand elsewhere as single signs. Pieces: `r y` with `f` before it and possibly `o r y` in the fourth ring of the same page.

### 6. What is drawn on f57v

![f57v, the whole circle; red ticks and numbers show where in the second ring each of the four repetitions of the row begins](../../images/cisla/f57v_ctvrtiny.jpg)

- **Four concentric rings and a centre.** From the outside: the first ring is continuous text (locus `f57v.2`), at its beginning at the upper left there stands outside the circle one word (`dairal`). The second ring is a row of single signs (68 signs). The third ring is text again. The fourth ring is single signs and among them several words. The rings are separated by thin circles. All four start roughly in the same place, at the upper left (about 300° from the vertical clockwise); at the third and fourth there is a short transverse tick or a gap.
- **Inside four figures** to the waist, with heads toward the middle of the sides: at the top (12°), on the right (93°), at the bottom (182°), on the left (270°). The upper one is seen from above or from behind, with ruffled hair and outspread arms. The right one has a face in profile and holds in a hand a round object. The lower is in profile with long hair and a raised hand. The left one has the face turned upward, long hair and a hand stretched down. The figures are drawn in the same ink as the writing and are not coloured, only the hair has a yellowish tone.
- **In the centre** an outline with eight lobes (like a flower or a cloud) and in it a small ring with a dot. Between the centre and the figures there are eight [short inscriptions written like rays](../popisky/f57v.md) (in the transcription four `@L0` and four `@Ro`).
- **Through the page shows** a green drawing from the other side of the folio; it does not belong to the diagram.
- **Four repetitions and four figures.** The row starts with the sign `o` at the angles 307°, 46°, 137° and 221°; the boundaries between the repetitions are thus on the diagonals (303°, 44°, 135°, 220°), in the gaps between the figures. Each repetition thus lies over one figure: the centres of the sections are at 354°, 90°, 177° and 261°, the figures at 12°, 93°, 182° and 270°. The difference is 18°, 3°, 5° and 9°. The row thus corresponds both to four parts of the circle and to four figures, because the figures stand in the middle of the parts. The sections are not exactly equal (99°, 91°, 84° and 86°); the first is the longest and the last two are compressed, as happens when the scribe is running out of room. Above the head of a figure there stands each time the 10th to 12th place of the row (`@169;v`, `t`, the two), so not the beginning or the exact middle.

### 7. The decisive identifications at high magnification and the column on f66r

![At the top e from the column of f49v against the 16th place of the circle and the sign c from f66r; under it the small arc from the column of f49v against the 17th, 13th and 14th place of the circle](../../images/cisla/sloupec_kruh_e_obloucek.jpg)

The scales of the cutouts are not the same, because the scan of f49v has half the resolution. Converted to the same page size, the `e` on f49v is about 20 points wide and 24 high, the sign at the 16th place of the circle about 45 wide and 25 high.

| question | answer | why |
|---|---|---|
| (a) `e` on f49v = the 16th place of the circle (`c`) | **cannot be told, rather no** | the same direction of opening, but different proportions: in the circle a long straight upper stroke (in three repetitions of four), on f49v a round small `c`. Line 5 is only a dot, lines 13, 20, 24 are round |
| (b) the small arc on f49v = the 17th place of the circle (`@172;`) | **no** | a fork against an arc; lines 6 and 21 are clear, line 14 is illegible |
| the small arc = the 13th place (`@170;`) | no | a hook on a line with two dots one above the other |
| the small arc = the 14th place (`@171;`) | no | a large sign with loops across the whole height of the ring |

**The column of signs on f66r against the circle:**

![Signs from the column of f66r against the places of the circle of f57v](../../images/cisla/f66r_kruh_srovnani.jpg)

| sign on f66r | against what | answer |
|---|---|---|
| `c` (22nd sign of the column) | 16th place | **yes, the same shape**: a hook on the left down and a long straight stroke to the right |
| `@172;` (23rd sign) | 17th place | **yes, the same shape**: a fork, most like in the second and third repetition |
| `x` (10th, 24th, 32nd sign) | 6th place | yes |
| `@169;` (9th sign) | 10th place (`@169;v`) | **no.** In the circle it is a large sign of a zigzag loop and a caret. On f66r it is a small pale sign of two short strokes one above the other (below a hook like a small `c`, above it a stroke). By size and by having a mark above it, it is closer to the 13th place (`@170;`), but even that is not an agreement. Uncertain |
| `@195;` (27th sign) | the surroundings of `o`, `l`, `d` | a pale short stroke down and from it an arm to the right with a thickened end. It resembles neither `l` (2nd place, a loop with a crossing) nor `d`. Nearest is the fork from the 17th place, mainly its pale fourth repetition, only smaller. It also resembles the pale sign with a dot in the fourth ring (point 5). **Uncertain** |
| `sh` (4th and 13th sign) | 10th place | the transcription writes `sh`, but on the scan it is not the ordinary `sh`: at the top a loop or a blot, under it two feet and a hook. By construction it recalls the 10th place of the circle (a loop and a caret), but it is not an agreement |

The order: `c` and `@172;` stand on f66r right after each other as the 22nd and 23rd sign, like the 16th and 17th place of the circle. Right after them come `x t o`, so the 6th, 11th and 1st place. The transcriber's note "cf f57v seq." at those two signs thus fits both the shape and the order. If `@195;` were a fork, there would stand on f66r `o @172;` (places 1 and 17), not a sign between `o` and `l`.

**[The column of words on f66r](rada_znacek.md#the-column-of-words-on-f66r)** (15 words to the left of the column of signs, see the picture in section 2):

- **Hand and ink: the same as the text.** The shapes of letters are the same (`8`, `a`, `r`, `y`, gallows with loops) and the words are as large as the text. The colour of the darkest points is 82 to 85 grey levels darker than parchment for the words, 84 to 87 for the column of signs, 88 to 90 for the text; the shade is the same. The saturation fluctuates from word to word (`saly` 76, `qotesy` 108) the same as it fluctuates in the text when the ink is running out in the pen.
- **They stand at certain signs of the column.** By height on the page: `rary` at the 1st sign, `rals` at the 3rd, `qor` at the 5th, `dary` at the 8th, `ykeol` at the 10th, `saly` at the 13th, `salf` at the 15th, `fary` at the 17th, `qotesy` at the 19th, `ykaly` at the 22nd (that is `c`), `doly` at the 24th, `saiin` at the 26th, `qokal` at the 29th, `qolsa` at the 31st, `raral` between the 33rd and 34th. The spacings are 2, 2, 3, 2, 3, 2, 2, 2, 3, 2, 2, 3, 2, 2, so a word at every second or third sign. I see no regular pattern in the alternation of twos and threes.
- **Signs and lines of the text.** In the upper half a sign stands at every line. In the lower third the signs are denser than the lines (9 signs per 8 lines) and do not lie exactly at the height of the lines, so "one sign per line" holds only approximately: 34 signs for 32 lines.

### What follows and what does not

- The circle on f57v and the column on f66r share two rare signs in the same order (`c`, `@172;`). That is certain. The column of f49v does not have this pair: its `e` is at most related to `c` and its small arc is not a fork.
- The column and the ring draw from one stock of marks and both places have the two as a separate sign. That is an observation on the scan, certain.
- That the column is a cutout from the row of the ring or its abbreviated record, the scans do not confirm: one sign is missing, the signs are not next to each other in the ring and the order fits only as it fits for half of the random orders.
- The digits 1 to 5 count from `o`. Whoever wrote them read the row as `o r y e ɔ` and did not count the first sign.

## The three strongest candidates

| candidate | what speaks for it | what against | verdict |
|---|---|---|---|
| **f57v, a row of 17 signs four times** | the only fixed row of different signs in a fixed order; five to six signs are not elsewhere; four repetitions, each above one of the four figures | 17 and 68 mean nothing; `r` and `v` twice in the row; the signs do not compose; next to the row there is nothing to count | [a row of marks](rada_znacek.md) (an alphabet, a key or a marking of sections), not a numeric notation |
| **f49v, the column at the lines** | the six `p o r y e ɔ` three times (shuffling 0 of 2000); someone wrote 1–5 to it from the second sign; signs with which a line does not start | does not number the lines consecutively; the gaps between the sixes irregular; the digits are ordinary Arabic | a repeated vertical row; who added the digits cannot be told from the scan |
| **f66r, a column of signs and words** | a sign at almost every line, a word at every second, looks like a table; shares rare signs with f57v | no order or cycle (repetition as when shuffled) | marks of lines with an irregularly repeating value; may be a datum at a line, cannot be verified |

The number of strokes (`ain`/`aiin`/`aiiin`) is the most tempting, but it did not hold up: a three almost lacks and words on `-a(i)n` are by an order of magnitude more than number words tend to be (12–18% against 0.3–2%).

## What I am not sure about

- **The age of the digits 1–5 on f49v.** From the scan I see only a different appearance of the signs; the shade and saturation of the ink are the same as for the column. If they were original, it would mean that the scribe wrote numbers in Arabic digits and did not use the Voynich script for them. That would change the question; it would be worth looking into the literature or at images in different light.

![Digits from the margin of f49v against the numbers of folios (foliation) and quire marks](../../images/znacky/f49v_cislice_proti_foliaci.jpg)
- **Number words.** The search has a power of around ten percent. "I did not find" here means "I cannot see it". The lists of number words are moreover crude (Italian `sei` is also a verb, `nove` also an adjective, Old Czech spelling fluctuates), so take even the numbers in the calibration loosely to tenths of a percent.
- **Hand 2 and the number of strokes.** The difference between the baths and the herbal (53% against 19% of one stroke) stands on the assignment of pages to hands from the transcription and on 61 words `dain`/`daiin` in the herbal of hand 2. I did not verify it against `SCRIBES.md`.
- **Shapes of rare signs.** On the scan I saw only f57v, f49v, f66r, f76r, f19r and f20r. For the other codes `@NNN;` I rely on the transcription.
- **f66r.** The count of signs (34) and lines (32) I did not compare line by line on the scan; "a sign per line" is approximate.
