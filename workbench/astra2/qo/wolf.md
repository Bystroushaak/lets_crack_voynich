# What the wolf demonstrates

[Eight Czech sheets](out/al-lupo.pdf) · [two-disc key](readwolf.py) ·
[one moving circle](finger.py) · [initial question](literal_end_plan.md)

## A constraint obtained from the neighbour

The relevant line is f108v.40.

> daiin sheeal qokeedy qokeedy qokeedy qotey qokeey qokeey otedy qotaiin

Use one ordinary output per input letter, taken from a forward inner
cut on f57v. Only the exception at 53 can write q. A reader must
be able to undo joined writing. Check both edges of the words against
all allowed cuts in both ZL and IT. [Four words](out/literal_words.tsv)
on this and the following line require e, y, d and k as separate marks.
These are sheeal, the first qokeey, dshedy and kar. Any additional
ordinary mark that simply joins some of these has a short permanent
collision by the [two-orders argument](eight.md).

Only [three of fourteen](out/literal_paths.tsv) cuts of qokeedy remain.
They end in four separate strokes e, e, d, y. At the beginning take
`q · o · k`, `qo · k` or `qok`. In the source the same four letters
A A B C have to recur three times, with gaps of one, two or three
letters. The earlier e in sheeal requires another A three to six
letters before the first A. This is a necessary condition even if
the scribe can write any of the three q lengths on each visit.

[Searching 8,909,036 folded letters in 43 books](out/literal_books.tsv)
gave [two hits](out/literal_hits.tsv) before the sheeal check.

| Book and zero-based offset | Three endings with the two gaps separated | Source words |
|---|---|---|
| Anonimo Romano, Cronica 83833 | `llic aua llic o llic` | quelli cavalli colli quali |
| Sacchetti, Trecentonovelle 54293 | `lluf oa lluf oa lluf` | al lupo al lupo al lupo |

Neither has the required l in front. The scan found 216 planted
cases in a comparison with a literal search. One independent shuffle
per book had zero triple hits. The repeated cries in ordinary prose
explain why this pattern can be much rarer in a letter shuffle.

Dropping the requirements from the following line makes the search
much easier. The [24 ordinary inventories](out/wolf_tables.tsv) for
the line alone admit longer contacts such as dy. The more generous
[book screen](out/wolf_books.tsv) gives 3,684 matches at the triple,
38 including sheeal and qotey and zero when both qokeey words are
added. The corresponding shuffle totals are 3,499, 8 and 0. This
last calculation requires the same ordinary contacts throughout
the selected line.

## Put a real input under the hand

On [the fitted card](readwolf.py) the 17 input letters are
`b f c d g o r h i l m a n s e t u`. The output opposite a at its
ordinary place is k. For l use e, for u use d, and for f use y.
The agreed alphabet contracts p to f. Every letter normally uses
its printed mark. When the input is already at the top line, write
qo and bring b to the line. On the other turns put a finger on
the backing sheet beside the chosen sector. Turn b to the nail.

| Letter at line | Input | Written | Next at line |
|---|---|---|---|
| b | a | k | r |
| r | l | e | e |
| e | l | e | o |
| o | u | d | r |
| r | f | y | o |
| o | o | qo | b |

The repeated unit starts *after* a q stroke. The spaces in the source
and on the page need not line up. Starting the two-disc version at
outer 33 and inner 1, the selected 21 letters `re al lupo al lupo
al lupo e` from the end of gridare through the following e produce
`al qokeedy qokeedy qokeedy qot` and return to 33. Reading the joined
output gives exactly the folded source. The letters immediately
outside in the book are both a. [Continuing the fitted reading of
the line](out/wolf_words.tsv) requires l on both sides. The rest is
unsupported. An initial setting for a fragment has to be supplied.

```sh
python3 finger.py --key wolf
python3 finger.py --key wolf --start 1 --decode keedyqo
python3 readwolf.py --start 33 --encode "re al lupo al lupo al lupo e" --trace
python3 readwolf.py --start 33 --decode "al qokeedy qokeedy qokeedy qot" --trace
```

Every qokeedy followed immediately by a q in joined writing needs
`allufo` on this key, for **every** initial position. The
[agreement runs](out/wolf_sites.tsv) supply 102 such sites, thirteen
on f108v. [The books](out/wolf_supply.tsv) supply five in Sacchetti
and at most fifteen in any one book. This comparison assumes distinct
passages in the same source, without reuse. A change of alphabet or
source between sites invalidates the comparison.

## How many positions does the writer need?

The [finger test](finger_plan.md) asks what can be done without
remembering two separate settings. With outer s, returned inner h
and the exceptional contact at 53 the sector at the line is
`P = 53 + h − s` around the circle. An ordinary contact p gives
`P + H − p` where H is the ordinary return. A q contact puts the
return of the chosen quarter at the line. The one-disc implementation
uses a rotated list of physical sectors and a finger index. It does
not call the two-disc transition to make the move.

[Comparisons](out/finger_checks.tsv) cover every input, ordered pair
and 1,200-letter round trip from every legal initial pair of settings.
The wolf uses 68 starts. The other four cards use 272 each. Grouping
states with identical future outputs leaves seventeen classes on
the wolf. The 68-position cards for ad uno and the two ligatures of
qor need all 68 classes. Each [pair of distinct classes](out/finger_witnesses.tsv)
has a distinguishing source of at most three letters. This count
measures different settings on a deterministic writer with no extra
memory. One moving object suffices even for 68 settings.

[Returning to one fixed copy after every q](out/finger_controls.tsv)
changes 51 of 1,156 next settings on each 68-place example. Both
the first and second outputs still agree. Later text exposes the
wrong return. For the wolf this simplification is exact. Reversing
the direction of rotation is a separate negative control. These
are simulations of hand motions. Timing and human errors were
not measured.
