# centre_probe: the nine inscriptions in the centre of the wheel are not demonstrations of composing along a ray (a probe of the drawing, not a machine)

```toml
date = "2027-01-01"
name = "lab_centre_probe"
family = "astrolab_lab"
what = "A probe, not a machine: are the nine centre inscriptions of f57v composed of pieces of ring items that lie on one ray? Every inscription is cut into at most three runs of units, each inside one item of rings 1, 3, 4; the miss is how many degrees the arcs of the items lack to share a ray (0 = lie on one ray). No cell of the table: the centre is not a place on a clean page."
question = "The centre inscriptions are long compounds and except for okear none is a word of the book (0 occurrences in B). otodaram can be composed of oto (otodal, ring 4, 203-224 deg) and daram (ring 1, 212-220 deg), which lie on one ray in the drawing. Are the centre inscriptions demonstrations of how the wheel composes, that is pieces of items of rings 1, 3 and 4 from one ray?"
measure = "Miss of the best cutting of each of the nine inscriptions (pieces of at least two units, or also one unit): how many inscriptions can be composed at all, how many lie on one ray (miss 0), mean miss, and the number of dealt wheels with the same or better result."
null = "500 and 200 wheels with the items dealt matched among places of the same ring (the marks stay)."
control = "Nine words composed along a ray on the drawn wheel: 9 of 9 found at miss 0 on the drawn wheel, and 0 of 500 dealt wheels reach it (mean miss 2.66)."
script = "data/results/2027-01-01_lab_centre_probe/machine.py"
verdict = "no"
result = "The centre inscriptions are not composed of pieces of one ray more often than they would be on a wheel with the same items elsewhere: with pieces of at least two signs 1 of 9 lie on one ray (otodaram) and 94 of 500 dealt wheels do as well or better; with pieces of one sign 2 of 9 and 87 of 200 dealt wheels; otodaram is a coincidence at the level of 19 % of the dealt wheels."
facts = []
scripts = ["data/results/2027-01-01_lab_centre_probe/machine.py"]
files = ["data/results/2027-01-01_lab_centre_probe/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_astrolab/2027-01-01_centre_probe), author fable_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It reads the wheel through `box.sources` of the main repo and does not import the lab copy. Run it with `PYTHONPATH=scripts`.

**Cell:** none (the centre of f57v is not a place on a clean page; a probe of the drawing with a null and a control, it does not go into the table of operations)

**Inscriptions: from the drawing.** Items, signs and angles from `box.sources.wheel` (angles per sign measured on the scan). Nothing is tuned.

**Question.** The centre inscriptions are long compounds and except for `okear` none is a word of the book (0 occurrences in B). `otodaram` can be composed of `oto` (`otodal`, ring 4, 203-224 deg) and `daram` (ring 1, 212-220 deg), which lie on one ray in the drawing. Are the centre inscriptions demonstrations of how the wheel composes, that is pieces of items of rings 1, 3 and 4 from one ray? The pattern was picked by eye on one inscription, so all nine are counted and the null of the same code decides.

**Measure.** An inscription is cut into at most three pieces, each a continuous run of signs inside one item. Miss = by how many degrees the arcs of those items lack to be crossed by one ray (0 = lie on one ray). For an inscription the best cutting is counted.

**Numbers** (null: 500 and 200 wheels with items dealt `matched` among places of the same ring, marks stay):

| | can be composed at all | on one ray (miss 0) | dealt wheels, mean | dealt >= drawn |
|---|---|---|---|---|
| pieces of at least two signs | 2 of 9 (`otodaram`, `olkeedal`) | 1 of 9 (`otodaram`) | 0.19 | 94 of 500 |
| pieces of even one sign | 5 of 9 | 2 of 9 (within 3 deg: 3 of 9) | 1.45 (within 3 deg: 2.40) | 87 of 200 (93 of 200) |
| control: nine words composed along a ray | 9 of 9 | 9 of 9 | 2.66 | 0 of 500 |

`oparairdly`, `otardaly`, `aralarar` and `ocfhor` cannot be composed from the rings even with pieces of one sign. `olkeedal` can (`ol` + `kee` + `dal`), but from items 32 deg apart.

**Reading.** No. The centre inscriptions are not composed of pieces of one ray more often than it happens on a wheel with the same items elsewhere; `otodaram` is a coincidence at the level of 19 % of the dealt wheels. The control passed: words really composed along a ray the probe finds all, and the dealt wheels do not have them.

**Limits.** Only the drawn position (no turning of the discs), only rings 1, 3 and 4 (not the row), at most three pieces. The ray under which the inscription in the centre stands is not counted in the measure. Nine inscriptions are few: the probe would recognise only a strong effect (control 9 of 9), not a weak one.

**Beside.** `arkaldy` stands in the centre under 327 deg and points towards the red marks `vs` and `ar` of ring 1 (334 deg and 340 deg); not measured, a single observation.
