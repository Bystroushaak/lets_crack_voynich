# Keep the last pointer across a space (I588)

```toml
datum = "2026-12-18"
jmeno = "pointer_handoff"
rodina = "astra"
co = "Fit a fixed step and up to two first-input overrides at a word boundary."
otazka = "Can the writer select the next pointer without separately transmitting a reset?"
mira = "Unique three-word paths including the initial pointer, complete lines and longest spans."
nula = "Exact same-line successor assignments matched on first sign and isolated readability, plus order controls on f40r.5."
kontrola = "Odd ZL rule selection, even ZL and IT evaluation, canonical REVA check, replay of PR #16, 500 planted messages and a separate reader."
skript = "data/results/2026-12-18_pointer_handoff/handoff.py"
verdikt = "open"
vysledek = "Holding the last pointer except before slots 10 and 13 gives the only rule of 8980 that reads the first ten words of f40r.5. IT and canonical REVA admit all eleven in 28 inputs. Only 435 held ZL triples have one path versus 453.4 expected."
fakta = ["I588"]
commit = "ef2b9d96"
skripty = ["data/results/2026-12-18_pointer_handoff/checks.py", "data/results/2026-12-18_pointer_handoff/handoff.py", "data/results/2026-12-18_pointer_handoff/hold_last.py", "data/results/2026-12-18_pointer_handoff/longtest.py", "data/results/2026-12-18_pointer_handoff/order.py", "data/results/2026-12-18_pointer_handoff/replay.py", "data/results/2026-12-18_pointer_handoff/trial.py"]
soubory = ["checks.txt", "conflicts.tsv", "endings.tsv", "handoff.txt", "hidden.tsv", "hold_last.txt", "longtest.tsv", "longtest.txt", "order.txt", "orders.tsv", "pages.tsv", "passages.tsv", "plan.md", "replay.tsv", "replay.txt", "reva.tsv", "rules.tsv", "trace.tsv", "trial.tsv", "trial.txt", "triples.tsv"]
data_v_gitu = true
vyplneno = "18 Dec 2026"
```

**At a space, stay on the last pointer used. If the next input
is 10 or 13, start on pointer 1.** With the [I586 table](../2026-12-17_pointer_cost/README.md)
the writer can follow these instructions for all eleven words
on f40r.5 in IT. The reader recovers the initial pointer and
the 28 numbered inputs uniquely. Their letter names are unknown.

