# What the 24 compulsory contacts would require in the source

[Writer and reader](pointer.md) · [all surviving paths](out/pointer_paths.tsv)
· [original question](pointer_plan.md)

## Two different sets of 43 books

I584 used the `latin` and `italianmed` collections. I563 used `latin`
and `italian`. For a common comparison use the model
tokenizer through `box.sources.corpora.words`, then latin17, with no
breaks inside a book. The normalization differs slightly from the
raw text folding in I584. These totals count letter positions after
folding, without combining books.

| Collection | Books | Letters |
|---|---:|---:|
| latin | 25 | 3,654,824 |
| italian | 18 | 5,254,212 |
| italianmed | 18 | 848,167 |
| Union | 61 | 9,757,203 |

## If the contacts name letters

The first twelve inputs require a four-letter block three times.
[Two scanners](pointer_clear.py) find seven starts including overlaps,
all in the Italian collection. [The original words](out/pointer_spellings.tsv)
include vale repeated three times in Jacopone and iate three times
in Sacchetti. The example in Sidrach includes Roman numerals.
The [positions](out/pointer_matches.tsv) are zero-based. None of the
seven has the required ABAC pattern of slots 1, 4, 1, 8 with one
common alphabet.

Give each pointer a completely independent alphabet. The twelve
can now all pass. The next four contacts are 2.1, 3.15, 4.1, 1.15,
where the first number is the pointer and the second the slot.
Input 13 must equal input 1. Input 15 must equal input 3. The
first condition leaves these three starts.

| Book | Offset | Repeated four | Next three | Fatal mismatch at input 15 |
|---|---:|---|---|---|
| Jacopone | 152167 | eual | eas | s for a |
| Sidrach | 340941 | iiiu | irg | g for i |
| Sacchetti | 123723 | eiat | esi | i for a |

This failure concerns just the selected six words in a contiguous
source. It is independent of the labels and of the eleven possible
flanks. A list of repeated instructions or another book can behave
differently. The [full table](out/pointer_books.tsv) includes one
shuffle per book. [Positive controls](pointer_clear.py) cover
known blocks and known independent letter assignments.

## If a contact instead means a turn

Suppose a scribe keeps a place beside an earlier letter. The distance
to the new source letter chooses a corresponding slot at the active
pointer. This is a more generous test than using the actual spacing
on f57v. Each observed pointer and slot may have any fixed step in
a seventeen-place alphabet. The two observed slots at the same
pointer must have different steps. Different pointers can reuse a step.
A reader adds the step to the remembered position to recover the
letter. Keep the letter labels constant. Allow every permutation and
every initial position. Compare a previous letter, two alternating
positions and the position four letters back. In this part of the
line the last pointer recurs every four letters.

There are 9,755,800 possible starts for 24 inputs. [The screen](pointer_delta.py)
first represents the twenty-four positions as sums of unknown steps.
Two proportional differences of positions vanish together. Test
these pairs directly on the source. For each survivor impose every
equality of repeated letters as a linear equation modulo 17, then
require different letters to have different positions. Also require
the two distinct contacts at a given pointer to be distinguishable.
Try the remaining positions up to a common nonzero scale. The
initial position is arbitrary. [All counts](out/pointer_delta.tsv)
include ordered books and one shuffle per book.

| Remembered position | Pass the proportionality test | Exact positions | Exact in shuffled books |
|---|---:|---:|---:|
| Previous letter | 110 | 0 | 0 |
| Two letters back | 1,039 | 0 | 0 |
| Four letters back | 100,910 | 2 | 2 |

The first two rows fail even before contact differences need to be
checked. Six hundred planted messages tested general and physically
spaced moves. A [second calculation](pointer_four.py) assigns one
unknown position to each source letter and compares successive
differences for repeated contacts directly. It includes 144 known
assignments and 144 further blind recoveries. A successful recovery
here means finding a compatible assignment, which need not be unique.

## Both real matches are in Michael Scot

[The two positions](out/pointer_four.tsv) in *Liber introductorius*
and their [surrounding words](out/pointer_four_words.tsv) are

