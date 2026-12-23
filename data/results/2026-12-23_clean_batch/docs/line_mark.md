# Is the extra sign before the first word of a line a setting?

23 December 2026. Not shown. The trace that appeared belongs mostly to the first word itself.

## Question

By RemoteFox the lines do not start from the same place and the setting changes. The reader then has to learn the setting from somewhere. The first word of a line often has an extra `d`, `y` or `s` before a common word (A21, A25), and RemoteFox took such a letter for a setting (10 November 2026, quoted in I340).

If the sign is a setting, the hand begins at a like place after a like sign, and the next words of two such lines agree more often. The first word is left out, because the sign goes with the word it stands on (E14).

## Test

`counts_line_mark.py`, language B, 1933 lines inside paragraphs, 794 with an extra sign (`d` 319, `s` 252, `y` 223). Pairs of lines on one page, compared only at the same distance in lines. Agreement of words 2 and 3, same sign minus different sign, in points; 1000 dealings of the signs inside the page:

| | difference | dealt | reach it | IT |
|---|---|---|---|---|
| whole word | +0.15 | -0.04 | 193 | 335 |
| first sign | +2.15 | +0.17 | **11** | **0** |
| last sign | +2.27 | +0.23 | 32 | 102 |
| tall sign, run of `e`, head, tail | | | 180 to 467 | 262 to 357 |

The first sign stands out. But the extra sign goes with the kind of the first word, and the ending of a word acts on the beginning of the next. With the signs dealt only among lines whose first word ends alike:

| | difference | dealt | reach it | IT |
|---|---|---|---|---|
| word 2, first sign | +2.58 | +1.64 | 149 | 168 |
| word 3, first sign | +1.71 | +0.19 | 63 | 45 |

Most of it is gone. What is left in word 3 is weak, one of six looks.

Planted settings (every sign has its own list of 17 words for words 2 and 3) are seen by the whole word in 24 of 24 texts when they hold in half of the lines, in 13 of 24 when they hold in a quarter.

**Condition:** the extra sign does not send the hand to a short list of places, not in half of the lines or more. A model that takes the setting of a line from this sign has to say why the next two words do not show it.

Limits: only `d`, `y`, `s` before a word that stands elsewhere in language B; a setting that opens many places instead of a few would not be seen; the reader may take the setting from another place, for instance from the line above.
