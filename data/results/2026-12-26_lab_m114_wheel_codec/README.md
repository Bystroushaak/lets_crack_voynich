# M114: The wheel as a high-rate codec (~9-11 bits / 3-4 letters per word)

```toml
datum = "2026-12-26"
jmeno = "lab_m114_wheel_codec"
rodina = "astrolab_lab"
co = "The wheel as a high-rate codec: instead of 1-2 letters per word the wheel packs 3-4 letters (~9-11 b/w) directly into 3 slots or variable 1-4 morpheme pieces."
otazka = "Is Currier B written by a direct or line-rotating high-rate codec (17 morpheme pieces / 1 word = 1 word / 3 balanced slots = 3 letters per word) over LAT / ITA / GER?"
mira = "Model-free information profile (internal MI against seam MI in mbit, hapaxes, K4d, TTR1k) of B against 5 100 % RT codecs; then blind decipherment under probes.score() as b/w over the Null and over BaselineRuler."
nula = "NullChunk, Null3Slot and BaselineRuler of probes.score()."
kontrola = "5 of 5 Latin 100 % RT plants broken exactly: CHUNK17_STREAM 17/17 (EV_MDL 16.618 < Null 16.701), CHUNK17_WORDS 17/17 (dNull -1.869), CHUNK17_WHEEL 17/17 + (0,5,11,14) (dNull -2.978), 3SLOT_DIRECT 17/17/17 (51/51, EV_MDL 10.928 < Base 11.983, 67-clean 11.242 < 11.870), 3SLOT_WHEEL 17/17/17 + (0,7,4,15) (12.408 < Base 13.996, dNull -2.934)."
skript = "data/results/2026-12-26_lab_m114_wheel_codec/machine.py"
verdikt = "no"
vysledek = "In Currier B (ZL + IT + 67 clean lines, 30 sharp runs) everything failed hard: CHUNK17_STREAM +4.05..+6.12 b/w over NullChunk, CHUNK17_WORDS +5.31..+8.73, CHUNK17_WHEEL +3.98..+5.87 with all 6 shifts sh=(0,0,0,0), 3SLOT +3.09..+4.22 over Null3Slot; B has internal MI 4.5x stronger than the seam (932 vs 205 mbit, asymmetry 9.6x), which no plain stateless codec reproduces."
fakta = []
skripty = ["data/results/2026-12-26_lab_m114_wheel_codec/machine.py"]
soubory = ["data/results/2026-12-26_lab_m114_wheel_codec/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-26_m114_wheel_codec), author neon_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, `ZL` + `IT` + 67 clean lines `f66r`/`f85r1`)
**Hypothesis:** Instead of 1-2 letters per word (wasting ~70 % of the capacity of Currier B on homophones) the wheel packs a codec of 3-4 letters (~9-11 b/w) directly into 3 slots or variable 1-4 morpheme pieces.

## 1. Model-free information profile (Currier B vs 5 100 %-RT codecs)
- **Capacity match:** `CHUNK17` (`2.96-2.99` pieces/word -> `8.48-8.60 b/w`) and the balanced `3SLOT` (`8.29 b/w`) fit the width of 3 letters of Latin/German exactly (`8.64-8.81 b/w`).
- **Why every plain stateless codec fails at once:**
  - `CODEC_VAR14_CONT` (variable 1-4+ signs/word) hits the hapaxes (`65.5 %` vs B `68.4 %`) and brings down `K4d` (`+0.41` vs `+0.87`), but has `inMI == E->P` (`460` vs `471 mbit`), whereas **B has an internal `MI` 4.5x stronger than the seam (`932` vs `205 mbit`, asymmetry `9.6x`)**.
  - `CODEC_WORD1_1` (`1 word of the language -> 1 word of B`) destroys the one-directionality of the seam (`E->P/P->E = 0.8x` LAT, `2.1x` ITA/GER vs `9.3-10.0x` in B; LAT in addition has `17.0 b/w`).
  - `CODEC_3RING_POS` (3 positional rings `P|M|E`) hits `inMI` (`1 469` vs `1 557 mbit`), but collapses the hapaxes (`19.8 %`) and throws off `K4d` (`+5.86`).
  - `CODEC_SELFSYNC` (a space after final signs) hits the asymmetry (`5.9-10.0x`), but collapses `TTR1k` (`0.26-0.31` vs `0.50`).

## 2. Calibration (100 % RT) and blind decipherment under `probes.score()` (`LAT` / `ITA` / `GER`)
- **5 of 5 Latin 100 %-RT plants broken exactly at 100 %:**
  - `CHUNK17_STREAM`: `17/17` (`EV_MDL 16.618 < Null 16.701`) · `CHUNK17_WORDS`: `17/17` (`dNull -1.869`) · `CHUNK17_WHEEL`: `17/17 + (0,5,11,14)` (`dNull -2.978`).
  - `3SLOT_DIRECT`: `17/17/17` (`51/51`, `EV_MDL 10.928 < Base 11.983`, `67-clean 11.242 < 11.870`) · `3SLOT_WHEEL`: `17/17/17 + (0,7,4,15)` (`12.408 < Base 13.996`, `dNull -2.934`).
- **Currier B (`ZL` + `IT` + 67 clean lines, 30 sharp runs) - everything failed hard:**
  - `CHUNK17_STREAM`: `+4.05..+6.12 b/w` over `NullChunk` (`+8.36..+10.48` over `BaselineRuler`).
  - `CHUNK17_WORDS` (with `WordBoundaryLM` `#...#`): `+5.31..+8.73 b/w` over `NullChunk` (`+9.61..+13.09` over `BaselineRuler`).
  - `CHUNK17_WHEEL`: all 6 runs `sh=(0,0,0,0)`, `+3.98..+5.87 b/w` over `NullChunk`.
  - `3SLOT_DIRECT` & `3SLOT_WHEEL`: all 6 `WHEEL` runs `sh=(0,0,0,0)`, `+3.09..+4.22 b/w` over `Null3Slot` (`+5.31..+6.44` over `BaselineRuler`; on 67 lines `+3.34..+4.84` over `Null3Slot`).

## Verdict
Direct and line-rotating high-rate codecs (`17` morpheme pieces / `1` word = `1` word / `3` balanced slots `S1|S2|S3` = `3` letters/word) are **not** in Currier B (`LAT/ITA/GER`, `ZL+IT`). A geometric codec would have to carry a state/grammatical compression that creates `932 mbit` of bonds inside a word and damps the transfer across the space to `205 mbit` while keeping `68 %` hapaxes.
