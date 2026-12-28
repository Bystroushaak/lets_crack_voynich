# The column of words on f66r on the fourth ring: review and calibration (8 Oct 2026, morning)

An independent check of finding I70 ("Do the columns of folio f66r follow some ring of the wheel?"). I read the write-ups I70 and I71 in `remotefox_analyza_kola_pokusy.md`, the chapter "The folio opposite the wheel: f66r" on `remotefox_analyza_kola.md`, the whole script `scripts/archive/analysis/f66r_wheel_match.py` with the printout `data/results/2026-10-08_f66r_wheel_match/f66r_wheel_match_run.txt` and the modules from which it takes data (`f66r_figure.py`, `f57v_reading.py`, `f57v_turntable.py`, `f57v_ring_order.py`). I went through the word and item pairs on crops from the scans (`images/teorie/f66r_slova_proti_prstenci4.jpg`, `images/teorie/f57v_kolo_sloupec_slov.jpg`). I did not touch the script or the shared documents.

Calibration: `scripts/archive/analysis/f66r_match_calibration.py`, printout `data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt` (run 8 minutes 13 seconds, one core).

## Conclusion

**Weak.**

- **The number that replaces "about 10 %" is 4.3 % (2.5 to 7.3 %).** That many random folios (13 of 300) give in the same search the rarest comparison at least as rare as f66r. Multiplying by 388 was an upper estimate, because the comparisons hang on each other.
- **That number holds only under a reading that reads two items of the same shape as two different signs.** The item at 70° (`r`) and the item at 24° (`s`) have the same hook on the scan. When both are read the same, 7 words of 15 fit and the rarity is 0.48 to 0.77 %; the rarest comparison of a random folio has median 0.49 %. Under one reading of the hook the finding is thus nothing.
- **A planted match of the same strength the search would find:** 8 planted words of 15 come out as the rarest comparison in 94 % of cases. The test has the power; the result of f66r lies at the edge of what it can tell from chance.

## Review of the script

Findings 10: serious 1, medium 5, minor 4. I found no error in the indices, the direction or in the handling of signs written by number; what I verified is at the end of the section.

### 1. The finding stands on two hooks of the same shape being two different signs (serious)

**Where.** `remotefox_analyza_kola_pokusy.md`, write-up I70: "It does not depend on the reading" and the table under it; the bullet "The item at 70° and the item at 22° have the same shape on the scan". The analysis page, section "The column of words follows the fourth ring" (it is silent about the reading).

**What is wrong.** `rary` fits only when the item at 70° is `r`; `salf` only when the item at 24° is `s` (the transcription has `[s:r]` there). On the crops both items have the same shape (a two with a small arc); `r` at 323° looks the same. The write-up knows it, but writes "one of the two matches therefore depends on how that shape is read" and above it "it does not depend on the reading". The count really hardly depends on the reading (7 or 8), the rarity does:

| measure or reading | fits | at shuffled words | equal or more | times 388 |
|---|---|---|---|---|
| begins or ends with an item (the measure of the write-up) | 8 of 15 | 4.5 | 0.033 % | 13 % |
| items at 70° and 24° both `s` (same shape) | 7 of 15 | 4.5 | 0.770 % | 100 % |
| items at 70° and 24° both `r` (same shape) | 7 of 15 | 4.4 | 0.477 % | 100 % |
| `r` and `s` one sign on the wheel and on the folio | 8 of 15 | 5.2 | 0.228 % | 88 % |

The rarity differs between readings seven to twenty-five times. The original table says the same (0.26 %, 0.20 %, 0.52 % for the faded `l`), only it was not counted on: after multiplying by 388 it is 78 to 100 % for all three readings. The calibration confirms it from the other side: the rarest comparison of a random folio has median 0.49 %.

**Verified by.** `data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt`, section "For the review", 100,000 shufflings per line; crops from the scan.

