# Independent review of the write-ups I77 to I81 and the morning summary (8 Oct 2026, 7:35 to 7:50)

Task: look for what is wrong. I read the rows I77 to I81 in `docs/FACTS.md`, their write-ups in `remotefox_analyza_kola_pokusy.md`, the section of 8 Oct 2026 in `CHANGELOG.md`, the list of links in `EXPERIMENTY.md`, the summary "Where it stands (8 Oct, morning)" and the rest of the page `remotefox_analyza_spojeni_dokumentu.md`, scripts and printouts. I touched no scripts, printouts or documents; this file is the only one that I wrote.

**The line numbers hold for commit `cc014b0`** (7:44). It came during the review: it recounted theories 9 and 10 with a script (I82), added theories 20 and 21 (I83) and in the summary founded the group "Traces on the edge". Two things that I had until then as findings (numbered signs as second signs of paragraphs without sign 195; the trace of hand 1 listed under "What the tests do not see") were thereby corrected and are not in the findings. I did not review I82 and I83.

My own check counts (ad hoc, `/home/bystrousak/.claude/jobs/18963875/tmp/check2_*.py`; they import functions of the scripts, they overwrite nothing) are marked **"own count"**. What is only from reading the code and the printout is marked **"by reading"**.

## In brief

- **One wrong null that changes the result:** I77, theory 18 ("words of the column written with items of the wheel are as many as frequency gives"). The expected count is taken from the share of running text, and the fifteen words of the column are almost all rare words. Against equally frequent words of the book it is 3 words against 0.5 to 0.7 expected (0.8 to 1.8 %).
- **I79 bears "one shape", not "and that is `r`".** The check for a standing `s` is two tiles and one of them has a tail. For I70 the same follows as the write-up claims (7 words of 15 under any uniform reading); for I81, I80 and the summary not.
- **The trace of I81 stands not on a rule of reading, but on a single item of the ring:** the word `teodar` two places after `y`. Without it 6.7 and 12.2 %. I found no error in the code, the correction of the null is right.
- **In the summary two bullets of "What holds" have more than the write-up carries** (hooks as `r`; the template without "chosen after looking") and three bullets of "What failed" say "nothing" for tests without a check, without a caveat about hand 1 or about signs with a single line.
- **I80 and I78:** in what I read there is no error; for I80 the power is given a little better than the rules on which the measure was not chosen bear (3 of 4, not 6 of 7). I did not read the code of I80 whole.

## Findings, from the most serious

### 1. The summary "Where it stands (8 Oct, morning)" against the write-ups (serious, because it is read first)

**Where.** `remotefox_analyza_spojeni_dokumentu.md:9` to `:36`.

