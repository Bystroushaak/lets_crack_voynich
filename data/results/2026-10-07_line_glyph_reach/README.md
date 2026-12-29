# 2026-10-07 line_glyph_reach

```toml
name = "line_glyph_reach"
date = 2026-10-07
datum_zdroj = "git: commit e555ee79, which added the oldest file"
family = ""
what = "Does the first sign of a line reach over the whole line, or only to the neighbouring word?"
question = "Does the first glyph of a line reach across the line, or only to the word next to it?"
measure = "That of parts_given_states.py for the start of the word and the state \"first glyph of the line\": the share guessed right with the state minus the same with the starts dealt anew (DEALS times), in points; the spread of the dealt ones, and how many of them come as high. Three nulls: page the starts dealt anew inside the page (as in I57), all words but the first; page, place inside the page and the place of the word in the line, for the second word alone, the third alone, and the fourth and further. The first run of this script dealt the starts over all places and picked the place afterwards, which is no fair null: the second word has starts of its own (review of 7 Oct 2026); page, seam inside…"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/line_glyph_reach.py"
scripts = ["scripts/archive/analysis/line_glyph_reach.py"]
commit = "e555ee79"
verdict = "open / with reservations"
result = "open. For hand 1 the trace of the first sign of the line over all words of the line is outside chance (+0.5 to +0.9 point, 2.4 to 3.2 deviations, none of the forty deals that high, in all five forms) and the seam explains it only in part (with the last sign of the preceding word held +0.15 to +0.54 remains, in four forms of five still outside chance). It is about as large as a planted rule of the line in a quarter of the words (+0.27 and +0.89). Where in the line it sits cannot be said (second word −0.4 to +0.3). For hands 2 and 3 nothing (−0.5 to +0.1). The earlier conclusion \"it sits on the second word, it is a chain over the first word\" is withdrawn. · I59: The first sign of a line and the starts of the words of the line: for hand 1 open, for hands 2 and 3 nothing; the first conclusion \"chain over the first word\" withdrawn (start of a word guessed with the state \"first sign of the line\", points above the starts dealt anew (40 deals), five forms. Hand 1, page held: +0.65 / +0.51 / +0.68 / +0.72 / +0.94 (2.4 to 3.2 deviations; none of 40 that high); page and the last sign of the preceding word held: +0.42 / +0.37 / +0.43 / +0.15 / +0.54 (equally high 0 / 0 / 3 / 10 / 0). By places, page and place held: second word +0.08 / +0.29 / +0.06 / +0.09 / −0.41; fourth and further +0.02 / +0.28 / −0.16 / +0.51 / −0.02. Hands 2 and 3: −0.06 / −0.11 / −0.42 / −0.53 / +0.09)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Does the first sign of a line reach over the whole line, or only to the neighbouring word?; docs/fakta/fakta.toml I59"
facts = ["I59"]
files = ["line_glyph_reach_run.txt", "line_glyph_reach_run_first.txt"]
data_in_git = true
filled = "auto"
```

Does the first sign of a line reach over the whole line, or only to the neighbouring word?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [line_glyph_reach_run.txt](line_glyph_reach_run.txt), [line_glyph_reach_run_first.txt](line_glyph_reach_run_first.txt).
