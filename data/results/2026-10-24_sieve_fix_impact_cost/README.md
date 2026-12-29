# 2026-10-24 sieve_fix_impact_cost

```toml
name = "sieve_fix_impact_cost"
date = 2026-10-24
datum_zdroj = "git: commit 59f74055, which added the oldest file"
family = ""
what = "Two flaws of the sieve and measure 2 (I180)"
question = "how many of today's survivors each fix cuts, and how many new survivors the neutral nulls could bring."
measure = "not written"
null = "a sample of the records that reached floors 2+3 (survivors of some hand, and cores cut for every hand): sieve_pool.evaluate again (readback mark, so floors 2+3 run whatever the readback says) with the record's seed and stream (class records: their split streams), the neutral nulls of measure 2; the verdict per hand against the record's. A new survivor = cut for the hand before, passes now."
control = "a record re-run under measure 1 reproduces its verdicts (checked apart, the code of HEAD before the fix)."
script = "scripts/archive/analysis/sieve_fix_impact.py"
scripts = ["scripts/archive/analysis/sieve_fix_impact.py"]
commit = "59f74055"
verdict = "holds"
result = "holds; measure 1 overstated the survivors. (1) Readback compared cells, so a key of 19 letters composed onto fewer cells read back with 0.0; the reader now distinguishes letters (more letters on one cell are ambiguous). (2) The fillers were words of hands 2+3, so at F 0.3 to 0.5 half of the \"cipher\" was the manuscript; the filler is now a piece that the wheel writes for a random letter (the rule of the seam chooses only the first symbol). Impact on the 13,856 records of measure 1 that reached floors 2+3: readback on letters leaves of the survivors hand 1 297 of 1,081, hand 2 732 of 1,638, hand 3 108 of 215. Neutral fillers on a sample of survivors: floors 2+3 are still passed by hand 1 0 of 31, hand 2 8 of 31 (of which 5 read back on letters), hand 3 2 of 3 (0); of the cores previously cut at all hands hand 2 newly passes 11 of 60 (2 read back). Cost of measure 2: cut ~0.4 day of the pool (638 core-hours), complement ~21 days (30,266 core-hours). · I180: Two flaws of the sieve (readback on cells instead of letters, fillers from the words of the manuscript): measure 1 overstated the survivors, measure 2 corrects them (13,856 records of measure 1: readback on letters leaves of the survivors hands 1 / 2 / 3 297 of 1,081, 732 of 1,638, 108 of 215; neutral fillers (sample): floors 2+3 still passed by 0 of 31 / 8 of 31 / 2 of 3; cost of measure 2: cut ~0.4 day, complement ~21 days)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Two flaws of the sieve and measure 2 (I180); docs/fakta/fakta.toml I180"
facts = ["I180"]
files = ["sieve_fix_impact_cost_run.txt"]
data_in_git = true
filled = "auto"
```

Two flaws of the sieve and measure 2 (I180)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_fix_impact_cost_run.txt](sieve_fix_impact_cost_run.txt).
