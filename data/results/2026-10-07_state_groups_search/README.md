# 2026-10-07 state_groups_search

```toml
name = "state_groups_search"
date = 2026-10-07
datum_zdroj = "git: commit 5cccca38, which added the oldest file"
family = ""
what = "Can the division of sheets be found by searching, without guessing?"
question = "Can the wheel of the page be found without guessing it: is there any grouping of the sheets inside which the seam changes what follows, and does a grouping found in one half of the lines hold in the other half?"
measure = "That of state_kinds.py: G of the table (last glyph of the word before) x (next word) inside the strata made of the group of the sheet and the word, minus the mean of the same with the states dealt anew inside the strata (PERMS times, by the same random draws for every grouping, so that the search climbs a fixed surface), in thousandths of a bit per pair. The difference from scrambled lines is left out: in state_groups.py the scrambled lines stand at zero for every grouping."
null = "not written"
control = "not written"
script = "scripts/archive/analysis/state_groups_search.py"
scripts = ["scripts/archive/analysis/state_groups_search.py"]
commit = "5cccca38"
verdict = "undecided"
result = "undecided. The test on half of the lines is blind (the true division of a planted wheel gives in the half +1.8 and +1.2 against +3.6 in the whole text) and the search finds the truth at most in part (agreement +0.22, otherwise around zero; the found division has a measure of 41.1 against the true 33.5, it overfits). In the manuscript −1.9 to +0.7 deviations, agreement of the halves −0.08 to 0.00; only the grouping of the sheets of gathering T (`T3 T5 T6`) repeats, in eight divisions of ten, so it is the difference of hands and sections. · I52: Searching for a division of sheets into groups without guessing did not succeed; undecided, the experiment says nothing about the manuscript (manuscript, 4 groups, measure of the found division in the half of the lines where it was not searched, against groups dealt anew: hands 2 and 3 −1.9 to +0.7 deviations, hand 1 −1.2 to +0.7 (five forms); agreement of the division of the two halves −0.08 to 0.00 and −0.05 to +0.02; 2 groups −1.2 to +1.9 and −1.2 to +2.0)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Can the division of sheets be found by searching, without guessing?; docs/fakta/fakta.toml I52"
facts = ["I52"]
files = ["state_groups_search_run.txt"]
data_in_git = true
filled = "auto"
```

Can the division of sheets be found by searching, without guessing?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [state_groups_search_run.txt](state_groups_search_run.txt).
