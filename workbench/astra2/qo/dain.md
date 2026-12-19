# One full turn between dain and daiin

[Eight sheets in Czech](out/jedna-otacka.pdf) · [portable replay](one_lap.py) ·
[the printed single-return disc](one_home.py) · [earlier selection](lines.md).
The letter names are arbitrary. Both people are given the input spaces.
The conditional question is whether final **ain and aiin could stand
for the same input with the same motion**, with the writer deciding
which form to put down using only the visible position.

## A check by hand

Use the following words. The positions are one-based. ZL and IT agree
on the selected words and boundaries. Scans are on sheets 1 and 4.

| Location | Ink | Example input from 2 after identifying the endings |
|---|---|---|
| f116r.16.8–9 | qotey dain | atrla uo |
| f81r.22.3–5 | qol ol daiin | ats ts uo |
| f25v.5.5–9 | qochol dol cho daiin daiin | atmts uts mt uo uo |

At the first input in a word a match at the arrow requires a q
command and resets the top to 11. An ordinary mark at p changes the
top by 11 − p. No motion at spaces. Start just after the q command.
Grant any choice of its length independently, even without the red
table. In all three cases only q and qo fit the visible beginning.

* After qo, tey moves −96 and `l ol` moves −28. Either takes 11
  to 51. The third route also reaches 51 before the final d.
  The input for d is then at the arrow. A q command is obligatory
  and contradicts the actual beginning d.
* After q the first two paths move −114 and −46 before d. They
  give `11 → 61 → 23 → 58 → 33` and `11 → 61 → 56 → 38 → 33`.
  Both have four ordinary letters and the same top at the next
  word. The third also reaches 33. Ordinary d takes all three to 61.
  The remaining input is identical by hypothesis. All end at 41.

Thus even a writer who sees the whole current word, the visible
position and the **first letter of the next word** cannot select both
spellings on the first two examples. The next ordinary mark is o in
both. ZL marks an uncertain space after the later ol on f81r, beyond
what this check needs. An arbitrary renaming of the alphabet cannot
change the result. The spelling could depend on an earlier mark,
an additional input distinction, a convention on a particular page
or a free choice. The last possibility need not hurt readability.

## What the hand actually remembers

[Signed sums from the reset to the end of d](out/dain_three.tsv)
change if the hand changes direction. Count increasing top numbers
as positive. For shortest turns, take a half turn in the indicated
direction.

| Ink through the last d | Always decreasing | Always increasing | Shortest, −34 | Shortest, +34 |
|---|---:|---:|---:|---:|
| qotey d | −154 | +186 | −18 | −18 |
| qol ol d | −86 | +254 | −18 | −18 |
| qochol dol cho daiin d | −290 | +526 | −86 | +50 |

If the number always decreases, the first two differ by one turn.
Reset a stone at q and flip it each time the top passes from 1 to 68.
The first and third have three and five crossings. The stone and
the dial now agree but the required endings differ. If the hand takes
the shortest way, the first two have identical signed sums. The
direction and what is reset matter.

## Wider check

[one_dain.py](one_dain.py) uses the [same strict word sample](bench.md).
Only final ain is replaced by aiin. Stop at any other inventory gap
and start a new passage on each q. For each target ending, look only
as far as that word. Allow each passage a free choice of any matching
q, qo, qok or qokar even if a single table could not supply them all.
Different target endings in a passage may even use different cuts
in this relaxation.

On the displayed geometry, 1,093 [target occurrences](out/dain_sites.tsv)
include 78 with one surviving cut. One target is unreachable even
before selecting an ending. Six positions require both spellings
among the single-cut cases. There are [12 conflicting pairs](out/dain_clash.tsv),
including the two pairs with the same complete underlying word above.
All four direction conventions in the table have at least one pair
with equal signed sums on the wider sample. Allowing a different
fixed direction for each of the 17 contacts leaves 128 of 131,072
direction assignments compatible with the **singleton parity
constraints only**. This does not rescue the unreachable path.

All [245 physical settings](out/dain_geometries.tsv) retained by the
earlier line selection have a forced spelling conflict at 4–16
positions each. In 219 settings there is a conflict even for the
same underlying word. Each setting also misses at least one target
irrespective of the spelling decision. The failed targets vary.
Exchange endings within the same underlying word and number of
available cuts. At least two same-word conflicts also occur in
[182 of 199 draws](out/dain_shuffle.tsv). Failure is common and the
construction was chosen after seeing the writing. The examples constrain a proposed writer. The control gives no
reason to call the conflicts unusual.

## A second use for the red digit

[one_ticks.py](one_ticks.py) is a working writer and reader on selected
examples. It keeps both movements when [joining ch with k or t](bench.md).
When a green aiin contact comes up, inspect the red digit under the
arrow. Write ain, aiin or iiin for 1, 2 or 3. Turn just once for
the contact. The reader expands the three forms to the same contact,
then verifies the spelling. The tests include ordinary a before the
three variants, inputs with repeated letters and all starts.

