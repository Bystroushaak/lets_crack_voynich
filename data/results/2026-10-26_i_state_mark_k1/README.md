# 2026-10-26 i_state_mark_k1

```toml
name = "i_state_mark_k1"
date = 2026-10-26
datum_zdroj = "git: commit 863bcd56, which added the oldest file"
family = ""
what = "Is the number of i in the a family (ain / aiin / aiiin) a property of the page?"
question = "Is the number of i in the a family (ain / aiin / aiiin) a property of the page?"
measure = "e_state_mark.measure: plug-in I(number of i; page | word without the number of i) in bits, only keys with >= 2 values and >= 2 pages in the hand. (a) the verdict A. (b) the cross-word correlation of the page on the same tokens (I202 / I218): the verdict B. (d) e_state_mark.neighbours: Pearson r of the shifts from the key's mean between a word of the family and the NEXT word of the family in the same line (the words of the family next to each other are too few: 94 / 140 / 255 inner pairs), words first or last in the line left out; the verdict D."
null = "(a), (b) pages permuted among the tokens of every key in the hand; (d) the values permuted inside every cell key x page x first line of a paragraph. NULL_DRAWS draws (e_state_mark)."
control = "box.control, free flow, e_state_mark.controls on the manuscript itself: values dealt inside every key, then \"page 0.2\" / \"page 0.4\" (every page prefers a number of i, taken where the key has it and it is not its dominant one), \"skeleton 0.4\" (every word without the number of i prefers one: bound to the word, no page) and \"0 dealt\" as negatives; (d) \"line 0.8\" positive (\"line 0.4\" printed, not a check: under resolution in a calibration before the run), \"page 0.4\", \"skeleton 0.4\", \"0 dealt\" negative; 4 % scribal slips. REPLICATES per hand. What is merged nothing beyond the key: the rest of the word as written (e material, benches, sh as they stand); i runs of 4 (one in hand 2) kept as 4."
script = "scripts/analysis/stranka/i_state_mark.py"
scripts = ["scripts/analysis/stranka/i_state_mark.py"]
commit = "863bcd56"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["i_state_mark_k1_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Is the number of i in the a family (ain / aiin / aiiin) a property of the page?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [i_state_mark_k1_run.txt](i_state_mark_k1_run.txt).
