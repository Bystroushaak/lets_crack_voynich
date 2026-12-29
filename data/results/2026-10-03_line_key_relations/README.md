# 2026-10-03 line_key_relations

```toml
name = "line_key_relations"
date = 2026-10-03
datum_zdroj = "git: commit 3c3488a4, which added the oldest file"
family = ""
what = "Does the first sign of a line change the relations inside the line when the frequencies are left?"
question = "Does the first glyph of a line change the relations inside the line, with the frequencies left as they are?"
measure = "not written"
null = "the first glyphs dealt anew among the lines of the same page (the lines stay as they are)."
control = "not written"
script = "scripts/archive/analysis/line_key_relations.py"
scripts = ["scripts/archive/analysis/line_key_relations.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds (it does not). All 39 cells (13 relations, 3 hands) lie between −1.5 and +2.8 deviations; the test finds a planted shift with +5 to +37."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Mění první znak řádku vztahy uvnitř řádku, když četnosti nechá?"
facts = []
files = ["line_key_relations_run.txt", "line_key_relations_run_first.txt"]
data_in_git = true
filled = "auto"
```

Does the first sign of a line change the relations inside the line when the frequencies are left?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [line_key_relations_run.txt](line_key_relations_run.txt), [line_key_relations_run_first.txt](line_key_relations_run_first.txt).
