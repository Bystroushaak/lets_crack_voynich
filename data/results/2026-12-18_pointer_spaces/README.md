# Can the I588 reader recover missing spaces? (I590)

```toml
datum = "2026-12-18"
jmeno = "pointer_spaces"
rodina = "astra"
co = "Hide spaces under the fixed I588 rule and count which inputs survive."
otazka = "Does the writing determine the input even when the word boundaries are lost?"
mira = "Paths, distinct input strings, space positions, single edits and endpoint-preserving changes."
nula = "A counterexample suffices for uniqueness. Compare the same signs with recorded spaces and with partial boundary information."
kontrola = "Direct I588 reader on all two-space placements of 832 triples. Original writer replay of collisions. Separate odd-folio vocabulary screen."
skript = "data/results/2026-12-18_pointer_spaces/line.py"
verdikt = "no"
vysledek = "With the starting pointer, word count and input length given, f40r.5 still admits 1279 input strings. A single space shift changes the input on f80v.22 and rejoins at the next piece."
fakta = ["I590"]
commit = "da9bf29e"
skripty = ["data/results/2026-12-18_pointer_spaces/collision.py", "data/results/2026-12-18_pointer_spaces/line.py", "data/results/2026-12-18_pointer_spaces/space.py", "data/results/2026-12-18_pointer_spaces/swaps.py", "data/results/2026-12-18_pointer_spaces/triples.py", "data/results/2026-12-18_pointer_spaces/verify.py", "data/results/2026-12-18_pointer_spaces/vocabulary.py"]
soubory = ["anchors.tsv", "changes.tsv", "collision.txt", "collisions.tsv", "line.txt", "places.tsv", "plan.md", "summary.tsv", "swaps.tsv", "swaps.txt", "triple_summary.tsv", "triples.tsv", "triples.txt", "verify.txt", "vocabulary.tsv", "vocabulary.txt"]
data_v_gitu = true
vyplneno = "18 Dec 2026"
```

The answer depends on what the reader can see. With all spaces
in the IT reading of f40r.5, [I588](../2026-12-18_pointer_handoff/README.md)
has one path. Hide just the location of the break between `qokchd`
and `ar`, leaving one break in that pair, and `qokch dar` works too.
Both readings finish on pointer 3, with the same number of inputs.
The two inputs for the last three signs change from 10 and 3 to
7 and 12. Even a known continuation cannot distinguish these two
histories from the pointer. A constraint on the input language might.

