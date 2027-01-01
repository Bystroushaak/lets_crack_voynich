# Word-by-word encoders on the wheel (stem+ending and 3-character abbreviations) over 15th-century Latin

```toml
date = "2026-12-30"
name = "lab_word_stem_end_wheel"
family = "astrolab_lab"
what = "A check of the cell word-by-word-stem-end-and-3c-abbrev-wheel (proposed for exclusion): five hand-built encoders on the wheel over authentic 15th-century Latin (latin_herbarium_egerton747, latin_trotula, latin_viterbo_de_balneis; 84,454 words), where the Voynich space equals a real space of the plaintext."
question = "Since the spaces of Currier B do not cut a continuous stream of letters under a 1-/2-pin or in-word rotor (two_pin, inword_rotor), does the opposite branch work: word-by-word encoders (fixed STATELESS, key per folio PER_FOLIO_KEY, 4 quarters from the end of the previous word Q4_END_SWITCH, lossy 3-character abbreviations with and without a key ABBREV_3C_KEY, ABBREV_3C_STATIC)?"
measure = "Six walls of Currier B (ZL & IT): TTR1k, Hapax, H(W), R3 bg, XFolComp z (2-opt degree-preserving rewiring inside a leaf), ParaBurst and InflBurst (80x shuffle of words inside the same leaf)."
null = "SEAM_ONLY (0-PT null) and the exact geometry of folios/paragraphs/lines of Currier B."
control = "The three lossless encoders (STATELESS, PER_FOLIO_KEY, Q4_END_SWITCH) round-trip 200/200."
script = "data/results/2026-12-30_lab_word_stem_end_wheel/machine.py"
verdict = "no"
result = "All five word-by-word encoders fall into a two-sided trap: the lossless variants and the lossy abbreviation with a key per folio blow up TTR1k (0.67-0.76 vs B 0.49), entropy (11.2-12.6 vs 9.8), XFolComp (+6.2..+9.3 sigma vs +2.1) and ParaBurst (1.34-1.52x vs 1.20x) together; the lossy abbreviation without a key hits ParaBurst (1.20x) but collapses TTR1k (0.371) and hapaxes (18.9% vs 67.9%); the cell is proposed for exclusion."
facts = []
scripts = ["data/results/2026-12-30_lab_word_stem_end_wheel/machine.py"]
files = ["data/results/2026-12-30_lab_word_stem_end_wheel/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-30_word_stem_end_wheel), author neon_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** word-by-word-stem-end-and-3c-abbrev-wheel - proposed for exclusion (`f66r.51`, `f66r.54`, `f85r1.3`, `f85r1.5`)

**Question.** Since the spaces of Currier B do not cut a continuous stream of letters under a 1-/2-pin or in-word rotor (`two_pin`, `inword_rotor`), we try the opposite branch: **the Voynich space = a real space of the plaintext**. Over authentic 15th-century texts (`latin_herbarium_egerton747`, `latin_trotula`, `latin_viterbo_de_balneis`; 84,454 words) we build five hand-made encoders on the wheel (`200/200` RT for all 3 lossless) against 6 walls of Currier B (`ZL` & `IT`): fixed (`STATELESS`), a key per folio (`PER_FOLIO_KEY`), 4 quarters from the end of the previous word (`Q4_END_SWITCH`) and lossy 3-character abbreviations with/without a key (`ABBREV_3C_KEY`, `ABBREV_3C_STATIC`).

**Numbers (exact geometry of folios/paragraphs/lines of Currier B; `XFolComp`: 2-opt degree-preserving rewiring inside a leaf; `ParaBurst` / `InflBurst`: 80x shuffling of words inside the same leaf):**

| Corpus / machine | `TTR1k` | `Hapax` | `H(W)` | `R3` bg | `XFolComp` z | `ParaBurst` (z) | `InflBurst` (z) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`REAL CURRIER B ZL`** | **`0.493`** | **`67.9 %`** | **`9.79`** | **`+7.00 pp`** | **`+2.1`** | **`1.20x` (`+7.3`)** | **`1.10x` (`+3.9`)** |
| **`REAL CURRIER B IT`** | **`0.502`** | **`67.1 %`** | **`9.85`** | **`+6.75 pp`** | **`+2.1`** | **`1.20x` (`+7.6`)** | **`1.09x` (`+3.4`)** |
| `SEAM_ONLY` (0-PT null) | `0.517` | `39.7 %` | `9.62` | `+7.11 pp` | `+1.5` | `1.05x` (`+1.6`) | `0.98x` (`-0.7`) |
| `WORD_STATELESS` (200/200) | `0.669` | `67.1 %` | `11.21` | `+8.74 pp` | **`+8.8`** | **`1.52x` (`+16.2`)** | **`1.24x` (`+6.6`)** |
| `WORD_PER_FOLIO_KEY` (200/200) | **`0.757`** | `74.2 %` | **`12.58`** | `+1.86 pp` | **`+6.2`** | **`1.36x` (`+16.1`)** | **`1.20x` (`+6.2`)** |
| `WORD_Q4_END_SWITCH` (200/200) | **`0.738`** | `71.1 %` | **`11.81`** | `+7.04 pp` | **`+9.3`** | **`1.51x` (`+12.6`)** | `1.11x` (`+3.0`) |
| `WORD_ABBREV_3C_KEY` (lossy) | **`0.708`** | `53.2 %` | **`12.36`** | `+3.20 pp` | **`+7.5`** | **`1.34x` (`+18.4`)** | `1.04x` (`+2.6`) |
| `WORD_ABBREV_3C_STATIC` (lossy) | **`0.371`** | **`18.9 %`** | **`8.49`** | `+10.19 pp` | `+3.1` | `1.20x` (`+9.8`) | `1.01x` (`+0.5`) |

**Conclusion and forced condition.** All five word-by-word encoders fall into a two-sided trap: (1) the lossless variants and even the lossy abbreviation with a key per folio blow up simultaneously in `TTR1k` (`0.67-0.76` vs B `0.49`), entropy (`11.2-12.6` vs `9.8`), `XFolComp` (`+6.2..+9.3σ` vs `+2.1`) and the within-folio `ParaBurst` (`1.34-1.52x`, `+13..+18σ` vs `1.20x`) - even a key per folio does not mask the thematic clustering inside a paragraph, and moreover it destroys the `R3` bigrams (`+1.86 pp` vs `+7.0`); (2) the lossy 3-character abbreviation without a key does hit `ParaBurst` (`1.20x`) but collapses in `TTR1k` (`0.371`) and hapaxes (`18.9 %` vs `67.9 %`). **Further narrowing:** the only lossy abbreviation model that could hit both edges must connect the abbreviation with gluing of 2 short strokes/particles (or switch between rings on the fly at an unwritten sign/bench).
