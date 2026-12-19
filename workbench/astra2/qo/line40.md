# Two selected readings of all ten words

[Ten Czech sheets](out/dva-klice.pdf) · [standalone reader](line40.py)
· [every stroke](out/line40_trace.tsv) · [the two edges](out/line40_edges.tsv)

## The same written line

> daiin sheeal qokeedy qokeedy qokeedy qotey qokeey qokeey otedy qotaiin

Both cards use the seventeen folded letters, all 68 positions and
one nonempty forward contact per input. The first card looks up the
two absolute settings, the second the copy facing 53. Start at the
selected pair. A flag can shorten qo to q or disable the command.
Return to the ordinary home after an ordinary stroke, or to the
copy of home in the arrival quarter after a q command. Both readers
handle joined words. [The word table](out/line40_words.tsv) restores
the manuscript spacing for display. Spaces in the source are known
from the book.

| Card | Start | Home | Changes beyond 17 defaults | q flags | Source letters |
|---|---|---:|---:|---:|---:|
| ITEM | 12 and 13 | 13 | 25 | 6 | 33 |
| HABENT | 16 and 25 | 25 | 27 | 4 | 36 |

Both excerpts come from Michael Scot, *Liber introductorius*. Folded
offsets are zero-based. ITEM starts at 334999 with `item animalium
quedam habent corrium c…`. HABENT starts at 335018 with `habent
corrium cum pillo ut equus quedam la…`. The two share fourteen source
letters. The three consecutive copies of qokeedy take `ani | maliu |
mcued` on ITEM and `tcorr | iumcu | mfi` on HABENT.

```sh
python3 line40.py --key item --trace
python3 line40.py --key habent --trace
```

[Verification](line40_check.py) covers 9,248 individual moves, 157,216
ordered pairs and 544 long round trips. The fitted HABENT version
disables q at 34 and 48, signs 172 and 171. This particular solution
was chosen out of five with the same Latin and movement after seeing
those marks. The choice cannot serve as independent evidence for them.

## The next unselected letters

f108v.39 ends in rl. The last stroke of the preceding letter must
end in l. ITEM needs e here, HABENT needs m. Across all 272 states
of each, neither can end in l. On the other side f108v.41 begins
dshedy. The following letters u and n cannot begin a stroke with d
at any of the starts. Continuing directly gives v and che. Both
arguments assume that line ends separate strokes and the source is
continuous.

[Changing the position of the excerpt](out/scot_shift_paths.tsv)
gave 52 preliminary paths. Among seven nearby source word starts the
ten-word fit was possible once at item, once at animalium and
seventeen times at habent before enforcing reading. The keys were
chosen with the line in view. Transfer to [the same 37,616 intervals
as the four-home card](out/line_transfer.tsv) gives 3,307 and 3,263
successes with the selected quarters. Rotating the quarter boundaries
gives equal or higher totals in 19 and 3 of 68 phases including the
selected phase. Many phases alter the text of the demonstration.

## Can one of the paragraph solutions explain this line?

The [separate paragraph screen](paragraph.md) produces candidate
routes before imposing three intervening passages. On .40 the ordered
three returns can be AAA, ABA, ABB or ABC. AAB would require two
different successors to the same route. Allow any matching occurrence
in the same book and a fresh physical assignment for the whole line.
[Of 2,185 candidates](out/line_screen.tsv) in the standard comparison,
197 admit the last eight words, 30 the last nine and 14 the whole
line. A further 31 candidates admitted by the relaxed space budgets
give no complete path.

The [2,056 complete paths](out/line_survivors.tsv) use 497 partial
displacement maps. [Checking each against its possible paragraph
assignments](out/line_anchor.tsv) gives zero shared maps, both for
the ordinary and relaxed space bounds. The optional file of shared
witnesses is written only on success. These constraints refer to the
particular seventeen occurrences and four-route assumptions. They
allow no inference about arbitrary cleartext or changing the key
from line to line.
