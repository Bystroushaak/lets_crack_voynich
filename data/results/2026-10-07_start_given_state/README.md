# 2026-10-07 start_given_state

```toml
name = "start_given_state"
date = 2026-10-07
datum_zdroj = "git: commit 8879df1f, which added the oldest file"
family = ""
what = "Is the start of a word fully given by the end of the preceding word and the remainder of the word?"
question = "Is the start of a word fully given by the end of the word before and the rest of the word?"
measure = "Neighbouring words inside a line. Every word is its start (word_parts: qo, o, q, d, y, s, or none) and its rest. The start is guessed on the lines not learned from (every other line; both ways, the mean) as the commonest start seen in the learned lines: (a) at all, (b) after that last glyph of the word before, (c) with that rest, (d) with that rest after that last glyph; where (d) was not seen, the guess of (c), and where the rest was not seen, the guess of (b). The share guessed right. If the start is the state put on the unit, (d) is near what a rule gives; if it is a part of the word, (d) adds little to (c)."
null = "not written"
control = "not written"
script = "scripts/archive/analysis/start_given_state.py"
scripts = ["scripts/archive/analysis/start_given_state.py"]
commit = "8879df1f"
verdict = "no"
result = "no. The start is not fully given: hands 2 and 3 guess the start from the remainder of the word at 62.7 %, with the end of the preceding word at 68.7 %, against text without linkage 61.2 % (manuscript +7.5 points; planted full rule 94.0 %). Hand 1: 68.5 → 68.8 % against 67.3 % without linkage, the linkage is weaker, but it is there (+2 to +6 points by the form of the text, I57). The remainder of the word alone says more about the start. · I55: The start of a word is not fully given by the end of the preceding word and the remainder of the word; for hands 2 and 3 the end of the preceding word decides in part, for hand 1 more weakly (+2 to +6 points above text with parts dealt anew against +7 to +15; I57) (share of correctly guessed starts (`word_parts`) on lines it was not trained on: most frequent start / by the remainder / by the remainder and the last sign of the preceding word. Hands 2 and 3, as written 47.5 / 62.7 / 68.7 %; cleaned 62.6 → 68.6, careful cut 62.6 → 72.2, free cut 60.4 → 71.4, separate words 63.1 → 70.3, bucket 64.0 → 69.7 %. Hand 1: 53.5 / 68.5 / 68.8 %; other forms 68.3 → 68.5, 69.8 → 72.1, 69.2 → 70.0, 70.8 → 70.7, 67.5 → 67.0 %)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the start of a word fully given by the end of the preceding word and the remainder of the word?; docs/fakta/fakta.toml I55"
facts = ["I55"]
files = ["start_given_state_run.txt"]
data_in_git = true
filled = "auto"
```

Is the start of a word fully given by the end of the preceding word and the remainder of the word?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [start_given_state_run.txt](start_given_state_run.txt).
