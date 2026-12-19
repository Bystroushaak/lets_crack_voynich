# Following the signs down the margin of f66r

[Question and search choices](qor_plan.md) · [independent reader](readqor.py)
· [line-by-line record](out/qor_rows.tsv) · [contact trace](out/qor_history.tsv)

## The reader

Start with outer 8 and inner 38. Let the active mark be the R2
copy facing 53. It is y at 15. Give each source letter one ordinary
inner mark. A letter facing 53 takes priority, with qokar at the
two p copies and qok elsewhere. Return to the ordinary home 38 after
a normal stroke, and to 4, 21, 38 or 55 in the arrival quarter after
an exceptional stroke. Do nothing at a space or a line break.

Use a single spelling convention for cth. One reader expands this
into t then ch, the other into ch then t. Thus chctho can be
`ch · t · ch · o` or `ch · ch · t · o`. Each convention is fixed for
both hands. No silent choice is left to the reader.

| Line | Active copy at entry | Active copy on leaving | Words |
|---|---|---|---:|
| f66r.54 | y, 15 | d, 3 | 8 |
| f66r.55 | d, 3 | o, 1 | 8 |
| f66r.56 | o, 1 | m, 25 | 3 |

The table shows the tch version with choekeey. The local IT reading
choekchy gives an o at 52 instead. The two transcriptions take 88
and 87 inputs respectively over the nineteen words. The next
heading changes and the next f is not predicted by the example.
The letters recovered by the reader are labels assigned to sectors.
Their joined sequence has no proposed interpretation.

```sh
python3 readqor.py --trace
python3 finger.py --key qor
python3 finger.py --key alt
```

## Did the marks determine it?

The sequence y, d, o was used during selection. [Refitting with y
fixed](out/qor_null.tsv) and distinct following signs admits 21 of
240 ordered choices in the matching first-copy test. A different
definition of the indicator changes the result. [Twenty-four other
eligible lines](out/qor_deals.tsv) give 21 initial words using the
copy at 53, with no preceding label consumed. Of 999 reassignments
261 tie or improve. With the visible arrow the corresponding figures
are 24 and 94. A positive control using deliberately constructed lines
gives 272 with zero ties or improvements out of 999 in both tests.
The signs and the consecutive path are real features of the example.
The other rows do not establish this as the rule of the margin.

## Test a source before assigning names

The [ordinary inventory](out/qor_cuts.tsv) constrains the first three
words. In the relevant family one has endings `eeody eody eody`.
Allow a free first cut of qo or qok, with qok on the two shorter
words. Even granting free names for the letters, [the book test](out/qor_source.tsv)
has only two starts for three words. They overlap the same
`grida amore amore amore` in Jacopone, *Laude*, at folded offsets
192966 and 192967. The matching letter sequences are recorded in
[the cancellation check](out/qor_jacopone.tsv).

After the initial q stroke through the stroke of the next q, both
the first interval and the second must return to 53 modulo 17.
The second is amore. The first is aamore or daamore. Subtract the
common amore. It follows that a or da already returns to zero at the
first ordinary a. That a should have produced q. This contradiction
does not depend on the names of the rest of the alphabet. A fit
to two words would miss it entirely.
