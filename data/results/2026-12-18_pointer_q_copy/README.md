# How many inputs must the writer see at q? (I600)

```toml
datum = "2026-12-18"
jmeno = "pointer_q_copy"
rodina = "astra"
co = "Make P3/1 locally recoverable and test the cost for adjacent words."
otazka = "Can q, qo and qok be distinguished without losing the hand needed by the next word?"
mira = "Forced equal-output messages, known-arm reversibility, covered words and adjacent pair conflicts."
nula = "I586, fixed cuts, delays of one to three contacts and the entire remaining word."
kontrola = "Two transcriptions, repeated q, Latin and shuffled letters, linked paths and I599 replay."
skript = "data/results/2026-12-18_pointer_q_copy/q_copy.py"
verdikt = "open"
vysledek = "Three following contacts suffice for the tested spelling. It gives one input per starting arm, gaining 9 and losing 18 outside ZL word occurrences. The I599 move from P2/16 to P4/12 lets both qokcheody pairs use one input."
fakta = ["I600"]
commit = "2af35708"
skripty = ["data/results/2026-12-18_pointer_q_copy/copy_score.py", "data/results/2026-12-18_pointer_q_copy/joint.py", "data/results/2026-12-18_pointer_q_copy/neighbours.py", "data/results/2026-12-18_pointer_q_copy/prove_copy.py", "data/results/2026-12-18_pointer_q_copy/q_copy.py"]
soubory = ["changes.tsv", "conflicts.tsv", "context.txt", "delay_plan.md", "examples.tsv", "joint.tsv", "joint_examples.tsv", "joint_plan.md", "neighbours.tsv", "neighbours_plan.md", "plan.md", "proof.txt", "spans.tsv", "words.tsv"]
data_v_gitu = true
vyplneno = "19 Dec 2026"
```

