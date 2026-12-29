# 2026-10-01 sieve_scan

```toml
name = "sieve_scan"
date = 2026-10-01
datum_zdroj = "mtime of the oldest file (in git only since the initial import 3c3488a4)"
family = ""
what = "Does any real text behave like Voynich? (sieve on every text)"
question = "Does any real text behave like Voynich? The whole fact sieve (facts.py) on every period text of at least 12k words."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/sieve_scan.py"
scripts = ["scripts/archive/sieve_scan.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds (it does not). The best text passes 9 of 18 (Breton sermons), median 4; Voynich B 18 of 18."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Chová se některý skutečný text jako Voynich? (síto na každém textu)"
facts = []
files = ["sieve_scan.tsv"]
data_in_git = true
filled = "auto"
```

Does any real text behave like Voynich? (sieve on every text)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_scan.tsv](sieve_scan.tsv).