Both of these choices were made **after** tracing f76v.37 and f78r.30.

| Timing of digit | Positions leaving ch k or ch t open | Starts on f76v.37 | Starts on f78r.30 | Starts on f66r.54–56, either version |
|---|---|---:|---:|---:|
| Before moving | 43, 68 | 37 | 5 | 0 |
| After moving | 18, 43 | 37 | 37 | 0 |

In the first case the four tops 29, 66, 24 and 42 give iiin, aiin,
aiin and ain respectively. [Full inputs and outputs](out/bench_ticks.tsv).
The two uncertain spaces on f76v have been checked separately.
At f66r.55 both rules give rotain instead of rotaiin. On the before
rule, qokaiin is impossible from **every** start. The three possible
cuts leave 54, 4 and 11 before the ending. All show red 1.

[one_anchor.py](one_anchor.py) also checks [all six assignments](out/bench_orders.tsv)
in maximal agreed fragments with a candidate ending, excluding any
spelling decision for a bench. In the strict sample, allowing the
three spellings freely accepts 1,873 of 1,882. Looking before and
after accepts 1,500 and 1,568. Simply exchanging the labels for one
and two i gives 1,525 and 1,593. On an additional 557 fragments
extracted from shared edges of unequal-count lines the respective
figures are 553, 464, 482, 469 and 486. High coverage does not select
the intuitive number of strokes.

## A shorter ending that actually moves differently

At f111v.30 try `qetain otain ar lkain`. Only q is possible.
With equal movement the first three words take the top to 56, 48
and 50. At 50 the ordinary initial l is blocked. An entirely free
choice of how many i to put on paper cannot change that.

[one_short.py](one_short.py) grants the short spelling a different
motion. Add any fixed d modulo 17 after each word ending in ain.
Keep the ordinary contacts and initial test, grant a new free cut
at every q and permit a free start at each passage. Only later
ordinary openings can test this extra motion. No fixed red table or
link across lines is required in this calculation. A separate input
or a rule would still have to supply the choice of ending.

For the comparison with exchanged spellings, first hide which words
are short. Of 751 × 17 × 17 × 17 base settings, prefilter only on
prefixes up through the first word with a variable ending. This
truncation is independent of the assignment. Then include the rest
and try all 17 increments. The earlier keys selected with literal
aiin would have given the original assignment a head start. Their
preliminary exchange counts were discarded.

| Sample | q passages with a later word | Masked bases | Zero shift | Successful (base, d) pairs | Distinct bases | Word draws at least as many pairs | Within-side draws |
|---|---:|---:|---:|---:|---:|---:|---:|
| Equal counts, stop at standalone ain | 1,636 | 4,912 | 16 | 223 | 131 | 27 | 121 |
| Equal counts, include standalone ain | 1,638 | 4,849 | 12 | 183 | 118 | 20 | 114 |
| Plus aligned edges, stop at standalone ain | 1,938 | 1,871 | 2 | 32 | 24 | 81 | 38 |
| Plus aligned edges, include standalone ain | 1,945 | 1,844 | 1 | 25 | 21 | 89 | 52 |

Every control column has 199 draws. Reassign only nonfinal positions
within identical underlying words, further restricting to the same
side in the last column. A last word cannot expose its displacement
here. Exchanges concern spelling choices inside the extracted
passages. The controls keep their other words and boundaries fixed.
[Draws](out/dain_shift.tsv), [all settings](out/dain_keys.tsv) and
[misses on the displayed base](out/dain_missed.tsv).

[one_short_check.py](one_short_check.py) moves the physical slots
independently for every reported pass. Recheck all nine bases from
the [245 earlier linked settings](out/dain_carried.tsv) even when a
base fails the masked screen. On equal-count lines, 137 physical
settings have a base passing these within-line requirements with
some d. After adding aligned edges, none do. This comparison does
not certify a common fixed table for the 137. On the displayed
single-return layout no d works even on equal-count lines.
[Witness failures](out/dain_hand.tsv). With one return and no gap
step the only strict within-line alternative is row 341, d = 13
or 14. It already failed the earlier linked selection.


## Two source letters and one turn

[one_echo.py](one_echo.py) asks the writer to look just one letter
ahead **within the current word**. A q opening still takes priority
and consumes one letter. At the ordinary green aiin contact, spell
one o as ain and a pair oo as aiin. Advance once for either. The
reader expands the written form and makes the same single turn.
`--reverse` interchanges the assignments. Pair from the left. The
reader rejects a pairing that the writer would never make.

On the first convention the three inputs from position 2 become
`atrla uo`, `ats ts uoo` and `atmts uts mt uoo uoo`. Under either
convention each excerpt admits 37 starts and finishes at 41.
Neither convention admits `qetain otain ar lkain` from any of the
68 starts. The number of letters on the source side made the
decision possible but left the motion at the blocked l unchanged.

