# 2026-10-16 kostra_fingerprints

```toml
name = "kostra_fingerprints"
date = 2026-10-16
datum_zdroj = "git: commit e807ec09, which added the oldest file"
family = ""
what = "Floor 1 of the stateful breaker with the skeleton of the wheel (kostra.py): the fingerprints of the mechanism, without a key search."
question = "Floor 1 of the stateful breaker with the skeleton of the wheel (kostra.py): the fingerprints of the mechanism, without a key search. Which configurations of the skeleton write a text whose fingerprints lie as close to the manuscript as the manuscript lies to itself?"
measure = "fingerprints.measure, eight of the ten: seam bits, tall after -y -n vs -l, seam across line end, A drift (e -> a along the line), t drift (k -> t), t by run of a class (I101), colour by paragraph A and e; without `q after -y` (the wheel writes no q) and `t drift inside a class` (the planted cipher cannot have it, fingerprints_report_run.txt). Distance = root mean square of the z over the eight, in units of the reference's spread (|z| = NAN_Z where a text cannot have a fingerprint). Reference the pages of the form (B: hands 2 and 3, A: hand 1; kostra.manuscript, q, pf and rs applied) in GROUPS groups by stride; mean and spread over the groups. Threshold: the manuscript against itself, the la…"
null = "the same configuration on the shuffled wheel (lamac_sito.shuffled_wheel, same key and settings) and the same branch at k = 0; printed beside, they rule nothing out."
control = "per branch (turn x empty x seam, pf and rs asis): the plant = the branch at a random k0 with one key, enciphered into the GROUPS layouts with fresh plain windows, is the reference; its threshold is the plant against itself. Sound: SOUND_WINDOWS fresh trials of the same configuration, each scored as a candidate (the closest of KEYS new random keys with new page settings), must all lie within the plant's threshold, or the branch and seam rule nothing out. Power (printed): the share of 8 other steps and k = 0 beyond it."
script = "scripts/archive/kostra_fingerprints.py"
scripts = ["scripts/archive/kostra_fingerprints.py"]
commit = "e807ec09"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["kostra_fingerprints_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Floor 1 of the stateful breaker with the skeleton of the wheel (kostra.py): the fingerprints of the mechanism, without a key search.

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [kostra_fingerprints_run.txt](kostra_fingerprints_run.txt).
