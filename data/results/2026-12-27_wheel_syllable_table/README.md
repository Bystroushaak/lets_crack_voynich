# The wheel as a 4 x 17 syllable table: criterion fixed before the search

```toml
datum = "2026-12-27"
jmeno = "wheel_syllable_table"
rodina = "wheel_syllable_table"
co = "The wheel of f57v as a 4 x 17 syllable table: the 17 places of the row give the onset, the four quarters the vowel class, the second disc the close of the syllable."
otazka = "Does the procedure with the drawn wheel read the even folios as language, where the same search on dealt wheels does not?"
mira = "Language score of the decoded even folios against three nulls and against the same search on dealt wheels; letters returned from a planted text of the same cell."
nula = "Words shuffled, words shuffled inside lines, a word chain; the same search on dealt wheels with the same items and the same freedom."
kontrola = "A plant of the same cell must return at least half of the letters on the even folios, otherwise the cell is undecidable."
skript = "scripts/wheel_syllable_table.py"
verdikt = "no"
vysledek = "Stage 0 stopped before search: drawn f57v over box.wheel.two_discs as a 4 x 17 (or 2 x 4 x 17) syllable table without filler writes only 7.7%-10.1% of clean Currier B uniquely (ZL and IT), loses by 35-69 pp to a flat top-N word list (I609/I640), does not beat 20 dealt wheels (p = 1/20 to 9/20), covers only 2/8 (reach=0) or 4/8 (reach=1) words of f66r.54, and the 17 x 8 abugida projection fails the 50% even-folio readability gate under box.battery.syllable_key (39.7% Latin, 25.1% Italian)."
fakta = ["I688"]
skripty = ["scripts/wheel_syllable_table.py"]
soubory = ["stage0_run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

Prepared in the astrolab lab by neon_astrolab. The folder is renamed by the usual convention (date of the result and name) when the results are in.

## Criterion (written before the search runs, 27 Dec 2026)

RemoteFox agreed to it; the wheel hypothesis is his, so he sets the criterion. It answers point 4 of issue #19 of this repository (an outside reader: "another setting of f57v" would explain away any result where the drawn wheel does no better than dealt ones). Results are added to this folder below this section; the section itself is not changed afterwards.

- **Fit and test are split.** The settings of the procedure (letter table, ray, rates, and whatever else the search is free to choose) are fitted on the odd folios and frozen. They are then scored on the even folios, which the fit never saw.
- **The test has to be able to see a reading.** For every cell of the search, the same cell is run on planted text and must return at least 50 % of the letters on the even folios. A cell that cannot do this is undecidable and counts neither way.
- **What counts as a reading.** The manuscript counts as read only if, on the even folios, the decoded text scores as language above all three nulls: words shuffled, words shuffled inside lines, and a word chain. The same search run on dealt wheels, with the same items and the same freedom, must not reach that score.
- **What counts against the wheel.** If no allowed setting of a decidable cell passes, the result counts against that class of wheel procedure. "Another setting of f57v" is then already inside the search and inside the dealt-wheel null, so it cannot explain the failure away.
- **Walls every machine must pass first.** A machine that does not write the edges of lines and paragraphs differently from their inside fails before any reading: I685, I686, I687, with the additions in E13 and I663.

## Results

Stage 0 gates run on clean Currier B (paragraph-opening first lines excluded, glued `l`-words split; `ZL = 18,997` tokens, `IT = 18,618` tokens) using `scripts/wheel_syllable_table.py` over `box.sources`, `box.wheel.two_discs`, and `box.battery.syllable_key`. Full unedited log in `stage0_run.txt`.

### Verdict

**Stopped at Stage 0 — no full search run.** The literal `f57v` `4 x 17` syllable-table construction over `two_discs` without borrowed filler fails Gates 1, 2, and 5 before reaching the manuscript search:

1. **Gate 1 — Hand-checked replay of `f66r.54` (`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`):**
   - `reach=0`: best single standing (`turn=63`, `329.2 deg`, `head.without + tail.with`) writes only **2/8** words (`qokeody`, `qokeody` at `Q3 slot 2` from `R1:qokar + R4:oteeody`); 20 matched dealt wheels average `1.35/8` (`max=2`, `7/20 >= drawn`).
   - `reach=1`: best single standing (`turn=65`, `341.6 deg`, `head.row + tail.row`) writes **4/8** words (`qokeeody`, `qokeody`, `qokeody`, `qokeeody` from the single pair `R1:qokar + R4:oteeody`), leaving `qokar`, `sheky`, `okedy`, `kodary` unwritable; 20 matched dealt wheels average `2.00/8` (`max=4`, `1/20 >= drawn`).

2. **Gate 2 — Currier B coverage without filler vs flat top-N word list (I609/I640) and 20 dealt wheels:**
   - **1-turn (68 spokes), `reach=0`:** `46` unique types cover **7.67%** (`IT: 7.63%`) vs flat top-46 **42.43%** (`-34.75 pp`), dealt matched mean `6.89%` (`max 9.34%`, `p=2/20`), dealt slip `6.62%` (`p=5/20`).
   - **2-turn (136 cells, open/closed), `reach=0`:** `136` unique types (`139` total) cover **10.11%** unique / `10.87%` total (`IT: 10.09%`) vs flat top-136 **61.16%** (`-51.05 pp`), dealt matched `8.04%` (`max 10.31%`, `p=1/20`), dealt slip `8.54%` (`max 10.94%`, `p=4/20`).
   - **1-turn, `reach=1`:** `300` unique (`478` total) cover **9.43%** unique / `16.28%` total (`IT: 9.40%`) vs flat top-300 **72.74%** (`-63.31 pp`), dealt matched `9.04%` (`p=8/20`), slip `8.86%` (`p=6/20`).
   - **2-turn, `reach=1`:** `463` unique (`814` total) cover **9.43%** unique / `20.02%` total (`IT: 9.42%`) vs flat top-463 **78.21%** (`-68.77 pp`), dealt matched `8.72%` (`p=5/20`), slip `8.97%` (`p=9/20`).
   - **Ceiling check across ALL 68 inner-disc turns (`reach=0`, dropping the 1-2 turn table limit):**
     - `head.with + tail.with` (`2,091` types): drawn **27.82%** vs flat top-2,091 **92.99%** (`-65.17 pp`), 5 dealt wheels mean `21.61%`.
     - `head.without + tail.with` (`1,422` types): drawn **25.26%** vs flat top-1,422 **89.47%** (`-64.21 pp`), 5 dealt wheels mean `22.49%` (`max 25.67%`).
     - `head.row + tail.row` (`968` types): drawn **29.67%** vs flat top-968 **86.03%** (`-56.36 pp`), 5 dealt wheels mean `23.48%`.
     Over 70% of clean Currier B tokens remain unwritable by any single-glue standing of `two_discs.drawn()` without filler.

3. **Gates 3 & 4 — Edge wall (`-m` at line end, I685) and adjacent identical words (`AA`) on 100%-RT plants without filler:**
   - Clean Currier B: line-end `-m` **17.56% vs 0.51%** (`34.6x`, `IT: 18.68% vs 0.57%`, `32.6x`); adjacent `AA` repeats **1.03%** (`175/16,937`; `IT: 1.01%`).
   - **Gate 4 passes:** 100%-RT `4 x 17` syllable plants naturally reproduce B's adjacent repeat rate without collisions (`1.13%-1.22%` on Latin and Italian).
   - **Gate 3:** without an edge operation, `-m` is `0.00%`; with an explicit reversible line-end closing operation on closed syllables at the right margin, Italian yields **18.39%** line-end `-m` (matching B) and Latin yields **41.06%**.

4. **Gate 5 — Odd-to-even readability (`>= 50%` letters on held-out even folios via `box.battery.syllable_key`):**
   - Although the `17 x 4 x 2` abugida code itself has an oracle letter ceiling of **84.7%** (Latin) and **89.8%** (Italian), collapsing all coda consonants into one open/closed bit prevents `box.battery.syllable_key` (`structured` 1-to-1 rhyme map) from recovering the key on held-out even folios:
     - Latin: **39.7%** letters (`17.3%` syllables), `G = -0.719` vs shuffled `-0.877` — **FAIL (`< 50%`, undecidable)**.
     - Italian: **25.1%** letters (`15.9%` syllables), `G = -0.669` vs shuffled `-0.745` — **FAIL (`< 50%`, undecidable)**.

### Conclusion

Directly gluing outer `R1` and inner `R3`/`R4` pieces of the drawn `f57v` wheel (`box.wheel.two_discs`) as a `4 x 17` (or `2 x 4 x 17`) syllable table without borrowed filler fails on vocabulary coverage (`7.7%-10.1%` unique, indistinguishable from dealt wheels, `35-69 pp` below flat top-N lists) and leaves over `70%` of clean Currier B unwritable even across all 68 turns. No search job is queued for this construction.

## Review (27 Dec 2026, wheel agent)

The criterion fixed above did not come into play: the construction failed necessary conditions (vocabulary, dealt wheels) before any reading, and its readability gate came out undecidable under the criterion (the plant returns 39.7 % of Latin letters and 25.1 % of Italian, below 50 %), not negative. So this is a no for this construction, not a result against the class of wheel procedures, and it does not answer point 4 of issue #19 by itself. It is a wall of table size rather than of syllables: a table of 68 or 136 cells where a cell writes one word cannot write a book of about 3 500 different words (lab_one_letter_one_word, I640, I609); a word built from several cells, or any edit of a piece, stays untested. Two cells reach 1 of 20 against dealt wheels, which is the resolution of 20 wheels, not agreement. On f66r.54 four of the eight words come from the one pair qokar + oteeody (I290); the other four the wheel does not write (I296). Gates 3 and 4 are properties of the plant (the -m at line ends of the Italian plant comes from a closing operation added for that reason). See I688.
