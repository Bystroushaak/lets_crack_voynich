# 2026-10-02 slot_rings

```toml
name = "slot_rings"
date = 2026-10-02
datum_zdroj = "mtime of the oldest file (in git only since the initial import 3c3488a4)"
family = ""
what = "Is a word a row of small rings, each with a pair of positions?"
question = "The word as a row of small rings: how many places it has, which are tied, which keep their setting (RemoteFox, 2 Oct 2026)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/slot_rings.py"
scripts = ["scripts/archive/analysis/slot_rings.py"]
commit = "3c3488a4"
verdict = "holds"
result = "the small rings do not hold, the three parts hold as a description of shape, not as evidence of an aid. Ten places would give 12.5 to 13.1 bits per word, the text has 7.8 to 8.5; the front and back piece share 0.56 to 0.74 bits; the counts of `e` and `i` do not tick. The mark in the margin of f49v does not determine the word (−0.038). · A13: A word can be cut into ten places, but the places are not free (pattern beginning, bench, gallows, bench 2, count of `e`, a/o, count of `i`, `d`, final sign, `y` covers 77.8 / 74.8 / 69.2 % of the words of hands 1 / 2 / 3; the word carries 8.46 / 7.82 / 8.34 bits, ten free places would give 12.50 / 12.83 / 13.13; different settings 1,317 / 935 / 1,169 of 77,760 to 116,640 possible; back places tied 0.28–0.66 bits (a/o and final sign 0.59–0.66), front 0.27–0.40)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Je slovo řada malých kroužků, z nichž každý má pár poloh?; docs/fakta/fakta.toml A13"
facts = ["A13"]
files = ["slot_rings_run.txt"]
data_in_git = true
filled = "auto"
```

Is a word a row of small rings, each with a pair of positions?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [slot_rings_run.txt](slot_rings_run.txt).
