# Fifth independent review: gaps in the ink at I85 and I87

8 Oct 2026, task "look for what is wrong". It follows the [fourth review](spojeni_recenze_4.md), whose finding 3 wanted the gaps inside words measured by the same yardstick. I changed nothing, I only read, recounted and looked at the scan. My own counts are ad hoc through the functions `unrolled` and `gaps_of` from `scripts/archive/analysis/f57v_ring1_gaps.py`; I drew the pictures outside the repository.

**Verdict.** The claim about `sal` does not hold: 9.0 points is the distance from `a` to the tip of the long stroke of `l`, not a gap between letters, and at the height of the bodies of the letters there it is 18.5 points, two to three times more than between `a` and `l` in words of the same ring. `sa`–`l` and `l`–`y` are both at the edge and the measurement does not decide between `sal,y` and `sa` `l` `y`. I87 holds with a caveat: the marks of groups stand further apart than the letters of a word (that comes out even under a fair comparison), but not "like items" (they stand closer than items with a word) and both "exceptions written close as one word" are an error of the measure, not of the scribe.

## Findings, from the most serious

### 1. `sa`–`l` 9.0 is the gap to the tip of the tail of `l`; at the height of the bodies of the letters it is 18.5 and `sal` as "one piece" does not follow from the measurement

**What is wrong.** The gap is counted over the whole height of the band (radii 1078 to 1172). `l` has a long stroke that runs left and down under `a`; the columns under `a` thus have ink and the gap shortens. The project knows this itself: the docstring of `scripts/f57v_reading.py` (lines 9 to 12) says "the long stroke of l that runs under a hid the first gap in the count of ink over the whole height of the line" and gives at the height of the bodies 17 points. The new measurement returned to the count over the whole height and built the conclusion on it.

**Evidence.**

- The same script, only another band (the mask unchanged):

| band (radii) | `sa`–`l` | `l`–`y` | inside words: count, median, 9 of 10 up to |
|---|---|---|---|
| 1078 to 1172 (printout) | 9.0 | 21.6 | 63; 7.1; 12.2 |
| 1085 to 1160 | 13.0 | 21.6 | 68; 7.5; – |
| 1092 to 1122 (bodies of letters) | 18.5 | 25.5 | 124; 9.0; 16.1 |
| 1095 to 1120, `DARKER` 18 | 20.8 | 25.9 | 117; 8.2; – |

- At the height of the bodies `sa`–`l` is 18.5: equally large or larger gaps inside words are 10 of 124, the widest gap per word has this size or larger in 8 words of 29, and among 53 pairs of items it is the smallest gap at all (second `l g` 19.2, third `l`–`y` 25.5, fourth `okal` `okal` 26.7; median 46.7). `l`–`y` 25.5: equally large or larger gaps inside words 6 of 124. Both gaps lie on the same edge; the difference "one is inside a word, the other at the edge" is made only by the tail of `l`.
- A like-for-like comparison: `al` stands in the first ring six times inside a word (`okal` twice, `dal`, `ddal`, `dkals`, `shkeal`). On the scan `l` touches `a` there or fits closely to it; at the height of the bodies `dal` has two gaps for two joins, 4.7 and 5.9, `ddal` 9.8 and 5.5. For `sa` `l` it is 18.5 between the bodies. `l` is there set off from `a` two to three times more than in `dal`, `ddal` and `okal`.
- The angles of `sa` (311.60 to 315.35) and `l` (316.20 to 318.20) are not measured, they are entered by hand (`SPLIT`, `scripts/f57v_reading.py` line 29; the table `f57v_prstence.tsv` has only `sal` 311.60 to 318.20). The gap between them, 0.85°, is exactly those 16.7 points of the old measurement at the height of the bodies. The number 9.0 itself is not entered (I measured the widest stretch without ink between the centres of `sa` and `l`: 9.0 in the whole band, 18.5 at the height of the bodies), but the row I85 now carries for the same place 16.7 and 9.0 and the conclusion chose the smaller.
- "As much as the largest gap inside `saiin` (9.8)": `saiin` has in the mask five gaps for three joins of glyphs (4.7; 4.7; 9.8; 5.1; 3.5). The word is pale, `s` and `a` almost missing in the mask (visible also on `images/teorie/f57v_prstenec1_mezery.jpg` at left: only dots remain of the letters). The gaps in `saiin` are dropouts of the mask, not gaps between letters; as a yardstick for `sa`–`l` it is not suitable.

