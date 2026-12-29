# Six words at the start of f108v.40 (I584)

```toml
date = "2026-12-17"
name = "pointer_gap"
family = "astra"
what = "Allow the pointer or a gap to set the length of the copy after aiming at a letter."
question = "Can the I583 reader write qokeedy without a preceding m and keep going through its actual neighbours?"
measure = "Reversible readings, consistent input slots, full runs and obligatory adjacent signs."
null = "Perturbed crosses, neighbouring signs, different home marks, whole prose runs and input equality patterns in 43 books."
control = "ZL and IT, all 3600 angular cells, two copy starts, fixed quarter or fixed offset, both directions, partial boundary pieces and planted round trips."
script = "data/results/2026-12-17_pointer_gap/gaps.py"
verdict = "open"
result = "A fitted length rule writes the first six words of f108v.40 in 22 turns. No consistent key in the tested class covers both the n immediately before the five-word core and the q immediately after it. The example fails on 279 ZL iin to q boundaries."
facts = ["I584"]
commit = "c141fdbc"
scripts = ["data/results/2026-12-17_pointer_gap/controls.py", "data/results/2026-12-17_pointer_gap/double.py", "data/results/2026-12-17_pointer_gap/envelope.py", "data/results/2026-12-17_pointer_gap/extend.py", "data/results/2026-12-17_pointer_gap/fixed.py", "data/results/2026-12-17_pointer_gap/flanks.py", "data/results/2026-12-17_pointer_gap/gaps.py", "data/results/2026-12-17_pointer_gap/general.py", "data/results/2026-12-17_pointer_gap/input_pattern.py", "data/results/2026-12-17_pointer_gap/recipe.py", "data/results/2026-12-17_pointer_gap/scan.py", "data/results/2026-12-17_pointer_gap/schedule.py", "data/results/2026-12-17_pointer_gap/tails.py"]
files = ["alternate.txt", "blocked.tsv", "books.tsv", "controls.tsv", "controls.txt", "delta.tsv", "dial.tsv", "double.tsv", "double.txt", "envelope.txt", "extend.txt", "extensions.tsv", "fixed.tsv", "fixed.txt", "flanks.txt", "gaps.txt", "general.tsv", "general.txt", "hits.tsv", "input_pattern.txt", "keys.tsv", "local.tsv", "neighbours.tsv", "plan.md", "possible.tsv", "recipe.txt", "relaxed.tsv", "scan.tsv", "scan.txt", "schedule.txt", "schedules.tsv", "six.txt", "sweep_plan.md", "tails.tsv", "tails.txt", "triple.tsv", "winners.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

**A single fixed table can write the first six words of f108v.40
and read the input slots back without spaces.** The next q already
fails. The passage was used to fit the machine. The input letters
have no known Latin values.

## Try it

Run `python3 recipe.py --collapse` with [recipe.py](recipe.py) alone.
The [illustrated procedure](../../../remotefox/astra/working_machines.md#10-let-the-pointer-set-the-minimum-copy-length)
uses the four pink arrows of the [annotated drawing](../../../images/teorie/f57v_v_sipky.jpg).
Number them clockwise starting at the upper left and keep those
labels as the inner ring turns.

- Aim the chosen input slot of quarter 2 at 131.4° on the fixed rim.
- Read clockwise on ring 1 from the sign with the nearest centre.
  Start with one sign at pointers 1 and 2, two at 3 and 4. Extend
  a shared beginning until it identifies just one of 17 slots at
  the active pointer. Each table entry is at most three signs.
- For the six-word version shorten a doubled pair when its first
  sign alone identifies the slot. This changes only ii to i at
  pointer 4, slot 5. At pointer 1, e starts ey, es, ef and ee,
  so ee stays double.
- Use pointer 2 first. After every input move to the next pointer
  counterclockwise. Keep going through spaces.

| Written | Pieces | Pointers | Input slots |
|---|---|---|---|
| daiin | d · a · i · in | 2 1 4 3 | 10 2 5 14 |
| sheeal | sh · ee · al | 2 1 4 | 6 14 2 |
| qokeedy | qo · k · ee · dy | 3 2 1 4 | 5 4 14 11 |
| qokeedy | qo · k · ee · dy | 3 2 1 4 | 5 4 14 11 |
| qokeedy | qo · k · ee · dy | 3 2 1 4 | 5 4 14 11 |
| qotey | qo · t · ey | 3 2 1 | 5 8 7 |

The five-word core uses eight different contacts. Three of them,
qo, k and t, require the nearest-centre convention. The actual
ray does not hit the selected sign directly. The [dial table](dial.tsv)
gives the unshortened code, angles in tenths of a degree and the
source item. [Six-word trace](six.txt) · [Base trace](recipe.txt) ·
[Alternative key](alternate.txt)

## Why try this?

The [I583](../2026-12-17_pointer_turn/README.md) pair repair requires
**mq · ok · ee · dy**. At home 201.3° the third pointer actually
lands in the gap between daram and qokar while m is still the nearest
sign. Clip off the first sign whenever a pointer passes through the
gap between the two items of the pair. Resolve collisions by
extending until the input slot is unique. This gives
**q · ok · ee · dy** from slots 1, 5, 4 and 7. The pointer returns
to the same phase after each repetition.

The clipped reader can accommodate 264/277 known left neighbours
of qokeedy in ZL, including all 240 y. Requiring both immediate
neighbours simultaneously gives 207/272 in ZL and 200/267 in IT.
The reader still stops inside each flanking word of the triple.
[Contacts](keys.tsv) · [Sites](neighbours.tsv) · [Extensions](triple.tsv)

## How much of the result is forced?

Keep the input quarter fixed, or at a fixed offset from the active
pointer. Try four choices of each, both directions and every 0.1°
cell. Read ch and sh as single signs. No plaintext frequencies.
The two possible starts are the nearest sign and the same sign
advanced by one precisely in the gap case above. These starts are
tested as two global rules.

1. With five deterministic length choices, 48 combinations including
   neighbouring cells can write three copies of qokeedy. Nine permit
   sheeal on the left. None permits qotey on the right. The rules
   are an ordinary pair, a clipped pair, a new pair starting at
   the clipped sign, an initial copy limited by the item end and
   the shortest unique prefix. Each extends as needed up to three
   signs. [Scan](scan.tsv) · [Whole-run tests](winners.tsv)
2. Allow any uniquely identifying clockwise prefix of length one
   to three, chosen independently at every visit. This gives 51
   settings admitting the five-word core with partial pieces at
   the edges. [Relaxation](relaxed.tsv)
3. Fix a single length per input and pointer on first use and
   backtrack whenever a later occurrence disagrees. This is exhaustive
   for the specified immediate codes. A shared prefix is impossible
   as a codeword since the other slot must start with the same signs
   or a shorter prefix. Unused slots can always take their shortest
   unique prefix. There are 124 paths on 21 settings. Only 22 paths
   agree with the actual signs at the boundaries. All 22 use a
   fixed quarter and counterclockwise order with complete pieces.
   [Paths](fixed.tsv)
4. Try minimum lengths one to three per pointer. Four schedules
   remain. The simple 1,1,2,2 choice works at 131.4° without
   clipping and at 226.4° and 226.5° with clipping. The last two
   cells have identical codes. A 2,1,2,2 schedule also works at
   131.4°. [Schedules](schedules.tsv)
5. Repeat the two successful length schedules on the 199 I581
   perturbations, refitting all marks, directions, start rules and
   quarter choices. For 1,1,2,2, 32 controls admit the core and
   nine have at least the three observed settings. Adjacent cells
   repeat the same code. The passage and schedules were selected
   after inspection. These counts do not give a significance level.
   [Controls](controls.tsv)

Two settings can continue 16 signs to the right if the left
neighbour is hidden. Those paths require a preceding d. Both
transcriptions have n. With that n required, eight settings survive
and **none admits even the next q on the right**. Two settings can
include all of daiin on the left. [Extension search](extensions.tsv)

## The input and the rest of the manuscript

All 124 paths contain a stretch of 13 input positions repeating
at a distance of four. In the 22 edge-compatible paths it covers
the three repetitions and the start of qotey. A fixed alphabet
permutation preserves this equality. Among 4,494,989 letters of
25 Latin and 18 medieval Italian books folded with latin17, no
substring of length 12 repeats a four-letter group three times.
This comparison assumes continuous ordinary plaintext in the same
alphabet. A repeated formula or list could behave differently.
[Counts](books.tsv) · [Patterns](input_pattern.txt)

The shortening rule was added after examining daiin. The six-word
version gains 1,109 and loses 49 individually readable word tokens
on even ZL folios, including gains of 371 daiin, 231 aiin and
125 qokaiin. Each word can start at any pointer. Only 2/2114
complete even-folio runs survive, versus 1/2114 before shortening.
These counts expand cXh to X ch, ignore spaces inside consecutive
readable prose runs, and exclude f57v, f66r and unnumbered pages.
Even folios include the target, so this is a descriptive check.
[Changes](delta.tsv) · [Whole runs](double.tsv)

The suffix iin ends with **i · in**. It leaves pointer 2 active.
That pointer cannot begin q. Among ZL words ending in iin with
a readable next word on the same line, 279/3517 have that q.
IT gives 274/3536. Even if words start inside pieces the sequence
iinq cannot occur. This is a failure of the specific reader under
continuous use. [Readings](tails.tsv) · [Locations](blocked.tsv)

## Reproduce

See the [initial design](plan.md) and [follow-up](sweep_plan.md).
With the repository environment and scripts on PYTHONPATH run
gaps.py, flanks.py, scan.py, general.py, envelope.py, fixed.py,
schedule.py, controls.py, input_pattern.py, extend.py, double.py and
tails.py in order. Pass the same existing directory with --out
to each. Capture standard output to the matching .txt file.
The code uses the neighbouring I581–I583 experiments. For the
standalone traces run recipe.py with no arguments, with --key 2264
and with --collapse, saving recipe.txt, alternate.txt and six.txt.
