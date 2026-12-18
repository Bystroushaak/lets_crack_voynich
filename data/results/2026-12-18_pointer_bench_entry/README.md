# When to use the opposite copy of 10 (I594)

```toml
datum = "2026-12-18"
jmeno = "pointer_bench_entry"
rodina = "astra"
co = "Allow the opposite pointer for selected input sequences starting with 10 after a space."
otazka = "Can the writer produce daiin and dy inside a line while retaining the earlier readings?"
mira = "Pairs, uninterrupted prefixes, unique triples, all multiword spans and complete lines."
nula = "All 136 two-slot choices, all 131072 subsets, matched same-line triples and whole-line permutations."
kontrola = "Second transcription, direct reader, planted messages, all earlier unique traces and target removal."
skript = "data/results/2026-12-18_pointer_bench_entry/bench_search.py"
verdikt = "open"
vysledek = "The fitted narrow switch admits 288/590 daiin and 113/219 dy pairs outside the four fitting folios in ZL. It adds 709 readable ZL spans with no losses. Only 13/3587 outside lines read completely."
fakta = ["I594"]
commit = "20ba95a6"
skripty = ["data/results/2026-12-18_pointer_bench_entry/all_spans.py", "data/results/2026-12-18_pointer_bench_entry/bench_replay.py", "data/results/2026-12-18_pointer_bench_entry/bench_search.py", "data/results/2026-12-18_pointer_bench_entry/evaluate.py", "data/results/2026-12-18_pointer_bench_entry/guarded.py", "data/results/2026-12-18_pointer_bench_entry/narrow.py", "data/results/2026-12-18_pointer_bench_entry/opposite.py", "data/results/2026-12-18_pointer_bench_entry/order.py", "data/results/2026-12-18_pointer_bench_entry/trade.py", "data/results/2026-12-18_pointer_bench_entry/verify_entry.py", "data/results/2026-12-18_pointer_bench_entry/whole.py"]
soubory = ["changes.tsv", "evaluate.txt", "examples.tsv", "f54v.txt", "f57r.txt", "guard.tsv", "guard_changes.tsv", "guard_plan.md", "guarded.txt", "lines.tsv", "long.tsv", "losses.tsv", "narrow.tsv", "narrow.txt", "narrow_changes.tsv", "narrow_plan.md", "narrow_test.tsv", "order.txt", "orders.tsv", "pairs.tsv", "pairs_by_word.tsv", "plan.md", "reach.tsv", "replay.txt", "reproduce.sh", "seams.tsv", "search.txt", "spans.tsv", "spans.txt", "summary.tsv", "test.tsv", "third.tsv", "trace.txt", "trade.txt", "verification.txt", "whole.tsv", "whole.txt", "winners.tsv"]
data_v_gitu = true
vyplneno = "18 Dec 2026"
```

