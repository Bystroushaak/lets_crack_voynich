# 2026-10-06 table_solver_backwards

```toml
name = "table_solver_backwards"
date = 2026-10-06
datum_zdroj = "git: commit 215f23fb, which added the oldest file"
family = "table_solver"
what = "Is the centre of the wheel a guide to rearranging words?"
question = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
measure = "not written"
null = "The solver fits whatever a text has (the seam too), so the manuscript is compared with itself with the words permuted inside the page among places with the same first and last glyph (\"edges\"), and with the same frame (\"frame\", table_cipher_bench.seam_shuffled). Whole words are permuted and the units made after. Only what the true order adds counts."
control = "not written"
script = "scripts/archive/table_solver.py"
scripts = ["scripts/archive/table_solver.py"]
commit = "215f23fb"
verdict = ""
result = "A route over 17 positions and 4 quadrants falls; swapping by twos, by fours and the reversed line fall for a table \"letter per word\" at 45 % nulls; free shuffling of words in the line is open and the measurement does not tell it from a memoryless process. What is measured is word order; the reading of the centre as an edit of the word (step 2) is not measured by it. · F30: The cracker after reversing the swapping of words in a line by twos, by fours and backwards (the reading of the centre of f57v as \"swap the strings\") gains nothing in the manuscript over shuffled text (gain of the best key from three starts, whole words, real text / shuffled with a seam; hand 1 Latin; Italian, hand 2, hand 3. By twos: 611 / 640; 656 / 647, 533 / 546; 534 / 545, 730 / 732; 740 / 737. By fours: 652 / 605; 643 / 646, 547 / 564; 531 / 555, 680 / 720; 743 / 717. Backwards: 614 / 608; 626 / 652, 285 / 238; 89 / 224, 704 / 752; 707 / 647. Difference real minus shuffled −135 to +60 nats)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the centre of the wheel a guide to rearranging words?; docs/fakta/fakta.toml F30"
facts = ["F30"]
files = ["table_solver_backwards_run.txt"]
data_in_git = true
filled = "auto"
```

Is the centre of the wheel a guide to rearranging words?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [table_solver_backwards_run.txt](table_solver_backwards_run.txt).
