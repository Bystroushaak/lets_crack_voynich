# 2026-10-21 hruba_s3b_gain_rerank

```toml
name = "hruba_s3b_gain_rerank"
date = 2026-10-21
datum_zdroj = "git: commit c61e1d9e, which added the oldest file"
family = "hruba_old"
what = "The s3b families of the brute force ranked by the gain alone, without the null of the words shuffled across the lines (nsh), and the verdict of scripts/archive/analysis/hruba_family_verdict.py on the programs that on…"
question = "rerank: per family x language, which programs enter the top 20 by gain that were not in the top 20 by the old rank min(gain, gain_diff) (gain_diff = gain - gain_shuffled), and does every plant of hruba_s3 (lamac_hruba --plant) stay rank 1 by gain? verdict: does any of those new programs read (page: test A) or read better at the true places of the row (prevword: test B)?"
measure = "A and B as in hruba_family_verdict (scripts/archive/lamac_verdict.py, same arguments, same code): A d = lexicon(text) - lexicon(shuffled words), READABLE when d > max(D_FLOOR, median + 3 x 1.4826 MAD) of the family x language's programs, here the morning's 20 by the old rank and the new ones together; B PASS when the true places beat all 20 permutations."
null = "not written"
control = "rerank: the s3b plants (k3 msh, A msh ins80) rank 1 by gain. verdict: the morning's plant checkpoints (verdict_*_plant*) for page, prevword_k0, prevword_k1; new plant jobs (verdictg_B_*_plant*) for the families the morning did not read. Prediction (written before the run) rerank: every plant rank 1 by gain too (plant gain 0.24 to 0.8 against rivals at most ~0.07); 10 to 15 of the top 20 by gain new in every cell, as the s3b null's one draw (sd 0.07 to 0.088) is as wide as the spread of the top gains; the new ones carry a gain_shuffled of about half their gain or more (gain the shuffling of the words does not take away). verdict: the new programs mostly noise: page A at most one READABLE per…"
script = "scripts/archive/analysis/hruba_family_verdict_gain.py"
scripts = ["scripts/archive/analysis/hruba_family_verdict_gain.py"]
commit = "c61e1d9e"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["hruba_s3b_gain_rerank_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

The s3b families of the brute force ranked by the gain alone, without the null of the words shuffled across the lines (nsh), and the verdict of scripts/hruba_family_verdict.py on the programs that on…

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [hruba_s3b_gain_rerank_run.txt](hruba_s3b_gain_rerank_run.txt).
