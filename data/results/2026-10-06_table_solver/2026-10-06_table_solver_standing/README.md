# 2026-10-06 table_solver_standing

```toml
name = "table_solver_standing"
date = 2026-10-06
datum_zdroj = "git: commit 5fe61afd, which added the oldest file"
family = "table_solver"
what = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
question = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
measure = "not written"
null = "The solver fits whatever a text has (the seam too), so the manuscript is compared with itself with the words permuted inside the page among places with the same first and last glyph (\"edges\"), and with the same frame (\"frame\", table_cipher_bench.seam_shuffled). Whole words are permuted and the units made after. Only what the true order adds counts."
control = "not written"
script = "scripts/archive/table_solver.py"
scripts = ["scripts/archive/table_solver.py"]
commit = "5fe61afd"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["table_solver_standing_run.txt", "table_solver_standing_run_23.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Solver of a table cipher: is the manuscript "one letter per word, read from a table", written in the order of speech?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [table_solver_standing_run.txt](table_solver_standing_run.txt), [table_solver_standing_run_23.txt](table_solver_standing_run_23.txt).
