# Where does the next line start?

The hand already has the input spaces. Can the two people keep the
same setting across a line boundary? [The first disc](gate.md) and
[the second disc](one_home.py) both keep one visible position. They
are different keys. Neither disc gives a continuous reading of the book.

## The same first word does not tell the reader enough

[gate_rows.py](gate_rows.py) takes complete multiword P lines with the
same words, divisions and unbroken reading in ZL and IT. It excludes
f57v, f66r and fRos. Among [1,116 lines](out/gate_rows_detail.tsv)
only 359 use the inventory, including 217 with initial q somewhere.
All eight minimum tables admit a start for each. None of the 359 has
a unique start. On the printed table of [the f88r exercise](out/trikrat-qokol.pdf)
even the best common start, 47, fits 291. A choice per side fits 354,
with conflicts on four sides. See [the counts](out/gate_rows.tsv).

All [36 successive pairs of covered P lines](out/gate_row_joins.tsv)
in the same paragraphs pass with the disc left still. Only 35 have
consecutive locus numbers. f49v.10 and .12 have a label at .11.
This small and particularly easy sample is sensitive to selection.

A short obstruction from [gate_start.py](gate_start.py) is stronger.
Compare [the allowed starts](out/gate_start.tsv) on the first disc.

| Locus | Line | Starts on printed table | First exception |
|---|---|---:|---|
| f76v.36 | daiin cheol teey lshety okeey qeedy | 20 | q |
| f113r.38 | daiin sheor qoteey daiin okchedy sheos aiin | 29 | qo |

Both first words have input slots 17 and 1 and turn the top by +4.
On the first line the next four words move it by −10, −27, −7 and
+5. On the second, sheor alone gives the same −39. These are turns
modulo 68. From a common start both writers would now see the same
command. The first can take only q. On the second, `q · o · t · e · e · y`
would leave the top at 51 and prohibit the ordinary d beginning the
second daiin. The second therefore needs qo. Joining qoteeydaiin
restores 20 common starts. The actual two lines have disjoint starts
on all eight tables. This rules out a start supplied solely by that
first input word on these keys. A previous line could supply information.

## From complete lines to endings and beginnings

[gate_seam.py](gate_seam.py) keeps consecutive numbered P lines in the
same paragraph according to both transcriptions. Both lines must be
unbroken and their respective word counts must agree. Keep the longest
clear suffix and prefix with matching words, certain boundaries on both
sides and marks in the inventory. Each side of all 662 boundaries can
be read separately on the first disc. Leaving it still joins 646.
The best constant turn joins 650. [Results by turn](out/gate_seam_angles.tsv).

Exchange right fragments within strata defined by the presence of q
on each side and a single versus longer right fragment. The median
is 643 joined across sides and 646 within a side. Respectively 47
and 107 of 199 [draws](out/gate_seam_deals.tsv) tie or beat 646.
A high absolute coverage alone tells little.

Using all 27 settings from the previous full-inventory screen and
even choosing every q length freely, no unchanged setting joins all
662. A constant extra turn allows row 199 with +15 or 300 with +13
modulo 17. Requiring a fixed command at each physical position for
the 2,539 earlier full-inventory chains and 609 linked excerpts kills
[all 4,096 physical choices](out/gate_joint_full.tsv).
[An independent check](gate_joint_check.py) excludes 2,176 with two
pair constraints, 1,881 more using all pairs and 39 with longer chains.

## One sample definition throughout

A fresh [screen](gate_clean.py) uses the **same boundary quality**
inside and between lines. Make a separate passage from each q through
the ordinary words following it. This stage grants an independent cut
and a free start per passage. Try 751 placements, 17 ordinary homes,
17 exception homes and 17 space motions. Then try all 17 line turns
on each survivor with a fresh start per linked example. A gap is
subtracted after each word. The extra line step is added to the top.

| Cumulative sample | Within-line fragments | q passages | Multiword | Surviving settings before joining | Line boundaries | Settings with some constant turn |
|---|---:|---:|---:|---:|---:|---:|
| Equal counts | 4,625 | 2,598 | 1,393 | 264 | 662 | 15 |
| Plus aligned ends | 5,638 | 3,069 | 1,628 | 63 | 1,131 | 0 |
| Plus fragments on interrupted lines | 6,759 | 3,393 | 1,783 | 39 | 1,131 | 0 |

An aligned end agrees from the start or end of a line even though
the full counts differ elsewhere. The last row adds no new line joins.
On the first row no setting passes with the disc still. The 15 bases
give 16 (base, step) choices. On the second row four settings miss
one join each at best. **None of 3,689,663 settings works there even
with free cuts and the best constant line turn.** This statement assumes
the same ordinary signs and rule at word openings throughout.
[Settings](out/gate_clean_keys.tsv), [turns](out/gate_clean_turns.tsv).

[Matched exchanges](out/gate_break_null.tsv) on the first sample
allow a perfect constant turn on all 199 draws in either group.
At least 16 options survive in 183 across sides and 114 within a
side. On the enlarged sample 126 across and 86 within a side allow
a perfect result. The surviving settings need a further test.

## Physical turns, one command per position

