# 2026-10-25 sieve_f_regime_check

```toml
name = "sieve_f_regime_check"
date = 2026-10-25
datum_zdroj = "git: commit 743fdb6b, which added the oldest file"
family = ""
what = "Does the sieve's F axis reach the manuscript's regime, and does a planted machine there pass the sieve's conditions?"
question = "(1) What share of a text's units is foreign at F, per null mode x unit C of the scribe? (2) A planted machine whose own 'manuscript' is written at F 0.85 (and at 0.3, the old regime): does it pass the kept conditions of the sieve (measure 3, scripts/archive/sieve_pool_check_m3.json) when the sieve scans the old grid of F and when it scans the new one, and which conditions kill it?"
measure = "(1) foreign units / all units in the wheel's units (before coarse), errors 0, q and marker none, the first SHARE_PAGES pages of hand 2, the core of plant 0; units per word beside it. The letters' units are counted at Device.write called from the walk itself (every other write is a null's); with coarse switched off the seamword nulls compare raw units with the seam's coarse symbols (a few more draws, the share unchanged). (2) as the sieve pool's check (sieve_pool.check_part): the plant's own text at the centre F is the 'manuscript', the band of a condition the hull of its value +- tol read with the bench as e e and as e; DRAWS draws of a fresh key x the 9 languages (its own first, sieve_pool…"
null = "none: (2) checks the sieve (would the true machine survive it), it measures nothing on the manuscript."
control = "(1) inside nulls give a share equal to F (the definition); (2) the centre F 0.3 passes on both grids (0.32 is on both)."
script = "scripts/archive/sieve_f_regime_check.py"
scripts = ["scripts/archive/sieve_f_regime_check.py"]
commit = "743fdb6b"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["sieve_f_regime_check_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Does the sieve's F axis reach the manuscript's regime, and does a planted machine there pass the sieve's conditions?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [sieve_f_regime_check_run.txt](sieve_f_regime_check_run.txt).
