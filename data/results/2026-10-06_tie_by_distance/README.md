# 2026-10-06 tie_by_distance

```toml
name = "tie_by_distance"
date = 2026-10-06
datum_zdroj = "git: commit bf736773, which added the oldest file"
family = ""
what = "Is the order of words in a line anything more than the seam?"
question = "Are the words of a line written in another order than they were composed? The tie of words by distance, seam out."
measure = "The tie of the TOP commonest types to the word at distance d inside the line, per pair: excess of G over the null divided by the number of pairs, thousandths of a bit (type_neighbours.py). Only the inner words of a line are taken (the first and the last word left out): the two ends of a line have words of their own, and pairs of them look like a tie that grows with distance. The order is what the true line has above the same line with its inner words in random order (SCRAMBLES times): what a line is made of is in both, the order only in the first."
null = "seam whole words permuted among places with the same first and last glyph inside the paragraph shape the same inside the page with the frame of the word and its number of e kept: what the word itself adds to its shape"
control = "Language: a Latin and an Italian text, word for word, laid into the lines of the manuscript. Table: a Latin text one letter per word with the types of the manuscript (table_cipher_bench), in order with 0, 30, 50 and 70 % of null words, swapped in twos (2 1 4 3) and in fours (3 4 1 2); and the same table laid into the lines of hand 1 and of hand 3 apart, to show what the measure sees in each of them."
script = "scripts/archive/analysis/tie_by_distance.py"
scripts = ["scripts/archive/analysis/tie_by_distance.py"]
commit = "bf736773"
verdict = ""
result = "beyond the seam the order of the inner words of a line carries little and for every hand something different; a fixed rearrangement up to a distance of 24 words is not in the text; free shuffling of words in a line cannot be excluded and the old objection against it (E7) does not hold. Hand 3: the order is below the resolution of the test (7.6 thousandths of a bit, 0.7 deviations; after fifty shufflings 0.9). Hand 2: the same linkage for the neighbour and for the word one further (29.8 and 33.8; 3.6 and 2.5 deviations after the recount), it is a repetition of the type `chedy qokain chedy` (F6). Hand 1: about 20 thousandths of a bit only for the neighbour (2.2 deviations). · A route over 17 positions and 4 quadrants falls; swapping by twos, by fours and the reversed line fall for a table \"letter per word\" at 45 % nulls; free shuffling of words in the line is open and the measurement does not tell it from a memoryless process. What is measured is word order; the reading of the centre as an edit of the word (step 2) is not measured by it. · F25: Beyond the seam the order of the inner words of a line carries little: hand 3 below the resolution of the test, hand 2 the same for the neighbour and for the word one further (repetition), hand 1 about 20 thousandths of a bit only for the neighbour (linkage of the 150 most frequent forms to the word 1 / 2 / 3 places further, thousandths of a bit per pair, only inner words of the line, the null holds the seam inside the paragraph; in brackets the difference against the same lines shuffled, in deviations. Hands 2 and 3: 20.8 / 15.7 / 4.1 (5.3 / 1.9 / −0.4); hand 2: 29.8 / 33.8 / 5.5 (3.1 / 2.7 / −1.0); hand 3: 7.6 / 10.2 / 2.9 (0.7 / 0.9 / −0.2); hand 1: 18.1 / 2.6 / −0.9 (2.0 / −0.8 / −0.2), in five forms of the text for the neighbour 18.1 to 23.4 (2.0 to 3.6). With fifty shufflings instead of ten: hands 2 and 3 21.8 / 17.0…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Is the order of words in a line anything more than the seam?; remotefox/remotefox_analyza_kola_pokusy.md: Is the centre of the wheel a guide to rearranging words?; docs/fakta/fakta.toml F25"
facts = ["F25"]
files = ["tie_by_distance_run.txt", "tie_by_distance_run_first.txt"]
data_in_git = true
filled = "auto"
```

Is the order of words in a line anything more than the seam?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [tie_by_distance_run.txt](tie_by_distance_run.txt), [tie_by_distance_run_first.txt](tie_by_distance_run_first.txt).
