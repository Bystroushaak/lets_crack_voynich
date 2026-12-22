# f66r.70: does the hand read on after `l`?

22 December 2026. The model fails. `l` here means `l` or `al`; an uncertain space counts as a space.

## Model 3: after `l` also copy the neighbouring sign

`models/f66r_70_read_on.py`. After `l` the hand does not lift: it also copies the next sign clockwise on the same ring, across a space too. The place of the `l` carries the message.

`todeeey keody chdy keody shedy shekeefy chdy sheol shol kedy daly` (read from the scan)

- `sheol|shol`: ring 1 at 255 degrees, `l|shkeal`
- `shol|kedy`: ring 3 at 32 degrees, `l|keeol`
- `daly`: ring 1 at 314 degrees, `saly`

The model writes the line and reads it back. It cannot write other lines of the same two pages:

- `l ch` or `al ch` stands there 18 times. No ring has `ch` after `l`.
- `l q` stands there 6 times and `l t` twice (`ltsh`); the wheel has neither.

The wheel has the neighbour for 104 of 154 `l` (68 %). With the items dealt again on the rings it is 60 % on average, and 327 of 2000 dealt wheels do as well. On all of language B it is 59 % against 55 %, and 29 of 100 dealt wheels do as well.

**Condition:** what follows `l` is not its neighbour on the ring. A model must write `l ch`.

## `l` before `k`

Counts in language B (`counts_after_l.py`; RemoteFox's reading where he has one, ZL elsewhere). First sign of a word, `k`/`t`:

| space | after `l` | after the rest | `l k-` with the words of the line shuffled | `l t-` shuffled |
|---|---|---|---|---|
| uncertain | 137/13 (91 % `k`) | 90/50 (64 %) | 12.2 | 6.6 |
| certain | 155/69 (69 % `k`) | 302/221 (58 %) | 93.1 | 66.6 |

Inside a word `k` follows `l` in 92 % of cases (983/85).

- **Holds:** at an uncertain space between `l` and `k` the share of `k` is the same as inside a word. The counts do not say which way to read it. By I374 a word with `l` in the middle is two words written without a space, so `olkeeody` is more likely `ol keeody` than the other way round.
- **Open:** at certain spaces a smaller excess of `l k-` remains (0 of 200 shuffles reach it). The excess is about 60 places, few enough that misread spaces in ZL could still make it. On the two pages read from the scan there are only four such places, all with `k`: `dol kaody`, `ol kcheeky`, `shol kedy`, `cheol kal`.
- `t` after `l` stands about as often as chance gives at certain spaces. So `l` does not choose between `k` and `t`; it goes together with `k`.
- What follows the `k` does not support reading on along the ring: after `l`, `kee` is somewhat more frequent (33 % against 27 % after `o`), `kar` is not (7 % and 7 %).

## Hypothesis for the next model (untested)

By certain and uncertain spaces together, words in `k`, `sh` and `ch` follow a word in `l` more often than chance (2.8, 1.5 and 1.4 times), words in `q` and `p` less often (0.5 and 0.3 times).
So `l` might belong to the word on its right, as a front piece in the same slot as `qo`: `cheo|l kal` beside `qo kal`. The slot holds one piece, which is why `l q` is rare.
Against it stands I374: after a cut behind `l` both halves are words of the book in 0.88 to 0.90 of cases, so `l` ends the word on its left.
A model of this kind would write a word as a front piece from that slot and the rest, and would have to read a line the same way with `ol keedy` and `olkeedy`.
