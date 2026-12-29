# 2026-10-23 quarter_automaton_seeded_remotefox

```toml
name = "quarter_automaton_seeded_remotefox"
date = 2026-10-23
datum_zdroj = "git: commit 1cf09888, which added the oldest file"
family = "quarter_automaton"
what = "The centre of the wheel as an automaton over the four quarters of the row (RemoteFox, 22 Oct 2026): the state is the quarter the scribe writes from (input, output or both: open)."
question = "The centre of the wheel as an automaton over the four quarters of the row (RemoteFox, 22 Oct 2026): the state is the quarter the scribe writes from (input, output or both: open). The row is the same in every quarter except place 9: quarters 1 and 2 hold `f`, 3 and 4 hold `p`, so `f` / `p` in the text may be the visible half of the state (1-2 vs 3-4). Scope (RemoteFox, 22 Oct): only the pages f66r, f49v, f58r, f85r1, f85r2, each alone and the five together; the rest of the manuscript is not measured. A page is one hand."
measure = "not written"
null = "label permutations, the text kept: seam = within (page, word length 1-3/4-5/6+ units, gallows at the word's start or not, class of the last unit of the word before: y, n, l, r/s, other, line start) - holds the seam and the length of the word; place = within (page, first line or not, place bin, last word or not, place in the word, bench or bare) - holds the place in the line and the page. Tests 1 and 3 use place (a change of f / p beyond what the place gives); test 4 uses seam for MI and both for S. A finding = p < 0.01 (DRAWS). Control everything on the same pages first, the text of the page itself, labels rewritten (same length and shape): test 1 the gaze automaton (each line starts in 1,…"
control = "not written"
script = "scripts/archive/analysis/quarter_automaton.py"
scripts = ["scripts/archive/analysis/quarter_automaton.py"]
commit = "1cf09888"
verdict = "with reservations"
result = "I166: The center of the wheel as an automaton over four quadrants (f/p as half of the state, HMM of 4 quadrants, inscriptions as conditions of Mealy, inflow into quadrant 1): on five pages no or indistinguishable; the automaton stays an axis of the sieve (f/p (81 occurrences) indistinguishable on all pages; HMM: true wheel 7th, 8th and 11th of 20 (unit, word, line); Mealy p 0.092 (5 pages; RemoteFox's readings 0.089); gallows K/FP/T in the cell above the seam null from +12.5 (+13.0), order by line no; inflow into 1 (normalized by occupancy) manuscript 20th, 18th and 11th of 20)"
zdroj_vysledku = "docs/fakta/fakta.toml I166"
facts = ["I166"]
files = ["quarter_automaton_seeded_remotefox_run.txt"]
data_in_git = true
filled = "auto"
```

The centre of the wheel as an automaton over the four quarters of the row (RemoteFox, 22 Oct 2026): the state is the quarter the scribe writes from (input, output or both: open).

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [quarter_automaton_seeded_remotefox_run.txt](quarter_automaton_seeded_remotefox_run.txt).