[Try both readings](../../../remotefox/astra/working_machines.md#hide-the-spaces)
· [Full traces](collision.txt) · [Plan](plan.md)

## Which spaces matter on f40r.5?

Use the eleven words ending in `dam` in IT and canonical REVA.
ZL has `dag`, which fails under I588. Dropping that word gives the
same counts below for the shared prefix, with ten words and 26 inputs.
I588 selected this example for its length. It is a test of the
reader on a known success.

| Information supplied for the full line | Paths | Distinct input strings | Distinct ways to place spaces |
|---|---:|---:|---:|
| Signs alone | 604,016 | 290,320 | 189,280 |
| Start on 4 | 340,480 | 164,000 | 189,280 |
| Eleven words | 15,520 | 12,247 | 6,772 |
| Eleven words, start on 4 | 9,819 | 7,730 | 6,772 |
| Eleven words, start on 4, 28 inputs | 1,806 | 1,279 | 1,561 |
| Recorded spaces, no other hints | 1 | 1 | 1 |

A path includes the initial pointer, input slots and word breaks.
An input string retains just the sequence of slot numbers. There
are no probabilities or letter names attached to them. Counts give
the range of choices without a model of the plaintext.

Count signs from one, treating `ch` and `sh` as one each. Of 37
possible breaks in 38 signs, only three must be present in every path.
They follow `okol` (18), `chedy` (24) and `or` (35).

Tell the reader there are eleven words. The smallest sufficient
set of positive clues is unique. Mark a space after signs **5, 10,
14, 29 and 31**, shown by slashes below. The reader can recover the
other five breaks and all inputs without knowing the starting pointer.

    lokar / qokar / okar / okololchedyqokchd / ar / arordam

The clues only say where a break must occur. Without the word count,
requiring even all ten recorded breaks still permits 8,489 further
paths that insert extra spaces. In a separate test, fix every other
break exactly. Removing one works in 3 of 10 cases, adding one in
4 of 27 and moving one in 26 of 270. Of the 20 one-sign moves, only
29 to 28 works. These edits are hypothetical.

[Counts](summary.tsv) · [Positions](places.tsv) · [Minimal clues](anchors.tsv)
· [Every single edit](changes.tsv)

## Three words at a time

Take only even-folio windows with one path under I588 given the
recorded spaces. These are a small selected subset of the book.
Keep the number of words at three. The first pair of counts below
gives the windows with only one placement of both breaks. The next
pair counts windows with just one input string.

| What else is known? | ZL spaces / 435 | IT spaces / 397 | ZL inputs / 435 | IT inputs / 397 |
|---|---:|---:|---:|---:|
| Nothing | 127 | 111 | 130 | 113 |
| Initial pointer | 153 | 137 | 157 | 140 |
| Initial pointer and input length | 190 | 169 | 196 | 174 |

For each window try moving just one space by one sign. Require each
spacing to have a unique path, different input strings, identical
lengths and the same initial and final pointers. This works in
**122 ZL windows on 102 lines** and **118 IT windows on 98 lines**.
Windows overlap. ZL and IT transcribe the same manuscript.

As an exploratory check, require every word in both versions to
occur on odd folios in the same source, using P lines and excluding
f57v and the unnumbered fRos. Denominators count windows whose
original words meet the threshold.

| Minimum occurrences of each word | ZL with a surviving move | IT with a surviving move |
|---|---:|---:|
| 1 | 28 / 379 | 31 / 346 |
| 5 | 6 / 284 | 5 / 260 |
| 10 | 5 / 242 | 5 / 214 |

All ten entries in the last row move `l` and interchange slots
14 and 7. Four locations occur in both sources. For example, on
f80v.22 the two versions are `ol chey dal` and `o lchey dal`.
This tests individual words. It gives no evidence that the two
phrases are equally likely or that a transcriber misplaced a space.

[Windows](triples.tsv) · [Summary](triple_summary.tsv) · [Moves](collisions.tsv)
· [Odd-folio counts](vocabulary.tsv) · [Thresholds](vocabulary.txt)

## Why the ambiguity survives

After pointer 1, writing the next input inside the current word
takes pointer 4. Slot 14 there writes `l`. Ending the word first
lets slot 7 write the same `l` on pointer 1. In the first reading
the space now holds pointer 4. In the second the normal step takes
the writer to 4. So both write `ch` on 4 with slot 12 in the example.

More generally, compare `prefix x / z` with `prefix / y z`. Require
different x and y, identical output from them and the same pointer
on z. Try all four preceding pointers and every x, y and z with the
original writer. There are [20 substitutions](swaps.tsv) indexed by
preceding pointer and slot pair. Fifteen work for every z except
10 and 13, which reset at a space. The other five work for all 17
values because the normal step already lands on pointer 1. The
substituted pieces never use the special q cell. Identical output
also preserves any q lookahead from the prefix. This test moves a
whole piece, which may contain several signs. The two-input change
on f40r.5 is a different way to rejoin.

## Reproduction

From this directory with the project environment and the repository's
`scripts` directory on PYTHONPATH, run the following in order.

```sh
for s in line triples collision verify vocabulary swaps; do python3 "$s.py" > "$s.txt" || break; done
```

[space.py](space.py) builds a graph indexed by output position and
last pointer. A step consumes a whole piece, with or without a break
before it. The q rule sees the next sign across breaks. [line.py](line.py)
checks enumeration against forward counts by start, breaks and input
length, then tests all subsets of the recorded spaces. [triples.py](triples.py)
limits the search to two breaks. [verify.py](verify.py) independently
tries every pair of cuts with the original fixed-space reader. All
[52,893 counts agree](verify.txt). [collision.py](collision.py) replays
both versions of each accepted shift through the original writer.
[vocabulary.py](vocabulary.py) and [swaps.py](swaps.py) are follow-up
checks suggested by the examples.
