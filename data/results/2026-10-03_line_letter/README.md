# 2026-10-03 line_letter

```toml
name = "line_letter"
date = 2026-10-03
datum_zdroj = "git: commit 3c3488a4, which added the oldest file"
family = ""
what = "Does the letter at the start of a line set the first word?"
question = "Does the extra letter at the start of a line set the first word, or is it only chosen by it? (RemoteFox, 3 Oct 2026)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/line_letter.py"
scripts = ["scripts/archive/analysis/line_letter.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds (it does not). Only hand 3 has a small shift of endings; the same base gets a different letter in 40 to 60 % of lines."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Nastavuje písmeno na začátku řádku první slovo?"
facts = []
files = ["line_letter_run.txt"]
data_in_git = true
filled = "auto"
```

Does the letter at the start of a line set the first word?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [line_letter_run.txt](line_letter_run.txt).
