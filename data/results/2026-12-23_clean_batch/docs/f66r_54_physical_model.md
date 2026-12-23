# f66r.54: does the wheel turn, and where does the hand go?

23 December 2026. Two models of the motion. Both fail as an explanation of the text; each rules out one way of moving. To treat the wheel as a physical thing with costs is RemoteFox's idea; the parts and the prices are the agent's.

## Model 10: a disc that goes on one way

`models/f66r_54_turning_disc.py`, `counts_turning.py`. After every word the disc goes on by 0 to 3 tails (a tail is what stands behind the tall sign of an item), never back. That leaves a flow round a circle, a -> b -> c -> a, which differs from the same line read backwards.

| language B, neighbouring words with a tall sign | flow round | lines turned round at random |
|---|---|---|
| tails, manuscript | 0.83 (IT 0.95) | 0.78; 684 of 2000 reach it (IT 219) |
| tails, turning disc planted in a quarter of the lines | | seen in 20 of 20 texts |

**Ruled out:** a disc that goes on by a few tails in one direction after every word, in any order of the tails. Fronts and the run of `e` alone do show a flow (2 and 0 of 2000); a separate behaviour of the first word of a line could make it, which was not tested.

How long a part of a word is held, above the agreement inside the paragraph: 2 to 4 points in the next word, 0 to 3 in the second, nothing clear beyond. No part stands still for a whole line.

## Model 11: the laziest hand

`models/f66r_54_least_effort.py`. Ring 1 lies still, rings 3 and 4 are one inner disc. The hand copies from ring 1 up to the finger, goes down under the finger and copies to the end of the inner item. Turning and moving cost their degrees, a changed sign costs 90 degrees, a line starts anywhere for nothing. The solver finds the cheapest way through the line. It is no cipher and says nothing about a message.

The cheapest way for the anchor:

| word | finger | disc | signs changed |
|---|---|---|---|
| `qokeeody` | 225 | 330 | 0 |
| `qokeody` | 225 | 330 | 0 |
| `qokeody` | 225 | 330 | 0 |
| `qokar` | 230 | 330 | 0 |
| `sheky` | 200 | 330 | 0 |
| `qokeeody` | 225 | 330 | 0 |
| `okedy` | 205 | 300 | 0 |
| `kodary` | 205 | 305 | 1 |

The disc stands still for six words and only the finger moves, as in I290. The step is 5 degrees, so `qokeeody` and `qokeody`, about 3 degrees apart, fall together. 19 of 300 wheels with dealt items write the line as cheaply (205 degrees against 310 on average), and the line was chosen because it goes well. The other lines tried do worse: f66r.55 58 of 300, f66r.51 86, f85r1.5 213, f85r1.19 267.

Work per word in degrees, 637 words of f85r1 and f66r, 80 rounds:

| text | drawn wheel | items dealt | words mixed in the line |
|---|---|---|---|
| manuscript | 94.2 | 93.0, 60 as cheap | 94.6, 21 as cheap |
| planted, turns and moves up to 25 degrees | 11.8 | 25.4, none | 14.8, none |
| every second word planted | 66.0 | 65.9, 45 | 64.7, 80 |

With the finger free or the disc free the manuscript does no better (38 and 67 of 80).

**Ruled out:** a hand that writes most words from these two pieces and moves little between them. The drawn order of the items saves no work, and neither does the order of the words.
**Not ruled out:** such a hand in only half of the words. The solver does not see it there.

## What this hand can and cannot write

328 of 637 words need no changed sign, 258 need one, 51 more than one. How many a wheel of other words would write was not measured here; for model 4 such a wheel did better than the real one.

- It writes `okedy`, `otedy`, `chedy`, `shedy`: `oke` from `okeey` and `dy` from the end of `oteeody`. So `edy` is no hole after `ok`, as [f66r_80_frames.md](f66r_80_frames.md) said at first.
- It does not write `qokedy` and `qokeedy`, 0 of 6: `qok` ends at `qokar`, and no tail is `edy`.
- It hardly writes `ch` behind a tall sign (`otchdy`, `qokchdy`, `otchedy`), 2 of 41, and never a bench with a tall sign, 0 of 32.

**Condition:** most of the words that fail miss by one sign, and it stands in the middle: `qok|e|dy`, `ot|ch|dy`, `qok|ch|dy`. Two pieces are too few for them.

## Hypothesis for the next model (untested)

Three pieces: front, a middle of `e`, `ee`, `ch` or `che`, and an ending. The middle would be the third place the hand visits. Compare I403, which took one sign of the row as the middle and failed; the middle as a piece of ring 3 was not tried there.
