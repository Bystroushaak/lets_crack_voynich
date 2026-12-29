# 2026-10-22 kostra_p4s_canon_check

```toml
name = "kostra_p4s_canon_check"
date = 2026-10-22
datum_zdroj = "git: commit 0eecac04, which added the oldest file"
family = ""
what = "Rosetta f66r with the substitution table, old reading (I150)"
question = "The check of kostra_p4c (kostra_inscription_subst.py) before it goes to the pool: does the search, in the units of the canon and with at most one error of the scribe, find planted inscriptions of the real inscription's length, and do the null tables (relabelled pairs) stay low?"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/kostra_inscription_canon_check.py"
scripts = ["scripts/archive/kostra_inscription_canon_check.py"]
commit = "0eecac04"
verdict = "weak / with reservations"
result = "weak. The skeleton of the wheel with an optional swap of signs by 12 pairs of marks of rings 1 and 3: 768 of 769 parts, 5,879,328 configurations, the manuscript composes the inscription in 0, null tables in 11,785; checks 27,961 found, 0 missed. All signs of the target can be written by only 105 of 384 devices (in the canon 87), for the rest the 0 is given by the alphabet of pieces, not by the key. · I150: Rosetta f66r: the skeleton of the wheel with the substitution table of marks of rings 1 and 3 (`kostra_p4s`, 12 pairs) does not compose the inscription from the Latin reading, in the old reading (768 of 769 parts, 5,879,328 configurations: manuscript 0, null tables 11,785; checks 27,961 found, 0 missed; all signs of the target can be written by only 105 of 384 devices (in the canon 87), the rest gets 0 from the alphabet, not from the key)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Rosetta f66r with the substitution table, old reading (I150); docs/fakta/fakta.toml I150"
facts = ["I150"]
files = ["kostra_p4s_canon_check_run.txt"]
data_in_git = true
filled = "auto"
```

Rosetta f66r with the substitution table, old reading (I150)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_p4s_canon_check_run.txt](kostra_p4s_canon_check_run.txt).
