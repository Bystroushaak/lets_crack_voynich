# 2026-10-17 kostra_inscription_report

```toml
name = "kostra_inscription_report"
date = 2026-10-17
datum_zdroj = "git: commit 1164673d, which added the oldest file"
family = ""
what = "Latin-letter inscription on f66r by the skeleton of the wheel with state (I130)"
question = "does any configuration of the skeleton encipher one of the 300 readings of the Latin words of f66r to the Voynich inscription above them (either reading of the last word)?"
measure = "configurations in total, with impossible readings (some readings have more distinct letters than usable items), composing on the manuscript (a key exists for at least one reading x start), searches left open (NODES ran out); controls found / missed / without a plant; the space (input ring, cut, family + output ring, emit, reach, read, turn, step, seam variant, empty, pf, rs)."
null = "none here: kostra_inscription.py computes the nulls only for configurations that compose on the manuscript."
control = "the planted configurations of every job (kostra_inscription.control)."
script = "scripts/archive/kostra_inscription_report.py"
scripts = ["scripts/archive/kostra_inscription_report.py"]
commit = "1164673d"
verdict = "no / holds"
result = "no. 0 of 2,950,272 configurations compose the inscription from any reading for any target, 0 searches unfinished; for 64,524 configurations part of the reading does not fit (more different letters than items that write). Check: the planted inscription found 14,011×, missed 0×, in 1,004 branches planting was not possible. Floor 0 of the skeleton (seam table, `seam_constraints.py`, 30 listings × 4 ways of setting): a whole word as a unit cut off in all 120 families in at least 1 of 5 splits (81 in 5 of 5), the check passed 115 of 120; a letter 0 of 120 in a blind check. · I130: The skeleton of the wheel with state does not compose the Latin-letter inscription on f66r from any of the 300 readings: 0 of 2,950,272 configurations (384 devices × turn × step × 13 seams × empty letters × `p`/`f`, `r`/`s` × start), targets `ykeeschem` / `ykeischem`; floor 0: a whole word as a unit cut off by the seam table (120 of 120 families in at least 1 of 5 splits, 81 in 5 of 5) (check 14,011 found / 0 missed / 1,004 without planting; floor 0 word check 115 of 120, letters blind)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Latin-letter inscription on f66r by the skeleton of the wheel with state (I130); docs/fakta/fakta.toml I130"
facts = ["I130"]
files = ["kostra_inscription_report_run.txt"]
data_in_git = true
filled = "auto"
```

Latin-letter inscription on f66r by the skeleton of the wheel with state (I130)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_inscription_report_run.txt](kostra_inscription_report_run.txt).
