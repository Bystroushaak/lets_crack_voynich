# 2026-10-12 wheel_pair_solver

```toml
name = "wheel_pair_solver"
date = 2026-10-12
datum_zdroj = "git: commit dc9a41ce, which added the oldest file"
family = ""
what = "Does some setting of the wheel turn a sign into the word beside it?"
question = "Which setting of the wheel, if any, turns a sign into the word written beside it? A constraint search over theories of \"set the wheel by sign A, read, compare with the word\" on every pair (sign, word) the manuscript gives (RemoteFox, 12 Oct 2026: \"run a constraint solver on the wheel settings that would eliminate theories\")."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/wheel_pair_solver.py"
scripts = ["scripts/archive/wheel_pair_solver.py"]
commit = "dc9a41ce"
verdict = "no"
result = "no. Of 825 consistent theories the best on the leaves and the wheel has z +3.2 to +3.8 (hits 3 of 19, 1 of 5, 4 of 25, 4 of 15), that is chance. The book gives up to z +12, but against a wheel with shuffled items only +1.3 to +3.0: the hits are made by the table of the extra letter (E14)."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Does some setting of the wheel turn a sign into the word beside it?"
facts = []
files = ["wheel_pair_solver_run.txt"]
data_in_git = true
filled = "auto"
```

Does some setting of the wheel turn a sign into the word beside it?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_pair_solver_run.txt](wheel_pair_solver_run.txt).
