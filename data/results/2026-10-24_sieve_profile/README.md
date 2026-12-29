# 2026-10-24 sieve_profile

```toml
[family]
id = "sieve_profile"
date = 2026-10-24
title = "series of the script scripts/archive/sieve_profile.py"
description = "Where the time of the sieve (sieve_pool.py, l2x / l2xd) goes, on real cores."
zdroj = "series of runs of the same script (scripts/archive/sieve_profile.py)"
listy = ["2026-10-24_sieve_profile_native", "2026-10-24_sieve_profile_python"]
files = ["sieve_profile_run.txt"]
verdict = "holds"
result = "holds. (1) Cores blind to the driver of the turn (`sieve_axes.rule_blind`: 6,108 of 21,504 classes program × cell × automaton, 28.4 % of cores, 76 % of core-seconds of the cut `l2x`) write the same text under every rule, so the class is counted once (space `l2xd`). (2) Floors 2+3 measure the text only up to the first failed condition and skipped draws are \"burnt\", so the verdict, the failures and the marks are as in a full measurement; on 8 cores 2,258 → 958 s (−58 %). (3) Twins of programs (output by an arc onto the same ring = ray, onto a neighboring one = projection; 42 of 192 programs of length 2) are not run, they take the record of the twin; renaming of signs does not hold as a symmetry. (4) Native core in C (walk, readback, burning of draws, M1 M2 M3a M3y M9e M9a M14 M28; generator = MT19937 of Python, `-ffp-contract=off`, `log2` from libm) for x86_64 and aarch64, identical to Python bit by bit; floors 2+3 221 → 28 ms per text (×7.9), replayed jobs ×5.7 to ×7.1. Profile in Python: walk 39 %, M1 27 %, burning 14 %, M14 5 %."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Sieve sped up, verdicts bit by bit (I177)"
facts = []
filled = "auto"
```

Family wrapper: runs of one family of tasks or a series of the same script, each in its own folder.

| date | run | verdict | FAKTA |
|---|---|---|---|
| 2026-10-24 | [sieve_profile_native](2026-10-24_sieve_profile_native/README.md) | holds | — |
| 2026-10-24 | [sieve_profile_python](2026-10-24_sieve_profile_python/README.md) | — | — |

Files: [sieve_profile_run.txt](sieve_profile_run.txt).