| bullet of the summary | line | basis | what is extra or missing |
|---|---|---|---|
| What holds: peculiar signs 169, 172, `sh` | `:13` | I71 | a trifle: 169 in the third ring is a reading of the same night, not a datum of the transcription (`docs/FACTS.md:302`); the summary does not say it |
| What holds: seven words are one template, "each stands at exactly two signs and five of them have their last consonant between them" | `:14` | I77 | missing "chosen after looking" and "weak", which FAKTA has; the second half is largely I25; finding 5 |
| What holds: three lines at `sair` are second lines of paragraphs | `:15` | I82 (`data/results/2026-10-08_f66r_paragraphs/f66r_paragraphs_run.txt:36`, `:40`) | fits the printout; a pattern chosen after looking on three lines, which the summary does not say |
| What holds: pairs of marks are common neighbouring pairs of writing, "for every hand" | `:16` | I76 | holds; for hand 3 p up to 0.068 and hand 5 has no p (`remotefox_analyza_kola_pokusy.md:2324`, `:2325`) |
| What holds: hooks "are one sign, `r`" | `:17` | I79 | "one shape" yes, "`r`" no; finding 2 |
| What failed: the column of words on the fourth ring | `:21` | I70, I79 | holds (own count in finding 2) |
| What failed: the sign before a line as a setting | `:22` | I72 | nine of sixteen signs of f66r have a single line and there the test sees nothing (page `:77`); "failed" holds only for signs with more lines |
| What failed: the seam as a step along a ring or the row and the fourth ring against each other | `:23` | I75, I80 | without "for hands 2, 3 and 5" and without "from a tenth to a fifth of words"; five lines lower (`:28`) a step along a ring for hand 1 stands as a trace |
| What failed: lines as variants of a sentence, signs as variants of a word, the column as running text, quadrants, inscriptions of the centre, rays: "nothing" | `:24` | I78, I77, I73; rays only quick counts of theories 6 and 7 | I77 and I78 have no check with a known answer (both write-ups say so and have "weak"); by the rules of the project "failed weakly". Theories 6 and 7 have neither script nor printout. The power of theory 15 I computed (finding 5): about half |
| Traces on the edge: a step of two places for hand 1, "only when a word of a ring is read by its first glyph" | `:28` | I81 | stands on one word of a ring, not on a rule of reading; finding 4 |
| Traces on the edge: a sign as a count | `:29` | I83 | not reviewed |
| Traces on the edge: 169 and 172 at second lines of paragraphs on `t`, 195 not (0.60 %) | `:30` | I82 (`data/results/2026-10-08_f66r_paragraphs/f66r_paragraphs_run.txt:28`) | fits the printout |
| What the tests do not see: a turn below a tenth of the words | `:34` | I80 | holds; finding 6 |
| What the tests do not see: substitution by state | `:35` | I76 | holds |
| What the tests do not see: a state elsewhere than in the line, page and first sign of the line | `:36` | I80 (limits) | holds |
| **missing:** words of the column written with items of the wheel | – | I77, theory 18 | after the correction of the null it belongs among "Traces on the edge"; finding 3 |

**How to fix.** For the hooks "one shape" without "`r`". To the template add "chosen after looking". To "What failed" at the seam add "for hands 2, 3 and 5, from a tenth of words", at the sign before a line "for signs with more lines". Replace "nothing" at I77 and I78 with "nothing, without a check". Add theory 18 to "Traces on the edge".

**How much it changes the conclusion.** The first sentence of the summary (rule not found) holds. Of the five things of "What holds" two remain without a caveat (peculiar signs; pairs as ordinary writing), `sair` with the caveat of choice after looking.

### 2. I79: readers carry "one shape"; "and that is `r`" the check does not carry (serious to medium)

**Where.** `docs/FACTS.md:310` (title "are one shape, and that is `r`"); `remotefox_analyza_kola_pokusy.md:2254` (the bold result, "check passed"); `CHANGELOG.md:17`; `EXPERIMENTY.md:586` ("yes, `r`; … the check on known signs passed", without a caveat); page `:17`, `:52`, `:118`, `:119`.

**The sheet by eye (my own look at `images/teorie/f57v_hacky_naslepo.jpg`).** I agree with the coding for all 24 tiles; M (106°) is a faded slanted line with a blot and I would give it "cannot tell" (the readers gave themselves certainty 2, 2, 2, 1 at it; `data/f57v_hook_shapes_raters.tsv:14`, `:38`, `:62`, `:86`). The hooks E, R, S, U (282°, 70°, 24°, 137°) are indistinguishably similar to each other: a smooth arc down to the left ended with a blot. That it is one shape I accept.

**What is wrong.**

