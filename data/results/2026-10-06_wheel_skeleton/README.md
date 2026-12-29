# 2026-10-06 wheel_skeleton

```toml
name = "wheel_skeleton"
date = 2026-10-06
datum_zdroj = "git: commit bf736773, which added the oldest file"
family = ""
what = "Does the wheel say which signs are letters? (skeletons of words from the signs of the wheel and from the rest)"
question = "Does the wheel on f57v say which glyphs are the letters? Words reduced to the signs of the wheel, and to the rest."
measure = "The tie of the TOP commonest reduced types to the reduced type at distance 1, 2, 3 inside the line: excess of G over the null, thousandths of a bit per occurrence (type_neighbours.py). The null permutes WHOLE words among places with the same first and last glyph inside the paragraph, then reduces."
null = "not written"
control = "not written"
script = "scripts/archive/analysis/wheel_skeleton.py"
scripts = ["scripts/archive/analysis/wheel_skeleton.py"]
commit = "bf736773"
verdict = ""
result = "it fell reliably for both forms of \"the skeleton is the letter, the remainder filler\". Where the skeleton carries the letter, the linkage after reduction jumps (for hands 2 and 3 from 42 to 76 to 125 to 168 thousandths of a bit per occurrence, 63 to 199 deviations); in the manuscript the reduction lowers it: whole words 37.3, skeleton from the signs of the wheel 23.5, without `o` and `y` 15.8, gallows 5.6, signs outside the wheel 11.4, their counts 5.6. For hand 1 and after the careful cut the same. It says nothing about other readings of the wheel. · I35: Skeletons of words from the signs of the wheel of f57v and from the signs outside the wheel do not carry speech order: reduction to a skeleton lowers the linkage to the next word (linkage of the 150 most frequent reduced forms to the next, thousandths of a bit per occurrence, the null holds the seam of whole words inside the paragraph. Hands 2 and 3: whole words 37.3; signs of the wheel 23.5; without `o` and `y` 15.8; gallows only 5.6; signs outside the wheel 11.4; their counts 5.6. Hand 1: 19.4 → 14.6 / 3.1 / 3.1 / 9.7 / 6.4. After the careful cut 40.7 → 23.7 / 13.5 / 3.9 / 13.5 / 5.2)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Does the wheel say which signs are letters? (skeletons of words from the signs of the wheel and from the rest); docs/fakta/fakta.toml I35"
facts = ["I35"]
files = ["wheel_skeleton_run.txt"]
data_in_git = true
filled = "auto"
```

Does the wheel say which signs are letters? (skeletons of words from the signs of the wheel and from the rest)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_skeleton_run.txt](wheel_skeleton_run.txt).
