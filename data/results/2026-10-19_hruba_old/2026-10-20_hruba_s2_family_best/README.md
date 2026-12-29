# 2026-10-20 hruba_s2_family_best

```toml
name = "hruba_s2_family_best"
date = 2026-10-20
datum_zdroj = "git: commit 216e7c8e, which added the oldest file"
family = "hruba_old"
what = "The s2 score of the brute force does not see a partial cipher (I140)"
question = "how far does the best program of each s2 family get above reading without the wheel, and does any reach the reading threshold +0.40?"
measure = "per annealed program: vs single (bits per piece without the wheel less with it) and the ranking score of s2, min(gain over the null, vs single); programs whose output does not depend on the turn (turn_matters false, a fixed table) are dropped first, as lamac_hruba_rank does."
null = "the s2 null of each program (the same program on the wheel with each ring's texts shuffled)."
control = "none here; the plants of these families are the hruba_plant_* checkpoints, which are skipped. Score s2 does not see a plant the program writes only in part (data/results/2026-10-19_hruba_old/2026-10-20_hruba_score_summary/hruba_score_summary_run.txt), so these numbers rule nothing out."
script = "scripts/archive/hruba_s2_family_best.py"
scripts = ["scripts/archive/hruba_s2_family_best.py"]
commit = "216e7c8e"
verdict = "holds"
result = "holds, s2 is blind to a partial cipher. Replace F 0.4: A rank 1 of 60 (vs single +0.164, 10/16 letters of the key); F 0.5: rank 5 of 59 and 4 of 61 (prevword); F 0.7: rank 20 of 62 (turn per page), 38 of 60 (prevword), the indicator cut off by the limit (from the lines 32 of 63), the second stage returns 6/16 letters and reads nothing. Insert F 0.7 (cut off after 7,200 s): from the lines rank 2 of 47 and 2 of 62; in the manuscript's form s2 rank 2 of 48 (gain +0.062, vs single +0.339), s3 rank 1 of 16 (gain +0.297). Why: a discarded piece costs D = 3.919 bits; A writes in the turn 0.185 pieces and has 3.898 bits per piece (null 3.921), the table `k2 quarter proj_above` writes 0.837 pieces and has 3.715 (null 3.797), because a short covered piece with a free key costs only ~0.2 bits less than D. A true program that writes less than (D − 3.715) / (D − 3.289) ≈ 0.32 pieces in the turn thus does not win even with the true key (3.289 = letters per written piece with the true key); A on the manuscript writes in the turn 0.112 (page) and 0.181 (prevword) pieces. Annealing does not find a sparse signal: the true key 3.924 bits per piece, the annealed one 3.898 (a better score than the truth), 10/16 letters, 20,000 and 200,000 moves the same. The plant moreover had a wrong shape: one Latin word per word of the manuscript gives 18.68 glyphs per word against 4.61 in the manuscript (4.52 for prevword); in the manuscript's form (word lengths in pieces, one Latin stream across word boundaries) 7.64 at F 0 and 5.91 at F 0.7. · I140: The s2 score of the brute force does not see a partial cipher: a planted program that writes only some of the pieces loses to a table that gets a covered piece almost for…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: The s2 score of the brute force does not see a partial cipher (I140); docs/fakta/fakta.toml I140"
facts = ["I140"]
files = ["hruba_s2_family_best_run.txt"]
data_in_git = true
filled = "auto"
```

The s2 score of the brute force does not see a partial cipher (I140)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [hruba_s2_family_best_run.txt](hruba_s2_family_best_run.txt).
