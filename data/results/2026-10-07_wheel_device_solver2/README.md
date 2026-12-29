# 2026-10-07 wheel_device_solver2

```toml
name = "wheel_device_solver2"
date = 2026-10-07
datum_zdroj = "git: commit 0684fd55, which added the oldest file"
family = ""
what = "The second cracker: can the device be cracked from linkage?"
question = "Can the wheel device be broken from its own output by the order of the units? (second breaker, 7 Oct 2026)"
measure = "The likelihood of the pairs of neighbouring units in a line: every unit has its own distribution of the unit that follows, with a Dirichlet prior (BETA for every unit), and the measure is the logarithm of the marginal likelihood of the text, in nats. A rest not placed has each of its atoms as a unit of its own. Putting two atoms on one unit pays when they are followed and preceded by the same units."
null = "not written"
control = "The same text with the rests dealt anew among the places (solver.dealt_anew): the breaker must find no order on the odd lines. The breaker with a wrong rule of turning (the row read backwards) must do clearly worse."
script = "scripts/archive/wheel_device_solver2.py"
scripts = ["scripts/archive/wheel_device_solver2.py"]
commit = "0684fd55"
verdict = "partly"
result = "partly. A cracker with a measure on the linkage of neighbouring units reads on unseen lines 35 to 90 % of words (Latin few 64.8 %, full 90.4 %; Italian few 35.4 %, full 80.1 %), but only with a known quadrant of the page and around 48 thousand words; at 12 thousand and without the quadrant 0.0 to 5.5 %. The measure is fine (the wheel can be recognized from linkage, not from frequencies), the search is what sticks; the checks passed. The result is fragile. For the manuscript at 24 thousand words: 27 and 48 % for wheels few, 1 to 2 % for wheels full, without the quadrant 2 %; there is no point in running it. · I54: The second cracker (by linkage) cracks the device in part: with a known quadrant of the page and 48 thousand words; without knowing the quadrant it does not (correctly read words on odd lines, quadrant known, 12 / 24 / 48 thousand words: Latin wheels few 16.8 / 26.9 / 64.8 %, full 0.0 / 2.3 / 90.4 %; Italian few 7.9 / 47.5 / 35.4 %, full 0.0 / 1.2 / 80.1 %; linkage at 48 thousand read / remainders / plaintext 1,083 / 339 / 1,292, 1,183 / 285 / 1,292, 808 / 256 / 1,073, 809 / 257 / 1,073 thousandths of a bit. Quadrant unknown: 0.0 to 5.5 % in all twelve cases)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: The second cracker: can the device be cracked from linkage?; docs/fakta/fakta.toml I54"
facts = ["I54"]
files = ["wheel_device_solver2_run.txt"]
data_in_git = true
filled = "auto"
```

The second cracker: can the device be cracked from linkage?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_device_solver2_run.txt](wheel_device_solver2_run.txt).
