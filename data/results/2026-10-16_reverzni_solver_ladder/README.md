# 2026-10-16 reverzni_solver_ladder

```toml
name = "reverzni_solver_ladder"
date = 2026-10-16
datum_zdroj = "git: commit dc5b6ffb, which added the oldest file"
family = ""
what = "The gate of the reverse solver of the wheel cipher (RemoteFox, 16 Oct 2026, 03:40: \"first that test\")."
question = "Does the manuscript's line structure carry the sharing of a turn: do the lines of the book survive the intersection more (or less) often than lines whose words were never written together?"
measure = "per line, the number of surviving turns; per recipe and text: the share of lines with at least one reading, the median, and the distribution 0 / 1 / 2-5 / >5."
null = "(words) the same lines, the words shuffled across the whole text (keeps the words and the line lengths, breaks which words stand together); (rings) the manuscript against the wheel with the text of every ring shuffled among its arcs (lamac_sito.shuffled_wheel, the sieve's null)."
control = "tests/test_reverzni_solver.py and --plant here: French lines enciphered by lamac_sito.encipher with the turn of every paragraph fixed must give their true turn in the intersection on every line."
script = "scripts/archive/reverzni_solver.py"
scripts = ["scripts/archive/reverzni_solver.py"]
commit = "dc5b6ffb"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["reverzni_solver_ladder_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

The gate of the reverse solver of the wheel cipher (RemoteFox, 16 Oct 2026, 03:40: "first that test").

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [reverzni_solver_ladder_run.txt](reverzni_solver_ladder_run.txt).
