# Can a writer make the next word unambiguous? (I601)

```toml
datum = "2026-12-18"
jmeno = "pointer_first_read"
rodina = "astra"
co = "Give the ordinary row priority and require a unique exceptional entry from the current hand."
otazka = "Can a reader recover each input word at a known start without waiting for its neighbour?"
mira = "Exact round trips, unique clips, complete lines and order sensitivity."
nula = "I600 plus I599, ordinary motion, simpler guards and exact within-line permutations."
kontrola = "Exhaustive short messages, two transcriptions, shifted spaces and successor matching."
skript = "data/results/2026-12-18_pointer_first_read/first_read.py"
verdikt = "open"
vysledek = "All 1000 Latin groups returned at known starts. Outside ZL fixed-start conflicts fall from 486 to zero. Only 13 of 3587 lines work against an exact permutation mean of 11.26."
fakta = ["I601"]
commit = "2af35708"
skripty = ["data/results/2026-12-18_pointer_first_read/ceiling.py", "data/results/2026-12-18_pointer_first_read/examples.py", "data/results/2026-12-18_pointer_first_read/first_read.py", "data/results/2026-12-18_pointer_first_read/order_check.py", "data/results/2026-12-18_pointer_first_read/sequence_score.py", "data/results/2026-12-18_pointer_first_read/verify_first.py", "data/results/2026-12-18_pointer_first_read/walkthrough.py"]
soubory = ["alternate.txt", "ceiling.tsv", "ceiling_check.txt", "ceiling_plan.md", "checks.txt", "controls_plan.md", "eligible.tsv", "examples.tsv", "excluded.tsv", "f54v.tsv", "f54v_orders.tsv", "interior_examples.tsv", "lines.tsv", "lookahead.tsv", "matched.tsv", "orders.tsv", "plan.md", "plant.tsv", "spans.tsv", "walkthrough.html", "walkthrough.template"]
data_v_gitu = true
vyplneno = "19 Dec 2026"
```

[Open the interactive desk](walkthrough.html) · [Rule for q](../2026-12-18_pointer_q_copy/README.md) · [Earlier collisions](../2026-12-18_pointer_plain_gap/README.md) · [Next test, I602](../2026-12-18_pointer_join/README.md)

## What would the scribe do with input 13?

