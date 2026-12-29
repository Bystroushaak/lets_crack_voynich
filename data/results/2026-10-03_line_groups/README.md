# 2026-10-03 line_groups

```toml
name = "line_groups"
date = 2026-10-03
datum_zdroj = "git: commit 3c3488a4, which added the oldest file"
family = ""
what = "Do lines with the same first letter carry different words?"
question = "Do lines that begin with the same letter carry different words? (RemoteFox, 3 Oct 2026)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/line_groups.py"
scripts = ["scripts/archive/analysis/line_groups.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds (they do not). Only lines beginning with a gallows differ; lines on `y`, `d`, `s`, `o` do not differ (chance 25 to 70 %)."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Nesou řádky se stejným prvním písmenem jiná slova?"
facts = []
files = ["line_groups_run.txt"]
data_in_git = true
filled = "auto"
```

Do lines with the same first letter carry different words?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [line_groups_run.txt](line_groups_run.txt).