[Try it by hand](../../../remotefox/astra/working_machines.md#13-keep-your-finger-on-the-last-pointer-at-a-space)
· [Standalone Python reader and writer](hold_last.py) · [Trace](trace.tsv)

## Test on unseen folios

The [plan](plan.md) fixes the selection criterion and the comparison.
Keep all I586 eligible lines. Start each span on any pointer. Require
whole pieces at word boundaries, with no supplied signs. Each piece
normally moves the pointer counterclockwise. At a space allow an
additional clockwise step of 0, 1, 2 or 3. Up to two distinct slots
starting the next input word may instead choose an absolute pointer.
The q rule looks through spaces to the next output piece, as in
[PR #16](../2026-12-18_i586_reader_limits/README.md). Word boundaries
in the input and output are assumed to agree.

The 8,980 rules come from four steps times 1 + 17 × 4 + 136 × 16
override choices. Rank by the number of triples with exactly one
complete path, including the initial pointer. On 12,326 odd ZL
triples, the best scores for zero, one and two overrides are
324, 369 and 435. Each winner is unique in its class. Only the
handoff was selected on this split. The earlier reader had already
been studied on both halves of the book.

| Even ZL, 12,330 triples | At least one path | Exactly one | Expected unique |
|---|---:|---:|---:|
| Ordinary advance | 312 | 273 | 267.8 |
| Add half a turn | 339 | 301 | 311.2 |
| Add half a turn except 12 selects 4 | 411 | 332 | 351.4 |
| Hold except 10 and 13 select 1 | 568 | 435 | 453.4 |

Keep the first word at its actual position. Draw the next two
positions without replacement in the same line. Each must match
the corresponding initial sign and isolated readability. Count
every labelled assignment, including the actual one. The primary
comparison is local. It asks whether order adds information once
those properties are known. A mechanism that determines the
initial sign itself could lose part of its effect in this control.

On the winner, only 597 ZL sites can change unique status across
these assignments. Even IT gives 397 unique triples versus 412.7
expected on 12,607 windows. Neither reading shows a surplus.
The ordinary advance reproduces PR #16, including 312 and 276
feasible triples in ZL and IT respectively.

[All rules](rules.tsv) · [Comparison](trial.tsv) · [Site details](triples.tsv)
· [Page differences](pages.tsv). In triples.tsv the numbered
columns are successive pairs of feasible and unique indicators
in the order of the four rows above.

### What if the changes are completely hidden?

Allow any pointer at each space. Of 12,330 even ZL triples,
10,209 have no path. Of the 2,121 remaining, 1,090 have one path
across all choices. Choosing the fewest pointer changes after
seeing the text gives 1,653 unique minima. The additional 563
depend on that preference. A writer would still have to know
how to make the same choice. [Counts by minimum](hidden.tsv)

## The longest example

The winning rule is the only one of 8,980 to read the first ten
words of f40r.5. Removing either exception breaks the path. On the
[scan](../../scans/f40r.jpg) the text continues on the other side
of the stem after okar. The reader uses no reset at the plant.
ZL has dag at the end. IT has dam, as does the canonical conversion
of the ZL word under REVA. The conversion supplies that reading.
When the final sign is hidden the same table permits d, e, k, m
or r after da. [Endings](endings.tsv)

The line was selected as the longest result after searching. Count
all 19,958,400 distinct orders of its eleven IT words. Of these
268,626 have one path. Keeping every initial sign at its position
leaves 48 distinct orders and four unique successes. The first ten
words also give four out of 48 under this restriction.

For a separate exploratory check, permute every held line
independently within groups of equal initial sign and isolated
readability. Count labelled positions and keep each permutation
consistent across overlapping windows. On even ZL only 11 lines
can possibly contain a unique span of ten or more words after
this shuffle. Only f40r.5 ever succeeds. Eight of its 96 labelled
assignments work, giving a probability of 1/12 of finding such
a span anywhere. For eleven or more words on even IT it is also
1/12, on the same line. At ten or more on IT it is 1/6.
The thresholds were chosen from the observed maxima. The two
transcriptions are dependent, and this calculation does not
account for earlier model searches.

Only four of 1,900 complete multiword ZL lines pass, three
uniquely. On IT four of 1,976 pass, all uniquely. Canonical
RemoteFox readings change 279 of the original 1,900 ZL lines.
They add exactly one complete success, f40r.5.

[Passages](passages.tsv) · [Whole lines](replay.tsv) · [REVA](reva.tsv)
· [Orders](orders.tsv) · [Line shuffles](longtest.tsv)

## What information is missing at a space?

Astra2 proposed a useful check on [f75v](../../scans/f75v.jpg).
Both sources give qokedy qokedy at f75v.14.3 and f75v.46.4
and qokedy qoky at f75v.60.2. The frozen reader forces qokedy
to start on 2 and take slots 1 16 1 10 16. It forces qoky to
start on 3 and take 1 16. The same preceding word and the
same first two inputs require different choices. Knowing whether
the word ends after those two inputs would distinguish this pair.

Two further cases even share the entire next input. In the
recorded splits of f13v.8.2 and f77r.41.1, daiin is followed
by y or sh. Each requires only slot 16, on pointer 2 or 4.
The split after y looks uncertain on [f13v](../../scans/f13v.jpg).
Treat these as conditional on the transcription. The two pages
also use different hands. A different page setting or an
additional state could distinguish the cases. For examples
sharing just the incoming pointer, kchey pchy and chedy lal
both require slots 14 16 in the second word.

[Jointly attested cases and slots](conflicts.tsv) · [Checks](checks.txt)

## Reproduction

Use the repository Python environment with scripts on PYTHONPATH.
Run handoff.py, trial.py, replay.py, order.py, longtest.py and
checks.py in order. Pass the same existing directory with --out
and capture standard output in each matching .txt file. The
calculation uses I586, I587 and PR #16. Run hold_last.py without
arguments for hold_last.txt. This standalone reader checks all four
starts and needs only Python. It agreed with the path search on
24,937 held triples. Each of 500 planted input sequences was
found among the solutions and both readers agreed on the counts.
