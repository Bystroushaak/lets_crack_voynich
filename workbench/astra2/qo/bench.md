# Can the writer finish f66r.55?

Start with [the three final sheets of the paper exercise](out/ella-stella.pdf).
The earlier [one-home disc](lines.md) has ch and t. It has no cth.
I575–I577 compare bench forms in different positions. Here a specific
spelling choice has to work in both directions with the same letter
movements, word boundaries and line turn. The rule was picked after
seeing chctho. [Plan and follow-ups](word_gate_plan.md).

## The whole-word problem, independent of the wheel

Count occurrences in unbroken P lines of equal word counts in ZL and IT,
outside f57v, f66r and fRos. Require the word, both boundaries, certainty
and a single reading to agree. The two sets below occur among 16,663
words. Positions on the right are examples, numbered from one.

| Joined | Count | First expansion | Second expansion | One letter |
|---|---:|---|---|---|
| chcthy | 56 | chtchy, 1, f105v.14.10 | chchty, 1, f78r.30.8 | chty, 5, f10r.2.4 |
| chckhy | 72 | chkchy, 1, f16v.11.2 | chchky, 1, f76v.37.6 | chky, 7, f46r.8.6 |

Suppose ckh always expands internally to one of k ch, ch k, or k.
In every case the **entire** expanded word already occurs in plain
writing, even on a side which also has chckhy.

* f16v.10 has chckhy and f16v.11 has chkchy. ZL and IT agree on
  `ykchy chckhy otain cthor cthy`. Earlier `chy dy` versus `chydy`
  places chckhy at positions 5 and 4. The example on .10 is additional
  evidence outside the 72 above.
* f76v.21.4 has chckhy and f76v.37.6 has chchky.
* f46r.8.3 and .6 have `chckhy shy shdy chky` on a single line.

See [the six pairs](out/bench_pairs.tsv), [one_pairs.py](one_pairs.py)
and the crops on page 9. These are transcription distinctions.
Different interpretations of marks remain possible. The t alternatives
show the same four writings on the whole sample. A fixed expansion
and a deterministic writer seeing only the whole ordinary input word
cannot cover all four. For k, adding the side does not fix that.
Allow a choice between joined and open writing and the **reader** can
still recover one input. Neither choice needs to change the net motion.

## One actual rule for the hand

[one_bench.py](one_bench.py) reads left to right. After an ordinary
ch or sh, join the next t ch as cth. Alternatively fix ch t or just
t once for both people. Optional `--also-k` extends the same rule to k.
A completed join cannot activate another one. Stop at word boundaries.
The writer can inspect one following letter at this point. These are
internal strokes, so the q exception cannot intervene. Move the disc
for every underlying letter. Expand and re-encode on reading.

Using [the exact printed numbers](one_home.py), all 19 words of
f66r.54–56 round trip in both versions for every one of 68 starts.
RemoteFox, paper and ZL have choekeey, IT has choekchy in .55.
No source letter names enter the feasibility test. The demonstration
uses invented ones. The sources end in `uclts teo cltuo`.

| Reading | Before chctho | Expansion at cth | Input | After chctho | After rotaiin | Start and end of .56 |
|---|---:|---|---|---:|---:|---:|
| RF | 27 | t ch or ch t | mrmt or mmrt | 39 | 63 | 45 |
| RF | 27 | t | mrt | 5 | 29 | 11 |
| IT | 2 | t ch or ch t | mrmt or mmrt | 14 | 38 | 20 |
| IT | 2 | t | mrt | 48 | 4 | 54 |

[All 408 paths](out/bench_three.tsv). Individual ordinary turns add.
Order cannot affect the net turn of an internal pair. Removing ch
changes it by 34 on this key. The turns of dsheol, okaiin and sheodaiin
add to −140 −45 −155 = −340. This return was seen post hoc. It holds
for [12 of the 245 geometries](out/bench_transfer.tsv). Reassigning
the multiplicities 3, 2, 2, 2, 2, 1, 1 among the 17 contacts gives
[29,064 returns in 2,042,040 assignments](out/bench_returns.tsv).
These permutations preserve the word inventory counts of the last line.

Use the first available command table per geometry without changing
any digits. With two underlying letters, 113 accept both versions,
60 only RF, 18 only IT and 54 neither. With one letter the counts
are 84, 67, 24 and 70. This comparison cannot determine a transcription.
[one_bench_check.py](one_bench_check.py) also checks 117,180 short
round trips, generated inputs and deliberate invalid spellings.

## What breaks elsewhere

