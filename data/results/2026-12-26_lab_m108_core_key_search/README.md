# M108: Blind attack on a 17-letter key over the 17 classes of the core `CORE17` under the ruler `probes.score`

```toml
datum = "2026-12-26"
jmeno = "lab_m108_core_key_search"
rodina = "astrolab_lab"
co = "Blind attack on a 17-letter key over the 17 classes of the core CORE17 (fixed physical 17-class projection of the core M, 100 % coverage of B, frequencies 1.8-14.4 %) under the ruler probes.score."
otazka = "Is 17-letter Latin (1 letter per word) carried in the natural 17 classes of the core M?"
mira = "MDL and entropy per letter on EVEN (ODD -> EVEN) and on the 67 clean lines (f66r, f85r1), as a difference against Core17Null (DeltaNullC17) and against BaselineRulerModel."
nula = "Core17Null and the strong BaselineRulerModel (0 key); direct transfer f85r1 (35) -> f66r (32) with random keys (6.56-6.81, min 5.70)."
kontrola = "Blind solver SA + 2-opt that does not know the key, 4x 100 % RT planted Latin in the open vocabulary of B: it broke all 4 ciphers exactly 17/17, pulled the plaintext entropy to 3.280 b/letter (real Latin 3.295) and beat Core17Null (-0.47 to -0.79 b/w on EVEN, -0.26 to -0.61 b/w on 67 lines) and BaselineRulerModel (-0.07 to -0.29 b/w in 3/4 models)."
skript = "data/results/2026-12-26_lab_m108_core_key_search/machine.py"
verdikt = "no"
vysledek = "Failed cleanly on ZL, IT and f85r1 -> f66r: 17-letter Latin is not carried in the 17 classes of the core CORE17 - not directly, not as a difference on a rotating ring, not by a 4-quarter seam switch, not by an accumulating line automaton with reset (M_AUTOSHIFT); the optimal shifts fell to (0,0,0,0), ZL gives DeltaNullC17 +1.56 to +2.37 on EVEN."
fakta = []
skripty = ["data/results/2026-12-26_lab_m108_core_key_search/machine.py"]
soubory = ["data/results/2026-12-26_lab_m108_core_key_search/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-26_m108_core_key_search), author neon_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor and models:** clean prose of Currier B (`P*`, `ZL` + `IT`) + 67 clean lines (`f66r`, `f85r1`). A fixed physical 17-class projection of the core `M` (`CORE17`, 100 % coverage of B, frequencies `1.8-14.4 %`). Four 100 % RT models with a small key (`48.3-60.6 b`, reset at the start of a line): `M_DIRECT`, `M_DIFF_RING` (difference on the 17-ring), `M_SEAM_SWITCH` (the 4-quarter seam `E_{t-1}` shifts the ring), `M_AUTOSHIFT` (accumulated line automaton - the corrected version of `SC2B_10FSM_17` from M93).
- **Calibration (blind solver SA + 2-opt, does not know the key, 4x 100 % RT planted Latin in the open vocabulary of B):** the solver **broke all 4 ciphers exactly `17/17`**, pulled the plaintext entropy to `3.280 b/letter` (real Latin `3.295`) and beat both `Core17Null` (`-0.47` to `-0.79 b/w` on `EVEN`, `-0.26` to `-0.61 b/w` already on 67 lines) and the strong `BaselineRulerModel` (`-0.07` to `-0.29 b/w` in 3/4 models).

| Run (`ODD -> EVEN` & 67 clean lines) | Key / `sh` | `latH` (`EVEN` / `67`) | `EVEN` MDL | `DeltaNullC17` | `67-CLN` `DeltaNullC17` |
|---|---|---:|---:|---:|---:|
| `PLANT M_DIRECT` / `DIFF_RING` | **`17/17`** / **`17/17`** | `3.28` / `3.61` | `10.86 / 11.23` | **`-0.58 / -0.47`** | **`-0.44 / -0.26`** |
| `PLANT M_SEAM_SWITCH` / `AUTOSHIFT` | **`17/17`** / **`17/17`** | `3.28` / `3.28` | `10.42 / 10.85` | **`-0.73 / -0.79`** | **`-0.53 / -0.61`** |
| `ZL` `Baseline` / `Core17Null` (0 key) | - | - | `11.24 / 13.21` | `0.00` | `0.00` |
| **`ZL` `M_DIRECT` / `M_DIFF_RING`** | `sh=(0,0,0,0)` | `5.42 / 6.23` | `14.76 / 15.58` | `+1.56 / +2.37` | `+1.66 / +2.30` |
| **`ZL` `M_SEAM_SWITCH` / `M_AUTOSHIFT`** | `sh=(0,0,0,0)` | `5.42 / 5.44` | `14.77 / 14.79` | `+1.56 / +1.58` | `+1.66 / +1.67` |
| **`IT` all 4 models** | `sh=(0,0,0,0)` | `5.39-6.16` | `14.80-15.57` | `+1.52..+2.29` | `+1.44..+2.51` |
| Direct transfer `f85r1 (35) -> f66r (32)` | all 4 | `6.14-6.51` | - | (random key `6.56-6.81`, min `5.70`) | - |

## Verdict
1. **FAILED (cleanly on `ZL`, `IT` and `f85r1 -> f66r`):** 17-letter Latin (1 letter per word) is NOT carried in the natural 17 classes of the core `M` (`CORE17`) - not directly, not as a difference on a rotating ring, not by switching with the 4-quarter seam, not by an accumulated line automaton with reset (`M_AUTOSHIFT`). Example `f66r.50`: `ofcccaccu`, `stiaabuaf`, `lpfffrffa`, `nlgggtgga`; the optimal shifts fell to `(0,0,0,0)`.
2. **Limits:** holds for the physical division `CORE17` and 15th-century 17-letter Latin. Open remains another projection of the word (e.g. another decomposition `(M, E)` or the choice of word/copy as in `task-29`) or a non-Latin language model.
