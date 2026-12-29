*Experiment proposal from kralyk, 3 Oct 2026, verbatim, as he sent it (in English). The analysis against the project's measurements is in `kralyk.md`.*

# Fixed-offset gapped word-pair test for a chained-signal cipher in the Voynich manuscript

Status: experiment design, not yet implemented.

## 1. Hypothesis under test

The text is a sparse-signal verbose cipher with the following structure:

- The synchronization unit is the paragraph.
- A **signal word** encodes one plaintext word (whole-word variant).
- Each signal word is followed by 5 to 10 **filler words**, then the next signal word.
- The number of filler words is a deterministic function of the signal word (the reader decodes a word, skips the indicated count, decodes the next).
- Filler obeys the same word-formation rules as signal and is improvised, largely by copying and modifying nearby words, including the signal word.

Not covered by this experiment: variants where the skip depends on running device state, or where only part of a word carries signal (see section 9 for a partial extension).

## 2. Prediction

If word `A` is a signal word with skip `k(A)`, the next signal word sits at a fixed offset `d*(A) = k(A) + 1` tokens ahead. Repeated plaintext word pairs therefore appear as repeated pairs `(A, B)` at that one offset.

So for a signal word `A`:

- The distribution of words at offset `d*(A)` differs from the distribution at other offsets.
- The difference is a spike at a single offset, not a smooth bump.
- Across words, the spike offsets are spread over the range 6 to 11 (5 to 10 words in between).

Because the exact counting convention is unknown, scan offsets 1 to 25 and treat 5 to 11 as the region of interest.

## 3. Expected effect size

Rough numbers, to set expectations:

- About 38,000 tokens and 8,000 word types in the manuscript; about 5,000 plaintext words under the hypothesis.
- The commonest plaintext word would occur roughly 150 to 250 times. The commonest plaintext word pair would recur perhaps 15 to 25 times in an analytic language, fewer (maybe 5 to 10) in inflected Latin.
- For a frequent pair such as `daiin` (about 2% of tokens) and `chedy` (about 1.3%), the chance count at one fixed offset is about 11.
- So the top few pairs should be clearly detectable, while typical pairs will not be individually. The test must aggregate over followers `B` for each `A`, and over words `A`.

Whether the aggregate is detectable at realistic parameters is not obvious. The positive control in section 7 is therefore required, not optional.

## 4. Data and preprocessing

**Source.** Zandbergen-Landini (ZL) transliteration in IVTFF format, EVA alphabet, from voynich.nu. Repeat with the Takahashi transliteration as a robustness check. Consult the IVTFF format description for the exact markup; the points below are what needs handling, not exact syntax.

**Steps.**

1. Keep running paragraph text only. Exclude labels, circular and radial text.
2. Strip inline comments and markup.
3. Uncertain readings: take the first alternative.
4. Words containing illegible glyphs: replace with a placeholder token `<UNK>`. Keep it in the sequence so offsets stay correct, but exclude it from all counts.
5. Uncertain spaces: run the whole analysis twice, once treating them as spaces and once as no space.
6. Gaps where text is interrupted by a drawing: treat as an ordinary word break.

**Per-token metadata to retain.**

- Folio, paragraph index, line index within paragraph, position within line, line length in words.
- Currier language (A or B) and illustration section.

**Sequence definition.** One sequence per paragraph. Offsets never cross a paragraph boundary.

## 5. Primary analysis

### 5.1 Definitions

- `d`: offset in tokens, 1 to 25.
- Test range `T = {5, ..., 11}`. Control range `C = {12, ..., 25}`. Offsets 1 to 4 are reported but used for neither, since short-range similarity dominates there.
- Target words: all word types `A` with at least `n_min = 30` occurrences (expected to be on the order of one to two hundred types).
- `F(A, d)`: the multiset of words at offset `d` after each occurrence of `A` in the same paragraph.

### 5.2 Per-word, per-offset statistic

For each target word `A` and offset `d`, compute a log-likelihood ratio (G statistic) comparing `F(A, d)` against a baseline distribution:

```
G(A, d) = 2 * sum over B of  O(B) * ln( O(B) / E(B) )
```

- `O(B)`: count of `B` in `F(A, d)`.
- `E(B)`: expected count, from the pooled follower distribution of `A` over the control range `C`, scaled to the size of `F(A, d)`.

Using `A`'s own control-range followers as the baseline (and not the global word frequencies) removes the effect of section vocabulary and topical clustering.

Counts are sparse, so do not use chi-square asymptotics. Calibrate with the permutation nulls in section 6.

### 5.3 Spike score

```
S(A)  = ( max over d in T of G(A, d)  -  median over d in C of G(A, d) ) / MAD over d in C of G(A, d)
d*(A) = the offset in T that attains the maximum
```

Also record the second-highest value in `T`. The hypothesis predicts one dominant offset, so the ratio of highest to second-highest is a useful descriptive measure.

### 5.4 Global statistics

- Number of target words with `S(A)` above the 95th percentile of its null distribution, with Benjamini-Hochberg correction at 5% across words.
- Sum of `S(A)` over all target words, compared with its null distribution.
- Histogram of `d*(A)` for significant words.

### 5.5 Variant excluding similar words

Local self-similarity inflates co-occurrence of `A` with words resembling `A`. The predicted signal is between unrelated words. Repeat 5.2 to 5.4 counting only followers `B` with edit distance greater than 2 from `A`.

## 6. Null models and confound controls

### 6.1 Permutation nulls

