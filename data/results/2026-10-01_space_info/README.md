# 2026-10-01 space_info

```toml
name = "space_info"
date = 2026-10-01
datum_zdroj = "mtime of the oldest file (in git only since the initial import 3c3488a4)"
family = ""
what = "Is the space determined by the surrounding signs?"
question = "Does the space carry information? Delete all spaces and try to put them back from the neighbouring glyphs."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/space_info.py"
scripts = ["scripts/archive/analysis/space_info.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds. Accuracy 94–96 %; texts median 58 %, more than Voynich B only Chinese in pinyin (88–89 %) and Castilian tables (83 %). Known from the literature. · E11: The space is largely determined by the surrounding signs (after deleting the spaces they can be restored from 2 signs to the left and right with an accuracy of 94–96 %; the surroundings remove 68–80 % of the uncertainty of the space; 503 texts: median 58 %, 95 % 65 %; more than Voynich B only classical Chinese in pinyin (88–89 %) and Castilian astronomical tables (83 %); Vietnamese 78–80 %; `gen_a` 78 %)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Je mezera daná okolními znaky?; docs/fakta/fakta.toml E11"
facts = ["E11"]
files = ["space_info.tsv"]
data_in_git = true
filled = "auto"
```

Is the space determined by the surrounding signs?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [space_info.tsv](space_info.tsv).
