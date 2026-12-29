# 2026-10-20 hruba_score_summary

```toml
name = "hruba_score_summary"
date = 2026-10-20
datum_zdroj = "git: commit 216e7c8e, which added the oldest file"
family = "hruba_old"
what = "The s2 score of the brute force does not see a partial cipher (I140)"
question = "does the score find a plant that the program writes only in part (foreign pieces), and how large is the manuscript's statistic against the null text under s3?"
measure = "per control section: the planted program's rank among the annealed programs by lamac_hruba.ranking_score (s2: min(gain, vs single); s3: gain per written piece; nsh: the smaller of that gain and that gain less the same program's gain on the shuffled text), recomputed from the rows, so runs cut by the time limit get a rank too. Per manuscript section: the distribution of the ranking statistic over its annealed programs."
null = "s3: the regrouped null of each program; nsh: the same program on the text with its words shuffled across the lines; \"s3 null\" section: the s6 sample's words shuffled across its pages."
control = "the plant sections themselves (program A = k2 opposite prev proj_above + prev prev proj_below)."
script = "scripts/archive/hruba_score_summary.py"
scripts = ["scripts/archive/hruba_score_summary.py"]
commit = "216e7c8e"
verdict = "holds"
result = "holds, s2 is blind to a partial cipher. Replace F 0.4: A rank 1 of 60 (vs single +0.164, 10/16 letters of the key); F 0.5: rank 5 of 59 and 4 of 61 (prevword); F 0.7: rank 20 of 62 (turn per page), 38 of 60 (prevword), the indicator cut off by the limit (from the lines 32 of 63), the second stage returns 6/16 letters and reads nothing. Insert F 0.7 (cut off after 7,200 s): from the lines rank 2 of 47 and 2 of 62; in the manuscript's form s2 rank 2 of 48 (gain +0.062, vs single +0.339), s3 rank 1 of 16 (gain +0.297). Why: a discarded piece costs D = 3.919 bits; A writes in the turn 0.185 pieces and has 3.898 bits per piece (null 3.921), the table `k2 quarter proj_above` writes 0.837 pieces and has 3.715 (null 3.797), because a short covered piece with a free key costs only ~0.2 bits less than D. A true program that writes less than (D − 3.715) / (D − 3.289) ≈ 0.32 pieces in the turn thus does not win even with the true key (3.289 = letters per written piece with the true key); A on the manuscript writes in the turn 0.112 (page) and 0.181 (prevword) pieces. Annealing does not find a sparse signal: the true key 3.924 bits per piece, the annealed one 3.898 (a better score than the truth), 10/16 letters, 20,000 and 200,000 moves the same. The plant moreover had a wrong shape: one Latin word per word of the manuscript gives 18.68 glyphs per word against 4.61 in the manuscript (4.52 for prevword); in the manuscript's form (word lengths in pieces, one Latin stream across word boundaries) 7.64 at F 0 and 5.91 at F 0.7."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: The s2 score of the brute force does not see a partial cipher (I140)"
facts = []
files = ["hruba_score_summary_run.txt"]
data_in_git = true
filled = "auto"
```

The s2 score of the brute force does not see a partial cipher (I140)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [hruba_score_summary_run.txt](hruba_score_summary_run.txt).
