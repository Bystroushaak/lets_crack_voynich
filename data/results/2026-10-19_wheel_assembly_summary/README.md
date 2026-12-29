# 2026-10-19 wheel_assembly_summary

```toml
name = "wheel_assembly_summary"
date = 2026-10-19
datum_zdroj = "git: commit 694b756a, which added the oldest file"
family = ""
what = "The slot machine with content does not reach the shape of the manuscript (I136)"
question = "The outputs of wheel_assembly.py runs (one file per seed) joined into one summary per reference (manuscript, plant, shuffled): the best program of every seed with its measures inside (OPT / VAL / all), coverage and the control's verdict; the spread over the seeds; which parameter values the best programs share; and which measures stay outside most often (what structure the machine still lacks). No measurement of its own: a reading of the runs."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/wheel_assembly_summary.py"
scripts = ["scripts/archive/wheel_assembly_summary.py"]
commit = "694b756a"
verdict = "no"
result = "no. Against the manuscript wheel 1 10 to 16 measures of 36 (median 14, 24 seeds of 600 moves), wheel 2 12 to 20 (median 15.5); the best 20/36 = 16/24 driving + 4/12 held out, word coverage 0.952 (unit word, 100 cores, wheel seam 0.8, ending by letter, pooled `qo`/`o`, fluctuation 0.1, setting per page). Against the ranges from the book with glyphs shuffled inside words (null) 12 to 17 and 10 to 17 (median 13.5 and 14). Check with a planted machine: 4 of 8 and 5 of 8 seeds reach ≥ 30/36 (up to 35), median of all measures 28.5 and 32. Blocking in all 24 seeds of wheel 2: the four most frequent cores under 0.65 and the prefix × ending binding under 0.62 bits (24/24), return every other 0 against 1.8 to 2.2 (22), the last sign predicts the word above 1.24 (20), clusters of frequent words 1.0 against 1.55 to 1.89 (20), \"outside the pattern\" above 0.10 (20), the ten most frequent words under 29% (19), hapaxes under 57% (17); in wheel 1 additionally `qok` after `-y` and `ok` after `-n` (24/24), the climate of endings and the sheet preference (24/24), the prefix before a `ch`-core (22). Content from a language gives either little repetition or too much word order (0.13 bits against ≤ 0.034); the manuscript has a steep head of the vocabulary with clusters and no order at once, and the slots inside a word are not independent."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: The slot machine with content does not reach the shape of the manuscript (I136)"
facts = []
files = ["wheel_assembly_summary_run.txt"]
data_in_git = true
filled = "auto"
```

The slot machine with content does not reach the shape of the manuscript (I136)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_assembly_summary_run.txt](wheel_assembly_summary_run.txt).