**Proposed rewrite.** "The count of matches hardly depends on the reading (7 to 8 of 15), the rarity does: 0.03 % holds only if the items at 70° and 24° are two different signs. They have the same shape; under one reading of both it is 7 of 15 and 0.5 to 0.8 %, that is an ordinary result of a search." It could be decided only by shape: compare both hooks with `r` in the row (there `r` is eight times and `s` not once) before anyone looks at which word it helps.

### 2. "About 10 %" is a multiplication and comes out too high (medium)

**Where.** Everywhere "after counting the search about 10 %" stands: `remotefox_analyza_kola_pokusy.md` "In brief", the table "What is measured", the result of write-up I70; the analysis page ("about one in ten"); `docs/FACTS.md` I70.

**What is wrong.** The comparisons are not independent (the fourth ring lies wholly inside the field "all rings in a row", steps +1 and −1 share a table, lines and their first words too) and the counts are integers, so the share of shufflings is cautious. Measured on 300 random folios: 4.3 % (2.5 to 7.3 %). With 400,000 shufflings the rarity of the comparison itself is 0.0307 % (123 cases), the multiplication would give 11.9 %.

**Proposed rewrite.** "… after counting the search 4 % (2.5 to 7 %; 13 of 300 random folios)."

### 3. The measure gives every word two chances and neither half alone shows anything (medium)

**Where.** Write-up I70, result and limits ("I chose the measure 'begins or ends' for the recount by what the search found").

**What is wrong.** Of the eight matches four begin with an item (`rary`, `salf`, `fary`, `doly`) and four end (`ykeol`, `saly`, `saiin`, `raral`). No rule says when a word has to begin with an item and when end, and each half separately is ordinary:

| measure | fits | at shuffled words | equal or more |
|---|---|---|---|
| only begins with an item | 4 of 15 | 2.9 | 11.563 % |
| only ends with an item | 4 of 15 | 3.4 | 34.647 % |

The caveat in the limits of the write-up misses: for a single sign against a word the rule of the search (`fits`) is the same as "begins or ends" (`edge`), so the measure was not chosen after the finding (0.0307 % under `fits`, 0.033 % under `edge`). The weakness is in the measure itself, not in its choice.

**Proposed rewrite of the limits.** "The measure gives a word two chances (start, end); 4 words begin and 4 end, and only starts or only ends give 4 of 15 (12 % and 35 %)."

### 4. "The three rarest say the same" is one alignment twice and one other (medium)

**Where.** Write-up I70: "Worth attention is only that the three rarest say the same: the fourth ring, counterclockwise, and that for the words of the column and for the signs of the column."

**What is wrong.** The first two rows of the table are the same alignment: place 176 of the field "all rings in a row" is item 16 of the fourth ring (55 + 72 + 33 + 16). The third row (the column of signs) is a different mapping: 34 signs lie on 28 single signs of the ring (items that are words are skipped, and six places are used twice) from a different place. Both alignments together put a sign at most 15° from its word for 5 signs of 34: the first word lies at 70° and its signs at 301° and 286°, the fifteenth at 315° and its sign at 146°. Common is only the label "fourth ring, step −1".

How much that label weighs: on random folios both columns point to the same ring and the same step in 20 runs of 300 (6.7 %), i.e. like a random choice of sixteen possibilities.

**Proposed rewrite.** "The column of signs has its rarest comparison on the same ring and in the same direction (0.8 %; by chance both columns agree on ring and step in 7 % of folios), but it is a different alignment: the sign does not lie at its word."

### 5. The common piece `s` `f` `c` `172` has 170 on the ring, not 172 (medium)

**Where.** Write-up I70: "The longest common piece … (numbered signs as one): `s` `f` `c` `172`; … in 1.1 %". The function `signs_on_ring()`.

