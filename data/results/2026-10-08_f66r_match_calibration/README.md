# 2026-10-08 f66r_match_calibration

```toml
name = "f66r_match_calibration"
date = 2026-10-08
datum_zdroj = "git: commit 5be0c3b1, which added the oldest file"
family = ""
what = "Do the columns of the f66r folio follow some ring of the wheel?"
question = "How often does the search of f66r_wheel_match.py find a match as good as the one of leaf f66r where there is none to find? (independent check of I70, 8 Oct 2026)"
measure = "For every control run the rarest comparison of the whole search and the most words of the column that fit under any array. The answer is the share of control runs whose rarest comparison is at least as rare as that of the real leaf (the share of deals of the real leaf's rarest comparison counted with REFERENCE deals), and the share with at least 8 words of 15."
null = "not written"
control = "not written"
script = "scripts/archive/analysis/f66r_match_calibration.py"
scripts = ["scripts/archive/analysis/f66r_match_calibration.py"]
commit = "5be0c3b1"
verdict = ""
result = "it is not a finding, honestly undecided. A column of words laid on the fourth ring against the clock gives 8 words of 15 that begin or end with their item (with shuffling on average 4.5; 0.03 %, after multiplying by 388 comparisons 11.9 %). Calibration, however, finds an equally rare agreement on 4.3 % of random folios (2.5 to 7.3 %) and a planted agreement of eight words looks like a real folio. Two of the eight agreements stand on the same shape being read once `r`, once `s`; with a uniform reading 7 of 15 fit (0.28 % and 0.76 %), so commonly. · I70: A column of words on f66r laid on the fourth ring of the wheel against the clock: it is not a finding: the hooks of the fourth ring, on which two agreements stand, are one shape (I79), and with one reading the agreement is common (15 words against 15 items from 70° to 315°: 8 begin or end with their item (`rary` `r`, `ykeol` `l`, `saly` `y`, `salf` `s`, `fary` `f`, `doly` `d`, `saiin` `aiin`, `raral` `l`), with shuffled words 4.5, equal or more 0.03 %; the rarest of 388 comparisons of fields from the wheel and from the folio. Calibration: the same search on 300 random folios gives an at least as rare best comparison in 13 (4.3 %; 2.5 to 7.3 %), median of the rarest 0.49 %; a planted agreement is found from 8 words of 15 (94 %), and planted 8 of 15 give a median 0.020 %, so the same as the folio. Items at 70° and 24° have the same shape (like another three hooks of the ring and like `r` in the row): with one reading 7 of 15 and 0.48 % (`r`) or 0.77 % (`s`), with `r`≡`s` on the wheel and on the folio 8 of 15 and 0.23 %. Only starts 4 of 15 (11.6 %), only ends 4 of 15 (34.6 %). Words begin…"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Do the columns of the f66r folio follow some ring of the wheel?; docs/fakta/fakta.toml I70"
facts = ["I70"]
files = ["f66r_match_calibration_run.txt"]
data_in_git = true
filled = "auto"
```

Do the columns of the f66r folio follow some ring of the wheel?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [f66r_match_calibration_run.txt](f66r_match_calibration_run.txt).
