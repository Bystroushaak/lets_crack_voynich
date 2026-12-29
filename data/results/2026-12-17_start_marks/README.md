# What does the reader need to know at the start? (I561)

```toml
date = "2026-12-17"
name = "start_marks"
family = "astra"
what = "Recover an unknown starting position or just the message in the reversible I560 examples."
question = "How many opening symbols suffice if the sender may choose any starting position?"
measure = "Minimum number of distinct labels and minimum length of a fixed known input prefix."
null = "No marking, quarter, position within quarter and equal or variable contiguous sectors. Compare separated and joined outputs."
control = "Conflict witnesses, cliques and verified colourings. Independent character comparisons for writer 57. Two hidden-start round trips per test."
script = "data/results/2026-12-17_start_marks/labels.py"
verdict = "partly"
result = "Five labels are necessary and sufficient for all 48 starts of writer 57. The prefix do also recovers the start without an external label. The result is a property of a constructed cipher."
facts = ["I561"]
commit = "5431be63"
scripts = ["data/results/2026-12-17_start_marks/graph.py", "data/results/2026-12-17_start_marks/labels.py", "data/results/2026-12-17_start_marks/cues.py", "data/results/2026-12-17_start_marks/verify.py", "data/results/2026-12-17_start_marks/opening.py"]
files = ["plan.md", "cue_plan.md", "labels.tsv", "labels.txt", "edges.tsv", "practical.tsv", "sizes.tsv", "cue57.tsv", "cues.tsv", "cues.txt", "openings.tsv", "opening.txt", "verify.txt"]
data_in_git = true
filled = "17 Dec 2026"
```

**One of five symbols can tell the reader enough to recover one of
48 possible starting positions.** The text supplies the remaining
information. This is an exact property of [writer 57](../2026-12-17_twospokes/README.md),
a constructed example which fails to read complete manuscript strips.
There is no evidence here linking the five symbols to any particular
signs on f57v or in the manuscript.

## Why a mark might help

The unspaced ciphertext `al` means b from position 2 and t from 56.
Both leave the disc at 40. Any continuation can be identical. In
[one assignment](openings.tsv), position 2 carries mark 2 and position
56 carries mark 4. Now `2al` and `4al` are distinct. These marks are
external labels and do not move the wheel. The reader need only try
the starts bearing the given mark. Each nonempty legal message has
exactly one reading including its starting position.

### Why fewer cannot work

Consider five outer positions, 7, 8, 11, 12 and 26. Pick **any two**.
The table gives two different messages that produce the same writing.
For example, from 7 the input bm and from 8 the input bl both give
`karodylokalteodar`. Even a reader who cares only about the input
must distinguish all five positions before these ambiguities arise.

| Starts | Inputs in that order | Common output |
|---|---|---|
| 7 and 8 | bm and bl | karodylokalteodar |
| 7 and 11 | d and t | dydasl |
| 7 and 12 | d and t | dydasl |
| 7 and 26 | d and b | dydasl |
| 8 and 11 | o and l | sarteodar |
| 8 and 12 | m and e | qokarm |
| 8 and 26 | f and d | sherr |
| 11 and 12 | l and i | sarteodar |
| 11 and 26 | t and b | dydasl |
| 12 and 26 | t and b | dydasl |

Five suffice even to recover the start itself. The assignment is
scattered around the wheel. This is a material limitation. With one
contiguous sector per mark, recovering the message requires **37**
sectors, recovering the start requires **38**. The four quarters
leave 86 conflicting pairs for the message. Just the position within
the quarter leaves three. See [simple partitions](practical.tsv).
For equal sectors the table gives the best rotation for each number
of cuts. For variable sectors, start at every possible cut and take
the longest conflict-free interval each time. Shortening an initial
interval can only leave a larger suffix to cover.

## A second solution without painting labels

Agree to encode the same two known input letters before every message.
Try `do` under the demonstration alphabet. It produces [48 different
openings](openings.tsv), each four to seventeen EVA characters long.
No opening is a prefix of another. Read the opening, recover the start
and continue from the position after those two turns. This consumes
two real strokes. There is no separator or extra label.

No single letter guarantees recovery. Of all 289 ordered pairs, 73
guarantee both the message and the start in writer 57. We selected
`do` by shortest maximum output, then shortest total, then alphabetical
order. It has no proposed historical significance. The [full list](cue57.tsv)
also includes ambiguous examples. A dash in a witness represents an
empty payload. The comparison allows an empty payload after the cue.

### Try it

In the repository environment run `opening.py` with
`--start 2 --encode astra`. The output is
`opaiinrsarfldainltshkealklykarodyk`. Use
`--decode opaiinrsarfldainltshkealklykarodyk` without giving the start.
The result is `2 astra`. For the external marks try
`--method label --decode 4al`. This gives `56 t`.

## How the minimum was checked

Each starting position is a vertex. Connect two whenever the same
nonempty output can occur from both. For message recovery only, require
different inputs as well. A valid marking is a colouring whose endpoints
on each edge have different colours. A clique is a set of mutually
conflicting positions, so its size is a lower bound. [Certificates](labels.tsv)
give a clique and colouring for every tested graph. The bounds coincide.
A greedy assignment sometimes needed a further search. With a fixed
clique colouring, try existing colours and at most one new colour at
each step, since the unused colours are interchangeable.

* The comparison advances both encoders until one has produced more
  text than the other. Advance the lagging side until the outputs
  disagree or end together. The unmatched suffix belongs to a single
  emission. There are finitely many such comparisons. For a cue the
  initial suffix can also come from the cue itself.
* For every reachable comparison that can still end together, choose
  one common completion. If this gives distinct inputs we have a
  witness. Otherwise cancel the common input prefix. The remaining
  difference is uniquely determined by that fixed completion. A
  second path with the same difference at the same comparison need
  not be visited again. [All writer 57 edges](edges.tsv) include
  messages checked by direct encoding.
* An independent [character check](verify.txt) using only the published
  writer table examined 93,041 pairs of partial outputs after different
  first emissions. None reached a shared boundary. For equal first
  emissions, propagate conflicts backwards from differing input letters.
  This recovers all 191 overlapping pairs and 175 message conflicts
  among the 1,128 possible start pairs. It also checks all 306 cues.
  Only writer 57 was independently recounted.

Across the [27 complete distinct tables](sizes.tsv), 21 need five
marks and six need six for message recovery without spaces. Recovering
the exact starting position can require as many as 35. A known two-letter
input works in every table with the choice made for that table.
The sender and reader share the full key and procedure throughout.

## Reproduction

Use this directory, the repository Python environment and scripts on
the import path. The earlier experiments must be present. The graph scripts use NetworkX 3.7. Colour IDs can vary with tie order. The sample decoder uses the saved assignment in labels.tsv. See the
[initial plan](plan.md) and [cue follow-up](cue_plan.md).

1. Run `labels.py` to build the graphs, colourings, bounds and simple partitions.
2. Run `cues.py` to test the [fixed inputs across tables](cues.tsv).
3. Run `verify.py` for the independent check on writer 57.
4. Run `opening.py` with `--out .` for the example openings and
   [1,008 round trips per method](opening.txt).
