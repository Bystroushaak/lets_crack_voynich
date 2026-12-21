# Fixed-Width Bit-Packing (4/5-Bit Baconian) and Ring-2 Periodicity in Binary Modification Streams (I616)

```toml
datum = "2026-12-21"
jmeno = "mod_bitstream_bacon_period"
rodina = "neon"
co = "Text-level analysis of the five binary word-modification streams (sh/ch, ee/e, ii/i, qo/non-qo, and reading-order interleaved), counted in active bits of each axis, across ZL_B, IT_B, ZLandIT_B, ZL_A, and IT_A (does not call box.wheel): test (1) static fixed-width 4-bit and 5-bit Baconian/codeword bit-packing via non-overlapping block entropy minH and phase spread maxH-minH, and (2) within-page mean-centered lag autocorrelation r(1..34) focusing on lags 17 and 34 in active bits, against 100x within-page 1-step Markov surrogates and six positive planted controls."
otazka = "Do the largely unpredicted ~1-bit modification streams (sh/ch, ee/e, ii/i, qo/non-qo, or their reading-order interleaved stream), counted in active bits of each axis, carry static fixed-width 4/5-bit Baconian natural-language packing or a period-17/34 cycle?"
mira = "Part 1: non-overlapping k-bit (k=4, 5) block entropy minH across all k phases, delta_minH = M1_mean(minH) - obs(minH), and phase_spread = maxH - minH vs 100x within-page 1-step Markov surrogates. Part 2: within-page mean-centered autocorrelation r(1..34) in active bits of each axis, specifically r(4), r(17), r(34), and max_{L in 2..34} |r(L)| vs 100x within-page 1-step Markov surrogates."
nula = "100x within-page 1-step Markov binary surrogates (preserving folio length, folio bit rate, and folio lag-1 transitions), calibrated against four Baconian controls (5-bit Caesar Latin, 5-bit Boccaccio Italian, 5-bit Latin with 15% bit flips, 4-bit 16-letter folded Latin) and two period-17 controls (25% and 35% bit flips)."
kontrola = "Pre-registered plan.md committed before code (6631f027); executed with zero parameter deviations (seed 20261221, 100x within-page 1-step Markov surrogates, k=4,5, lags 1..34); wording refined on review. Text-level analysis only; does not call box.wheel. ZL and IT are two transcriptions of the same sites (transcription independence, not independent replication). Positive-control gate outcome: 5/6 controls pass every pre-registered threshold at 100/100 (all three 5-bit Baconian controls with delta_minH=+0.098..+0.677 b and both period-17 controls at 25% and 35% noise with r17=+0.074..+0.230, r34=+0.101..+0.244); the sixth control (4-bit dense 16-letter Latin) passes rank (100/100 minH, 97/100 spread) but falls below the 0.05 b gate (delta_minH=+0.0113 b) because 16-letter Latin fills all 16 four-bit symbols near-uniformly (3.967 b). Limits: (1) both k-bit block width and lags 1..34 are counted in active bits of each axis (missing words are skipped), so periodicity in word steps (with missing bits as gaps) is not tested; (2) strict 0.05 b refutation covers static fixed-width 5-bit Baconian packing (to 15% noise) and active-bit period-17/34 cycling (to 35% noise), not dense 4-bit coding (though real k=4 stays <=82/100 rank); (3) does not test stateful/changing-state ciphers, variable-length Huffman/prefix codes, or non-periodic autokey streams."
skript = "data/results/2026-12-21_mod_bitstream_bacon_period/mod_bitstream_bacon_period.py"
verdikt = "partial"
vysledek = "Static fixed-width 5-bit Baconian packing (up to 15% bit noise) and period-17/34 cycling (up to 35% bit noise), counted in active bits of each axis (sh/ch, ee/e, ii/i, qo/non-qo, and interleaved), are refuted (5/5 calibrated planted controls pass 100/100 on all pre-registered thresholds; 0/5 real streams pass in any corpus), while the dense 4-bit 16-letter Latin control misses the 0.05 b calibration gate (+0.0113 b, passing 100/100 rank and 97/100 spread; real streams reach at most 82/100 rank at k=4). At k=5, all real streams stay within -0.068..+0.025 b of 1-step Markov (rank 4-90/100 vs planted +0.098..+0.677 b, 100/100); at active-bit lags 17 and 34, real within-page centered r stays at -0.063..+0.007 (r17) and -0.130..+0.035 (r34) across all corpora (vs planted +0.074..+0.244, 100/100). Unexplained secondary observation: Currier B ee_e (r4=+0.042/+0.044) and qo_nonqo (r4=+0.039/+0.038) exceed 100/100 1-step Markov surrogates at active-bit lag 4 (absent in ZLandIT_B and Currier A)."
fakta = ["I616"]
skripty = ["data/results/2026-12-21_mod_bitstream_bacon_period/mod_bitstream_bacon_period.py"]
soubory = ["plan.md", "baconian_block_entropy.tsv", "stream_periodicity.tsv"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

Pre-registered in [plan.md](plan.md) (`6631f027`) before writing [mod_bitstream_bacon_period.py](mod_bitstream_bacon_period.py) and executed with zero parameter deviations; wording refined on review. **Text-level analysis only; does not call `box.wheel`.** Both block width `k` and lags `1..34` are **counted in active bits of each axis** (words lacking the axis are skipped, so word-step periodicity with missing bits as gaps is not tested here). Follows directly from [I611](../2026-12-21_mod_capacity_and_wheel_clustering/README.md) (`bench 0.89 b`, `pref 1.19 b`, `i_cls 0.75 b`, `e_cls 0.70 b`) and [I615](../2026-12-21_sh_hook_direction/README.md) (`95.9–98.5%` of `sh/ch` entropy unpredicted by one-step neighbors and word body).

**Pre-registration outcome:** **Static fixed-width `5`-bit Baconian packing (up to `15%` bit noise) and active-bit period-`17`/`34` cycling (up to `35%` bit noise) are refuted (`5/5` calibrated planted controls pass `100/100`; `0/5` real streams pass in any corpus); changing-state ciphers are not tested here.** The sixth planted control (`4`-bit dense 16-letter folded Latin) falls below the pre-registered `0.05 b` calibration gate (`delta_minH = +0.0113 b`, while passing `100/100` rank and `97/100` spread), so verdict is recorded as `partial` (`⚠`) with exact scope stated.

## 1. Part 1 — Fixed-Width `4/5`-Bit Baconian Packing (`baconian_block_entropy.tsv`)

Non-overlapping `k`-bit block entropy `minH` and phase spread `maxH - minH` compared against `100×` within-page 1-step Markov surrogates (preserving folio lengths, folio bit rates, and folio lag-1 transitions). Shown for the six planted controls and Currier B (`ZL_B`, `IT_B`; `ZL∩IT_B`, `ZL_A`, `IT_A` show the same absence of `minH` drop in `baconian_block_entropy.tsv`):

| Corpus | Stream | `k` | `n_bits` | `obs_minH` | `M1_minH` | `delta_minH` (`obs < M1`) | `obs_spread` vs `M1` (`obs > M1`) |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `PLANTED` | `PLANT_bacon5_latin` | `5` | `10,000` | `3.9865` | `4.6073` | **`+0.6208 b`** (**`100/100`**) | `0.4263` vs `0.0112` (**`100/100`**) |
| `PLANTED` | `PLANT_bacon5_italian` | `5` | `10,000` | `4.0267` | `4.7042` | **`+0.6775 b`** (**`100/100`**) | `0.3561` vs `0.0091` (**`100/100`**) |
| `PLANTED` | `PLANT_bacon5_noisy15` | `5` | `10,000` | `4.7158` | `4.8139` | **`+0.0981 b`** (**`100/100`**) | `0.0599` vs `0.0079` (**`100/100`**) |
| `PLANTED` | `PLANT_bacon4_latin16` | `4` | `10,000` | `3.9673` | `3.9786` | `+0.0113 b` (`100/100`) | `0.0090` vs `0.0045` (`97/100`) |
| `ZL_B` | `sh_ch` | `5` | `5,377` | `4.6543` | `4.6459` | `-0.0084 b` (`38/100`) | `0.0291` vs `0.0230` (`75/100`) |
| `IT_B` | `sh_ch` | `5` | `5,326` | `4.6796` | `4.6676` | `-0.0121 b` (`29/100`) | `0.0220` vs `0.0236` (`44/100`) |
| `ZL_B` / `IT_B` | `ee_e` | `5` | `10,215` | `4.5594 / 4.5510` | `4.5671 / 4.5596` | `+0.0077 / +0.0085 b` (`65 / 64`) | `0.0136 / 0.0199` (`48 / 78`) |
| `ZL_B` / `IT_B` | `ii_i` | `5` | `4,551` | `4.8268 / 4.8422` | `4.8402 / 4.8410` | `+0.0135 / -0.0011 b` (`77 / 51`) | `0.0289 / 0.0138` (`69 / 17`) |
| `ZL_B` / `IT_B` | `qo_nonqo` | `5` | `8,434` | `4.7925 / 4.7876` | `4.8126 / 4.8122` | `+0.0201 / +0.0246 b` (`85 / 90`) | `0.0258 / 0.0414` (`92 / 100`) |
| `ZL_B` / `IT_B` | `interleaved` | `5` | `28,640` | `4.8496 / 4.8504` | `4.8503 / 4.8490` | `+0.0007 / -0.0014 b` (`55 / 47`) | `0.0061 / 0.0056` (`100 / 98`) |

- **Zero `5`-bit Baconian signal:** Every real stream across `ZL_B`, `IT_B`, `ZL∩IT_B`, `ZL_A`, and `IT_A` sits within `-0.068..+0.025 b` of its within-page 1-step Markov null (`obs < M1`: `4–90/100`), far below even `15%`-corrupted Baconian Latin (`+0.0981 b`, `100/100`). Note that `interleaved` (and Currier A `sh_ch` / `qo_nonqo`) can show elevated `phase_spread` (`96–100/100`) **without** any `minH` drop (`delta_minH = -0.018..+0.006 b`, `34–59/100`), reflecting uneven bit emission rather than low-entropy codewords.
- **`4`-bit calibration note:** `PLANT_bacon4_latin16` passes rank (`100/100` `minH`, `97/100` `spread`) but achieves only `delta_minH = +0.0113 b` (`< 0.05 b`) because 16-letter folded Latin already fills all 16 four-bit symbols near-uniformly (`3.967 b`). Real streams at `k = 4` likewise fail even the `95/100` rank gate (`obs < M1`: `14–82/100`, `delta_minH = -0.033..+0.013 b`).

## 2. Part 2 — Within-Page Mean-Centered Periodicity (`stream_periodicity.tsv`)

Within-page mean-centered autocorrelation `r(L)` across `lags 1..34` against `100×` within-page 1-step Markov surrogates:

| Corpus | Stream | `r(1)` | `r(4)` (`> M1`) | `r(17)` (`> M1`) | `r(34)` (`> M1`) | `max \|r(L>=2)\|` (`> M1`) |
| --- | --- | ---: | --- | --- | --- | --- |
| `PLANTED` | `PLANT_per17_noise25` | `-0.096` | `+0.046` (`100`) | **`+0.230`** (**`100`**) | **`+0.244`** (**`100`**) | `L34: +0.244` (`100`) |
| `PLANTED` | `PLANT_per17_noise35` | `-0.030` | `+0.008` (`86`) | **`+0.074`** (**`100`**) | **`+0.101`** (**`100`**) | `L34: +0.101` (`100`) |
| `ZL_B` / `IT_B` | `sh_ch` | `+0.068 / +0.059` | `+0.004 / +0.006` (`90/93`) | `-0.023 / -0.023` (`21/28`) | `-0.023 / -0.004` (`33/59`) | `L22:-0.029` / `L9:-0.042` (`0/29`) |
| `ZL_B` / `IT_B` | `ee_e` | `+0.051 / +0.052` | `+0.042 / +0.044` (`100/100`) | `-0.007 / -0.003` (`45/63`) | `-0.010 / -0.007` (`34/41`) | `L4:+0.042/+0.044` (`97/100`) |
| `ZL_B` / `IT_B` | `ii_i` | `+0.003 / +0.017` | `+0.024 / +0.031` (`98/100`) | `-0.003 / -0.011` (`63/51`) | `-0.050 / -0.021` (`4/31`) | `L21:-0.053` / `L27:-0.042` (`63/17`) |
| `ZL_B` / `IT_B` | `qo_nonqo` | `+0.041 / +0.046` | `+0.039 / +0.038` (`100/100`) | `-0.005 / -0.002` (`67/68`) | `+0.004 / -0.014` (`75/31`) | `L4:+0.039` / `L12:+0.039` (`72/70`) |
| `ZL_B` / `IT_B` | `interleaved` | `+0.013 / +0.014` | `+0.006 / +0.001` (`94/75`) | `+0.006 / +0.004` (`92/84`) | `+0.010 / +0.006` (`98/92`) | `L9:+0.017` / `L3:+0.014` (`73/31`) |

- **Zero active-bit period-`17`/`34` cycle:** While even `35%`-corrupted period-17 waves pass `100/100` (`r17 = +0.074`, `r34 = +0.101`), none of the five real binary streams shows positive active-bit period-17 or period-34 correlation (`r17 = -0.063..+0.007`, `r34 = -0.130..+0.035` across all five corpora; `ZL_B` `interleaved` `r34 = +0.010` sits at `98/100` rank only with tiny magnitude `< 0.03` and `92/100` in `IT_B`). Periodicity in word steps (with missing bits treated as gaps) is not tested here.
- **Unexplained secondary observation at active-bit lag 4 in Currier B:** `ee_e` (`r4 = +0.042/+0.044`, `100/100`), `qo_nonqo` (`r4 = +0.039/+0.038`, `100/100`), and `ii_i` (`r4 = +0.024/+0.031`, `98–100/100`) show positive correlation at active-bit lag 4 in `ZL_B` and `IT_B` (disappearing in `ZL∩IT_B` and Currier A). Cause is not tested here (distinguishing vertical line-to-line alignment from within-line or paragraph-level correlation requires indexing by line and column position).
