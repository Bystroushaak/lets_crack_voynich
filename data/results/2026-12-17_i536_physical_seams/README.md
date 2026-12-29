# I536 follow-up: the -y to qo- association across physical gaps

```toml
name = "i536_physical_seams"
date = 2026-12-17
family = ""
what = "Check the I536 transition on held-out physical gaps."
question = "Does the -y to qo- association survive independent gap selection?"
measure = "Observed joint counts divided by the expected count from local marginals."
null = "Independent left and right features within page/panel and line-position quartile."
control = "Choose gap thresholds on separate bifolia without the target glyph features."
script = "data/results/2026-12-17_i536_physical_seams/physical_seams.py"
scripts = ["data/results/2026-12-17_i536_physical_seams/physical_seams.py"]
verdict = "holds"
result = "Observed over local expected: 1.4619, 1.5340 and 1.5531 for hands 1–3."
facts = []
files = ["physical_seam_counts.tsv"]
data_in_git = true
```

[I536](https://github.com/Bystroushaak/lets_crack_voynich/blob/b0c400f85d60f945ccb71a2ba5439a18acf0af2f/data/results/2026-12-16_transcription_check/README.md) reports that a word ending in EVA `y` is followed by a word beginning `qo` more often than expected. Its six ZL3b and IT2a per-hand raw counts reproduce exactly. This follow-up tests whether the association persists when held-out gaps are selected from published glyph-box geometry, without using the separator marks at those sites to select gaps.

| Hand | Optical and agreed transcribed gaps | Observed `-y` → `qo-` | Expected within page/panel and position quartile | Observed / expected |
|---|---:|---:|---:|---:|
| 1 | 1,286 | 80 | 54.723 | **1.4619** |
| 2 | 1,743 | 498 | 324.635 | **1.5340** |
| 3 | 3,373 | 554 | 356.715 | **1.5531** |

Geometry-only selection at the 95th-percentile gap threshold gives ratios 1.7794, 1.8754 and 1.9093 against global hand marginals; at the 99th percentile they are 1.6609, 1.6653 and 1.6890. The table is the more conservative check. Leaving out any one test bifolio for each hand leaves its adjusted ratio above 1.43.

## Method

- Match 1,912 eligible paragraph lines on the full unspaced written EVA string in ZL, IT and the [Voynich Explorer v1 data](https://simoneresearch.com/research/voynich/explorer/data/). Keep horizontal-supported baselines, skip drawing breaks, and require three positively ordered T1/TA glyph boxes. There are 59,269 candidate gap coordinates, with no duplicates.
- Assign whole bifolia to train or test by SHA-256 parity: 23 in each set, 21,284 training and 37,985 test sites. Calibrate the per-hand threshold on training gaps that both transcriptions join, excluding any preceding `y` or following `qo`. Measure gaps in local x-height units. A test candidate has a gap greater than the threshold and a next gap at or below it, to keep `q` and `o` together. Optical selection does not consult the test separator.
- For the conservative check, additionally require a certain separator in both readings. Expected counts sum the product of observed feature counts divided by the number of gaps within each page/panel and line-position quartile.

Glyph tiers describe annotation geometry, not blind independent transcriptions. In an auxiliary check of 11 target gaps and 11 same-line controls, an empty-column check at the strictest setting retained 7 target and 9 control gaps. Box separation does not guarantee clear parchment at every point. Two examples clear at all settings are [f88v.24 (33 pixels)](https://collections.library.yale.edu/iiif/2/1006233/1827,2562,118,67/full/0/default.jpg) and [f77r.34 (24 pixels)](https://collections.library.yale.edu/iiif/2/1006212/1079,2128,101,57/full/0/default.jpg). The result supports a visible association, not a word meaning or cipher mechanism.

## Reproduce

From the repository root, with Python 3 and the standard library:

```sh
python3 data/results/2026-12-17_i536_physical_seams/physical_seams.py > /tmp/i536-counts.tsv
diff -u data/results/2026-12-17_i536_physical_seams/physical_seam_counts.tsv /tmp/i536-counts.tsv
```

The script checks SHA-256 for the two pinned corpus TSVs and the public Explorer ZIP. To run offline against the same bytes, pass `--zl`, `--it` and `--explorer-zip`. The six archive counts, all held summaries and the three local ratios are in [the replay table](physical_seam_counts.tsv).

Sources: René Zandbergen and Gabriel Landini (ZL3b), Takeshi Takahashi (IT2a), Ryan Allen ([Voynich glyph map](https://ryanallen.com/voynich/glyph-map.html), CC BY 4.0), and Jonathan Simone ([Voynich Explorer data v1](https://simoneresearch.com/research/voynich/explorer/data/), decomposition 1.3.1, CC BY 4.0). Images remain with Beinecke Rare Book and Manuscript Library, Yale University, MS 408. No source data or image bytes are included.

Contribution by ArcticWinter with AI assistance.
