# 2026-10-07 state_line_cycle

```toml
name = "state_line_cycle"
date = 2026-10-07
datum_zdroj = "git: commit 00c2a16c, which added the oldest file"
family = ""
what = "Is there a schedule of settings by lines in the text?"
question = "Is there a schedule of settings by the line: does the number of the line, in a cycle, change what follows?"
measure = "That of state_kinds.py, with the place of the line in a cycle in the role of the sheet: the number of the line on its page modulo CYCLES. Three views: the cycle itself as the state (does it tell of the next word once the word is known), and the seam and the start of the line inside the strata of the cycle. Against the same lines with their inner words in random order."
null = "The lines of every page given numbers in a random order (RANDOM times, cycle of six): what a cycle with no meaning gives."
control = "not written"
script = "scripts/archive/analysis/state_line_cycle.py"
scripts = ["scripts/archive/analysis/state_line_cycle.py"]
commit = "00c2a16c"
verdict = ""
result = "For hands 2 and 3 there is no schedule in which the place of a line in a cycle of 2 to 7 by itself changes the whole table: manuscript at most +2.3 deviations, planted table +13.4 (without nulls +11.3 to +13.4, with a quarter of nulls +3.0 to +7.7). A cycle with the seam at once falls weakly (+2.4 to +4.5 without nulls), a cycle of two −0.8 to +0.6. For hand 1 the test has no power; a cycle of three comes out above random numberings (+2.5 to +3.8, sixty random ones at most +2.4 to +3.1), but the position on the page cannot be excluded (a third of the page +2.2 and +1.9). A trace, not a finding. · I51: A schedule of settings by lines, in which the place in a cycle by itself changes the whole table, is not there for hands 2 and 3 (a cycle with the seam at once falls weakly, with a quarter of nulls the test does not tell it apart); for hand 1 a trace of a cycle of three, which the test does not decide (line number on the page modulo 2 to 7 as a state, hands 2 and 3, five forms: −0.8 to +2.3 deviations (length 6: +1.2 / +0.8 / −0.8 / +0.3 / +0.6; length 2: −0.8 to +0.6); 8 random numberings −1.6 to +3.0; seam inside a cycle −0.9 to +4.0, first sign of the line inside a cycle −1.8 to +0.9. Hand 1, length 3: +2.5 / +2.9 / +3.3 / +2.5 / +3.8, random numberings at most +2.1 / +1.3 / +1.6 / +2.4 / +1.4; length 6 +1.4 to +3.5, length 7 +1.1 to +3.3)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is there a schedule of settings by lines in the text?; docs/fakta/fakta.toml I51"
facts = ["I51"]
files = ["state_line_cycle_run.txt"]
data_in_git = true
filled = "auto"
```

Is there a schedule of settings by lines in the text?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [state_line_cycle_run.txt](state_line_cycle_run.txt).
