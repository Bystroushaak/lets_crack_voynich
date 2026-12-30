# Share of Labels Starting with `o`, by Set of Loci

```toml
date = "2026-12-30"
name = "labels_start_with_o"
family = "labels"
what = "Share of label loci (kind L) whose first word starts with `o` (and `q`), for four sets of loci (all; image labels only; by label type; one-word labels), read through box.sources in the default reading, ZL and IT, against running text and a length-matched null drawn from paragraph text of the same page."
question = "Which fraction of labels starts with `o`, for which set of loci, and is it more than a word of the same length from running text of the same page gives?"
measure = "Share of loci whose first word (as written, EVA) starts with `o` / `q`; per set, per label type, one-word labels separately; baselines: share of all paragraph words and of first words of paragraph lines starting with `o`."
null = "Per label one word of the same character length drawn from the paragraph words of the same page (fallback: pages of the same picture kind, then all pages), 1000 draws, two-sided empirical p (floor 0.002); exact expectation under the same pools is in the TSV."
control = "Planted excess of `o` in pseudo-labels drawn from the same pools (6% / 15% of the non-o ones forced to `o`, about +5 / +12 pp), 100 trials per set and reading, 300 draws each: detection at p<=0.05 and false-positive rate of unplanted pseudo-labels."
script = "data/results/2026-12-30_labels_start_with_o/labels_start_with_o.py"
verdict = "exploratory"
result = "Image labels (731 loci: no L0, no map, no wheel/column pages) start with `o` in 65.7% (ZL, default) / 65.5% (IT); all 1029 label loci 58.6% (ZL) / 57.5% of 883 (IT); `q` 0.8% / 1.2%. Running text: 21.5% of all words, 19.9% of first words of lines; the length-matched null for the labels is 20.7 +- 1.4% (p = 0.002, the floor of 1000 draws), so the excess is +45 pp for the image labels (+30 to +61 pp by type with n >= 40; L0 +14 pp); by type Lz 76.6, Lt 74.5, Ls 64.5, Ln 57.1, Lf 52.6, Lc 52.5, L0 41.1 (ZL). One-word labels 65.3% (651). The control passes: false-positive rate 0.01 to 0.07, planted +12 pp detected 0.96 to 1.00, planted +5 pp 0.82 to 0.97 on sets of 650 and more (0.23 to 0.52 on Lz, Lf). The number depends on the set: none of these sets gives 69.3%, which is I637 (621 of 896 labels whose first character stands on ring 2, without f57v, f66r, f49v, f76r and without labels starting `ch`, `sh` or a bench; IT 519 of 771 = 67.3%). 53.5% is all words in labels (641 of 1199 ZL, IT 537 of 1046 = 51.3%), not the first words. This measures a share, it does not test that `o` is a key."
facts = ["I693"]
scripts = ["data/results/2026-12-30_labels_start_with_o/labels_start_with_o.py"]
files = [
  "data/results/2026-12-30_labels_start_with_o/labels_start_with_o_run.txt",
  "data/results/2026-12-30_labels_start_with_o/labels_start_with_o.tsv",
  "data/results/2026-12-30_labels_start_with_o/labels_start_with_o_control.tsv",
]
data_in_git = true
filled = "30 Dec 2026"
```

## Sets of loci

A label = one locus of kind `L` in ZL (`<fNN.k,@Lx>`), so a multi-word label counts once and the first word decides. Words are taken as written (EVA, no layers), which for labels carries no extra letter (the sign layer finds none on kind `L`). The locus type is `word.locus_type` of `box.sources`.

- (a) All loci of kind `L`: 1029 in ZL / default, 883 in IT (IT has far fewer `L0`: 158 against 297).
- (b) Image labels = (a) without
  - `L0` (297 ZL / 158 IT): mostly letter columns on f66r and f49v, the circular diagrams f67/f69, f76r, f57v and the rosette text `fRos`;
  - the map pages `f85*`, `f86*`, `fRos` (in this data these hold only `L0` loci, so the rule removes nothing beyond `L0`);
  - the wheel and column pages `f57v`, `f66r`, `f49v`, `f76r` (only one non-`L0` locus remains there, an `Lx` on f66r).
  Result: 731 ZL / 724 IT. The 731 equals the quick recount from ZL3b-n.txt.
