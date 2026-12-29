# The line above an attached y (I550)

```toml
date = "2026-12-16"
name = "prior"
family = "astra"
what = "Check whether the last visible unit on the line above predicts the o at word three of I549."
question = "Does the preceding ending matter less after an attached y than after other A21 signs?"
measure = "Within-page conditional odds for a preceding y ending and an o start at word three, plus a direct interaction."
null = "Condition on ending and outcome counts by page and sign. For the interaction also hold total overlaps fixed."
control = "Exact power by tilting, integer enumeration, a synthetic channel, IT, matched bases and plain spaces."
script = "data/results/2026-12-16_prior/run.py"
verdict = "open"
result = "After opening y, 22/76 versus 45/156. Only 23 pages inform the conditional contrast. No reliable evidence of attenuation or persistence."
facts = ["I550"]
scripts = ["data/results/2026-12-16_prior/run.py", "data/results/2026-12-16_prior/lines_prior.py", "data/results/2026-12-16_prior/law.py", "data/results/2026-12-16_prior/verify.py", "data/results/2026-12-16_prior/check.py", "data/results/2026-12-16_prior/selection.py"]
commit = "4b241881"
files = ["plan.md", "selection.md", "zl.tsv", "it.tsv", "counts.tsv", "conditional.tsv", "omnibus.tsv", "selection.tsv", "run.txt", "selection.txt", "verify.txt", "check.txt"]
data_in_git = true
filled = "16 Dec 2026"
```

[Line 7 on f79v](https://voynich.rfox.eu/site/g/i/data/scans/f79v.jpg.html#f79v.7.8)
ends in `solchedy`. [Line 8](https://voynich.rfox.eu/site/g/i/data/scans/f79v.jpg.html#f79v.8.1)
opens with `ychedy qotey okedy`. How often do we see that third word
begin in `o` if the opening sign is `y` but the previous ending changes?

| Last CANON unit above | Third word starts in o | Other starts | Share |
|---|---:|---:|---:|
| y | 22 | 54 | 28.95% |
| Anything else known | 45 | 111 | 28.85% |

**The two rates are close. The evidence is too sparse to identify a reset.**
A disc reset to a fixed position would erase its own previous position.
A relative turn would preserve differences. To distinguish these on a
candidate machine, vary that position with the same input, other settings
and opening sign. The manuscript gives us neither that controlled input
nor a view of the previous disc position. The last visible unit could be
a poor proxy even for a machine with substantial memory.

## Primary comparison

The [plan](plan.md) at `557764a6` follows a pair of signs selected in
[I549](../2026-12-16_signs/README.md). Here the new comparison is across
line boundaries. Use all ZL non-paragraph A21 starts with three or more
words, consecutive loci in the same paragraph on the same page and
known endpoints. Of 787 candidate lines four lack the required neighbour
and six have an unknown endpoint. Of 777 retained lines 232 begin with
the attached `y`. These counts use a different sample from I549's matched
groups. The proposed extra signs remain annotations.

For a page and current sign, count how often a previous final `y` and
a current third word starting in `o` coincide. With both margins fixed,
the overlap follows a hypergeometric law under conditional independence.
Convolve across groups and use twice the smaller inclusive tail.
Only groups with variation on both sides inform this test. Treat the
readings as exchangeable within a group under the null. Serial or
paragraph-level effects within pages could violate that assumption.

| ZL contrast | Observed | Expected | Conditional odds ratio | 97.5% interval | Two-sided p |
|---|---:|---:|---:|---:|---:|
| Opening y | 22 | 23.73 | 0.74 | 0.26–2.03 | 0.616 |
| Other signs, each held fixed | 43 | 40.44 | 1.36 | 0.59–3.25 | 0.477 |
| Relative effect for y | 22 | 24.06 | 0.55 | 0.14–2.09 | 0.401 |

The first and third rows are the two primary tests at 0.025 each.
The middle row describes the comparison group. Only 23 of 109 pages
supply variation on both sides for opening `y` (92 lines). The third row
conditions also on the total 65 overlaps across all signs. This removes
a common ending effect on the log odds scale. Its estimate is fitted
directly. A ratio below one can reflect a reversal as well as a weaker
effect. The evidence does not establish either interpretation.

Exact power at a twofold interaction in either direction is 12–14%,
rising to 52–59% at a fourfold difference. See [conditional.tsv](conditional.tsv)
for tilted conditional distributions summarized by rejection probability,
including a null check at odds one. The final unit alone cannot decide
between the operations.

## Diagnostics

- [Counts](counts.tsv) and paired rows for [ZL](zl.tsv) and [IT](it.tsv)
  use each transcription's own line marks. The IT counts after opening
  `y` are 22/82 versus 46/167. The interaction p is 0.252. These readings
  cover the same manuscript. Only the ZL rows have gallery links.
- Matching on hand, language and written base instead of page, or
  restricting to two plain spaces through word three, yields no clear
  contrast either. `clear` records this space check.
- [All previous endings](omnibus.tsv) give permutation p = 0.696 in
  ZL and 0.326 in IT. Sum squared deviations of o counts by ending
  after centring within page. In 32 controls per reading, overwriting
  60% of shuffled outcomes by the rule “o after y or am” was detected
  32 times in each. Random assignments gave 2 and 4 hits at 0.05.
- [After seeing the counts](selection.md), I checked whether a final
  `y` predicts the choice of the next A21 sign itself, including short
  lines. Of 791 ZL pairs, 77 have `y` on both sides against 81.51 expected
  by page and 76.77 by base. See [selection.tsv](selection.tsv).
  This does not test the presence of a sign against no sign.

## Reproduce

Run from the root with Python 3.13 and NumPy. The first path after
`scripts` provides the overlap routine from I549. Use a fresh output folder.

```sh
export PYTHONPATH=scripts:data/results/2026-12-16_signs
python3 data/results/2026-12-16_prior/verify.py
python3 data/results/2026-12-16_prior/run.py --out prior-check
python3 data/results/2026-12-16_prior/selection.py --out prior-check
python3 data/results/2026-12-16_prior/check.py --out prior-check
```

[Small cases](verify.txt) enumerate outcome permutations and check the
interval inversion. [Integer counts](check.txt) reconstruct the six
page-based tails independently from the exported pairs.
