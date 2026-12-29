# 2026-10-04 rare_words

```toml
name = "rare_words"
date = 2026-10-04
datum_zdroj = "git: commit cac78dfc, which added the oldest file"
family = ""
what = "Are words written once typos, merged words, or exceptions?"
question = "Are the words written once slips of the pen, glued words, exceptions, or words of their own? (RemoteFox, 4 Oct 2026)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/rare_words.py"
scripts = ["scripts/archive/analysis/rare_words.py"]
commit = "cac78dfc"
verdict = ""
result = "they are not typos; for the most part they are still merged words and transcription noise, and they pile up at the edges of the line. Of 3,765 words once (of 5,464 different) 45 % can be split into two words of the pattern, 10 % into three, 16 % have a rare sign. One sign from a common word lies 51 % (planted typos 92 %). First word of a line 14.8 %, inside 5.7 %."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Are words written once typos, merged words, or exceptions?"
facts = []
files = ["rare_words_run.txt"]
data_in_git = true
filled = "auto"
```

Are words written once typos, merged words, or exceptions?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [rare_words_run.txt](rare_words_run.txt).
