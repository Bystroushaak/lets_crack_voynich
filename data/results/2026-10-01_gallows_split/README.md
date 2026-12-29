# 2026-10-01 gallows_split

```toml
name = "gallows_split"
date = 2026-10-01
datum_zdroj = "mtime of the oldest file (in git only since the initial import 3c3488a4)"
family = ""
what = "Is the gallows the real word separator?"
question = "Is the gallows (the tall \"H\"-like glyph) the real separator and the space something else? (RemoteFox, 1 Oct 2026)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/gallows_split.py"
scripts = ["scripts/archive/analysis/gallows_split.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds (it is not). Gain of piece B 0.000, A 0.001; a cut before `ch` or `d` comes out the same. · I9: The gallows is not a word separator (spaces dropped, cut before the gallows: gain of piece B 0.000, A 0.001; a cut before `ch` or `d` the same; 450 texts with deleted spaces and a cut before an equally frequent letter: median 0.094, 5 % 0.018 (for the null only a few verse texts))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Je vysoký znak skutečný oddělovač slov?; docs/fakta/fakta.toml I9"
facts = ["I9"]
files = ["gallows_split.tsv"]
data_in_git = true
filled = "auto"
```

Is the gallows the real word separator?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [gallows_split.tsv](gallows_split.tsv).
