# 2026-10-16 kostra_p1

```toml
name = "kostra_p1"
date = 2026-10-16
datum_zdroj = "git: commit e807ec09, which added the oldest file"
family = ""
what = "Checks of the skeleton tiers in the alphabet of units (I139)"
question = "Floor 1 of the stateful breaker with the skeleton of the wheel (kostra.py): the fingerprints of the mechanism, without a key search. Which configurations of the skeleton write a text whose fingerprints lie as close to the manuscript as the manuscript lies to itself?"
measure = "fingerprints.measure, eight of the ten: seam bits, tall after -y -n vs -l, seam across line end, A drift (e -> a along the line), t drift (k -> t), t by run of a class (I101), colour by paragraph A and e; without `q after -y` (the wheel writes no q) and `t drift inside a class` (the planted cipher cannot have it, fingerprints_report_run.txt). Distance = root mean square of the z over the eight, in units of the reference's spread (|z| = NAN_Z where a text cannot have a fingerprint). Reference the pages of the form (B: hands 2 and 3, A: hand 1; kostra.manuscript, q, pf and rs applied) in GROUPS groups by stride; mean and spread over the groups. Threshold: the manuscript against itself, the la…"
null = "the same configuration on the shuffled wheel (lamac_sito.shuffled_wheel, same key and settings) and the same branch at k = 0; printed beside, they rule nothing out."
control = "per branch (turn x empty x seam, pf and rs asis): the plant = the branch at a random k0 with one key, enciphered into the GROUPS layouts with fresh plain windows, is the reference; its threshold is the plant against itself. Sound: SOUND_WINDOWS fresh trials of the same configuration, each scored as a candidate (the closest of KEYS new random keys with new page settings), must all lie within the plant's threshold, or the branch and seam rule nothing out. Power (printed): the share of 8 other steps and k = 0 beyond it."
script = "scripts/archive/kostra_fingerprints.py"
scripts = ["scripts/archive/kostra_fingerprints.py"]
commit = "e807ec09"
verdict = "holds"
result = "holds. Tier 1 (fingerprints) passed in all 13 branches for a turn per word and per letter (power 11 to 12 %, the same as in the old reading). Tier 2 (unrolling onto places of the wheel, measure v2 without a penalty) passed in 13 of 13: the planted text 3.23 to 3.93 bits per letter against nulls of 4.02 to 4.54, power 100 % (one branch 75 %). Tier 3 (Latin alphabet on the row, Viterbi) passed in 10 of 13: the planted text reads 44 to 57 % of letters correctly and the bits lie below all nulls; three branches did not pass (7 %, 33 %, and 44 % above one null). In the old reading tier 3 passed in 7 to 8 of 13 (I132). Tier 1 cuts off only 11 to 12 % of bad steps (that is its power), so it is left out as a sieve; into the queue go, after the brute force, tier 2 over all configurations (`--all`, 3,072 jobs, suffix `_sb`) and after it tier 3 (1,776 jobs, without the three seam branches whose check did not pass)."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Checks of the skeleton tiers in the alphabet of units (I139)"
facts = []
files = ["kostra_p1_jobs.txt"]
data_in_git = true
filled = "auto"
```

Checks of the skeleton tiers in the alphabet of units (I139)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_p1_jobs.txt](kostra_p1_jobs.txt).
