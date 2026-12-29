# 2026-10-26 core_vocabulary

```toml
name = "core_vocabulary"
date = 2026-10-26
datum_zdroj = "git: commit 2187a3bc, which added the oldest file"
family = ""
what = "Core vocabulary without the seam (I196)"
question = "Take out of the manuscript what the seam carries (the start of a word chosen by the end of the word before), merge such variants into one core word, and see whether the vocabulary of the cores looks like Latin words (a fixed substitution per word: a code book or nomenclator), like Latin syllables (a syllabic substitution), or like neither (the seam carries more than the frame)."
measure = "not written"
null = "(1) the text with its words shuffled inside their lines: the seam is gone, the test must merge nothing. (2) the units of the cores shuffled across the text and cut again into the same lengths: where a vocabulary of random strings with the manuscript's units falls."
control = "(planted, in the shape of the manuscript: on the lines of hand 2) every Latin text of data/period (its first 10000 words or syllables, at least 4000), enciphered by a fixed substitution (each letter of the text one unit of the manuscript's commonest units, a random bijection per text) as words (plant W) or as syllables, one syllable a token (plant S); every token gets a start of the seam table in front of it (the empty start included), chosen by the last unit of the token before from the manuscript's own table P(start | last unit) (hands 1 to 3; the plant's last units take the manuscript's rows by rank of frequency, its commonest last unit the row of -y and so on, line starts the row of the…"
script = "scripts/core_vocabulary.py"
scripts = ["scripts/core_vocabulary.py"]
commit = "2187a3bc"
verdict = "weak / with reservations"
result = "weak; a vocabulary the size of that of a language with fewer forms than Latin; Latin word for word no, syllables no. After subtracting the margin rules the manuscript has at M1 1,646 to 2,217 types per 10,000 words, planted Latin 3,549 to 4,253, syllables 540 to 870. The margin rules make about 17 % of the types (M2), the upper bound about 30 % (M3); hand 2: 2,026 → 1,681 → 1,412. `d-` is an alternation of `sh`/`ch` and `daiin`/`aiin` after the seam, not a prefix. · I196: Core vocabulary without the seam (beginnings from the column of the seam table merged only where the word ending before chooses them): a vocabulary the size of that of a language with fewer forms than Latin; Latin no, syllables no; weak (manuscript at M1 1,646 to 2,217 types per 10,000 words, planted Latin under a fixed substitution with the seam by rule 3,549 to 4,253, syllables 540 to 870; median of the robust one of k clouds of plants at M1 (words W / syllables S): hand 1 1.32 / 2.80, hand 2 1.99 / 2.09, hand 3 1.48 / 2.27, five pages 0.87 / 2.80; against 634 other texts 9 of 10 measures (z 0.13 to 0.40); the margin rules make ~17 % of types (M2), the upper bound ~30 % (M3), hand 2 2,026 → 1,681 → 1,412; `d-` = alternation `sh`/`ch` (41 to 49 % merging) and `daiin`/`aiin` after the seam (38 to 42 %), the rest 10 to 19 % (`dy`, `dol`, `dor`); the seam is a rule at `d`, `o`, `s`, elsewhere table noise (beginning in total 0.036 bit))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Core vocabulary without the seam (I196); docs/fakta/fakta.toml I196"
facts = ["I196"]
files = ["core_vocabulary_run.txt"]
data_in_git = true
filled = "auto"
```

Core vocabulary without the seam (I196)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [core_vocabulary_run.txt](core_vocabulary_run.txt).
