# ray_rule: the drawn wheel, a disc set on a letter, what lies on the ray decides the cut (CP-SAT looks for the rule of the hand)

```toml
date = "2026-12-31"
name = "lab_ray_rule"
family = "astrolab_lab"
what = "The drawn wheel f57v (layout 12|3|4) with a disc set with its dial on a sign of the row (the letter); the hand looks at one place of the ray (above, across, back, state) and according to what lies there (a gap, a mark item, a single sign, a word; finely also where in the word the line lies) copies a given piece from a given place. CP-SAT looks for the rule and the letters. Cell dial-on-row-sign-what-lies-on-the-ray-picks-the-cut."
question = "RemoteFox's L16 from the peeling of the envelope (8 Nov 2026): if there is something here in this circle at the beaks, then you take single signs; if not, then you copy the right part; if yes, then you omit a sign. Can a reader with a known state read the letters back when the cut is decided by what lies on the ray? (The main repo measured L16 only as a cut rule with a second knife as a fallback, I326, and left the choice by what lies at another mark uncomputed.)"
measure = "Letters of 17 carried on the poorer disc by a readable table (reader without spaces; discs held each in one quarter of the row, all 16 pairs, all proved), per look and per pair of quarters; changing = carried letters whose piece is not the same in all used columns."
null = "The same solver on the wheel with the items of rings 1, 3 and 4 dealt among places of items of the same length (matched, the marks stay); 5 wheels for the fine classes, 3 for the others."
control = "Every rule applied again outside the solver; 200 random messages of 30 letters read back piece by piece from the starting state (200 of 200), the reader without spaces also from plain signs. With the nearer item the control passed: with own inscriptions the same rules carry 15 to 17; with gap = nothing the ceiling is not raised even by it (10 to 14)."
script = "data/results/2026-12-31_lab_ray_rule/machine.py"
verdict = "no"
result = "A rule of a few classes that looks at the state of the wheel does not exceed one fixed piece (8 to 10 letters of 17, with the nearer item 9 to 12) on the drawn wheel or on the dealt ones; the alphabet is raised only by the choice by the own letter (a fixed table letter -> piece, I299) or by the ceiling of 289 cells per disc, equally on every wheel."
facts = []
scripts = ["data/results/2026-12-31_lab_ray_rule/machine.py"]
files = ["data/results/2026-12-31_lab_ray_rule/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-31_ray_rule), author fable_astrolab, 31 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2026-12-31_lab_dial_table` (and through it `2026-12-30_lab_wheel_residue`; the chain reaches `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`). `run.txt` is large (about 750 KB). Running it needs CP-SAT (`ortools`, not in the project venv) and `PYTHONPATH=scripts` for `box`.

**Cell:** `dial-on-row-sign-what-lies-on-the-ray-picks-the-cut` - proposed to be excluded (`f66r.54`)

**Inscriptions: from the drawing.** The inscriptions, angles and marks of f57v are constants from `box.wheel`; the solver chooses only the rule of the hand and the letters. An exception is the marked control `--unique`. RemoteFox, 31 Dec: "hey, the wheel, its geometry, texts and degrees of freedom are clearly given, we are looking for how it was used".

