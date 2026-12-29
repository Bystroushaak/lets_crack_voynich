# 2026-10-12 wheel_brute_ruka1

```toml
name = "wheel_brute_ruka1"
date = 2026-10-12
datum_zdroj = "git: commit f7e10bf5, which added the oldest file"
family = ""
what = "Does the leaf f66r read as the row being an alphabet in order with some turning?"
question = "The brute force over the wheel as a machine (RemoteFox, 12 Oct 2026: \"take one sentence and fuck through it with all iterations of the wheel with detectors in Latin ... a function that rotates the wheel by the last letter of the previous word, a function that tries all combinations statically, ... and stuff detectors of all languages in at the end\")."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/wheel_brute.py"
scripts = ["scripts/archive/wheel_brute.py"]
commit = "f7e10bf5"
verdict = "no"
result = "no. Of 7040 hypotheses the best on f66r is 3.80 bits (+6.4 sd above the median of the field 5.41), \"static, only the ending, the Italian alphabet from 18 backwards\"; all 15 best are static and from endings, no turning. Hand 1 3.76 bits. A language would have 3.0 to 3.3 bits; it is a renaming of the endings `y`/`dy`."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Does the leaf f66r read as the row being an alphabet in order with some turning?"
facts = []
files = ["wheel_brute_ruka1_run.txt"]
data_in_git = true
filled = "auto"
```

Does the leaf f66r read as the row being an alphabet in order with some turning?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_brute_ruka1_run.txt](wheel_brute_ruka1_run.txt).