**What is wrong.** The measure "numbered signs as one" equates every sign written by number to every other (169 = 170 = 171 = 172 = 195) and the printout prints only the side of the column. On the ring stand `s` `f` `c` `170`; sign 172 is not in the fourth ring at all, which write-up I71 itself says ("170 and 171 are in the fourth ring and here they are not"). The exact match is `s` `f` `c` and that comes out in 14.1 %.

**Proposed rewrite.** Drop the row with 1.1 %, or write "`s` `f` `c` and then a sign written by number (in the column 172, on the ring 170)".

### 6. "A word as a sign of the ring, a core and a sign from the column" is stronger on the analysis page than in the write-up (medium)

**Where.** The analysis page, the bold bullet "Three words are composed like the examples in the third ring" with a table; write-up I70 ("Three words and 4 %; chosen after looking").

**What is wrong, three things.** (a) The page gives neither 4 % nor that it was chosen after looking. (b) `rary` and `salf` are exactly the two words that share the same hook (finding 1); under one reading of the hook at most two words of three remain. (c) Two of the three words end in `y`, with which 7 words of the column of 15 end and which stands in the column of signs four times; the null holds this, but 4.04 % is counted already at an alignment that was found by a search.

**Proposed rewrite.** On the analysis page add to the bullet "(three words; at a new dealing of signs that many or more in 4 %; we noticed it only after the alignment)".

### 7. The search was wider than 388 comparisons (minor)

The section "What did not come out (quick counts outside the script, without a printout)" lists further tries of the same night: the longest common subsequence with five fields forwards and backwards, groups (five measures, both orders, both directions), rays, turns. Inside the script there are extra choices (`f` and `p` as one sign, "first or last three glyphs", step by every other). The calibration measures the family of the script; 4.3 % is therefore a lower estimate of how often the whole night would find something this rare.

### 8. "12 under 5 % against the expected 19" compares with an upper bound (minor)

The counts of matches are integers, so "equal or more" falls under 5 % for fewer than 5 % of comparisons; 19 is not an expectation but a ceiling. The sentence "the search did not give more rare matches than chance gives" holds, by how much fewer than the ceiling is usual I did not measure.

### 9. The same number three ways (minor)

The rarity of the main comparison is in one write-up 0.026 % (50,000 shufflings, 13 cases) and a table below 0.06 % (10,000 shufflings, 6 cases); with 400,000 shufflings 0.0307 % (123 cases). The angle of the second item with a hook is 22° in the docstring, 22° in the sentence of the write-up, 24° in the table; the first is 67° in the docstring and 70° elsewhere.

### 10. `air` and 195 in the column of signs (minor)

`air` is in the script one item of one "sign" (`('air',)`), which equals nothing and never fits. Sign 195 does not equal 172, although I71 says it is the same sign. The column of signs thus has 32 places that can fit. The fourth ring is affected by neither (172 is not there); it can show only for the row and the third ring, where 172 stands.

### What I verified and is in order

- **Indices and direction.** Word *k* lies at item 16 − *k* of the fourth ring (from `r` at 70° to `l` at 315°), the table in the write-up matches the tokens. Angles grow clockwise and the ring is read clockwise (verified on the picture of the wheel), so "counterclockwise" is correct.
- **The null of the search** takes the best start also for shuffled folios; nothing is shifted by one.
- **Signs written by number:** `@169;v` in the row splits into `169` and `v` (the row has 72 items), `vo` in the third ring into `v` and `169`, `@170;` and `@171;` in the fourth ring are one sign. Into the stretch of fifteen items falls only 170 and it does not fit.
- **Two-glyph items:** `vs`, `ar` in the first and `yf`, `vo` in the third ring are two marks; `ar` in the fourth ring is a word. It is a choice by `f57v_reading.py`, the stretch is not affected.
- **Reading on the scan:** `ykeol` and `l` (38°), `saly` and `y`, `fary` and `f`, `doly` and `d`, `saiin` and `aiin` fit also by eye. `l` at 315° is a pale cross without a loop (the write-up says so; as `x` 7 of 15).
- **My search gives on the real folio the same as the original:** 388 comparisons, 8 and 4.5, 8 and 4.6, 8 and 5.0, 40 and 34.3.

