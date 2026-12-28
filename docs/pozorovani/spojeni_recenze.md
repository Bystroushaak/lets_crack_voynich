# Independent review of the night write-ups I67 to I76 (8 Oct 2026, morning)

Task: look for what is wrong. I read the rows I67 to I76 in `docs/FACTS.md`, their write-ups in `remotefox_analyza_kola_pokusy.md`, the section of 8 Oct 2026 in `CHANGELOG.md`, the working page `remotefox_analyza_spojeni_dokumentu.md`, the chapter on f66r in `remotefox_analyza_kola.md`, the scripts and printouts. I touched no scripts, printouts or documents; this file is the only one that I wrote.

My own check counts (ad hoc, outside the repository, `/home/bystrousak/.claude/jobs/18963875/tmp/check_*.py`; they import functions of the scripts, they overwrite nothing) are marked at the findings **"own count"**. What is only from reading the code and the printout is marked **"by reading"**.

## In brief

- **I found no error in the code that would change a result in any of the ten write-ups.** All findings are sentences stronger than the numbers, counting the same thing twice, a check that does not carry the conclusion, and numbers or sentences that do not fit the printout.
- **One write-up has a title that does not hold:** I71 ("the column of signs takes from the marks of rings 1 and 3, not from the row").
- **Two conclusions "no" are stronger than their check:** I75 for hand 1 and I74 for the fourth ring. For I75 I found by my own count what the trace for hand 1 stands on; with it I74 and I75 can be reconciled.
- **One "the same for all hands" (I76) stands on a test that did not see a planted rule.**
- **Two suspicions were not confirmed** (the null of I75 does not favour the real wheel; the template of seven words is not an artefact of choice after looking). They are at the end.

## Findings, from the most serious

### 1. I71: "the column of signs takes from the marks of rings 1 and 3, not from the row" does not hold (serious)

**Where.** `docs/FACTS.md:302`; `remotefox_analyza_kola_pokusy.md:1461` ("takes from the marks of rings with text, not from the row"), `remotefox_analyza_kola_pokusy.md:46`, `remotefox_analyza_kola_pokusy.md:348`; `CHANGELOG.md:21`; `remotefox_analyza_spojeni_dokumentu.md:11` in the section "What is given" ("`sh`, 169 and 172 are on the wheel only there"); `remotefox_analyza_kola.md:959`.

**What is wrong.**

- **169 and 172 stand in the row, each four times.** The sentence "are on the wheel only there" on the working page is untrue; FAKTA says it correctly ("outside the row"), but the title claims "not from the row".
- **The row covers the column better than rings 1 and 3** (own count, reading of the wheel from `f57v_reading.py`, `f` and `p` separately, as `f66r_wheel_match.tokens` takes them):

| from where on the wheel | signs of the column that stand there as a single sign (of 34) | kinds (of 16) |
|---|---|---|
| row | 28 | 12 |
| 3rd ring, marks (with `vo` read as `v` and 169) | 27 | 10 |
| 4th ring, signs | 27 | 10 |
| 1st ring, marks | 23 | 8 |

