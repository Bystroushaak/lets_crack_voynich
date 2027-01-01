# knife_between: the drawn wheel, a knife between two turning discs, every letter its own knife (CP-SAT looks for a readable table)

```toml
date = "2026-12-31"
name = "lab_knife_between"
family = "astrolab_lab"
what = "The drawn wheel f57v (layout 12|3|4) with a knife that is a mark of one turning disc over the ring of the other, so that the copied piece depends on where both discs stand; every one of the 2 x 17 cells has its own knife (9 knives x 8 kinds of piece) and CP-SAT looks for a table a reader with a known state can read step by step in one way. Cells dial-on-row-sign-every-letter-its-own-knife-between-the-turning-discs (proposed to be excluded) and dial-on-row-sign-table-of-knives-between-and-against-the-standing-rings (added, open)."
question = "Is there an alphabet of the 17 signs of the row that a reader can read when the knife lies between the two turning discs (the only shape of this family that is not a fixed table letter -> piece, I299)? How many letters does a readable table carry on its poorer disc?"
measure = "Survey: the most letters of 17 a readable table carries on its poorer disc (discs held each in one quarter of the row, all 16 pairs; reader without spaces). Fit: the readable table that writes most words of given lines and among those most steps by cells that cut between the turning discs."
null = "The same solver on the wheel with the items of rings 1, 3 and 4 dealt among places of items of the same length (matched, the marks stay)."
control = "Every table verified outside the solver; 200 random messages of 30 letters read back from plain signs and the starting state (prefix 200 of 200). The survey control passed (with own inscriptions the solver finds the full state alphabet). The fit control failed: a line planted with a hidden table with ten cells between the discs was not found in 200 s on any wheel, not even the drawn one. The prediction of the head of the machine (14 to 16 letters) did not come out, 6 to 11 did; dealt wheels the same came out."
script = "data/results/2026-12-31_lab_knife_between/machine.py"
verdict = "no"
result = "Knives between the discs alone as a cipher of the 17 signs of the row: no. The readable table carries only 6 to 7 letters of 17 (proved, 16 of 16 pairs) when a line in a gap cuts nothing, and 9 to 11 (bound 11 to 14) when it takes the nearer item; neither the drawn wheel nor any dealt one carries the full alphabet, and the drawn one is no better than the dealt ones."
facts = []
scripts = ["data/results/2026-12-31_lab_knife_between/machine.py"]
files = ["data/results/2026-12-31_lab_knife_between/run.txt", "data/results/2026-12-31_lab_knife_between/plants/"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-31_knife_between), author fable_astrolab, 31 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2026-12-31_lab_dial_table` (and through it `2026-12-30_lab_wheel_residue`; the chain reaches `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`). The planted lines are in `plants/`. Running it needs CP-SAT (`ortools`, not in the project venv) and `PYTHONPATH=scripts` for `box`.

**Cells:** `dial-on-row-sign-every-letter-its-own-knife-between-the-turning-discs` - proposed to be excluded (`f66r.54`); `dial-on-row-sign-table-of-knives-between-and-against-the-standing-rings` - added, open (`f66r.54`)

**Inscriptions: from the drawing.** The inscriptions, angles and marks of f57v are constants from `box.wheel`; the solver chooses only the table of the hand. An exception is the marked control `--unique`. RemoteFox, 31 Dec: "hey, the wheel, its geometry, texts and degrees of freedom are clearly given, we are looking for how it was used".

**Question.** A disc is set with its dial on a sign of the row and a piece is copied. If the mark of one turning disc cuts into the ring of the other (`12|3|4`, rings 3 and 4), the piece depends on both discs: the only shape of this family that is not a fixed table letter -> piece (I299). With one knife per disc it failed in the main repo (I319, I325, I326) and the hole "free choice of knife" stayed. Here each of the 2 x 17 cells has its own knife (9 knives x 8 kinds of piece) and the solver looks for a table that a reader with a known state reads step by step in one way.

**Detail.** `f66r.54` can be written by the state: "disc 4 on `d`" gives `k`, `e` or `d` according to where disc 3 stands (`qokeeody` = `q` + `o`\* + `k`\* + `e`\* + `e`\* + `o`\* + `d`\* + `y`\*, asterisk = a cell between the discs). `q` stands on the wheel only in `qokar` on the standing ring 1, so a knife between the discs never writes it (I316) and the anchor requires a mixed table. A table of knives between the discs alone writes whole inscriptions that a pair of positions holds and then jumps to the neighbouring one: `oteeody oteeody oteeody sheky otodal otodal teodar`.

**Numbers** (letters on the poorer disc of 17; discs held each in one quarter of the row, all 16 pairs; dealt wheel = `matched`):

| | a line in a gap cuts nothing | a line in a gap takes the nearer item |
|---|---|---|
| knives between the discs only, reader without spaces, drawn | 6 to 7, proved 16 of 16 | found 9 to 11, bound 11 to 14 |
| the same, dealt wheels | 6 to 8 (5 wheels), proved | 9 to 12, bound 11 to 14 (3 wheels) |
| reader that only needs different pieces, drawn / dealt | 7 to 8 / 7 to 9, proved | 12 to 15, bound 12 to 15 / not run |
| control: every item of rings 3 and 4 its own inscription | 7 to 8, proved | 14 to 17, full 17 in 8 pairs, proved |
| mixed table, full alphabet 17 + 17: cells between the discs of 34 | 0 to 1 (different pieces: 0 to 2), proved | 6 to 14, proved in 13 of 16 |

**Text.** `f66r.53` to `55` with the full alphabet: 26 words of 26, but no step by a cell between the discs (gap = nothing: 0 of 112, proved; nearer item: 0 of 129, not proved); it is spelling by signs, the shape of I299. `f66r.54` alone, without the full alphabet: the drawn wheel 26 to 31 state steps of 39 to 43, dealt wheels 25 to 38 of 40 to 46.

**Control.** Every table verified outside the solver; 200 random messages of 30 letters the reader returns from plain signs and the starting state (prefix 200 of 200). The survey control passed: with its own inscriptions the solver finds the full state alphabet. The fit control failed: a line planted with a hidden table with ten cells between the discs was not found by the solver in 200 s on any wheel, not even the drawn one. The prediction of the head of the machine (14 to 16 letters) did not come out, 6 to 11 did; "dealt wheels the same" did.

**Reading.**
- Knives between the discs alone as a cipher of the 17 signs of the row: no. The full alphabet is carried neither by the drawn wheel nor by any dealt one, with both gap rules, and `qo-` is not written at all (proposed exclusion).
- The ceiling is made, with "gap = nothing", by the gaps between items, and with the nearer item by repeated and interlocking inscriptions (the control raises it to 17). Where the inscriptions stand does not matter: dealt wheels give the same.
- Mixed table: a full readable alphabet with 6 to 14 state cells exists only with the nearer item. Text not judged (the fit control failed); `f66r.54` is written by state equally by the dealt wheels. Open.

**Limits.** Discs held in a quarter; "every letter on its own copy" has only found 8 and 7 (nearer item 10 and 10) without a bound, "all four copies" not finished. The dial in the middle of a sign. Marks only special signs. The spaces between words the machine does not explain. The bounds for the nearer item are bounds of the solver, not optima found. **Next.** A fit that passes the control: a smaller space (a knife fixed per disc, the sign picks the kind of piece, with the nearer item) or a search started from the planted table. And outside this family: a state readable directly from the word, not from counting steps.
