# A half-turn between words (I599)

```toml
datum = "2026-12-18"
jmeno = "pointer_distance"
rodina = "astra"
co = "Test a half-turn triggered by the distance from the last input to the next one."
otazka = "Does the shared circular ordering help select opposite pointers across a gap?"
mira = "Net gains of adjacent unique pairs, excerpt path counts and f107r.19 suffix orders."
nula = "9999 jointly permuted input orders with reselection and 9999 same-initial neighbour permutations."
kontrola = "Odd to even transfer, IT, firm gaps, frozen examples, mixed gaps and all 40320 suffix orders."
skript = "data/results/2026-12-18_pointer_distance/distance.py"
verdikt = "open"
vysledek = "The selected distances gain 36 and 44 even ZL pairs. Over 87% of permuted orders match or beat each gain. One fitted contact permits the eight-word ending of f107r.19 from phase 7."
fakta = ["I599"]
commit = "6d7fdb72"
skripty = ["data/results/2026-12-18_pointer_distance/arrangements.py", "data/results/2026-12-18_pointer_distance/distance.py", "data/results/2026-12-18_pointer_distance/neighbours.py", "data/results/2026-12-18_pointer_distance/passage.py", "data/results/2026-12-18_pointer_distance/suffix.py", "data/results/2026-12-18_pointer_distance/walk.py"]
soubory = ["changes.tsv", "contact_plan.md", "contacts.tsv", "draws.tsv", "examples.tsv", "f107r.txt", "fits.tsv", "initials.tsv", "long.tsv", "neighbours.tsv", "neighbours_plan.md", "order_plan.md", "orders.tsv", "plan.md", "reproduce.sh", "selected.tsv", "spans.tsv", "suffix.tsv", "suffix_plan.md", "summary.tsv"]
data_v_gitu = true
vyplneno = "18 Dec 2026"
```