**Question.** His L16 from the peeling of the envelope (8 Nov, in the repo in translation): "if there is something here in this circle at the beaks, then you take single signs. if not, then you copy the right part. if yes, then you omit a sign". A disc (`12|3|4`, ring 3 or 4) is set with its dial on a sign of the row = the letter. The hand looks at one place of the ray (ring 1 above the letter; the other turning ring under its own line; its own ring under the line of the other disc's dial; ring 1 under it) and according to what lies there (a gap, an item with an unwritten sign, a single sign, a word; finely also where in the word the line lies) copies the given piece from the given place. The main repo measured L16 as a cut only with the second knife as a fallback (I326 excluded: the full alphabet only as a fixed table) and left the "choice by what lies at another mark" uncomputed; otherwise the state was driven only by the order of the discs (`dial_sieve`). Here is the uncomputed part, a condition on the wheel: does a reader with a known state read the letters back?

**Detail.** The best rule that looks at a turning ring is the one that in all five cases does the same thing: it copies from ring 1 above the letter the rest of the item after the line (`o` = `kals`, `d` = `ty`, `r` = `chchy`, `m` = `aiin`; quarters 3 and 3, 12 letters). And when the cut is decided only by the sign the other disc stands on (17 rows of the rule, a pure "the state picks what is copied"), exactly as many letters come out as without the rule: in one state all letters have the same cut, and readability is a condition inside one state.

**Numbers** (letters of 17 on the poorer disc, reader without spaces; discs held each in one quarter of the row, all 16 pairs, everything proved; drawn / dealt wheels `matched` / control with own inscriptions). For a reader who only needs different pieces: a look at the turning ring 8-11 and 10-12; a full 17 only by looking at ring 1 above the letter with the nearer item (8 pairs), that is by a fixed table.

| rule | a line in a gap cuts nothing | a line in a gap takes the nearer item |
|---|---|---|
| none: one piece per disc (I325) | 8-10 / 7-10 / 10-14 | 9-12 / 8-12 / 15-17 |
| a look at the turning ring, 4 and 6 classes, common and per disc | 8-10 / 7-10 / 10-14 | 9-12 / 8-12 / 15-17 |
| the cut picked by the sign of the other disc (17 rows) | 8-10 / 8-10 / 10-14 | 9-12 / 9-12 / 15-17 |
| pieces only from the turning rings (6 classes, rule per disc) | 5-9 / 5-9 / 6-12 | 6-10 / 6-10 / 7-14 |
| a look at ring 1 above the letter, 6 classes (the piece does not change with the state) | 10-13 / 9-14 / 11-14 | 14-16 / 13-17 / 16-17 |
| the cut picked by the own letter (17 rows; the piece does not change with the state) | 11-14 / 11-14 / 11-14 | 14-17 / 15-17 / 16-17 |
| ceiling: every pair of places its own piece (289 cells per disc) | 11-14 / 11-15 / 11-15 | 16-17, full 17 in 13 pairs / same / same |

**Control.** Every rule applied again outside the solver and the condition of the reader asserted; 200 random messages of 30 letters the reader returns piece by piece from the starting state (200 of 200), the reader without spaces also from plain signs. With the nearer item the control passed: with own inscriptions the same rules carry 15 to 17. With "gap = nothing" not even it raises the ceiling (10-14): there it is made by the gaps between items. Dealt wheels: 5 for the forms with fine classes, 3 for the others. The predictions of the head: "only the turning rings at most 7-8 and 9-11" came out one letter higher (9 and 10), "with ring 1 10-13 and no full alphabet" fits gap = nothing (with the nearer item 14-16), "dealt within two letters" fits.

**Reading.**
- A rule of a few classes that looks at the state of the wheel, as a cipher of the 17 signs of the row: no. It does not exceed one fixed piece (8-10, with the nearer item 9-12) on the drawn wheel or on the dealt ones (proposed exclusion).
- What raises the alphabet is always a choice by the own letter, and that chooses pieces that do not change with the state: a fixed table letter -> piece (I299).
- A full alphabet depending on the state exists only at the ceiling (all 34 letters change), equally on every wheel. That is no longer a rule read off the wheel but a table of the hand of 289 cells per disc; where the inscriptions stand does not matter.

**Limits.** Only two lines (the dials of discs 3 and 4), not the other marks; discs held in a quarter; only four or six classes and the sign of the other disc; text not measured (there is no rule that would carry the alphabet). **Next.** Three times today "drawn = dealt" came out: in the family "a disc on a letter, copy a piece" it does not matter what lies against what. Only the text can tell them apart, and only a machine that stands on what dealing does not preserve, not another shape of this family. Prior of 1 Jan 2027: the neighbourhood of items on the same ring is closed (I404, I411, `continuous_ring_arc`, `TAPE_ARC`), L37 is not statically weak (I351 to I353); the drawn position is above the dealt wheels only for rays over `k` and only in jigsaws of 3 to 5 pieces (I639, I641).
