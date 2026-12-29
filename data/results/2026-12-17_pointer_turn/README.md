# Turn to each input letter before advancing the pointer (I583)

```toml
date = "2026-12-17"
name = "pointer_turn"
family = "astra"
what = "Set a letter on ring 2 to an outer mark. Read ring 1 with the active pink pointer, then advance one pointer."
question = "Can it transmit 17 distinguishable inputs and carry a reading through real prose?"
measure = "Distinct codewords, complete runs and required neighbouring signs."
null = "Hold one pointer fixed, allow all copies or perturb pointer angles and refit the outer mark."
control = "All 3600 marks, odd and even folios, planted strings, round trips, ZL, IT, two bench expansions and a boundary-free factor test."
script = "data/results/2026-12-17_pointer_turn/turn.py"
verdict = "open"
result = "Five settings distinguish all 17 inputs with pairs but none can contain qokee. A specific third-sign repair admits qokeedy only after m, observed at 0/277 known ZL left neighbours."
facts = ["I583"]
commit = "cdf2891c"
scripts = ["data/results/2026-12-17_pointer_turn/distinguish.py", "data/results/2026-12-17_pointer_turn/evidence.py", "data/results/2026-12-17_pointer_turn/example_turn.py", "data/results/2026-12-17_pointer_turn/factors.py", "data/results/2026-12-17_pointer_turn/instant.py", "data/results/2026-12-17_pointer_turn/longer.py", "data/results/2026-12-17_pointer_turn/perturb.py", "data/results/2026-12-17_pointer_turn/preceding.py", "data/results/2026-12-17_pointer_turn/tradeoff.py", "data/results/2026-12-17_pointer_turn/turn.py"]
files = ["distinguish.tsv", "distinguish.txt", "evidence.tsv", "evidence.txt", "example_turn.txt", "factors.tsv", "factors.txt", "instant.tsv", "instant.txt", "key.tsv", "key143.tsv", "longer.tsv", "longer.txt", "pairs.tsv", "perturb.tsv", "perturb.txt", "plan.md", "preceding.tsv", "preceding.txt", "repetition.tsv", "trace.tsv", "tradeoff.tsv", "tradeoff.txt", "turn.tsv", "turn.txt"]
data_in_git = true
filled = "17 Dec 2026"
```

**We can build a reversible 17-letter machine this way. It runs into
a specific problem with qokee.** A small change lets it write qokeedy,
but requires a preceding m. Among 277 ZL occurrences with a visible
previous sign, none has m.

## Try it on qokaldar at f39r.11.9

Keep the outer ring still. Choose a fixed reference at 14.3 degrees
clockwise from the top. Number the pink pointers from the upper left
clockwise. Each quarter has a row of 17 input places. Treat f and p
at the corresponding place as copies of the same input.

1. Choose the next input letter in the quarter immediately clockwise
   from the active pointer's own quarter. Turn ring 2 until that
   letter reaches the fixed reference.
2. Take the nearest outer sign to the active pointer and the next
   sign clockwise. Count ch and sh as single signs. Ignore spaces.
3. Move to the next pointer counterclockwise and repeat.

| Pointer | Input quarter | Input slot | Drawn label | Pointer reaches | Copy |
|---:|---:|---:|---|---:|---|
| 1 | 2 | 15 | y | 223.1° | qo |
| 4 | 1 | 14 | 171 | 226.2° | ka |
| 3 | 4 | 10 | 169v | 268.7° | ld |
| 2 | 3 | 16 | e | 228.4° | ar |

All 17 pairs at each pointer are different. Given the starting
pointer and pair boundary, the [key](key143.tsv) recovers slots
15, 14, 10, 16. The key table uses zero-based inputs, unlike this
one-based walkthrough. The input labels have no assigned Latin
values. Two rays need the nearest-centre rule. Only qo and ar
hit their selected signs directly. [Measured positions](trace.tsv)

The two transcriptions agree on **olkaiin qokaldar cheol**.
Including either adjacent word destroys all readings, even allowing
an incomplete pair at both ends and choosing the first pointer again.
This example was selected to illustrate the procedure.
[Boundary test](example_turn.txt)

## A short obstruction

Try all 3,600 reference marks on the 0.1 degree grid. Try each
fixed input quarter and each constant offset from the active
pointer's quarter. This gives 28,800 settings before choosing a
direction of pointer advance. We require 17 different pairs at each
of the four pointers. If two inputs print the same pair there is no
way to separate them from later turns, since only the pointer is
carried forward.

Only five settings pass. Four grid cells from 77.2° to 77.5°
use the active pointer's own quarter and never print q.
The fifth is the example at 14.3°. It admits qoke in both directions
when partial pairs are allowed. **None admits qokee**, even as part
of a longer string, with arbitrary initial phase and either alignment.
ZL has 773 starts of qokee in continuous readable text. This count
allows crossing spaces. [Settings](pairs.tsv) · [Factors](factors.txt)

Can we fix just one collision? Among tables with exactly one
duplicate pair across the four phases, extend both colliding inputs
by one further sign. Retain the table if the triples differ.
Of 54 choices including both directions, only four allow qokeedy.
They are the same table at 201.3° and 201.4°, in either direction.
Both ar outputs at pointer 4 now extend to ara and aro. All other
outputs still have length two. No pair is a prefix of either triple.

