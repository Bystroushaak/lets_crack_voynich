# Sieve of wheel programs

## The idea

The scribe has a plaintext (here Old French) and a wheel. For each letter she finds its item on the wheel, makes at most two steps along the wheel (to the item beside, below, above, opposite, by a quadrant, mirrored in a quadrant) and copies what stands there: the whole item, a half, a mark, a piece of the neighbouring ring, in the second list also just 1 to 3 signs or two paths glued together. Such a procedure is called a **wheel program**. The wheel is turned to the page and clicks to the line. If it is the right cipher, the French must come out as a text that behaves like the manuscript.

The sieve runs forward: it deciphers nothing, it only enciphers French with every program and compares the result with the manuscript.

## How

- Each program enciphers 3,000 words of French. The wheel may have one turning part (a cut between rings 2 and 3) or two (the second cut between 1 and 2, or between 3 and 4); this is called the **cut**.
- First a cheap gate: how many kinds of word endings and frames the text has against the manuscript. More than twice = out, almost none (one sign over and over) = a degenerate program, out.
- What passes gets **36 measures** of the manuscript (word lengths, repetitions, seam, information per sign and others) and the share of words that really stand in the book. The manuscript itself falls into its own ranges in all 36.
- **Null**: the same program on a wheel with shuffled ring texts, through the same gate. The verdict on a program is the distance from its null, never the bare count.
- Three lists: **v1** (111,859 programs, three cuts), **v2** (631,256 programs with copies of 1 to 3 signs and gluing, cut 2/3), **m3** = the same measures computed in the wheel alphabet: EVA `ch` is read as `e e`, `cth`/`ckh` as a gallows and `e e`, `t` and `f` as `k` and `p`, `sh` by a single reading for the whole book; the manuscript and the cipher go through the same conversion. Without it the word measure of the book did not pair the `ee` of the cipher with the `ch` of the manuscript.
- The variant with homophones (a letter may have 2 or 3 items of the starting circle) has its own page: [homophone sieve](homofonni_sito.md).

## Check

The first check was self-referential: the sieve was given our text enciphered by the program `k2 below proj_below` as the "manuscript" and put that program in 1st place (27 of 36 measures against a null of 16). But that only shows that the program is similar to itself.

Hence the second check on an **unseen text** (I127): the reference is a cipher of the same program from another sample of French, the planted program stands among 200 random ones. The sieve puts it in **1st place of 201** (29 of 36 against a null of 21, 7 measures ahead of the second). With a shuffled reference the planted program is third and no program is more than +5 above its null. **The check passed**: the sieve recognizes the right program.

## What came out

- **v1**, all 111,859 programs in three cuts: best gain +8 / +9 / +9 measures (10 to 11 of 36 against a null of 2). Programs that copy whole items give words of the book (at most +26.1 / +32.3 / +28.4 points above the null), but not its statistics (4 to 9 measures of 36).
- **v2**, 631,256 programs, cut 2/3: best +10 measures (13 of 36 against a null of 3, `k2 below facing half1 + prev below last2`), words of the book +38.3 points (47.9% against 9.6%).
- **Homophones** ([homophone sieve](homofonni_sito.md)): best +7 to +8 measures, +8 on the same programs without homophones; they did not help.
- **Against the manuscript** (I127): the planted cipher gives 5 of 36 at a null of 9, the best of 200 programs 8 of 36, gain at most +3. Half of the manuscript (odd pages) falls into the range of the other half 36 of 36.

Verdict: **no** for the family "letter = item, wheel turned only to the page and line". The sieve would recognize the right program, but no cipher of French by this family falls into the shape of the manuscript.

## What follows for the machine

A wheel that does not turn during writing does not produce the text of the manuscript from a language, not even with homophones. Either it turns during writing (the [sieve with a state](sito_stavove.md) tries that), or the unit is not a letter.

The 36 measures, however, measure the **shape of the text** (the language under it and the division into words), not the mechanism: the planted cipher with a state and its null on a shuffled wheel both give the same 27 of 36 (I128). A wheel that turns needs a different measure.

## Limits

- The conversion of the manuscript is older than the canon: `t` merged with `k`, `f` with `p` (the wheel has `k` and `t` as different marks), a bench with `s`, `r` or `d` (EVA `sh`) by a single reading for the whole book, not word by word; the verdict holds for this reading.
- Only Old French; the run for 9 more languages is stopped.
- v2 only cut 2/3; v1 and v2 in measures before the wheel alphabet, m3 so far only in the check I127.
- For about a quarter of the programs their own null does not pass the gate; these are without a verdict (v1 27,013 / 25,093 / 25,014, v2 160,263).

## Files and codes

- Scripts: `scripts/archive/lamac_sito.py` (`--plant`, `--homophones`, `--choose`), `scripts/archive/analysis/sito_check.py`, `scripts/canon_alphabet.py`, `scripts/archive/wheel_programs.py`, `scripts/archive/analysis/sito_lavice_check.py`.
- Printouts: `data/results/2026-10-15_lamac_sito/2026-10-15_lamac_sito_summary/lamac_sito_summary_run.txt`, `data/results/2026-10-15_lamac_sito/2026-10-15_lamac_sito_plant/lamac_sito_plant_run.txt`, `data/results/2026-10-16_sito/2026-10-16_sito_check/sito_check_run.txt`, `data/results/2026-10-16_sito/2026-10-16_sito_lavice_check/sito_lavice_check_run.txt`.
- FAKTA: I122, I127 in the [measurement tables](../../FACTS.md).
- Write-ups: [sieve of programs](../../archiv/EXPERIMENTY_do_2026-10-29.md#sito-programu-kola-sifruj-a-zmer-i122-bezi), [check on an unseen text](../../archiv/EXPERIMENTY_do_2026-10-29.md#kontrola-sita-na-nevidenem-textu-a-proti-rukopisu-i127), [audit of the cracker checks](../../studie/e_audit_testu_lamacu.md).

Status: **done** for Old French (15 and 16 Oct; v2 only cut 2/3); **stopped** (19 Oct): the sieve reads by the conversion from before the canon, the deciphering is done by [brute force](hruba_sila.md).
