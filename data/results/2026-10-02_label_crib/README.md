# 2026-10-02 label_crib

```toml
name = "label_crib"
date = 2026-10-02
datum_zdroj = "mtime of the oldest file (in git only since the initial import 3c3488a4)"
family = ""
what = "Will names of months, signs or stars fall out of the labels?"
question = "Brute force over names: do the labels of the zodiac and astronomical pages spell known names? (idea by RemoteFox, 2 Oct 2026)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/label_crib.py"
scripts = ["scripts/archive/label_crib.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds (they will not). 651 names in eleven lists; the best key reads 4–7 labels out of 380, the same as with random words of the text, while the method almost always finds the planted ten names. `doaro` = Taurus does not read any further label."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Vypadnou z popisků názvy měsíců, znamení nebo hvězd?"
facts = []
files = ["label_crib.tsv"]
data_in_git = true
filled = "auto"
```

Will names of months, signs or stars fall out of the labels?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [label_crib.tsv](label_crib.tsv).
