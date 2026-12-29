# 2026-10-06 table_solver_tail_bench

```toml
name = "table_solver_tail_bench"
date = 2026-10-06
datum_zdroj = "git: commit 215f23fb, which added the oldest file"
family = "table_solver"
what = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
question = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
measure = "not written"
null = "The solver fits whatever a text has (the seam too), so the manuscript is compared with itself with the words permuted inside the page among places with the same first and last glyph (\"edges\"), and with the same frame (\"frame\", table_cipher_bench.seam_shuffled). Whole words are permuted and the units made after. Only what the true order adds counts."
control = "not written"
script = "scripts/archive/table_solver.py"
scripts = ["scripts/archive/table_solver.py"]
commit = "215f23fb"
verdict = ""
result = "F29: The cracker over words without a start (core with ending as the unit, the start of the word as an extra sign) gains nothing in the manuscript over shuffled text, in any hand (gain of the best key from three starts, real text / shuffled with a seam (2×) / with a frame. Hand 1: Latin 445 / 433, 468 / 441; Italian 436 / 437, 468 / 477; German 457 / 467, 444 / 447. Hand 2: 382 / 382, 367 / 359; 363 / 376, 377 / 394; 369 / 397, 390 / 397. Hand 3: 419 / 553, 561 / 536; 364 / 406, 591 / 544; 575 / 599, 588 / 540. Hands 2 and 3 together: 714 / 776, 779 / 687; 738 / 762, 760 / 724; 760 / 786, 783 / 699. The real text does not lie above all three shuffled ones in any of twelve; in the key 66 to 84 % null words)"
zdroj_vysledku = "docs/fakta/fakta.toml F29"
facts = ["F29"]
files = ["table_solver_tail_bench.txt"]
data_in_git = true
filled = "auto"
```

Solver of a table cipher: is the manuscript "one letter per word, read from a table", written in the order of speech?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [table_solver_tail_bench.txt](table_solver_tail_bench.txt).
