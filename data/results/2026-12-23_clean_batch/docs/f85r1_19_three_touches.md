# f85r1.19: a word touched three times on the way inwards

23 December 2026. Model 12. It puts the anchor line together, but the drawn wheel is not shown to be a better source than other wheels. One page, f66r, stands out and is a lead, not a result.

## Model

`models/f85r1_19_three_touches.py`. Front from ring 1, a middle of one or two signs from ring 3, an ending up to the end of its item from ring 4; any of them may be missing. The finger stays on one ray for the whole word, rings 3 and 4 turn each by itself. The order from outside inwards was fixed before the count: ring 4 has mostly signs that close words (`l r m d s y`, `aiin`, `ar`, `as`, `...dar`, `...dal`, `...ody`).

| `okchy` | `okchdy` | `otchedy` | `dam` | `lam` |
|---|---|---|---|---|
| `ok` `ch` `y` | `ok` `ch` `dy` | `ot` `che` `dy` | `dam` | not written |

Each of the first three has one way only. Four of five words is what the model reaches elsewhere too, so the line is no evidence. The model is no cipher: it does not say what decides where the middle stops or which angle comes next.

## The stock of pieces, without angles

Share of words put together. The rest of language B (`counts_three_touches.py`) was counted after the order had been fixed:

| rings for front, middle, ending | f85r1 and f66r | rest of language B |
|---|---|---|
| **1, 3, 4** | **0.73** | **0.72** |
| 1, 4, 3 | 0.60 | 0.62 |
| 3, 1, 4 | 0.64 | 0.61 |
| 3, 4, 1 | 0.59 | 0.57 |
| 4, 1, 3 | 0.51 | 0.50 |
| 4, 3, 1 | 0.59 | 0.55 |
| items exchanged between the rings | 0.66, 33 of 300 as good | 0.66, 29 of 300 |
| random words as items | 0.71, 97 of 300 | 0.77, 281 of 300 |

- The way from outside inwards is the best of six, as said before. One chance in six gives that too, and the two columns are not independent, because they share the wheel.
- A wheel of random words of the book does as well or better. The items of f57v are no special stock.
- Not written: `dair`, `sair`, `lam` and every bench with a tall sign.

## The motion

Work per word in degrees; a changed sign costs 90.

| hand | manuscript | items dealt | words mixed in the line |
|---|---|---|---|
| the finger moves by little | 63.1 | 62.3, 12 of 24 as cheap | 62.9, 17 of 24 |
| the finger jumps freely, the rings move by little | 38.2 | 38.8, 2 of 24 | 38.2, 13 of 24 |

Both hands are found in planted texts (0 of 24 dealt wheels as cheap); the second one also, more weakly, when it writes only every second word (1 of 24). The second row was repeated with 200 dealt wheels and on four pages chosen before (`counts_jumping_finger.py`):

| page | drawn | items dealt | as cheap |
|---|---|---|---|
| f85r1 | 40.58 | 40.58 | 101 of 200 |
| **f66r** | **35.44** | **36.78** | **2 of 200** |
| f76r | 36.04 | 36.19 | 84 |
| f80r | 45.34 | 45.43 | 87 |
| f103r | 40.51 | 40.76 | 81 |
| f111r | 44.49 | 44.96 | 55 |
| the four new pages together | 41.48 | 41.73 | 76 |

**Condition:** on ordinary pages the order of the items round the ring saves this hand nothing, whether the finger creeps or jumps. Either the rings do not stay near one position from word to word, or the pieces are taken in another way.

## Lead: f66r

f66r is the one page of six where the drawn order saves work. By the working hypothesis of the larger project it is the example of how the wheel is used, so it would be the first place to look; but it was noticed after the count, and the best of six pages reaches 2 of 200 by chance in about 6 % of cases. Next: which lines of f66r make the difference, and at which position of the rings. If a few lines share one position, that position is a prediction for the remaining lines.
