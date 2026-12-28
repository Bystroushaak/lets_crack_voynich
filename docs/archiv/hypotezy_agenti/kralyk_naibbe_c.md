*Experiment proposal from kralyk, 3 Oct 2026, verbatim, as he sent it (in English). The analysis against the project's measurements is in `kralyk.md`.*

# Naibbe cipher with neighbour-copied choices: generator and carrier-slot test

Status: experiment design, not yet implemented.

## 1. Hypothesis under test

The text is a dense verbose homophonic cipher of the Naibbe type, in which the encipherer's free choices are made by imitating nearby words instead of by a random device.

- Every word carries one or two plaintext letters. There are no filler words.
- Each letter has several interchangeable encodings (homophones).
- The scribe picks among homophones so that the new word resembles words already written nearby: earlier in the line, or in the line above.
- The reader inverts the tables and never needs to know how the choice was made.

This would explain the manuscript's neighbour similarity as a by-product of homophone choice, while the letter identity carries the message.

The experiment has two parts:

- **Part A (forward):** modify the Naibbe cipher this way and check whether its output matches the manuscript better than the original.
- **Part B (inverse):** build a diagnostic that separates signal-carrying word components from freely chosen ones, calibrate it on Part A output where the truth is known, then run it on the manuscript.

## 2. Background: the Naibbe cipher

Summarized from secondary descriptions and excerpts of Greshko (2025). Verify every point against the paper and its tables before implementing.

1. The plaintext (Latin or Italian) is respaced into one-letter and two-letter chunks, roughly half each, using dice.
2. There are six substitution tables (alpha, beta1, beta2, beta3, gamma1, gamma2). A card draw selects the table for each letter, so tables are used in fixed average proportions.
3. A one-letter chunk becomes a whole word taken from the selected table.
4. A two-letter chunk becomes one word: the first letter gives a prefix and the second a suffix, each from its own selected table.
5. Unigram words are organized so that many words in one table share a prefix, and most words for one letter share a suffix across tables. So for unigrams, the table choice largely sets the prefix and the letter sets the suffix.
6. There are no nulls. Table choice and respacing are independent random draws, so the cipher produces no neighbour similarity or other longer-range patterns.

Known limitations reported by the author and by forum reviewers:

- It fits Voynich B incompletely. The author states it can generate about five sixths of Voynich B tokens.
- Only about 29% of Naibbe word types occur in the manuscript, since prefixes and suffixes combine freely.
- The tables were fitted to the manuscript, so matching the fitted properties is not independent evidence.

A related earlier step: on the Voynich Ninja forum, Greshko tried a variant with deterministic consonant-vowel bigrams in which encrypted bigrams are reused on successive lines where possible.

## 3. The modification (Naibbe-C)

Replace the card draw with a neighbour-dependent selection rule. Decryption is unchanged.

**Neighbourhood.** For the word being written: the previous `k` words on the same line, plus the words in the line above within `+/- m` positions of the current horizontal position. Defaults `k = 3`, `m = 1`.

**Selection rules to implement.**

| Rule | Description |
|---|---|
| S0 | Original: card draw for every letter. Baseline. |
| S1 | With probability `p`, reuse the table that a randomly chosen neighbour word used in the same role (unigram, prefix, or suffix). Otherwise draw a card. |
| S2 | With probability `p`, pick the table whose output has the smallest edit distance to any neighbour word. Otherwise draw a card. |
| S3 | S2, and respacing also imitates neighbours: prefer the unigram or bigram split that gives the more similar word. |

Notes:

- Under S1 the long-run table proportions equal the card proportions, because every copied choice traces back to a card draw. Under S2 and S3 they can drift; record them.
- S1 is what a scribe would do when working by table. S2 is what a scribe would do when working by eye. Both are plausible, and they leave different traces.
- At paragraph and page starts there is no neighbourhood; fall back to S0.

**Optional extension (S4).** Add one free slot to the word grammar that carries no signal and is always copied from a neighbour. This tests the variant where freedom exceeds what six tables provide. It changes the cipher's tables, so treat it as a separate model.

## 4. Part A: does Naibbe-C match the manuscript better?

### 4.1 Setup

- Plaintexts: the Latin and Italian texts used in the Naibbe paper if available, otherwise comparable 15th-century herbal, medical, or astrological texts.
- Generate ciphertext at manuscript scale (about 38,000 tokens) with line and paragraph lengths drawn from the manuscript.
- Fit `p`, `k`, `m` on half of the manuscript's folios, evaluate on the other half. Split within each Currier language.
- Compare against Voynich B primarily, since that is what the Naibbe tables target.