**How to fix.** Withdraw the sentence "`sal` is written as one piece and our division is not supported by the gaps" and "the transcription `sal,y` describes it exactly" from `remotefox_analyza_kola_pokusy.md` (bullet "Gaps measured in the ink"), from FAKTA I85, from the page `remotefox_analyza_spojeni_dokumentu.md` (lines 30 and 263) and from the diary 09:00. What can be said: "over the whole height of the line it is 9 points between `a` and the tip of the stroke of `l`, 18.5 between the bodies of the letters; between `l` and `y` 21.6 and 25.5. In the words of the ring `l` clings to `a` (to 6 to 10 points). Both gaps are larger than inside words and smaller than between items; they do not decide the reading." That is the sentence that the row I85 already has ("the gaps do not decide the reading"). If it were to be measured further: take the gaps between the bodies of glyphs at hand-marked joins, not from a projection.

**How much it changes the conclusion.** It reverses it. From "the measurement says that the transcription is right and the division was ours" there remains "undecided", as after the fourth review. The question for RemoteFox "whether to return the division" has no support in the measurement in either direction.

### 2. I87: `l g` and `f o` are not "written close as one word"; it is the tail of `g` and the shoulder of `f`

**What is wrong.** The same error of the measure as in finding 1. `g` has a stroke that runs left under `l`; `f` has a loop that overhangs to the right above `o`. Between the bodies of the signs there are gaps as for the other pairs. `d o` (13.4) is made by a dot in the mask between the signs.

**Evidence.** The widest stretch without ink between the centres of both marks, first ring:

| pair | whole band (printout) | height of bodies (1092 to 1122) |
|---|---|---|
| `l g` | 3.9 | 19.2 |
| `f o` | 6.3 | 36.5 |
| `d o` | 13.4 | 28.3 |
| `l y` | 21.6 | 25.5 |
| `v r` | 26.3 | 28.7 |
| `o d` | 27.5 | 27.9 |
| `s y` | 29.1 | 31.0 |
| `o l` | 30.6 | 33.0 |
| `o k` | 31.4 | 31.4 |
| `a r` | 45.2 | 48.3 |

On the scan (band 5° to 21° and 35° to 44°) `l` and `g` and `f` and `o` stand visibly apart; under `l` runs only the lower stroke of `g`. The same holds for "a mark close to a word": `okal` `d` 7.5 is a fragment of a gap divided by dots (in the printout `f57v_ring1_gaps_run.txt` there are between `okal` and `d` three gaps: 4.7, 7.5, 7.5); by the table of angles there are 21.6 points between them.

**How to fix.** Strike the sentence about exceptions from the write-up (bold result, bullet "Against I76"), from FAKTA I87 ("`l g` and `f o` are written close"), from the page (lines 16 and 201) and from `CHANGELOG.md` (line 13). Replacement: "no pair of marks is written on the scan as one word; three small values (`l g`, `f o`, `d o`) are made by a lower stroke, a shoulder and a dot in the mask". Add to the script a second column with the band at the height of the bodies.

**How much it changes the conclusion.** It strengthens the main sentence of I87 (ten pairs of ten have between the bodies 19 to 48 points), but the sentence "the reading 'a group of marks is a piece of a word written with spaces' holds at most for `l g`, `f o` and maybe `d o`" falls whole. At the same time it is a direct demonstration that values under 15 points from this measure cannot be trusted for one pair, and `sa`–`l` 9.0 is exactly such a value.

### 3. I87: "stand apart like separate items" says more than the numbers; marks of groups stand closer than items with a word