- **The feature "tail or bowl" separates `s` at the start of a word from signs that stand alone, not `s` from `r`.** Of seven bowls six stand at the start of a word, joined to the next sign (D, F, L, O, P, Q). The standing `s` with a known reading are on the sheet two: C (bowl) and A (tail, all four; `data/results/2026-10-08_f57v_hook_shapes/f57v_hook_shapes_run.txt:5`, `:7`). The check for the question that matters (a standalone sign: `r` or `s`?) is thus 1 of 2. The write-up has it in the limits (`remotefox_analyza_kola_pokusy.md:2269`), the bold result and four other places say "check passed" and "it is `r`".
- **The page gives the check by selection:** "`s` from the first ring a bowl (C, D, F, L, O, P, Q)" (`:119`). Tile A, the only other standalone `s`, is from the third ring and is missing in the sentence.
- **A looks like the hooks of the fourth ring** (the same arc with a small ending at the bottom). The write-up infers from it that `s y` in the third ring is `r y` (`remotefox_analyza_kola_pokusy.md:2266`). Equally well the opposite follows: the standalone `s` on the wheel has a tail and the hooks of the fourth ring may all be `s`. Between those two readings the sheet does not decide.
- **A second feature that nobody asked about:** the `r` of the row mostly have a sharp broken tail with a back stroke (H, K, N, V, W, X), the hooks of the fourth ring a smooth arc with a blot (E, R, S, U; similarly A and T). That is my impression from one sheet, not a measurement; but it says that "like the `r` of the row" was not what the question measured.
- **Four readers are one reader four times** (runs of one model with a feature given in advance); "agreement 24 of 24" is repeatability, not independence. FAKTA says so, the summary and `EXPERIMENTY.md:586` give the agreement as evidence.

**Does what the write-up claims about I70 follow? Yes (own count).** For I70 "one shape" is enough. The column of words against the fourth ring, best start, 20,000 shufflings, with the functions of `f66r_wheel_match`:

| reading of the hooks | counterclockwise | shufflings | equal or more | clockwise |
|---|---|---|---|---|
| as in the transcription | 8 of 15 (from 70°) | 4.47 | 0.035 % | 5 of 15 |
| three hooks `s` read `r` (I79) | 7 of 15 (from 70°) | 4.25 | 0.280 % | 5 of 15 |
| three hooks `r` read `s` | 7 of 15 (from 70°) | 4.56 | 0.760 % | 4 of 15 |

Times 388 comparisons it is nothing in both uniform readings. **The number "0.48 %" in I79 is however not from the printout of I79:** it is from the calibration for two hooks (`data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt:30`, 0.477 %), not for three, which I79 found; for three it is 0.28 % (own count; `data/results/2026-10-08_f66r_wheel_match/f66r_wheel_match_run.txt:50` has 0.20 % for a related reading). The conclusion does not change thereby.

**Where "`r`" propagates.** Into I81 (the row "hooks as `r`" is given as a corrected reading; finding 4), into the limits of I80 ("which according to I79 are `r`", `remotefox_analyza_kola_pokusy.md:2396`) and into the summary.

**How to fix.** Everywhere "one shape; the transcription reads them three times `r` and three times `s` and the sheet did not decide between `r` and `s` (of two standalone `s` one has a tail)". A check that would decide: standalone `s` and `r` whose reading is not disputed, by the same hand (the column of signs of f66r has `s` twice and `r` once; standalone signs on f49v), at least six each, and to the question about the bottom add a question about the ending (a broken stroke, or an arc).

**How much it changes the conclusion.** For I70 nothing (it is not a finding under both readings). "And that is `r`" falls as a measured fact and with it the order "corrected reading" in I81.

### 3. I77, theory 18: "as many as frequency gives" is from a wrong null (medium; changes the result of the try)

**Where.** `scripts/archive/analysis/f66r_column_alone.py:350` to `:357`; `data/results/2026-10-08_f66r_column_alone/f66r_column_alone_run.txt:119` to `:122`; `docs/FACTS.md:308` ("expected 2.5 (47.8 %)"); `remotefox_analyza_kola_pokusy.md:2302`, `:2308`; `CHANGELOG.md:20` ("frequency gives that much"); `EXPERIMENTY.md:584` (does not mention theory 18); page `:67` and `:229`.

