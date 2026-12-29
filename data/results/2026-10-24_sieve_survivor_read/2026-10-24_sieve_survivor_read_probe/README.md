# 2026-10-24 sieve_survivor_read_probe

```toml
name = "sieve_survivor_read_probe"
date = 2026-10-24
datum_zdroj = "git: commit 35192a88, which added the oldest file"
family = "sieve_survivor_read"
what = "Verifying the sieve survivors by cracking, version 1 (I183)"
question = "The survivors of the sieve l2xd2 cut under measure 2, alphabet fold (hand 1 263, hand 2 891 with M11 only a mark, hand 3 9 cores): does any of them READ its hand? Every survivor is broken as hand2_survivor_read.py breaks one (FAKTA I179; its trigram, anneal and plant, imported unchanged), with a planted check of its own machine."
measure = "not written"
null = "of the hand: random machines reading the hand (null jobs: NULL_N cores of the same program, another reading, for every program x hand of the survivors, and NULL_N of any program), pooled per hand x program with the far ones."
control = "Latin and Old Czech (their last 30 % of words, never trained on) enciphered by the SAME machine with the scribe the core passed its hand with (unit, nulls, F, q, marker of the sieve record; local errors 4 %), in the page shape of the hand, read and annealed the same way (with the plant's own language). The plant reads when the key is recovered for at least KEY_SHARE of what the key's folding allows (ceiling: the most frequent letter a cell) AND its gain is rank 1 among FAR random machines (any core of l2xd, another program) reading the same plant. NEAR machines (the same program, another rule or automaton, another reading) are reported, not a criterion: the bench (hand 2, core 77) read the…"
script = "scripts/archive/sieve_survivor_read.py"
scripts = ["scripts/archive/sieve_survivor_read.py"]
commit = "35192a88"
verdict = "weak"
result = "weak; no survivor reads its hand, most unverifiable. Every survivor of the cut of measure 2 (`l2xd2`, fold; hand 1 263, hand 2 891 with M11 as a mark, hand 3 9 cores; 597 reading groups) broken on its hand as in I179, with planted Latin and Old Czech of the same machine among near and distant random machines. Does not read 93 / 289 / 1 cores, unverifiable 170 / 602 / 8; the highest gain of the hand above the null over 597 groups is +2.7, the maximum of the noise."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Verifying the sieve survivors by cracking, version 1 (I183)"
facts = []
files = ["sieve_survivor_read_probe_run.txt"]
data_in_git = true
filled = "auto"
```

Verifying the sieve survivors by cracking, version 1 (I183)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_survivor_read_probe_run.txt](sieve_survivor_read_probe_run.txt).
