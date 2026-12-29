# 2026-10-06 hidden_wheel

```toml
name = "hidden_wheel"
date = 2026-10-06
datum_zdroj = "git: commit bf736773, which added the oldest file"
family = ""
what = "Is the class of a word a step on a wheel whose position on the page is not?"
question = "Is a class of the word a step on a wheel whose position (the last letter written) stays hidden?"
measure = "Plug-in entropies of the stream of classes inside lines, the first and the last word of the line left out, all on the same places: I1 = H0 - H1, I2 = H1 - H2."
null = "(a) chains of the first order with the transitions of the stream and the lengths of its lines: what I2 the plug-in shows when nothing of the second order is there; the excess of the text over them is the measure. (b) The words of every line in random order: the same excess when only the make-up of the line is left (the colour of the line, the echo), no order."
control = "not written"
script = "scripts/archive/analysis/hidden_wheel.py"
scripts = ["scripts/archive/analysis/hidden_wheel.py"]
commit = "bf736773"
verdict = ""
result = "it fell reliably for a wheel over one feature of the word; a wheel with more than about half random places and a wheel over arbitrary classes of whole words the test does not see. The manuscript has +0.003 to +0.052 bit over first-order chains, but the same lines with shuffled words +0.003 to +0.040: the excess is made by the composition of the line, not the order. A planted wheel gives +0.19 to +0.40 bit and against shuffled lines +0.18 to +0.39, the manuscript at most +0.015; with 60 % random places at most +0.035. · F22: Second-order information in streams of word classes is made by the composition of the line, not the order: a hidden wheel over one feature of the word is not in the text (H(class | one before) − H(class | two before) over first-order chains, inside lines without the edge words, six streams (ending, merged endings, core, start, last and first sign) × five forms of the text × hands 1 to 3: manuscript +0.003 to +0.052 bit, the same lines with words in random order +0.003 to +0.040; difference in the text as written at most 0.008, in the cleaned at most 0.015, after the careful and free cut on average 0.008 and 0.010 (at most 0.023; it is made by the cut))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Is the class of a word a step on a wheel whose position on the page is not?; docs/fakta/fakta.toml F22"
facts = ["F22"]
files = ["hidden_wheel_run.txt", "hidden_wheel_run_first.txt"]
data_in_git = true
filled = "auto"
```

Is the class of a word a step on a wheel whose position on the page is not?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [hidden_wheel_run.txt](hidden_wheel_run.txt), [hidden_wheel_run_first.txt](hidden_wheel_run_first.txt).
