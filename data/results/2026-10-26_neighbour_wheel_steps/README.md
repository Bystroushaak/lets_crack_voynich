# 2026-10-26 neighbour_wheel_steps

```toml
name = "neighbour_wheel_steps"
date = 2026-10-26
datum_zdroj = "git: commit 0bd3d88e, which added the oldest file"
family = ""
what = "Babble as a step on the wheel (I213)"
question = "Every two neighbouring words of a line whose edit distance in units of the wheel's alphabet is 1 or 2 (every reading per occurrence; the pair takes the readings and the alignment with the fewest edits and, among those, the most named steps). Every edit is one of N neighbour: a unit replaced by the unit of a neighbouring mark: two marks next to each other on one ring (the facing units, last of the one and first of the next; ring 2 is the row of seventeen, so neighbouring places of the row are in), or the two units of a two-unit mark (vs, yf, vo, @169;v); O opposite: a unit replaced by the unit of a mark opposite it on the same ring (180 degrees within 180 / items of the ring, half the mean a…"
measure = "geo = (N + O) / edits over the near pairs of a text; beside it step = (N + O + E + G) / edits, the share of every class, the share of near pairs among neighbouring pairs and of repeats (distance 0, no edit)."
null = "(a) the wheel with its items dealt anew among the places (rings 1, 3, 4 each permuted; ring 2 one permutation of the seventeen places applied to all four copies, so the row stays four copies of one row), 20 draws: the same pairs, the same code, z of geo. Breaks the geometry, keeps the stock. E and G do not move under it. (b) the words dealt anew inside every page (as box.control's null \"words in page\"), 20 draws: the neighbourhood, or the page's vocabulary? z of the near share and of the class shares. (c) Timm's self-citation (Timm 2014, Timm and Schinner 2020; as the project's self_citation.py has it, there was no network to check their text): the second word of every near pair is the firs…"
control = "box.control: the plant is Latin under plant W on the lines of hand 2 (seam start phi 0.5, 4 % local errors) with a frame unit in front of every word that walks one step on the wheel per word (a random N or O neighbour of the frame before; a line starts anywhere), so a repeated plain word gives nearly the same cipher word. Negative \"timm\": the same, the frame drawn anew at random every word (as many small changes, random). Also plant W without frame (substitution), the box's noise, the plant's words dealt across the text. The rule, the prediction and the named hypotheses are registered before anything is measured."
script = "scripts/analysis/lavice/neighbour_wheel_steps.py"
scripts = ["scripts/analysis/lavice/neighbour_wheel_steps.py"]
commit = "0bd3d88e"
verdict = "weak / with reservations"
result = "weak, check failed (plant 2 of 5). Babble is local (near neighbouring pairs 0.18 to 0.21, f66r 0.17, above words shuffled within the page z +3.4 to +11.1); the geometry of the wheel is not in them (z −0.7 to −1.5); substitution of gallows against arbitrary changes z +19 to +30. \"Opposite\" stands only on the pair `okeey`/`okey`. · I213: Babble as a step on the wheel: nearly identical neighbouring words (edit distance 1 to 2) are local, not the vocabulary of the page; their changes are no more neighbouring or opposite items of the wheel than on a shuffled wheel; substitution of gallows is frequent. Kontrola failed, weak (near neighbouring pairs hands 0.207 / 0.193 / 0.184, f66r 0.169, words shuffled within the page 0.174 / 0.173 / 0.145 / 0.113 (z +7.9 / +5.6 / +11.1 / +3.4), Latin (plant) 0.0025; geo against shuffled wheel z −0.70 / −0.92 / −1.18 / −1.51; G against Timm's arbitrary changes z +19.2 / +27.3 / +29.5, f66r +2.9; opposite (`okeey`/`okey`) z +2.7 / +4.6 / +7.7, without pairs with `okey`/`okeey` −0.2 / −0.3 / +0.4; `qo` in the quadrant of `qokar` −0.2 / −0.1 / −1.6)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Babble as a step on the wheel (I213); docs/fakta/fakta.toml I213"
facts = ["I213"]
files = ["neighbour_wheel_steps_run.txt"]
data_in_git = true
filled = "auto"
```

Babble as a step on the wheel (I213)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [neighbour_wheel_steps_run.txt](neighbour_wheel_steps_run.txt).
