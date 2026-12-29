# 2026-10-03 machines_words

```toml
name = "machines_words"
date = 2026-10-03
datum_zdroj = "git: commit 3c3488a4, which added the oldest file"
family = ""
what = "Machines where a written word is a whole word of the text (W1 to W8)"
question = "Machines in which one written word is one word of the text. (RemoteFox, 3 Oct 2026)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/machines_words.py"
scripts = ["scripts/archive/machines_words.py"]
commit = "3c3488a4"
verdict = "fails on word length"
result = "falls on word length. A word made of syllables has a length variance of 3.7, the manuscript 1.6. Closest W8: linkage 0.001, four cores 42 %, 4,705 different words, variance 2.68."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Machines where a written word is a whole word of the text (W1 to W8)"
facts = []
files = ["curve.json", "examples.err", "examples.json", "examples.txt", "glued.json", "lengths.json", "machines.err", "machines.txt", "machines_words_run.txt", "measure.err", "measure.txt", "runs.jsonl", "summary.txt"]
data_in_git = true
filled = "auto"
```

Machines where a written word is a whole word of the text (W1 to W8)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [curve.json](curve.json), [examples.err](examples.err), [examples.json](examples.json), [examples.txt](examples.txt), [glued.json](glued.json), [lengths.json](lengths.json), [machines.err](machines.err), [machines.txt](machines.txt), [machines_words_run.txt](machines_words_run.txt), [measure.err](measure.err), [measure.txt](measure.txt), [runs.jsonl](runs.jsonl), [summary.txt](summary.txt).
