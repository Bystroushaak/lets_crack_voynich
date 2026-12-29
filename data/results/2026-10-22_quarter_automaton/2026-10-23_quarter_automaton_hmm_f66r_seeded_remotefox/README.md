# 2026-10-23 quarter_automaton_hmm_f66r_seeded_remotefox

```toml
name = "quarter_automaton_hmm_f66r_seeded_remotefox"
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
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["quarter_automaton_hmm_f66r_seeded_remotefox_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

The centre of the wheel as an automaton over the four quarters of the row (RemoteFox, 22 Oct 2026): the state is the quarter the scribe writes from (input, output or both: open).

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [quarter_automaton_hmm_f66r_seeded_remotefox_run.txt](quarter_automaton_hmm_f66r_seeded_remotefox_run.txt).
