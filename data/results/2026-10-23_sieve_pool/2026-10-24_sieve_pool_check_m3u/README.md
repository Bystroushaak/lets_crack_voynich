# 2026-10-24 sieve_pool_check_m3u

```toml
name = "sieve_pool_check_m3u"
date = 2026-10-24
datum_zdroj = "git: commit 7651e564, which added the oldest file"
family = "sieve_pool"
what = "Check of the sieve, measure 3 (I187)"
question = "which values of which axes can the mechanism have, per hand: which cores (program x rule x cell x quarter automaton) survive floor 1, the readback and floors 2+3 for hand 1, 2, 3, and with which scribe."
measure = "(24 Oct 2026, sieve_axes.MEASURE 2: readback on letters, neutral nulls) every record carries \"mv\"; records and checkpoints of another measure never merge or resume; the l2xd jobs of measure 2 are sieve_pool_l2xd2_. The plants are readable under it: a key of 19 letters needs >= 19 cells, so no input of ring 2 and no sign input can be a plant (they fold letters, the readback cuts them). Measure 3 (24 Oct 2026, RemoteFox \"do it, I guess\"): the readback by a reader with the language (sieve_lmreader, lmcer <= TAU, every key read; the record keeps lm, lmk and rb), the key an axis (--key drawn / designed, Core.key; designed only where the input has as many cells as letters), the text and floors 2+3…"
null = "not written"
control = "(check) planted machines over every value of every new axis (cell, graph, trigger, control, in and out ring, out mode arc, every driver incl. those of 23 Oct, every marker setting, null, state, q, unit C), each a readable machine; a plant of a new driver (sieve_axes.NEW_DRIVERS) also has its text read with the turns of its twin without the axis (sieve_axes.twin_of): that must fail, or the sieve does not see the axis: floor 1 against its own M19/M22; readback in >= 95 % of SEEDS seeds; floors 2+3 against the plant's OWN text (its hand's shape, its scribe, F drawn in [0.14, 0.5], a language drawn) +- tol: per condition P(pass) over DRAWS draws (a fresh key in each of the 9 languages x 5 F, as…"
script = "scripts/archive/sieve_pool.py"
scripts = ["scripts/archive/sieve_pool.py"]
commit = "7651e564"
verdict = "check passed / holds"
result = "check passed. Readback by a reader with the language (lmcer ≤ 0.10, the value in the record, the threshold goes down without a recount), key random or designed and the alphabet fold / merge / drop as axes. 88 variants of 29 plants: readback in 100 % of the draws, the same texts with a wrong key fail in 100 %, the scrambled and the blind machine fail; 15 conditions hold (without M2, which together with the others did not reach 95 %); fold with a random key gives the text of measure 2 bit by bit. The axis of output related to the unit by which it was entered (RemoteFox: \"write from `aiin` on\"; space `l2u`): 40 variants of 16 plants, readback 100 %, a reader without the axis (whole item) fails in 100 %, floors 2+3 ≥ 95 %. · I187: Check of the sieve, measure 3 (readback by a reader with the language, lmcer ≤ 0.10; key random / designed, alphabet fold / merge / drop) and axes of output from the input unit (`l2u`): both passed (88 variants of 29 plants: readback 100 %, with a wrong key fails 100 %, 15 conditions (M1 M4 M6 M7 M8 M9e M9a M11 M13 M15 M16 M21 M27h M27x M28; M2 dropped out, together below 95 %); fold with a random key = text of measure 2 bit by bit; axis `l2u`: 40 variants of 16 plants, readback 100 %, a reader without the axis (whole item) fails 100 %, floors 2+3 ≥ 95 %)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Check of the sieve, measure 3 (I187); docs/fakta/fakta.toml I187"
facts = ["I187"]
files = ["sieve_pool_check_m3u_run.txt"]
data_in_git = true
filled = "auto"
```

Check of the sieve, measure 3 (I187)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_pool_check_m3u_run.txt](sieve_pool_check_m3u_run.txt).