### 4.2 Metrics

Properties the original cipher already targets (must not get worse):

- Glyph frequencies; first- and second-order glyph entropy.
- Token length distribution.
- Word type frequency distribution and overlap with manuscript word types.
- Conformity to the word slot grammar.

Neighbour properties (expected to improve):

- Proportion of words having an identical word, or a word at edit distance 1 or 2, at each relative position on the same line and in the three lines above (Timm 2016 tables).
- Decay of similar-word probability with distance (Schinner 2007).
- Glyph-level mutual information across word boundaries, and the share destroyed by shuffling word order.

Properties that should stay manuscript-like:

- Adjacent-word mutual information after subtracting a within-line shuffle baseline (small in the manuscript).
- Count of repeated three- and four-word sequences (near zero in the manuscript).

Not expected to be reproduced: line-start and line-end effects. Report them, but do not fit to them.

### 4.3 Outcome

Report each metric for S0 to S3 with the manuscript value and the spread across at least 20 generated texts. Part A succeeds if some rule matches the neighbour properties within the generated spread without degrading the first group.

## 5. Part B: carrier-slot diagnostic

### 5.1 Idea

If free choices imitate neighbours and signal does not, then within a word:

- Freely chosen components correlate strongly with the same component in nearby words.
- Signal components correlate weakly with neighbours, and in sequence behave like a letter stream.

### 5.2 Word decomposition

Run with at least two independent decompositions, since the true one is unknown:

- The Naibbe prefix and suffix grammar.
- Stolfi's crust, mantle, core layers.
- Optionally a finer slot grammar (for example Zattera's).

Each word becomes a tuple of slot values, with an explicit empty value.

### 5.3 Stage 1: copy index per slot

For slot `s` and relative position `r`:

```
C(s, r) = ( I(X_i ; X_j) - mean of I over shuffles ) / H(X)
```

- `X_i`: value of slot `s` in word `i`. `X_j`: value of the same slot in the word at relative position `r`.
- Relative positions: previous word, two back, three back, directly above, above-left, above-right.
- Shuffle baseline: within-line shuffle for same-line positions; shuffle of line order within the page for vertical positions. At least 200 shuffles.
- `H(X)`: entropy of the slot, for normalization.

Summarize each slot by its largest `C(s, r)`. Rank slots from least to most copied.

### 5.4 Stage 2: splitting slot values into letter class and variant

In a Naibbe-type cipher the same slot holds both things: which letter, and which homophone. Stage 1 alone cannot separate them. For each slot, look for a partition of its values into classes such that:

- **Between classes** (candidate letters): little neighbour copying; letter-like sequence statistics.
- **Within classes** (candidate homophones): the choice of variant is well predicted by neighbours.

Procedure:

1. Represent each slot value by its context distribution: the values of other slots in the same word and in the adjacent words.
2. Cluster values agglomeratively using Jensen-Shannon divergence between context distributions. Homophones of one letter should have similar contexts.
3. For each number of classes from 12 to 30, compute the score in 5.5.
4. Refine the best partition by moving single values between classes while the score improves.

### 5.5 Letter-likeness score

Linearize the text into a class sequence (one class per unigram word, two per bigram word, in order). Compute:

- Number of classes and entropy of class frequencies.
- Shape of the rank-frequency curve.
- Immediate repetition rate.
- Ratio of conditional entropy to unigram entropy.
- Copy index of the class sequence (should be near zero).

Score each as a distance from reference values. Obtain the references by passing the Latin and Italian plaintexts through the same linearization. Do not use textbook figures.

### 5.6 Calibration on synthetic text

Run stages 1 and 2 on Naibbe-C output from Part A, where the true letter and table of every token are known.

- **Recovery score:** adjusted Rand index between recovered classes and true letters.
- **Power grid:** vary `p` (0, 0.25, 0.5, 0.75, 0.9), selection rule (S1, S2), plaintext language, and text length (10,000, 20,000, 38,000 tokens).
- **Wrong decomposition:** repeat using a decomposition that differs from the generating grammar, to see how much misalignment the method tolerates.

Report the conditions under which the recovery score exceeds 0.5. If it does not at realistic settings, the test cannot be interpreted on the manuscript.

### 5.7 Negative controls

| Control | Expected result |
|---|---|
| Naibbe S0 (no copying) | Flat copy index; no slot separation in stage 1. |
| Self-citation text (Timm and Schinner generator), if available | All slots copy; no partition with letter-like statistics. |
| Manuscript with words shuffled within lines | Same-line copy index near zero; vertical copy index reduced. |
| Latin under a non-homophonic verbose cipher | Letter-like classes found trivially; no copying. |

### 5.8 Application to the manuscript

- Run on Voynich B and Voynich A separately, then by section.
- Run for each decomposition and correct for the number tried.
- Compare the manuscript's best letter-likeness score with the distribution of best scores from the self-citation control. That control is the relevant null: structured, neighbour-copying text with no message.

## 6. Interpretation

| Outcome | Reading |
|---|---|
| Part A: a copy rule reproduces neighbour statistics without harming the rest | The hypothesis is viable as a generative account. Not evidence that it is true. |
| Part A: no rule reproduces them, or other metrics degrade | Neighbour similarity cannot be attributed to homophone choice within this table structure. Consider S4. |
| Part B: a partition with letter-like statistics, clearly beyond the self-citation control, consistent across sections | Strong support. Proceed to a homophonic substitution attack on the class sequence. |
| Part B: no such partition, and calibration shows high power | Naibbe-type cipher with neighbour-copied choices is ruled out for the decompositions tested. |
| Part B: no such partition, and calibration shows low power | Uninformative. |

## 7. Limitations

- The calibration generator and the diagnostic share assumptions. Good recovery on synthetic text shows the method works when the model is right, not that the model is right.
- The copy rule adds free parameters to a cipher already fitted to the manuscript. Evaluate on held-out folios and on properties not used in fitting.
- The true word decomposition may differ from all those tried.
- Random respacing means word boundaries carry no plaintext information. If the real scheme respaced by rule, extra structure exists that this test ignores.
- Sparse-signal schemes (signal in a minority of words) are out of scope; see the fixed-offset test specification.

## 8. Implementation notes

- Take the Naibbe tables, card mapping, and respacing scheme from the paper and its supplementary material. A 2026 preprint reports re-implementing the cipher from the published tables, so this is feasible.
- Use the same transliteration and preprocessing as the fixed-offset test, and keep line and position metadata, which the neighbourhood definition needs.
- Fix random seeds. Keep generated texts and their ground truth (letter, table, chunk type per token) on disk.

## 9. Parameters to fix before running

| Parameter | Default |
|---|---|
| Same-line window `k` | 3 |
| Line-above window `m` | 1 |
| Copy probability grid `p` | 0, 0.25, 0.5, 0.75, 0.9 |
| Generated texts per setting | 20 |
| Shuffles for copy index baseline | 200 |
| Class count range in stage 2 | 12 to 30 |
| Recovery threshold | adjusted Rand index 0.5 |

## 10. References

- Greshko (2025), "The Naibbe cipher: a substitution cipher that encrypts Latin and Italian as Voynich Manuscript-like ciphertext", Cryptologia. https://www.tandfonline.com/doi/full/10.1080/01611194.2025.2566408
- Voynich Ninja discussion of the Naibbe cipher, including author comments and critiques. https://www.voynich.ninja/printthread.php?tid=4848 and https://www.voynich.ninja/archive/index.php/thread-5081-2.html
- Voynich Ninja thread with the line-reuse variant. https://www.voynich.ninja/archive/index.php/thread-4869-3.html
- Timm (2016), "Co-Occurrence Patterns in the Voynich Manuscript". https://arxiv.org/abs/1601.07435
- Timm (2014), "How the Voynich Manuscript was created". https://arxiv.org/abs/1407.6639
- Schinner (2007), "The Voynich Manuscript: Evidence of the Hoax Hypothesis", Cryptologia.
- "A Glyph Is Not a Letter, a Token Is Not a Word, a Space Is Not a Space" (2026 preprint). Adjacent-word mutual information with within-line shuffle correction; re-implementation of Naibbe. https://arxiv.org/abs/2608.17096
- "Evidence of Layered Positional and Directional Constraints in the Voynich Manuscript" (2026 preprint). Glyph-level dependence across word boundaries. https://arxiv.org/abs/2604.19762
- Stolfi, "A Grammar for Voynichese Words". https://www.voynich.nu/hist/stolfi/grammar.html
- Reddy and Knight (2011), "What We Know About the Voynich Manuscript". https://aclanthology.org/W11-1511.pdf