[Walk through the eight words](../../../remotefox/astra/working_machines.md#eight-words-at-the-end-of-f107r19) ·
[Initial plan](plan.md) · [Contact comparison](contact_plan.md) ·
[Neighbour control](neighbours_plan.md) · [Suffix search](suffix_plan.md) ·
[Order control](order_plan.md)

## Which mark transfers?

Use [I598 pairs](../2026-12-18_pointer_prior/README.md) with one free
path per word. Start the previous word at disc position zero.
Keep priority for incoming 10 and 13 as in I594 narrow. At any other
active gap, the selected mark starts the next word on the pointer
opposite the last one, overriding the disc. Other gaps follow I594.
The directed distance is incoming minus outgoing input modulo 17.
The short distance is the smaller of the two circular distances.

| Mark chosen by net gain on odd ZL | Odd net | Even gains | Even losses | Even net | Even IT net | Permutations matching or beating even ZL |
|---|---:|---:|---:|---:|---:|---:|
| Directed 13 | +56 | 47 | 11 | +36 | +39 | 8,714/9,999 |
| Short 7 | +45 | 77 | 33 | +44 | +44 | 8,765/9,999 |

The control changes only the positions used to measure distances,
using one permutation for all pointers. It preserves the input paths
and the baseline machine. Each draw reselects its best mark on odd
ZL. The medians on even ZL are +55 and +71. There is no advantage
for the actual circular order on this test. [Scores](summary.tsv) ·
[all marks](fits.tsv) · [held subsets](selected.tsv) · [changed pairs](changes.tsv).
IT and ZL describe the same book.

## The gains are concentrated

On even ZL, 37 of the 47 directed gains are 16 to 12. Among the 77
short-distance gains, 42 are 8 to 15 and 23 are 8 to 1.
After seeing both halves, test these three slot pairs together.
Of 216 gains over both halves in ZL, 214 use the following contacts.

| Last pointer and input | Next pointer and input | Pieces at the gap | Gains |
|---|---|---|---:|
| P2, 16 | P4, 12 | y to ch | 91 |
| P4, 8 | P2, 15 | n to ch | 85 |
| P4, 8 | P2, 1 | n to qo | 38 |

The `three` model uses the three slot pairs on any pointer.
The `guarded` model restricts them to the pointers above.
[Other single-contact alternatives](contacts.tsv) include the best
outgoing input, incoming input and exact slot pair chosen on odd ZL.

When the right-hand words are reassigned within a line with their
first visible sign fixed, the guarded net gain among firm pairs is
144 versus 147.92 expected. Only 107 of 3,282 sites belong to groups
in which either rule's net score can vary. Within a folio side,
951 sites are in varying groups and 144 compares with 143.18
expected. These controls preserve visible initials and so cannot
decide why these initials are common. [Neighbour tests](neighbours.tsv).

## Carry the state through passages

Count every contiguous excerpt of at least two words on eligible
lines outside numbered folios 40, 58, 80 and 108. Start each excerpt
at phase zero with the first pointer free. Keep all recorded spaces
active for this comparison. The words may now have multiple paths.
[All counts](spans.tsv) · [long changes](long.tsv) · [examples](examples.tsv).

| ZL rule | Readable | Unique | New | Lost | Complete lines |
|---|---:|---:|---:|---:|---:|
| I594 | 6,013 | 4,831 | 0 | 0 | 13 |
| Directed 13 | 6,215 | 4,932 | 324 | 122 | 10 |
| Short 7 | 6,119 | 4,917 | 398 | 292 | 15 |
| Three slot pairs | 6,424 | 5,121 | 467 | 56 | 14 |
| Three exact contacts | 6,431 | 5,118 | 451 | 33 | 14 |

Short 7 removes the P4 input 12 reading of `ch` in the I597 example
`qokar ch okeey` on f108r.8. The 12 to 2 move triggers a half-turn.
The P1 input 13 path remains. The intended input is unknown.
The same rule introduces a second path on f54v.4 and loses the
phase-16 reading on f107r.19. The guarded version retains both
earlier examples and both readings of the f108r.8 collision.
It admits `daiin chol oldaiin` on f54v.16. Of the previously unique
ZL excerpts, 94 become ambiguous. No formerly unique excerpt changes
to a different unique path under this version.

## Selected ending of f107r.19

Now allow a visible gap to be active (A) or continuous (C). For
a continuous gap, use the next pointer in the ordinary within-word
walk and advance the disc by the change in input. The written cut
remains between pieces. [Suffix search](suffix.tsv) also checks
joining the spellings without requiring the cut between contacts.

I594 reaches the last six words from phase 16. The guarded rule
adds `aiin` from phase 3 and `ylar aiin` from phase 7. The latter
uses CAAAAAA. Only the P4/8 to P2/15 change is needed on that path.
At the continuous gap the writer uses 12 twice on successive pointers.
ZL has a comma there and IT a dot. The earlier word `sheey` is
unreadable under this table. The starting phase was selected after
seeing the passage. [Word-by-word trace](f107r.txt).

| Rule | Gaps | Admissible orders out of 40,320 | With the same initials out of 12 |
|---|---|---:|---:|
| I594 | CAAAAAA | 553 | 0 |
| Single P4/8 to P2/15 | CAAAAAA | 1,715 | 1 |
| Guarded | CAAAAAA | 508 | 1 |
| Guarded | Free | 6,335 | 3 |

Each order may choose its initial phase. No final disc position is
prescribed. For the actual order the guarded model admits exactly
one of 2,176 phase and gap combinations. The final disc position
is zero. These are exploratory counts after selecting the suffix
and rule. They are not a significance test for the book.
[Order counts](orders.tsv) · [same-initial permutations](initials.tsv).

## Reproduction

Run in the project environment from the repository root.

```sh
export PYTHONPATH="$PWD/scripts" && cd data/results/2026-12-18_pointer_distance && sh reproduce.sh "$(mktemp -d)"
```

For the eight-word example alone, save [walk.py](walk.py) beside
[hold_last.py](../2026-12-18_pointer_handoff/hold_last.py).
Run `python3 walk.py`. The inputs, first pointer, initial phase and
gap choices are supplied. This is a replay of a possible writing
path. The Latin alphabet mapping remains unknown.
