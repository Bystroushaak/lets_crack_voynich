# 2026-10-03 owed_tests

```toml
name = "owed_tests"
date = 2026-10-03
datum_zdroj = "git: commit 3c3488a4, which added the oldest file"
family = ""
what = "Owed tests from the text"
question = "Tests that were proposed in the project and never computed. (RemoteFox, 2 Oct 2026)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/owed_tests.py"
scripts = ["scripts/archive/analysis/owed_tests.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds as a set of negative answers. The edge of f49v does not behave as a \"preceding word\" (p 0.80 to 0.91). The seam across the line end is broken completely (0 ± 0.01 bit against 0.09 to 0.26 inside the line). The direction of alternation of the first sign is real (131 against 74 ± 10), the cycle is not."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Owed tests from the text"
facts = []
files = ["owed_tests_run.txt"]
data_in_git = true
filled = "auto"
```

Owed tests from the text

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [owed_tests_run.txt](owed_tests_run.txt).
