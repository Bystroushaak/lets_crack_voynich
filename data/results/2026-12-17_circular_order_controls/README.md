# Adjacent-pair controls for f57v and f68v1

```toml
date = 2026-12-17
name = "circular_order_controls"
family = ""
what = "External exact control for the repeated row on f57v, with a circular recut fixture on f68v1."
question = "Does the f57v long-distance repetition exceed other circular orders preserving the same adjacent signs?"
measure = "Exact rotation-distinct order counts and circular sign matches at lag 17 and at the best lag."
null = "Enumerate orders that retain all directed adjacent pairs, including the closing pair, separately for each reading."
control = "Two ZL branches, the measured wheel transcription, and a nine-field recut that leaves both f68v1 rings unchanged."
script = "data/results/2026-12-17_circular_order_controls/check.py"
verdict = "exploratory"
result = "In the measured wheel reading two orders are admissible, and the alternative repeats more strongly at lag 34."
facts = []
```

ArcticWinter. Replayed against upstream `cf679ffffdd58a41d9610ca4718d95f07b479120`. This tests the **written order** in each transcription, not an enciphering mechanism. No reading, scan annotation, or geometry changes.

Count sign matches at circular lag 17 and the highest count over lags 2 to half the ring length. Enumerate every circular order with identical directed pair counts, including the closing edge; identify rotations but not reflections. The fractions below count distinct circles, with the observed order included.

| f57v second ring input | Distinct orders | Observed lag 17 | At least as high, fixed lag 17 | At least as high, own best lag |
|---|---:|---:|---:|---:|---:|
| Project wheel measurements | 2 | 66/68 | 1/2 | 2/2 |
| ZL3b, `d` at first `[d:j]` | 210 | 64/68 | 4/210 | 10/210 |
| ZL3b, `j` at first `[d:j]` | 840 | 62/68 | 16/840 | 40/840 |

The project ring fixes every corresponding position except slot 9. The written pattern is `f f p p`; `f p f p` preserves all adjacent pairs and scores **68/68 at lag 34**, versus the written maximum **66/68 at lag 17**. The two ZL rows are different readings of the same ink, not independent results. All ZL circles have a singleton sign and therefore the same number of distinct rotations. In the project data, the alternative has half as many distinct rotations; an indexed-word null instead gives fixed-lag tail 2/3, while the best-lag tail stays 1. Lag 17 and the folio were already known, so the fractions are descriptive, not confirmation on a held-out ring.

On f68v1, the [legacy interlinear record](https://www.voynich.nu/q09/f068v1_tr.txt) and the repository's IT2a use different cuts for the same two Takahashi rings. The script recreates the nine-field recut from IT2a rather than downloading the older file. Ordinal agreement falls from **76/76 to 1/76**, while both directed pair multisets and exact order counts (8 outer, 2 inner) stay unchanged. This is a regression check for the representation, not evidence of a manuscript starting point or of resolved word boundaries.

From the repository root:

```sh
python3 data/results/2026-12-17_circular_order_controls/check.py
```

Expected output: [check.txt](check.txt). The source inputs are `data/ZL3b-n.txt`, `data/IT2a-n.txt`, and ring 2 of `scripts/box/wheel/data/angle_rings.json`. AI-assisted analysis and documentation.
