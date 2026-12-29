# 2026-10-05 label_first_glyph

```toml
name = "label_first_glyph"
date = 2026-10-05
datum_zdroj = "git: commit ede8a2f5, which added the oldest file"
family = ""
what = "Are labels common words with one or two signs extra in front?"
question = "Are labels ordinary words with an extra glyph or two in front? (RemoteFox, 5 Oct 2026)"
measure = "(the one the corpus uses for the first word of a line): a glyph is taken off when the rest stands inside lines at least FLOOR times and at least TIMES as often as the whole word. Counted with one glyph taken off, and with two (only where one does not do). Words of the labels (loci of kind L), against the first word of a line (where the effect is known), the second word, the words inside lines, inside words of the same lengths as the labels, and inside words written once (labels are rare words, so the rare words are the fair comparison)."
null = "not written"
control = "not written"
script = "scripts/archive/analysis/label_first_glyph.py"
scripts = ["scripts/archive/analysis/label_first_glyph.py"]
commit = "ede8a2f5"
verdict = "no"
result = "no. Labels have no extra sign in front. After removing one sign a common word remains for 7.9 % of labels (1,038), for words inside a line 7.3 %, for the first word of a line 33.1 %; after removing two 19.1 % against 10.9 %, but words written once have 24.4 %, so it is a property of rare words."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Are labels common words with one or two signs extra in front?"
facts = []
files = ["label_first_glyph_run.txt"]
data_in_git = true
filled = "auto"
```

Are labels common words with one or two signs extra in front?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [label_first_glyph_run.txt](label_first_glyph_run.txt).
