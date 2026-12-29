# Fourth independent review: I85, I86 and the summary "Where it stands (8 Oct, morning)"

8 Oct 2026, task "look for what is wrong". It follows the [third review](spojeni_recenze_3.md). I changed nothing, I only read and recounted; my own counts are ad hoc (text as written, lines of paragraphs of at least three words, without f57v and f66r, i.e. the same selection as `scripts/archive/analysis/f66r_column_line_edges.py`; the order test with my own seed, 1,000 shufflings).

**Verdict.** I86 as a measurement holds (the numbers fit, a few words do not carry it), but as a finding it does not hold: it is A28 said differently and the sentence "the left column of the folio carries words from the edges of lines" does not follow from the numbers. I85 holds with a caveat: the script is right and `sa` `l` `y` survives the order test even after counting fifteen words (about 3 %), but both halves of the write-up stand on two readings that exclude each other, and the sentence "the first ring begins with the word `saly` and ends with the word `saiin`" is a reading, not a measurement. The summary counts one observation (two triples of nearly identical words in the column) five times under different names.

## Findings, from the most serious

### 1. I86: 51 % against 12 % is not a fair comparison; the template is the class `-ry`/`-ly` from A28 and adds nothing above it

**What is wrong.** The write-up compares the words of the template with "four-glyph words in general" (12.0 %). But the template means in three quarters "ends in `ry` or `ly`", and it is known of those endings that they stand at the end of a line (A28: `ry`, `ly`; A33: `a`-stems). The right counterpart is other words with the same ending, and against them the template does not stand out.

**Evidence (own count, text as written).**

- Of 182 occurrences of the template 138 end in `y`, 22 in `s`, 12 in `d`, 4 in `g`, 2 in `r`, 2 in `p`.
- All words of the book in `-ry`/`-ly` of any length: last in the line 266 of 546 (**48.7 %**); without the words of the template 192 of 408 (**47.1 %**). The template in `-y`: 74 of 138 (53.6 %).
- By word length in `-ry`/`-ly`: three glyphs 69.4 %, four 53.1 %, five 40.9 %, six 26.2 %. The four-glyph template lies where by length it should lie.
- By ending (template / other words with the same ending): `-ary` 67.7 / 66.1 %, `-aly` 40.5 / 30.9 %, `-ory` 66.7 / 54.8 %, `-oly` 46.5 / 48.7 %.
- The template that does not end in `y` (19 of 44, 43.2 %): all words in `-ls`/`-rs` 35 of 101 (34.7 %; template 7 of 22), in `-ld`/`-rd` 21 of 39 (template 6 of 12), in `-lg`/`-rg` 17 of 18. Again the same.
- The null "for each word of the template another word outside the template with the same last two glyphs and frequency from half to twice", 5,000 draws: template 51.4 % (61 words that have something to compare with), drawn words **51.7 %**, equal or more **53 %**. With the same last three glyphs 51.7 against 47.8 % (29 %).
- Only the same last glyph and four glyphs: drawn words 14.3 %, none of 5,000 draws that high. The last glyph alone thus does not do it, it is done by the pair `r`/`l` + last glyph, which is exactly A28. D16 (`-y` at the end of a line 20 %) is not enough as an explanation.
- By hands the template is above other words in `-ry`/`-ly` only for hand 1 (42 of 89 against 28 of 94), for hand 2 the same (30 of 47 against 88 of 146), for hand 3 below them (14 of 37 against 70 of 151).

**How to fix.** In the write-up, in FAKTA I86 and in the summary replace "51 % against 12 %" with a sentence like: "words of the template stand last in the line in 51 %; other words in `-ry`/`-ly` in 47 % (A28), so the shape of the template adds nothing by itself". Add to the script a column "words outside the template with the same last two glyphs". The state of the row I86: not a new fact, but a note to A28 ("five of seven template words of the column end in `-ry`/`-ly`").

**How much it changes the conclusion.** A lot. Of "a smaller thing came out" in the first sentence of the summary this remains: the column of f66r contains five words in `-ry`/`-ly` and such words stand in the book half of the time at the end of a line, which is known since 5 Oct.

### 2. I86 and the summary: the sentence "the left column of the folio thus carries words from the edges of lines" does not follow from the numbers

