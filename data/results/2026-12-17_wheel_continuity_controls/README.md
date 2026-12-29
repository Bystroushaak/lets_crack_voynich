# Controls for overlap, repetition distance, and bench resets

```toml
date = 2026-12-17
name = "wheel_continuity_controls"
family = ""
what = "External follow-up on what three continuity tests can distinguish."
question = "Are overlap coverage, along-line repetition, and bench continuity loss specific to a wheel mechanism?"
measure = "Single-path coverage, excess feature agreement by distance, and reset-gate false positives."
null = "G9, word Markov, paragraph-position permutations, and fixed-substitution spelling controls."
control = "Reproduce the archive and retain physical loci and admissible inputs."
script = "data/results/2026-12-17_wheel_continuity_controls/overlap.py"
verdict = "exploratory"
result = "Coverage also favors 1243 on G9; paragraph and position absorb most longer-distance agreement; stable substitution can satisfy the bench gate."
facts = []
```

ArcticWinter. These tests explain which alternatives survive the measurements. They reuse the manuscript observations and do not identify an encoding or a language.

## I530: one path through an overlap

I530 gives each seven-sign window a new start. Within each line segment, group overlapping windows by transitive overlap, count each group once, and require a single path for the union. Keep the same first landing freedom and final clipping. The reconstruction reproduces the archived decisions for all 977 distinct manuscript windows. A forward reader and a backward reader agree on every manuscript overlap tested.

| Panel | Groups whose windows fit both orders separately | One path, unrestricted | One path, 1234 | One path, 1243 |
|---|---:|---:|---:|---:|
| I529 G9 holdout faces, manuscript | 121 | 121 | 34 | 68 |
| Other B faces, manuscript | 123 | 123 | 27 | 72 |

On the 16 G9 draws, 1243 also always leads 1234 on the matched groups. The difference is 22.5–42.4 percentage points versus 28.1 on the manuscript holdout. These are model-fit comparisons, not a significance test: the G9 data share a fitted generator and the page panels are reused. The extra condition exposes conflicts between individually valid windows, but higher coverage is not specific to the written order of a historical wheel.

Replay from the repo root, using the unmodified [I529 input](https://github.com/Bystroushaak/lets_crack_voynich/blob/e9e9ba670f58771d9fb3ab79c0f82e5ac9a10af4/data/results/2026-12-15_g9control/eva.tsv) and [I530 decisions](https://github.com/Bystroushaak/lets_crack_voynich/blob/e9e9ba670f58771d9fb3ab79c0f82e5ac9a10af4/data/results/2026-12-15_sixorders/manuscript.tsv):

```sh
python3 data/results/2026-12-17_wheel_continuity_controls/overlap.py \
  data/results/2026-12-15_g9control/eva.tsv \
  data/results/2026-12-15_sixorders/manuscript.tsv
```

## I537: repetition at different distances

The [I537 archive](https://github.com/Bystroushaak/lets_crack_voynich/blob/b0c400f85d60f945ccb71a2ba5439a18acf0af2f/data/results/2026-12-16_transcription_check/README.md) uses a word Markov chain trained on the manuscript. Here “excess” is agreement beyond a shuffle, not out-of-sample performance. Retain the early-gallows-eligible slots and shuffle gallows and e-run jointly within face, paragraph-first-line flag, and first-word flag. Compute the I394 agreement separately for pairs one or two word slots apart and pairs at least three apart. All 32 chain draws exceed the manuscript on both scores at one or two slots; none matches it at three or more. Restricting each comparison to the same eligible word slots on both real and generated lines, the chain still leads on both scores in 28/32 near comparisons, and the manuscript leads in 28/32 farther comparisons.

That mismatch does not by itself imply a line state. On 3,840 long-distance word pairs from 49 odd-numbered leaves where the original written signs and segmentation agree across both transcriptions, the following are **raw percentage-point** excesses over shuffles (not the normalized scores above):

| Shuffle preserves | Gallows | e-run |
|---|---:|---:|
| Face | +2.76 | +3.84 |
| Face and normalized line position | +2.08 | +1.99 |
| Face, paragraph and normalized line position | +0.72 | +0.69 |
| Same as previous row, excluding identical word pairs | +0.29 | +0.24 |

In the last two comparisons, also retain first vs interior line and line-edge status. For the primary paragraph-and-position null, about half of slots can still exchange across lines. Strong same-margin line-state controls pass in 24/32 and 27/32 draws for these two features; weak controls are less reliably detected. Neither observed feature meets the joint gate. The even-numbered leaves likewise give −0.08/+0.01 points under the paragraph-and-position null. Conditioning on a short paragraph can retain some real line dependence; this argues against requiring a line state to explain most of the excess, not against every possible weaker state.

## I541: loss of continuity without a change in substitution

I541's [archived comparison](https://github.com/Bystroushaak/lets_crack_voynich/blob/a16df539b71511fa68ab148bba72e210887dc1ea/data/results/2026-12-16_benchreset/README.md) reproduces: 202 sites on 45 faces, bare/marked accuracy 66.34%/48.52%, and an agreement-margin loss of 0.645. The letter e contributes 0.278 (43%); o and l together contribute less than 1%. Removing the first scored sign to the right still leaves 77% of the loss. This is a measure of agreement across flanks, not a measure of return to one or two signs.

For a specificity control, use the same 202 sites, focal word lengths, and face-by-gallows cells. Draw folded six-letter flanks independently from the repo's Bacon Latin, using one fixed substitution. Use two spelling strata with zero or one occurrence of the most frequent corpus letter. Compare 64 panels with the stratum aligned across both kinds of site against paired panels permuting only the marked right flanks within each cell. This retains the exact marked right-window multiset and the bare effect. The published joint gate passes **4/64** with both strata aligned and **36/64** when the marked flanks lose the stratum link. A stronger imposed zero-vs-at-least-two contrast gives **6/64** vs **64/64**.

These are deliberately constructed spelling controls, not natural-corpus rates or evidence that they explain the manuscript. Unmodified contiguous Latin rarely had the required bare continuity (4/64 in the comparable arm). The result is narrower: a fixed substitution with an imposed change in local spelling context can satisfy this gate even though the substitution never changes.

The distance and spelling-control summaries give the conditioning and counts needed to assess the claims. Only the I530 overlap replay is shipped here; the two additional audit runners are not part of this change. All source transcriptions, corpus data and wheel archives remain in their original locations.
