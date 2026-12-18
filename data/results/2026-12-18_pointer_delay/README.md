# When a later word decides an earlier space (I592)

```toml
datum = "2026-12-18"
jmeno = "pointer_delay"
rodina = "astra"
co = "Select competing word breaks before reading the suffix. Fit the smallest set of actions at follower positions on four cases."
otazka = "Can later words distinguish two histories with the same pointer but different disc positions?"
mira = "Delayed choices for each spacing, complete lines, minimum marked positions and sensitivity to the start."
nula = "All 4080 placements of the same three actions and matched same-line successors."
kontrola = "Direct reader and writer, exhaustive enumeration through three marks, ZL and IT, scans, earlier starts and omitted disputed ending."
skript = "data/results/2026-12-18_pointer_delay/delay.py"
verdikt = "open"
vysledek = "Three marks fit four selected examples. On other folios seven delayed ZL decisions favour the recorded break and three favour the shift. All seven fail starting one word earlier."
fakta = ["I592"]
commit = "3a639639"
skripty = ["data/results/2026-12-18_pointer_delay/brute.py", "data/results/2026-12-18_pointer_delay/checks.py", "data/results/2026-12-18_pointer_delay/delay.py", "data/results/2026-12-18_pointer_delay/last.py", "data/results/2026-12-18_pointer_delay/marks.py", "data/results/2026-12-18_pointer_delay/matched.py", "data/results/2026-12-18_pointer_delay/natural.py", "data/results/2026-12-18_pointer_delay/placements.py", "data/results/2026-12-18_pointer_delay/preceding.py", "data/results/2026-12-18_pointer_delay/seam.py", "data/results/2026-12-18_pointer_delay/stress.py", "data/results/2026-12-18_pointer_delay/three_marks.py", "data/results/2026-12-18_pointer_delay/transfer.py"]
soubory = ["brute.tsv", "brute.txt", "checks.txt", "controls.tsv", "decisions.tsv", "delay.txt", "examples.tsv", "joins.tsv", "last.txt", "marks.tsv", "marks.txt", "marks_plan.md", "matched.tsv", "matched.txt", "natural.tsv", "natural.txt", "phases.tsv", "placements.tsv", "placements.txt", "plan.md", "preceding.tsv", "preceding.txt", "prefix_programs.tsv", "programs.tsv", "reproduce.sh", "rules.tsv", "seam.txt", "sites.tsv", "stress.tsv", "stress.txt", "summary.tsv", "three_marks.txt", "traces.tsv", "transfer.tsv", "transfer.txt", "transfer_plan.md"]
data_v_gitu = true
vyplneno = "18 Dec 2026"
```

