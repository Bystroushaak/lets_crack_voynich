# 2026-10-07 state_groups

```toml
name = "state_groups"
date = 2026-10-07
datum_zdroj = "git: commit 00c2a16c, which added the oldest file"
family = ""
what = "Is the wheel of the page some simple division of pages?"
question = "Is there a wheel set by the page: a simple grouping of pages inside which the state changes what follows?"
measure = "That of state_kinds.py, with the group of the page in place of the sheet: what the last glyph of the word before (and the first glyph of the line) tells of the next word once the word is known, inside the strata made of the group and the word; and the group itself as the state (the kind \"sheet\" of the output: does the group of the page tell of the next word once the word is known). Against the same lines with their inner words in random order; the number is the difference in spreads of the scrambled."
null = "RANDOM groupings of the sheets into four groups: what a grouping with no meaning gives. A grouping tried counts only if it stands out of these."
control = "not written"
script = "scripts/archive/analysis/state_groups.py"
scripts = ["scripts/archive/analysis/state_groups.py"]
commit = "00c2a16c"
verdict = "fails weakly"
result = "falls weakly. For hands 2 and 3 none of the divisions tried (page by twos and fours, recto and verso, sheet by twos and fours, gathering, kind of page, hand, sheet) stands out above 16 random divisions into four groups (manuscript up to +1.7, random −1.6 to +1.9); a wheel of four positions that would change the whole table thereby falls. Power check: without nulls the test recognizes a wheel of five and nine positions; for nineteen sheets (+2.2 to +3.7), a wheel with a part of the text and hand 1 it has no power. · I50: The wheel of the page as a simple division of pages into groups for hands 2 and 3 does not stand out above random divisions (seam inside a group, hands 2 and 3, text as written / cleaned: page by twos −0.2 / +0.3, by fours +0.3 / +0.5, recto and verso +0.9 / +0.6, sheet by twos +0.3 / +0.9, by fours +1.7 / +0.8, gathering +0.4 / +0.4, kind of page +0.3 / +0.2, hand +1.0 / +1.4, sheet +0.3 / −0.3 deviations; 16 random divisions of sheets into four −1.6 to +1.9 (centre +0.6); after cuts +0.7 to +4.6 for all divisions, random in separate words +0.9 to +6.3; first sign of the line inside a group −1.6 to +1.9)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the wheel of the page some simple division of pages?; docs/fakta/fakta.toml I50"
facts = ["I50"]
files = ["state_groups_run.txt"]
data_in_git = true
filled = "auto"
```

Is the wheel of the page some simple division of pages?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [state_groups_run.txt](state_groups_run.txt).
