# Two limits of the frozen I586 reader

```toml
date = 2026-12-18
name = "i586_reader_limits"
family = ""
what = "Test the frozen I586 reader against a stricter local-order control and require coherent pointer state across words."
question = "Does the fixed 17.5-degree reader beat the tighter control or sustain a single path through running text?"
measure = "Minimum escapes and legal uninterrupted spans on the published even-folio split."
null = "Exact per-line reset-tagged sign trigrams and same-line word orders matched on initial sign and isolated readability."
control = "Replay the published controls and check joined spans against the upstream writer in ZL and IT."
script = "data/results/2026-12-18_i586_reader_limits/matched.py"
verdict = "exploratory"
result = "The tighter control removes 219 of the 225 excess escapes, and a no-reset path survives on only 1 of 1,900 multiword ZL lines."
facts = []
```

Independent checks by ArcticWinter, with AI-assisted analysis and code. Baseline: [I586](../2026-12-17_pointer_cost/README.md) at `3daa93b75da213a254ba3644bf17deb0361218e7`. No table refit, proposed plaintext, or claim about other wheel models.

## 1. Match local signs and word breaks more closely

On 1,915 held even-folio ZL lines (73,722 signs), the fixed 17.5° relaxed reader costs 7,489 escapes. The published pair-and-space shuffle costs 7,714 at the median. The new shuffle preserves each line’s exact sign trigrams after marking every sign with its reset-before and reset-after flags; the first and last two marked signs stay fixed. It costs 7,495 at the median (7,450–7,525), and 15 of 39 draws cost no more than the manuscript. A median draw changes 35,151 sign positions. The fixed-shortest variant likewise gives 10,106 observed versus 10,113 at the median. The original 38 control rows replay exactly. The new walks are not uniform samples, so these are descriptive comparisons, not p-values.

## 2. Require one coherent path through the middle word

Freeze the published fitted lookahead rule, allow one free initial pointer per span, and forbid both reset and escape inside the span. On ZL, 400 three-word spans have both pair joins separately, but only 312 have a single path, versus 301.2 expected when the successors are matched within the same line on initial sign and isolated readability. On IT the corresponding figures are 355, 276 and 271.5. All page-block intervals for the observed-minus-expected span counts include zero.

Only 1/1,900 complete multiword ZL lines and 2/1,976 IT lines have a coherent path with piece boundaries at spaces. Allowing pieces to cross spaces gives 1/1,900 and 3/1,976, respectively. ZL and IT are two readings of the same manuscript, not independent trials. This test uses the fixed lookahead word reader and disallows resets; the escape-count test above uses the published per-word reset regime. These results limit this particular reader, not the wheel hypothesis.

## Replay

Run `matched.py <pinned-checkout> --out <output-directory>` with the repository Python environment, and `spans.py <pinned-checkout> --out <output-directory>` with Python 3. The code does not update the source checkout.