- **Against "from the row" speak four signs of the column** (`sh` twice, `s` twice), **against "from rings 1 and 3" three to four** (`c` and twice `t` are not among the marks of rings 1 and 3 at all; `p` neither, unless taken as `f`). It is undecided, not "not from the row". And if the hooks of the wheel are one sign, as the review of I70 says over the picture `images/teorie/f57v_hacky_r_s.jpg`, then the `s` of the column may be the `r` of the row and against the row only `sh` remains.
- **The analysis page says the opposite one paragraph above:** `remotefox_analyza_kola.md:916` ("27 of them are signs of the row of seventeen") and `:918` ("above 169 stands `f` and above 172 stands `c`, exactly as in the row … whoever wrote that column had the row from the wheel before them"). Both sentences are on the same page as `:959`.
- **169 in the third ring is a reading of the same night** (a loop of a few points' size in place of `o` in `vo`), not a datum of the transcription. Without it 169 is on the wheel only in the row.
- **The order of the column goes neither along the row nor along the rings** (own count, neighbouring pairs of the column that are neighbours also on the wheel, against a shuffled column): row 2 of 33 (`f 169`, `c 172`; shuffled 0.9; 22 %), marks of the 1st ring 2 (3.4; 90 %), of the 3rd ring 2 (2.7; 78 %). The only thing visible are exactly those two pairs with a numbered sign, and those are from the row.
- **A quick count that the script did not confirm stays in the write-up:** `remotefox_analyza_kola_pokusy.md:1488` "words in the line under a sign begin with it in 10.0 % against 5.3 % (0.2 %)". The same was measured by `f66r_line_parts.py`: 25 against 15.6, that much or more in 3.4 % (`data/results/2026-10-08_f66r_line_parts/f66r_line_parts_run.txt:214`), from both sides 6.8 %.
- **Numbers in the FAKTA row without a script and printout** (0.469 against 0.494; 0.98 against 0.98; 13 to 98 %). The row admits it, but it violates the rule "numbers are copied from a printout".

**How to fix.** The title of I71 and the sentences in five places: "The column of signs has `sh` (on the wheel only in rings 1 and 3) and 169 and 172 (in the row and in the third ring); where it takes them from cannot be decided: 28 of its 34 signs stand in the row, 27 in the third ring, and both numbered signs stand in the column right after their neighbour from the row." On the working page take it out of "What is given". Replace the sentence with 0.2 % by the number from I72. Recount the quick counts with a script, or take them out of FAKTA.

**How much it changes the conclusion.** A lot for I71: from "takes from rings 1 and 3" only "`sh` is on the folio and in rings 1 and 3" remains. "`169v` are two signs" is not affected. On the working page the second bullet of "What is given" stands on I71.

### 2. I75: "the seam is not a step along a ring" does not hold for hand 1 by the yardstick of its own check; and the trace for hand 1 stands on one convention of reading (medium to serious)

**Where.** `docs/FACTS.md:306`; `remotefox_analyza_kola_pokusy.md:2284` (the bold result) and the bullet about the fourth ring under it; `CHANGELOG.md:15`; `remotefox_analyza_spojeni_dokumentu.md:19` and `:52`.

**What is wrong (by reading).** The check says that a planted step is "found" when shuffled wheels reach the real one in 1.0 % (`data/results/2026-10-08_wheel_rotation_search/wheel_rotation_search_run.txt:86`, 12.8 % of replaced words) and "at the edge" at 5.0 % (`:85`, 6.6 % of words). The seam of hand 1 has in the same part of the family 1.20 / 2.25 / 11.50 / 27.95 / 0.95 / 0.50 % and the row 1.65 % (`:266`). Hand 1 thus lies exactly where the check reports a find of a step at 7 to 13 % of words. The sentence "for a step along a ring it holds down to 7 to 13 % of words" and the bold "does not come out better … nor as a step along a ring" do not claim that rightly for hand 1; it holds for hands 2 and 3 (52 to 81 %, row 69 %) and for hand 5 (14 to 89 %, row 55 %; `:267` to `:269`). The write-up mentions the trace, but separately from the verdict, and the verdict is without a caveat.

**What my own count adds.** I recounted the same part of the family (seam, step along a ring) for hand 1 with 1,000 shuffled wheels:

| the output is read | six forms of the text | average | shuffled wheels with an average equal or smaller |
|---|---|---|---|
| from a sign and from the first glyph of a word of a ring (as the script does it) | 1.6 / 2.8 / 12.1 / 28.1 / 1.5 / 1.0 % | 7.8 % | 2.4 % |
| only from a single sign | 17.7 / 20.5 / 35.7 / 31.9 / 18.7 / 31.2 % | 25.9 % | 17.0 % |

- **The first row is a repetition of the printout** (there 1.65 and 2.40 %), so the count fits.
- **The trace "fourth ring, step +2" for hand 1 stands entirely on the convention that a word of a ring gives as output its first glyph** (`y` → `t` through `teodar`, `r` → `a` through `aiin` and `ar`). Without it there is nothing. The script has that convention in its docstring ("an output read off a word of a ring is that word's first glyph"), the write-up does not say it at the trace.
- **With it I74 and I75 can be reconciled:** I74 takes only sign against sign and for the same step +2 of hand 1 gives 64.8 % (`data/results/2026-10-08_scribe_transitions/scribe_transitions_run.txt:1866`). The documents do not have the two results side by side.

**Further weaknesses of the check (by reading).**

- **One realization for each share, only hand 3, only text as written, only a step along the row.** The limits "13 %", "37 %" and "1.4 %" are each from one planted text. A step along the fourth ring (35 places, five `l`, three `r`, three `s`) was not planted, and exactly there lies the trace.
- **"The row covers about half of the signs of the text"** (`remotefox_analyza_kola_pokusy.md`, limits of I75): the rule needs both ends of the seam on the row, and that is for hands 1, 2 and 3 only 34 to 39 % of seams, for hand 5 42 to 47 % (`data/results/2026-10-08_wheel_rotation_search/wheel_rotation_search_run.txt:47` to `:76`, column "both"); half is only the first sign.

**How to fix.** The verdict: "For hands 2, 3 and 5 a step along a ring no (down to 7 to 13 % of words, measured by one planted text of hand 3). For hand 1, which wrote the wheel, the fourth ring with step +2 came out at the level that the check gives a planted step at 7 to 13 % of words (1.7 to 2.4 %); but it stands on a word of a ring giving its first glyph, and only among single signs it is not there (17 %, and I74 65 %). Not predicted, one hand of five groups." Repeat the check on at least ten planted texts and with a step along the fourth ring.

**How much it changes the conclusion.** For hands 2, 3 and 5 nothing. For hand 1 the "no" changes to "a weak trace dependent on a convention"; for theory 2 on the working page it means that a step along the fourth ring for hand 1 stays open too, not only two rings against each other.

### 3. I76: "the same for all hands" stands on a test that did not see a planted rule for the wheel's pairs; "in written order" the numbers do not carry (medium)

**Where.** `docs/FACTS.md:307` (title without a caveat); `remotefox_analyza_kola_pokusy.md:2268`; `CHANGELOG.md:14`; `docs/pozorovani/spojeni_dvojice.md:7`, `:12`, `:268`; `remotefox_analyza_spojeni_dokumentu.md:28`.

**What is wrong.**

- **The test "hand 1 minus hand 2" has no power for adjacency (by reading).** The rule "after a write b inside a word" planted with the wheel's pairs into a fifth of the lines of hand 1 (2,712 rewrites) moves the difference against hand 2 only to +0.10 with p 0.231 (`data/results/2026-10-08_mark_pairs_in_text/mark_pairs_in_text_run.txt:1868`); the summary of the check has for "difference against hand 2: wheel" in the column of adjacency "no" (`:2052`). The level of the wheel is namely already without intervention 0.79 and has nowhere to grow. The sentence "hand 1 does not differ from hands 2 and 3" is thus a negative result without a passed check, by the rules of the project "weak", not a fact. In the notes the "no" is in the table, in the conclusions not.
- **For the test of the group the check for the wheel and adjacency is "already without intervention"** (same place): it says nothing about what the test would see. FAKTA writes "a planted rule in a fifth of lines is seen for adjacency"; that holds only for the false wheel.
- **"In the order in which they are written on the wheel" the numbers do not carry.** The reversed order has for hand 1 the level 0.72 / 0.72 / 0.63 / 0.62 / 0.61 / 0.66 (`:121`), only with a higher p. My own count of the difference written minus reversed order against the same set remapped onto other signs: hand 1 +0.07 (p 0.51) and +0.13 (0.21), hand 2 +0.08 (0.42) and +0.15 (0.17), whole text +0.02 (0.85) and +0.11 (0.30); the first number text as written, the second separate words. Moreover `l o` and `d o`, as they stand on the wheel, lie at the middle or below it (0.35 to 0.65 and 0.38 to 0.50); high is `o l`, which is added to the set only by the triple `d o l`. Four of ten pairs of the set are two pairs in both orders (`o d` and `d o`, `l o` and `o l`), so "written" and "reversed" overlap largely.
- **The title of FAKTA and the bold sentence in `CHANGELOG.md` say it as a finding, the write-up one line further says "multiplied by 1,288 families it is 1".** Both cannot hold at once: either the measure was stated in advance (the docstring names it, then 1,288 is not multiplied and p is 0.004 to 0.036), or not (then the title must not stand without a caveat).

**What holds (own count).** Adjacency itself is firmer than the write-up says: against false wheels remapped only onto similarly frequent signs in similar places of a word (3,000 remappings) the level of the wheel is reached in 0.0 % (hand 1, as written), 0.5 % (hand 1, separate words), 0.7 % and 0.4 % (hand 2), 5.8 % and 0.5 % (whole text). So it is not by frequencies of signs. I reproduced the level of hand 1 (0.783, p 0.0109; printout 0.78 and 0.011).

**How to fix.** "Pairs of marks from the wheel are neighbours inside words in the text (in both orders; the written order does not differ from the reversed). Whether hand 1 does it more than the others, the test cannot tell: a rule planted into a fifth of the lines of hand 1 was not visible in the difference of hands." Decide whether 1,288 is multiplied, and write only one.

**How much it changes the conclusion.** The core (they are common neighbouring pairs of writing) holds and is firmer. "The same for all hands" falls as a measured fact, and "in written order".

### 4. I70 and theories 4 and 5: what stands on the alignment that the write-up itself marked as chance is still written as given or "partly"; in the write-up there remain sentences that contradict each other (medium)

**Where and what.**

- **`remotefox_analyza_spojeni_dokumentu.md:12`, section "What is given":** "Three words of the column are a sign of the fourth ring, a core and a sign standing next to the word", without a caveat. It is counted on the alignment from I70 (the bullet above it declares it chance), comes out in 4.04 % without multiplying (`data/results/2026-10-08_f66r_wheel_match/f66r_wheel_match_run.txt:56`), it was chosen after looking, and `rary` and `salf` are exactly the two words that share one hook, so they cannot both hold at once. The previous review pointed that out to the analysis page (corrected there, `remotefox_analyza_kola.md:937`), the working page stayed.
- **Theory 4, state "partly … the first place is filled by a sign from the wheel" (`:21` and the bullet under the table of the template):** "four times of seven" are four words that begin with their item, i.e. the row "only begins with an item: 4 of 15, 11.563 %" from the calibration (`data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt:27`); under one reading of the hook three. "Of twelve places where the item is a letter, the word carries it eight times" is the same number 8 of 15 from I70 given as 8 of 12; the null of I70 (shuffling of words) already counts the three impossible places. Theory 4 thereby got nothing new and "partly" for that half has nothing to lean on.
- **`remotefox_analyza_kola_pokusy.md:1453` (limits of I70):** "A planted check there is not: I do not know how often such a search finds an equally good match on another column of words. No review." Twenty lines above (`:1427` to `:1451`) are the calibration and the review.
- **`EXPERIMENTY.md:577`:** still "a trace, the best of 388 comparisons".
- **One number in four forms** in one write-up: "under 0.25 %" (`remotefox_analyza_kola_pokusy.md:1336`), 0.026 % (`:1351`), 0.06 % (`:1382`), 0.0307 % (`:1427`); and `r`≡`s` once 0.26 % (`:1383`), once 0.23 % (`:1447`). They are different runs of the same; the previous review pointed it out, it stayed.
- **`docs/FACTS.md:301`:** "column of signs against the 4th ring: 8 of 34 (0.8 %)" and "3 of 4 (4.0 %)" stand in a row without multiplying; the first is one of 388 comparisons.

**The verdict "at the level of chance" is stated more firmly than the calibration bears (by reading).** The calibration gives 4.3 % (2.5 to 7.3 %), that is a number that is counted elsewhere the same night among "under 5 %". 8 planted words of 15 give a median 0.020 % and the real folio has 0.03 % (`data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt:93`): the folio looks the same as a planted match of half strength and as one random folio of twenty-three. The notes of the calibration say it exactly; the title of I70, the working page (theory 3: "no") and `CHANGELOG.md:19` make of it "at the level of chance" and give 4.3 % as the reason. The reason is different: the reading of the hooks at 70° and 24°. That is a judgement by eye from crops (the review says so about itself), not a measurement. I looked at `images/teorie/f57v_hacky_r_s.jpg`: the hooks at 24° and 70° I cannot tell apart, so I accept the objection; but it remains a judgement from a picture.

**How to fix.** The state of I70: "undecided: 4 % under the reading of the transcription, nothing under one reading of the hook; it would be decided by the shape of the hooks measured in advance". Take the three composed words out of "What is given". Split theory 4: the template of seven words holds (see "What was not confirmed"), "the first place is filled by a sign from the wheel" is I70 and has the same state. Delete `remotefox_analyza_kola_pokusy.md:1453` and correct `EXPERIMENTY.md:577`. Leave in the write-up one number (0.0307 % of 400,000 shufflings).

**How much it changes the conclusion.** The direction does not change (I70 is not a finding). The strength of the word changes: "chance" to "undecided", and with it the weight of everything that leans on I70 or is rejected by it (theories 1, 4, 5 and the third trace of I75).

### 5. I74: "not even the fourth ring" is a "no" from a test that does not see there even a rule in half of the pairs; the sentence about what the band carries does not fit the printout (minor to medium)

**Where.** `docs/FACTS.md:305` (title without a caveat); `remotefox_analyza_kola_pokusy.md:2237`; `docs/pozorovani/spojeni_prechody.md:142`.

**What is wrong.**

- **For the fourth ring the check failed (by reading):** a planted "four places further" gives at a fifth of the pairs 9.5 % and at half 14.3 % (`data/results/2026-10-08_scribe_transitions/scribe_transitions_run.txt:1914`, `:1916`). By the rules of the project that is "open", not "do not compose". The write-up says so in the limits, the title of FAKTA does not. For the row the test sees from a fifth of the pairs, and even there the number stops at 2.4 to 4.4 % (one realization).
- **The carriers of the band for hand 2 are different from what the write-up says (own count with the functions of the script, identical with the printout `:1868`).** The write-up: "it is carried by `r`→`a`, `d`→`y`, `a`→`r`, `o`→`l` in the stretch `o r a t l s d y`". Actually: `r`→`a` 37.9 %, `y`→`l` 16.3 %, `l`→`k` 10.8 %, `r`→`o` 10.4 %, `y`→`d` 10.1 %. `d`→`y` carries 1.6 %, `a`→`r` nothing and `o`→`l` 4.0 %, and that across the join of the ring (`l` at 286° before `o` at 301°), not in the named stretch.
- **The band ±1 in the fourth ring comes out under 5 % for three hands, not one** (hand 2: 3.5 and 3.0 %; hand 3: 5.1 and 4.2 %; hand 5: 2.4 and 3.9 %). FAKTA names only hand 2. They are not independent (everywhere the same `r`→`a`), but the row conceals it.
- **I74 and I76 give for "hand 1, inside a word" different counts of the same pairs** (`od` 712 and 886, `ol` 1,586 and 1,970, `ar` 400 and 504, `ok` 1,080 and 1,169) and not one row of FAKTA says why. The reason is the text: I74 leaves out the first lines of paragraphs, I76 does not.

**How to fix.** The title: "in the order of the row they do not compose (weak, from a fifth of the pairs); for the fourth ring the test does not see". Correct the sentence about carriers. To the counts of pairs add from which text they are.

**How much it changes the conclusion.** For the row nothing. For the fourth ring from "no" to "open"; together with finding 2 it is the same hole.

### 6. I68: "not chance (0.51 %)" stands on a frame tailored to both examples; "in the book they share cores" only after a merge added after the first run (minor to medium)

**Where.** `docs/FACTS.md:299` (title: "in the book those two frames share cores"); `CHANGELOG.md:24` ("not chance, they are the only ones and in the book they have twins"); `remotefox_analyza_kola_pokusy.md:43`, `:2040`.

**What is wrong (by reading).**

- **The frame is defined "begins with the first mark and ends with both in either order",** because `okeeod` ends with the marks in order and `lkeeol` reversed (`scripts/archive/analysis/f57v_rewrite_rule.py`, function `frame`). With one order it is one frame of 15: "in order" 1 (25.17 %), "reversed" 1 (9.29 %) (`data/results/2026-10-08_f57v_rewrite_rule/f57v_rewrite_rule_run.txt:34`, `:35`); 0.51 % (`:36`) arises only by merging. The hypothesis arose from those two items, so 0.51 % says only how unusual they are under a definition that lets both through. The analysis page knows it (the note "one example fits forwards, the other backwards"), FAKTA and `CHANGELOG.md` do not.
- **Common cores:** in the text as written 3 of 16 and 20 and equally or more is shared by 22 % of pairs of frames (`:74`); in the forms with a cut 0 to 1 (15 to 100 %); only after merging free forms 2 % (`:75`), bucket 8 %. The merge was added after the first run; FAKTA says so in a note, the title does not. Twelve variants tried, two under 5 % and they are almost the same texts.
- **A trifle:** FAKTA has for free signs "dealing 0.7 to 2.3"; bucket has 0 / 0.0 (`:108`).

**How to fix.** "The two examples are the only ones on the wheel; under a frame that takes both orders 0.5 %, under one order the example is one (9 and 25 %). In the book they share cores more than other frames only after merging `k`/`t` (2 %; otherwise 22 %)."

**How much it changes the conclusion.** "It is not a general rule" holds. The positive half weakens: "not chance" and "they have twins".

### 7. I67: the end of the third ring at `v` and the start of the first at `v` are counted twice; "at once 0.06 %" is a product of three shares (minor)

**Where.** `docs/FACTS.md:298`; `CHANGELOG.md:25`.

**What is wrong.**

- **The same twice (by reading):** "the same item at the join 3 → 1 in 1.3 %" and "`v` at the join in rings 1 and 3" are one observation (`data/results/2026-10-08_f57v_ring_order/f57v_ring_order_run.txt:44` and `:55`, `:56`). New is only `v` in the fourth ring (11.4 %).
- **A product (own count):** 0.06 % is the product 7.5 × 6.5 × 11.4 % with limits laid on the observed values. The sum of distances from the join at most as observed comes out in 0.11 % of triples of starts, "all three `v` at most one item from the join" in 0.22 %; the Fisher combination of the three shares gives 2 %.
- **"Both at once 1× (0.1 %)" (own count):** the combination "the same item at one join, nearly the same word at the other" was chosen after looking from four possible. The family "something at both joins" (the same item or a word differing by a letter, in any combination) has 3 starts of 1,643, i.e. 0.18 %.
- **Four thresholds, the best is cited:** "within 10° 2 of 6 (5.1 %)"; the other thresholds 16.7 / 8.3 / 5.1 % (`:81` to `:84`).

**How to fix.** State the join and `v` as one observation; instead of 0.06 % write 0.1 to 0.2 %; instead of 0.1 % write 0.2 %.

**How much it changes the conclusion.** Hardly: the rings are tied at the start even at 0.2 %. One of three seemingly separate pieces of evidence is lost.

### 8. I72: one-sided shares next to a two-sided count; "the deficit was confirmed" (minor)

**Where.** `docs/FACTS.md:303`; `remotefox_analyza_spojeni_dokumentu.md:18` and `:45`; `CHANGELOG.md:18`.

**What is wrong (by reading).** The count "under 5 % twelve of 147" is from two-sided shares (`scripts/archive/analysis/f66r_line_parts.py`, `two_sided`). The numbers printed in the row are from the nearer end: 3.7 %, 3.4 %, 1.3 %, 0.96 %, 1.7 %. Two-sided, "16 against 27.7" and "25 against 15.6" are above 5 % (7.4 and 6.8 %) and are not among those twelve (`data/results/2026-10-08_f66r_line_parts/f66r_line_parts_run.txt:463` to `:474`). "The deficit was confirmed" is thus a one-sided number, over the forms 2.7 to 7.0 %, without the item `y` 15.5 % (`:271`), and entirely on the alignment from I70. The quick count said "11 against 23", the script 16 against 27.7: it shrank, as the prediction in the docstring expected.

**Check.** A full rule at a sign with four lines is a strong signal (all words); a half one the test sees in 24 to 74 % of runs and nine signs of sixteen have one line. The write-up says so and the words "nothing that could be read off" correspond to it. But the FAKTA row has no caveat mark.

**How to fix.** Write everywhere the two-sided share, or for every number the side. Replace "confirmed" with "stayed smaller and weaker (16 against 27.7; from both sides 7 %)".

**How much it changes the conclusion.** It does not; the conclusion "weak, nothing" holds and is slightly emptier.

### 9. Trifles

- **The rows I72, I74, I75 and I76 in `docs/FACTS.md` have no caveat mark,** although their write-ups begin with the word "weak" and all have in the note "no review". I67, I68 and I71 have it.
- **I73:** in "is more similar to its quadrants 3 of 8 (86 %)" two ties (`arkaldy`, `aralarar`) are counted as "no", so the chances are not equal. It changes nothing in the conclusion.
- **`remotefox_analyza_kola_pokusy.md:2849` (diary) and `CHANGELOG.md:20`** carry the original wording of I70 ("the column of words follows the fourth ring"); as a record of how it went that is fine, the correction stands right above it.

## What was not confirmed (suspicions that I checked)

- **The null of I75 does not favour or disfavour the real wheel by itself (own count).** The printout has on 12 shuffled texts an average of 64 % (step along a ring) and 35 % (state, by places), which looked like an unbalanced null. On 60 shuffled texts of hand 3 and 400 wheels the average came out 0.51 / 0.46 / 0.46 (step; state by places; two rings turned), under 5 % 2, 3 and 2 texts of 60. On 40 shuffled texts of hand 1 for the step 0.56. Twelve texts in the printout were a small sample. The sentence in the notes ("the family does not favour the real row by itself") stood on a count outside the printout; this confirms it.
- **The template of seven words of the column (theory 4) is not an artefact of choice after looking (own count).** The template arose over those fifteen words and the write-up compares it only with "0.6 % of words of the book". I took an equally free family of templates (one word length, any pair of glyphs at the second place, any at the third) and for each fifteen found the best one:

| fifteen words | fifteens | average of the best template | at least 7 words | at least 6 words |
|---|---|---|---|---|
| consecutive labels of one page | 116 | 3.2 | 0 | 3 (2.6 %) |
| random labels of the book | 3,000 | 2.9 | 2 (0.07 %) | 0.4 % |
| random rare words of paragraphs | 3,000 | 2.5 | 0 | 0.07 % |

  The column of f66r has 7. The family `rary` `dary` `fary`, `sals` `saly` `salf`, `doly` is thus truly unusual for fifteen words. But the comparison in the write-up is badly chosen: the template is had by 0.6 % of words of paragraphs, but 2.3 % of four-glyph words of paragraphs, 1.3 % of labels and 7.5 % of four-glyph labels. The script moreover does not check a "consonant" at the first and fourth place at all (`scripts/archive/analysis/f66r_column_words.py:92`), which does not change the result.
- **The code of I70 and the calibration:** indices, direction, the null with the best start, the decision about the bar during gradual dealing. I agree with the previous review, I found no error. That all 13 random folios reached the bar in lines or in the column of signs and none in the column of words corresponds to the share of those comparisons in the search (332 of 388) and is not a sign of a broken null.
- **The code of I75:** tables of rules (step, turn, state by places and by angles, alignment that holds) against the order of inputs in relations, expected counts by pages and by the read sign, ranking of wheels among each other, planting of four rules. It fits.
- **The code of I76:** table of adjacency, ranking among similar pairs, remapping of the set, two-sided p. It fits.
- **I67, I68, I73:** the code read in full, the numbers in FAKTA fit the printouts (except the trifle at I68).
- **I69:** the numbers in FAKTA fit the printout (35 / 4, 36 / 3, 31 / 1, 42 to 43 of 48, +18.36 to +20.56, check 100.0 %).

## How deep I went in what

| write-up | depth |
|---|---|
| I70 and the calibration | the whole code of both scripts, both printouts, notes, the picture of the hooks; own count only for I71 |
| I71 | write-ups in all places; two own counts (coverage, neighbouring pairs) |
| I75 | the whole code, both printouts, notes; two own counts (shuffled texts; hand 1 with two ways of reading the output) |
| I76 | the whole code, the summaries of the printout and the check, notes; own count of the measure of adjacency (stricter null, written against reversed order). Twins, dressing and measures by place only by reading, not recounted |
| I72 | docstring, measures of shared words, of the own sign and of blocks, check, summary; the numbers of FAKTA against the printout. The rest of 1,286 lines (book, candidates, drawing of tables) not read |
| I67 | the whole code and printout; two own counts (family at the join, `v`) |
| I68 | the whole code and printout |
| I74 | diagonal, planted check, rings; own count of the carriers of the band. Pictures and other tables not looked at |
| I73 | the whole code and printout, without own count |
| I69 | only numbers against the printout; the code (647 lines) not read |
| template of the column (`f66r_column_words.py`) | the whole code and printout; own count of the template |

Not reached: `f66r_column_alone.py` (I77, outside the task), the narrowed test of two rings (`wheel_two_rings.py`, ran concurrently), quick counts outside scripts (theories 6 to 10 on the working page, "what did not come out" at I70, the numbers of I71): those cannot be checked, because they have neither a script nor a printout.