**What is wrong.** The sentence is in the summary (line 15 of the working page), in the bold result of the write-up ("the column is thus composed of words from both edges of a line") and in "How to read it". It stands on one word from the end (`dary`) and one common word from the start (`saiin`), and the second is a known phenomenon.

**Evidence.**

- The printout `data/results/2026-10-08_f66r_column_line_edges/f66r_column_line_edges_run.txt`: rare words of the column last in the line 25.0 % against 13.8 % (14.51 %; six forms 4.77 to 18.43 %), first 20.0 % against 14.5 % (26.16 %). The prediction (under 1 %) did not come out; the write-up says so, the summary does not.
- Own count: without `dary` it is 5 of 46 (**10.9 %**, below the average of the book 11.7 %). Of the seven template words five stand in the book; without `dary` they have together 4 line ends of 8 occurrences.
- Both edges at once (last or first), the same null as in the script: 45.0 % against 28.4 % (equal or more **10.2 %**); without `dary` 37.0 against 28.2 % (26 %).
- All ten words of the column that stand in paragraphs: 366 occurrences, last 36 (9.8 %), first 79 (21.6 %), **in the middle of a line 251 (69 %)**. Five words of fifteen are not in paragraphs at all.
- `saiin` first in the line 54 of 118 (45.8 %) is not a property of a word of the column: words beginning with `s` are first in the line in 34.8 %, equally long in `s` in 46.3 %; `sain` 35 of 64, `sol` 37 of 64, `sor` 31 of 50, and `aiin` 1 of 458. That is E3 and E14 (an extra letter before the first word of a line, before `a` it is `s`), also A25. `ykeol` 5 of 14 (35.7 %) against words in `y` 34.3 %: nothing. Only `qor` (6 of 20) is above words in `q` (10.0 %), and that is one word of three chosen after looking.
- "Three common ones from the start" ("How to read it" in the write-up): `qor` has 20 occurrences and `ykeol` 14; common is only `saiin`.

**How to fix.** Strike the sentence from the summary and from the write-up. What can be said: "`dary` stands 10 times of 14 at the end of a line (a word in `-ary`, A28); `saiin` and `ykeol` are first in the line as often as other words in `s` and `y` (E3, E14); the column as a whole does not differ from equally rare words (10 to 15 %)".

**How much it changes the conclusion.** The sentence falls whole. In the summary it is the second of the "two smaller things".

### 3. I85: the order test and the reading of the scan stand on two readings that exclude each other; "the first ring begins with the word `saly` and ends with the word `saiin`" is a reading, not a measurement

**What is wrong.**

- **Three items are readings of the project, not of the transcription.** ZL reads the start of the first ring `v.sal,y.soeos` and the end `sher.s,aiin` (`data/ZL3b-n.txt`, line 2519). `scripts/f57v_reading.py`, lines 28 and 29: `SPLIT` divides `sal` into `sa` and `l`, `JOINED` joins `s` and `aiin`. The write-up of I85 does not say so (it says "three items `sa` `l` `y`").
- **0.6 % holds only for three items.** When `saly` is one word (as the second half of the write-up and the summary claim), it is a whole item, the shuffling preserves it and the order test says about it the same as about `saiin`: 100 %. When it is read as in the transcription (`sal` and `y`), the chance is of the order of 4 % (`y` are in the ring two of the 52 remaining items), not 0.6 %. The summary claims both in one sentence: "holds only `sa` `l` `y` (0.6 %), and on the scan it is rather the word `saly`".
- **The same for "only thanks to marks written next to each other".** The variant "only whole items" (f57v ninth of 26) is computed with `sa`, `l`, `y` separately. With `saly` as one item the average form of the column with whole items of the wheel rises from 0.612 to **0.672** (own count; `saly` 0.50 → 1.00, `sals` 0.60 → 0.75, `salf` 0.50 → 0.75), i.e. by about 0.06 above today's 0.017; that is the level of the first f73v (0.064). The exact rank I did not count (the comparison words move too).
- **"Rather a word" the gaps do not bear.** The printout `data/results/2026-10-08_f57v_ring1_start/f57v_ring1_start_run.txt`: `sa`–`l` 16.7 and `l`–`y` 20.6 points. Gaps inside words are not measured (docstring of the script: "Nothing is tested… The gaps inside a word are not measured"; write-up: "estimated 7 to 10"). 16.7 and 20.6 is two to three times more than the estimate inside a word and half of the median between items (37.3): it lies in the middle. Among the ten smallest gaps are also `soefchees`–`l` 20.6, `okal`–`d` 21.6 and `okees`–`o` 21.6; by the same yardstick those would be the words `soefcheesl`, `okald`, `okeeso`. The smallest gap of the ring (`f`–`o` 5.9) is a certain space in the transcription, so the yardstick itself has an error of a few points. On the picture `images/teorie/f57v_zacatek_prvniho_prstence.jpg` `sa`, `l`, `y` are three groups with visibly wider gaps than inside `soeos` next to it and narrower than before `soeos`.
- **The sentence says no more than I67 and I77.** I67: "1st begins `v` `sa`; 1st ends `sher` `saiin`". I77 (theory 18): "`saiin` and `sa` `l` `y` stand in the first ring right after each other (298° and 312°)". New is only the word "word". Moreover the ring does not begin with `saly` but with the mark `v`, and the gap `v`–`sa` (30.4) is smaller than the median. `saiin` is one of the most common words of the book and the third review found that exactly six circular texts of 26 have it and three have `saly` (f57v, f73v, f68v1).

