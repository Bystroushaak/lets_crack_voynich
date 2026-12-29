# 2026-10-23 seam_physics_seeded_remotefox

```toml
name = "seam_physics_seeded_remotefox"
date = 2026-10-23
datum_zdroj = "git: commit 1cf09888, which added the oldest file"
family = "seam_physics"
what = "The seam as a physical property of the wheel: can the place where the wheel stands after the last piece of a word predict, from the wheel alone (no key, no language), which unit the next word starts…"
question = "The seam as a physical property of the wheel: can the place where the wheel stands after the last piece of a word predict, from the wheel alone (no key, no language), which unit the next word starts with? (RemoteFox, 22 Oct 2026: \"the seam will surely be some physical property of how it is used\"; then the first unit of a word is, at least in part, an imprint of the wheel's position, a state marker at word_first, and the seam table is predictable from the wheel.)"
measure = "as seam_ring_place.step_score: hits = weighted pairs whose first unit is in X's predicted set, expected from the row and column sums, z = (hits - expected) / sqrt(expected); no step is chosen, so nothing is paid inside a rule; across the rules the count of rules at p <= 0.01 is printed against its chance count."
null = "(1) seam_ring_place's: the items of the rings the rule touches (source and target) dealt anew among their slots, DEALS times, p = share at or above; (2) the WHOLE wheel shuffled as solver_kolo.Wheel.shuffled: one permutation of the 17 places in every quarter of the row, the texts of rings 1, 3, 4 dealt among their arcs; WHEELS = 19 such wheels (numpy seed solver_kolo.SEED), the real wheel's rank (how many shuffled wheels score at or above it)."
control = "planted seam tables of the size of the book's main table: with probability G the first unit is drawn from the planted rule's set for X on the real wheel, otherwise from the column sums; then multinomial noise and 3 % of the pairs given a random first unit. The planted rule must have the greatest z of all rules, beat all 19 shuffled wheels and the dealt rings at p <= 0.01; a table with G = 0 must give no more rules at p <= 0.01 than chance. What RemoteFox said vs what the agent added: RemoteFox said the seam is a physical property of the use of the wheel. The controller named the families (nearest, ray, same quarter, neighbouring ring, the whole table against 19 shuffled wheels). The agent c…"
script = "scripts/archive/analysis/seam_physics.py"
scripts = ["scripts/archive/analysis/seam_physics.py"]
commit = "1cf09888"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["seam_physics_seeded_remotefox_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

The seam as a physical property of the wheel: can the place where the wheel stands after the last piece of a word predict, from the wheel alone (no key, no language), which unit the next word starts…

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [seam_physics_seeded_remotefox_run.txt](seam_physics_seeded_remotefox_run.txt).
