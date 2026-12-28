# M113: Low-rate stego channels (`<= 2 b/word`) and a cipher on a subset of carrier words (`LAT / ITA / GER`, `ZL + IT`)

```toml
datum = "2026-12-26"
jmeno = "lab_m113_stego_and_subset"
rodina = "astrolab_lab"
co = "Low-rate stego channels (<= 2 b/word) inside free variants and a cipher on a subset of carrier words, tested with LAT / ITA / GER on ZL + IT."
otazka = "Does a stego channel inside free variants carry a 16-letter message, or does only a filtered subset of carrier words carry a 17-letter message while the rest is filler / wrapping?"
mira = "H_ev in bits per sign on the channel EVEN (ODD -> EVEN, ZL / IT) against the planted Latin and against the own empirical 3-gram of B (Delta emp_B), over 7 channels and 3 languages."
nula = "The own empirical 3-gram of B (emp_B) and the planted Latin of the exact length of the channel."
kontrola = "100 % RT: in all 7 of 7 channels the blind breaker broke the planted 15th-century Latin of the exact channel length at 16/16 and 17/17 exactly (H_ev = 3.18-3.38 b/sign)."
skript = "data/results/2026-12-26_lab_m113_stego_and_subset/machine.py"
verdikt = "no"
vysledek = "Failed in all 42 sharp runs over ZL, IT and LAT/ITA/GER: none of the 3 low-rate stego channels (A family 4x4, Y family 4x4, gallows k/t by 4 bits) and none of the 4 subsets of carrier words (k/t/p/f, without top-30, only q-, only margins w0/w_{-1}) carries a plain 16/17-letter message (H_ev = 4.78-6.24 against 3.18-3.38 of the planted Latin, +0.66..+1.84 b worse than the empirical 3-gram of B)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m113_stego_and_subset/machine.py"]
soubory = ["data/results/2026-12-26_lab_m113_stego_and_subset/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-26_m113_stego_and_subset), author neon_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_m109_digram_multilang`, `2026-12-26_lab_m110_rings_and_families`.

- **Anchor and question:** clean prose of Currier B (`ODD -> EVEN`, `ZL` + `IT`). A direct test of the 3rd open branch after `M108-M112`: (A) does a stego channel inside free variants carry a 16-letter message (ceiling `M93`, where general detectors were blind)? (B) does only a filtered subset of "carrier" words carry a 17-letter message, while the rest is filler / wrapping?
- **Calibration (100 % RT):** in all **7 of 7** channels the blind breaker broke a planted 15th-century Latin of the exact length of the channel B at **`16/16` and `17/17` exactly** (`H_ev = 3.18-3.38 b/sign`).

| Channel (`ODD -> EVEN`, `ZL / IT`) | `n_EVEN` | `PLANT LAT` (`match`, `H_ev`) | `emp_B` | `LAT H_ev` | `ITA H_ev` | `GER H_ev` | `Demp_B` |
|---|---:|---|---:|---:|---:|---:|---:|
| **`STEGO_A4x4`** (`{aiin,ain,ar,al}^2`, ph 0-1) | `1 606` | **`16/16`**, `3.38` | `4.37` | `5.91 / 5.82` | `6.19 / 6.24` | `5.43 / 5.50` | **`+1.10..+1.81`** |
| **`STEGO_Y4x4`** (`{y,ey,dy,edy}^2`, ph 0-1) | `2 277` | **`16/16`**, `3.22` | `4.06` | `5.44 / 5.43` | `5.72 / 5.52` | `5.02 / 5.16` | **`+0.96..+1.66`** |
| **`STEGO_KT16`** (`{k,t}^4`, 1 b/gallows, ph 0-3) | `1 023` | **`16/16`**, `3.37` | `4.03` | `5.16 / 5.16` | `5.37 / 5.40` | `4.82 / 4.88` | **`+0.79..+1.35`** |
| **`SUB_GALLOWS`** (only words with `k/t/p/f`) | `5 692` | **`17/17`**, `3.21` | `4.03` | `5.69 / 5.67` | `5.87 / 5.83` | `5.27 / 5.28` | **`+1.25..+1.84`** |
| **`SUB_NON_TOP30`** (without top-30 fillers) | `7 727` | **`17/17`**, `3.18` | `3.94` | `5.52 / 5.53` | `5.71 / 5.71` | `5.15 / 5.11` | **`+1.17..+1.77`** |
| **`SUB_Q_ONLY`** (only words on `q-`/`qo-`) | `1 954` | **`17/17`**, `3.31` | `3.53` | `5.01 / 5.09` | `5.03 / 5.03` | `4.90 / 4.84` | **`+1.30..+1.54`** |
| **`SUB_MARGINS`** (only `w0` and `w_{-1}` of a line) | `2 274` | **`17/17`**, `3.24` | `4.12` | `5.06 / 5.07` | `5.39 / 5.34` | `4.78 / 4.79` | **`+0.66..+1.26`** |

## Verdict
1. **FAILED (all 42 sharp runs over `ZL`, `IT` and `LAT`/`ITA`/`GER`):** none of the low-rate stego channels inside free variants (`A` family `4x4`, `Y` family `4x4`, gallows `k/t` by 4 bits over all phases), and none of the 4 subsets of "carrier" words (`k/t/p/f`, without top-30, only `q-`, only margins `w0/w_{-1}`) carries a plain 16/17-letter message in Latin, Italian or German (`H_ev = 4.78-6.24` vs planted Latin `3.18-3.38`, `+0.66..+1.84 b` worse than the own empirical 3-gram of B).
2. **Limits:** holds for a static 16/17-letter substitution over the stated 7 channels; it does not exclude multi-state / long-period encryption over the same stego channel (`SC3B` with a running FSM state from M93).