**How to fix.** In the write-up and in FAKTA I85 say that `sa` `l` `y` is a reading of the project (transcription `sal,y`) and `saiin` too (`s,aiin`), and that 0.6 % holds only under it. Strike the sentence "`saly` is the first word of the ring, `saiin` the last" from FAKTA I85 and from the summary, or replace it with a description ("after the start line stands `v`, then `sa`, `l`, `y` with gaps of 17 and 21 points; the transcription reads `sal,y`"). If it were to be decided, measure the gaps between glyphs inside words of the first ring by the same yardstick and show both distributions. Run the variant "whole items" also with `saly` as an item.

**How much it changes the conclusion.** The core (one place of the wheel and one word of the column) does not change. What changes is that the summary gives as two consecutive confirmations (the order holds; on the scan a word) two things of which only one can hold.

### 4. I85: 0.6 % is the smallest of fifteen; after counting about 3 %. Only along the writing direction `dary` drops out and the whole weakens

**Evidence (own run, 1,000 shufflings, a different seed).**

| | runs in both directions (as the script) | only along the writing direction |
|---|---|---|
| average form, real wheel / shuffled | 0.757 / 0.681 | 0.705 / 0.654 |
| shuffled equal or more | 0.1 % | **1.6 %** |
| words written exactly, real / average of shufflings | 3 / 1.15 | 2 / 1.07 |
| that many or more | 0.1 % | **7.3 %** |
| exactly `saly` | 0.7 % | 0.4 % |
| exactly `dary` | 12.7 % | not possible (nearest `daro`, 0.75) |
| shuffled wheels that have for one of the 15 words an equally rare match | **2.7 %** | **1.7 %** |

- The last row: every shuffled wheel taken as the real one, for each word the share of shufflings with an equal or greater form, the minimum over 15 words. Bonferroni would give 9 %; really it is about 3 %, because six words have 100 % and cannot move.
- The direct estimate fits: `sa` is in the ring once, `l` three times, `y` twice of 53 items; 3/52 × 2/51 = 0.45 %.
- "Words written exactly three or more in 0.5 %" in the printout stands on 5 shufflings of a thousand; I got 1 of a thousand. The order fits, the digit not.
- "It is carried by a single place" is stronger than the table: of the difference 0.074 the family `saly` (`saly`, `sals`, `salf`) carries about 0.039 and the family `dary` (`dary`, `rary`, `fary`) about 0.027. `dary` is `y` `dar` with items in reversed order and along the writing direction it drops out.

**What is in order.** `order_of_items` (`scripts/archive/analysis/f66r_words_from_circles.py`, from line 90) deals items inside a ring including numbered ones, the real and the shuffled wheel go through the same `forms_of` with both directions and the ring is closed in both. I found no error; I reproduced the numbers of the printout (0.757; 0.68; `saly` 0.7 %; `dary` 12.7 %).

**How to fix.** To "0.6 %" write everywhere "the smallest of fifteen words; after counting about 3 %" and add to the script a row only along the writing direction.

**How much it changes the conclusion.** Little: `sa` `l` `y` holds even so (1.7 to 2.7 %). But it is a trace on the edge of the same order as the others in the section "Traces on the edge", not a thing of a different kind.

### 5. The summary: one observation is in it five times under different names

