# f66r.80: do the frames of the wheel move as one piece?

23 December 2026. No. This was a test of a pattern, not a model: no writer and reader were built, because the pattern did not hold.

## Anchor

`daiin shey qoteoly raiin sheedy shcthy lkeol qokol dkar` (read from the scan)

RemoteFox's hypothesis of 11 October 2026: rings 1 and 3 show one core, `k` and a run of `e`, in four frames, `o kee od`, `l kee ol`, `d ke dar`, `r ke dam`. The fronts `o l d r` are the first four places of the row of seventeen in their order. The last three words of the line have the same core and three of the fronts.

The picture tested here is the agent's: the core stands still, the row slides past it, and front and back of the frame move together.

## Test

`counts_frames.py`, language B, words of the shape front + tall sign + run of `e` + back. Back `ar` includes `dar`, `am` includes `dam`:

| front | `od` | `ol` | `ar` | `am` |
|---|---|---|---|---|
| `o`, `qo` | 12 | **199** | 498 | 110 |
| `l` | 0 | **12** | 35 | 9 |
| `d` | 0 | 0 | 1 | 1 |
| `r` | 0 | 0 | 1 | 0 |

- After `l` the back `ol` is no more frequent than after `o` (12 of 56 against 199 of 819). `od`, the back of `o`, hardly occurs.
- `d` and `r` hardly stand before a tall sign at all.

## Which parts of a word go together

Bits shared by two parts, above what remains when one part is dealt again inside the page (200 dealings; every value is above all of them; IT gives the same to 0.01):

| parts | shared | at most |
|---|---|---|
| run of `e` and back | **0.55** | 1.4 |
| tall sign and back | 0.19 | 1.4 |
| front and tall sign | 0.09 | 1.4 |
| front and back | 0.09 | 2.1 |
| tall sign and run of `e` | 0.08 | 1.4 |
| front and run of `e` | 0.02 | 1.4 |

**Condition:** the run of `e` belongs to what follows it and not to the tall sign. A word splits as front + tall sign + (`e`-run with the back): `qok|eeody`, `lk|eol`, `ok|edy`, not as frame + `kee` + frame. A model must copy the run of `e` and the ending in one move, and may choose the front almost freely.

Limits: on all 12196 words with a tall sign the link of front and tall sign rises to 0.27 (wheel agent, I664), so only the first place of this order is firm. Some of the link is plain spelling (`e` hardly stands before `aiin`); the table does not say why the parts go together. That parts of a word depend on each other is known (I412, I427); here only the place of the cut is new.

## Hypothesis for the next model (untested)

Two places on the wheel: one gives `qok`, `ok`, `ot`, `lk`, the other a tail from behind a tall sign: `eeody` (`oteeody`), `eody` or `eodar` (`teodar`), `eeol` (`lkeeol`), `edar` (`tedar`), `ey` (`otey`), `ees` (`okees`).
The wheel has no tail `edy` or `eedy`, the most frequent ones of language B. After `ok` that is no hole: `oke` of `okeey` and `dy` of `oteeody` write `okedy`. It is one after `qok` ([f66r_54_physical_model.md](f66r_54_physical_model.md)).
