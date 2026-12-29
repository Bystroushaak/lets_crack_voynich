# 2026-10-06 shape_or_word

```toml
name = "shape_or_word"
date = 2026-10-06
datum_zdroj = "git: commit bf736773, which added the oldest file"
family = ""
what = "Does any piece of a word carry the linkage of neighbouring words?"
question = "Is the tie of neighbouring words carried by the shape of the word, or by the word itself?"
measure = "The tie of the TOP commonest shapes to the shape of the next word inside the line: excess of G over the null, thousandths of a bit per occurrence (type_neighbours.py). Null: whole words permuted among places with the same first and last glyph inside the page; shapes are taken after that."
null = "not written"
control = "not written"
script = "scripts/archive/analysis/shape_or_word.py"
scripts = ["scripts/archive/analysis/shape_or_word.py"]
commit = "bf736773"
verdict = "weak / with reservations"
result = "weak only after a recount that the review demanded. For hands 2 and 3 none of the twelve decidable pieces and shapes behaves as a carrier that has at most a quarter of null words; with half nulls and in the lines of hand 1 the experiment does not decide. The linkage of whole words 66.5 thousandths of a bit drops after merging into a frame with the count of `e` to 46.8, into the ending to 33.9 (share 0.70 / 0.67 / 0.51), whereas for a table written over the shape it grows (share 1.3 to 3.4). A carrier with a quarter of nulls has a share above one for all nine pieces, the manuscript 0.09 to 0.74. The word without start for hand 1 was decided by the cracker: nothing (F29). · F24: For hands 2 and 3 no piece of a word behaves as a carrier of a letter with at most a quarter of null words: after merging words into a piece the linkage to the next word drops, for a carrier it grows. With half nulls and for hand 1 the experiment does not decide (share of the linkage of a piece in the linkage of whole words, the null holds the seam inside the page; hands 2 and 3 / hand 1 / careful cut: frame with the count of `e` 0.70 / 0.84 / 0.83; frame 0.67 / 0.66 / 0.77; ending with edge signs 0.51 / 0.44 / 0.66; core 0.43 / 0.44 / 0.32; ending 0.23 / 0.16 / 0.21; core with ending 0.74 / 0.95 / 0.79; start with core 0.65 / 0.62 / 0.50; start with ending 0.43 / 0.25 / 0.57; core without `e` 0.43 / 0.72 / 0.35; gallows with the count of `e` 0.33 / 0.28 / 0.23; second sign 0.21 / 0.24 / 0.29; length 0.09 / 0.05 / 0.08)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Does any piece of a word carry the linkage of neighbouring words?; docs/fakta/fakta.toml F24"
facts = ["F24"]
files = ["shape_or_word_run.txt"]
data_in_git = true
filled = "auto"
```

Does any piece of a word carry the linkage of neighbouring words?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [shape_or_word_run.txt](shape_or_word_run.txt).
