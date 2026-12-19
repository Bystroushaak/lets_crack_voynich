# Seventeen copies of qokeedy in a paragraph

[Question](four_routes_plan.md) · [movement and short gaps](route_wheel_plan.md)
· [control plan](crosscheck_grid_plan.md) · [summary over all books](out/four_grid.tsv)

## Freedom given to the reader

Take the seventeen exact X = qokeedy on f108v.34–52. Each source letter
uses one nonempty forward slice of a single VM2 entry. Only outer 53
can write q. A q contact need not be taken at every opportunity.
All letters have distinct fixed shifts modulo 17, with a common return
modulo 17. Allow arbitrary changes by entire quarters, a new starting
position on each line and a choice of source offset in every book.
Require the source to be continuous through the passage.

Grant four possible routes for X. A route specifies the body of
input after the q stroke and the exit. It need only be readable
by the word end. If q follows immediately, that exit determines
the next q input and resulting state. Hence a following X has a
fixed route. No requirement identifies the four routes with
actual quarter boundaries. Duplicated bodies are allowed.

In particular five of the X on .38 and .40 have a following q.
At least two must reuse an entire residual body and following q
input. Use this equality to find candidate locations. Retain the
other twelve X in order, first granting the intervening words
conservative budgets for their lengths. Try all compatible cuts
of X, any acceptable entry for each stroke and one common
assignment of displacements. Then include the short gaps. A pass
is a necessary condition. It need not give a single working reader.

## Placements, with multiplicities

| Last condition imposed | Whole-word budgets | Relaxed budgets |
|---|---:|---:|
| Source placement of the seventeen X | 31,042,378 | 35,183,387 |
| Physical turns for their routes | 188,872 | 198,904 |
| Also chey on .38 | 39,173 | 41,131 |
| Also chey qokeey on .35 | 599 | 599 |
| Also okeedy qokey or okeody qokey on .42 | 0 | 0 |

The second column of counts [allows cuts across spaces](out/spaces/spaces.tsv)
in the lower bounds for intervening material. Only two floors change.
The critical finite passages have their own compatible cut test.
[The independent audit](out/grid_audit.tsv) checks 72,082 groups
of placements in 43 books. The [relaxed audit](out/spaces/grid_audit.tsv)
checks 73,137. Group counts in these audit files differ from
placement counts in the [relaxed grid](out/spaces/four_grid.tsv).
The last [38 groups](out/four_last.tsv) have 410 placements in
Michael Scot and 189 in Torrella. [Dropping .35](out/without35.tsv)
does let some assignments pass the two other gaps.

## One contradiction by hand

Three [Torrella groups](out/torrella_cancellation.tsv) of 33 placements
each can be checked with only three lines. Start just **after** the
first q stroke and include the stroke of the final q. The displacement
sum from 53 back to 53 must be zero modulo 17 each time. The real
[book surroundings](out/torrella_words.tsv) are kept separately.

| Manuscript interval | Folded source interval in one group |
|---|---|
| .38 words 3–5, X chey X | `abelsu` inside alzabel subordinatur |
| .40 words 3–4, X X | `bordin` inside subordinatur |
| .42 words 6–9, X okeedy qokey X | `abetsubordin` inside alzurgalabet subordinatur |

Subtract the second sum from the third. The remainder abetsu must
sum to zero. The first says abelsu sums to zero. The common letters
cancel, forcing l and t to have the same shift. They are distinct in
the folded source. Exactly the same argument works when the shared
tail is bordi or bordina. The [other groups](out/short_core.tsv)
need additional conditions. This short argument accounts for 99
placements, separately from the full elimination.

A change of the return residue, a fifth reading, a jump in the
source or a different book can change the test. The [full-line
experiment](line40.md) asks what can be done without the three short
gaps. The [fitted four-home key](four_homes.md) gives a physical
example of how the ambiguity arises in the first place.