On [f108r.8.7–9](https://voynich.rfox.eu/site/g/i/data/scans/f108r.jpg.html#f108r.8.8)
start at P3, phase zero. The first four inputs 1 6 11 10 give
q · ok · a · r. The hand leaves the word at P4 / 10 / 9.

* To write **12**, stay on P4. Its twelfth piece is **ch**.
* To write **13**, the old rule proposes P1. Its thirteenth
  piece also says ch. A reader trying P4 first would read 12.
  Stay on P4 and write the thirteenth piece there, **ypch**.

In both cases 2 4 16 then gives oke · e · y. The end is P2 / 16 / 6.

| Input | Writing | Status |
|---|---|---|
| 1 6 11 10 / 12 / 2 4 16 | qokar ch okeey | Recorded in both transcriptions |
| 1 6 11 10 / 13 / 2 4 16 | qokar ypch okeey | Constructed by changing one input |

Try switching the middle input in the [desk](walkthrough.html).
The rings display a table lookup. Their geometry illustrates this
trial and carries no evidence about the drawing on f57v.
The only freestanding ypch in either transcription is at
[f10r.1.7](https://voynich.rfox.eu/site/g/i/data/scans/f10r.jpg.html#f10r.1.7).
Neither neighbour, chopchal or kom, admits even an isolated I601
reading. That occurrence supplies no independent support for the
proposed choice. See [check](alternate.txt).

## Writing and reading

Each number 1–17 represents a hypothetical input symbol. A word
is a nonempty string of these numbers. The starting row and the
initial position of the follower are shared. Every visible space
separates input words. The hand remembers a row, a slot and a
follower position. The [table](../2026-12-18_pointer_handoff/hold_last.py)
is read from the I586 implementation.

1. For the first input in the first word use the supplied row.
   Within a word move P4 → P3 → P2 → P1 → P4. At each step add
   the new slot minus the previous slot to the follower modulo 17.
   Use [the three-contact rule](../2026-12-18_pointer_q_copy/README.md)
   at P3/1. This gives a unique reading from any fixed initial row
   whenever a word can be read from it.
2. At a space leave the follower in place. The **ordinary row**
   is the last row, except at follower 9 choose P4, at 12 step
   clockwise and at 14 step counterclockwise.
3. Make an entry proposal. A word beginning in 13 proposes P1.
   A word beginning in 10 proposes P1 except for prefix 10 12 9
   or complete word 10 16, which propose P3. After P2/16, a new
   12 proposes P4. After P4/8, a new 1 or 15 proposes P2.
   Otherwise use the ordinary row.
4. If the proposal differs, try the proposed spelling. Use it
   only if the ordinary row cannot read it and no other proposal
   from this hand could produce it. Otherwise stay ordinary.
   The trial ends at the current word. No later word is consulted.

A reader tries the ordinary row first. If it fails, one permitted
alternative must work. Use the resulting input to reproduce the
spelling and reject an illegal choice. The initial visible piece
limits the extra rows to try. Only ch can lead to two alternative
proposals. [A second reader](order_check.py) checks this shortcut.

**Why it round-trips.** From a known hand a spelling readable on
the ordinary row cannot be produced by an exceptional entry. Two
exceptional proposals sharing a spelling both revert to ordinary.
The surviving row has exactly one input under I600. The next hand
follows from that input and the old follower. Induction therefore
recovers every word, each visible boundary and the final hand for
messages the writer produced. The proof assumes the initial
setting and does not promise that arbitrary text is writable.

## Two neighbours of qokcheody

Use P3 at zero. Both occurrences take **1 6 13 1 8 16** and reach
P2 / 16 / 15. What the writer does next depends on the new input.

| Excerpt | Next input | First move | Written pieces |
|---|---|---|---|
| [f51v.7.3–4](https://voynich.rfox.eu/site/g/i/data/scans/f51v.jpg.html#f51v.7.3) | 15 10 | Stay on P2 | ch · o |
| [f89r2.6.1–2](https://voynich.rfox.eu/site/g/i/data/scans/c_88v_and_89r.jpg.html#f89r2.6.1) | 12 4 9 11 14 | Half-turn to P4 | ch · e · od · a · l |

The I599 half-turn is allowed because P2 cannot spell cheodal.
ZL has a comma after cho. Reading chor gives the same choice at
entry. These pairs do not imply readings of the full lines.

## Checks and transfer

All 1156 hand settings reduce to 11 distinct entry decisions.
For each decision [verify_first.py](verify_first.py) tries all
one-, two- and three-contact inputs, a total of 57409 cases per
rule. It also checks 1000 five-word messages formed from consecutive
words of the folded Latin control and the corresponding shuffles.

| Plant | Returned given start | Unique if only start row hidden | Proposals differing from ordinary | Taken | Stayed |
|---|---:|---:|---:|---:|---:|
| Latin | 1000 | 957 | 125 | 105 | 20 |
| Shuffled letters | 1000 | 952 | 301 | 281 | 20 |

The follower was still supplied when the starting row was hidden.
The 4000 gaps measure the cost of the decision on that particular
alphabet order. [Results](plant.tsv) include the control policies.

Use the [I597 sample](../2026-12-18_pointer_plain_gap/README.md).
Start each overlapping excerpt at follower zero with four possible
first rows, excluding folios 40, 58, 80 and 108. Count a unique
reading only when one path in total survives. The joint baseline
uses I600 spelling with the three guarded I599 half-turns before
imposing the new permission.

| Source | Excerpts | Joint admitted | I601 admitted | Joint unique | I601 unique | Fixed-start conflicts before → after |
|---|---:|---:|---:|---:|---:|---:|
| ZL | 127390 | 6384 | 6300 | 5136 | 5459 | 486 → 0 |
| IT | 127311 | 6079 | 6003 | 4958 | 5248 | 437 → 0 |

In ZL 25 newly admitted excerpts and 109 losses accompany 372
gains and 49 losses in uniqueness. All shared unique readings
retain their original input. The simpler rule requiring a single
possible initial row for the whole word gives 6078 admitted
excerpts. Ruling out alternatives from the first three pieces
gives 5121. Allowing the writer to stay ordinary even when a move
is safe gives 6421. See [counts](spans.tsv).

The four selected original spacings pass uniquely and all four
moved spaces fail. The f40r.5 example uses IT dam. Both f108r
examples now have one reading in the selected windows. The
f107r.19 demonstration needs ylaraiin as one input word and an
initial follower position of 7. See [examples](examples.tsv).

## How much of the order does it predict?

| Source | Lines of at least two words | All words individually possible | Complete | Mean after permutation | Tail at observed or higher |
|---|---:|---:|---:|---:|---:|
| ZL | 3587 | 47 | 13 | 11.261 | 0.220 |
| IT | 3694 | 49 | 15 | 13.141 | 0.229 |

The exact calculation permutes labelled word occurrences within
each side of a drawing. It counts every ordering by a recursion
over unused positions and reachable hands, then combines the line
probabilities. The ZL count for four or more words is 2 against
1.761 expected. Only one of the two is unique.
See [eligible lines](eligible.tsv) and [totals](orders.tsv).

On [f54v.4](https://voynich.rfox.eu/site/g/i/data/scans/f54v.jpg.html#f54v.4.1)
the recorded eight words work uniquely from P2. Of 40320 labelled
orders, 1128 work. Hold the initial signs fixed and 8/240 work,
equivalently **four of 120 distinct orders** because chol occurs
twice. Exchange chor and the first chol, or chody and the second
chol, independently. Every path reaches P4 / 8 / 0 after okaiin
and ends at P2 / 16 / 9 after dy. The endpoint cannot decide these
swaps. [The table](f54v_orders.tsv) records all intermediate settings.
[The earlier rules](f54v.tsv) show why continuous motion before
dy also deserves consideration.

On the 25835 ZL pairs away from drawing breaks the net gain of 183
unique readings over the joint rule compares to 176.51 expected
after reassigning successors within the same line and initial sign.
The page-side expectation is 172.42 and becomes 182.83 if the
available start rows must also match. Only five pairs contribute
variable scores in the last control. See [matched comparisons](matched.tsv).

## Is there any way to join the words by changing their edges alone?

This [diagnostic](ceiling_plan.md) was prompted by I602. Use the
fixed I586 pieces and give away more freedom at every step. Choose
an initial pointer at **every word independently**. Even the line
counts in this table test only whether every word is possible
on its own. They are upper bounds for a linked reading.

| Freedom | ZL occurrences of 30147 | ZL lines of 3587 | IT occurrences of 30667 | IT lines of 3694 |
|---|---:|---:|---:|---:|
| I601 spellings, one word at a time | 15603 | 47 | 15446 | 49 |
| Any length q, qo or qok at P3/1 | 15710 | 47 | 15555 | 49 |
| Also partial contacts at both visible ends | 21730 | 333 | 21819 | 330 |
| Also one internal row change per word | 26886 | 1500 | 27272 | 1533 |
| Also arbitrary rows between contacts | 27780 | 1923 | 28241 | 1990 |

In ZL there are 2367 occurrences containing signs outside this
literal repertoire, including the uncombined c and h of bench
gallows under the I586 segmentation. Among the remaining 27780,
**6050 still cannot be a continuous substring**. Even after allowing
clipped contacts, these 6050 require at least 7107 departures from
the scheduled next row in total. At 2224 occurrences exactly one
departure suffices and there is only one possible location.
These are bounds for this particular table and visible spelling.

The most frequent minimal failure made of available signs is
sh · e · d · y, occurring inside 556 ZL tokens. The only sh comes
from P4. Then e uses P3, but P2 can start d only with dar or dal.
The y rules both out. A change after sh or after she can help.
With shol (228) and shor (138) the minimum change is forced
immediately after sh. Another obstruction is dain (344), while
daiin has an ordinary path. The counts overlap. A changed
transcription or a second writing operation could change the bound.

A sign-based minimum-cost search and an independent character
automaton agree on all tested occurrences. Exhaustive partitions
check all observed words through six signs. Five thousand clipped
positive examples check the edges. See [code](ceiling.py),
[totals](ceiling.tsv), [minimal excluded fragments](excluded.tsv)
and [line examples](interior_examples.tsv). Positions count signs
before a change, so 1 is the gap after the first sign. [I604](../2026-12-19_pointer_marked/README.md)
examines the ch and sh choice at entry.

**Result.** There is an explicit reversible writer with a local
decision at each word. Its success on known inputs is much stronger
than its evidence for the recorded order.

**Limits.** This is an exploratory construction using earlier fitted
contacts. Trying an entire proposed spelling can cost a human
considerable work. The controls supply no historical alphabet,
language or start. An unreadable word defeats a complete line under
every initial setting. The two transcriptions share a manuscript.
The header commit identifies the starting checkout.

**Files.** [Plan](plan.md), [order controls](controls_plan.md),
[exhaustive checks](checks.txt), [q decisions](lookahead.tsv),
[interactive desk](walkthrough.html). Run individually from `data/`.

```sh
PYTHONPATH=../scripts python results/2026-12-18_pointer_first_read/first_read.py "qokcheody cheodal" --start 3
PYTHONPATH=../scripts python results/2026-12-18_pointer_first_read/first_read.py "1 6 13 1 8 16 / 12 4 9 11 14" --start 3 --write
PYTHONPATH=../scripts python results/2026-12-18_pointer_first_read/verify_first.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_first_read/sequence_score.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_first_read/order_check.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_first_read/examples.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_first_read/walkthrough.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_first_read/ceiling.py
```
