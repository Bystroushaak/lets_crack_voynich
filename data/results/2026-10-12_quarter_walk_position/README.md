# 2026-10-12 quarter_walk_position

```toml
name = "quarter_walk_position"
date = 2026-10-12
datum_zdroj = "git: commit e3166345, which added the oldest file"
family = ""
what = "Does the quarter of the wheel go forward along the line?"
question = "Place or state: does the forward drift of the classes E -> EA -> A along the line (scripts/archive/analysis/quarter_walk.py) survive a null that keeps the place of every word in its line? Words are exchanged between lines of the same hand only at the same position (counted from the start, positions 1..5, the first word left out; separately from the end, positions -6..-2), 100 draws; the measure is the share of forward steps among the steps where the class changes. If the drift vanishes, the class depends on the place in the line and not on the words written before. Lines of seven words and more, hands 1, 2, 3 and all, label_pages as written, e = the glyph `e` only."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/quarter_walk_position.py"
scripts = ["scripts/archive/analysis/quarter_walk_position.py"]
commit = "e3166345"
verdict = "weakly yes"
result = "weakly yes, but it is the place in the line, not a state: of the steps where the class changes 53.4 % go forward (null 50.0 ± 0.3 %, z +11; hand 1 56 %, hand 2 52.5 %, hand 3 53 %), against the null that holds the seam z +13.5, check 92 %. With a null that holds the place in the line the tilt vanishes (z −2.0 to +0.9), the class of the word depends on its place in the line, not on the words before it."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Does the quarter of the wheel go forward along the line?"
facts = []
files = ["quarter_walk_position_run.txt"]
data_in_git = true
filled = "auto"
```

Does the quarter of the wheel go forward along the line?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [quarter_walk_position_run.txt](quarter_walk_position_run.txt).
