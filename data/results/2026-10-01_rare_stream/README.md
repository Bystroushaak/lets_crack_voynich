# 2026-10-01 rare_stream

```toml
name = "rare_stream"
date = 2026-10-01
datum_zdroj = "mtime of the oldest file (in git only since the initial import 3c3488a4)"
family = ""
what = "Is the content only in rare words?"
question = "Are the frequent Voynich words padding and the rare ones the content? (labels are rare words)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/rare_stream.py"
scripts = ["scripts/archive/analysis/rare_stream.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds (it is not). After throwing out the 50 and 200 most frequent words the gain is 0.000 and 0.000; repeated pairs 1.8–1.9× and 1.2–1.5×. · F13: Not even the stream of rare words has continuity (after throwing out the 50 / 200 most frequent types: word gain 0.000 / 0.000 (503 texts: 5 % 0.037 / 0.011, median 0.145 / 0.065); repeated pairs 1.8–1.9× / 1.2–1.5× above shuffled (texts 5 % 5.9× / 14.5×, median 10× / 33×))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Je obsah jen ve vzácných slovech?; docs/fakta/fakta.toml F13"
facts = ["F13"]
files = ["rare_stream.tsv"]
data_in_git = true
filled = "auto"
```

Is the content only in rare words?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [rare_stream.tsv](rare_stream.tsv).
