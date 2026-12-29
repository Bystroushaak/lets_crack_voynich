# 2026-10-26 word_order_operations

```toml
name = "word_order_operations"
date = 2026-10-26
datum_zdroj = "git: commit f72eef44, which added the oldest file"
family = ""
what = "Where word linkage disappears (I200)"
question = "Which operation of a cipher wipes out the link word -> word (the manuscript has none: F1, F16, I171; Latin about 0.25 bits) and keeps what the manuscript has: a fixed spelling of the words, the seam (I145), the colour of the page (I112), the build of the word (slots start-end and core-end, entropy inside the word, I119) and a vocabulary of 1,650 to 2,200 types on 10,000 tokens after the start merge (core_vocabulary, M1)?"
measure = "not written"
null = "for every measure its own (above); for the texts the plain words shuffled across the whole text and then enciphered the same way (\"null text\"), and every hand with its words shuffled across the hand."
control = "written before the run, printed with the result: the base must show the link (else the measure is blind), the no-text candidates and the null must not (else the measure sees something that is not there), the page shuffle must keep the base's page colour and the null must lose it (else the shuffle is wrong)."
script = "scripts/analysis/sev/word_order_operations.py"
scripts = ["scripts/analysis/sev/word_order_operations.py"]
commit = "f72eef44"
verdict = "partly / with reservations"
result = "partly. Linkage is erased by any shuffling of words from the line up (F1 0.000 against the baseline 0.070 and the hands 0.002), so the test does not distinguish the extent of the shuffling. Transcribing the word by a state does not kill the linkage and inflates the vocabulary and the seam. No candidate from a language explains the entropy within a word (languages 3.1 to 3.4, hands 2.06 to 2.22) or the colour of the page (languages at most 0.05, hands 0.13 to 0.19): those must be carried by a mechanism. · I200: Where word linkage disappears (planted Latin with a fixed substitution and a seam; shuffling of words within a line / paragraph / page, transcribing the word by a state, mode I140, non-text): partly: linkage is erased by any shuffling from the line up; the entropy within a word and the colour of the page are explained by no candidate from a language (linkage F1 after any shuffling from the line up 0.000 (g1 0.003 to 0.005), baseline 0.070 (lowest Latin 0.007), hands 0.002; transcribing the word by a state does not kill the linkage (at most 0.162) and inflates the vocabulary and the seam (first letter by state seam 2.51 against 0.12 to 0.24); mode I140 with filler from words of the book 13 of 15 measures (word built from a construction), with filler from dealt units 5 of 15; entropy within a word languages 3.1 to 3.4 against hands 2.06 to 2.22; colour of the page languages ≤ 0.05 against 0.13 to 0.19; Italian shuffled within a page 12 of 15)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Where word linkage disappears (I200); docs/fakta/fakta.toml I200"
facts = ["I200"]
files = ["word_order_operations_run.txt"]
data_in_git = true
filled = "auto"
```

Where word linkage disappears (I200)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [word_order_operations_run.txt](word_order_operations_run.txt).