**What is wrong.** The title, the bold result, FAKTA I87 and the summary of the page say "like separate items". The numbers say "between both, closer to items", which is exactly the prediction from the docstring.

**Evidence.**

- First ring: two marks median 26.9, a mark and a word 41.4, two words 38.9. Nine of ten pairs of marks lie below the median of pairs of words; the Mann–Whitney test of pairs of marks against pairs with a word 0.3 %, against pairs of words 0.6 %. At the height of the bodies the same (29.8 against 55.8 and 47.1; one pair of marks of ten above the median of pairs of words).
- Third ring: three pairs (15.8; 25.2; 29.0) against 32.5 and 30.7; test 27 %, i.e. it says nothing in either direction. "Rings 1 and 3" in the write-up stands on the first.
- Against words the difference holds even under a fair comparison (see finding 4): seven of ten pairs are above the limit below which nine of ten of the widest gaps of words lie (15.3); the remaining three are those from finding 2.

**How to fix.** "Marks in groups stand further apart than the letters of a word (27 against 9 points, widest gap per word) and closer than items of which at least one is a word (39 to 41); the prediction came out." State the third ring as three pairs without power.

**How much it changes the conclusion.** The direction against I76 ("on the wheel they are not written as a word") holds. The stronger reading falls, that a group of marks is a row of items like any other: they are drawn closer to each other, which can be read both ways (a group, or a freely written word).

### 4. The comparison 26.9 against 7.1 is not the same measure; "median 7.1 inside words" is a median only of those gaps that are visible

**What is wrong.** Between two items the widest stretch is taken, inside words all stretches from 3 points. And those 63 gaps are not "gaps between letters": the first ring has 29 words of three or more glyphs (not 37) with 98 joins of glyphs; there are 63 gaps, five words have none (`defo`, `ofol`, `sar`, `oty`, `pchchy`), and a part of those 63 are dropouts of pale ink.

**Evidence.**

- The widest gap per word: first ring median 9.0 (29 words, five with zero), third 7.1 (18 words). Against 26.9 and 25.2 the difference remains (test 0.3 % and 0.8 %). The conclusion does not change, the number "7" in the sentences "27 against 7" should be "9".
- The largest gaps inside words are dropouts of the mask: `daram` 30.2 and 12.2, `okeey` 21.6 and 13.0 are pale words to which the mask left two thirds of the width (ink in 65 and 67 % of columns; for `defo` 100 %). On the drawn band of `daram` remained `d`, a bit of `r` and `m`. `rkedam` has four gaps, of them two in the disintegrated `k`. "Nine of ten up to 12.2" and "the largest 30.2" thus describe the mask, not the writing.
- How many gaps there are depends on the threshold, the median hardly: `DARKER` 14 / 18 / 26 / 34 gives 41 / 51 / 63 / 81 gaps inside words, median 5.9 / 6.3 / 7.1 / 7.1. At the height of the bodies there are 124 gaps for 98 joins, i.e. also gaps between strokes of one glyph.
- The lower limit of 3 points (`LEAST`) discards everything smaller; at least 35 joins of 98 have no gap at all. A typical join of letters has a gap of 0 to 7, not 7.

**How to fix.** Add to both printouts a row "widest gap per word" and the number of words and joins; in sentences write "where a gap between letters is visible, it has about 7 points; a third of joins have none". Pale words (`daram`, `okeey`, `saiin`, `shkeal`) either leave out, or say that their gaps are dropouts.

**How much it changes the conclusion.** Medians little. It changes the reading of the upper end: "21.6 is larger than 61 of 63 gaps inside words" is true, but the two larger (`daram`, `okeey`) are not gaps; without them `l`–`y` is above everything that is visible inside words.

### 5. "Between items median 32.2" is fragile: 62 gaps for 53 pairs, fragments pull it down

