# 2026-10-21 hruba_family_verdict_gain

```toml
name = "hruba_family_verdict_gain"
date = 2026-10-21
datum_zdroj = "git: commit c61e1d9e, which added the oldest file"
family = "hruba_old"
what = "The s3b verdict for page and prevword: reads nothing (I148)"
question = "rerank: per family x language, which programs enter the top 20 by gain that were not in the top 20 by the old rank min(gain, gain_diff) (gain_diff = gain - gain_shuffled), and does every plant of hruba_s3 (lamac_hruba --plant) stay rank 1 by gain? verdict: does any of those new programs read (page: test A) or read better at the true places of the row (prevword: test B)?"
measure = "A and B as in hruba_family_verdict (scripts/archive/lamac_verdict.py, same arguments, same code): A d = lexicon(text) - lexicon(shuffled words), READABLE when d > max(D_FLOOR, median + 3 x 1.4826 MAD) of the family x language's programs, here the morning's 20 by the old rank and the new ones together; B PASS when the true places beat all 20 permutations."
null = "not written"
control = "rerank: the s3b plants (k3 msh, A msh ins80) rank 1 by gain. verdict: the morning's plant checkpoints (verdict_*_plant*) for page, prevword_k0, prevword_k1; new plant jobs (verdictg_B_*_plant*) for the families the morning did not read. Prediction (written before the run) rerank: every plant rank 1 by gain too (plant gain 0.24 to 0.8 against rivals at most ~0.07); 10 to 15 of the top 20 by gain new in every cell, as the s3b null's one draw (sd 0.07 to 0.088) is as wide as the spread of the top gains; the new ones carry a gain_shuffled of about half their gain or more (gain the shuffling of the words does not take away). verdict: the new programs mostly noise: page A at most one READABLE per…"
script = "scripts/archive/analysis/hruba_family_verdict_gain.py"
scripts = ["scripts/archive/analysis/hruba_family_verdict_gain.py"]
commit = "c61e1d9e"
verdict = "no / with reservations"
result = "no. Reading against shuffled words (A): of the top 20 by rank in 27 cells family × language 13 of 540 are above the threshold and read runs of single letters; of the programs new in the top 20 by gain 0 of 93. The π-null of places (B, 20 permutations): plants 36 of 36, manuscript 22 of 180 and 27 of 244 (11 to 12%, as the selection of programs on the true wheel gives), gains 0.0005 to 0.014 against 0.004 to 0.07 for plants. · I148: Undecided (26 Oct, I199: the check in the manuscript regime would not have passed from F 0.4; \"reads nothing\" is no information about the wheel): Brute force s3b, a turn per page (page) and from the previous word (prevword k0, k1, km1): no program reads, neither by rank nor by gain (A (reading against shuffled words): top 20 by rank 13 of 540 programs above the threshold, they read runs of single letters; new in the top 20 by gain 0 of 93; B (π-null, 20 permutations of places): plants 36 of 36, manuscript 22 of 180 (morning selection) and 27 of 244 (new by gain), 11 to 12%, as the selection on the true wheel gives, gains 0.0005 to 0.014 against 0.004 to 0.07 for plants)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: The s3b verdict for page and prevword: reads nothing (I148); docs/fakta/fakta.toml I148"
facts = ["I148"]
files = ["hruba_family_verdict_gain_jobs.txt", "hruba_family_verdict_gain_run.txt"]
data_in_git = true
filled = "auto"
```

The s3b verdict for page and prevword: reads nothing (I148)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [hruba_family_verdict_gain_jobs.txt](hruba_family_verdict_gain_jobs.txt), [hruba_family_verdict_gain_run.txt](hruba_family_verdict_gain_run.txt).
