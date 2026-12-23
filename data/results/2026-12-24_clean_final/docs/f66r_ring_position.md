# f66r: one position of the rings

23 December 2026. Model 12 with a finger that jumps and rings that stand still ([f85r1_19_three_touches.md](f85r1_19_three_touches.md)). A position found on half of f66r holds on the other half and on the rest of language B, but dealt wheels have such a position too. The position is a property of the vocabulary; f66r alone stays a lead.

## Found on half a page, tried on the other half

`counts_ring_position.py`. Rings 3 and 4 get one position for the whole page, looked for on every second line and tried unchanged on the others. Work per word, 200 dealt wheels treated in the same way:

| page | position found on either half | work on the other half | dealt wheels |
|---|---|---|---|
| f66r | ring 3 at 250, ring 4 at 330, both times | 74.6 and 68.7 | 84.7 and 79.1; 1 and 2 of 200 as cheap |
| f85r1 | ring 3 at 100, ring 4 at 330, both times | 74.1 and 77.9 | 78.8 and 81.9; 28 and 20 of 200 |

The savings of f66r with moving rings are spread over the page (24 of 33 lines); the largest are in f66r.78, .74 and .69. The halves share their frequent words, so that they agree is no evidence by itself.

## The rest of language B

`counts_page_position.py`, 67 pages of 100 words or more, 21456 words, f66r and f85r1 left out:

- The best of 1296 positions is again ring 3 at 250 and ring 4 at 330. Ring 4 at 90 is almost as good (76.28 against 76.09).
- 8 of 47 dealt wheels have a position that is as good for them (77.24 on average). The drawn wheel is not special.
- A page does not have its own position: with the position found on its other half the work is 76.57, with the position of all other pages 76.09.

## What the hand writes there

`counts_position_words.py`. On the ray at 230 degrees lie `qokar`, `ofchey` and `oteeody`. A finger going inwards on it writes `qokedy`, `qokar`, `qoky`, `qokey`, `qokchdy`, `qokchedy`, `okedy`, the family that is typical of language B.

| position | words written with no changed sign |
|---|---|
| ring 3 at 250, ring 4 at 330 | 0.36 |
| all positions, mean | 0.28 |
| as drawn | 0.24; 3 % of all positions are no better |
| best position of a dealt wheel, mean | 0.36; 33 of 59 as good |

Rings that turn freely can bring `qokar`, a `ch` or `e` and an ending `dy` onto one ray whatever the order of the items is. This is why dealt wheels do as well.

**Conditions:**

1. If the hand works like this, the rings are not used as drawn. They have to be turned.
2. There is no setting of the rings by page. One position for the whole book does as well.
3. The order of the items cannot be tested by a model in which both rings turn freely. A next model has to tie the rings to something: to each other, or to the sign under the finger on the row of seventeen.

With ring 4 at 330 this is the position of I290 and I298 found again (controller, I666).

Limits: steps of 10 degrees, about two places of the row, so one ray stands for several signs; one price for a changed sign (90 degrees); mostly ZL.
