# single_reading: free discs, inscriptions unknown, every word with a single reading (CP-SAT)

```toml
date = "2026-12-30"
name = "lab_single_reading"
family = "astrolab_lab"
what = "Every ring is a free disc again (rings of places, one item on a place, a word is one to rings items under one thread from the outside inwards), but no word of the text may have more than one reading with the items on the wheel. CP-SAT picks the items; cell discs-turn-freely-word-by-word-single-reading."
question = "How many words of the clean prose does the best free-disc wheel write when every word must have a single reading (so that a reader with the same wheel can tell how the discs stood), and how does it read unseen text and Latin?"
measure = "Number of words of the clean prose (f66r, f85r1) the best wheel writes with and without the single reading; CP-SAT picks the items, the reader counts again; the same wheel on the rest of the B prose (ZL and IT) and on Latin of the period folded to 17 letters."
null = "Latin of the period folded to 17 letters, as many words in the same lines; the wheel found on every other line reading the other lines."
control = "A text written by a hidden wheel with a single reading everywhere came back whole (637 of 637, proved). Reversibility read(write(x)) == x asserted on every message tried."
script = "data/results/2026-12-30_lab_single_reading/machine.py"
verdict = "open"
result = "Readability does not kill free discs: single reading costs about 60 words of 615 (550 to 568 of 637, at most 617, against 619 with multiple readings allowed); a wheel of 108 items fitted on two pages writes 78 % of the unseen B words, 98 % of them in one way, against 35 % for Latin; the wheel as a whole is not unambiguous."
facts = []
scripts = ["data/results/2026-12-30_lab_single_reading/machine.py"]
files = ["data/results/2026-12-30_lab_single_reading/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-30_single_reading), author fable_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2026-12-30_lab_three_discs` (which reaches `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/` through the loaded runs). Running it needs CP-SAT (`ortools`, not in the project venv) and `PYTHONPATH=scripts` for `box`.

**Cell:** `discs-turn-freely-word-by-word-single-reading` - added, open (`f66r.54`, `f66r.68`)

**Question.** A free disc writes almost everything (`two_rings` 478, `three_discs` 615 of 637), but the solver takes one-sign items for it and a word can then be cut in several ways: a reader with the same wheel cannot tell how the discs stood. Here all rings are free and no word of the text may have two readings with the items of the wheel. For a word the writer takes the places under the thread (ring by ring), the reader finds them again from the word.

**Detail.** For `f66r.54` the wheel found writes the whole line, each word in one way: `qok`+`eeo`+`dy`, `q`+`o`+`keody` (2x), `qok`+`ar`, `sh`+`e`+`ky`, `ok`+`e`+`dy`, `k`+`o`+`dary`. On `f66r.68` it does not write `dairaly` and `dairal`.

**Numbers** (3 rings of 36 places, 637 words of clean prose; CP-SAT picks items, the reader recounts):

| | single reading | several readings allowed |
|---|---|---|
| clean prose | 550 to 568 (at most 617) | 619, of which with a single reading 202 |
| unseen lines (wheel from 34, read 34) | 223 of 325, single reading 210 | 257, single reading 73 |
| rest of B prose, ZL (81 leaves, 22,504 words) | 17,447, single reading 17,133 | 19,634, single reading 5,727 |
| rest of B prose, IT (22,151 words) | 17,597, single reading 17,478 | |
| Latin folded to 17 letters, 637 words and another 22,504 | 441 and 7,949 | 441 and 8,344 |

- Two rings of 36: 454 with a single reading (proved best), 479 without the condition.
- Control: the text of a hidden wheel with a single reading comes back whole (637 of 637, proved).
- Reversibility: what the reader finds the writer writes again (all words of the text). The wheel as a whole is not unambiguous: 75 to 156 strings can be read in two ways, of 200 random messages 139 to 166 read back.

**Conclusion.** Readability does not kill free discs: it costs about 60 words of 615. The wheel of 108 items found on two pages writes 78 % of the B words it has not seen, and 98 % of them in one way; with Latin the same procedure gives 35 %. It is the known three-slot build of a word, now as a device with a size. About the program of the hand it says only that a message would have to be at the places under the thread, and the reading "place = letter" is closed in the main repo (I421 to I438).

**Limits.** Unambiguity only for the words of the text, not for the whole wheel; spaces given; each item once; a piece is a whole item; 36 places. The word "wheel" here means a machine with inscriptions chosen by the solver, not the drawn f57v wheel; the run says nothing about f57v. "From the outside inwards" for free rings is only the order of the compartments in a word, not a direction of the hand on the wheel.

**Next.** Force unambiguity of the whole wheel and reading without spaces; what determines the place under the thread if not the letter directly (a state from the previous word, an unwritten sign of the row).
