# 2026-10-21 hruba_s3b_controls

```toml
name = "hruba_s3b_controls"
date = 2026-10-21
datum_zdroj = "git: commit 7083695f, which added the oldest file"
family = "hruba_old"
what = "The s3b score against a shuffled text finds a partial cipher (I141)"
question = "not written"
measure = "not written"
null = "not written"
control = "not written"
script = "not written"
scripts = []
commit = "7083695f"
verdict = "holds"
result = "holds for the check (s3b finds a partial cipher of the manuscript's shape in first place, by +0.16 to +0.53 above every other program; s2 does not, I140); the manuscript without a verdict, the turn per page see I143, prevword is running. The threshold for the second stage: rank ≥ +0.15 at 18 pages (other programs ≤ +0.09, sparse plant ≥ +0.23); a candidate above it then the π-null, reading (`cap1` and `cap2`) and repetition on the second half of the manuscript. · I141: The s3b score against a shuffled text finds a partial cipher of the manuscript's shape; the manuscript without a verdict (18 pages: page F 0 rank 1 of 50 (+0.587, 16/16), page insert F 0.8 rank 1 of 44 (+0.236, 12/16), prevword insert F 0.8 + 4% errors rank 1 of 45 (+0.234, 12/16), prevword program k3 F 0.8 rank 1 of 70 (+0.478, 17/19), indicator insert F 0.8 + 4% errors rank 1 of 45 (+0.211, 11/16), k3 rank 1 of 61 (+0.447, 16/19); the best other program +0.038 to +0.090, median −0.003 to −0.009; π-null of the highest outlier of the manuscript −0.017 against −0.041 to +0.034)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: The s3b score against a shuffled text finds a partial cipher (I141); docs/fakta/fakta.toml I141"
facts = ["I141"]
files = ["hruba_s3b_controls_run.txt"]
data_in_git = true
filled = "auto"
```

The s3b score against a shuffled text finds a partial cipher (I141)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [hruba_s3b_controls_run.txt](hruba_s3b_controls_run.txt).
