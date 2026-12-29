# 2026-10-03 naibbe_tests

```toml
name = "naibbe_tests"
date = 2026-10-03
datum_zdroj = "git: commit ee39eee4, which added the oldest file"
family = ""
what = "Does the Naibbe cipher hold up under the measures of the project, and does copying tables from neighbours help it?"
question = "The Naibbe cipher of Greshko (2025) under the measures of the project, with and without table choices copied from the neighbours, and the manuscript cut by the Naibbe tables. (tests K1, K1b and K2 of docs/archiv/hypotezy_agenti/kralyk.md, 3 Oct 2026)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/naibbe_tests.py"
scripts = ["scripts/archive/analysis/naibbe_tests.py"]
commit = "ee39eee4"
verdict = ""
result = "basic Naibbe falls on the seam and the vocabulary, not on the order; copying does not produce a seam (holds for rule S1; S2 and S3 not measured). Median of 50 texts against B: facts 12 of 21; word linkage 0.006 (0.005); seam 0.005 (0.245); written once 41 % (65 %); ending → next core 0.029 (0.082). Copying p = 0.5 and 0.9: seam 0.005 and 0.007. · with Greshko's tables there is no sequence of letters in the manuscript and a table is not copied at strength p ≥ 0.5 (holds; check passed). Sequence of letters above the null: B +0.012 bit, hand 1 +0.002; cipher +0.588, Pliny text +0.452. Table → table: B +0.006, hand 1 +0.012; cipher with copying p = 0.5 +0.175."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Does the Naibbe cipher hold up under the measures of the project, and does copying tables from neighbours help it?; docs/archiv/EXPERIMENTY_do_2026-10-29.md: Does the manuscript decomposed by Naibbe tables carry a sequence of letters, and is a table copied in it?"
facts = []
files = ["manuscript.json", "naibbe_tests_run.txt", "rows.jsonl", "run.err"]
data_in_git = true
filled = "auto"
```

Does the Naibbe cipher hold up under the measures of the project, and does copying tables from neighbours help it?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [manuscript.json](manuscript.json), [naibbe_tests_run.txt](naibbe_tests_run.txt), [rows.jsonl](rows.jsonl), [run.err](run.err).
