# 2026-10-07 wheel_device_solver_scale

```toml
name = "wheel_device_solver_scale"
date = 2026-10-07
datum_zdroj = "git: commit 97e5e41e, which added the oldest file"
family = ""
what = "Would more text be enough for the first cracker?"
question = "How much text does the breaker need to find the wheel? (follows wheel_device_solver.py, FAKTA I41)"
measure = "As in wheel_device_solver.py: the share of the placed text read as the plain unit, the order of the units read (information of neighbouring units over random pairing, millibits) next to that of the plain units and of the rests before breaking, and the entropy the breaker reaches next to the one the true wheel gives."
null = "not written"
control = "not written"
script = "scripts/archive/wheel_device_solver_scale.py"
scripts = ["scripts/archive/wheel_device_solver_scale.py"]
commit = "97e5e41e"
verdict = "not enough"
result = "not enough. With wheels turned fully more text (12 to 96 thousand words) does not help the first cracker (4 to 6 %, cracker 8.56 against the true wheel 8.27 bit at 96 thousand, so the search already fails); with wheels turned little it helps slowly (11 → 21 %, linkage of read units 517 against 474 thousandths of a bit). The evidence per word does not grow with the length of the text (median 7 to 8 turns per remainder). With this cracker it cannot be said how much text would be enough. · I49: More text does not help the first cracker with wheels turned fully; with wheels turned little it helps slowly (11 → 21 % with eightfold text); one deal per length (Italian by syllables, device with step 2, 12 / 24 / 48 / 96 thousand written words: wheels full read correctly 6 / 5 / 5 / 4 %, entropy of the cracker against the true wheel 7.82 / 7.82, 7.95 / 7.95, 8.25 / 8.12, 8.56 / 8.27; wheels few 11 / 11 / 20 / 21 %, 7.62 / 7.70 to 8.15 / 8.18)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Would more text be enough for the first cracker?; docs/fakta/fakta.toml I49"
facts = ["I49"]
files = ["wheel_device_solver_scale_run.txt"]
data_in_git = true
filled = "auto"
```

Would more text be enough for the first cracker?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_device_solver_scale_run.txt](wheel_device_solver_scale_run.txt).
