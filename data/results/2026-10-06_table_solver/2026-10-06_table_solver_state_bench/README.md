# 2026-10-06 table_solver_state_bench

```toml
name = "table_solver_state_bench"
date = 2026-10-06
datum_zdroj = "git: commit 400b0e80, which added the oldest file"
family = "table_solver"
what = "Does the last sign of the preceding word turn the table? (state from the seam)"
question = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
measure = "not written"
null = "The solver fits whatever a text has (the seam too), so the manuscript is compared with itself with the words permuted inside the page among places with the same first and last glyph (\"edges\"), and with the same frame (\"frame\", table_cipher_bench.seam_shuffled). Whole words are permuted and the units made after. Only what the true order adds counts."
control = "not written"
script = "scripts/archive/table_solver.py"
scripts = ["scripts/archive/table_solver.py"]
commit = "400b0e80"
verdict = ""
result = "For hands 2 and 3 it falls for a table with at most a quarter of null words (manuscript 8.7 thousandths of a bit per triple, 1.4 deviations, against a planted table 66.1 and 10.1; with a quarter of nulls 41.8 and 7.5), with half nulls it falls weakly (21.8 and 3.5). Hand 3 separately 4.7 (0.6), hand 2 13.1 (1.5); for hand 1 the test does not decide (16.3 to 19.7, 1.7 to 2.6 deviations, planted table there 13.4 to 40.4). A table with a state hides the linkage of neighbours, so the measurement of word order (F25) would not see it; this counting sees it. The cracker confirms the counting only for a table without nulls for hands 2 and 3. · I36: A table turned by the seam (a word read with a table determined by the last sign of the word before it) is not in the text of hands 2 and 3; for hand 1 undecided (what the last sign of word a says about word c given the known word b between them, thousandths of a bit per triple of inner words of a line above the null that swaps states between triples with the same b (deviations): hands 2 and 3 8.7 (1.4), after cleaning 10.6 (1.7); hand 2 13.1 (1.5); hand 3 4.7 (0.6); hand 1 16.3 (1.7), in five forms of the text 16.3 to 19.7 (1.7 to 2.6). Mirrored (the first sign of c about word a): 9.6 (1.8) / 17.3 (2.1) / 10.4 (1.5) / 18.9 (2.0). After cutting merged words hands 2 and 3 19.9 to 22.7 (3.8 to 4.9), mirrored 14.7 to 22.6)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Does the last sign of the preceding word turn the table? (state from the seam); docs/fakta/fakta.toml I36"
facts = ["I36"]
files = ["table_solver_state_bench.txt"]
data_in_git = true
filled = "auto"
```

Does the last sign of the preceding word turn the table? (state from the seam)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [table_solver_state_bench.txt](table_solver_state_bench.txt).