**What is wrong (by reading).** The expected count is `15 × the share of words of running text written with items of the wheel` (12.6 % by one item, 4.3 % by two to four). That share is carried by common words (`ol` 554 times, `or` 390 times, `dy`, `dol`, `saiin`, `ar`). The words of the column are not common: five of fifteen are not in the book at all (`salf`, `fary`, `qotesy`, `qolsa`, `raral`), six others stand at most six times. The printout itself states one line above that of different words of the book 0.6 % and 0.5 % are written with items of the wheel (`:119`), i.e. ten to twenty times fewer, and the write-up takes the larger number.

**Own count.** For each word of the column the share of equally frequent words of the book (half to twice the occurrences; words that are not in the book against words with one occurrence) that can be composed of items of the wheel by the same search as in the script:

| comparable words | by one item (seen 1) | by two to four items (seen 2) | in any way (seen 3) |
|---|---|---|---|
| equally frequent and at most one glyph different in length | expected 0.40 (35 %) | expected 0.11 (0.46 %) | expected 0.51 (0.82 %) |
| only equally frequent | expected 0.52 (43 %) | expected 0.17 (1.13 %) | expected 0.69 (1.84 %) |
| script (share of running text) | 1.9 (86.7 %) | 0.6 (13.4 %) | 2.5 (47.8 %) |

`saiin` as an item of the first ring is not surprising (a common word). Unusual are `saly` (in the book three times, `sa` `l` `y`) and `dary` (`dar` `y` backwards) at once.

**How to fix.** Take the null from words of the same frequency (or from different words of the book) and rewrite the result of theory 18: "3 words against 0.5 to 0.7 expected (about 1 to 2 %); `saiin` and `sa l y` were seen in advance (an observation of RemoteFox), so a trace, not a finding; fifteen words". Withdraw the sentences "frequency gives that much" in four places.

**How much it changes the conclusion.** From "no" to "a trace on the edge, seen in advance". It is the only one of the tries I77 to I81 where the observation of RemoteFox ("in the circle we also have `sa l y`") was rejected by the null, not by the data. The definition of comparable words is mine and chosen after looking; hence two.

### 4. I81: the trace stands on one item of the ring, not on a rule of reading; "corresponds to a twelfth of seams" is a coarse shift (medium)

**Where.** `docs/FACTS.md:312`; `remotefox_analyza_kola_pokusy.md:2350`, `:2359`, `:2361`, `:2366`; `CHANGELOG.md:15`; `EXPERIMENTY.md:588`; page `:28` and `:89`.

**The code (by reading and recount).** I found no error. The correction of the null is right: `orders` are drawn once per reading and go through all six forms (`scripts/archive/analysis/wheel_ring4_step.py:81`, `:85`, `:88`); the same for hands 2 and 3 (`:106`, `:108`). Steps −17 to +17 are all 34 shifts on a ring of 35 places, so the choice of the step is paid in full. The numbers in FAKTA, `remotefox_analyza_kola_pokusy.md` and `CHANGELOG.md` fit the printout (`data/results/2026-10-08_wheel_ring4_step/wheel_ring4_step_run.txt:12` to `:15`, `:25` to `:27`, `:33` to `:40`, `:46`).

**Own count** (functions of the script, 2,000 dealings, a different seed, the average of six forms, the step always +2):

| reading (a word of a ring gives its first glyph) | average score | shuffled rings equal or better | printout |
|---|---|---|---|
| hooks as in the transcription | 14.46 | 1.05 % | 0.75 % |
| three hooks `s` as `r` | 13.25 | 1.40 % | 2.25 % |
| all six hooks as `s` | 15.45 | 0.10 % | – |
| as in the transcription, only the word `teodar` gives nothing | 12.51 | 6.70 % | – |
| hooks as `r`, only the word `teodar` gives nothing | 11.48 | 12.20 % | – |

**What follows.**