## Calibration

The same family of comparisons as `search()` (fields are built the same, the rule `fits` is imported), run on folios and wheels that do not belong together. The bar is the rarity of the rarest comparison of the real folio, 0.0307 %.

**Control folios and wheels:**

- **Random folio:** 15 words from a pool of 4769 words (labels of other pages and words that stand in paragraphs at most three times), each of the same length as the word of the column and, like it, beginning and ending (or not) with a sign that is on the wheel; 34 signs from 530 freely standing ones (`s` 199, `y` 85, `r` 75, `o` 61, `l` 43, `d` 21, …); 32 consecutive lines of the text of language B from elsewhere.
- **The real column of words in random order:** the null of the search itself; the rest of the folio real.
- **The real column of words in another alphabet:** every glyph replaced by another from the same frequency band (six common, eight rare), so the families `rary` `dary` `fary` and `sals` `saly` `salf` remain.
- **The fourth ring in random order** against the real folio.
- **Circles of other pages** (23 pages with a circle of at least 15 items) as the wheel against the real folio. No other circle in the book has a row of single signs (at most 8 of 47), so this check is weak: it compares words with words.

| check | runs | comparisons per run | median of the rarest | the rarest at least as at f66r | interval 95 % | the rarest under 0.1 % | column of words at least 8 of 15 | most words, average |
|---|---|---|---|---|---|---|---|---|
| random folio (words, signs, lines) against the wheel | 300 | 389 | 0.49 % | 13 (4.3 %) | 2.5 to 7.3 % | 12.7 % | 17 (5.7 %) | 6.3 |
| the real column of words in random order | 4,000 | 388 | 0.78 % | 13 (0.3 %) | 0.2 to 0.6 % | 0.9 % | 48 (1.2 %) | 6.0 |
| the real column of words in another alphabet | 3,000 | 377 | 0.78 % | 15 (0.5 %) | 0.3 to 0.8 % | 1.6 % | 256 (8.5 %) | 6.3 |
| the real folio against the fourth ring in random order | 300 | 388 | 1.56 % | 3 (1.0 %) | 0.3 to 2.9 % | 3.0 % | 6 (2.0 %) | 6.2 |
| the real folio against circles of other pages | 23 | 191 | 1.37 % | 1 (4.3 %) | 0.8 to 21.0 % | 13.0 % | 4 (17.4 %) | 4.1 |

- **The main number is the first row: 4.3 % (2.5 to 7.3 %).** Only there the whole folio changes, so the whole search is counted. In the other rows only a part changes (the column of words, the fourth ring) and the rest of the search is the real folio, which itself has nothing rare; those numbers say how often such a rare match comes out in that part.
- **The families of words did not cheat the null.** The column in another alphabet reaches the bar in 0.5 % (0.3 to 0.8 %), the column in random order in 0.3 % (0.2 to 0.6 %); the intervals overlap.
- **"At least 8 of 15" itself is a coarser measure:** random folio 5.7 %, the column in another alphabet 8.5 % (a substitution can give a common word ending to a common sign of the ring; the share of shufflings takes this into account, the bare count does not).

**Where on random folios the rarest comparison lies:**

| field of the folio | runs where it is the rarest | share |
|---|---|---|
| text word by word | 75 | 25.0 % |
| second words of lines | 50 | 16.7 % |
| signs of the column | 44 | 14.7 % |
| lines | 43 | 14.3 % |
| first words of lines | 36 | 12.0 % |
| last words of lines | 35 | 11.7 % |
| words of the column | 17 | 5.7 % |

Of the 13 runs that reached the bar, 12 are in lines and text and one in the column of signs; in the column of words none. On the fourth ring alone the rarest comparison lies in 45 runs of 300 (15.0 %).

