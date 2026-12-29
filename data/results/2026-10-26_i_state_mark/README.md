# 2026-10-26 i_state_mark

```toml
name = "i_state_mark"
date = 2026-10-26
datum_zdroj = "git: commit 4f17fa87, which added the oldest file"
family = ""
what = "Is the number of i in the a family (ain / aiin / aiiin) a property of the page?"
question = "Is the number of i in the a family (ain / aiin / aiiin) a property of the page?"
measure = "e_state_mark.measure: plug-in I(number of i; page | word without the number of i) in bits, only keys with >= 2 values and >= 2 pages in the hand. (a) the verdict A. (b) the cross-word correlation of the page on the same tokens (I202 / I218): the verdict B. (d) e_state_mark.neighbours: Pearson r of the shifts from the key's mean between a word of the family and the NEXT word of the family in the same line (the words of the family next to each other are too few: 94 / 140 / 255 inner pairs), words first or last in the line left out; the verdict D."
null = "(a), (b) pages permuted among the tokens of every key in the hand; (d) the values permuted inside every cell key x page x first line of a paragraph. NULL_DRAWS draws (e_state_mark)."
control = "box.control, free flow, e_state_mark.controls on the manuscript itself: values dealt inside every key, then \"page 0.2\" / \"page 0.4\" (every page prefers a number of i, taken where the key has it and it is not its dominant one), \"skeleton 0.4\" (every word without the number of i prefers one: bound to the word, no page) and \"0 dealt\" as negatives; (d) \"line 0.8\" positive (\"line 0.4\" printed, not a check: under resolution in a calibration before the run), \"page 0.4\", \"skeleton 0.4\", \"0 dealt\" negative; 4 % scribal slips. REPLICATES per hand. What is merged nothing beyond the key: the rest of the word as written (e material, benches, sh as they stand); i runs of 4 (one in hand 2) kept as 4."
script = "scripts/analysis/stranka/i_state_mark.py"
scripts = ["scripts/analysis/stranka/i_state_mark.py"]
commit = "4f17fa87"
verdict = "holds"
result = "I220: The count of `i` in the family `a` goes across pages in hands 2 and 3, relatively more strongly than `e`; it is not bound to the neighbours. Holds for hands 2 and 3 (the test sees a setting from power 0.4), hand 1 undecided. ZL counts the ticks of `i` reliably (against his reading of f49v and f66r 2 differences out of 415 pieces, in the family `a` 0 of 41). (page correlation z 3.1 / 31.8 / 49.1 (the check passed); I(count of `i`; page | word) z 1.8 / 11.8 / 12.8 (K1 moved to 0.4 after viewing, passed; 0.2 remains as the limit of power); normalised effect 0.137 / 0.119 (hands 2, 3) against `e` 0.036 / 0.051)"
zdroj_vysledku = "docs/fakta/fakta.toml I220"
facts = ["I220"]
files = ["i_state_mark_run.txt"]
data_in_git = true
filled = "auto"
```

Is the number of i in the a family (ain / aiin / aiiin) a property of the page?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [i_state_mark_run.txt](i_state_mark_run.txt).
