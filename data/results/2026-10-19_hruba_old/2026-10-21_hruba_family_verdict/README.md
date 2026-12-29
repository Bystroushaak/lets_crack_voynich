# 2026-10-21 hruba_family_verdict

```toml
name = "hruba_family_verdict"
date = 2026-10-21
datum_zdroj = "mtime of the oldest file (not versioned)"
family = "hruba_old"
what = "The s3b verdict for page and prevword: reads nothing (I148)"
question = "A (read): does a top program of a family read the manuscript as the language clearly better than it reads the same text with the words shuffled across the lines, by more than that difference varies among the family's top programs? B (perm, prevword only): does a top program read the text better at the true places of the row than at every one of 20 permutations of them?"
measure = "A: d = lexicon(text) - lexicon(shuffled), lexicon = share of the output's letters in lexicon words of 5 letters or more, after the second-stage anneal (1e6 moves, 2 chains) of each; bits per letter beside it. A program is READABLE when d > max(D_FLOOR, median + 3 x 1.4826 MAD) of the d of the family x language's programs (the threshold). B: gain_k = bits per piece at permutation k - at the true places, the key annealed anew each time (20000 moves); PASS when every gain_k > 0 (p < 1/21)."
null = "not written"
control = "the plants in the manuscript's shape with 80 % insert nulls (lamac_hruba msh ins80; prevword with 4 % of the scribe's errors): plant A (k2 opposite prev proj_above + prev prev proj_below) for every family, plant k3 (k3 prev whole + next next proj_above) for prevword, in every language. A: the plant's d must clear the threshold of its family x language; B: the plant must PASS. Prediction (written before the run) A: the manuscript's d within +-0.03 of 0 and no program READABLE; plant A d +0.05 to +0.3. B: the plants PASS with min gain over +0.01; the manuscript's programs better than about half of the permutations."
script = "scripts/archive/analysis/hruba_family_verdict.py"
scripts = ["scripts/archive/analysis/hruba_family_verdict.py"]
commit = "not written"
verdict = "no / with reservations"
result = "no. Reading against shuffled words (A): of the top 20 by rank in 27 cells family × language 13 of 540 are above the threshold and read runs of single letters; of the programs new in the top 20 by gain 0 of 93. The π-null of places (B, 20 permutations): plants 36 of 36, manuscript 22 of 180 and 27 of 244 (11 to 12%, as the selection of programs on the true wheel gives), gains 0.0005 to 0.014 against 0.004 to 0.07 for plants. · I148: Undecided (26 Oct, I199: the check in the manuscript regime would not have passed from F 0.4; \"reads nothing\" is no information about the wheel): Brute force s3b, a turn per page (page) and from the previous word (prevword k0, k1, km1): no program reads, neither by rank nor by gain (A (reading against shuffled words): top 20 by rank 13 of 540 programs above the threshold, they read runs of single letters; new in the top 20 by gain 0 of 93; B (π-null, 20 permutations of places): plants 36 of 36, manuscript 22 of 180 (morning selection) and 27 of 244 (new by gain), 11 to 12%, as the selection on the true wheel gives, gains 0.0005 to 0.014 against 0.004 to 0.07 for plants)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: The s3b verdict for page and prevword: reads nothing (I148); docs/fakta/fakta.toml I148"
facts = ["I148"]
files = ["hruba_family_verdict_jobs.txt", "hruba_family_verdict_run.txt"]
data_in_git = true
filled = "auto"
```

The s3b verdict for page and prevword: reads nothing (I148)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [hruba_family_verdict_jobs.txt](hruba_family_verdict_jobs.txt), [hruba_family_verdict_run.txt](hruba_family_verdict_run.txt).
