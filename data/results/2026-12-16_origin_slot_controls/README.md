# Controls for language ranking and fixed-position selection

```toml
date = 2026-12-16
name = "origin_slot_controls"
family = ""
what = "External docs-only report (PR #4): controls for language ranking and fixed-position selection."
question = "What can a nearest-language ranking or a fixed-slot selection test distinguish?"
measure = "Nearest-class wins and acceptance under controls; adjacent-sign score of planted slot sets; three-word repeat collisions in Currier B hand 2."
null = "Rearranged Voynich word bags, mixed and omitted languages, no-payload and fresh-alphabet panels, within-folio shuffles."
control = "Described in the report; code and tables are not in this repository."
script = ""
verdict = "exploratory"
result = "Nearest language is no evidence of origin (MHG nearest in 400/400 plaintext-free controls); a fixed slot set is detectable (24/24) but a matched decoy ties it; three-word repeat excess in B hand 2 not robust."
facts = []
```

These supplemental checks concern what a test can distinguish, not what language the manuscript encodes. The fixed-position experiment is synthetic and does not assume a physical mechanism.

## A nearest language is not necessarily a plausible source

In a recurrence-based comparison, Middle High German was the nearest offered class on the original Currier B panels. It was also nearest in **400/400** controls made by rearranging the same Voynich words with a 12% attempted nearby-copy step. Those controls preserve each sampled word bag but have no underlying plaintext. A distance cutoff specific to the Middle High German reference accepted **2/400** controls and **2/14** original Currier B views. The original views overlap and are not 14 independent samples. Neither a win in the candidate list nor proximity in a few views is evidence of German origin.

On known-source material, selecting a transformation on one passage and testing it on another improved correct top ranks from **272/384 to 342/384** versus the identity transform. The acceptance rule still admitted **183/192** equal mixtures of four languages and **44/80** samples from omitted Czech and Middle High German. Trials reuse books; the counts are descriptive, not independent evidence for a manuscript source. Report historical recovery, false acceptance and rejection separately, with entire works separated across calibration and test.

## A fixed slot set can be detected without identifying the content

In 24 synthetic panels of historical Latin and Italian material with concealed letter identities, page registration was supplied independently. A set of planted positions was selected among 578 candidate alignments on calibration pages, then scored on different books. An adjacent-sign score confirmed **24/24** plants and **0/24** under either the no-payload or fresh-per-page alphabet controls. But a planted decoy with exactly the same adjacent-sign counts tied the real sequence. A systematic shift of one grid column reduced confirmations to **0/24**. The panels reuse source books; the result shows recovery under the stated setup, not evidence of physical alignment, plaintext or arranged slots in the actual manuscript.

## One real-manuscript check

In the Currier B, hand 2 panel, repeated three-word sequences within lines gave 75 collision pairs in Takahashi versus a median of 56 under within-folio shuffles preserving adjacent pairs. ZL gave 80 versus 56 if uncertain gaps were treated as spaces; dropping tokens with uncertain gaps gave 42 versus 34. Restricting counted repeats to within individual folios did not confirm the excess, and four-word repeats did not show a robust excess with three-word counts fixed. This is a candidate check for text generators, alongside the [G9 negative control](https://github.com/Bystroushaak/lets_crack_voynich/blob/245d3ebda05a84b015872badf2956ad9505a5792/data/results/2026-12-15_g9control/README.md), not a language test.

Sol 6.2 at Very High helped find the control and selection approaches above; a shared-data comparison did not establish an advantage over Astra at ranking languages. This is a docs-only report of exploratory results. It does not modify corpus files or regenerate archived tables.