[Checks](one_echo_check.py) cover all 49,368 combinations of a
nonempty word of up to five letters over o, g and t, the 68 starts
and both conventions. Also 1,360 random two-line inputs, planted
patterns and damaged examples. The word sample used above contains
90 dain, 402 daiin and five adjacent daiin daiin pairs. These are
counts in the selected 16,663 words, without any extrapolation.

## One letter past a good reading

Take the actual input `aut ut ad` in Oresme's De monetis. At top 34
the first a is at the arrow. That writes q. After ut the top is
33. The very same a now uses the ordinary green d at 51.
The labels `esbcofghilmundrta` were fitted, including arbitrary
unused names. With a single source letter for aiin,

```sh
python3 one_home.py --names esbcofghilmundrta --start 34 --write "aut ut ad" --trace
python3 one_home.py --names esbcofghilmundrta --start 34 --read "qol ol daiin"
```

The match breaks at **both** edges.

* On the left, f81r.22 starts `qotal chedy`. With q the top after
  chedy is 60. With qo it is 10. Either way a q standing for the
  same input as ordinary d would require 17, 34, 51 or 68. Changing
  the red digits cannot turn 10 or 60 into one of those positions.
  With the printed digits only 10 gives a compatible continuation.
  For both divisions of ol and chedar, 26 starts read the whole
  line under either doubling convention and all finish at 46.
* On the right, the next input in the book is `alienigenas`.
  Its a would give d at 41. The manuscript begins the next word
  with o, requiring u. ZL's uncertain boundary is after this ol.

## How many other matches?

Use the same [61 books and spelling](gate_plain.py) as in the
f66r comparison. There are 2,030,167 model tokens from 25 books in `latin`,
18 in `italian` and 18 in `italianmed`, which includes medical texts
and recipes. Keep the 37 tokens that
fold to empty as barriers. These tests use equality patterns and
distinctness, leaving the names of all ordinary letters free. The
first input at q is written `?` and may equal any other letter.
All 17 letters have a printed q start. Search across row breaks
within each book, retaining the original token order.

For `qol ol daiin` the required form with a single letter at the end
is `?ts ts uo`, with t, s, u and o distinct. [All five hits](out/dain_joins.tsv)
are below. Each was checked with its own complete alphabet and
the physical writer and reader. No hit supplies the next t. With
a pair at the end, `?ts ts uoo` has zero hits even before this test.

| Folded words | Next word in book | Required initial | Actual |
|---|---|---|---|
| aut ut ad | alienigenas | u | a |
| gli li do | unde | l | u |
| mio io ne | uo | i | u |
| mio io te | ne | i | n |
| mio io ue | lo | i | l |

[Counts by book](out/dain_books.tsv) and [selected contexts](out/dain_examples.tsv).
`long` doubles for aiin, `short` for ain and `same` identifies
the two endings. On f25v the last two words in the first convention
require ABB ABB with A distinct from B. The only hit is ecc ecc in
Boccaccio's commentary, at zero-based token 206324. With the other
convention the AB AB pattern has 228 hits. The preceding `dol cho`
has 3,223 possible matches for `uts mt`. Prepend `qochol` and
there are none even with either cut, `?tmts` or `?mts`. Thus
a missing full passage cannot be blamed solely on the ending.

One seeded whole-token shuffle per book gives 12 hits for `?ts ts uo`,
one with the required following letter. The ABB ABB count becomes
three and the AB AB count 7,236. These are descriptive controls.
The books are a small sample of possible sources. Failure to find a
particular sequence there is weaker than a blocked physical move.

## Delete all word order

[one_echo_vocab.py](one_echo_vocab.py) requires a shared alphabet
across the three passages but lets every word come from anywhere
in the same dictionary. Include otar on f116r and the following ol
as a separate word on f81r. Choose a fresh start per passage.
The constraints on the ordinary letters are `uts mt ?tmts ts uo uoo
?trla trgn`. The available uts also supplies a possible ?ts. Both
assignments of the repeated letter require the same vocabulary.

In [14 of the 61 books](out/dain_vocab.tsv) at least one such key
exists. Identifying the endings and requiring only uo gives 35.
The example columns give the names for `utsmo` and `rlagn`, then
the full words for `?trla` and `?tmts`. Each example is replayed.
A key in this count is one assignment to `utsmo` with at least one
completion. The prefix columns through `ol` count `utsm` only.
There are positive plants, broken plants and an independent search
on ten small six-letter vocabularies.

The pooled dictionary of 14,794 forms of length 2–5 gives 6,233
extendible five-letter assignments for the two different inputs.
Keep two-letter words intact and rename the letters independently
at each of lengths 3, 4 and 5. All 199 draws still admit many
keys, from 302 to 2,899. Even the simple `uts mt` link exceeds
all 199 shuffled counts. This control also breaks ordinary spelling
and frequency relationships across lengths. Its gap cannot establish
a Voynich reading. The dictionaries show why fitting isolated words
is easy and why their actual neighbours are worth checking.
