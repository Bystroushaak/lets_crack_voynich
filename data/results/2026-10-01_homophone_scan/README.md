# 2026-10-01 homophone_scan

```toml
name = "homophone_scan"
date = 2026-10-01
datum_zdroj = "mtime of the oldest file (in git only since the initial import 3c3488a4)"
family = ""
what = "More random spellings of the same word"
question = "Which real text, written with several spellings per word, gives Voynich's pair \"9 bits per word, no word-to-word gain\"?"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/homophone_scan.py"
scripts = ["scripts/archive/analysis/homophone_scan.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds (it does not produce it). Into the window of 8.4–9.6 bits per word and a gain up to 0.025 no text lands at 1, 4, 8, 16 spellings. · F12: More random spellings of the same word do not produce Voynich from any text (503 texts, 1 / 4 / 8 / 16 spellings per word: no text lands in the window \"8.4–9.6 bits per word and word gain ≤ 0.025\"; texts with a poor vocabulary still have 0.14–0.86 at 4 spellings, at 8 spellings no text is below 9.6 bits any more)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Víc náhodných zápisů téhož slova; docs/fakta/fakta.toml F12"
facts = ["F12"]
files = ["homophone_scan.tsv"]
data_in_git = true
filled = "auto"
```

More random spellings of the same word

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [homophone_scan.tsv](homophone_scan.tsv).
