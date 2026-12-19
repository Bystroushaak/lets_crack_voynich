# What must happen inside each of the four rows?

The near search admits local alignments in real books. It was very
generous about the three following parts of each line and the input
spacing. Tighten it in two ways. Enumerate *all* alignments again,
including any other positions in a book which had a success. No
reuse of the first witness as if it were the only one.

1. For the distance between the starts of two rows, subtract the
   characters already written in one turn at each marker before
   the exit. For the doubled e variant also subtract the known
   savings on completed e pairs. This only tightens the raw
   upper bound for the visible repeated part. Apply as a discrete
   check, independently of everything except the alignment itself.
2. Keep the known ordered positions within the initial spacing
   and with up to four times the allowance. Match continuations
   within these lines. For .38 let chey take 1 through 4 steps,
   let the next q be a new input with any length and require
   qokeedy followed by qokedy, through their first differing sign.
   On .40 let tey take 1 through 3 inputs and require the following
   qokeey qokeey through their first differences with qokeedy.
   A single y before a new q consumes one step. On .45, allow
   up to six steps for ysheey (seven for eysheey in the fused
   variant), then require qokeal through the
   first difference. On .52 allow up to five for chedy and require
   qokeey through the first difference. Share block assignments
   throughout. Every bridge may choose arbitrary plaintext and
   the length of the following marker. Where a step is marked
   different, its first input must differ.

For qokEdy with E=ee as one labeled contact, an isolated e
differs already at qok, while qokEy agrees through qokE.
For the matched prefixes an edge from a state always writes
the same one unit per one input. All extra joins are outside
these prefixes. There is no test here of a free choice to write
the same input as either e or ee in the same state.

Control with planted paths, negative flanks, brute enumeration
of the anchored pairs on small strings, and explicit local
replay of the Egerton examples. Shuffles already failed the
looser test and cannot gain a match by adding conditions.
This is a post hoc comparison of particular passages.