That reader has qo but no ke. Starting qokeedy at a pair boundary
is impossible. Starting inside a piece requires **mq | ok | ee | dy**.
The extra m is compulsory even if the previous sign belongs to a
different written word. The exact locations and the other possible
alignments are in the [neighbour check](preceding.txt).

| Reading | Total qokeedy | No visible left neighbour | Previous y | Previous m |
|---|---:|---:|---:|---:|
| ZL | 309 | 32 | 240 | 0 |
| IT | 304 | 32 | 235 | 0 |

[All sites](preceding.tsv) · [Pair ambiguity](tradeoff.tsv) ·
[Repairs](longer.tsv). The two transcriptions can share mistakes.
These results rule out the tested exact readings as a continuous
explanation of those sites. They leave open changing the key,
a command at the boundary, a different contact rule or extra rings.

## What changes with the freedom to choose a piece?

In [I581](../2026-12-17_all_pointers/README.md) the four arms
shared one setting. [I582](../2026-12-17_pointer_streams/README.md)
put the outputs into separate streams. Here the next input chooses
a fresh angle at **every** arm. For home h and arm p use the
contact at h plus the angle of p minus the angle of the input
place on ring 2, modulo one turn. The program evaluates all homes
at once and accepts any input string. No language model is involved.

Fit the home on odd folios by complete readable runs, breaking ties
by words then home index. Rank schedules by the same two counts.
A run joins consecutive readable prose words on a written line.
Exclude f57v and f66r, omit unnumbered pages and expand cXh as X ch
in the main test. Word scores allow a new starting pointer for each
word. Whole runs must carry the pointer across spaces. Each fresh
start can choose any phase unless the reader uses only pointer 1.

| Selected schedule | Allowed pieces | Even runs out of 2,114 |
|---|---|---:|
| Fixed input quarter, rotating pointer | 1–3 clockwise from contact | 223 |
| Quarter follows pointer | 1–3 clockwise from contact | 416 |
| Only pointer 1, fixed quarter | 1–3 clockwise from contact | 405 |
| Fixed input quarter, rotating pointer | 1–3 around contact | 609 |
| Quarter follows pointer | 1–3 around contact | 872 |
| Only pointer 1, fixed quarter | 1–3 around contact | 478 |
| Any input quarter per turn | 1–3 clockwise from contact | 1,907 |
| Two signs, all inputs distinguishable | Exactly two clockwise | 3 |
| Three signs, all inputs distinguishable | Exactly three clockwise | 0 |
| Upper bound for instantaneous reading | 1–3 clockwise from contact | 47 |

The first seven rows can choose different lengths for the same
input. Around a contact means the nearest sign can be anywhere
in the piece, with either reading direction. The 1,907 runs are
every run within the outer alphabet. A single stationary pointer
with free quarter choice also achieves that count. This flexibility
makes the result uninformative about which angles are real.

The instantaneous bound keeps only starting fragments unique to
a letter within that phase and requires all full triples to be
distinct. It still allows different unique lengths at different
visits, so it overestimates the capacity of a fixed prefix code.
This condition does not cover decoders that need later context.

At the selected offset of two quarters, clockwise advance and home
16.3°, 872 even runs and 16,627/17,501 individual words fit. With
literal benches 613 runs fit. IT with X ch gives 832/2,073.
Perturbing three arms around an ideal cross and refitting the home
on odd folios gives a median of 651 even runs. Five of 39 controls
tie or beat 872. This check holds the selected schedule fixed.
It does not adjust for the choice of schedule or prove a wheel effect.
[All marks summarized by schedule](turn.tsv) · [Readings](evidence.tsv)
· [Controls](perturb.tsv) · [Immediate decoding](instant.tsv)

### Does eee force a repeated input?

Use the selected flexible 16.3° setting and complete even-folio
words. Among exact double e runs after k or t, 1,190/1,199 sites
admit the word. At 1,176 sites both e signs can come from the same
piece. For triples the corresponding numbers are 103/105 and zero.
All 103 need multiple strokes. At 49 sites equal adjacent inputs
can span a cut within eee. **None requires it.** IT admits 105/105
triples, again with zero forced repeats. This is a feasibility
statement for a flexible reader, with free starting arm per word.
[Repetition table](repetition.tsv)

## Reproduce

See the [plan](plan.md). With scripts on PYTHONPATH run turn.py,
distinguish.py, instant.py, evidence.py, perturb.py, example_turn.py,
factors.py, tradeoff.py, longer.py and preceding.py. Run from this
folder or pass this directory with --out. To replay to another
existing directory, pass it to every script. evidence.py reads the
committed schedule choices from this folder. Save standard output
under the matching .txt names. The scripts use the adjacent I581
and I582 source and perturbations.

The search checks 216 planted nine-turn messages at their original
settings. Fixed pair tables at 77.2° and 14.3° pass 1,068-letter
round trips from all four starts in both directions. The choice of
the example, the factor checks, the single-collision repair and its
left-neighbour test followed inspection of the earlier results.
