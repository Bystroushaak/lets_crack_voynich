# Does the bench contrast survive other ways of splitting the word? (I577)

```toml
date = "2026-12-17"
name = "bench_literal"
family = "astra"
what = "Count literal three-character spellings around each gallows in the current readings."
question = "Does I576 depend on word segmentation, ambiguous overlaps or a specific transcription?"
measure = "Share of cXh after ch or sh versus o and discordant pairs matched by side, X and suffix."
null = "Assign every ambiguous gallows the most and least favourable eligible window."
control = "Direct IVTFF, independent regex, current TSV tables, box.sources, IT agreement, strict ordinary words and manual sources without fallback."
script = "data/results/2026-12-17_bench_literal/literal.py"
verdict = "open"
result = "With six spelling options ZL bounds are 69.5 to 80.0 percent after ch or sh against 10.4 to 10.5 percent after o. Manual unambiguous cXh versus Xch is 23 to 0 and 13 to 61 respectively."
facts = ["I577"]
commit = "948f2f08"
scripts = ["data/results/2026-12-17_bench_literal/literal.py", "data/results/2026-12-17_bench_literal/verify.py"]
files = ["literal.txt", "manual_pairs.tsv", "matched.tsv", "plan.md", "rates.tsv", "verify.txt", "windows.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

[The first](https://voynich.rfox.eu/site/g/i/data/scans/f49v.jpg.html#f49v.6.1)
and [second](https://voynich.rfox.eu/site/g/i/data/scans/f49v.jpg.html#f49v.6.2)
words of f49v.6 in the owner's reading are **ch o tch y** and
**ch cth y**. I inspected the local scan. This is the third visible
row of text because the left column has separate locus numbers.
The extra o sits immediately before the alternative t spelling.

## What was counted

Following [I576](../2026-12-17_bench_order/README.md), consider each
k, t, p or f in a word. Call it X. Try the six literal strings cXh,
Xch, chX, Xee, eXe and eeX containing that X. Look immediately before
each string. Keep ch and sh together in the table below. There is no
wheel alphabet, conversion of ch to ee or requirement to parse the
whole word. This test assumes the recorded word boundaries.

For example, chkch admits both chk and kch around one k. Only the
latter would have ch to its left. In ZL 39 of 49 Xch windows after
ch or sh overlap another possible spelling of that gallows. This
does not make the 39 transcription errors. Report both counts.

| Reading | Previous | cXh | Xch | chX | Xee | eXe | eeX |
|---|---|---:|---:|---:|---:|---:|---:|
| ZL, unique | ch or sh | 556 | 10 | 3 | 5 | 31 | 90 |
| ZL, unique | o | 360 | 1389 | 1 | 1678 | 12 | 1 |
| IT, unique | ch or sh | 565 | 10 | 2 | 7 | 34 | 90 |
| IT, unique | o | 363 | 1429 | 1 | 1675 | 12 | 1 |
| Manual, unique | ch or sh | 23 | 0 | 0 | 0 | 3 | 2 |
| Manual, unique | o | 13 | 61 | 0 | 22 | 1 | 0 |

Unique means one eligible window at the gallows. Restricting to the
two columns cXh and Xch gives the original comparison. Including all
six columns changes the denominator. The [full counts](rates.tsv)
separate these questions.

Each cXh has exactly one window. For the six-way sensitivity bound,
include every gallows that could have this left context to minimize
the cXh rate. To maximize it include only those that must have this
context. Choose one window per eligible gallows independently. This
does not require a consistent decomposition across the whole word.
In ZL the resulting bounds are 556/800 to 556/695 after ch or sh and
360/3450 to 360/3441 after o. IT gives 565/812 to 565/708 versus
363/3490 to 363/3481. The spelling contrast survives these choices.

## A stricter comparison on the same side

For cXh versus Xch only, require the same X on the same page side
with an identical remainder of the word. Compare a site after ch or
sh with one after o. Forward means cXh in the former and Xch in the
latter. The [paired counts](matched.tsv) include all combinations,
so the same word may contribute more than once.

| Selection | Forward | Reverse | Equal |
|---|---:|---:|---:|
| ZL, all windows | 289 | 2 | 134 |
| IT, all windows | 316 | 2 | 138 |
| Same word in both, unique windows | 171 | 0 | 74 |
| Also exclude rare forms | 171 | 0 | 73 |
| Manual, unique windows | 36 | 0 | 6 |

The [manual pairs](manual_pairs.tsv) include 18 distinct forward
spelling pairs counted within sides. Ten forward occurrences are on
f49v, one on f58r, four on f66r and 21 on f85r1. These pages are
a small check. Their readings concern the same manuscript as ZL and IT.
Excluding f66r leaves 32 forward pairs, none reverse and two equal.

## Audit and reproduction

The older I215, I216, I218, I221, I385 and I465 informed the choice
of questions. No earlier counts enter the calculation. The restriction
to these six forms and the left contexts follows inspection of I576.
No mechanism or reading of plaintext follows uniquely from this result.

Run [literal.py](literal.py) and then [verify.py](verify.py) with
the repository scripts directory on the Python path. Give both the
same existing scratch directory with `--out`. The latter reads
[windows.tsv](windows.tsv) produced by the former. Compare stdout to
[literal.txt](literal.txt) and [verify.txt](verify.txt) for source
hashes and totals. The checks compare the ordered paragraph words
from corpus.read_source before adding any layers to both corpus tables
and the current box.sources word slots. A separate regex search checks
each window. This verifies consistency of the software readings. It
does not verify all glyphs against the scans.

Exclude f57v and f66r from ZL and IT as in I576. Omit words with a
question mark. Agreement requires an identical word at the same
line and ordinal. The ordinary subset also requires an empty noise
flag in both readings. The manual panel uses the four listed
READ_BY_REMOTEFOX sources with one certain variant and no fallback.
For its 97 eligible two-form cases the word must also occur literally
on the source line. See the [plan](plan.md).
