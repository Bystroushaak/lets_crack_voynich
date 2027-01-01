# held_pair_seam_null: a pair of rings held for a line against a null that keeps the seam and the paragraph

```toml
date = "2027-01-01"
name = "lab_held_pair_seam_null"
family = "astrolab_lab"
what = "The fitted machine of three_discs unchanged (three rings of 36 places, inscriptions picked by CP-SAT, layout 12|3: rings 1 and 2 hold their mutual turn for the whole line, the third turns freely) judged against nulls that keep the seam (what a word begins with after what the word before ends with), the edges of the line and the likeness of words within a paragraph. Cell three-discs-pair-held-for-the-line-third-free."
question = "The cell stood on one fit: the text 564 words against 531 to 547 for the words of each page dealt among its lines. That null also broke the seam, the edges of the lines and the fact that the words of one paragraph are alike. Is the pair really held for a line?"
measure = "Words of the 637 of the clean prose written by the fitted machine (each fit 60 s, best not proved), the text fitted eight times against draws of the null."
null = "Seam null: a word inside a line changes place only with a word with the same first and last sign on its page (or in its paragraph, 15 paragraphs); the first and last word of every line stay; a word repeated in a line travels with its repeats. Variants keeping only the first or only the last sign."
control = "A text written by a hidden machine under 12|3 comes back whole (637) and falls under both nulls (366 dealt over the page, 372 within the paragraph); but it falls to 370 even when only 79 words moved (ceiling 558): the solver finds the hidden arrangement only when it fits whole, so the fall shows the limit of the solver. Null verified on 200 draws: every place keeps its first and last sign, the edges stand, a word does not leave its page or paragraph."
script = "data/results/2027-01-01_lab_held_pair_seam_null/machine.py"
verdict = "no"
result = "The same text fitted eight times gives 532 to 565 words (mean 549.6, spread 13.8), so the earlier 564 against 531 to 547 lay inside the spread of the solver; against the page null about 13 words remain (2.2 standard errors), against the paragraph null 2 to 3, that is nothing; the fit profits from the likeness of words inside a paragraph, not from a turn held for the line, and the cell is proposed to be excluded."
facts = []
scripts = ["data/results/2027-01-01_lab_held_pair_seam_null/machine.py"]
files = ["data/results/2027-01-01_lab_held_pair_seam_null/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_astrolab/2027-01-01_held_pair_seam_null), author fable_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-30_lab_three_discs`. Running it needs CP-SAT (`ortools`, not in the project venv) and `PYTHONPATH=scripts` for `box`.

**Cell:** `three-discs-pair-held-for-the-line-third-free` - proposed to be excluded (`f66r.68`; prose of f66r and f85r1 whole)

**Inscriptions: free (a bound only).** The machine is the fit from `three_discs` unchanged: three rings of 36 places, inscriptions picked by CP-SAT, layout `12|3` (rings 1 and 2 hold their mutual turn for the whole line, the third turns freely). The run says nothing about the drawn f57v.

**Question.** The cell stood on one fit: the text 564 words against 531 to 547 for the words of each page dealt among its lines. That null also broke the seam, the edges of lines and the fact that the words of one paragraph are alike. Is the pair really held for a line? **Place.** `f66r.68` `sair,ol daiin daiin dal dol cheody dairaly dairal dolar,shy,dor`: one turn gives `d` against `ol` and `daiir` against `al`, from that `dol`, `dolar`, `dairal`, `dairaly`.

**Null.** A word inside a line changes place only with a word with the same first and last sign (the seam stays exactly), the first and last word of a line stand, a word repeated in a line goes with its repeats. Once over the whole page, once only inside the paragraph (15 paragraphs).

**Numbers** (words of 637; each fit 60 s, the best not proved):

| what is fitted | fits | mean ± spread | range |
|---|---|---|---|
| text, the same eight times | 8 | 549.6 ± 13.8 | 532 to 565 |
| dealt over the page, the place keeps the first and the last sign (288 to 327 words elsewhere) | 8 draws | 536.2 ± 10.7 | 522 to 549 |
| dealt within the paragraph, first and last sign (167 to 198 words elsewhere) | 6 draws | 546.8 | 537 to 556 |
| dealt within the paragraph, first sign only (338 to 355 words elsewhere) | 6 draws | 547.8 ± 11.9 | 526 to 561 |
| planted text / dealt over the page / within the paragraph | 1 / 3 / 5 | 637 / 366 / 372 | 355 to 380 |

**Reading.**
- The same text gives 532 to 565 on repeated fitting: the placing step does not converge in 33 s. The difference 564 against 531 to 547 of 30 Dec lay inside that spread.
- Against the page about 13 words remain (2.2 standard errors), against the paragraph 2 to 3, that is nothing. The fit profits from the likeness of words inside a paragraph, not from a turn held for the line. The seam alone does not explain the lead (the page null keeps it and the text is still higher).
- The prediction of the head of the machine (the lead falls to the noise of the solver) came out.

**Control.** The planted text comes back whole and falls under both nulls. But it falls to 370 even when only 79 words moved (ceiling 558): the solver finds the hidden arrangement only when it fits whole, so the fall shows the limit of the solver. The null verified on 200 draws: every place keeps its first and last sign, the edges stand, a word does not leave its page or paragraph; repetitions in a line: dealt text 19 to 30, text 19. Two draws of the paragraph null five times: 537, 554, 542, 522, 534 and 537, 549, 555, 563, 538.

**Limits.** The spread of a fit is ± 14 words; a share of the held pair below about 12 words (2 %) the run does not see. Only clean pages, 36 places, whole items. The null shifts counts of repeated words (repetition travels as a bundle); according to `para_aperture` that adds units of words to the text, so the difference of 2 to 3 words against the paragraph is smaller still. The other layouts (`1|23`, `13|2`, `123`) failed the control already in `three_discs` and are not judged here either.

**Next.** In the branch of free inscriptions nothing is left above the null that would bind the words of one line. The paragraph as a unit of vocabulary is a known imprint (`ParaBurst` 1.20x).