* 242857, `…folium un[um ponatur sub ascella reddi]t invisibilem…`
* 312349, `…eum [et claudit non valentem sugg]ere mammam…`

The brackets enclose 24 letters after folding. For each position
the observed labels and six movements are forced up to rotation
and a common nonzero multiplier. Normalize the step at pointer
4, slot 1 to one. The dashes in the [two circles](out/pointer_four.tsv)
are unobserved letters.

| Start | 1.8 | 1.15 | 2.1 | 3.4 | 3.15 | 4.1 |
|---:|---:|---:|---:|---:|---:|---:|
| 242857 | 11 | 15 | 12 | 6 | 0 | 1 |
| 312349 | 13 | 9 | 2 | 2 | 11 | 1 |

A single movement for slot 1 already fails because 2.1 and 4.1
disagree. Allow a different zero on each pointer. The distance
from 8 to 15 is seven steps, and from 4 to 15 eleven. Divide the
two differences on pointers 1 and 3 by seven and eleven modulo 17.
At 242857 this gives 3 and 1. At 312349 it gives 14 and 7. Neither
pair agrees even up to sign. No shared equally spaced scale accounts
for either occurrence. The remainder grants arbitrary marks for
the movements again.

## Who sets the four remembered letters?

[Extend each match in both directions](out/pointer_four_edges.tsv)
over every one of the eleven paths, including both flanks. Give
the unused letters and steps every freedom compatible with the
twenty-four central contacts. Carry four positions in strict turn
order or remember the last use of each actual pointer. Neither rule
takes a whole line on any match, even in the shuffled controls.

Now give each switch permission to **replace all four remembered
positions independently**. Two paths survive in the original books
and five in the shuffles. Both real paths are the same 36 folded
letters from `fol[ium unum ponatur sub ascella reddit invisi]bilem`.
The switch offsets are 5, 10 and either 50 or 51, counting EVA signs
with ch and sh each one sign. In both paths the third switch is
inside otedy. The unique word-boundary path has offsets 5, 10 and
48 and still fails.

There is a short test for one physical reset. Compare the first
use of each pointer after the second and third switches.

| Contact | First use after the second switch | First use after the third |
|---|---|---|
| Pointer 2, slot 1, q | u | u |
| Pointer 1, slot 8, dy | o | n |

Rotating all four positions by a common amount leaves q on u
only if the rotation is zero. Then dy would still give o. Yet
the source requires n. In the units above the [required changes](out/pointer_reset.tsv)
on pointers 1, 2 and 3 are 6, 0 and 15. The other path determines
pointer 4 as well, at 7. Even with an arbitrary common rotation
at least two positions in one path and three in the other must
be adjusted separately. This count assumes stable pointer names
and a common source alphabet.

Even allowing the four memories to change places, the two starting
arrangements cannot be related by a single rigid change. The first
reads n, i, r, l. The second requires c, i, i and an extra position.
An injective transformation preserves the distinction of the four
initial places.

One can also [start from where the previous movements ended](out/pointer_rigid.tsv).
Immediately before the middle six words the known positions are
0, 12, unknown, 13. The required positions are 12, 5, 7, 14.
Test all 24 rearrangements, all 17 rotations and even all 16
nonzero multipliers. There is no rotation or reflection that works.
There are [two solutions with a change of scale](out/pointer_rescales.tsv).
At the final interruption one path has four possibilities and
the other has none. No common pair of permutation and multiplier
serves both switches, even giving each one a free rotation. The
multipliers 2 and 12 that occur at the last switch describe
relabelled distances on a circle. They cannot be produced by
simply turning it. A more complicated rule is open.

## What this leaves open

The tests use this geometry, one fixed contact length per pointer
and slot, 17 letters, exactly one input per stroke and all the
stated bounds on resets. They concern these books and these
readings of the line. A rewrite, an input syllable, a different
inventory, a different source or a more elaborate way of remembering
a place can change every result. The suggestive Latin arose in a
large source search. The equally many shuffled matches are an
important warning against reading the brackets as a translation.
