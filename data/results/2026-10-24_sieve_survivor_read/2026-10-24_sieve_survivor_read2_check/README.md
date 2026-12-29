# 2026-10-24 sieve_survivor_read2_check

```toml
name = "sieve_survivor_read2_check"
date = 2026-10-24
datum_zdroj = "git: commit 4e09608f, which added the oldest file"
family = "sieve_survivor_read"
what = "Verifying the sieve survivors by cracking, version 2 (I184)"
question = "The survivors of the sieve l2xd2 cut under measure 2, alphabet fold (hand 1 263, hand 2 891 with M11 only a mark, hand 3 9 cores): does any of them READ its hand? Every survivor is broken as hand2_survivor_read.py breaks one (FAKTA I179; its trigram, anneal and plant, imported unchanged), with a planted check of its own machine."
measure = "not written"
null = "of the hand: random machines reading the hand (null jobs: NULL_N cores of the same program, another reading, for every program x hand of the survivors, and NULL_N of any program), pooled per hand x program with the far ones."
control = "Latin and Old Czech (their last 30 % of words, never trained on) enciphered by the SAME machine with the scribe the core passed its hand with (unit, nulls, F, q, marker of the sieve record; local errors 4 %), in the page shape of the hand, read and annealed the same way (with the plant's own language). The plant reads when the key is recovered for at least KEY_SHARE of what the key's folding allows (ceiling: the most frequent letter a cell) AND its gain is rank 1 among FAR random machines (any core of l2xd, another program) reading the same plant. NEAR machines (the same program, another rule or automaton, another reading) are reported, not a criterion: the bench (hand 2, core 77) read the…"
script = "scripts/archive/sieve_survivor_read.py"
scripts = ["scripts/archive/sieve_survivor_read.py"]
commit = "4e09608f"
verdict = "no / with reservations"
result = "no; no core reads its hand. Machines are compared by the description length of the text per unit (bits of reading + skipped units) against the text's own unit trigram (surface) and 12 distant machines, the gain of the hand against the gains of plants. 320 of 320 jobs, 597 groups, 1,163 cores: does not read 154 / 512 / 5, unverifiable 109 / 379 / 4; against version 1 it decides 248 cores more, all as \"does not read\" (table v1 → v2 at the end of the output). None of the 597 groups has dl below the surface (dl − surface at least +0.283, median +0.732); below the best machine of the pool it is 86. · I184: Nerozhodnuto (26 Oct, I199, I205: the sieve had a share of foreign pieces only up to 0.5, the manuscript has 82 to 89 % of them (I140); \"does not read\" holds only for this regime, not about the wheel): Verifying the sieve survivors of measure 2 by cracking, version 2 (description length of the text per unit): no core reads its hand (320 of 320 jobs, 597 groups, 1,163 cores: does not read 154 / 512 / 5, unverifiable 109 / 379 / 4 (version 2 decides 248 cores more, all \"does not read\"); 0 of 597 groups has dl below the surface (the text's own unit trigram; dl − surface at least +0.283, median +0.732), below the best machine of the pool 86)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Verifying the sieve survivors by cracking, version 2 (I184); docs/fakta/fakta.toml I184"
facts = ["I184"]
files = ["sieve_survivor_read2_check_run.txt"]
data_in_git = true
filled = "auto"
```

Verifying the sieve survivors by cracking, version 2 (I184)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_survivor_read2_check_run.txt](sieve_survivor_read2_check_run.txt).
