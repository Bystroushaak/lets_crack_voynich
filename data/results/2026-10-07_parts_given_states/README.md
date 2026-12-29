# 2026-10-07 parts_given_states

```toml
name = "parts_given_states"
date = 2026-10-07
datum_zdroj = "git: commit 66c65098, which added the oldest file"
family = ""
what = "Which state says something about the start and the ending of a word?"
question = "Which state tells of the start and of the ending of a word, beyond the word itself?"
measure = "A part of the word (its start, or its ending; word_parts) is guessed on lines not learned from (every other line, both ways) as the commonest one seen in the learned lines with that rest of the word in that state; where that was not seen, with that rest; where the rest was not seen, the commonest at all. The share guessed right, next to the same share when the parts are dealt anew among the words with the same rest (DEALS times): what the state seems to add by the thinness of the counts alone. The difference is what the state tells. It is not a gain of the guess: with a state of many values (the page) the guess is no better than by the rest alone, and the number says that the state carries…"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/parts_given_states.py"
scripts = ["scripts/archive/analysis/parts_given_states.py"]
commit = "66c65098"
verdict = ""
result = "The preceding word says something about the start of a word (hands 2 and 3 +7.2 points, with the page held +5.3), the page about the ending (+3.9 to +4.5); for the start the difference between pages is made mainly by the hand and the section (the hand alone +2.2). The first sign of the line (−0.5 to +0.6) and the place in the line for hands 2 and 3 say nothing; for hand 1 the first sign of the line has a weak trace for starts +0.5 to +1.1 even with the page held. The state with the word does not carry further than one word (start of the preceding word +1). Planted check: the measure does not see a rule in a tenth of the words, in a half clearly (+9.1 / +18.7), so \"nothing\" means that the state does not govern a quarter of the words or more. · I57: Of the states readable from the text the preceding word says something about the start of a word, the page about the ending; the first sign of the line nothing for hands 2 and 3, a weak trace for hand 1 (difference of guessing a part of a word with the state against the same guessing on text with the parts dealt anew, in points (it is not a gain of guessing: with the page it guesses 63.6 → 63.7 % and 35.8 → 33.9 %); hands 2 and 3, as written, start / ending: last sign of the preceding word +7.2 / −0.3; ending of the preceding word +7.1 / +0.4; start of the preceding word +1.1 / +0.4; place in the line +0.3 / +0.1; first sign of the line +0.6 / +0.2; recto or verso +0.2 / +0.4; page +3.5 / +3.9; sheet +3.2 / +1.7; gathering +3.3 / +1.2. Hand 1: last sign +2.9 / +0.4; first sign of the line +0.8 / +0.9; page +1.1 / +3.1. First sign of the line over five forms and both groups of hands −0.3 to +0.9. Hand as a state (hands 2 and 3) for the start +2.2 / +2.0 / +2.0 / +2.1 / +2.3. With parts dealt only inside a page (holds the obl…"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Which state says something about the start and the ending of a word?; docs/fakta/fakta.toml I57"
facts = ["I57"]
files = ["parts_given_states_run.txt"]
data_in_git = true
filled = "auto"
```

Which state says something about the start and the ending of a word?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [parts_given_states_run.txt](parts_given_states_run.txt).
