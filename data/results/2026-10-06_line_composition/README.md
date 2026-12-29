# 2026-10-06 line_composition

```toml
name = "line_composition"
date = 2026-10-06
datum_zdroj = "git: commit 400b0e80, which added the oldest file"
family = ""
what = "Does a line have a composition that a text shuffled within the line would leave?"
question = "Does a line have a composition that a text transposed inside the line would leave?"
measure = "Inner words of a line. Every word is given a class (the word itself, or a piece of it); the counts of the TOP commonest classes per line; their covariance over the lines minus the covariance under the null, scaled by the mean counts. The smallest eigenvalue is the most balanced mix of classes there is (-1 would be a mix whose count per line never varies), the largest the mix that goes together most (the colour of the line). z against the same of the shuffled texts. A mix is balanced when its classes take turns (vowels and consonants) and also when two classes always come together and the mix is their difference (q and u; the two halves of a word written with a space), so for the words of th…"
null = "The words permuted among the inner places of the page: the page and the lengths of the lines stay, what a line is made of goes. A second null permutes only among places whose word has the same number of glyphs: a line is filled to the margin, long words leave room for fewer, and that balance is no cipher."
control = "not written"
script = "scripts/archive/analysis/line_composition.py"
scripts = ["scripts/archive/analysis/line_composition.py"]
commit = "400b0e80"
verdict = ""
result = "A piece of a word with few classes (ending, start, second sign) does not carry a letter at any order of words in the line, in any hand: smallest eigenvalue of the manuscript −0.07 to −0.27 (from −4.6 to +1.2 deviations), planted table −0.42 to −0.69. About a table over whole words the measure does not decide: a coloured table gives −0.459 (3.7 deviations), as much as the manuscript (−0.432; 2.8). · A route over 17 positions and 4 quadrants falls; swapping by twos, by fours and the reversed line fall for a table \"letter per word\" at 45 % nulls; free shuffling of words in the line is open and the measurement does not tell it from a memoryless process. What is measured is word order; the reading of the centre as an edit of the word (step 2) is not measured by it. · F28: Composition of the line: a piece of a word with few classes (ending, start, second sign) is not balanced in the line the way letters would leave it, in any hand and at any order of words in the line; about a table over whole words the measure does not decide (smallest eigenvalue of the covariance of class counts per line over the null that swaps words between the inner places of the page (deviations), hands 2 and 3 / 1 / 2 / 3, text as written: ending −0.172 (−2.0) / −0.168 (0.4) / −0.230 (−1.9) / −0.165 (1.1); start −0.095 (−0.7) / −0.092 (0.7) / −0.146 (−1.5) / −0.074 (1.2); second sign −0.199 (−4.6) / −0.200 (−1.1) / −0.265 (−3.7) / −0.195 (−0.8); core −0.314 (−1.5) / −0.315 (−0.4) / −0.340 (−1.4) / −0.332 (0.6); whole words −0.432 (−2.8) / −0.397 (0.0) / −0.462 (−3.0) / −0.475 (−2.6), under the null guarding the word length −0.466 (−6.0) for hands 2 and 3 (a mixture of `qokain` against `chckhy`, `chey`, `…\""
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Does a line have a composition that a text shuffled within the line would leave?; remotefox/remotefox_analyza_kola_pokusy.md: Is the centre of the wheel a guide to rearranging words?; docs/fakta/fakta.toml F28"
facts = ["F28"]
files = ["line_composition_run.txt"]
data_in_git = true
filled = "auto"
```

Does a line have a composition that a text shuffled within the line would leave?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [line_composition_run.txt](line_composition_run.txt).
