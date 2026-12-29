# 2026-10-12 line_position_profile

```toml
name = "line_position_profile"
date = 2026-10-12
datum_zdroj = "git: commit 50508d39, which added the oldest file"
family = ""
what = "Do the count of `e` and the loop of the gallows go with the place in the line too?"
question = "If the wheel is clicked once per word (the class of the word goes with its place in the line, I95), does the place in the line also carry what the third ring shows as a sequence: the number of `e` (3 3 2 2 1 0) and the loop of the gallows (`k`, `f` one loop; `t`, `p` two)? (RemoteFox, 12 Oct 2026.)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/line_position_profile.py"
scripts = ["scripts/archive/analysis/line_position_profile.py"]
commit = "50508d39"
verdict = "the count of `e` no, the loop yes"
result = "the count of `e` no, the loop yes. The count of `e` hardly falls along the line (1.42 → 1.37, z +2.2). The share of two loops grows from 30 % at the second word to 44 to 45 % at the end (z −9.9), in all hands; the check of `k` against `t` alone holds (`t` 27 % → 38 %, z −8.9). The choice of `k`/`t` thus goes with the place of the word in the line, independently of the class of the word."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Do the count of `e` and the loop of the gallows go with the place in the line too?"
facts = []
files = ["line_position_profile_run.txt"]
data_in_git = true
filled = "auto"
```

Do the count of `e` and the loop of the gallows go with the place in the line too?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [line_position_profile_run.txt](line_position_profile_run.txt).
