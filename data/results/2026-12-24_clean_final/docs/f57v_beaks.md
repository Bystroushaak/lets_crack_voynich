# f57v: the beaks `v` as pointers

23 December 2026. RemoteFox takes the beaks for pointers. One way in which they could hold the wheel together was tested and is not shown: rings 3 and 4 tied to each other with beak over beak. The idea itself is wider and stays open.

## Where the beaks stand

Middle of the beak in degrees and what lies on its ray in the drawn position (`[ ]` the sign):

| beak | angle | ring 1 | row | ring 3 | ring 4 |
|---|---|---|---|---|---|
| ring 1, `v` at the start | 309.1 | | `o` | `daiin` | beside `v` |
| ring 1, `vs` | 333.4 | | beside `x` | `ofchey` | `m` |
| ring 1, `v` | 196.3 | | `170` | beside `tchor` | `teodar` |
| row | 329.8 | `soeos` | | `ofchey` | `m` |
| row | 65.2 | `ofol` | | beside `dkedar` | beside `l` |
| row | 155.0 | `pchchy` | | `deeodal` | beside `y` |
| row | 235.5 | `okal` | | `172` | `sheky` |
| ring 3, `vo` | 174.9 | beside `opaiin` | `p` | | beside `teodar` |
| ring 3, `v` | 294.0 | `sher` | `e` | | beside `o` |
| ring 4, `v` | 307.1 | beside `saiin` | beside `o` | `daiin` | |

The row has four more beaks in `169v`.

## Ruled out by hand

1. **A letter that sets a beak and is told by the front alone.** `okal okal` stand side by side on ring 1, and `ok` stands at six places (`okees`, `okey`, `okeey`, `qokar`, `okal`, `okal`). The reader sees `ok` and cannot say from which of them it came. A front can carry a letter only together with the rest of the word.
2. **A letter that moves one ring while the others stay.** Neighbouring words would then have two of their three parts in common. They agree in a part only 2 to 4 points more often than words of the same paragraph do anyway ([f66r_54_physical_model.md](f66r_54_physical_model.md)).

## Rings 3 and 4 tied beak to beak

`counts_tied_rings.py`. Twelfth model, but rings 3 and 4 are one disc, turned freely for every word. The middle and the ending must lie on one ray, so the turn of ring 3 against ring 4 matters. Foretold before the first run: 132 degrees (`vo` over the beak of ring 4), 13 degrees (`v` over it) and 0 (as drawn).

A first run on a grid of 5 degrees had its best turn at 135, next to 132. The height depended on where the grid fell (number 13 of 72, 5 of 90, 1 of 120 and 108 of 180 for 132 itself), so it was counted again without a grid. Half a place of the row is 2.6 degrees. Only 20 % of the words of language B need a middle and an ending on one ray at all; the shares are of all words:

| turn | B, within 2.6 degrees | B, within 1.5 | A, within 2.6 |
|---|---|---|---|
| 132, beak over beak | 0.065; 14 of 360 turns better | 0.035; 48 better | 0.019; 156 better |
| 13, beak over beak | 0.006; 317 better | 0.004; 275 better | 0.009; 300 better |
| 0, as drawn | 0.006; 335 better | 0.004; 305 better | 0.011; 264 better |
| best of all turns | 0.084 at 286 | 0.073 at 287 | 0.055 at 138 |
| dealt wheels whose beaks meet as well | 84 of 1000 | 258 of 1000 | 687 of 1000 |

**Condition:** middle and ending are not taken from rings 3 and 4 on one ray in the drawn position. With beak over beak it is not shown.

Limits: only the beaks of rings 3 and 4 against each other; only a middle of one or two signs; ways that need a part from another ring are not seen. The wheel shows no preferred turn at all: the best one is no better than on dealt wheels (496 of 1000).

## Not tested

RemoteFox's own reading that a beak points at the word above it, that is outwards at the next ring: the beak of the row at ring 1, the beak of ring 3 at the row, the beak of ring 4 at ring 3.