Six of the seven template words are two triples of siblings: `rary`, `dary`, `fary` and `sals`, `saly`, `salf` (the seventh is `doly`). In the summary it stands as:

1. "What holds", first bullet: "`saly` and `dary` have in the column two siblings each one letter apart".
2. "What holds", third bullet: "seven words of the column are one template" and "unusual even against other fifteens".
3. Same place: "and it is a shape of a word from the end of a line" (I86; finding 1).
4. "Traces on the edge", third bullet: "seven words with the template each stand at exactly two signs and five of them end with one of their signs".
5. Same place: "four of those five end directly with the sign at which they stand" (I25).

Further: **`saiin` at the end of the first ring** is in "What holds" (three words written whole) and again in the trace "a sign as a count" (`o` falls on `saiin`); both stand on the join `s,aiin`. **The match of the column with the wheel** is in one bullet three times with a number (0.6 % of drawn columns; 0.6 % of shufflings; first of 26), and all three numbers are carried by `saly`. In the section of theories 14 to 18 the same thing is called "a trace on the edge" (1.8 %), in the summary it stands under "What holds".

**How to fix.** One bullet "in the column there are two triples of words differing by one glyph (`-ary`, `sal-`)" and under it what ties to it. Move the match with the wheel among the traces on the edge, or write its power (I84: 1 : 15 to 1 : 170; order about 3 %).

**How much it changes the conclusion.** A reader of the summary counts five things that hold or are on the edge; independent are two (the triples of siblings; `sa` `l` `y` on the wheel) and even those share `saly`.

### 6. The summary: sentences that say more than the numbers

