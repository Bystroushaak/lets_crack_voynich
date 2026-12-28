# M109: Multilingual (LAT/ITA/GER) and 2-letter (`DIGRAM_HT`) blind attack under `probes.score`

```toml
datum = "2026-12-26"
jmeno = "lab_m109_digram_multilang"
rodina = "astrolab_lab"
co = "Multilingual (LAT/ITA/GER) and 2-letter (DIGRAM_HT) blind attack under probes.score on the corrected 100 % decomposition HEAD17 + TAIL17."
otazka = "Is open text written as 1 letter per word in HEAD17 or TAIL17, or as 2 letters per word (HEAD17, TAIL17), in Latin, Italian or German of the period?"
mira = "MDL and entropy H on EVEN (ODD -> EVEN) and on the 67 clean lines (f66r, f85r1); DeltaBase against BaselineRulerModel and DeltaNull against the null, with key recovery on the plants."
nula = "BaselineRulerModel and the null of the ruler (DeltaBase, DeltaNull); three period 17-letter models from data/period/: medical Latin (LAT, 3.26 b/sign), 14th/15th-century medical Italian (ITA, 3.10 b/sign), medieval German Bartholomaeus (GER, 3.43 b/sign)."
kontrola = "Calibration of the blind breaker: 3x 100 % RT open Latin in the shape of B (for DIGRAM_WHEEL a 2-phase solver over i=0 + independent sh on i=1) broke all 3 ciphers exactly 17/17, including sh=(0,7,4,15)."
skript = "data/results/2026-12-26_lab_m109_digram_multilang/machine.py"
verdikt = "no"
vysledek = "Failed across the 3 period languages (LAT, ITA, GER; ZL + IT + 67 clean lines): open text is written neither as 1 letter per word in HEAD17 or TAIL17 (directly or with a line shift) nor as 2 letters per word (HEAD17, TAIL17), statically or with a rotating line wheel; in ZL DeltaNull is +1.16 to +3.33 with sh=(0,0,0,0)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m109_digram_multilang/machine.py"]
soubory = ["data/results/2026-12-26_lab_m109_digram_multilang/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-26_m109_digram_multilang), author neon_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor and projection:** clean prose of Currier B (`ZL` + `IT`) + 67 clean lines (`f66r`, `f85r1`). The corrected 100 % decomposition `HEAD17` + `TAIL17` (without the 30 % `slot_cut` dropouts on `l-/ol-/r-` as in `lchedy`, `olkeedy`, `raiin`). Three period 17-letter models from `data/period/`: medical Latin (`LAT`, `3.26 b/sign`), 14th/15th-century medical Italian (`ITA`, `3.10 b/sign`), medieval German *Bartholomaeus* (`GER`, `3.43 b/sign`).
- **Models (100 % RT, small key `48-109 b`, reset at the start of a line):** 1 letter per word in `HEAD17` or `TAIL17` (direct and line `AUTOSHIFT`) and **2 letters per word `DIGRAM_HT`** (`HEAD17 -> l_{2i}`, `TAIL17 -> l_{2i+1}`, static and with an accumulated line wheel `DIGRAM_WHEEL`).
- **Calibration of the blind breaker (3x 100 % RT open Latin in the shape of B; for `DIGRAM_WHEEL` a 2-phase solver over `i=0` + independent `sh` on `i=1`):** it broke **all 3 ciphers exactly `17/17`** including `sh=(0,7,4,15)`!

| Run (`ODD -> EVEN` & 67 clean lines) | Key / `sh` recovery | `H` (`EVEN`) | `EVEN` MDL | `DeltaBase` | `DeltaNull` | `67-CLN` `DeltaNull` |
|---|---|---|---:|---:|---:|---:|
| `PLANT TAIL_DIRECT` (`LAT`) | **`T=17/17`** | `3.28` | `10.66` | **`-0.16`** | **`-0.58`** | **`-0.44`** |
| `PLANT DIGRAM_DIRECT` (`LAT`, 97 b) | **`H=17/17, T=17/17`** | `3.21` | `10.33` | **`-0.77`** | **`-0.90`** | **`-0.62`** |
| `PLANT DIGRAM_WHEEL` (`LAT`, 109 b) | **`17/17 + 17/17`, `sh` exactly** | `3.21` | `10.57` | **`-1.39`** | **`-1.69`** | **`-1.35`** |
| `ZL` `HEAD_DIRECT` (`LAT/ITA/GER`) | `sh=(0,0,0,0)` | `5.08/5.19/4.72` | `13.67-14.14` | `+2.43..+2.90` | `+1.16..+1.63` | `+1.37..+1.74` |
| `ZL` `TAIL_DIRECT` + `AUTOSHIFT` (3 lang.) | `sh=(0,0,0,0)` | `5.27-5.89` | `13.89-14.51` | `+2.65..+3.27` | `+1.35..+1.97` | `+1.44..+2.11` |
| `ZL` `DIGRAM_DIRECT` (`LAT/ITA/GER`) | 2 letters/word | `5.00/5.20/4.71` | `15.33-16.32` | `+4.09..+5.08` | `+2.34..+3.33` | `+2.72..+3.75` |
| `ZL` `DIGRAM_WHEEL` (`LAT/ITA/GER`, 2-phase) | `sh=(0,0,0,0)` | `4.95/5.19/4.72` | `15.35-16.31` | `+4.11..+5.07` | `+2.36..+3.31` | `+2.93..+3.69` |
| `IT` all models x 3 languages (`15` runs) | `sh=(0,0,0,0)` *(14/15)* | `4.69-6.16` | `13.67-16.69` | `+2.38..+5.40` | `+1.12..+3.65` | `+1.30..+4.25` |

## Verdict
1. **FAILED across 3 period languages (`LAT`, `ITA`, `GER`, `ZL` + `IT` + 67 clean lines):** open text is NOT written as 1 letter per word in `HEAD17` or `TAIL17` (neither directly nor with a line shift), nor as **2 letters per word `(HEAD17, TAIL17)`** (neither statically nor with a rotating line wheel). Example `f66r.50` (`DIGRAM_DIRECT`): `LAT ntiddedaditodadaaa`, `ITA nuadmempmiuampmpep`, `GER rnuscicgcetocgcgeg`.
2. **Limits:** holds for the 17-class decomposition `(HEAD17, TAIL17)` and 15th-century Latin/Italian/German; open remains a non-morphological projection of whole words/copies (`task-29`) or an abjad/consonant or markedly different alphabet.