- **A trace under 5 % stands on a single item of the ring.** The word `teodar` stands two places after `y` and gives `y`→`t` (126 against 61.3). The other words of the ring (`aiin`, `ar`, `dar`, `otodal`, `sheky`, `oteeody`) read by the first glyph can stay there and the number is still 6.7 %, with hooks as `r` 12.2 %. The write-up says "stands on one rule of reading"; more exactly it stands on one word.
- **Two of the four carrying pairs are one known thing.** `y`→`k` and `y`→`t` is a gallows after `-y` (D18), and `k` with `t` are free forms. The ring has `y` twice, once two places before `k`, once two places before `teodar`. The null counts this (it redeals the same items), so the percentage is fine; but the sentence "the step says the seam of hand 1" means "the ring has `y` twice two places before a gallows and `l` two places before `d`".
- **"With hooks as `r` it is weaker" the numbers do not carry.** 0.75 and 2.25 % in the printout, 1.05 and 1.40 % for me: with 2,000 dealings the uncertainty of each number is about ±0.4 to 0.6 points and the two readings do not differ. With all six hooks as `s`, which the sheet of I79 does not exclude (finding 2), it is 0.10 %. The reading of the hooks thus moves the number between 0.1 and 2 %; that is another choice that nobody stated in advance.
- **"Corresponds to a rule that would drive roughly a twelfth of seams" (`remotefox_analyza_kola_pokusy.md:2361`, `CHANGELOG.md:15`, page `:89`).** The real surplus is 1,046 − 682.2 = 364 seams of 9,004, i.e. 4.0 % (`data/results/2026-10-08_wheel_ring4_step/wheel_ring4_step_run.txt:46`; the count of seams own count). The check at 4.2 % of shifted seams gives a median 40.7 % and sees 1 wheel of 10 (`:25`). Hand 1 thus has the number that a planted rule gives only at double the shift, because its surplus sits in a few heavy cells of the seam, not evenly. `planted` moreover counts the shift coarsely, including what already stood at the target (`scripts/archive/analysis/wheel_ring4_step.py:168` to `:171`). The check says from when the test sees; it does not say how many seams the rule would drive for hand 1.
- **"They are the strongest pairs of the seam of hand 1 at all" (`remotefox_analyza_kola_pokusy.md:2359`) fits roughly** (own count): by surplus `l`→`d`, `y`→`k`, `y`→`t` are second, third and fifth; first is `y`→`q` (405 against 256.1), which cannot be on the wheel.

**How to fix.** "The trace stands on the word `teodar` two places after `y` (without it 7 to 12 %) and on the ring having `l` two places before `d`; `y`→`k` and `y`→`t` are D18. The reading of the hooks moves the number between 0.1 and 2 %." Replace the sentence about a twelfth of seams with "the test sees a planted step from 8 % of shifted seams; the surplus for hand 1 is 4 % of seams".

**How much it changes the conclusion.** Not the direction (a trace on the edge, one cell of the family I75). What it stands on narrows: from a "rule of reading" to one word. The question that would decide is then not "why should a word of a ring give its first glyph", but "why precisely `teodar`".

### 5. I77, theories 16 and 17: two things that "hold" are one table seen in advance; one of them is largely I25; "the count of signs = the count of lines" does not fit the printouts (minor to medium)

**Where.** `docs/FACTS.md:308`; `remotefox_analyza_kola_pokusy.md:2302`, `:2306`, `:2307`, `:2310`; `CHANGELOG.md:20`; `EXPERIMENTY.md:584`; page `:14` (summary), `:65`, `:66`, `:226`, `:227`.

**What is wrong (by reading).**

