# 2026-10-24 sieve_profile_native

```toml
name = "sieve_profile_native"
date = 2026-10-24
datum_zdroj = "git: commit d848327e, which added the oldest file"
family = "sieve_profile"
what = "Sieve sped up, verdicts bit by bit (I177)"
question = "which parts of a core's run cost what: floor 1, the readback, and in floors 2+3 the walk (the text of the machine with the scribe, sieve_axes.generate), every measure step of sieve_targets.Lazy (its own time without the burns), the burns (draws of steps not measured, sieve_targets.burn), the free groups."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/sieve_profile.py"
scripts = ["scripts/archive/sieve_profile.py"]
commit = "d848327e"
verdict = "holds"
result = "holds. (1) Cores blind to the driver of the turn (`sieve_axes.rule_blind`: 6,108 of 21,504 classes program × cell × automaton, 28.4 % of cores, 76 % of core-seconds of the cut `l2x`) write the same text under every rule, so the class is counted once (space `l2xd`). (2) Floors 2+3 measure the text only up to the first failed condition and skipped draws are \"burnt\", so the verdict, the failures and the marks are as in a full measurement; on 8 cores 2,258 → 958 s (−58 %). (3) Twins of programs (output by an arc onto the same ring = ray, onto a neighboring one = projection; 42 of 192 programs of length 2) are not run, they take the record of the twin; renaming of signs does not hold as a symmetry. (4) Native core in C (walk, readback, burning of draws, M1 M2 M3a M3y M9e M9a M14 M28; generator = MT19937 of Python, `-ffp-contract=off`, `log2` from libm) for x86_64 and aarch64, identical to Python bit by bit; floors 2+3 221 → 28 ms per text (×7.9), replayed jobs ×5.7 to ×7.1. Profile in Python: walk 39 %, M1 27 %, burning 14 %, M14 5 %."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Sieve sped up, verdicts bit by bit (I177)"
facts = []
files = ["sieve_profile_native.json", "sieve_profile_native_run.txt"]
data_in_git = true
filled = "auto"
```

Sieve sped up, verdicts bit by bit (I177)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_profile_native.json](sieve_profile_native.json), [sieve_profile_native_run.txt](sieve_profile_native_run.txt).
