# 2026-10-07 ending_given_state

```toml
name = "ending_given_state"
date = 2026-10-07
datum_zdroj = "git: commit 70fb9844, which added the oldest file"
family = ""
what = "Is the ending of a word given by the remainder of the word and the state?"
question = "Is the ending of a word given by the rest of the word, and does the word before add to it?"
measure = "As start_given_state.py, with the ending (word_parts, one of 16 or none) in the place of the start and the word without its ending (start and core) in the place of the rest: the share of endings guessed right on lines not learned from, (a) as the commonest ending, (b) by the last glyph of the word before, (c) by the word without its ending, (d) by both."
null = "not written"
control = "not written"
script = "scripts/archive/analysis/ending_given_state.py"
scripts = ["scripts/archive/analysis/ending_given_state.py"]
commit = "70fb9844"
verdict = ""
result = "The ending is determined neither by the remainder of the word nor by the end of the preceding word: from a word without an ending a third can be guessed (hands 2 and 3 35.3 %, hand 1 40.3 %; plain guessing 14.4 and 18.4 %), with the end of the preceding word 33.7 % against 33.5 % for those dealt anew, so nothing. The start can be guessed from the remainder in 63 %, the ending in 35 %. · I56: The ending of a word is determined neither by the remainder of the word nor by the end of the preceding word (share of correctly guessed endings on lines it was not trained on: most frequent / by the word without an ending / plus the last sign of the preceding word. Hands 2 and 3, as written 14.4 / 35.3 / 33.7 %; cleaned 35.2 → 33.6, careful cut 40.7 → 40.0, free cut 41.1 → 41.3, separate words 37.3 → 35.9, bucket 36.3 → 34.6 %. Hand 1: 18.4 / 40.3 / 38.3 %; the others 40.3 → 38.5, 44.6 → 43.2, 42.5 → 41.5, 42.2 → 40.5, 40.5 → 38.5 %)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the ending of a word given by the remainder of the word and the state?; docs/fakta/fakta.toml I56"
facts = ["I56"]
files = ["ending_given_state_run.txt"]
data_in_git = true
filled = "auto"
```

Is the ending of a word given by the remainder of the word and the state?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [ending_given_state_run.txt](ending_given_state_run.txt).