- **"The last consonant between the signs at 5 of 7 (0.4 %)" is largely I25.** Four of those five words (`rary`, `sals`, `salf`, `fary`) end with a sign at which they stand; that is I25 (4 of 15), known before the night. New is one word (`saly`, `y` under it). 0.4 % arises by restricting I25 to a subset chosen after looking (the template) and it is one of ten numbers of that table (five measures × all words and words with the template; `data/results/2026-10-08_f66r_column_alone/f66r_column_alone_run.txt:95` to `:99`); over all 15 words it is 5.2 % (`:95`). FAKTA has "weak, seen in advance" and "follows I25"; the summary (`:14`) gives it as a second independent thing that holds.
- **"All seven have exactly two signs (0.56 %)":** the statistic "exactly two" is chosen by the table; as a difference of averages it is 19.0 % (`:84`). The write-up says so, the summary does not.
- **"The count of signs at a word is also the count of lines that the word occupies" (`docs/FACTS.md:308`, `remotefox_analyza_kola_pokusy.md:2310`, `CHANGELOG.md:20`) does not hold for two words, and both have the template.** There are 34 signs, 32 lines. Lines by word of the column: 2, 2, 3, 2, 3, 2, 2, **1**, 3, 2, **1**, 3, 2, 3, 1 (`data/results/2026-10-08_f66r_lines_alike/f66r_lines_alike_run.txt:34`); signs: 2, 2, 3, 2, 3, 2, 2, **2**, 3, 2, **2**, 3, 2, 3, 1 (`data/results/2026-10-08_f66r_column_alone/f66r_column_alone_run.txt:5` to `:19`). Without a line are `o` at `fary` and `t` at `doly` (`data/results/2026-10-08_f66r_paragraphs/f66r_paragraphs_run.txt:11`). In lines the seven words with the template have 2, 2, 2, 2, 2, 1, 1. "Exactly two signs" is thus a property of the column of signs, not of the count of lines, and the caveat "it may be the layout of the folio" is given by a sentence that does not hold.

**Theory 15 (running text): power (own count).** The write-up has no check. The same seam score on fifteen words of the book in a row (two neighbouring lines; 163 samples) comes out under 5 % in 51 % of cases, on eight words of one line in 33 %. Real running text would thus be recognized by the test in about half of cases; "the column is not running text" (71.8 %) is "failed weakly", as the write-up has it, not "nothing" without a caveat, as the summary has it (`:24`).

**Smoothing (`scorer`, `scripts/archive/analysis/f66r_column_alone.py:210` to `:224`).** Five added to the seen and expected count: a pair of two rare glyphs gives a score near zero (`f`→`f` −0.01, `a`→`x` 0.26; `data/results/2026-10-08_f66r_column_alone/f66r_column_alone_run.txt:73`, `:78`). The artefact of the first version is gone; by reading it fits.

**How to fix.** In the summary and on the page: "seven words have one template (holds even after review); that they have exactly two signs and that five of them end with one of their signs is chosen after looking and the latter is largely I25". Correct the sentence about the count of lines according to the printouts.

**How much it changes the conclusion.** The template itself (the first review, 7 words in none of 116 fifteens) holds. Of "three things hold about the template" one and two traces remain.

### 6. I80: the power is given including the rules on which the measure was selected; every row of the check is one planted text (minor)

**Where.** `docs/FACTS.md:311`; `remotefox_analyza_kola_pokusy.md:2376`, `:2390`; `CHANGELOG.md:16`; page `:88`.

**What is wrong (by reading the printout and docstring; the code only partly).**

- **"From 10 % of words at 6 rules of 7" mixes three rules on which the measure was selected from fourteen with four deferred ones.** The docstring says that the power is read from the deferred (`scripts/archive/analysis/wheel_two_rings.py`, section "Changed"). Of those the test sees at 10 % three of four (`data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run.txt:62`: 42.6 %, does not see; `:66`, `:70`, `:74` sees, the last with 3.6 %) and at 20 % all four. The title of FAKTA ("from 10 to 20 % of words") bears that; "6 of 7" does not.
- **One realization per row, only hand 1, only text as written;** the shuffled text is also one per part (14.4 / 35.4 / 85.0 / 27.0 / 8.8 %; `:101` to `:105`). The first review pointed out the same at I75. The write-up has it in the limits.
- **At 5 % of words the measure reports a rarity under 5 % at three planted texts of seven, but with a different rule than was planted** (`:49` 4.9 %, `:57` 3.7 %, `:69` 0.8 %). The write-up reads that strictly ("at 5 % none"), which is fine; but it means that "below a tenth it does not see" is a cautious estimate, not a sharp limit.
- **90 cells are not independent** (six forms of one text); "by chance 4.5" is an upper estimate. It changes nothing in the conclusion.