- **Line 9:** "twenty-two theories"; the table of theories has row 23 (line 73).
- **Line 9:** "the first ring begins with a word of the column" (finding 3).
- **Line 13:** "The folio and the wheel share peculiar signs: 169 … in the third ring and `sh` as a standalone sign (on the wheel only in rings 1 and 3)". In the third ring the transcription has neither: 169 is there the project's own reading of `vo` (FAKTA I71: "a reading of the same night, not a datum of the transcription") and `sh` is `READ` from `{ch'}` (`scripts/f57v_reading.py`, line 30). From the transcription only `sh` in the first ring and both signs in the row are. The summary has no caveat.
- **Line 15:** "other four-glyph words in 12 %": the printout says "all words of four glyphs" (including the template; the difference is small), and above all finding 1.
- **Line 29:** "each about one to thirty up to a hundred"; the bullets under it give 0.60 % and 0.20 % (1 : 170 and 1 : 500) and I77 has for "exactly two signs" 0.56 %. For numbered signs the summary takes the more favourable number: FAKTA I82 has for "two of three at second lines" 5.65 % and 0.60 % only after narrowing to paragraphs at `t`.
- **Line 12:** "That many exact matches have 0.6 %" and "holds only `sa` `l` `y` (0.6 %)": two different nulls with the same number side by side; it reads as one number confirmed twice.

### 7. I86: "consonant" in the script means "not `a`, not `o`"

`scripts/archive/analysis/f66r_column_line_edges.py`, line 101: `word[0] not in VOWELS and word[3] not in VOWELS`, where `VOWELS = ("a", "o")`. A consonant is thus also `y`, `e`, `g`, and the fourth place is `y` in 138 of 182 occurrences. The notion is taken from I77, where it is the same. The write-up should say "the fourth glyph anything except `a` and `o`, in three quarters of occurrences `y`"; then it is visible that it is about the ending `-ry`/`-ly`. Strictly (neither end `y`, `e`, `i`) there remain 38 occurrences in the form clean and 4 in the form careful, so "six forms" measure six times words in `-y`.

### 8. I86: the list "the most frequent" is selected and two numbers of the write-up are not in the printout

- `remotefox_analyza_kola_pokusy.md`, bullet "Shape of the template by forms": "the most frequent `daly` (12 of 22), `dary` (10 of 14), `chory` (7 of 11), `qoly` (5 of 7), `sary` (4 of 6)". By frequency the order is `daly` 22, `dary` 14, **`choly` 13 (at the end 3)**, `chory` 11, **`dals` 8 (3)**, `qoly` 7, `sary` 6, and **`chaly` 5 (0)**. Omitted are exactly the words with a low share.
- The counts by hands (42 of 89, 30 of 47, 14 of 37) and this list are a "quick count" and are not in the printout. I recounted them and they fit; they belong in the script.

## Numbers against the printouts (task 4)

I found no mismatch between a document and a printout. I went through one by one:

- `docs/FACTS.md` line 316 (I85) against `data/results/2026-10-08_f66r_words_from_circles/f66r_words_from_circles_run.txt` and `data/results/2026-10-08_f57v_ring1_start/f57v_ring1_start_run.txt`: 0.122; 0.074; 0.004; 0.041; 2.9; 9th of 26 (0.017); 0.019 (29.72 %); 0.683 against 0.757 (0.2 %); 3 against 1.17 (0.5 %); 0.6 / 12.9 / 100 %; 16.7; 20.6; 4th and 6th of 53; 37.3; 49.1. All fit.
- `docs/FACTS.md` line 317 (I86) against `data/results/2026-10-08_f66r_column_line_edges/f66r_column_line_edges_run.txt`: 64; 182; 51.1 %; 49.4 to 54.4 %; 12.0 %; 10 of 14; 54 of 118; 5 of 14; 6 of 20; 8 words and 60 occurrences; 25.0 against 13.8 % (14.51 %); 20.0 against 14.5 % (26.16 %); 18 and 143; 9.1 against 12.8 %; 17.5 against 14.2 %. All fit.
- `remotefox_analyza_kola_pokusy.md`, both write-ups (ending at lines 2554 and 2586), tables and bullets: they fit, including ranges (4.77 to 18.43 %; 1.2 to 2.8 %; 9.6 to 11.8 %; 50.1 to 54.8 %).
- The working page, theory 22: "6 shufflings of a thousand; `dary` 129", "17 and 21 points, 37, 49": fits.

Two trifles that are not a mismatch of a number with the printout:

- `remotefox_analyza_kola_pokusy.md` line 2545 (and line 1484): "gaps 7, 17 and 20 points, I71" at the three items `sa` `l` `y`; the printout has before `sa` 30.4, then 16.7 and 20.6. "7" is probably the gap inside `sa`, but the sentence does not say so and the number is not in the printout.
- `l`–`y` "6th smallest": 20.6 has also `soefchees`–`l`; it is a divided fifth and sixth place.

## What was not confirmed

- **That I86 is carried by a few words.** Without `daly` 50.6 %, without `daly` and `dary` 48.6 %, without the five most frequent with a high share 45.1 %, without the seven words of the column 49.4 %; at least once at the end of a line stand 43 of 64 types and words with a single occurrence have 19 of 35. The measurement is firm, it just measures A28.
- **That the order test is badly written.** It is not (finding 4).
- **That `saly` along the writing direction drops out.** It does not (0.4 %; after counting fifteen words 1.7 %).
- **That the numbers in the documents do not fit the printouts.** They fit.
- **That the prediction of I85 was written in afterwards.** "f57v among the three highest" is in the docstring and the write-up honestly says what was added after the first run.

## What I went through and how deeply

- **By own count:** I86 whole (template by last glyph, against `-ry`/`-ly`, by length, by ending, three nulls with drawing, without the most frequent words, by hands, the column without `dary`, both edges at once, first in the line against words with the same first glyph); the key numbers also in the other five forms (template in `-y` 49.1 to 54.7 %, all words in `-ry`/`-ly` 48.8 to 51.5 %). I85: the order test in both directions and only along the writing direction, the minimum over fifteen words, whole items with `saly` as an item.
- **By reading code:** `f66r_column_line_edges.py` whole, `f66r_words_from_circles.py` whole, `f57v_ring1_start.py` whole, from `f66r_words_from_wheel.py` only `forms_of` and `likeness`, from `f57v_reading.py` only `JOINED`, `SPLIT`, `READ` and `joined`.
- **By reading and one look at a picture:** the gaps of the first ring. I did not measure the scan; the judgement about gaps is from the printout and from the crop.
- **Only by reading against FAKTA:** traces on the edge (I81, I82, I83), I71, I77, I25.
- **I did not go through:** the bullets "What failed" and "What the tests do not see"; from "What holds" the pairs of marks (`o d`, `o l`, `a r`, `o k`) and the hooks of the fourth ring; the claim "at none of 116 fifteens of labels, at 0.07 % of random ones" (only looked up that it is attributed to the review); the order of the 26 circular texts I did not run again (ten minutes), only the part about the order of items.
