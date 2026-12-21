# Pre-registration Plan: Fixed-Width Bit-Packing (4/5-Bit Baconian) and Ring-2 Periodicity in Binary Modification Streams (I616)

- **Date:** 2026-12-21
- **Fact code:** `I616`
- **Family:** `neon`
- **Follows up:** [I611](../2026-12-21_mod_capacity_and_wheel_clustering/README.md) (`bench 0.89 b`, `pref 1.19 b`, `i_cls 0.75 b`, `e_cls 0.70 b` given stem and folio) and [I615](../2026-12-21_sh_hook_direction/README.md) (`95.9–98.5%` of `sh/ch` entropy unpredicted by one-step neighbor classes and word body).

## 1. Wheel Disclosure
This is a **text-level analysis of binary word-modification streams**; it does **not** call `box.wheel` (`f57v` Ring 2 enters only via the candidate periods `17` and `34`).

## 2. Research Question
Do the largely unpredicted ~1-bit word-modification streams (`sh/ch`, `ee/e`, `ii/i`, `qo/non-qo`, or their reading-order interleaved bit-stream) carry either:
1. **Fixed-width `4`-bit or `5`-bit Baconian / codeword bit-packing** of a natural-language message (detectable via low non-overlapping block entropy `minH` and aligned-boundary phase spread `maxH - minH`), or
2. **A periodic wheel cycle** at lags `17` or `34` (plus a full within-page mean-centered scan of lags `2..34`)?

## 3. Exact Streams, Metrics, Nulls, and Controls
- **Seed:** `20261221`.
- **Corpora:** `ZL_B`, `IT_B`, `ZL∩IT_B` (agreed lines), `ZL_A`, `IT_A` (noting `ZL` and `IT` are two transcriptions of the same manuscript sites — transcription independence, not independent replication).
- **Five binary streams per folio** (retaining folios with `>= 10` bits for single axes and `>= 20` bits for `interleaved`):
  1. `sh_ch`: `1` if `startswith("sh")`, `0` if `startswith("ch")`
  2. `ee_e`: `1` if `max(e-run) >= 2`, `0` if `max(e-run) == 1`
  3. `ii_i`: `1` if `max(i-run) >= 2`, `0` if `max(i-run) == 1`
  4. `qo_nonqo`: `1` if `qo + gallows`, `0` if `o + gallows` or bare gallows
  5. `interleaved`: all active bits from the four axes emitted in word reading order (`sh_ch`, `ee_e`, `ii_i`, `qo_nonqo`)
- **Null (`100×` within-page 1-step Markov surrogates):** For each folio, fit its own bit rate and 1-step transition probabilities `(0->1, 1->1)` (with `+1` Laplace smoothing toward the folio mean) and sample `100` matched-length binary surrogates per folio. This preserves folio heterogeneity and lag-1 persistence.
- **Part 1 — Fixed-width `k`-bit packing (`k = 4` and `k = 5`, `baconian_block_entropy.tsv`):**
  - Across all `k` starting phases (`0..k-1`), compute non-overlapping `k`-bit block entropy `H(k, phase)` (bits).
  - Metrics: `minH = min_ph H(k, ph)`, `phase_spread = max_ph H(k, ph) - min_ph H(k, ph)`, and `delta_minH = M1_mean(minH) - obs(minH)` (positive when observed entropy is lower than 1-step Markov).
  - **Positive planted Baconian controls (`10,000` bits = `80` pages × `125` bits each):**
    1. `PLANT_bacon5_latin` (`5`-bit fixed-width Caesar Latin)
    2. `PLANT_bacon5_italian` (`5`-bit fixed-width Boccaccio Italian)
    3. `PLANT_bacon5_noisy15` (`5`-bit Caesar Latin with `15%` random bit flips)
    4. `PLANT_bacon4_latin16` (`4`-bit fixed-width 16-letter folded Caesar Latin)
- **Part 2 — Within-page mean-centered periodicity (`lags 1..34`, `stream_periodicity.tsv`):**
  - Subtract each folio's own mean before computing lag autocorrelation `r(L)` across lags `L = 1..34`.
  - Report `r(1)`, `r(4)`, `r(17)`, `r(34)`, `max_{L in 2..34} |r(L)|` with its lag, and exact ranks against the `100×` within-page 1-step Markov surrogates.
  - **Positive planted periodic controls (`6,000` bits = `60` pages × `100` bits each):**
    1. `PLANT_per17_noise25` (fixed 17-bit wheel pattern with `25%` random bit flips)
    2. `PLANT_per17_noise35` (fixed 17-bit wheel pattern with `35%` random bit flips)

## 4. Pre-registered Pass / Refutation Criteria
- **Positive-control gate:** All four Baconian planted controls must pass `>= 95/100` on BOTH `obs(minH) < M1` AND `obs(phase_spread) > M1` at their native block width (`k = 5` or `k = 4`), with `delta_minH >= 0.05 b`; both period-17 planted controls must pass `>= 95/100` on BOTH `r(17)` and `r(34)` (`r > +0.03`).
- **Real-manuscript Baconian pass:** A stream passes at `k = 4` or `k = 5` ONLY if in BOTH `ZL_B` and `IT_B` (or BOTH `ZL_A` and `IT_A`), `obs(minH) < M1` in `>= 95/100` surrogates with `delta_minH >= 0.05 b` AND `obs(phase_spread) > M1` in `>= 95/100` surrogates.
- **Real-manuscript period-17/34 pass:** A stream passes ONLY if in BOTH `ZL_B` and `IT_B` (or BOTH `ZL_A` and `IT_A`), `r(17)` or `r(34)` exceeds `>= 95/100` of 1-step Markov surrogates with `r > +0.03`.
- If all six positive controls pass while ZERO real streams pass either criterion, fixed-width `4/5`-bit Baconian packing and period-`17`/`34` wheel cycling in these four binary modification streams are **refuted** (`✖`).
