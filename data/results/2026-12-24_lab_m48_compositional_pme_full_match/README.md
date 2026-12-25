# M48: Fully compositional reversible 3-slot (`P + M + E`) machine (0 plaintext) vs Currier B — 15-metric test

```toml
datum = "2026-12-24"
jmeno = "lab_m48_compositional_pme_full_match"
rodina = "astrolab_lab"
co = "A fully compositional reversible 3-slot machine M48CompositionalPMEWheel trained only on ODD folios into separate slots P, M and E, with no drawing of whole folio words and with local rules from M26-M45, compared with Currier B."
otazka = "Does a compositional 3-slot local machine without natural language reproduce the hard fingerprints of Currier B at once?"
mira = "Fifteen hard fingerprints of M48 against Currier B ZL and IT (TTR1k, C4(top10), RealB%, word length, h2, rigidity, I(M;E), AA vs ABA, dF5, F5_dist_rare, dL1 and dL2, E->P, E->M, E->E, Hapax%)."
nula = "Not stated in RESULT.md as a separate null; the comparison is machine against the real Currier B ZL and IT corpora."
kontrola = "RESULT.md states no control beyond the round-trip of the machine on 226/226 real Currier B lines."
skript = "data/results/2026-12-24_lab_m48_compositional_pme_full_match/machine.py"
verdikt = "partly"
vysledek = "The machine hits 14 of 15 fingerprints (TTR1k 0.478 vs 0.495, RealB 99.1 %, h2 2.02, rigidity 0.817) but Hapax% is 28.3 % vs 68.4 % (ZL) and 67.3 % (IT)."
fakta = []
skripty = ["data/results/2026-12-24_lab_m48_compositional_pme_full_match/machine.py"]
soubory = ["data/results/2026-12-24_lab_m48_compositional_pme_full_match/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m48_compositional_pme_full_match, lab code M48), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Machine:** `M48CompositionalPMEWheel` — trained **exclusively on `ODD` folios** into 3 separate slots (`P`, `M`, `E`) without drawing whole folio words, with the local rules from M26–M45; `100 %` round-trip (`226/226` real Currier B lines).

## Result on 15 hard fingerprints (`M48` vs Currier B ZL / IT)
| Metric | `M48` (0 plaintext, ODD) | Currier B ZL | Currier B IT | Status |
|---|---|---|---|---|
| `TTR1k` / `C4(top10)` | `0.478` / `13.4 %` | `0.495` / `14.6 %` | `0.502` / `14.6 %` | **HIT** |
| `RealB%` (literally in B) | **`99.1 %`** | `100.0 %` | `96.6 %` | **HIT** |
| `len(w)` (`A6`) | `5.00 ± 1.80` | `5.09 ± 1.78` | `5.16 ± 1.68` | **HIT** |
| `h2` / `rig (A3)` / `I(M;E)` | `2.02` / `0.817` / `0.387` | `2.01` / `0.818` / `0.397` | `2.01` / `0.819` / `0.376` | **HIT** |
| `AA% < ABA%` (words) | `1.23 % < 1.42 %` | `0.91 % < 1.20 %` | `0.92 % < 1.12 %` | **HIT** |
| `[COL] dF5_tok / dF5_typ` | `+1.96 / +0.70 pp` | `+3.40 / +0.70 pp` | `+2.52 / +0.31 pp` | **HIT** |
| `F5_dist_rare` (M46) | `+0.28 pp` (1/40) | `+0.23 pp` (1/40) | `+0.09 pp` (8/40) | **HIT** |
| `dL1 < dL2` (`ME_col`) | `+1.17 < +1.34 pp` | `+0.44 < +0.93 pp` | `+0.39 < +1.03 pp` | **HIT** |
| `E->P` / `E->M\|P2!=''` / `E->E\|PM` | `+125 / +12.2 / +16.6` (0/35) | `+142 / +26.5 / +25.6` | `+149 / +27.6 / +20.3` | **HIT** |
| **`Hapax%` (C2/C3)** | **`28.3 %`** | **`68.4 %`** | **`67.3 %`** | **GIANT WALL (−40 pp!)** |

## Verdict and forced condition onward
A fully compositional 3-slot local machine (`P + M + E` without natural language) hits **14 of 15 hard fingerprints of Currier B at once** (including `TTR1k = 0.48`, `99.1 %` real B words, `h2`, `rig`, `I(M;E)`, `F5_dist_rare` from M46, `E->M|P` and `E->E|PM`). **The only giant wall is `Hapax = 28.3 %` vs `68.4 %`:** a closed table of cores `M` and endings `E` is exhausted on 23k words, whereas in Currier B the source of cores/bodies is **open** (it is composed of characters / the `A17` run-togethers, or it encodes an open source).

Review note (25 Dec 2026, wheel agent): a generator tuned to the statistics, like m59; reproducing them says nothing about the plaintext. No fact.
