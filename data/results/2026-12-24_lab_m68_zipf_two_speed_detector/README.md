# M68 (Families F1 + F2): Zipf-Realistic 100%-RT Two-Speed Autokey Escapes ALL 7 Detectors

```toml
datum = "2026-12-24"
jmeno = "lab_m68_zipf_two_speed_detector"
rodina = "astrolab_lab"
co = "Zipf-realistic 100%-RT two-speed rotating slicing autokey over medieval Latin (100% real Currier B words, variable line-start fast disk, slow disk triggered by R2 unwritten signs {4,9,12,13,16} carrying across the folio), tested against the 4 old cipher killers and 3 new detectors (D1 Win12, D2 r_lag1/2, D3 TierMI|sm)."
otazka = "Does a Zipf-realistic two-speed autokey cipher still escape all 4 old cipher killers (ParaF5_rare, PPMI-SVD, dF5(0->1), SamePhase), and can 3 new detectors separate it from matched i.i.d. noise (M68_NULL_0PT_IID)?"
mira = "TTR1k, RealB, E->P, ParaF5 (p/30), SVD|sm (p/25) and sk1, dF5(01/34), MaxPh, D1 Win12, D2 r1/r2 and D3 TierMI|sm for each model against CURRIER_B_ZL and CURRIER_B_IT."
nula = "M68_NULL_0PT_IID, matched i.i.d. noise (TTR1k .431, RealB 100%, E->P 37)."
kontrola = "100.00% RT across all 23,084 decoded words per model; the new detectors D1 to D3 do not separate M68_A and M68_B from the i.i.d. null, so they cannot tell Latin input from noise, as the author writes it."
skript = "data/results/2026-12-24_lab_m68_zipf_two_speed_detector/machine.py"
verdikt = "open"
vysledek = "M68_A_ZIPF_2CH_VAR and M68_B_ZIPF_2CH_CONT slip past all 4 old killers and all 3 new detectors (for example M68_A ParaF5 +0.06 (7), SVD|sm -4.7 (25), D1 +0.00 (11), D3 -0.03 (20)) and are indistinguishable from the i.i.d. null, while Currier B shows D1 +0.29/+0.27 (0), D2 r +.093/+.103 and D3 +8.10/+12.33 (0)."
fakta = []
skripty = ["data/results/2026-12-24_lab_m68_zipf_two_speed_detector/machine.py"]
soubory = ["data/results/2026-12-24_lab_m68_zipf_two_speed_detector/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m68_zipf_two_speed_detector, lab code M68), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Question
When a 100%-RT two-speed rotating slicing autokey cipher over medieval Latin (*Circa Instans* + *Trotula* + *De Balneis*) is made **Zipf-realistic** (`100%` real Currier B words, variable line-start fast disk, slow disk triggered by `R2` unwritten signs `{4,9,12,13,16}` carrying across the folio), does it still escape all 4 old cipher killers (`ParaF5_rare`, `PPMI-SVD`, `dF5(0→1)`, `SamePhase`) — and can 3 new detectors (`D1 Win12`, `D2 r_lag1/2`, `D3 TierMI|sm`) separate it from matched i.i.d. noise (`M68_NULL_0PT_IID`)?

## Results (`100.00%` RT across all 23,084 decoded words per model)
| Corpus | `TTR1k / RealB / E→P` | `ParaF5 (p/30)` | `SVD\|sm (p/25) / sk1` | `dF5(01/34)` | `MaxPh` | `D1 Win12` | `D2 r1/r2` | `D3 TierMI\|sm` |
|---|---|---|---|---|---|---|---|---|
| `M68_NULL_0PT_IID` | `.431 / 100% / 37` | `+0.18 (0)` | `+4.0 (4) / -1.7` | `+4.5/+2.9` | `+0.20` | `+0.01 (7)` | `-.006/+.000` | `-0.52 (34)` |
| **`M68_A_ZIPF_2CH_VAR`** | **`.310 / 100% / 55`** | **`+0.06 (7)`** | **`-4.7 (25) / -0.6`** | **`+2.8/+4.5`** | **`+0.82`** | **`+0.00 (11)`** | **`-.001/-.021`** | **`-0.03 (20)`** |
| **`M68_B_ZIPF_2CH_CONT`** | **`.311 / 100% / 53`** | **`+0.09 (7)`** | **`+1.9 (6) / +2.4`** | **`+3.2/+3.8`** | **`+0.33`** | **`-0.04 (23)`** | **`-.004/-.005`** | **`+0.18 (13)`** |
| `M68_C_ZIPF_1CH_4Q` | `.165 / 100% / 98` | `+0.18 (8)` | `+6.2 (0) / +2.4` | `+8.5/+6.9` | `+0.18` | `-0.01 (16)` | `-.004/+.004` | `+0.83 (1)` |
| `CURRIER_B_ZL` | `.494 / 100% / 78` | `+0.09 (3)` | `+32.0 (0) / +17.3` | `+4.6/+4.7` | `+0.73` | `+0.29 (0)` | `+.093/+.076` | `+8.10 (0)` |
| `CURRIER_B_IT` | `.502 / 97% / 76` | `+0.01 (12)` | `+18.2 (0) / +11.3` | `+5.7/+4.4` | `+0.39` | `+0.27 (0)` | `+.103/+.084` | `+12.33 (0)` |

## Verdict & Crucial Course Correction
1. **MAJOR BLIND SPOT CONFIRMED:** `M68_A_ZIPF_2CH_VAR` and `M68_B_ZIPF_2CH_CONT` (**100%-RT decipherable medieval Latin rendered in 100.0% real Currier B words**) slip **completely undetected past ALL 4 old cipher killers (`M38/M46/M49/M56`) AND ALL 3 new detectors (`D1–D3`)** — statistically indistinguishable from matched i.i.d. noise (`M68_NULL_0PT_IID`) across all 7 tests!
2. **Scope revision of M26–M58:** Prior negative results refuted single-state, stateless, periodic, homophonic, and simple 1-step autokey ciphers — they **do NOT refute** a 15th-century **two-speed rotating autokey cipher** (fast disk + slow disk triggered by `R2` unwritten signs).
3. **Next Forced Constraints:** (a) Currier B shows strong `D1/D2/D3` (`+0.29 pp`, `r=+0.09`, `TierMI=+8..12 mbit`, mostly from folio/para weather + `lag+2` core echo + hapaxes, which `M68_A/B` lacks — `Hapax 15–17%` vs `68%`); (b) to test whether Currier B actually hides a two-speed cipher (Family F3 `R2↔R4` + Family F5 inverse mother-rings), we must first build an **input-sensitive detector** (or direct physical `f57v` `R2↔R4` slicing + `task-10` cross-bifolio test) that CAN tell `M68_A` (Latin) apart from `M68_NULL_0PT_IID`!
