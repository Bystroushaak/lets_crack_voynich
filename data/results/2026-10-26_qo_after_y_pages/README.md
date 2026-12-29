# 2026-10-26 qo_after_y_pages

```toml
name = "qo_after_y_pages"
date = 2026-10-26
datum_zdroj = "git: commit ac376d20, which added the oldest file"
family = ""
what = "Linkage of the end `y` and the start `qo` across pages (I234)"
question = "qo- follows a word ending in -y 1.6 to 1.8 times as often as it follows any word (D4, q_quarter_sign (c), the same in all three hands). RemoteFox (26 Oct 2026): \"that tells you something about the configuration\", and the only q of the wheel is `qokar` (ring 1, 222 to 231 degrees), with `sheky` of ring 4 right under it on the same ray, so in the wheel's drawn position -y -> qo is a step from ring 4 to ring 1 on one ray (f76r.3: shky -> qotedy). If the bond is a trace of the turn of ring 4 against ring 1, it changes with the page (the wheel is set per page): does the bond's strength vary over the pages of a hand more than sampling alone would make it?"
measure = "per page: pairs of adjacent words inside a line; n_y = pairs whose first word ends in y; k = those whose second word begins qo; base = the share of second words beginning qo among all the page's pairs; ratio = (k / n_y) / base. For the hand: R = the ratio over all its pairs; value = sum over pages of n_y x (ratio - R)^2 / sum n_y, the spread of the pages' ratios weighted by their pairs. Beside, the same over blocks of consecutive pages of the hand with at least BLOCK pairs on -y, and f66r by its paper blocks (n given)."
null = "the bond the same on every page: k ~ Binomial(n_y, min(1, R x base)) per page (DRAWS draws), the spread under sampling alone: z. Beside, the words dealt inside every page (the bond gone): the ratio per hand."
control = "plant: hand 2 with the words of every second page dealt inside the page (the bond gone there, kept elsewhere): its spread above the sampling null with z >= 3. Prediction (written before the run) the plant as the control says. Hands 2 and 3: the spread inside the sampling null (|z| < 2): the bond is a property of the writing (-y and qo- are the seam's commonest pair) and not of the page's setting; hand 1 fewer qo words, the same. f66r: too few pairs for a word."
script = "scripts/analysis/q/qo_after_y_pages.py"
scripts = ["scripts/analysis/q/qo_after_y_pages.py"]
commit = "ac376d20"
verdict = "weak / with reservations"
result = "weak; the linkage is the same across pages within sampling, but the check failed. Ratio of the hand 1.58 / 1.68 / 1.78×; page spread z −2.2 / −0.46 / −0.28 (105 / 46 / 31 pages, 2,666 / 4,732 / 4,293 pairs on `-y`); after dealing the words within pages the ratio 1.06 / 1.00 / 1.01. Plant z 0.98 (threshold 3): the test does not see even a linkage switched off on half of the pages. · I234: The linkage `-y` → `qo-` is the same across pages within sampling (weak: the check failed). (ratio of the hand 1.58 / 1.68 / 1.78×; page spread z −2.2 / −0.46 / −0.28 (105 / 46 / 31 pages, 2,666 / 4,732 / 4,293 pairs on `-y`); plant (half of the pages without linkage) z 0.98)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Linkage of the end `y` and the start `qo` across pages (I234); docs/fakta/fakta.toml I234"
facts = ["I234"]
files = ["qo_after_y_pages_run.txt"]
data_in_git = true
filled = "auto"
```

Linkage of the end `y` and the start `qo` across pages (I234)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [qo_after_y_pages_run.txt](qo_after_y_pages_run.txt).
