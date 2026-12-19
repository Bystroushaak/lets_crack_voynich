# A compulsory q in the wrong place

[Seven Czech sheets with scans and two cutouts](out/kdy-prijde-q.pdf) ·
[record of the successive questions](zero_plan.md) ·
[small checker](eight.py) · [its only data file](out/eight_sites.tsv)

## The class of procedures

1. The source has seventeen distinct letters, in an arbitrary order
   on a circle. Four copies of each occupy one residue modulo 17.
   A fixed ordinary output for a letter is a forward slice of a single
   entry on ring 3 or 4 in the VM2 reading of f57v.
2. Whenever any copy of the input faces position 53, the scribe **must**
   write the exception starting with q. For each occurrence grant the
   scribe every possible cut of the entry at 53, independently of other
   decisions. This is more freedom than a reader would usually have.
3. Bring the chosen letter to the reference point. Return the small
   disc to the same position modulo 17 after each stroke. An arbitrary
   change by whole quarters is invisible to this test. The marks must
   permit unambiguous reading of arbitrary joined inputs, from every
   setting. Ignore spaces and line ends outside each tested passage.
4. The key stays the same on the sites being compared. Input spelling,
   starting settings, previous text and source languages are free.

These assumptions pick out one family. An outer ordinary contact, a
choice of ordinary output by setting, a visible reset within a passage,
a source dictionary, or an extra spelling rule can change the argument.

## What the hand does

The sector under a fixed line is the letter that would produce q.
For an ordinary letter at place p put a nail on the backing sheet
beside p. Turn until the home H reaches the nail. If the letter was
already at the line the stroke would have been exceptional. Let P be
the sector currently under the line. An ordinary stroke changes P to
`P + H − p` modulo 17. A q puts H under the line.

Give each ordinary mark the step `p − H`. Starting just after q, keep
a running total. A multiple of 17 on any **nonempty** prefix means
that the last p was already under the line *before the turn*. That
letter would have produced another q. This calculation only detects
impossible readings. Surviving it does not give a writer or reader.

## Which marks are separate?

[Six frequent spellings](out/eight_anchors.tsv) force eight marks even
when ambiguous cuts are retained. For example, cheey can take che or
ch first. Both ways still require separate e and y. No admissible
contact can straddle either edge of a counted occurrence. The test
allows unknown signs beyond either end of a clean run.

| Word | Forced here | Occurrences |
|---|---|---:|
| okaiin | o, k | 139 |
| otaiin | t | 100 |
| cheey | e, y | 106 |
| chdy | ch | 105 |
| dol | d | 64 |
| lchedy | l | 83 |

Could one also use ke for another input distinct from the separate
letters for k and e? The two inputs corresponding to `k · e · ke` and
`ke · k · e` would write the same thing and end in the same position.
Choose a start avoiding an exceptional contact in either sequence.
Each step forbids at most one start modulo 17. The last cumulative
step is the same. In general two such orders of length n forbid at
most 2n−1 starts. [All 38 longer inner marks](out/eight_long.tsv)
made of these eight units have n at most eight, counting the longer
mark itself as one extra stroke. A start always exists. The final
residue is identical. With fixed ordinary contacts and return copies
the full final positions also agree. Even if a rule remembers the
quarter, the two words alone are identical to the reader. Both can
continue for arbitrarily many ordinary strokes by avoiding the one
exceptional input at each step. A separate indication of the end
setting or of stroke boundaries would supply extra information.
No piece ends with a lone c or starts with h.

## A reproducible contradiction

The panel was selected during exploration. [The extraction](eight_data.py)
takes every unambiguous agreement run of ZL and IT. At each qo word
extend over whole words in the broader vocabulary of fourteen units.
Shorten until no allowed piece crosses the right edge, even with
unknown material outside the run. Use the resulting passage when only
the eight marks follow q. This gives 1,585 sites on 174 sides, 460
spaced forms and 453 joined forms. Of the 1,585 sites, 1,200 have one
word, 294 two, 66 three, 17 four and 8 five.

An initial q may cover q alone, qo, or qok where present. The letters
ar in qokar do not occur in the eight-mark panel. Try all placements
of eight distinct steps in the seventeen residues, **even off f57v**.
A qoo beginning rules out a zero step for o. Multiplication by any
nonzero residue preserves every zero test, so set o to one. Each
count below represents sixteen assignments before normalisation.

