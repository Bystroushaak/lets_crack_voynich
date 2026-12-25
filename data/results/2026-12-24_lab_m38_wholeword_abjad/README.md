# M38: Whole-word compositional, proclitic and abjad codecs (1 cleartext word = 1 word B) vs Currier B

```toml
datum = "2026-12-24"
jmeno = "lab_m38_wholeword_abjad"
rodina = "astrolab_lab"
co = "Four reversible whole-word machines (W1_LAT_MORPH, W2_LAT_PROC_4Q, W3_HEB_ABJAD_4Q, W4_ITA_PROC_4Q) over three genre-matched corpora of 24 000 words each (LAT_MED, ITA_MED, HEB_AST), with proclitics moved into the prefix P and 4Q B1 homophony."
otazka = "Can the whole class '1 word of a natural language = 1 word B' reproduce Currier B, even with proclitics and 4-quarter homophony?"
mira = "I(M;E), dF5_tok, dF5_typ, AA_c (dAA) and L1 / L2 / L3 / L4 in pp, on [COL] 5 000-word windows against SHUF."
nula = "Random shuffle (SHUF) of the same 5 000-word window."
kontrola = "Calibration SHUF_W2_NULL: E->M|fP = -3.1 (38/40), dF5_typ = +0.10 pp, dAA_c = +0.13 pp, lags = [-0.05..+0.01]; the null stays at zero."
skript = "data/results/2026-12-24_lab_m38_wholeword_abjad/machine.py"
verdikt = "no"
vysledek = "Currier B has dF5_typ +0.16 / -0.27 pp and I(M;E) 0.85 against dF5_typ +4.5 to +10.4 pp and I(M;E) 0.12-0.45 in all whole-word models; AA_c is 3.76 % (+1.60) ZL / 3.66 % (+1.59) IT in B and 0.02-0.72 % in the models."
fakta = []
skripty = ["data/results/2026-12-24_lab_m38_wholeword_abjad/machine.py"]
soubory = ["data/results/2026-12-24_lab_m38_wholeword_abjad/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m38_wholeword_abjad, lab code M38), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Corpora (authentic genres corresponding to Currier B, 24 000 words / 26 folios each):**
  - `LAT_MED`: *Circa Instans* (`Egerton 747`) + *Trotula* + *De Balneis* (Viterbo)
  - `ITA_MED`: Crescenzi (herbs) + *Bagni di Pozzuoli* (15th-century baths)
  - `HEB_AST`: Maimonides *Mishneh Torah* (astronomy - a natural consonantal abjad)
- **4 reversible machines (`assert read(write(line)) == line`, 100 % PASS on 4 × 2 666 lines):**
  - `W1_LAT_MORPH` (16 Lat. endings → `E`, stem → `M`, 1-step seam → `P`),
  - `W2_LAT_PROC_4Q` (15 Lat. proclitics *et/in/de/ad/cum...* glued into `P` + 4Q `B1` homophony with `B3` inertia),
  - `W3_HEB_ABJAD_4Q` (Hebrew proclitics `והבלכמש` → `P`, root → `M` + 4Q `B1`, suffixes → `E`),
  - `W4_ITA_PROC_4Q` (15 Ital. proclitics *e/di/in/a/la/il...* → `P` + 4Q `B1`).
- **Calibration (`SHUF_W2_NULL`):** `E→M|fP = -3.1` (`38/40`), `dF5_typ = +0.10 pp`, `dAA_c = +0.13 pp`, `lags = [-0.05..+0.01]`.

## Verdict - THE WHOLE CLASS "1 word of a natural language = 1 word B" FAILED on 3 languages, even with proclitics and 4Q homophony
| Corpus (`[COL]`, 5 000w vs `SHUF`) | `I(M;E)` | `dF5_tok` | `dF5_typ` | `AA_c (dAA)` | `L1 / L2 / L3 / L4` (pp) |
|---|---|---|---|---|---|
| **Currier B ZL / IT** | **0.85 / 0.85** | **+2.18 / +1.99** | **+0.16 / -0.27** | **3.76% (+1.60) / 3.66% (+1.59)** | **+1.24 / +1.34 / +0.81 / +0.77** |
| Anchors `f66r` / `f85r1` (`329/318w`) | - | - | +2.2 / -0.5 | 2.74% (+1.85) / 2.52% (+0.98) | - |
| `RAW_LAT / ITA / HEB` | 0.45 / 0.26 / 0.19 | +14.2 / +13.8 / +21.8 | **+6.8 / +5.9 / +9.7** | 0.02-0.44% (-0.85..+0.06) | L1: -0.83 / -1.16 / -0.03 |
| `W1_LAT_MORPH` | 0.45 | +14.4 | **+6.9** | 0.04% (-0.85) | -0.83 / +0.81 / +0.22 / +0.81 |
| `W2_LAT_PROC_4Q` (proclitics + 4Q) | 0.17 | +14.1 | **+6.1** | 0.14% (-0.04) | -0.04 / +0.65 / +0.40 / +0.37 |
| `W3_HEB_ABJAD_4Q` (abjad + 4Q) | 0.13 | +22.4 | **+10.4** | 0.72% (+0.23) | +0.07 / +0.86 / +1.17 / +0.98 |
| `W4_ITA_PROC_4Q` (Ital. + 4Q) | 0.12 | +11.5 | **+4.5** | 0.12% (-0.16) | -0.12 / +0.33 / +0.31 / +0.44 |

1. **An insurmountable `F5` signature of natural language:** not even moving the 15 most frequent function words into the prefix `P` + 4-quarter homophony `B1` eliminates the repetition of different neighbouring pairs (`dF5_tok = +11.5..+22.4 pp`, `dF5_typ = +4.5..+10.4 pp`), whereas **Currier B has `dF5_typ = 0.0 pp` (`+0.16 / -0.27`)**.
2. **Opposite sign on `L1` (`AA_c`) and `I(M;E)`:** all whole-word models have `L1 ≤ 0` (`-1.16..+0.07`) and `I(M;E)` 2-7× lower (`0.12-0.45` vs `0.85` in B).

## Forced condition onward
Together with `M30`, `M31` and `M33` the whole stateless/homophonic granularity scale is closed (1 letter, 2-3 letters, 1 syllable, 1 whole word incl. proclitics and abjad). If there is natural language in Currier B, neighbouring words **must not** have a fixed (nor `B1`-homophonic) image - there must be either **(a) 1-step context switching of the code driven by the visible previous word (`w_t` / `E_t` / bench switches the table/wheel for `w_{t+1}` → no cumulative state beyond `lag 1`, but it drives `dF5_typ` to zero)**, or **(b) 2D/transposition reading**, or **(c) a non-sentence/table generator**.
