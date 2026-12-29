# 2026-10-08 f66r_lines_alike

```toml
name = "f66r_lines_alike"
date = 2026-10-08
datum_zdroj = "git: commit 1ac15913, which added the oldest file"
family = ""
what = "Are the lines of f66r variants of one sentence, and why do they have the same number of words?"
question = "Are the lines of f66r variants of one sentence, and do they hold the same count of words for a reason? (RemoteFox, 8 Oct 2026: \"on the left there is a word, to the right of it two or three variants. then there are sentences with the same count of words?\"; the quick counts of FAKTA I71 done over as a script)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/f66r_lines_alike.py"
scripts = ["scripts/archive/analysis/f66r_lines_alike.py"]
commit = "1ac15913"
verdict = "weak / with reservations"
result = "weak. Words at the same place in two lines are more similar than in shuffled lines by 0.2 to 1.2 % (careful cut 11.0 %), but f66r is in that between pages 27th to 70th of 90. The variance of the number of words in 27 full lines is 0.73 to 1.00 of what a new filling gives (that low or lower in 16.5 to 55.7 %): the same number of words is given by the width of the line. Lines at the same word of the column are not more similar than at different words (difference −0.052 to +0.011). · I78: The lines of f66r are not variants of one sentence more than lines of other pages; the same number of words is given by the width of the line (weak) (words at the same place in two lines: 0.221 against 0.214 in shuffled lines (0.9 %; in six forms 0.2 to 11.0 %), f66r 27th to 70th of 90 pages; lines one below another 7.4 to 18.2 %; variance of the number of words in 27 full lines 0.73 to 1.00 of the variance after a new filling (16.5 to 55.7 %), among pages 20th to 56th of 90; lines of the same word of the column against neighbours of different words: difference −0.052 to +0.011 (38.8 to 91.6 %))"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Are the lines of f66r variants of one sentence, and why do they have the same number of words?; docs/fakta/fakta.toml I78"
facts = ["I78"]
files = ["f66r_lines_alike_run.txt"]
data_in_git = true
filled = "auto"
```

Are the lines of f66r variants of one sentence, and why do they have the same number of words?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [f66r_lines_alike_run.txt](f66r_lines_alike_run.txt).
