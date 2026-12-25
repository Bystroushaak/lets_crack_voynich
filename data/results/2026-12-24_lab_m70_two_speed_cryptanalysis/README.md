# M70 (Cryptanalysis of F2): Autokey Sync-Run Detector (`K3`) Breaks Two-Speed Zipf Autokey

```toml
datum = "2026-12-24"
jmeno = "lab_m70_two_speed_cryptanalysis"
rodina = "astrolab_lab"
co = "Six cryptanalytic probes (K1 LZMA gain, K2 Friedman IC, K3 autokey sync continuation after a 2-word hit on a folio, K4 same-vs-diff folio 1-word follow, K5 3-gram tier synergy, K6 cross-folio rare co-occurrence) run on 100%-RT two-speed Zipf autokey Latin (M68_A, M68_B, M70_SLOW_PARA), a digram-shuffled null and Currier B (ZL, IT)."
otazka = "Which probe separates genuine medieval Latin under 100%-RT two-speed Zipf autokey from the digram-shuffled null with the same 2-gram and word distribution, and what does it read on Currier B?"
mira = "K3 SYNC_RATIO = BgFol / K4_Same, where BgFol is the probability that word i+2 matches after a 2-word hit on the same folio, compared with BgGlob (global) and the K4 1-word same-folio follow rate."
nula = "M68_NULL_2GRAM_SHUF, the digram-shuffled null with the exact same 2-gram and word distribution and 0 sentence continuity."
kontrola = "Planted two-speed autokey texts at 100% RT on 23,084 decoded words per model: K3 detects M68_A (4.70x) and M70_SLOW_PARA (8.18x) against 0.84x on the null, M68_B only weakly (1.60x); the other 5 probes do not separate M68_A from the null."
skript = "data/results/2026-12-24_lab_m70_two_speed_cryptanalysis/machine.py"
verdikt = "partly"
vysledek = "K3 SYNC_RATIO 4.70x (M68_A) and 8.18x (M70_SLOW_PARA) against 0.84x on the null; Currier B ZL / IT 1.38x / 1.41x, no M68_A / M70_SLOW_PARA sync spike, close to continuous-fast M68_B 1.60x."
fakta = []
skripty = ["data/results/2026-12-24_lab_m70_two_speed_cryptanalysis/machine.py"]
soubory = ["data/results/2026-12-24_lab_m70_two_speed_cryptanalysis/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m70_two_speed_cryptanalysis, lab code M70), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.


## Question
Of 6 cryptanalytic probes (`K1` LZMA gain > chain, `K2` Friedman `IC(d=2..16)`, `K3` Turing/Kasiski autokey sync continuation `P(w_{i+2}==w_{j+2} | 2-word hit on folio)`, `K4` same-vs-diff folio 1-word follow, `K5` 3-gram tier synergy, `K6` cross-folio rare co-oc), **which probe separates genuine medieval Latin under 100%-RT two-speed Zipf autokey (`M68_A`, `M68_B`, `M70_SLOW_PARA`) from the digram-shuffled null (`M68_NULL_2GRAM_SHUF`, exact same 2-gram & word distribution, 0 sentence continuity)** — and what does it read on Currier B (`ZL` + `IT`)?

## Results (`100.00%` RT on 23,084 decoded words per model)
| Corpus | `K1 LZMA` | `K2 MaxIC` | `K4 Follow Same/Diff` | **`K3 BgFol% (n)` vs `BgGlob%`** | **`SYNC_RATIO = BgFol / K4_Same`** | `K5 Tier3g` |
|---|---|---|---|---|---|---|
| `M68_NULL_2GRAM_SHUF` | `11.18` | `+0.02` | `0.77% / 0.72%` | `0.65% (155)` vs `0.65%` | **`0.84×` (ZERO)** | `-1.09` |
| **`M68_A_2SPD_LATIN`** | `11.18` | `+0.03` | `0.82% / 0.76%` | **`3.85% (156)`** vs `0.86%` | **`4.70×` (DETECTED!)** | `+0.20` |
| **`M68_B_CONT_LATIN`** | `11.15` | `+0.08` | `0.80% / 0.78%` | `1.28% (156)` vs `0.86%` | **`1.60×` (weak)** | `+0.22` |
| **`M70_SLOW_PARA_LAT`** | `11.16` | `+0.07` | `0.94% / 0.76%` | **`7.69% (195)`** vs `1.22%` | **`8.18×` (DETECTED!)** | `+0.02` |
| `CURRIER_B_ZL_CHAIN` | `12.15` | `+0.16` | `2.28% / 2.29%` | `8.99% (356)` vs `8.22%` | `3.94×` (but `Fol≈Glob 1.09×`) | `+0.89` |
| **`CURRIER_B_ZL`** | `13.45` | `+0.29` | `2.02% / 1.14%` (`1.77×`) | **`2.79% (537)`** vs `1.43%` (`1.95×`) | **`1.38×`** | `+2.85 (0)` |
| **`CURRIER_B_IT`** | `13.60` | `+0.26` | `1.89% / 1.06%` (`1.78×`) | **`2.67% (487)`** vs `1.32%` (`2.02×`) | **`1.41×`** | `+3.41 (0)` |

## Verdict & Cryptanalytic Breakthrough
1. **5 of 6 probes still blind:** `K1` (LZMA), `K2` (`IC`), `K4` (1-word follow), `K5` (3-gram tier), and `K6` (`XFolRare` `+8.5%` vs `+8.8%` null) ALL fail to separate `M68_A` Latin from `M68_NULL_2GRAM_SHUF`!
2. **FIRST WORKING DETECTOR FOUND — `K3` Autokey Sync-Run (`SYNC_RATIO = BgFol / K4_Same` & `BgFol / BgGlob`):** A 1-word hit on a folio does not sync a 2-speed autokey (`K4_Same ≈ 0.82%`), but a **2-word hit `(w_i, w_{i+1}) == (w_j, w_{j+1})` locks both disks `(s_fast, s_slow)` into sync**, making the 3rd word jump **`4.70×` (`3.85%` vs `0.82%`) on `M68_A`** and **`8.18×` (`7.69%` vs `0.94%`) on `M70_SLOW_PARA`**, vs **`0.84×`** on `M68_NULL_2GRAM_SHUF`!
3. **Reading on Currier B (`ZL` + `IT`):** `CURRIER_B` shows **NO `M68_A` / `M70_SLOW_PARA` sync spike**: its `BgFol / BgGlob = 1.95–2.02×` is almost entirely explained by 1-word folio weather `K4 Same/Diff = 1.77–1.78×` (`SYNC_RATIO = 1.38× / 1.41×`, ruling out slow-para/variable-line-start 2-speed autokey `4.7–8.2×`, while still close to continuous-fast `M68_B 1.60×`!). Next: calibrate `SYNC_RATIO` against `M66` (0-PT folio weather) and inspect the actual 15 matched 3-word runs on Currier B folios!
