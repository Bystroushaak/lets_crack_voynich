# 2026-10-26 q_quarter_sign

```toml
name = "q_quarter_sign"
date = 2026-10-26
datum_zdroj = "git: commit 1fc59f45, which added the oldest file"
family = ""
what = "`q` as a move to the next quadrant of the row (I232)"
question = "The only `q` on the wheel (`qokar`, ring 1) stands at the start of the row's fourth quarter, right after the row's `172` (the controller's hypothesis, 26 Oct 2026): is `q` written when the beak crosses from one quarter of the row into the next? Three readouts on the manuscript, by hand, nothing built on the wheel."
measure = "(a) after `qo` the units should follow the row forward from place 1: among adjacent pairs of row letters inside a word (o l d v x k m f p t y e; r left out, it stands at two places and is often confused with s; the numbered signs have no letter), the share whose second letter stands 1 to 8 places clockwise from the first; value = that share in qo- words (after the q o) minus the share in o- words (after the o). (b) if q marks a crossing and the beak moves a fixed amount per letter (or per unit), the distances between the starts of consecutive q words in a line, in letters (units), fall on one phase mod 17: the Rayleigh R of the distances mod 17 (0 = no phase, 1 = all one phase); value = R.…"
null = "(a) the units of every word after its qo / o dealt at random inside the word (DRAWS draws); (b), (c) the words of every line dealt at random inside the line (DRAWS draws). z and excess per row."
control = "plant for (b): hand 2 with every q dropped and a q put before the word in which the running count of letters crosses a multiple of 17: R must be >= 0.5 and z >= 3. (a) and (c) have no plant: their rows can give \"holds\" or \"weak\", never \"no\". Prediction (written before the run) the plant as the control says. (a): no difference, |z| < 2 (the row's order is not visible in the words, I145 found the seam, not the order); (b): R inside the nulls, |z| < 2, in both letters and units (a step of one place per letter would make 17 the period of the whole text, and nobody has seen it); (c): -y 1.7 x as D4 says, z >= 3 in hands 2 and 3; -e under 1.2 x: the letter, not the quarter."
script = "scripts/analysis/q/q_quarter_sign.py"
scripts = ["scripts/analysis/q/q_quarter_sign.py"]
commit = "1fc59f45"
verdict = "unsupported / with reservations"
result = "unsupported. (a) after `qo` the units go forward less than after `o`: z −1.6 / −6.5 / −7.7 (power 1.00, \"no\"). (b) in letters there is no period of 17: z 1.4 / 0.6 / 0.5 (hands 2 and 3 \"no\" at power 0.98 and 0.99); plant R 0.64, z 32.4. (c) `qo-` after `-y` 1.59 / 1.68 / 1.78× (z 11.6 / 28.8 / 24.8), after `-e` 0.72 / 0.50 / 0.46× on 32 / 21 / 25 pairs: the linkage is the sound `y` (D4), not the end of a quadrant. · I232: `q` as a mark of the move to the next quadrant of the row is unsupported: after `qo` the units do not go forward along the row more than after `o` (less), the distances between `q`-words in letters have no period of 17; `qo-` after `-y` is the sound `y`, `-e` (place 16) adds nothing. ((a) z −1.6 / −6.5 / −7.7 (power 1.00); (b) R in letters z 1.4 / 0.6 / 0.5, in units 1.5 / 4.7 / 4.2 (unexplained); (c) `qo-` after `-y` 1.59 / 1.68 / 1.78× (z 11.6 / 28.8 / 24.8), after `-e` 0.72 / 0.50 / 0.46× (32 / 21 / 25 pairs))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: `q` as a move to the next quadrant of the row (I232); docs/fakta/fakta.toml I232"
facts = ["I232"]
files = ["q_quarter_sign_run.txt"]
data_in_git = true
filled = "auto"
```

`q` as a move to the next quadrant of the row (I232)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [q_quarter_sign_run.txt](q_quarter_sign_run.txt).
