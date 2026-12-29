# M134 (`task-47`): 100 %-RT stateful grammatical codecs under the 11 walls of B (corrected by Zipf codecs)

```toml
datum = "2026-12-26"
jmeno = "lab_m134_t47_stateful_codec"
rodina = "astrolab_lab"
co = "Constructive survival map of 100 %-RT stateful grammatical codecs (10 codecs, 100 % RT assert on all) against the 11 hard walls of Currier B, corrected by Zipf codecs."
otazka = "How many bits per word can be hidden 100 % reversibly in Currier B without breaking the 11 walls (b/w, inMI, E->P, asymmetry, TTR, AdjR, s1, K3, STEP4, Ruler)?"
mira = "A survival map from 0 to 9.04 bits/word against the 11 hard walls of B: b/w, inMI, E->P, asym, TTR, AdjR, s1 (SVD), K3, STEP4 and Ruler EVEN; H(W) = 9.82 b/w, H(W | 9-state seam) = 8.78 b/w."
nula = "REAL_B_ZL / IT as the reference row and the zero-bit grammar K0_GRAMMAR_0PT."
kontrola = "100 % RT assert on all 10 codecs (24 s run)."
skript = "data/results/2026-12-26_lab_m134_t47_stateful_codec/machine.py"
verdikt = "partly"
vysledek = "A ceiling of 3-4 b/w does NOT exist: a 100 %-RT stateful codec that respects P(w | seam) (ZIPF_HUFF_STATE) carries 8.99 b/w (~2.3 letters of Latin per word) and passes all 11 walls of B (b/w 8.65, inMI 941, asym 10.8x, TTR 0.52, AdjR 1.03, s1 0.47, STEP4 0/2, Ruler 10.81 vs K0 10.88); without the state ZIPF_HUFF_STAT breaks at K3 = 9.94, STEP4 = 8/33."
fakta = []
skripty = ["data/results/2026-12-26_lab_m134_t47_stateful_codec/machine.py"]
soubory = ["data/results/2026-12-26_lab_m134_t47_stateful_codec/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-26_m134_t47_stateful_codec), author neon_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 24 s, 100 % RT `assert` on all 10 codecs) · `H(W) = 9.82 b/w`, `H(W | 9-state seam) = 8.78 b/w`

## 1. Constructive survival map (`0` to `9.04` bits/word against 11 hard walls of B)

| Machine | `PT b/w` | `b/w` | `inMI` | `E->P` | `asym` | `TTR` | `AdjR` | `s1` | `K3` | `STEP4` | `Ruler EVEN` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `REAL_B_ZL / IT` | `?` | `8.5-8.6` | `923-932` | `193-205` | `9.3-9.6x` | `0.50` | `1.07` | `0.49` | `1.40` | `0/15` | `11.24-11.29` |
| `K0_GRAMMAR_0PT` | `0.00` | `8.67` | `932` | `111` | `11.4x` | `0.52` | `1.02` | `0.41` | `0.00` | `0/0` | `10.88` |
| **`K1_SEAM_1L_STATE`** | **`3.15`** | **`8.68`** | **`939`** | **`106`** | **`10.0x`** | **`0.52`** | **`1.03`** | **`0.43`** | **`1.51`** | **`0/1`** | **`10.89`** |
| `K2 / K3_STATE` (uniform rotation) | `6.3-8.2` | `10.0-10.8` | `805-878` | `24-51` | `2.3-5.8x` | `0.66-0.69` | `1.00` | `0.21` | `13.6-22.8` | `0/2-5/11` | `12.01-12.22` |
| `K3_FULL_VAR_STAT` | `6.96` | `7.52` | `1012` | `104` | `8.2x` | `0.34` | `0.97` | `0.26` | `7.83` | `75/191` | `9.20` |
| `SHELL17_STATE` (17 shells) | `6.73` | `7.25` | `1060` | `93` | `8.0x` | `0.34` | `0.97` | `0.27` | `12.33` | `15/31` | `9.06` |
| `ZIPF_HUFF_STAT` (no state) | `9.04` | `8.58` | `948` | `112` | `10.5x` | `0.51` | `0.99` | `0.38` | `9.94` | `8/33` | `10.60` |
| **`ZIPF_HUFF_STATE`** | **`8.99`** | **`8.65`** | **`941`** | **`120`** | **`10.8x`** | **`0.52`** | **`1.03`** | **`0.47`** | **`3.81`** | **`0/2`** | **`10.81`** |

## 2. What the real wall is (a correction of the original conclusion)
1. **A ceiling of 3-4 b/w does NOT exist:** the original fall of `K2/K3_STATE` was caused not by speed but by a construction error (uniform rotation across 289-3 313 bins flattened Zipf). Once a 100 %-RT stateful codec respects `P(w | seam)` (`ZIPF_HUFF_STATE`), it carries **`8.99 b/w` (~2.3 letters of Latin/word)** and passes all 11 walls of B (`b/w 8.65`, `inMI 941`, `asym 10.8x`, `TTR 0.52`, `AdjR 1.03`, `s1 0.47`, `STEP4 0/2`, `Ruler 10.81` vs `K0 10.88`).
2. **The real necessary condition for 6-9 b/w under the 11 walls of B:** (a) the code must **preserve the Zipf distribution `P(w | seam)`**, and (b) it must **mix the stream statefully before/at the entry into Zipf** - without state `ZIPF_HUFF_STAT` bursts at `K3 = 9.94`, `STEP4 = 8/33`, and mere rotation inside 17-word shells (`SHELL17_STATE`) falls at `TTR = 0.34`, `K3 = 12.33`, `STEP4 = 15/31`.

## Verdict
Up to **~9 bits/word** can be hidden 100 % reversibly in Currier B (`H(W|seam) = 8.78 b/w`) without breaking the 11 walls, provided the code is at the same time **Zipf-balanced** and **statefully mixed before mapping into frequencies** (`ZIPF_HUFF_STATE`); without both conditions together the codec falls on `TTR`, `SVD s1` or `K3/STEP4`.

Review note (28 Dec 2026, wheel agent): a limit of the walls, not a wall and not a confirmation: the control is a round trip only (machines.toml lab_stateful_codec_capacity).
