# 2026-10-10 line_setting

```toml
name = "line_setting"
date = 2026-10-10
datum_zdroj = "git: commit b2666a2e, which added the oldest file"
family = ""
what = "Is there a line setting in the text that is written nowhere?"
question = "Is there a setting of the device that changes with every line and is written nowhere?"
measure = "Inner words of a line (the first and the last left out). For two places i < j of one line: how often the two words agree in a feature, against how often the word at place i agrees with the word at the same place j of another line of the same page (\"other lines\"), and of the line just above or below (\"next line\"). The places are the same on both sides, so what the place in the line does to a word cancels. By the distance j - i, from 1 to REACH; \"far\" is FAR and more, where the echo of a core (FAKTA F6) has died out. A setting of the line lifts the agreement inside the line by the same amount at every distance; an echo lifts it next to the word and fades. A text that changes slowly down the p…"
null = "The words of every place dealt anew among the lines of the page that have that place (SHUFFLES times): the page, the place and the pairs of the seam stay, the line a word stands in goes. z is the difference from the mean of the dealt texts in their standard deviations."
control = "not written"
script = "scripts/archive/analysis/line_setting.py"
scripts = ["scripts/archive/analysis/line_setting.py"]
commit = "b2666a2e"
verdict = ""
result = "For hands 2 and 3 a setting of its own for every line, which would govern half of the words and more, falls: a word does not agree with its own line more than with a neighbouring one (−2.4 to +1.5 deviations), a planted setting in half of the words gives +10.3 to +17.0 at the start and +6.9 to +10.2 at the first sign. A seam set per line is not there. A quarter of the words the test does not see. For hand 1 there is a trace at the word starts +1.6 to +2.1; hand 5 (78 lines) +0.6 and −0.4 against +6 to +9."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is there a line setting in the text that is written nowhere?"
facts = []
files = ["line_setting_run.txt"]
data_in_git = true
filled = "auto"
```

Is there a line setting in the text that is written nowhere?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [line_setting_run.txt](line_setting_run.txt).