[Walk through f57r.5 and f54v.4](../../../remotefox/astra/working_machines.md#use-the-opposite-copy-of-10).
[The previous test](../2026-12-18_pointer_start/README.md) found that
forcing initial input 10 to pointer 1 after every space prevented
every internal `daiin` and `dy` in the outside sample. The same
input on pointer 3 gives `d`. The two placements of `10 12 9 8`
give `o · ch · k · v` and `d · ai · i · n`.

## Instructions tested

Keep the I592 table, counterclockwise steps within a word and the
three marks on the second disc. Within a word the disc follows each
input change. The net movement is the last input minus the first,
modulo 17. At the next space, for positions 9, 12 and
14 use pointer 4, move clockwise one pointer, or move counterclockwise
one pointer, respectively. Else stay on the last pointer. Initial
13 still overrides this choice with pointer 1. Only the override
for input 10 immediately after a space changes. Use pointer 1 unless
the following condition selects pointer 3.

1. [Simple](plan.md). The second input would give `ch` or `sh`
   on pointer 4. These are inputs 12 and 16. This loses 11 earlier
   outside spans in each transcription, including words starting
   with `och` and `osh`. See [lost pairs](losses.tsv).
2. [Guard](guard_plan.md). Keep pointer 1 if the third input would
   give `e` or `d` on pointer 3. This recovers those 11 spans but
   still loses both readings of `chal ochaly` on f58r.19. RemoteFox
   marks the space as uncertain. Joining the words fails even in
   I592. See [span totals](spans.tsv) and [verification](verification.txt).
3. [Narrow](narrow_plan.md). Select 3 only for a prefix `10 12 9`
   or a complete word `10 16`. This retains both readings on f58r.19.
   It could remove an earlier reading of internal `osh` or a word
   starting with `ochk`. Neither occurs internally in these samples.

These choices were fitted to two known target words and the observed
losses. The writer must know the next one or two inputs and where the
word ends. No assignments of Latin letters to inputs are known.

## How far does the narrow switch get?

Use the paragraph lines eligible under I588. Exclude folios 40, 58,
80 and 108 used to choose the I592 marks for the outside comparisons.
ZL and IT transcribe the same manuscript. Each excerpt starts at disc
position zero with the first pointer free. Keep recorded spaces and
carry the state through the rest of the excerpt without a reset.
A reading is an input sequence and pointer path that reproduces the
transcribed signs.

| Outside sample | Internal occurrences | With predecessor | Unique pair | From line start through target |
|---|---:|---:|---:|---:|
| ZL daiin | 590 | 288 | 254 | 28 |
| ZL dy | 219 | 113 | 93 | 4 |
| IT daiin | 637 | 321 | 293 | 34 |
| IT dy | 219 | 110 | 91 | 3 |

Every failed pair already lacks a path for the preceding word
with a free start and its actual right context. The simple and
narrow rules give equal path counts on every such pair.
[Individual pairs and simple rule extensions](reach.tsv) ·
[narrow prefixes and triples](narrow_test.tsv) · [checks](verify_entry.py).

Counting every contiguous span of at least two words, including
the four fitting folios, yields the following [totals](narrow.tsv).
Spans can overlap.

| Source | Tested | Readable I592 | Readable narrow | Added | Lost |
|---|---:|---:|---:|---:|---:|
| ZL | 137,005 | 5,863 | 6,572 | 709 | 0 |
| IT | 136,934 | 5,476 | 6,225 | 749 | 0 |

Every formerly readable span retains its path count. Every formerly
unique path retains the same trace. Only 13 of 3,587 outside ZL
multiword lines and 15 of 3,694 in IT read in full.

## How much is specific to the targets?

Among [136 pairs](pairs.tsv) of possible second inputs, 12 and 16
alone maximize uniquely readable triples for the simple rule in
each sample. Removing every triple containing either target removes
nearly all the advantage. [All subsets](summary.tsv) also include
larger trigger sets that score higher.

| Sample | I592 | Simple | I592 without targets | Simple without targets |
|---|---:|---:|---:|---:|
| Odd ZL | 458 | 536 | 434 | 434 |
| Even ZL | 354 | 417 | 341 | 342 |
| Even IT | 328 | 395 | 314 | 316 |

The narrow rule gives 416 unique triples on even ZL against a
matched mean of 431.69. Even IT gives 394 against 403.82. Hold the
first word fixed and reassign the successors from distinct positions
on the same line, matching initial signs and isolated readability.
The repair gives no general advantage on this test.

## Eight words on f54v.4

The [actual order](f54v.txt) has one path from zero. Among 20,160
distinct orders, 227 have a path and 179 have exactly one. Only two
of 120 permutations preserving the initial sign of every word work.
Both have a unique path. They exchange the first `chol` and `chor`.

```text
dar chor cheky chol okaiin chody chol dy
dar chol cheky chor okaiin chody chol dy
```

Of 2,264 outside ZL lines of at least eight words, only eight
have any order preserving those initials with paths for all words
individually. Two have orders with a unique continuous path.
The other is f104v.4 with 8 of 86,400 permutations and no path
for the recorded order. Under independent uniform permutations
within each line preserving initials, the exact chance of at
least one such unique line is about 1.68%. The length cutoff
was chosen after seeing the example. This is exploratory.
[Orders](orders.tsv) · [eligible lines with viable orders](whole.tsv) ·
[combined probabilities](whole.txt).

## Reproduce

Save [opposite.py](opposite.py) beside [hold_last.py](../2026-12-18_pointer_handoff/hold_last.py)
for a standalone reader and writer using only Python's standard library.

```sh
python3 opposite.py --narrow
python3 opposite.py --narrow "qokcho daiin cheeodam"
python3 opposite.py --narrow --phase 16 "cholal dy cheeody okeeey cheodaiin aldy"
```

Without a flag the reader uses the simple rule. Use `--guard` for
the intermediate version. [Planted messages](replay.txt) and
[three-way checks](verification.txt) compare generated traces with
the reader and the word-level counts.

With the project environment active, run from the repository root.
Choose a fresh output directory to keep the archived results intact.

```sh
export PYTHONPATH="$PWD/scripts" && cd data/results/2026-12-18_pointer_bench_entry && sh reproduce.sh "$(mktemp -d)"
```
