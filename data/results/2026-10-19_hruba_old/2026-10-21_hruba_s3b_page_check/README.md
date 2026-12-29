# 2026-10-21 hruba_s3b_page_check

```toml
name = "hruba_s3b_page_check"
date = 2026-10-21
datum_zdroj = "git: commit 7083695f, which added the oldest file"
family = "hruba_old"
what = "A wheel turned once per page does not read the manuscript, s3b score (I143)"
question = "does any program of the family read the manuscript above the threshold of the second stage (rank >= +0.15 at 18 pages), and does the family's tail look like the null's (no heavy tail, which would point at the null again)?"
measure = "per annealed program rank = min(gain, gain_diff): the gain per written piece over the regrouped null, and that gain less the same program's gain on the text with its words shuffled across the lines. Per language and over all: median, MAD, p90, p99, max, how many at +0.15, how many exactly 0 (a single piece type per cell, a plain substitution); the same once more for the programs whose output depends on the turn (turn_matters; a fixed table reads the same at every turn, so it says nothing about the turns); the top 25 with z = (rank - median) / (1.4826 MAD)."
null = "the s3b null of every program (its written pieces regrouped into cells of the same counts) and the shuffled-words text (nsh)."
control = "the family's hruba_plant_* checkpoints: the planted program's place among the annealed programs by rank (k3 prev whole + next next proj_above for msh, k2 opposite prev proj_above + prev prev proj_below for msh_ins80), the best other program, the key letters back."
script = "scripts/archive/hruba_s3b_family_check.py"
scripts = ["scripts/archive/hruba_s3b_family_check.py"]
commit = "7083695f"
verdict = "no / with reservations"
result = "no for a turn once per page without homophones and with coverage ≥ 0.4 (the checks passed, nothing at the threshold); for a homophonic cipher only weak (its plant at F 0.8 gives +0.145 < +0.15). · I143: Undecided (26 Oct, I199: the brute force by programs does not anneal a planted program in the manuscript regime from F 0.4, the check passed here only by drawing foreign pieces outside the table; the \"no\" is no information about the wheel): A wheel turned once per page (score s3b, without homophones, programs with coverage ≥ 0.4) does not read the manuscript: no program to which the turn matters reaches the threshold +0.15 (9 languages, 899 shards, 27,016 programs with a turn: median −0.017, MAD 0.023, p99 +0.055, max +0.145; with tables (the turn does not matter) 30,953, max +0.175 and +0.172; checks F 0 9 of 9 rank 1, insert F 0.8 rank 1; plant with homophones: search cap1 rank 1 of 43 (+0.145), cap2 rank 1 of 43 (+0.121))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: A wheel turned once per page does not read the manuscript, s3b score (I143); docs/fakta/fakta.toml I143"
facts = ["I143"]
files = ["hruba_s3b_page_check_run.txt"]
data_in_git = true
filled = "auto"
```

A wheel turned once per page does not read the manuscript, s3b score (I143)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [hruba_s3b_page_check_run.txt](hruba_s3b_page_check_run.txt).