**A planted match** (into the column of words of a random folio, 80 folios, a match with the fourth ring from a random place in a random direction):

| planted words of 15 | then fit at the planted place, average | is the rarest comparison of the search | at least as rare as at f66r | median share of shufflings |
|---|---|---|---|---|
| 4 | 5.2 | 4 of 80 (5 %) | 2 of 80 (2 %) | 28.125 % |
| 6 | 6.8 | 27 of 80 (34 %) | 7 of 80 (9 %) | 1.953 % |
| 8 | 8.7 | 75 of 80 (94 %) | 49 of 80 (61 %) | 0.020 % |
| 10 | 10.4 | 80 of 80 (100 %) | 80 of 80 (100 %) | 0.000 % |

- **The search finds a match reliably from 8 planted words of 15** (94 % in first place), at 10 always. Six words it finds in a third of cases, four not.
- **The real folio has 8 of 15 and a rarity of 0.03 %,** that is what 8 planted give (median 0.020 %). If the column really followed the ring only by half, it would look like this. But it looks the same for one random folio of twenty-three.

**What a smaller number of shufflings does to the precision.** The original search gives every comparison 400 shufflings. Here a comparison ends as soon as 4 shufflings reached its count, up to 2048 shufflings; the others go to 20,480, or to 12 such. An ordinary comparison therefore has a coarse share (four cases of several tens, error around half of the value; the median in the table is only of the order of magnitude). A rare comparison is on the contrary counted more finely than originally: whether it is under the bar is decided as with 20,480 fixed shufflings (at most 6 cases). Comparisons that are really that rare are ended early under 1 %. For the main number the error from the number of folios (13 of 300) therefore prevails, not from the shufflings.

## What the calibration does not capture

**Makes the finding more credible:**

- **Both columns point to the same ring and direction.** By chance in 6.7 % of folios. The calibration counts only the one rarest comparison, this does not enter it. Its weight is reduced by finding 4: the sign does not lie at its word.
- **The hit is in the column of words, not in lines.** Whoever had said in advance "the column of words against the wheel" has a family of 56 comparisons and chance 0.3 to 0.5 %. But the task of the search was "everything into fields", so the honest family is the whole and the number is 4.3 %.
- **Parchment and signs 169 and 172** say that the folio is connected with the wheel. That is the reason why it was searched, not evidence of this alignment.

**Makes it less credible:**

- **The reading of the hooks** (finding 1). The calibration takes the reading as given; under one reading of both items the finding disappears.
- **`saiin` on the single `aiin` stretch** is one of the eight matches and is already in the number; at a given alignment a word falls on a given item in 1 case of 15. `saiin` is moreover a common word (outside f66r 126 times, `aiin` 503 times), not a peculiarity of this folio.
- **Two chances per word without a rule** (finding 3) and **tries outside the script** (finding 7).
- **Direction.** The column goes against the writing direction of the ring and the first word lies furthest from its start; the stretch starts at the third item, not the first. The search predicted none of this.

## Limits

- One folio and one wheel; there is nothing to repeat it on. Closest is the column on f49v: the same search against the wheel, with the measure and direction stated in advance.
- Random folios have signs from a pool where `s`, `y`, `r`, `o`, `l` prevail; the column of f66r is more varied (`f`, `x`, `t`, signs written by number). The lines are from the text of other hands.
- 300 folios give an interval of 2.5 to 7.3 %; a narrower one would need more runs, not more shufflings.
- The planted match is planted by the rule of the search itself ("fits"), without copying errors; a real relation of another kind (for example a word composed of two items) the search would not see.
- The check with circles of other pages stands on 23 pages and on the rule word against word; about a row of single signs it says nothing.
- The shape of the hooks I judged from crops on the picture, not by measurement.

**Files:** `scripts/archive/analysis/f66r_match_calibration.py`, `data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt`