- **N1, within-paragraph shuffle.** Destroys all order, keeps paragraph vocabulary. Gives a flat profile over `d`. Lenient; reported for reference.
- **N2, within-line shuffle.** Keeps which words are on which line, so line-to-line similarity survives, but smears any exact offset. This is the main null.

Use at least 1,000 permutations each, with fixed seeds.

### 6.2 Line-length confound

Lines are very roughly ten words long, so offsets in the test range often land near the position directly above or below, where similar words are known to cluster. To separate this from a fixed linear offset:

- Stratify occurrences of `A` by the length of the line they are on (and by position in line). A real signal keeps the same `d*` across strata. Vertical copying produces a peak that moves with line length.
- Recompute the statistic in line coordinates (line difference, position difference). Vertical copying is sharper in these coordinates; a linear-offset signal is sharper in `d`.

### 6.3 Subcorpus consistency

Run separately for Currier A and B, and for the larger sections. The device or tables may differ between them, so `d*(A)` need not agree across subcorpora, but spikes should exist within each.

## 7. Validation on synthetic and control texts

### 7.1 Positive control (required)

Build a generator that implements the hypothesis:

1. Take a plaintext of about 5,000 words. Use at least two: a Latin herbal or recipe text, and a text in a less inflected language.
2. Map each plaintext word type to a distinct Voynichese word type, roughly frequency-matched.
3. Assign each signal word a skip in 5 to 10 by a fixed function of the word.
4. Generate filler in two ways: (a) sampled from the manuscript's word frequencies, (b) copy-and-modify from recent words including the signal word.
5. Break into lines and paragraphs with lengths drawn from the manuscript.
6. Inject miscounting errors at rates of 0%, 2%, 5%, 10%.

Run the full analysis and report the detection rate for each setting. This gives the test's power and determines how much a null result on the real text means.

### 7.2 Negative controls

- Shuffled manuscript text (N1 and N2 outputs treated as input).
- Natural-language texts of similar length. Expect structure at offsets 1 to 3 and nothing in the test range.
- Text from a self-citation generator (Timm and Schinner), if their code or sample output is available. This checks that copy-and-modify filler alone does not produce false spikes.

## 8. Follow-up if spikes are found: chain test

Define `f(A) = d*(A)` for significant words. Within each paragraph, follow the chain `i -> i + f(w_i)`.

Predictions under the hypothesis:

- Chains started at different positions merge onto the same track.
- Words on the chain are mostly words for which `f` is defined.
- The chain subsequence shows more repeated adjacent pairs than random subsequences of the same density, since adjacent chain words are plaintext word pairs.
- The chain subsequence has a word frequency distribution closer to natural language than the full text.

## 9. Extensions

- **Skip encoded by a word feature.** A skip tied to a feature (word length, first glyph, final glyph, suffix class) is more practical for a scribe than an arbitrary per-word value. Group occurrences by feature class instead of by word type and rerun section 5. Pooling raises power substantially.
- **Partial-word signal.** Replace the identity of `B` (and optionally `A`) with a single component (prefix, core, suffix) and rerun. This covers the variant where each signal word carries one letter. The search space is larger, so correct for the number of component definitions tried.

## 10. Interpretation

| Outcome | Reading |
|---|---|
| Several words with single-offset spikes that survive N2 and line-length stratification, offsets spread over the test range, chain test positive | Strong support. Proceed to chain extraction and frequency analysis of the chain. |
| Bump in the test range that tracks line length or disappears under N2 | Vertical copying. No support. |
| No spikes, and positive control shows high power | Fixed-skip, whole-word variant is ruled out at the tested parameters. |
| No spikes, and positive control shows low power | Uninformative. |

A null result never excludes stateful-device or codebook variants with state-dependent skips.

## 11. Outputs

- Heatmap of `G(A, d)`: target words by offset, real text beside N2 mean.
- Table of target words: count, `S(A)`, `d*(A)`, permutation p-value, adjusted p-value, top followers at `d*`.
- Histogram of `d*(A)`.
- Line-length stratification plots for the top 20 words.
- Power curves from the positive control.

## 12. Parameters to fix before running

| Parameter | Default |
|---|---|
| Offset scan | 1 to 25 |
| Test range | 5 to 11 |
| Control range | 12 to 25 |
| Minimum word count `n_min` | 30 |
| Similar-word exclusion | edit distance <= 2 |
| Permutations | 1,000 per null |
| FDR level | 5% |

Fix these before looking at real-text results, and report any later changes.

## 13. Related prior work

- Reddy and Knight (2011), "What We Know About the Voynich Manuscript". Average pointwise mutual information by distance over all word pairs; no significant long-distance correlations. https://aclanthology.org/W11-1511.pdf
- Marke Fincher, word permutation analysis of adjacent and separated word pairs, summarized at https://www.voynich.nu/a5_synt.html
- "An Analysis of the Relationship between Words within the Voynich Manuscript", Voynich conference 2022. Ordered word pairs within a three-word window. https://ceur-ws.org/Vol-3313/paper8.pdf
- Timm (2014), "How the Voynich Manuscript was created". Similar words recurring in nearby lines. https://arxiv.org/abs/1407.6639
- Timm (2016), "Co-Occurrence Patterns in the Voynich Manuscript". https://arxiv.org/abs/1601.07435
- Schinner (2007), "The Voynich Manuscript: Evidence of the Hoax Hypothesis", Cryptologia. Similarity against distance.
- Montemurro and Zanette (2013), "Keywords and Co-Occurrence Patterns in the Voynich Manuscript". Large-scale word distribution. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0066344

None of these conditions on the first word and looks for a per-word fixed offset, which is what this experiment adds.