[I597](../2026-12-18_pointer_plain_gap/README.md) · [I599](https://github.com/Bystroushaak/lets_crack_voynich/blob/7d7c5e0c45d604b34f392dad921bc1d7368f15cb/data/results/2026-12-18_pointer_distance/README.md) · [Next test, I601](../2026-12-18_pointer_first_read/README.md)

## Two places where the reader needs help

Consider [f51v.7.3](https://voynich.rfox.eu/site/g/i/data/scans/f51v.jpg.html#f51v.7.3)
and [f89r2.6.1](https://voynich.rfox.eu/site/g/i/data/scans/c_88v_and_89r.jpg.html#f89r2.6.1).
Both begin the excerpt with **qokcheody** from P3. At zero phase,
the I594 reader needs two different inputs for that first word.

| Next word | First word in pieces | Input of the first word | Last cell |
|---|---|---|---|
| cho | q · ok · ch · e · od · y | 1 6 13 1 8 16 | P2/16 |
| cheodal | qok · ch · e · ody | 1 15 2 5 | P4/5 |

The next word begins ch in each case. The distinction survives
reading chor at the uncertain ZL space after cho. Both pairs work
at 12 common initial phases and at none of them do they admit the
same left input. Extending the f89r2 example by dair fails. These
are clipped pairs. [Context checks](context.txt) give the phase lists.

Now insist on one reading of qokcheody, the six-contact one. At
the next space the hand is at P2/16, phase 15. To write **cho**
the incoming 15 stays on P2. For **cheodal**, the incoming 12
allows the I599 half-turn to P4. Both choices put ch on the page.
The joint rule preserves both pairs with one unique path each.
The spelling change alone loses the second pair. The half-turn
alone leaves two paths for it. See [the four combinations](joint_examples.tsv).

## Why a fixed cut after q is costly

The 17 raw pieces on each individual row of the I586 table form
a prefix code. The variable cell is **P3/1**. I586 writes q
before an o-initial piece, qo before k and qok elsewhere. This
allows competing cuts of the same visible word.

Suppose that one following input alone selects q, qo or qok.
To support qokain and qokaiin, the only possible splits force
qo · ka and qok · ai. Extending these pieces gives the same
visible word **qokailardal** in two ways.

| P3 inputs | Pieces |
|---|---|
| 1 10 9 14 3 11 | qo · ka · i · l · ar · dal |
| 1 12 7 11 12 11 | qok · ai · l · a · r · dal |

Even two following inputs are insufficient to keep both qokeol
and qokeedy under this restriction. They require qok · e · o
and q · ok · e. The corresponding collision is **qokeokedarl**.

| P3 inputs | Pieces |
|---|---|
| 1 5 10 6 4 4 7 | qok · e · o · k · e · dar · l |
| 1 6 2 2 10 14 7 | q · ok · e · oke · d · ar · l |

In each pair both input lengths and both endpoint settings match.
The last input can be any of the 17 positions in place of the
example shown. These are constructed obstructions for unrestricted
inputs with fixed rows and no other signals. They do not prove a
lower bound for machines with extra state or restricted inputs.

## A bounded spelling that can be read back

1. At P3/1 try the I586 form. Put beside it at most the next three
   pieces of the same input word. These are on P2, P1 and P4,
   which have fixed spellings. Mark the end if the word ends there.
2. Ask where a reader could cut, trying **qo**, then **q**, then
   **qok**. After the cut the next row is P2. Allow any of the
   three forms at a later P3/1. With an open right edge allow an
   incomplete final piece. With a closed edge require an exact fit.
3. Keep the trial form only if this reader picks it first.
   Otherwise write **qo**.

The ordinary qo is always first when the writer uses it. A rejected
earlier cut on an open prefix cannot become possible by adding more
text. A closed prefix is already the whole remainder. The reader
may therefore inspect at most 13 EVA characters from each q in this
rule. It writes the input back to check the choice. This is a
sufficient bound and a formal procedure. Its use by hand is untested.

The [checks](proof.txt) include all settings of the next zero to
four inputs, repeated visits to P3/1, 5000 folded Latin words and
their length-matched letter shuffles with the starting row supplied.
All 5000 words of each plant had one reading under the rule.
The corresponding I586 figures were 4783 and 4823.

## Cost on the book

Use the [I597 sample](../2026-12-18_pointer_plain_gap/README.md)
outside folios 40, 58, 80 and 108. A word here means one occurrence.
Count an ambiguity if one starting row admits two inputs.

| Source | Word occurrences | I586 admitted | I586 ambiguous at one row | New admitted | Gain | Loss | New ambiguous at one row |
|---|---:|---:|---:|---:|---:|---:|---:|
| ZL | 30147 | 15612 | 323 | 15603 | 9 | 18 | 0 |
| IT | 30667 | 15454 | 310 | 15446 | 10 | 18 | 0 |

An earlier two-contact trial, `shared`, borrowed the I594 test
for 10 and retained double o before ambiguous ka or da. It lost
132 ZL occurrences. The unrestricted lookahead control `rest`
kept every earlier starting row for individual ZL and IT words,
yet lost 52 linked ZL excerpts and 48 IT excerpts under I594.
See [words](words.tsv) and [linked excerpts](spans.tsv).

Among 3493 adjacent ZL pairs with a unique active I594 path,
forcing the same first input word at every identical spelling
and initial row costs at least 19 pair occurrences. Supplying
the first sign of the next word lowers this to 6. Requiring firm
agreement leaves 11 and 4 respectively. None of the 326 unique
pairs at line starts exhibits this obstruction. Giving the whole
next word trivially identifies the pair. See [group counts](neighbours.tsv)
and [individual cases](conflicts.tsv).

With the three I599 guarded half-turns in place, the spelling
change moves ZL from 6431 to 6384 admitted excerpts and from 5118
to 5136 unique paths. **486 fixed-start conflicts remain**,
down from 594. IT moves from 6122 to 6079 and from 4944 to 4958,
with 437 fixed-start conflicts remaining. [I601](../2026-12-18_pointer_first_read/README.md)
addresses the decision at the space.

**Result.** One local change suffices for unique recovery inside a
word with its initial pointer supplied. The neighbouring word can
require a different final hand. The qokcheody example shows a
specific way to satisfy both neighbours.

**Limits.** The inputs have no identified historical sound values.
The initial controls, choice of examples and I599 contacts are
exploratory. A preserved word count does not establish which
route was intended. The header commit identifies the starting
checkout. The independent I599 comparison uses the later
`7d7c5e0c` version of [walk.py](https://github.com/Bystroushaak/lets_crack_voynich/blob/7d7c5e0c45d604b34f392dad921bc1d7368f15cb/data/results/2026-12-18_pointer_distance/walk.py).

**Files.** [Original trial](plan.md), [bounded spelling](delay_plan.md),
[neighbours](neighbours_plan.md), [joint test](joint_plan.md),
[joint counts](joint.tsv). From `data/` in a checkout containing I599,
run the following separately. If it is in another checkout, give
`joint.py` the option `--i599` followed by the folder containing
`walk.py` and `spans.tsv`.

```sh
PYTHONPATH=../scripts python results/2026-12-18_pointer_q_copy/q_copy.py 3 qokcheody
PYTHONPATH=../scripts python results/2026-12-18_pointer_q_copy/q_copy.py 3 1 6 13 1 8 16
PYTHONPATH=../scripts python results/2026-12-18_pointer_q_copy/prove_copy.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_q_copy/copy_score.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_q_copy/neighbours.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_q_copy/joint.py
```
