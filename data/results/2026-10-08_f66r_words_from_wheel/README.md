# 2026-10-08 f66r_words_from_wheel

```toml
name = "f66r_words_from_wheel"
date = 2026-10-08
datum_zdroj = "git: commit 741440f3, which added the oldest file"
family = ""
what = "Are the words of the f66r column closer to what is written on the wheel than equally rare words of the book?"
question = "Are the words of the column of f66r nearer to what is written on the wheel of f57v than words of the book as rare and as long as they are? (theory 22 of remotefox_analyza_spojeni_dokumentu.md; RemoteFox, 8 Oct 2026: \"in the circle we have 'sa l y' too\", and: \"don't tell me it is not there when it is the same leaf of parchment and the signs occur only here\")"
measure = "not written"
null = "For every word of the column a different word of the book drawn from those as frequent as it (from half its count to double; for a word the book does not have, the words standing once) and no more than one glyph longer or shorter; DRAWS such columns."
control = "not written"
script = "scripts/archive/analysis/f66r_words_from_wheel.py"
scripts = ["scripts/archive/analysis/f66r_words_from_wheel.py"]
commit = "741440f3"
verdict = "holds / with reservations"
result = "holds with a caveat. Mean similarity of the column 0.757 against 0.634 for equally rare words of the book (0.03 % of drawn columns), but it is carried by three words written whole on the wheel (`saiin`, `saly`, `dary`) and their siblings; eight words outside the families and `saiin` are not closer to the wheel (0.669 against 0.640; 26.00 %). Whole items only 1.46 %, the fourth ring alone 1.23 %. · I84: Three words of the f66r column are written whole on the wheel of f57v and have siblings in the column a glyph apart; that is why the column is closer to the wheel than equally rare words of the book; eight words outside them are not closer; the same thing as theory 18 in I77, strength 1 : 15 to 1 : 170 (similarity to the most similar item or within 2 to 4 items of a ring: 0.757 against 0.634 for 20,000 drawn columns (0.03 %); ring 1 0.713 against 0.584 (0.01 %), ring 4 0.594 against 0.519 (1.23 %), ring 3 0.556 against 0.539 (29.98 %); words similar by at least 75 % 9 against 4.14 (0.52 %); without the three words written exactly 0.696 against 0.625 (2.34 %). Only with forms in the direction of writing 0.711 against 0.625 (0.41 %); whole items only 0.672 against 0.597 (1.46 %); 8 words outside both families and `saiin` 0.669 against 0.640 (26.00 %). By units (two families, nine words) the three exact agreements have 0.58 % of drawn columns, only in the direction of writing two and 6.4 % (review). With the families built also in the drawn columns (3,000): 0.757 against 0.626 (none that high), ring 1 none, ring 4 2.17 %, ring 3 27.33 %. With one, less similar word from each family (11 words): 0.714 against 0.642 (3.02 %), ring 1 0.94 %, ring 4 16.64 %. K…"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Are the words of the f66r column closer to what is written on the wheel than equally rare words of the book?; docs/fakta/fakta.toml I84"
facts = ["I84"]
files = ["f66r_words_from_wheel_run.txt", "f66r_words_from_wheel_run_first.txt"]
data_in_git = true
filled = "auto"
```

Are the words of the f66r column closer to what is written on the wheel than equally rare words of the book?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [f66r_words_from_wheel_run.txt](f66r_words_from_wheel_run.txt), [f66r_words_from_wheel_run_first.txt](f66r_words_from_wheel_run_first.txt).