[Try the f77r.25 example](../../../remotefox/astra/working_machines.md#three-marks-on-the-second-disc)
· [Reader and writer](three_marks.py) · [Required table](../2026-12-18_pointer_handoff/hold_last.py)

On **f77r.25**, `qokal shedar` and `qokalsh edar` leave the writer
on pointer 2. Both can then copy `dal chedy` with identical inputs.
By then the second disc shows 4 or 14. Only the first position
allows `daror`. This is a working example of a delayed decision
on a folio outside the four used to choose the marks.

The reader needs a starting point. Here it starts at the fourth
word. Starting one word earlier blocks both readings. This happened
to all seven successful delayed ZL tests. No Latin names are known
for the inputs.

## First test the previous rules

The [initial plan](plan.md) fixes the sample before reading any
suffix. Use the same paragraph-text lines as [I591](../2026-12-18_pointer_follower/README.md)
across both odd and even folios. Exclude folios 40 and 80 from
discovery. Keep their checks in [sites.tsv](sites.tsv) with
`reserved=1`. ZL and IT are readings of the same book.

Start the follower at zero before two adjacent words. Move their
space by one sign, keeping both words nonempty. Count ch and sh
as single signs. Require both versions to have exactly one path,
identical starting and ending pointers and input length, different
inputs and different disc positions. Skip right edges ending in q,
qo or qok because another sign could change how q is written.

Append the original words one at a time until a reading fails or
the line ends. Only test safe right edges. A **delayed** decision
requires both readings to survive at least one complete following
word. Neither spacing has to pass the suffix to enter the test.

| Frozen rule on ZL | Eligible | Both fail together | Both reach last test | Recorded only | Shifted only | Delayed subset, recorded / shifted |
|---|---:|---:|---:|---:|---:|---:|
| At zero return to 2 | 392 | 370 | 17 | 3 | 2 | 0 / 2 |
| At zero step counterclockwise | 345 | 316 | 17 | 8 | 4 | 0 / 2 |

The two delayed choices coincide. Both rules favour a shift
against both transcriptions. At [f58v.31](../../../data/scans/f58v.jpg)
the scan shows a gap before the k of `chor kar`. At
[f108r.33](../../../data/scans/f108r.jpg) the l of `okeol chdy`
looks closer to the preceding o. I retained the recorded spaces.
The follower starts midway through both lines.

| Recorded | Shifted | Both can add | Shift wins on | Initial positions selecting only the recorded break under return to 2 |
|---|---|---|---|---|
| chor kar | chork ar | okal | qokeey | 2 |
| okeol chdy | okeo lchdy | okar | okedy | 12, 16 |

There is no shared starting position on these examples. No single
mark with one of the seven actions selects both recorded breaks.
Replacing the suffix with equally long passages from the same
line gives a similar result. For example among 319 two-word tests
of the return to 2, the expected numbers of decisions exactly at
word two are 0.87 recorded and 1.07 shifted. Observed counts are
zero and two. The comparison averages over all safe contiguous
blocks of that length disjoint from the tested prefix, including
the real continuation.

[All starts](summary.tsv) · [Matched blocks at fixed horizons](matched.tsv)
· [Sequential replay and final sign masks](phases.tsv)
· [Paths](traces.tsv) · [One-mark rules](rules.tsv)

### Real disagreements usually add or remove a space

On 2,415 of 3,821 shared loci the two strings of signs agree after
removing spaces. Of those, 644 have different breaks. Cut at every
shared boundary and look at the 740 disagreements between shared
boundaries. In 730 cases one reading has a single word and the
other two or more. Only three move a single space by one sign.
Five move it farther and two are more complex. None of the 740
meets the strict equal-pointer comparison above. The shifted
alternatives in this experiment are hypothetical.

For the 558 split or join cases with a common following word,
the three-mark rule below accepts only the joined version in 27
cases, only the split in 21, both in 16 and neither in 494 after
that word. These counts give no ground truth for choosing spaces.

[Aligned breaks](natural.tsv) · [Split and join tests](joins.tsv)

## Find the fewest marks that solve four chosen pairs

Combine the two failures above with f40r.5 ending in IT `dam` and
the isolated `ol chey dal` on f80v.22 from I591. Each recorded
spacing must have one path, its proposed shift none. No input
string is supplied. These examples now form the fitting set.

The second disc advances by the last input minus the first input
of each word, modulo 17. At a space a mark can move the last
pointer one, two or three steps clockwise or set it to one of
four pointers. Unmarked positions hold. Incoming inputs 10 and
13 always choose pointer 1.

* No subset of the 17 positions with one shared action works.
* Allow different actions. Of **240,024** programs with at most
  three marks, exactly one works. At **9** select pointer 4,
  at **12** step clockwise and at **14** step counterclockwise.
* The minimum matters. There are 135 fits with four marks and
  8,021,499,904 fits over all mark counts. Replace the f40r.5
  example by the ten words shared with ZL and the minimum changes
  to four marks with **78** solutions. Both paths under the fitted
  three marks still reach `or`. The last sign matters here too.

For each possible input path, [marks.py](marks.py) intersects the
actions allowed at each visited disc position. It branches on one
position at a time and counts assignments by the number of marks.
[brute.py](brute.py) independently propagates path counts over all
programs up to three marks. It gives the same minimum and program.

[Search plan](marks_plan.md) · [Counts](marks.tsv) · [Direct enumeration](brute.tsv)
· [Paths of the four examples](examples.tsv) · [Omitting dam](last.txt)

## Try the fixed program elsewhere

The [transfer plan](transfer_plan.md) excludes folios 40, 58, 80
and 108 entirely. Select the competing pairs again under the new
rule. Start at the pair. Counts are by shift, so two moves of one
space can count twice.

| Source | Eligible | Neither | Both survive | Recorded only | Shifted only | Delayed subset, recorded / shifted |
|---|---:|---:|---:|---:|---:|---:|
| ZL | 328 | 279 | 18 | 19 | 12 | 7 / 3 |
| IT | 317 | 262 | 18 | 22 | 15 | 7 / 5 |

On ZL the seven favourable decisions cover six lines. Two move the
same break in `chal kal` on f107r.25. For six of seven the entire
tested excerpt occurs in IT too. Of the 4,080 ways to place these
same three distinct actions, **473** match or exceed the ZL delayed
margin of four, including 216 ties. On IT 1,151 match or exceed
the margin of two. Each placement gets its own eligible pairs.
These are descriptive ranks. The examples, action types and rule
family come from earlier explorations of the manuscript.

| Source | Unique triples | Matched expectation | Complete multiword lines admitted |
|---|---:|---:|---:|
| ZL | 812 / 22,947 | 804.27 | 8 / 3,587 |
| IT | 747 / 23,252 | 744.71 | 9 / 3,694 |

Here the matched comparison uses I588's same-line assignments of
two distinct successors preserving first sign and isolated
readability. On ZL the unchanged I588 rule gives 793 unique triples
and admits nine complete lines. The three marks have little
advantage in this comparison.

[Outside counts](transfer.tsv) · [All placements](placements.tsv)
· [Decisions](decisions.tsv) · [Start and sign sensitivity](stress.tsv)

### Why the start is a problem

On all seven favourable ZL cases, start one word earlier and
neither version works. Even trying all 17 initial disc positions
cannot recover the recorded version. Five cases hit an earlier
word the table cannot write in isolation. In the other two,
`choty` on f29r.2 and `cholal` on f107r.19 work individually
but cannot connect to the rest.

* On [f57r.4](../../../data/scans/f57r.jpg) the test compares
  `okeeody chteody` with `okeeodych teody`. Both can add
  `cheody`. The final `s` selects the recorded spacing only if
  read separately. Joining it to `cheody` admits both.
* On [f75r.6](../../../data/scans/f75r.jpg), `olky` and `dar` are
  separated by a large illustration. They are consecutive in
  the transcription. This is a poor example of an ordinary gap.
  ZL has `pcheykeeor` before them. IT splits off `keeor` and
  starting there at 13 works. Even treating the initial p as
  external fails to connect `chey keeor` to the passage.
* On [f77r.25](../../../data/scans/f77r.jpg) a gap is visible between
  `qokal` and `shedar`. Four starting positions favour that
  spacing and four favour the shift. Nine allow neither or both.
  The preceding word `shedy` fails in isolation.

[One word earlier](preceding.tsv) · [f75r test](seam.txt)

## Reproduction

From this directory with the project environment and the repository's
`scripts` directory on PYTHONPATH run `sh reproduce.sh`. A directory
argument writes the tables and logs there. The small reader only
needs Python 3 and the I588 table. Run `python3 three_marks.py`
for the recorded f77r.25 trace. Its optional quoted text argument
replaces the example and `--phase` sets the starting position.
