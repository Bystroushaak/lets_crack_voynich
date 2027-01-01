# dial_table: the drawn wheel, a dial on a sign of the row, the sign under the dial picks the cut (CP-SAT looks for the table of the hand)

```toml
date = "2026-12-31"
name = "lab_dial_table"
family = "astrolab_lab"
what = "The drawn wheel f57v (layout 12|3|4: rings 1 and 2 stand, rings 3 and 4 turn each by itself); a disc is set with its dial on a sign of the row and one piece is copied; the sign under the dial (the letter) picks the knife and the kind of piece in a table of 2 x 17 cells that CP-SAT looks for. Cells dial-on-row-sign-the-sign-picks-the-kind-of-piece (proposed to be excluded) and dial-on-row-sign-the-sign-picks-knife-and-kind (added, open)."
question = "Is there a table that writes the clean prose so that every word reads back in one way, and does the drawn wheel carry such a table better than a wheel with its items dealt? (In the main repo, dial_sieve, I314 to I319, what is copied after a letter was one part per disc, the same for every letter; L16 of loupani_obalky.md says that the cut is decided by what is at the dial.)"
measure = "Words of the clean prose (f66r, f85r1; 637 words) that read back in exactly one way, and the same wheel on the rest of B (ZL, IT)."
null = "The same solver on the wheel with the items of rings 1, 3 and 4 dealt among places of items of the same length (matched, the marks stay): 5 deals for the letter and kind tables, 50 deals for one part per disc."
control = "A planted text (hidden table on the drawn wheel, 637 words, every one with a single reading) comes back whole in all three forms; on a dealt wheel it loses 80 to 100 words (kind of piece) and 99 to 137 (one part); the form knife and kind does not fall (0 to 7) and cannot be judged. Reversibility: what the reader finds the writer writes again; of 200 random messages 116 to 184 read in one way."
script = "data/results/2026-12-31_lab_dial_table/machine.py"
verdict = "no"
result = "The sign under the dial picks the kind of piece: the text on the drawn wheel (430 words with a single reading, second of six) lies inside the dealt wheels (406 to 432), while the planted text loses 80 to 100, so the kind-of-piece table as the way the whole text arises is excluded; knife and kind (518 against 474 to 522) is not judged, and one part per disc (268 against mean 254.2 of 50 deals) does not carry over to the unseen rest of B."
facts = []
scripts = ["data/results/2026-12-31_lab_dial_table/machine.py"]
files = ["data/results/2026-12-31_lab_dial_table/run.txt", "data/results/2026-12-31_lab_dial_table/plants/", "data/results/2026-12-31_lab_dial_table/tables/"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-31_dial_table), author fable_astrolab, 31 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2026-12-30_lab_wheel_residue` (which reaches `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/` through the loaded runs). The planted texts are in `plants/`, the fitted tables in `tables/`. Running it needs CP-SAT (`ortools`, not in the project venv) and `PYTHONPATH=scripts` for `box`.

**Cells:** `dial-on-row-sign-the-sign-picks-the-kind-of-piece` - proposed to be excluded (`f66r.54`); `dial-on-row-sign-the-sign-picks-knife-and-kind` - added, open (`f66r.54`)

**Inscriptions: from the drawing.** The inscriptions, angles and marks of f57v are constants from `box.wheel`; the solver chooses nothing on the rings, only the table of the hand. RemoteFox, 31 Dec: "hey, the wheel, its geometry, texts and degrees of freedom are clearly given, we are looking for how it was used".

**Question.** In the main repo (`dial_sieve`, I314 to I319) the disc was set with the dial on a sign of the row and after a letter one piece was copied, cut the same for all letters. L16 in `loupani_obalky.md` (his sentence of 8 Nov) says that the cut is decided by what is at the dial. Here the sign under the dial picks the cut: a table of 2 x 17 cells that CP-SAT looks for. Layout `12|3|4`, the dial is the bare `v` of the disc, a word is 1 to 4 steps, the discs take turns; a piece may offer only one letter on a disc. The writer writes from letters and quarters, the reader finds all readings; words with a single reading are counted.

**Detail.** `f66r.54` in the narrower form (the disc has one knife, the sign picks only the kind of piece): `qokeody` = `qo` + `k` + `e` + `ody`, `qokar` = `qo` + `k` + `a` + `r`, `sheky` = `sh` + `e` + `k` + `y`; it does not write `qokeeody` and `kodary`. For both discs, on the drawn wheel and on all five dealt ones, the solver chose the knife "mark of the disc over ring 1": nothing is copied from rings 3 and 4.

**Numbers** (words of the clean prose with a single reading out of 637; null = the same on the wheel with inscriptions dealt among equally long places of the same ring, the marks stand; the rest of B in IT with the drawn table 17,290, 13,810 and 7,910 of 22,151):

| what the sign under the dial picks | text, drawn | text, dealt wheels | planted text, drawn | planted, dealt | rest of B ZL (22,504): drawn table / tables of the dealt |
|---|---|---|---|---|---|
| knife and kind of piece | 518 | 474 to 522 (5 deals) | 637 | 630, 635, 637 | 17,521 / 15,597 to 17,595 |
| only the kind of piece, knife fixed | 430 | 406 to 432 (5 deals) | 637 | 537, 548, 557 | 14,192 / 13,453 to 14,437 |
| nothing, one part per disc | 268 | 244 to 271, mean 254.2 (50 deals, 1 higher) | 637 | 500, 503, 538 | 8,180 / 8,258 to 9,314 |

**Control.** A planted text (hidden table on the drawn wheel, 637 words, each with a single reading) comes back whole in all three forms. On a dealt wheel it loses 80 to 100 words (kind of piece) and 99 to 137 (one part); for "knife and kind" it does not fall (0 to 7), that form cannot be judged. Reversibility: what the reader finds the writer writes again; of 200 random messages 116 to 184 read in one way.

**Reading.**
- The sign picks the kind of piece: the text on the drawn wheel lies inside the dealt ones (430, second of six; on the unseen rest of B third of six), whereas the planted text loses 80 to 100. As the way the whole text arises: no (proposed exclusion).
- The sign picks knife and kind: 250 possible parts per cell collect the needed pieces on every wheel with the same inscriptions; where the inscriptions stand does not matter even for a text the drawn wheel wrote. Open, not judged.
- One part per disc: the drawn 268 is 14 words above the mean of the dealt (1 higher of 50, all optima proved), but on the unseen rest of B the drawn table reads less than all five dealt. The lead does not carry over; agrees with I314 to I319.
- The prediction written in the head of the machine before the first fit (the drawn wheel stays inside the range of the dealt ones) came out.

**Limits.** Only knives against the standing disc: a piece does not depend on where the other turning disc stands. The dial in the middle of a sign (exact angle; I402: fragile when redrawn). A single reading is guarded only for pieces the text has. The fits of the forms "knife and kind" and "kind" are not proved best (bounds 552 to 558 and 466 to 477). A gallows in a bench is returned to the gallows and the bench.

**Next.** A knife between two turning discs: the piece is then determined by a pair of letters and the table 68 x 68 is given by the wheel itself, the solver picks only the knife and the kind. That is the reading of L16 which this run left out, and the only one where the position of the inscriptions must matter.
