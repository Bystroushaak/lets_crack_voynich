# M143: Literal `f57v` with slicing and small coupled 4-ring wheels (`R3`/`R4` memory, no book)

```toml
datum = "2026-12-27"
jmeno = "lab_m143_literal_f57v_slicing_2pin"
rodina = "astrolab_lab"
co = "A forensic test of the literal f57v with slicing of 1-4 signs (300x rotation + 50x shuffled ring) and small coupled 4-ring wheels (41-347 items, no book, 2-step memory R3/R4, 100 % RT)."
otazka = "Does the literal f57v with 2-piece slicing write Currier B at any fixed mutual rotation of R1/R3/R4, and can a small coupled wheel without a book produce the openness of B?"
mira = "Angular fit (±15° and ±22.5°, 8 pairs R1/R3/R4) as z and p out of 300 against rotation; small wheels against the 11 walls of B (b/w, inMI, asym, Hpx%, TTR, s1, MI68, STEP4, EVEN with OOV)."
nula = "300x rotation and 50x shuffled ring; REAL_B_ZL / IT as the reference row."
kontrola = "100 % RT assert on all 6 wheels (51 s run, ZL + IT + 67 clean lines)."
skript = "data/results/2026-12-27_lab_m143_literal_f57v_slicing_2pin/machine.py"
verdikt = "no"
vysledek = "The literal f57v with 2-piece slicing fails in the rest position and at any fixed mutual rotation of R1/R3/R4 (8/8 failed, z = -1.33..+1.07, p = 38-279/300; the whole wheel has a single q-word, R1:39 qokar, against ~19 % of words with q- in B; union coverage 57.7 % of tokens of B); small coupled wheels (41-347 items) keep the seam and STEP4 = 0 but collapse TTR (0.09-0.31 vs 0.50), Hapax% (9-12 % vs 68 %), OOV (0.2-0.7 % vs 17.6 %) and EVEN (6.0-8.2 vs 11.24)."
fakta = []
skripty = ["data/results/2026-12-27_lab_m143_literal_f57v_slicing_2pin/machine.py"]
soubory = ["data/results/2026-12-27_lab_m143_literal_f57v_slicing_2pin/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_m143_literal_f57v_slicing_2pin), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_m134_t47_stateful_codec`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 51 s, 100 % RT `assert` on all 6 wheels, `ZL` + `IT` + 67 clean lines)

## 1. Forensic test of the literal `f57v` with slicing of `1-4` signs (`300x` rotation + `50x` shuffled ring)
- **Inventory of `f57v` (`R1=48, R3=28, R4=33` usable strips):** on the whole wheel there is **a single `q`-word (`R1:39 qokar`)**, while in B `q-` has `~19 %` of words. Even at any rotation of the rings, 2-piece slicing covers at most `44.7 %` (`R1+R3`), `46.0 %` (`R1+R4`), `39.7 %` (`R3+R4`), the union **`57.7 %`** of the tokens of B.
- **Angular fit (`±15°` and `±22.5°`, 8 pairs `R1/R3/R4`):** **8/8 failed** against `300x` rotation (`z = -1.33..+1.07`, `p = 38-279/300`, 7 of 8 below the mean of random rotation) and also when choosing the best relative rotation against `50x` shuffled ring (`pBest = 7-31/50`). `IT` and the 67 clean lines are the same.

## 2. Small coupled 4-ring wheels (`41-347` items, no book, 2-step memory `R3`/`R4`, 100 % RT)

| Machine | Items | `PT b/w` | `b/w` | `inMI` | `asym` | `Hpx%` | `TTR` | `s1` | `MI68` | `STEP4` | `EVEN` (`OOV`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `REAL_B_ZL / IT` | `?` | `?` | `8.5-8.6` | `923-932` | `9.3-9.6x` | `68 %` | `0.50` | `0.49` | `306-309` | `0/15` | `11.24 (17.6 %)` |
| `F57V_LIT_SLICE` | `118` | `3.15` | `6.57` | `1110` | `1.0x` | **`8.8 %`** | **`0.257`** | `0.22` | `92` | `0/18` | `7.72 (0.7 %)` |
| `COUPLED_34_1L` | `41` | `3.15` | `5.10` | `1143` | `15.2x` | **`11.6 %`** | **`0.094`** | `0.20` | `36` | `2/74` | `5.99 (0.2 %)` |
| `COUPLED_68_1L/2L` | `75` | `3.2-5.1` | `5.7-6.4` | `1203-1384` | `12x` | **`9-11 %`** | **`0.15-0.16`** | `0.21` | `47-50` | `0/19-0/5` | `6.7-7.2 (0.2 %)` |
| `COUPLED_136_2L` | `143` | `5.10` | `6.80` | `1210` | `11.4x` | **`12.4 %`** | **`0.235`** | `0.28` | `68` | `0/1` | `7.93 (0.3 %)` |
| `COUPLED_340_1L` | `347` | `3.15` | `6.78` | `1075` | `6.8x` | **`10.2 %`** | **`0.311`** | `0.18` | `94` | `0/0` | `8.22 (0.5 %)` |

## Verdict (the paradox of wheel size)
1. **The literal `f57v` with 2-piece slicing does not work** in the rest position nor in any fixed mutual rotation of `R1/R3/R4` (everything `p = 38-279/300`; moreover it has on the whole wheel only one `q`-word and destroys the seam `1.0x`).
2. **A small coupled wheel (`41-347` items with `R3`/`R4` memory) falls on the variety of the vocabulary:** it keeps the seam and `STEP4 = 0`, but collapses `TTR` (`0.09-0.31` vs `0.50`), `Hapax%` (`9-12 %` vs `68 %`), `OOV` (`0.2-0.7 %` vs `17.6 %`) and `EVEN` (`6.0-8.2` vs `11.24`). A small wheel without open composition/gluing of 3+ pieces (or without a vocabulary of thousands of items) does not produce the openness of Currier B.
