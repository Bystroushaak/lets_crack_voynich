# How local is the incompatibility?

The four-fragment test found no common continuation on 38 and
40. Drop 45 and 52. Reuse the two earlier searches from scratch
at the known bounds 121, 242 and 484. Enumerate the two initial
departures and attach the same liberal inner bridges as before.
Record whether they can coexist in one input window. If yes,
add just the earlier of the two discarded starts, then require
both extra starts individually. Do not select a new key after
adding the third or fourth fragment. The near_tail test has
already used all four. Ignore overlap between the missing
parts, do not impose an extra minimum on the middle row.
Check every surviving pair by a second literal spelling
walk that does not use bind or the prefix length calculation.

A further extension, if feasible, can give each *initial cut*
its own decision whether to spell ee in two turns or one. This
changes the length of an input block, even when two such lengths
then coincide. Cuts remain distinct. If a reader can change that
decision after seeing future signs, this test does not apply.
