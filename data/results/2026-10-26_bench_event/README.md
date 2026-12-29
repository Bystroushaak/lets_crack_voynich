# 2026-10-26 bench_event

```toml
name = "bench_event"
date = 2026-10-26
datum_zdroj = "git: commit eea28e93, which added the oldest file"
family = ""
what = "Bench as an event on the wheel (I217)"
question = "Around every word with a high sign (the middle) the pair (word before, word after) in the same line. A middle with a bench (bench_neighbours.occurrences: some high sign benched) against a middle with the same core and no bench on the same page (core as bench_shape_page.parse registers it: the first high sign with the e, ch and sh touching it replaced by the bare sign, qockhy qokchy qokeey -> qoky). Strata = (page, core) holding both kinds; only those enter."
measure = "per pair, then bench minus plain (mean over the triples of each kind): alike (a) the two neighbours nearly the same: edit distance 1 or 2 in units of the wheel's alphabet, every reading per occurrence (neighbour_wheel_steps.pair_distance, the measure of I213); beside it repeat (distance 0). (b) the angles of the pieces of the two words. Every word is cut into pieces by the atlas of the wheel (wheel_atlas: PathTable over every canon reading, the decompositions with the fewest pieces and, among them, the least cost, every tie kept); a piece that is not a single letter (no mark, no sign of the row, not one unit inside an item) and stands on ring 1, 3 or 4 gives every place with its best cost;…"
null = "the bench flag dealt anew among the triples of every stratum (same page, same core), DRAWS draws; null mean, sd, excess and z of every value. What is tested is whether the bench, given the core and the page, changes the neighbours. The atlas composes anything; a single decomposition (okeey / okey opposite) is one point, the decision is the distribution against this null."
control = "box.control, one registration per value, all printed before anything is measured. The plant is a machine on the manuscript's own layout and vocabulary, hand by hand: every word of the hand keeps its class (benched high sign / plain high sign / no high sign), lines, paragraphs and pages; the machine holds a pointer angle theta (uniform at the start of a paragraph) and a ring, and writes in each slot a word of that class drawn by its frequency in the hand among the words with a piece whose arc covers theta (1 degree margin; another word of the class when none does); 4 % of the words are scribal slips (any word of the class, local, the state goes on). After a benched word the machine turns: \"t…"
script = "scripts/analysis/lavice/bench_event.py"
scripts = ["scripts/analysis/lavice/bench_event.py"]
commit = "eea28e93"
verdict = "weak / with reservations"
result = "weak, no event. A jump by 90° (window 75–105°) would show (plant z 6.2), manuscript +0.24; by 180° (plant 7.3) manuscript −0.21; any turn at all (plant −5.5) manuscript +1.56. Power 0.38 to 0.54, hence \"weak\", not \"no\": a full jump after every bench the book does not have, a jump at only some of the benches the test does not see. A turn by 5°, a change of ring and the similarity of neighbours are below the resolution (plant not found). Outside the rule: the neighbours around a bench are more similar to each other (nearly identical pairs 0.242 against 0.184, z +2.66, mainly hand 2), the opposite of the prediction of interpretations 3 and 4; the gauge failed the check, it is not a finding. · I217: Around a bench no jump of the wheel by a quadrant or across the centre is visible (weak: a full jump after every bench would be seen by the test); a turn by 5°, a change of ring and the similarity of neighbours are below the resolution. (hands 1–3 combined, 376 / 484 triples; window 90° manuscript z +0.24 (plant 6.2), 180° −0.21 (plant 7.3), any turn +1.56 (plant −5.5); power 0.38 to 0.54; outside the rule neighbours around a bench more similar 0.242 against 0.184 (z +2.66, the gauge failed))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Bench as an event on the wheel (I217); docs/fakta/fakta.toml I217"
facts = ["I217"]
files = ["bench_event_run.txt"]
data_in_git = true
filled = "auto"
```

Bench as an event on the wheel (I217)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [bench_event_run.txt](bench_event_run.txt).