[gate_joint.py](gate_joint.py) and its [solver](gate_joint.cpp)
resolve each of the 16 options into real copies. Fix the representative
of the post-q home up to whole-quarter relabeling. Keep all 4,625
fragments. Join through complete middle lines where possible, giving
609 further excerpts from 662 boundaries. Starts are free per excerpt.
The initial ordinary words constrain which slots can be at the top
at the first q. Each subsequent transition must work with a common
command at the position reached. A failed reachability test adds a
constraint on at least one command crossing the blocked paths.

The solver was checked on 400 small exhaustive examples with 220
feasible and 180 impossible. [245 of 11,648 settings](out/gate_joint.tsv)
in nine ordinary placements work. For each, one witness table was
checked by physically rotating the slot list and writing the recovered
input back through all 5,234 excerpts. This counts geometries. A
geometry may admit many tables.

Require the same physical home after every stroke and zero motion at
spaces. Only one geometry works. Row 66, home 11, line step 50 or −18.
[gate_one.py](gate_one.py) compares the two eligible ordinary bases
before the line test, rows 66 and 341. It treats each boundary as a
separate pair for real and exchanged data and keeps the 4,625 fragments.
The same restriction succeeds on [18 of 199 exchanges across sides
and 56 of 199 within a side](out/gate_one.tsv). The observed solution
also passes the linked excerpts. The exchanged pairs do not have a
well-defined longer paragraph.

## The f66r test

[Nine Czech pages](out/ella-stella.pdf) and [one_home.py](one_home.py).
This example uses the **second** disc. At an opening the same exception
test applies as on [the first disc](gate.md). On all strokes bring 11
to the fixed nail. At a line boundary decrease the number under the
line by 18 modulo 68. All the black names and the command table were
added for the experiment. No part of f66r was in the line screen.

On the displayed table every start works for all eight words on
f66r.54. After word 6 all reach 41 and the line ends at 34. Start
f66r.55 at 16. The RemoteFox, ZL and paper reading is choekeey in
word 2. IT has choekchy. The [positions](out/one_lines.tsv) are
shown after the indicated word.

| Word | RemoteFox / ZL / paper | IT |
|---|---:|---:|
| ykeeody | 39 | 39 |
| choekeey or choekchy | 60 | 24 |
| okeody | 55 | 19 |
| chekeody | 1 | 33 |
| qokeey | 56 | 31 |
| dyky | 27 | 2 |

Two identical intervening words transmit the earlier difference.
At 1, `qok · e · e · y` has slots `1 10 10 2`. At 33, `q · o · k · e · e · y`
has `16 12 1 10 10 2`. The names were chosen to give **ella** and
**stella**. Around them the same alphabet gives mleltua and uaea.
Word 7, chctho, is outside the literal inventory in both versions.
A [fixed local contraction](bench.md) completes all three lines in
both readings. The transfer counts below refer to the first 14 words
before adding this rule. The [ending check](dain.md) also uses this disc.

* [gate_transfer.py](gate_transfer.py) checks all 245 geometries.
  Keeping the first witness for each gives 168 both, 63 only RemoteFox,
  3 only IT and 11 neither. Refitting the commands while preserving
  the training examples gives [230 both, 10 only RemoteFox, 2 only IT
  and 3 neither](out/gate_transfer.tsv). The two readings may start
  from different positions in this test. It gives no reliable way to
  choose the transcription.
* [gate_pin.py](gate_pin.py) fixes the single-home geometry and checks
  every position against the training examples. Only [38 of 68 commands](out/gate_pin.tsv)
  are compulsory. At 1 it must be qok. At 33 it can be q or qok.
  Minimizing split slots requires [12 and forces q at 33](out/gate_pin_min.tsv).
  The printed witness uses 16 split slots. With one shared start and
  table for both readings, there are [340 partial paths](out/gate_pin_pairs.tsv)
  and five word pairs in the invented names. They are ella/stella,
  ella/slla, itella/gtella, itella/glla and aella/uella. Path counts
  are not probabilities.
* [gate_plain.py](gate_plain.py) tests the two last ordinary words
  of .54 and first four of .55 as a common substitution. Even in
  the pooled vocabulary of 61 folded books, ykeeody has 11 possible
  words, choekeey 10 and choekchy 423. Neither second word has a
  candidate compatible with the first. There is also no such adjacent
  pair in a continuous folded letter stream. Collapsing ee or dropping
  final y or both still gives no common spelling of the six words.
  [Counts and shuffled controls](out/gate_plain.tsv). This tests
  particular books, a folding and a substitution assumption.
* [one_check.py](one_check.py) checks all 2,312 elementary moves,
  random two-line examples and all 68 starts. The printed key misses
  [five additional aligned fragments](out/one_extra.tsv). At f111r.13
  try `qosheo lchdy lshedy olkeeedy lr al`. After q the pointer shows
  24 before al. The letter of a is there so it must trigger q.
  After qo it shows 16 before lshedy and l must trigger q instead.
  No longer command fits qosheo. This failure survives every change
  of the red digits and every starting position. [Two such traces](out/one_miss.tsv)
  include f106v.13.

The useful distinction is between a writer who can act with just the
current letter, a reader who knows the initial position, and a rule
that can explain the entire manuscript. These are separate tests.