**The numbers in FAKTA against the printout:** they fit (`:149` to `:153`; 3 and 4 % at the step of hand 2, 10.3 % over six forms).

**How to fix.** "At 3 of 4 rules on which the measure was not selected (at all 4 from 20 %); one planted text per row."

**How much it changes the conclusion.** It does not; "from 10 to 20 % of words holds, below that open" holds.

### 7. Trifles

- **`EXPERIMENTY.md:586`** is the strongest wording of I79 in the repository ("yes, `r`; … the check on known signs passed") and has none of the limits of the write-up.
- **`remotefox_analyza_kola_pokusy.md:2396` and `docs/FACTS.md:311`** take "the hooks are `r`" as given ("which according to I79 are `r`").
- **The rows I77, I78, I79 and I80 in `docs/FACTS.md` have no caveat mark,** although I77 and I78 have "weak" in the title and all "no review". I81 has it.
- **I78, number of words:** the last line at a new filling takes all the remaining words (`scripts/archive/analysis/f66r_lines_alike.py`, `filled`), which may raise the spread of the filling and push the ratio below 1 (a prediction that did not come out, 0.73 to 0.77). Between pages it is measured the same, so the rank of f66r (20th to 56th of 90) is not affected. Not recounted.

## What was not confirmed (suspicions that I checked)

- **I81, the null:** the suspicion that the average over forms still mixes independent dealings does not hold; I reproduced the corrected run (1.05 and 1.40 % against 0.75 and 2.25 %, within the noise of 2,000 dealings).
- **I81, dealing of words of the ring:** the real ring has words together, the redealt one scattered; standalone signs that have a word two places further are 4 in the real ring and in the redealt about 5.8 are expected. It does not favour the null.
- **I79 → I70:** the suspicion that with three hooks as `r` the search finds another, better start does not hold (at most 7 of 15 counterclockwise, 5 clockwise).
- **I77, smoothing of the seam score:** after the correction it fits.
- **I78:** measure of place, null (order of words inside a line), rank among pages, blocks by `paired_off`: by reading it fits; the numbers of FAKTA fit the printout to the last. That the place in the line is visible on f66r (0.2 to 1.2 %) is a property of almost every page, as the write-up says.
- **I80:** null (signs of the row dealt among 17 places the same in all quadrants, items of the fourth ring among places), the clipped measure and naming of the rule (`near`): in the part read there is no error.

## How deep I went in what

| what | depth |
|---|---|
| the summary on the working page | every bullet against the write-ups I61 to I83 and against the printouts I77 to I82; the rest of the page read in the state before `cc014b0`, changes from it in the diff |
| I81 | the whole code, both printouts, write-ups in all places; own count (reproduction, three more readings, seam table of hand 1) |
| I79 | the whole code, printout, table of readers, the sheet by eye; own count for I70 (three readings of the hooks, both directions) |
| I77 | the whole code and printout; own count for theory 18 (two definitions of comparable words) and for the power of theory 15. Theory 14 only by reading |
| I80 | docstring, the printout whole, the numbers of FAKTA against the printout; from the code `framed`, `seams_of`, `planted_texts`, `over_wheels`, `labelled`, `turn_masks`, `Fixed`. **Not read:** `rewritten`, `ByPage`, `ByLine`, `Stepped`, `ByState`, `show_*` (about 600 lines); without own count |
| I78 | the whole code and printout, `paired_off` by reading; without own count. The difference against the version of `paired_off` before the refactor I did not compare |

Not reached: recount of I80 by own count; `docs/pozorovani/spojeni_dva_prstence.md` (only the printout and write-up); theories 6 and 7 (quick counts without a script, cannot be checked); I82 and I83 from commit `cc014b0` (of I82 only the printout against the summary, code not read; I83 not at all).
