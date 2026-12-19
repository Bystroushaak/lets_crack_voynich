# Why the space before or matters on f88r.27

[Paper model and manuscript details](out/trikrat-qokol.pdf), especially
sheets 8 and 9. [Hand rule and assumptions](gate.md).
All the following results condition on an inventory and a particular
family of machines. Removing this line was a retrospective diagnostic.
I had already seen its reading.

ZL and IT agree on these nine words. The gap before or is clear on
the scan. The RemoteFox mode supplies ZL on this side. There is no
third independent transcription here.

`qokol chol qokol qokol chol cheey or aiin oldal`

## What the writer can actually do

Start with 11 at the top and the key in [gate_four.py](gate_four.py).
Use the agreed spelling with v folded to u. One input letter writes
one group between dots. The position at the top before the first
letter tells the writer how many signs to take if the exception applies.

| Word | Top | Invented input | Pen strokes | Next top |
|---|---:|---|---|---:|
| 1 | 11 | doue | qo · k · o · l | 29 |
| 2 | 29 | due | ch · o · l | 18 |
| 3 | 18 | muoue | q · o · k · o · l | 28 |
| 4 | 28 | due | qok · o · l | 68 |
| 5 | 68 | due | ch · o · l | 57 |
| 6 | 57 | diis | ch · e · e · y | 34 |
| 7 | 34 | un | o · r | 65 |
| 8 | 65 | m | aiin | 7 |
| 9 | 7 | uerte | o · l · d · a · l | 18 |

The reader retraces the same settings. The input of words 2, 4 and 5
is `11 12 4` in **all 246** successful (table, start) pairs across the
eight minimum tables, with 30 to 32 starts each. All use three different
cuts for the three qokol. These properties survive every renaming of
the input letters. See [the trace](out/gate_28.tsv) and
[the complete set of starts](out/gate_four_examples.tsv).

## Two different deductions

1. **The length at word 4.** Use only the placement modulo 17.
   After the exception the pointer is at 11. Taking q, qo or qok
   leaves `okol`, `kol` or `ol` to write. Each ordinary mark moves
   the top by 11 minus its slot. This puts 11, 12 or 17 under the
   line before word 5. On 11 the next ch is forbidden because its
   letter is under the line. On 12 the writer can proceed through
   chol and cheey. Those add 6 and 11, exactly one turn modulo 17.
   The next o, in slot 12, now requires q. Only qok works. See
   [the three paths](out/gate_17_paths.tsv).
2. **The input of word 4.** This also depends on the cut in word 3.
   With four split slots, word 3 takes q. That brings slot 11 under
   the line for word 4, so the input is the same as for chol. With
   five split slots there are solutions in which word 3 takes qo
   instead. The input to word 4 is then `12 12 4`. The length qok
   remains forced. Equality with chol is lost.

## Train without this line

[gate_leave.py](gate_leave.py) removes its whole chain and uses
2,438 chains. The minimum is still four split slots. Thirteen choices
of physical geometry and split positions now give 705 command tables.
The three ways of pairing quarters across all 17 slots admit 4, 8
and 4 placements respectively on the reduced sample, none on the
original. [gate_seven.py](gate_seven.py) tries all 68 starts per table.

| Text consumed | Tables with a start | Table and start pairs |
|---|---:|---:|
| Through qokol number 3, word 4 | 705 | 23,151 |
| Plus chol | 509 | 1,854 |
| Plus cheey | 509 | 1,854 |
| Plus just the initial o of or | 8 | 246 |
| Whole line | 8 | 246 |
| Whole line with cheeyor | 509 | 1,854 |
| Whole line with oraiin | 8 | 246 |

See [prefixes](out/gate_seven.tsv), [one altered space at a time](out/gate_joins.tsv)
and [physical settings](out/gate_leave_keys.tsv). At the final chosen
geometry with the same four split slots, 16 tables fit without the
line. Eight have qo at 28. Their fourth word reads doue, their sixth
ends at 63 and the ordinary o at word 7 is forbidden. Eight have qok
at 28, read due and leave 34 before or. This is a rule that can be used
while writing. The selection of the rule used the text.

[gate_extra.py](gate_extra.py) tests the two possibilities at the first
qokol and three at the next. With at most five split slots four of the
six combinations work on the earlier sample and two on the complete-word
sample. The latter requires five. It allows both `qo q qok` and
`qok qo qok`. Allowing all 68 commands independently admits all six
on both panels. [Examples](out/gate_extra.tsv) and
[unrestricted results](out/gate_extra_wide.tsv).

## The apparent Italian

In arbitrary names the shape is `XTND MND ANTND MND MND MLLB NO A NDUGD`.
X has ten possible starting slots and may coincide with another label.
[gate_letters.py](gate_letters.py) tests individual vocabularies of
61 folded books and letter shuffles retaining word lengths. Nine
books admit all nine words somewhere, against 52 shuffled books.
[gate_book.py](gate_book.py) expands the allowed initial letter too.
Of [175 different book and reading pairs](out/gate_nine.tsv), 154
have zero of the eight adjacent pairs anywhere in that book and
21 have one. None has two.

The fitted spellings come from the vocabulary of Boccaccio's commentary.
One can find [muove due volte](out/gate_volte.tsv) at token offset
240432 in the model. From 18 that produces `qokol qokol oktal`.
The manuscript has `qokol qokol chol`. The third input would have to
be due again. The word list makes a useful hand exercise and fails
as a quotation from the book.

## How often does the whole match occur by accident?

[gate_deal.py](gate_deal.py) keeps every passage intact and exchanges
passages between chains, matching first and last status, length in
words and menu of cuts. Singletons stay put. [gate_refit.py](gate_refit.py)
searches the same 128 placements with at most four split slots on each
draw. These exchanges preserve the first screen by construction.

| Scope | Median links changed | Median failures with the printed table | Draws allowing a refit |
|---|---:|---:|---:|
| Across sides | 1,053 | 22 | [81 of 199](out/gate_refit_across_1_199.tsv) |
| Within a side | 679 | 10 | [93 of 199](out/gate_refit_same_side_1_199.tsv) |

[Fixed-table controls](out/gate_links.tsv) and the [independent repeat
of the original and omission fits](out/gate_refit_check.tsv) separate
sensitivity of the selected key from the freedom to choose another.
These are conditional comparisons. A perfect fit after a search is
common here. The next check carries a position [across lines](lines.md).
