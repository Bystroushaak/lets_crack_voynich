# M30: 3×3 cross-space flow `P|M|E` - reversible digram and 3-beak machines on Latin (`folded17`) vs Currier B

```toml
datum = "2026-12-24"
jmeno = "lab_m30_pme_digram_vs_beaks"
rodina = "astrolab_lab"
co = "Three strictly reversible machines writing Latin (`folded17`) as P|M|E words, a 2-character digram forward, a 2-character digram reversed and a 3-beak 4x17 machine, compared with Currier B."
otazka = "Can a fixed mapping of consecutive Latin characters into the (M, E) of neighbouring words reproduce the 3x3 cross-space transfer of Currier B?"
mira = "Blind ODD -> EVEN gain and 100x within-folio shuffle excess of the 3x3 transfers between P, M and E of neighbouring words in mbit per word, plus TTR1k as the openness of the vocabulary."
nula = "100x within-folio shuffle excess of mutual information, and the blind ODD -> EVEN gain."
kontrola = "The three machines are checked by 100 % round-trip (`assert read(write(x)) == x`); RESULT.md states no other control."
skript = "data/results/2026-12-24_lab_m30_pme_digram_vs_beaks/machine.py"
verdikt = "no"
vysledek = "Every planted machine leaves +340 to +465 mbit of bigram transfer against +14 to +21 mbit in Currier B (blind M->M -40 / -46 mbit) and TTR1k 0.041 / 0.246 against 0.50."
fakta = []
skripty = ["data/results/2026-12-24_lab_m30_pme_digram_vs_beaks/machine.py"]
soubory = ["data/results/2026-12-24_lab_m30_pme_digram_vs_beaks/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m30_pme_digram_vs_beaks, lab code M30), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchors & corpora:** `folded17.plain("latin", 24000)` (medieval 17-character Latin) vs Currier B ZL (`23,145` words) and IT (`22,781` words).
- **Three strictly reversible machines (100 % round-trip `assert read(write(x)) == x`):**
  - `M30A_DigramME`: 2 consecutive Latin characters `(c1, c2) -> P(seam) + M(c1) + E(c2)` (24k characters -> 12k words).
  - `M30B_DigramRev`: reversed order `(c1, c2) -> P(seam) + M(c2) + E(c1)`.
  - `M30C_ThreeBeak4x17` (direction #3 `BRIEF`): a 4×17 wheel, 1 beak per character `c`, transcription `+17/+34/+51` (`P, M, E`), a quarter of `q` chosen by the visible seam.

## Comparison of the 3×3 cross-space transfer (`ODD -> EVEN` / 100× within-folio shuffle excess, mbit/word)
| Corpus / Machine | `TTR1k` | `E_t->P_{t+1}` | `E_t->M_{t+1} \| P` | `M_t->E_{t+1}` | `M_t->M_{t+1}` | `E_t->E_{t+1}` |
|---|---|---|---|---|---|---|
| `PLANT M30A` (digram `M+E`) | 0.246 | +488 | **+412** (0/100) | +53 | +166 | +171 |
| `PLANT M30B` (reversed `E+M`) | 0.244 | +429 | +51 | **+436** (0/100) | +171 | +166 |
| `PLANT M30C` (3-beak 4×17) | **0.041** | +491 | +340 | +500 | **+465** (0/100) | +449 |
| **Currier B (ZL)** | **0.495** | +192 | **+19.5** (blind +9.2) | **+16.2** (blind −0.4) | +49.8 (blind **−39.9**) | +42.7 (blind +36.4) |
| **Currier B (IT)** | **0.502** | +184 | **+20.8** (blind +5.4) | **+13.7** (blind −9.3) | +49.2 (blind **−46.1**) | +40.3 (blind +34.7) |

## Verdict and new forced condition going forward
1. **REFUTED - a fixed 2-character digram `(c1, c2) -> (M, E)` (forward and reversed) and a 1-character 3-beak 4×17 machine (`BRIEF #3`):**
   - Every fixed mapping of consecutive Latin characters into `(M, E)` of neighbouring words leaves **20× larger bigram transfer (`+340 to +465 mbit`)** than Currier B has (`+14 to +21 mbit`, blindly `M->M = −40/−46 mbit`, `M->E = 0/−9 mbit`), and in addition does not reach the openness of the vocabulary (`TTR1k = 0.041` / `0.246` vs `0.50`).
2. **Forced condition going forward:** If natural language lies under Currier B, neighbouring `(M, E)` **cannot** be fixedly coded consecutive characters of the same order without strong dispersion/shuffling (either homophonic/ambiguous choice or encryption over longer units / rearrangement). At the same time, the only sharp positive blind transfer in Currier B besides `->P_{t+1}` remains **`E_t -> E_{t+1}` (`+36.4 / +34.7 mbit` blindly ODD→EVEN)**!