**Evidence.** Nine extra gaps are fragments between dots (`okal` and `d` three times, `shkeal` and `dydas`, `l` and `shkeal`, `d` and `o` twice). Another mask: `SPECK` 3 gives 78 gaps and median 21.6, `DARKER` 14 gives 75 and 23.2, `DARKER` 34 gives 57 and 38.5. The widest stretch per pair (as `f57v_mark_gaps.py` counts it) is stable: the median between items is almost exactly the distance from the table of angles (two marks 26.9 against 27.0; a mark and a word 41.4 against 42.2; two words 38.9 against 39.3).

**How to fix.** In I85 give the widest stretch per pair (53 pairs, median 37.7; the fourth review had from the old measurement 37.3), not 32.2 from fragments. Recount the sentences "smaller than 45 of 62 gaps between items" to 53 pairs (`l`–`y` 21.6: smaller or equal 8 of 53).

**How much it changes the conclusion.** Little; `l`–`y` stays at the lower edge of gaps between items.

### 6. The measure of I87 measures nothing extra against the table of angles; the kind of item and two pairs stand on a manual division

The widest gap between two items comes out to tenths the same as the difference of angles from `f57v_prstence.tsv` (see finding 5), except where there is a dot in the gap or an overhang of a stroke. New in I87 is only the comparison with gaps inside words. The pairs `l y` (in "two marks") and `sa` `l` (in "a mark and a word") exist only thanks to `SPLIT`; without it there are nine pairs of marks in the first ring and the median does not change (27.5). The write-up says so in the limits ("the kind of item by our reading"), but the list of pairs states `l y` without it.

## Numbers in the documents against the printouts

They fit: `remotefox_analyza_kola_pokusy.md` (bullet "Gaps measured in the ink" and also the table and lists of I87), FAKTA I85 and I87, the page (lines 16, 30, 201, 263; rounded), `CHANGELOG.md` line 13. The order of pairs "in the order of the write-up" corresponds to the printout. The number of words of the ring is not given in the documents; there are 29 of three or more glyphs.

## What was not confirmed

- **The mask as such does not change `sa`–`l` and `l`–`y`.** `DARKER` 14 to 34, `AROUND` 12 and 40, `SPECK` 3, `FILLED` 1 and 4: `sa`–`l` 6.3 to 11.0, `l`–`y` 20.8 to 22.4. The result is sensitive to the band (height), not to thresholds.
- **Classifying gaps by the centre does no harm.** No gap classified "inside a word" extends over the edge of an item (0 of 63); the angles of items from the table fit the ink.
- **Drawn circles in the band of the first ring there are not.** The ink by rows of the band has no row that would run all round; the share of columns with ink is in all twelve sectors 54 to 66 %.
- **On dark ink the red stretches fit the scan** (start of the ring, `qokar`, `okal`, `defo`). They do not fit only for pale words.
- **The main direction of I87 did not fall** neither at the widest gap per word nor at the height of the bodies.

## What I went through and how deeply

- Both scripts line by line, both printouts, `f57v_reading.py`, `ring_items` in `f57v_turntable.py`; sentences in `remotefox_analyza_kola_pokusy.md`, FAKTA I85 and I87, on the page and in `CHANGELOG.md` against the printouts.
- A recount of the first ring: gaps by words, twelve settings of the mask and band, the order of `sa`–`l` and `l`–`y` in every distribution, pairs of marks between the centres of items in two bands, the Mann–Whitney test.
- By eye: both pictures from `images/teorie/`, three sectors of the band under the scan (30°, 210°, 300°) and eight crops of the scan (`sa l y`, `l g`, `f o`, `dal`, `ddal`, `okal okal d o`, `shkeal`, `dkals`).
- The third ring only by recount (median, widest gap per word, test); I did not look at its scan and I did not try the band at the height of the bodies for it.
- I did not go through: how the table `f57v_prstence.tsv` arose (who measured the angles and from what), the fourth ring, the old script `f57v_ring1_start`. The band at the height of the bodies (1092 to 1122) I chose by eye according to the drawn band; it is a coarser measure than a manual marking of joins and has its own flaw (gaps between strokes of one glyph, 124 gaps for 98 joins), so the numbers 18.5 and 25.5 are an estimate, not a new truth.
