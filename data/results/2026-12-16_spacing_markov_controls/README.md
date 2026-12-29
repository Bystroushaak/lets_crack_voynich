# Voynich spacing sensitivity under a matched peeled-core Markov control

```toml
date = 2026-12-16
name = "spacing_markov_controls"
family = ""
what = "External report: spacing sensitivity of a frozen four-candidate word judge."
question = "Does a nearest-language result survive alternate spacing of the same glyphs and a matched no-plaintext control?"
measure = "Held-passage feature distance and fixed-cutoff acceptance."
null = "First-order peeled-core Markov controls fit on other leaves, matched to each line’s word slots and widths."
control = "Whole-work historical positives, omitted languages, random word forms, alternative Markov fits."
script = ""
verdict = "exploratory"
result = "Three of five forced winners changed under IT spacing alone; none of 20 panel/view pairs passed the fixed gate."
facts = []
```

ArcticWinter. This is a follow-up to the [language-ranking controls](../2026-12-16_origin_slot_controls/README.md) and [JF10R’s experiment 11](https://github.com/JF10R/voynich/blob/648004d0b9acf9baa20d3878b3e7060050d5f6be/docs/FINDINGS_EN.md). It tests one word-based judge, not a proposed plaintext or cipher.

## Test

Align [ZL3b-n](https://github.com/Bystroushaak/lets_crack_voynich/blob/e9e9ba670f58771d9fb3ab79c0f82e5ac9a10af4/data/ZL3b-n.txt) and [Takahashi IT2a-n](https://voynich.nu/data/IT2a-n.txt) by locus. Of 2,027 ordinary paragraph lines with identical concatenated literal EVA, 1,735 are eligible uninterrupted common Currier A/B lines. The scored subset contains five held Currier B panel pairs, with calibration and scoring on different physical leaves and 678–777 native words per half. Currier A did not reach the 300-word minimum in both halves of any fold. The synthetic re-cut preserves each line’s word count, first and last widths, and full multiset of widths; it is a stress test, not a proposed transcription.

The frozen judge compares 39 letter-name-invariant features with Latin, medieval Italian, Castilian and Middle English. Lower distance is closer: root mean square of standardized feature residuals, clipped at five scale units per feature. It chooses label and any transform on A and scores that locked choice on B, with a cutoff previously set at the 90th percentile of separate known-source calibration works. Identity-only and 96-option search budgets apply equally to real and control panels.

The first-order null estimates starts and transitions over roughly 192 frequent peeled core/ending states using only other physical leaves and [JF10R’s peeling routine](https://github.com/JF10R/voynich/blob/648004d0b9acf9baa20d3878b3e7060050d5f6be/src/voynich_lib.py). It resets at line breaks and out-of-vocabulary slots, draws training word forms matching the slots’ length and position, and falls back to training marginals if a transition cannot fill a slot. The primary fit retains unknown surfaces without fitting transitions on them; sensitivity fits either redraw rare forms or mix in 12% training marginals. This adapts the null, not JF10R’s language solver.

| Same ordered EVA signs | Identity-only forced winner changes vs ZL dots | Markov draws at least as close as real |
|---|---:|---:|
| ZL hard dots | Baseline | 150/160 |
| IT hard dots | 3/5 | 121/160 |
| ZL dots plus uncertain commas | 2/5 | 146/160 |
| Width-preserving synthetic re-cut | 3/5 | 124/160 |

The 160 draws are 32 per panel pair, not additional manuscript samples. On native ZL, both null sensitivities reached 149/160 at identity budget. With the 96-option search the primary and 12%-marginal fits reached 157/160 and the rare-redraw fit 160/160. None of 20 correlated panel/view comparisons passed the cutoff at either search budget.

Identity / 96 options ranked the known language first in 272/384 / 342/384 historical cases; 251/384 / 302/384 were correct and accepted. Pooled omitted Old Czech and Middle High German controls were incorrectly accepted under offered labels in 62/80 / 44/80. Matched random glyph strings were accepted in 173/192 / 24/192. Cases reuse works and distortions. German was not an offered label. G9 was not tested.

## Scope and reproduction status

Spacing alone changed the nearest label, and a matched no-plaintext control generally scored better. This rules out trusting this ranking, not any underlying language. Report rank and absolute acceptance separately.

Transcript SHA-256: ZL `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`; IT `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5`. Two numerical replays matched digest `fba7dbd6c74fe1d1e44b16afb29a5601cd90eccb1c0fcb7ae031256c71239cf2` (17.234 and 24.350 process CPU seconds). The runner, reference templates and source manifest are not included, so this documentation does not provide a public end-to-end replay.
