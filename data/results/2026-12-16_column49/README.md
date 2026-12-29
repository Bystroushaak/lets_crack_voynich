# The same three f49v lines contain cth in all three readings (I547)

```toml
date = 2026-12-16
name = "column49"
family = "astra"
what = "Check the October K2 locations on f49v against three readings and all explicit RemoteFox variants."
question = "Which bench locations and neighbouring marginal signs survive transcription changes?"
measure = "Complete text rows and literal margin readings for 26 alternating pairs of loci."
null = "Descriptive audit only. No chance test or choice of a new key."
control = "Raw files checked separately from box.sources for every locus and four bench counts on each line."
script = "data/results/2026-12-16_column49/column.py"
verdict = "holds"
result = "Rows 3, 11 and 18 contain cth in all three readings. A fourth at row 23 breaks a simple preceding-row rule. IT has another on row 2."
facts = ["I547"]
scripts = ["data/results/2026-12-16_column49/column.py", "data/results/2026-12-16_column49/check.py"]
commit = "fed6f675"
files = ["column.txt", "rows.tsv", "check.txt"]
data_in_git = true
filled = "16 Dec 2026"
```

The [October K2 review](../../kolo_pomucka_2026-10-09/kolo-alberti/list/oponent/oponentura.txt)
singled out **rows 3, 11 and 18** of [f49v](../../scans/f49v.jpg).
Each carries a `cth` in RemoteFox, ZL and IT. The first carries two.
The old observation survives the change of transcription. Three readings
of a single page do not replicate a proposed cipher. The original K2 rule
did not transfer to f76r.

## Row numbers and disagreements

Count text rows from one. For row n, its sign in the [left column](../../../images/cisla/f49v_sloupec_26.jpg)
is at locus 2n−1 and the text is at 2n. Row 3 thus means the sign at
f49v.5 and the text at f49v.6. The [full table](rows.tsv) keeps each
margin separately. The project parser maps numeric ZL signs to `?`, so
the table restores literal codes from ZL. RemoteFox codes in parentheses
use the same display convention.

| Reading | Rows with cth, repeated for each occurrence | Rows with ckh | Rows with cph and cfh |
|---|---|---|---|
| [RemoteFox](../../../remotefox/cteni/f49v.txt) | 3, 3, 11, 18, 23 | 2, 10, 12 | 1 each on row 1 |
| [ZL](../../ZL3b-n.txt) | 3, 3, 11, 18, 23 | 2, 10, 12 | 1 each on row 1 |
| [IT](../../IT2a-n.txt) | 2, 3, 3, 11, 18, 23 | 10, 12 | 1 each on row 1 |

The [end of row 2](../../kolo_pomucka_2026-10-09/kolo-alberti/list/oponent/f49v_r2_kontrast.jpg)
reads `ckhy` in RemoteFox and ZL and `cthy` in IT. No majority vote was
used. The four words with explicit alternatives in the RemoteFox file
give 24 combinations. None changes any of these counts under either
uncertainty setting. This checks only the alternatives that were recorded.

## A post hoc way to find the rows

All three readings put a marginal `y` on exactly five rows. Read the
following table down to the last row. The listed cth words use RemoteFox.

| Row with y | Sign immediately above it, RemoteFox / ZL / IT | Following sign, RemoteFox / ZL / IT | cth one row above | cth on the y row |
|---|---|---|---|---|
| 4 | r / r / r | e / e / e | `chcthy cthy` | none |
| 12 | @192; / @192; / ? | e / e / e | `cthol` | none |
| 19 | r / @192; / ? | e / e / e | `chochcthey` | none |
| 23 | d / d / d | e / e / s | none | `chctho` |
| 26 | k / k / k | end of page | none | none |

The first three y rows locate the old K2 examples by looking one row
back, without merging `r` with `@192;`. The fourth occurrence of y has
`cth` on its own row. Switching the offset after seeing row 23 would
change the rule. The fifth y has no cth on either row. The extra IT
occurrence on row 2 also falls outside these windows. Even the apparent
fourth `o … y e` block depends on the reading. At row 21 RemoteFox has
`o`, ZL has `@140;` and IT has `?`. At row 24 IT has `s`. These are
observations made after seeing the text, with no significance claim.

## Reproduction

From the repository root with the project Python environment, regenerate
the [summary](column.txt) and compare the rows. A [separate check](check.txt)
reads the raw records directly and verifies the 78 margin values and
312 sign counts in the archived table.

```bash
cd data
export PYTHONPATH=../scripts
d=results/2026-12-16_column49
out=$(mktemp -d)
python3 "$d/column.py" "$out"
cmp "$out/rows.tsv" "$d/rows.tsv"
python3 "$d/check.py"
```
