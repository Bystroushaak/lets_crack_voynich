# 2026-10-03 topic_locality

```toml
name = "topic_locality"
date = 2026-10-03
datum_zdroj = "git: commit 3c3488a4, which added the oldest file"
family = ""
what = "Does a machine that shuffles words also hide what the text is about? (locality of words)"
question = "Does a machine that hides the order of speech by shuffling whole words also hide what the text is about?"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/topic_locality.py"
scripts = ["scripts/archive/analysis/topic_locality.py"]
commit = "3c3488a4"
verdict = "weak"
result = "weak; the prediction for own words did not come out. S1 deletes own words (Egerton 0.60 → 0.00), does not distinguish the manuscript. Bound words: plain text median 1.5, after S1 1.3, manuscript 1.13 / 1.15 / 1.08; it lies below 43 of 50 texts, not outside. The guide for scribes has 0.31–0.37 own word and ratio 1.49–1.54 (form B 0.02 and 1.11), so on this measure it falls (the guide). · P43: Locality of words: the manuscript has fewer own and bound words than text written by S1 and than the guide for scribes"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Does a machine that shuffles words also hide what the text is about? (locality of words); docs/fakta/fakta.toml P43"
facts = ["P43"]
files = ["topic_locality_run.txt"]
data_in_git = true
filled = "auto"
```

Does a machine that shuffles words also hide what the text is about? (locality of words)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [topic_locality_run.txt](topic_locality_run.txt).