| Maximum words kept at each site | Joined prefixes | Surviving ratios |
|---:|---:|---:|
| 1 | 157 | 5,346,742 |
| 2 | 436 | 800 |
| 3 | 453 | 1 |
| 4 | 453 | 0 |

For three words, removing both demonstration rows before enumerating
leaves 451 joined prefixes and the same single answer. In the order
`o k e y d t ch l` it is `1 8 7 13 0 4 14 3`. On the next two rows
there are only two choices for the first stroke.

| Passage | Start q | Start qo |
|---|---|---|
| f84v.13.6 `qotedy dokedy dol lkeey` | 34 on k of dokedy | 68 on k of lkeey |
| f114v.15.8 `qotody cheol kchedy ldy` | 102 on the last y | 51 on k of kchedy |

The [full sums](out/eight_last.tsv) also give two five-word failures.
The checker reads only the TSV and the Python standard library. The
[other enumeration](zero_free.cpp) drops a partial assignment as soon
as every permitted cut has already failed. The unnormalised run on
the complete selected panel leaves 16, 240, 2,368, 17,920, 49,824,
37,808, 2,192 and 0 partial assignments in turn. It covers the full
980,179,200 possible injections by pruning.

[Removing each page side separately](out/eight_omit.tsv) never saves
the model. ZL and IT also fail separately. A [second extraction](out/eight_front.tsv)
stops before the first word needing a ninth mark. It admits additional
beginnings, 2,300 sites and 618 joined forms. Keeping up to two words
leaves 133 ratios and three leave zero. Therefore four words are a
convenient demonstration on a selected panel. There is no inferred
historical reset period. See [the complete counts](out/eight_counts.tsv).

## Two simple changes to the motion

Give the writer a fixed home A after an exception and a constant step
G on each visible space. Start the sum at H−A and add G at spaces.
Only an ordinary stroke tests the sum. There are 289 pairs of offsets.
Scaling gives nineteen cases, one zero pair, one space-only case and
seventeen with the initial offset set to one. [All cases](out/eight_joint.tsv)
are tested on the same passages. The larger eight-mark panel leaves
zero ratios with only the space adjustment, three with only the
different home and fourteen allowing both. Each is lifted through
all 17 homes and 16 scales. [Two placements](out/eight_slots.tsv)
are compatible with the real inner cuts.

| H | A | G | Place of t | Completions through fourteen marks |
|---:|---:|---:|---:|---:|
| 9 | 2 | 0 | 3 | 1 |
| 5 | 10 | 7 | 1 | 0 |

For a complete fixed alphabet, place 15 has to supply an ordinary
output. Its four copies of y in R2 are 15, 32, 49 and 66. The only
inner choices are t, to, tod and todal. The [additional example
dam](out/zero_common.tsv) forces a as well. Separate t, o, d, a and l
rule out the three longer marks by the same two-orders argument.
Neither placement puts t here. The four physical contacts are shown
on sheet 5.

There is also a test independent of filling every slot. On the first
placement, e sits at home and leaves the disc still. The only extension
through fourteen marks in sector order is
`s aiin t l m r a sh e o – k ch y – – d`. Add clean beginnings up to
the first unknown mark even inside the next word. Omit the case
`qo kaiin` where a space could fall inside the initial command.
On 3,441 sites the first eight known marks already give one
[obstruction](out/eight_blockers.tsv) on f107v.8.7,
`qotedy ltedy otedam`. With q the fatal y is in ltedy. With qo it is
the first o of otedam. The same o has moved from the front to the end
of the sum. Both totals including the initial seven are 68.
[Adding sh and the remaining marks](out/eight_extensions.tsv)
eventually gives 130 misses.

Even allowing arbitrary positions, the union of 2,063 spaced beginnings
on the extended panel eliminates all nineteen offset cases by the
ninth mark. This last result assumes the [larger ordinary
inventory](out/zero_common.tsv). The [paper replay](eight_hands.py)
uses list rotation, and the [physical check](eight_slots.py) compares
its stops with the modular calculation.

## Scope of the evidence

The arithmetic is conditional on the written contacts, the reading
requirement and the movement above. The two example rows were found
after looking. Dropping them is a robustness check. The test does
not estimate a probability of deliberate encryption, identify the
purpose of the diagram, or test a moving choice of pointer. A single
fixed return modulo 17 is particularly restrictive. Several settings
that look different on the page have exactly that same restriction.