With a free start per word the printed disc originally accepts 13,560
of 16,663 occurrences. The three t rules each add 107 while losing
3, 1 and 33. With both letters they add 281 and lose 15, 2 and 133.
[Counts](out/bench_spelling.tsv) and [changed words](out/bench_cost.tsv)
come from [one_spell.py](one_spell.py). One direct example is f10r.4.
It has chcthy and chtchor. Obligatory joining of t ch after ch
would give chcthor in the latter place.

For each eligible joined word take the longest neighbouring stretches
in the same agreed fragment that remain unchanged under all three
rules. Of 107 t cases, 28 have a later q and 10 change the set of starts
between the one- and two-letter readings. With both letters the counts
are 281, 86 and 28. Only [f45r.3](out/bench_45.tsv) changes whether any
start exists. A half turn preserves ordinary opening tests modulo 17.
A subsequent q can expose it. [All excerpts](out/bench_joints.tsv).

`qo chcthy kchol daiin qoaiin` begins with q then o. A single qo
would put the top at 11 and forbid ordinary ch. With q the tops
are 61, 66, 2, 10 for either two-letter expansion. At 10 a single q
admits qoaiin. With one letter they are 61, 32, 36, 44. At 44 the
printed qok cannot spell qoaiin. This gives 37 starts against zero.

[one_44.py](one_44.py) tests the sensitivity to the red digits.
[Shortening just 44](out/bench_44.tsv) breaks a chain across f84v.31–33.
Under the old 5,234 constraints, forcing q or qo at 44 entails changing
13, 14, 28, 31, 44, 46 and 63. [Those seven](out/bench_pins.tsv)
are insufficient. One additional edit at 7 or 25 works. The [four
witnesses](out/bench_new.tsv) cover the two choices at 44 and the two
additional locations. They restore 35 or 34 starts for f45r.3, retaining
all 68 for both versions of f66r.54–56. Eight is the minimum Hamming
distance from the printed table with its geometry fixed. The original
constraints concern **uncontracted** writing. They cannot certify the
new surface spellings.

## A decision at the arrow

[one_choice.py](one_choice.py) lets a reader expand either form.
For a deterministic writer, just after the ordinary ch or sh look at
the number under the arrow. Leave the eligible group open if marked
there, join it otherwise. On the ch t / ch k reading, all 266 short
excerpts containing such a decision can be generated with one
exceptional position. There are 35 possible single positions. Or use
all four copies of slot 14 or 15. With the latter rule `mmea` at 1
gives chckhy and at 15 gives chchky. Both forms decode to mmea.

The two open occurrences have **no preceding q in their fragments**.
The one on f76v has 60 possible positions and the one on f78r has 52.
All 84 decisions with an earlier q in these fragments are joins.
The other 197 joins also have no prior q. A free start is very powerful.

[one_spot.py](one_spot.py) tests 97 policies including always, never,
one position, four copies of a slot, quarter, half and opposite quarters.
Shuffle the spelling in single-decision excerpts within the same raw
word and offset, leaving multi-decision examples and impossible paths
fixed. Of 199 [draws](out/bench_draws.tsv), 165 still admit a perfect
policy and 164 a single exceptional position. The shuffle moves just
two or four actual choices here. All these fits are weak evidence.
[Positions](out/bench_events.tsv) and [all rules](out/bench_writers.tsv).

### What the two missing prefixes do

[one_anchor.py](one_anchor.py) restores both lines. ZL marks the spaces
before oiiin and sy on f76v.37 as uncertain. IT has both spaces.
[All four segmentations](out/bench_spaces.tsv) give the same 37 starts
and endpoint in the printed examples. They remain outside the strict
full-line sample. f78r.30 has clear spacing.

The first line reaches 29 after `qoeedy lchedy chees ol o`.
On f78r.30 the portion `qokey daiin olk` reaches 42 or 60.
These bounds allow arbitrary q lengths. If iiin and ain both move
like aiin, the first decision is at 43 and the second at 18 or 68.
[Actual paths](out/bench_anchors.tsv). With any shared suffix movement,
the remaining difference is 25 or 43 modulo 68 because dal chedy
ololdal contributes −328. Even the slots modulo 17 cannot coincide.
If each i has movement x and n has movement 10 − 2x, ordinary a
moves −30 and aiin still moves −20. The difference remains odd, so
one physical point still cannot trigger both exceptions.

Two spots can distinguish the examples. Before counting endings,
43 and 68 work in 264 of the original 266 excerpts, 18 and 43 in
all 266. [Longer check](out/bench_marks.tsv). The [separate test of
the digit for i](dain.md) puts both impressions under much more stress.
