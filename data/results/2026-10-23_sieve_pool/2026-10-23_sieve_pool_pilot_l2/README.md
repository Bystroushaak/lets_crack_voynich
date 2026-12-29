# 2026-10-23 sieve_pool_pilot_l2

```toml
name = "sieve_pool_pilot_l2"
date = 2026-10-23
datum_zdroj = "git: commit e0f916cd, which added the oldest file"
family = "sieve_pool"
what = "Sieve of machines in the pool: check and pilot `l2` (I168)"
question = "which values of which axes can the mechanism have, per hand: which cores (program x rule x cell x quarter automaton) survive floor 1, the readback and floors 2+3 for hand 1, 2, 3, and with which scribe."
measure = "(24 Oct 2026, sieve_axes.MEASURE 2: readback on letters, neutral nulls) every record carries \"mv\"; records and checkpoints of another measure never merge or resume; the l2xd jobs of measure 2 are sieve_pool_l2xd2_. The plants are readable under it: a key of 19 letters needs >= 19 cells, so no input of ring 2 and no sign input can be a plant (they fold letters, the readback cuts them). Measure 3 (24 Oct 2026, RemoteFox \"do it, I guess\"): the readback by a reader with the language (sieve_lmreader, lmcer <= TAU, every key read; the record keeps lm, lmk and rb), the key an axis (--key drawn / designed, Core.key; designed only where the input has as many cells as letters), the text and floors 2+3…"
null = "not written"
control = "(check) planted machines over every value of every new axis (cell, graph, trigger, control, in and out ring, out mode arc, every driver incl. those of 23 Oct, every marker setting, null, state, q, unit C), each a readable machine; a plant of a new driver (sieve_axes.NEW_DRIVERS) also has its text read with the turns of its twin without the axis (sieve_axes.twin_of): that must fail, or the sieve does not see the axis: floor 1 against its own M19/M22; readback in >= 95 % of SEEDS seeds; floors 2+3 against the plant's OWN text (its hand's shape, its scribe, F drawn in [0.14, 0.5], a language drawn) +- tol: per condition P(pass) over DRAWS draws (a fresh key in each of the 9 languages x 5 F, as…"
script = "scripts/archive/sieve_pool.py"
scripts = ["scripts/archive/sieve_pool.py"]
commit = "e0f916cd"
verdict = "check passed, the cost is known / holds"
result = "check passed, the cost is known. Sieve of machines with all axes (program, rule of turn, rule of cell, automaton of quadrants, axes of the scribe) by hands 1, 2, 3. Check (9 languages in the draw, 23 planted machines over all values of the new axes): all pass floor 1, floors 2+3 hold 13 conditions (M2 M3y M4 M6 M7 M8 M9e M9a M11 M13 M15 M27h M27x) with a common pass rate ≥ 95 %; M1 alone 95 %, dropped out of the common set; readback 22 of 23 (only a mark, not a floor). Pilot `l2` (240 cores): floor 1 removes 14.6 %, readback would cut 91.2 % of the rest, floors 2+3 remove by hands 95.1 / 99.5 / 97.1 % (hand 2 mainly M11). Cost of `l2`: without a cut 139.7 core-s per core, ~50 days of the pool, for some hand 5.83 % of cores remain; with readback as the cut 11.0 core-s, ~4 days, 1.67 %. In the queue (RemoteFox 23 Oct): first the cut (`sieve_pool_l2_cut`, 17,323 jobs), after it the complement (`sieve_pool_l2_compl`, 143,912 jobs, only the cores that the cut removed; cut + complement = sieve without a cut). · I168: Sieve of machines in the pool (`sieve_pool`, all axes, by hands): the check passed, pilot `l2` gives the cost; readback as a cut reduces the computation ~13× (check (9 languages, 23 plants): floor 1 all, floors 2+3 hold 13 conditions (M2 M3y M4 M6 M7 M8 M9e M9a M11 M13 M15 M27h M27x), M1 dropped out of the common set, readback 22 of 23; pilot 240 cores: floor 1 −14.6 %, readback would cut 91.2 % of the rest, floors 2+3 by hands 95.1 / 99.5 / 97.1 %; `l2` without a cut 139.7 core-s per core, ~50 days of the pool, 5.83 % remain; with a cut 11.0 core-s, ~4 days, 1.67 %)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Sieve of machines in the pool: check and pilot `l2` (I168); docs/fakta/fakta.toml I168"
facts = ["I168"]
files = ["sieve_pool_pilot_l2_run.txt"]
data_in_git = true
filled = "auto"
```

Sieve of machines in the pool: check and pilot `l2` (I168)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_pool_pilot_l2_run.txt](sieve_pool_pilot_l2_run.txt).
