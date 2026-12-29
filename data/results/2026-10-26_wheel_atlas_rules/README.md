# 2026-10-26 wheel_atlas_rules

```toml
name = "wheel_atlas_rules"
date = 2026-10-26
datum_zdroj = "git: commit 9e03e3d1, which added the oldest file"
family = ""
what = "Shared composition rule over the wheel atlas (I197)"
question = "The atlas (wheel_atlas.py) says where on the wheel the pieces of every word can be taken. Every sign stands on the wheel five times and more, so that a word CAN be composed says nothing (I188); the information is in a rule shared by many words: the pieces of a word lie to each other in the same way (neighbours on a ring, the same ray, a fixed number of places of the row apart, a frame from a pair of marks around a core). This script counts, for every such rule, the words whose pieces can be taken that way, and asks whether the real wheel gives more of them than a shuffled one."
measure = "Words covered by each rule: distinct words (types) and their occurrences (tokens), for f66r (RemoteFox's reading) and the 200 commonest words of the book; greedy cover: how many rules for 50 / 80 / 95 % of the tokens with two pieces or more."
null = "The same wheel with the texts of its items dealt anew among the items' places, within each ring (rings 1, 3, 4 and the centre's inscriptions among themselves; a mark stays a mark where its text goes): the same pieces, the same composability (single-piece words come out identical by construction), the geometry broken. Null (b) also deals the seventeen signs of the row anew, the same order in all four copies. DRAWS draws each; verdict per rule: the real wheel against the mean and spread of the draws (z) and against the best draw."
control = "The words of the wheel's own rings (ring 3's words taken as a text) must come out whole items on the real wheel and must satisfy \"same item\" trivially; the frame rule must find `okeeod` after `o d` and `lkeeol` after `l o` on the real wheel. Prediction (written before the run) Pieces from items carry nothing over the shuffled wheel (I182, I188): the coverage of the relation rules on the real wheel lies inside the draws. If anything stands out it is on the frame rule or a fixed row delta, and on f66r rather than the book."
script = "scripts/analysis/kolo/wheel_atlas_rules.py"
scripts = ["scripts/analysis/kolo/wheel_atlas_rules.py"]
commit = "9e03e3d1"
verdict = "no"
result = "no. Best z 3.1 in one null out of 184 tests, no rule above z 3 in both nulls (items dealt within the ring; and the row in random order as well; 20 draws); a frame from a pair of marks 4 to 7 words against 2 to 3 at random; greedy cover within the range of the nulls. · I197: Shared rule for composing words from pieces of f57v over the wheel atlas (23 relations: same item, neighbouring, same ray, same row place in another quadrant, shift along the row ±1 to ±8, one ring, whole items only, frame from a pair of marks): no (words of f66r in RemoteFox's reading and the 200 most frequent words of the book: no rule above z 3 in both nulls (items dealt anew within the ring; and the row in random order as well; 20 draws), best z 3.1 in one null out of 184 tests; frame from a pair of marks 4 to 7 words against 2 to 3 at random; greedy cover within the range of the nulls; prediction beforehand: nothing)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Shared composition rule over the wheel atlas (I197); docs/fakta/fakta.toml I197"
facts = ["I197"]
files = ["wheel_atlas_rules_run.txt"]
data_in_git = true
filled = "auto"
```

Shared composition rule over the wheel atlas (I197)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_atlas_rules_run.txt](wheel_atlas_rules_run.txt).
