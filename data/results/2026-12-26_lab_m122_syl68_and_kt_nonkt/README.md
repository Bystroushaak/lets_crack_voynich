# M122: 68-cell syllabic codec (`SYL68`) and transfer of the `k/t` wave to words without `k/t`

```toml
datum = "2026-12-26"
jmeno = "lab_m122_syl68_and_kt_nonkt"
rodina = "astrolab_lab"
co = "The 68 cells of the wheel f57v (17 x 4) as a medieval syllabic / bigram codec (SYL68), and a transfer of the live k/t wave to words without k/t (a follow-up to M115 and neon2/M116)."
otazka = "Is Currier B a medieval 68-cell syllabic / bigram codec on the 17 x 4 wheel, and does the k/t wave affect the rest of the vocabulary?"
mira = "Model-free wall: transition MI68 between neighbouring cells in mbit; blind 68 x 68 QAP breaker under probes.score() as b/w over Null68 and BaselineRulerModel; wave: p out of 300 for cross transfers between k/t and words without k/t."
nula = "Null68 and BaselineRulerModel; strictly without shared words, 300x dealt_places_noself, ZL + IT."
kontrola = "Calibration of the blind 68 x 68 QAP breaker (param = 320.2 b): on the planted Latin PLANT_SYL68 it broke a permutation of 68! ~ 2.5 x 10^96 at 68/68 cells (100.0 % of tokens, sbombiceinti == sbombiceinti) and under probes.score() beat BaselineRulerModel (EV_MDL 10.774 < Base 11.572, 67-clean 11.066 < 11.536); 100 % RT construction SYL68 shortens the text by -35.2 % (LAT), -35.3 % (ITA), -36.2 % (GER)."
skript = "data/results/2026-12-26_lab_m122_syl68_and_kt_nonkt/machine.py"
verdikt = "no"
vysledek = "A 68-cell syllabic codec is not in Currier B (SYL68 holds 1 408 / 1 489 / 1 114 mbit between neighbouring cells, B only 283-320 mbit in all 3 projections; 18 sharp runs +1.00..+1.89 b/w over Null68); in BALNEO all 6 cross transfers between k/t and words without k/t are zero (p = 27..298/300 ZL, 79..281/300 IT), while a second independent 1-line wave of the ending -y runs on words without k/t (BALNEO +0.113, p = 2/300 ZL; +0.096, p = 1/300 IT; ALL_B +0.160, 3/300 ZL; +0.142, 9/300 IT)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m122_syl68_and_kt_nonkt/machine.py"]
soubory = ["data/results/2026-12-26_lab_m122_syl68_and_kt_nonkt/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-26_m122_syl68_and_kt_nonkt), author neon_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, `ZL` + `IT` + 67 clean lines `f66r`/`f85r1`)

## 1. The 68 cells of the wheel `f57v` (`17 x 4`) as a medieval syllabic / bigram codec (`SYL68`)
- **100 % RT construction (17 letters + the 51 most frequent 2-letter syllables):** shortens the text by **`-35.2 %` (`LAT`), `-35.3 %` (`ITA`), `-36.2 %` (`GER`)** against writing letter by letter, without modern theory.
- **Model-free wall (`68 x 68` transition `MI68`):** `SYL68` holds between neighbouring cells **`1 408` (`LAT`), `1 489` (`ITA`), `1 114 mbit` (`GER`)**, whereas Currier B across all 3 natural 68-cell projections (`CELL68_HT` = `17 x 4`, `CELL68_BODY`, `CELL68_ME`) only **`283-320 mbit`** (`4-5x` less).
- **Calibration of the blind `68 x 68` QAP breaker (`param = 320.2 b`):** on the planted Latin `PLANT_SYL68` it broke a permutation of $68! \approx 2.5\times 10^{96}$ at **`68/68` cells (`100.0 %` of tokens, `sbombiceinti == sbombiceinti`)** and under `probes.score()` beat even `BaselineRulerModel` (`EV_MDL 10.774 < Base 11.572`, `67-clean 11.066 < 11.536`).
- **Currier B (`ZL` + `IT` + 67 clean lines, 18 sharp runs over `LAT`/`ITA`/`GER` x 3 projections):** everything failed hard - **`+1.00..+1.89 b/w` over `Null68`** (`+3.13..+4.01 b/w` over `BaselineRulerModel`; on 67 lines `+1.32..+2.77`).

## 2. Transfer of the live `k/t` wave to words WITHOUT `k/t` (a follow-up to `M115` & `neon2/M116`)
- **Strictly without shared words (`300x dealt_places_noself`, `ZL` + `IT`):**
  - In `BALNEO` (where `k/t(r)->k/t(r+1)` holds `+0.204/+0.180`, `p = 2-5/300`) **all 6 cross transfers between `k/t` and words without `k/t` are zero** (`sh/ch, q-, o-, -y, a_fam, ee`: `p = 27..298/300` ZL, `79..281/300` IT). The `k/t` wave does not affect the rest of the vocabulary.
  - **An unexpected finding in the same test:** purely on words **without `k/t`** a **second, entirely independent 1-line wave of the ending `-y`** runs in `BALNEO` and in the whole of B (`y_end(r)->y_end(r+1)` in `BALNEO`: **`+0.113`, `p = 2/300` ZL; `+0.096`, `p = 1/300` IT**; in `ALL_B`: **`+0.160`, `3/300` ZL; `+0.142`, `9/300` IT**), whereas the cross coupling `k/t <-> -y_nonkt` is zero (`p = 68..202/300`).

## Verdict
A medieval 68-cell syllabic/bigram codec on the `17 x 4` wheel is **not** in Currier B (it fails both model-free, with `4-5x` lower `MI68`, and in the fully calibrated `68/68` breaker). In `BALNEO` there run on 1-2 lines (on different words) **two mutually independent local signals** - the gallows `k/t` and the ending `-y` (on words without `k/t`) - not one common theme changing the whole vocabulary.