- (c) By type: `Lz` figure (zodiac and others), `Lt` water, `Ls` star, `Ln` figure, `Lf` plant, `Lc` vessel, `La`, `Lx`, `Lp` (the last three have 2 to 7 loci, only listed), `L0`; all pages and image-only.
- (d) One-word labels (one word in the locus): 651 of the 731 image labels.

## Numbers (share of loci starting with `o`, %, ZL; default reading differs by at most 0.3 pp, only on `L0` and all-loci rows, since his pages are `L0` or excluded)

| set | n | o | null | q |
|---|---:|---:|---:|---:|
| (a) all loci | 1029 | 58.6 | 22.5 | 1.2 |
| (b) image labels | 731 | 65.7 | 20.7 | 0.8 |
| Lz | 299 | 76.6 | 20.4 | 0.3 |
| Lt | 47 | 74.5 | 13.2 | 2.1 |
| Ls | 76 | 64.5 | 23.2 | 1.3 |
| Ln | 63 | 57.1 | 18.7 | 3.2 |
| Lf | 194 | 52.6 | 22.2 | 0.5 |
| Lc | 40 | 52.5 | 22.0 | 0.0 |
| L0 | 297 | 41.1 | 26.8 | 2.0 |
| all words in labels (not first words) | 1199 | 53.5 | | |
| (d) one word, all | 894 | 58.8 | 22.0 | 1.3 |
| (d) one word, image | 651 | 65.3 | 20.6 | 0.9 |
| multi-word, image | 80 | 68.8 | 22.2 | 0.0 |

IT: (a) 57.5 of 883, (b) 65.5 of 724, Lz 76.9, Lt 72.3, Ls 63.2, Ln 58.7, Lf 52.8, Lc 48.6, L0 20.9 (158). Full table incl. expectation and fallback share: `labels_start_with_o.tsv`; all printed numbers: `labels_start_with_o_run.txt`.

Comparison with running text (paragraph words, layers `noise` + `letters` so the sign letters of line and paragraph starts are not counted): `o` 21.5% of all 34390 words, 19.9% of 3805 line-first words (paragraph starts excluded); `q` 15.3% / 14.1%. Labels hold `q` at 0.8%, the opposite direction.

## Added after review (ZL; default identical, IT in brackets)

- All words in labels starting with `o`: 641 of 1199 = 53.5% (IT 537 of 1046 = 51.3%); in image labels 497 of 826 = 60.2% (IT 58.8%).
- Multi-word image labels (80; IT 99): first word `o` 55 of 80 = 68.8% (IT 68.7%), later words 17 of 95 = 17.9% (IT 19 of 115 = 16.5%). The `o` is a property of the first word.
- Image labels starting `ok` or `ot`: 325 of 731 = 44.5% (`ok` 21.6, `ot` 22.8; IT 318 of 724 = 43.9%), against 11.3% of text words (3899 of 34390). Second character after `o`: labels t 34.9 / k 33.0 / l 6.5 / p 5.4 / r 4.6 (n = 479), text k 28.2 / t 25.5 / l 22.6 / r 8.2 / p 4.2 (n = 7259): `l` is under-represented in labels (6.5 against 22.6%).
- Spread by page: 36 pages with 8 or more image labels, share of `o` from 15.4 to 100%; below 40%: 4 pages (f100v, f67r2, f75v, f89r1); IT 6 (adds f102v1, f89v2). The share is not uniform over pages.

## Limits

- The null matches only the length of the first word and the page; on `Lz` pages (zodiac) there is no paragraph text, so the pool is the whole picture class (fallback share 100%); overall about half of the labels fall back from the page pool. The excess is so large (+45 pp, null sd 1.4 pp) that the choice of pool does not matter for the verdict; it matters for the small types (La, Lx, Lp, n <= 7).
- Text baselines come from ZL (also for the default reading): the layers that strip the sign letters are learned on the text and are not available on his pages.
- Words with `?` in labels (45) are counted as written.
- Not tested: that `o` is a key or a wheel setting (that is I637, I638, I643); only the share and its range with a null.
