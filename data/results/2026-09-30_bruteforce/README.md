# 2026-09-30 bruteforce

```toml
name = "bruteforce"
date = 2026-09-30
datum_zdroj = "mtime of the oldest file (in git only since the initial import 3c3488a4)"
family = ""
what = "Brute force over 912 mechanisms"
question = "Brute force over cipher mechanisms: which (language, mechanism) turns a real period text into Voynich B?"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/bruteforce.py"
scripts = ["scripts/archive/bruteforce.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds. \"One letter per word + 4 spellings by boundary + 50 % nulls\" passed 18 of 19 on the old sieve; it fails on clusters and on the weather of the endings (sieve)."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Hrubá síla přes 912 mechanismů"
facts = []
files = ["bruteforce.tsv"]
data_in_git = true
filled = "auto"
```

Brute force over 912 mechanisms

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [bruteforce.tsv](bruteforce.tsv).
