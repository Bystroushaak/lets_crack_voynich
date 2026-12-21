# Multi-Word `sh` Carry-and-Cancel State Trace in Currier B (I612)

```toml
datum = "2026-12-21"
jmeno = "sh_multiword_latch"
rodina = "neon"
co = "Test whether the 1-word forward sh->qo state trace of I605 extends into a multi-word carry-and-cancel state trace in Currier B (double-sh cancellation sh*sh->G, carry across ordinary non-gallows non-bench words sh*X->G, discharge on gallows/ch, 4-word predictions sh*X*sh->G and sh*GAL*sh->G, maximal sh-run lengths k=1..4, qo vs o persistence across X, and backward controls) across ZL, IT, ZL∩IT, odd/even folios, hands, and Currier A, calibrated against a matched 1-step Markov negative control and a planted 1-bit flip-flop positive control. Text-level state trace only; does not call box.wheel."
otazka = "Does the forward sh->qo state trace in Currier B cancel on a second consecutive sh-word and carry across an intervening ordinary word beyond what a 1-step Markov word-transition chain can produce?"
mira = "Stratified Mantel-Haenszel weighted percentage-point difference in P(qo- | next gallows in {k,t,p,f}) with 500x two-sided within-stratum permutation p-values stratified by (page, prev_last, cur_gal), (page, prev_last), and exact second word w1 (excluding w0==w1 and line-initial i=0 triggers), plus predecessor-class {qo,o,BARE} distributions and maximal sh-run lengths k=1..4."
nula = "500x within-stratum permutations, backward gallows-before-(sh*sh / sh*X) controls, Currier A comparison, a 5x empirical 1-step Markov negative control preserving exact 1-step sh->qo (I605) and ending seams (I90/I145) with zero memory beyond 1 word, and a 4x planted 1-bit flip-flop positive control."
kontrola = "Pre-registered plan.md committed before code (8c767251). Checked on ZL, IT, agreed ZL∩IT, odd/even folio halves, individual hands (Hand 2, 3, 5), Currier A, backward controls, 1-step Markov negative control, and planted 1-bit flip-flop positive control. Wheel disclosure: this experiment does not call box.wheel and tests text-level state traces only, not physical f57v geometry or plaintext continuity. Limits: (1) While double-sh cancellation (sh*sh->G) passes cleanly in ZL_B, IT_B, ZL∩IT_B, and both Hand 2 and Hand 3 (and in IT_B odd & even halves), ZL_B even folios alone are weaker (-14.56 pp, p=0.36 vs odd -33.95 pp, p=0.008). (2) Carry across an ordinary word X (sh*X->G) passes (page, X_end) stratification (+18.04 pp p=0.016 ZL, +17.09 pp p=0.012 IT), but falls short of the pre-registered p<=0.01 bar under full (page, X_end, cur_gal) (+13.08 pp p=0.14 ZL, +10.14 pp p=0.29 IT), concentrating in Hand 3 (+32.85 / +25.19 pp, p=0.02-0.03) while vanishing in Hand 2 (-1.93 / -1.96 pp). (3) Four-word sh*X*sh->G (-19 pp raw, MH -13.6/-9.0 pp, p=0.25/0.63) and maximal sh-runs k>=3 (n=6 total: k=3 3/3 ZL & 4/4 IT, k=4 3/3 ZL & 2/2 IT) are too small to establish periodic XOR beyond k=2 (k=4 does not cancel). (4) Real Currier B also shows qo vs o persistence across X (+13.43 pp p=0.040 ZL, +14.32 pp p=0.052 IT) absent from the sh-only flip-flop control (-4.46 pp), showing the underlying state mechanism is not solely an sh toggle."
skript = "data/results/2026-12-21_sh_multiword_latch/sh_multiword_latch.py"
verdikt = "partial"
vysledek = "In Currier B (text-level state trace; does not call box.wheel), a second consecutive sh-word cancels the forward sh->qo excess (I605) back to the ch-baseline: excluding w0==w1, sh*sh->G drops from 62.5-63.0% (nonsh*sh->G; 70.1-72.4% ch*sh->G) to 44.4% ZL_B / 42.9% IT_B / 34.5% ZL∩IT_B (stratified by page, w1_end, cur_gal: -26.34 pp p=0.0040 ZL_B, -27.92 pp p=0.0040 IT_B, -26.45 pp p=0.0319 ZL∩IT_B; holding exact w1 identical: -21.16 pp p=0.020 ZL_B, -23.75 pp p=0.008 IT_B, -42.94 pp p=0.008 ZL∩IT_B), holding in both Hand 2 (-27.7/-30.5 pp) and Hand 3 (-26.6/-24.2 pp). Out of all 10 predecessor classes before sh->G, sh and internal-sh are the two lowest in both ZL_B and IT_B. A matched 1-step Markov negative control reproducing 1-step sh->qo (+16.47 pp) yields ~0 pp on sh*sh->G (+1.20 pp p=0.63; exact w1 +1.31 pp p=0.75), backward controls are null (p=0.83-0.92), Currier A shows no cancellation (+2.04/+9.52 pp, p=1.00), and a planted 1-bit flip-flop reproduces the drop (-23.82 pp p=0.0066). Companion multi-word traces are partial: sh*X->G carries across non-gallows non-bench words under (page, X_end) (+18.04 pp p=0.016 ZL, +17.09 pp p=0.012 IT vs Markov +2.70 pp) while sh*GAL->G and sh*ch->G vanish, but under full (page, X_end, cur_gal) sh*X->G is driven by Hand 3 (+32.9/+25.2 pp) and vanishes in Hand 2 (-1.9 pp); k=3..4 runs (n=6, all qo-) are too small and k=4 does not cancel; qo vs o shows a secondary +13.4/+14.3 pp persistence across X (p=0.040/0.052) wiped by sh."
fakta = ["I612"]
skripty = ["data/results/2026-12-21_sh_multiword_latch/sh_multiword_latch.py"]
soubory = ["plan.md", "latch_core_tests.tsv", "latch_predecessors_and_runs.tsv", "latch_by_hand.tsv", "latch_concrete_examples.tsv"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

Pre-registered in [plan.md](plan.md) (`8c767251`) before writing [sh_multiword_latch.py](sh_multiword_latch.py). Extends [I605](../2026-12-19_sh_forward_qo/README.md) and [I609](../2026-12-20_state_layer_and_decryption/README.md). **Wheel disclosure:** all statistical measurements here are text-level state traces and do **not** call `box.wheel`.

## 1. Core Stratified Results vs. 1-Step Markov & Planted 1-Bit Flip-Flop Controls (`latch_core_tests.tsv`)

All differences are Mantel-Haenszel weighted percentage-point shifts in `P(qo- | next gallows ∈ {k, t, p, f})` with `500×` two-sided within-stratum permutation p-values (`300×` on synthetic controls), excluding line-initial `i = 0` triggers and adjacent identical words `w0 == w1`:

| Test (`group 1` vs `group 0`) | `ZL_B` raw (`MH`, `p`) | `IT_B` raw (`MH`, `p`) | `ZL∩IT_B` raw (`MH`, `p`) | `ZL_A` (`MH`, `p`) | `1-step Markov` (neg. ctrl) | `Planted 1-bit` (pos. ctrl) |
| --- | --- | --- | --- | --- | --- | --- |
| `d1: sh·G vs ch·G` (`page,end,gal`) | `62.1% vs 45.8%` (**`+12.74 pp`**, `p=0.004`) | `62.3% vs 46.4%` (**`+11.99 pp`**, `p=0.004`) | `70.0% vs 49.2%` (**`+9.69 pp`**, `p=0.008`) | `+14.68 pp` (`p=0.012`) | `+16.47 pp` (`p=0.007`) | `+26.87 pp` (`p=0.007`) |
| **`d2: sh·sh·G vs nonsh·sh·G` (`page,end,gal`)** | `44.4% vs 62.5%` (**`-26.34 pp`**, **`p=0.004`**) | `42.9% vs 63.0%` (**`-27.92 pp`**, **`p=0.004`**) | `34.5% vs 72.3%` (**`-26.45 pp`**, `p=0.032`) | `+2.04 pp` (`p=1.00`) | **`+1.20 pp`** (`p=0.63`) | **`-23.82 pp`** (`p=0.007`) |
| **`d2: sh·sh·G vs nonsh·sh·G` (exact `w1`)** | `44.4% vs 62.5%` (**`-21.16 pp`**, `p=0.020`) | `42.9% vs 63.0%` (**`-23.75 pp`**, **`p=0.008`**) | `34.5% vs 72.3%` (**`-42.94 pp`**, **`p=0.008`**) | `-12.99 pp` (`p=0.36`) | **`+1.31 pp`** (`p=0.75`) | **`-24.05 pp`** (`p=0.007`) |
| **`d2: sh·sh·G vs ch·sh·G` (exact `w1`)** | `44.4% vs 70.1%` (**`-34.26 pp`**, `p=0.012`) | `42.9% vs 72.4%` (**`-35.92 pp`**, **`p=0.004`**) | `34.5% vs 78.8%` (**`-59.66 pp`**, `p=0.020`) | `+23.40 pp` (`p=0.47`) | `+3.92 pp` (`p=0.41`) | `-25.97 pp` (`p=0.007`) |
| `d2: sh·X·G vs ch·X·G` (`page,X_end`) | `45.6% vs 31.6%` (**`+18.04 pp`**, `p=0.016`) | `46.9% vs 34.8%` (**`+17.09 pp`**, `p=0.012`) | `63.0% vs 48.0%` (`+22.40 pp`, `p=0.18`) | `-15.79 pp` (`p=0.44`) | `+2.70 pp` (`p=0.38`) | `+24.51 pp` (`p=0.007`) |
| `d2: sh·X·G vs ch·X·G` (`page,X_end,gal`) | `+13.08 pp` (`p=0.144`, `41` strata) | `+10.14 pp` (`p=0.291`, `37` strata) | `+12.50 pp` (`p=0.74`, `12` strata) | `-8.00 pp` (`p=1.00`) | `+3.40 pp` (`p=0.43`) | `+23.40 pp` (`p=0.007`) |
| `d2: sh·GAL·G vs ch·GAL·G` (consumed) | `44.0% vs 46.0%` (`+1.25 pp`, `p=0.79`) | `43.7% vs 45.3%` (`-2.51 pp`, `p=0.59`) | `45.1% vs 45.0%` (`+2.46 pp`, `p=0.85`) | `+22.48 pp` (`p=0.50`) | `+2.89 pp` (`p=0.20`) | `-1.40 pp` (`p=0.69`) |
| `d2: sh·ch·G vs ch·ch·G` (cleared) | `41.1% vs 43.8%` (`+8.23 pp`, `p=0.83`) | `43.6% vs 42.3%` (`+10.64 pp`, `p=0.68`) | `38.5% vs 50.0%` (`-9.09 pp`, `p=1.00`) | `-20.00 pp` (`p=0.98`) | `-6.12 pp` (`p=0.45`) | `+0.06 pp` (`p=0.89`) |
| `d3: sh·X·sh·G vs ch·X·sh·G` | `48.0% vs 67.6%` (`-13.56 pp`, `p=0.25`) | `48.3% vs 67.4%` (`-8.99 pp`, `p=0.63`) | `58.3% vs 75.0%` (`-15.89 pp`, `p=0.57`) | `+3.81 pp` (`p=1.00`) | `+0.60 pp` (`p=0.93`) | `-25.93 pp` (`p=0.007`) |
| `d3: sh·GAL·sh·G vs ch·GAL·sh·G` | `70.0% vs 57.9%` (`+21.63 pp`, `p=0.052`) | `65.6% vs 55.3%` (`+18.74 pp`, `p=0.080`) | `80.8% vs 73.3%` (`-7.14 pp`, `p=1.00`) | `+33.33 pp` (`p=0.87`) | `+3.45 pp` (`p=0.47`) | `-4.08 pp` (`p=0.40`) |
| `d2: qo·X·G vs o·X·G` (`page,X_end,gal`) | `40.4% vs 17.5%` (**`+13.43 pp`**, `p=0.040`) | `41.2% vs 20.1%` (`+14.32 pp`, `p=0.052`) | `44.4% vs 15.9%` (`+12.50 pp`, `p=0.43`) | `-6.56 pp` (`p=0.67`) | `+1.22 pp` (`p=0.64`) | `-4.46 pp` (`p=0.25`) |
| `d2: qo·sh·G vs o·sh·G` (`sh` wipes prior) | `69.5% vs 63.7%` (`-0.15 pp`, `p=0.90`) | `68.3% vs 59.3%` (`+4.72 pp`, `p=0.61`) | `74.5% vs 72.2%` (`-0.54 pp`, `p=1.00`) | `+60.0 pp` (`p=0.70`) | `-0.81 pp` (`p=0.89`) | `+7.16 pp` (`p=0.19`) |
| `backward: G before sh·sh vs ch·sh` | `56.2% vs 48.8%` (`-8.82 pp`, `p=0.92`) | `54.8% vs 52.3%` (`-9.57 pp`, `p=0.83`) | `58.8% vs 77.8%` (`-40.0 pp`, `p=0.48`) | `0.00 pp` (`p=1.00`) | `+4.79 pp` (`p=0.72`) | `+2.35 pp` (`p=0.51`) |

- **Why the 1-step Markov control matters:** Generating synthetic Currier B lines from the empirical 1-word transition probabilities preserves both the `I605` 1-step `sh → qo` signal (`+16.47 pp`, `p = 0.007`) and the `I90`/`I145` ending seam, yet yields **`+1.20 pp` (`p = 0.63`)** on `sh·sh·G` (`+1.31 pp` at exact `w1`), **`+2.70/+3.40 pp` (`p = 0.38–0.43`)** on `sh·X·G`, and **`+1.22 pp` (`p = 0.64`)** on `qo·X·G`. Thus the real Currier B double-`sh` cancellation (`-26.3/-27.9 pp`, `p = 0.004`) is strictly **beyond 1-step Markov memory**.

## 2. Predecessor Ranking, Hands, Odd/Even Splits, and Exact `sh`-Runs (`latch_predecessors_and_runs.tsv`, `latch_by_hand.tsv`)

- **All 10 predecessor classes `w0 → sh → G` (`ZL_B` / `IT_B`):** `int_sh` (`25.0%`, `1/4`; or `31.2%` / `29.4%` on `5/16`, `5/17` including internal `sh` vs `int_ch` `50.0%` / `45.2%`) and **`sh` (`44.4%` `28/63` ZL / `42.9%` `27/63` IT / `34.5%` `10/29` ZL∩IT)** are the **two lowest** predecessors before `sh → G`, whereas `ch` (`70.1% / 72.4% / 78.8%`), `gal_qo` (`69.5% / 68.3% / 74.5%`), and `olr` (`66.1% / 66.7% / 87.5%`) sit at the top. Dropping from `k = 1` (`63.0%` `qo-`, `22.5%` `o-`, `14.5%` `BARE`) to `k = 2` (`44.1%` `qo-`, `33.8%` `o-`, `22.1%` `BARE` ZL; `42.0% / 34.8% / 23.2%` IT) returns the distribution directly to the `ch`-baseline.
- **By hand (`latch_by_hand.tsv`):**
  - **`sh·sh·G` cancellation holds in both major Currier B hands:** Hand 2 (`41.7%` vs `68.0%`, `MH = -27.67 pp`, `p = 0.053` ZL; `39.1%` vs `69.6%`, `MH = -30.51 pp`, `p = 0.0066` IT) and Hand 3 (`45.9%` vs `57.5%`, `MH = -26.64 pp`, `p = 0.033` ZL; `45.9%` vs `56.6%`, `MH = -24.24 pp`, `p = 0.053` IT).
  - **`sh·X·G` carry under full `(page, X_end, cur_gal)` is concentrated in Hand 3** (`+32.85 pp` `p = 0.020` ZL, `+25.19 pp` `p = 0.033` IT) and **vanishes in Hand 2** (`-1.93 / -1.96 pp`, `p = 1.00`), which explains why pooled `(page, X_end, cur_gal)` drops to `p = 0.14–0.29` even though `(page, X_end)` passes (`+18.04 / +17.09 pp`, `p = 0.012–0.016`).
- **Odd vs. even Currier B folios:** `IT_B` passes on both halves (`odd`: `-25.61 pp`, `p = 0.008`; `even`: `-32.38 pp`, `p = 0.008`, exact `w1` `-40.24 pp`, `p = 0.020`); `ZL_B` is strong on `odd` (`-33.95 pp`, `p = 0.008`; exact `w1` `-37.82 pp`, `p = 0.004`) and weaker in the same direction on `even` (`-14.56 pp`, `p = 0.36`, `14` strata).
- **Maximal consecutive `sh`-run length `k` before `G`:** `k = 1` `63.0%` (`580/920` ZL) / `63.2%` (`591/935` IT); `k = 2` **`44.1%`** (`30/68` ZL) / **`42.0%`** (`29/69` IT); `k = 3` `100%` (`3/3` ZL, `4/4` IT); `k = 4` `100%` (`3/3` ZL, `2/2` IT). Because `k = 4` does not cancel and total `n = 6` for `k >= 3`, the data do **not** establish periodic XOR parity beyond `k = 2`.

## 3. Concrete Agreed Manuscript Examples (`latch_concrete_examples.tsv`)

- **Double-`sh` without `qo-` (agreed `ZL == IT`):**
  - `f66r.21` (Hand 5): `chdy sheol shol kedy daly`
  - `f75r.17` (Hand 2): `dal shal shy kol shedy`
  - `f76r.42` (Hand 2): `qkor shedy shey keedy sal`
  - `f82r.19` (Hand 2): `cphal shedy sheol keeedy lkaiin`
  - `f103r.12` (Hand 3): `oain shey shckhy oteey qokeol`
  - `f115v.10` (Hand 3): `saiin sho sheody okaiin dalchedy`
- **`sh · X · qo-` carry-through (agreed `ZL == IT`):**
  - `f39r.9` (Hand 2): `tchedy shol odal qokaiin shdaiin`
  - `f66r.31` (Hand 5): `sheedy shcthy lkeol qokol dkar`
  - `f78v.32` (Hand 2): `cheor sheol dy qokar otalor`
  - `f81v.7` (Hand 2): `ol sheckhal daiin qokeedal daiin`
- **All 6 `k >= 3` runs (`ZL B`):** `f66r.11` (`k=3`, `shor sheodal sholdy qokchedy`), `f80r.7` (`k=3`, `sheckhy sheky shkeol qokar`), `f108v.37` (`k=3`, `sheor sheey sheckhey qokey`, `ZL==IT`), `f104v.27` (`k=4`, `shor sheol sheol sheol qokchedy`, `ZL==IT`), `f111r.31` (`k=4`, `sheotchedy shedain shkeyqokeaiin shkeody qokeey`), `f116r.42` (`k=4`, `shekain shkain shedy shey qokan`, `ZL==IT`).
