# Who avoids the sign above, the eye or the line?

23 December 2026. The line. Behind a drawing, where the text has a left margin of its own but no line begins, the sign above is avoided much less, if at all. A habit of the eye at the margin does not explain it.

## Question

The first sign of a line avoids the first sign of the line above, and no other word does so ([line_below.md](line_below.md)). Two places tell a habit of the eye from something that belongs to the line:

- **Behind a drawing** signs stand under each other at a margin as well, but it is the middle of a line. The eye should avoid them there too.
- **Over the end of a paragraph** the eye sees the line above as well. A setting of the paragraph would break off.

## Result

`counts_margin.py`. "Usual" is the number of pairs with the same sign when the upper sign is taken from another line of the page at the same kind of place. Lines interrupted by a drawing are few in language B, so language A is counted beside it.

| place | language | pairs | same sign | usual | ratio | as few, of 5000 |
|---|---|---|---|---|---|---|
| beginnings of lines | B | 1510 | 160 | 256.3 | 0.62 | 0 |
| | A | 1089 | 60 | 162.0 | 0.37 | 0 |
| **behind a drawing** | B | 105 | 18 | 16.7 | **1.08** | 3624 |
| | A | 236 | 44 | 49.8 | **0.88** | 829 |
| the same lines, their beginning | B | 105 | 7 | 12.5 | 0.56 | 234 |
| | A | 236 | 5 | 27.1 | **0.18** | 0 |
| over the end of a paragraph | B | 60 | 7 | 11.5 | 0.61 | 339 |
| | A | 24 | 1 | 2.7 | 0.37 | 1070 |

IT gives the same: behind a drawing 1.05 and 0.87, the same lines at their beginning 0.55 and 0.18, over the end of a paragraph 0.46 (104 of 5000) and 0.69.

The strongest comparison is in language A, on the same 236 pairs of lines: 5 against 27 at the beginning, 44 against 50 behind the drawing.

**Condition:** the avoidance belongs to the beginning of a line and not to signs standing under each other. A model has to do something at the beginning of a line that it does not do when the text goes on behind a drawing, and what it does there depends on how the line above began.

Together with I663 (after a drawing the text goes on almost without `q` and without bare tall signs): a line begins with a step of its own, the text behind a drawing does not have it.

Over the end of a paragraph the avoidance seems to go on. If so, it is a chain of lines and no setting of the paragraph. The pairs are few and the evidence weak.

Limits: the margin behind a drawing follows its outline, so signs stand less exactly under each other there; the pages with drawings are mostly herbal. A rule that only keeps two lines from beginning alike would give the same result without carrying anything.

## Hypothesis for the next model (untested)

The beginning of a line is a step from the beginning of the line above, never of length nothing. The order of the row is not the order of the steps ([line_below.md](line_below.md)), so the order has to be found from the text: which sign follows which down the margin.
