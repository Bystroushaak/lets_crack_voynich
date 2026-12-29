# 2026-10-26 e_state_mark

```toml
name = "e_state_mark"
date = 2026-10-26
datum_zdroj = "git: commit 4f17fa87, which added the oldest file"
family = ""
what = "Is the number of e in a word a property of the page EVERYWHERE in the word, or only at the high sign?"
question = "Is the number of e in a word a property of the page EVERYWHERE in the word, or only at the high sign?"
measure = "plug-in I(number of e; page | key) in bits (page_e_given_skeleton.conditional_mi), only keys with >= 2 values and >= 2 pages in the hand; the number of e capped at 4 (I202's cap). (a) every word: number of e | skeleton. The verdict A. (b) the same tokens: cross-word correlation of the page (page_e_given_skeleton.cross_word_correlation, I202 / I218): two tokens of one page with different skeletons, product of their shifts from their skeleton's mean, over the mean square shift. The verdict B (separate registration, same tokens). (c) parts, each its own registration: C1 at the high sign (words with a high sign; e at the sign | skeleton, e of the frame); C2 frame of a word with a high sign (e o…"
null = "(a)-(c) the hand's words dealt: pages permuted among the tokens of every key, NULL_DRAWS draws; excess = real - null mean, z (I202, T1(b)). (d) the numbers of e permuted inside every cell skeleton x page x first line of a paragraph (the page and the skeleton held, the line broken), NULL_DRAWS draws."
control = "box.control, free flow, the T1(b) machine of bench_shape_page on the manuscript itself: in each hand the numbers of e dealt among the tokens of every key (nothing of the page left), then planted and 4 % scribal slips (a token takes another value of its key). \"page 0.2\" / \"page 0.4\": every page draws a preferred number of e uniformly from the hand's values; in that share of the tokens whose key has it and where it is not the key's dominant value, the token takes it (bench_shape_page.page_plant, minority). \"skeleton 0.4\": every key draws a preferred non-dominant value and takes it in 0.4 of its tokens (bound to the word, no page): a negative, as is \"0 dealt\". (d): \"line 0.4\" / \"line 0.8\" the…"
script = "scripts/analysis/stranka/e_state_mark.py"
scripts = ["scripts/analysis/stranka/e_state_mark.py"]
commit = "4f17fa87"
verdict = "holds"
result = "I219: The count of `e` in a word changes with the page everywhere, not only at a gallows, independently of the skeleton of the word and without linkage to the neighbours above the page. This fits a wheel set differently for every page; where the `e` comes from (from the row / ring 4 via the algorithm and a word of the plaintext, or written outside the pieces), the data do not distinguish. (I(count of `e`; page | skeleton) z 9.9 / 11.0 / 10.3; page correlation z 23.8 / 31.6 / 32.1; without a gallows 8.0 / 12.3 / 6.3; word beginning 9.7 / 9.2 / 7.3; at a gallows 3.5 / 5.8 / 6.2; neighbours −1.3 / −0.4 / −0.3 (power 0.85–0.98))"
zdroj_vysledku = "docs/fakta/fakta.toml I219"
facts = ["I219"]
files = ["e_state_mark_run.txt"]
data_in_git = true
filled = "auto"
```

Is the number of e in a word a property of the page EVERYWHERE in the word, or only at the high sign?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [e_state_mark_run.txt](e_state_mark_run.txt).
