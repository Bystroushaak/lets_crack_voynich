# I544 follow-up: which local passes depend on the preceding group?

```toml
date = 2026-12-17
name = "bench_incoming"
family = ""
what = "Separate cross-group pointer dependence from the within-group mark rule in I544."
question = "Does the preceding tail improve compatibility on this panel?"
measure = "Local acceptances, uninterrupted segments and legal starts on sensitive boundaries."
null = "Shuffle tails within page face, position quartile and predecessor piece count."
control = "Reconstruct all I544 rows from the printed bands for both update rules."
script = "data/results/2026-12-17_bench_incoming/replay.py"
verdict = "undecided"
result = "Starting every group at home passes 98 segments instead of 84. Real tails have no consistent advantage."
facts = []
scripts = ["data/results/2026-12-17_bench_incoming/replay.py"]
commit = "74592823"
files = ["replay.py"]
data_in_git = true
filled = "17 Dec 2026"
```

In [I544](../2026-12-16_benchreader/README.md), RESET returns home **after a bench**.
It still carries the final pointer into the next group. Here the comparison keeps
that same rule inside each group but starts **every group at home**. It does not
change the bands, segmentation, or required marks. This is a post hoc check,
not another reading of the drawing.

| Start rule | Local passes out of 22,782 | Uninterrupted segments read in full |
|---|---:|---:|
| I544 RESET | 11,701 | 84 |
| Start each group at home | 11,952 | 98 |

The [replay](replay.py) reads the published bands, reconstructs all 88,723
unmarked paths, and tests each observed spelling from all 17 possible starts.
It verifies the entire [local ledger](../2026-12-16_benchreader/words.tsv)
for RESET and CARRY. A known tail needs only a splittable preceding group,
even if that group's marks were illegal. With an unsplittable predecessor,
the original local score allows any start. An intact segment permits no such
escape: one failed group disqualifies the segment.

There are **484** noninitial cases with a known preceding tail where at least
one but not all starts work. Of those, 147 pass using the actual tail.
Starting at home loses 25 of these and gains 321 others. Those changes do
not sum to the total difference: starting at home also loses 45 passes where
the original local rule allowed an unknown start. Home privileges unmarked
initial signs. Its higher count is not evidence for a word-reset mechanism.

## Are the actual incoming pointers unusually good?

Within each split, take adjacent groups in the same segment where both
shapes split, including those insensitive to the pointer. Keep receiving
groups fixed. Exchange the preceding tails within the same page face,
receiving position quartile on the full line (zero-based floor of 4i/n),
and predecessor piece count. Score only the 484 sensitive receivers.
The mean averages over all donors in each cell, including the actual donor.
Singletons stay fixed. These are local tests, not new encodable streams.

| Original split | Sensitive | Actual passes | Expected after exchange | Draws at least as high, of 1,999 |
|---|---:|---:|---:|---:|
| 0 | 237 | 83 | 81.67 | 884 |
| 1 | 247 | 64 | 80.81 | 1,993 |

The first split is close to chance under this comparison. The second has
fewer actual passes than expected. This gives no consistent advantage to
the actual preceding tail. Neither rule comes close to the original 90% screen.

## Reproduce

From the repository root with Python 3 and the standard library:

```bash
python3 data/results/2026-12-17_bench_incoming/replay.py
```

Uses the original [segment layout](../2026-12-16_benchreader/layout.py) and
[Currier B panel](../2026-12-15_g9control/eva.tsv) at
[74592823](https://github.com/Bystroushaak/lets_crack_voynich/tree/74592823535801c10b6e663498fa714cfb8f569a).
Seed 54417 per split. No new corpus, key fit or plaintext claim.

Contribution by ArcticWinter with AI coding assistance.