# M58: Cardan grille (Rugg 2004) vs 8 hard fingerprints of Currier B and a microscopic dissection of `NEW_CORE_M`

```toml
datum = "2026-12-24"
jmeno = "lab_m58_cardan_grille_and_new_cores"
rodina = "astrolab_lab"
co = "Three reversible Cardan grille machines (RUGG_3HOLE, GRILLE_ROT4, GRILLE_WALK) over the authentic ODD 2D table P|M|E, plus a full decomposition of all 3 324 (ZL) / 3 246 (IT) Currier B hapaxes, including NEW_CORE_M."
otazka = "Does any variant of the 2D Cardan grille (Rugg 2004) reproduce the 8 hard fingerprints of Currier B, and what are the hapaxes of Currier B made of?"
mira = "8 hard fingerprints on ZL and IT (TTR / Hap%, E->P vs P->E, E->M|P, SH->q, P=3 / P=4 same-phase pair, sE1 / sM1 / sM2) and the share of each hapax class (GLUED_2, KNOWN_PME, GLUED_3WORDS, EDIT1_OF_KNOWN_M, PF_OF_KNOWN_M, RARE_OR_UNCERTAIN_CHAR, TRUE_ALIEN_CORE)."
nula = "The author gives no separate null; the comparison is against Currier B ZL / IT itself."
kontrola = "All three machines 100 % round-trip on 2 449/2 449 lines over the authentic ODD 2D table P|M|E; the author states no separate 0-plaintext control."
skript = "data/results/2026-12-24_lab_m58_cardan_grille_and_new_cores/machine.py"
verdikt = "no"
vysledek = "The Cardan grille fell on 7 of 8 hard fingerprints (E->P vs P->E +152 vs +152, +145 vs +141, +74 vs +79 against +134 vs +8 on Currier B; SH->q +26.5 pp absent); only 185 (0.80 % of tokens) ZL / 228 (1.00 %) IT hapaxes are TRUE_ALIEN_CORE."
fakta = []
skripty = ["data/results/2026-12-24_lab_m58_cardan_grille_and_new_cores/machine.py"]
soubory = ["data/results/2026-12-24_lab_m58_cardan_grille_and_new_cores/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m58_cardan_grille_and_new_cores, lab code M58), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Machines (`100 %` RT on `2 449/2 449` lines over the authentic `ODD` 2D table `P|M|E`):** `RUGG_3HOLE` (3-window mask), `GRILLE_ROT4` (4-window rotating mask), `GRILLE_WALK` (2D local walk over the sorted table).

## Verdict 1 — the Cardan grille (Rugg 2004) FELL on 7 of 8 hard fingerprints (`ZL` & `IT`)
| Model | `TTR` / `Hap%` | `E→P` vs `P→E` | `E→M\|P` | `SH→q` | `P=3 / P=4` | `sE1 / sM1 / sM2` |
|---|---|---|---|---|---|---|
| `RUGG_3HOLE` | 0.213 / 0.0 % | **+152 vs +152** (sym!) | +268.5 | +2.6 pp | **+29.4** / +5.1 | +0.72 / +0.90 / -0.57 |
| `GRILLE_ROT4` | 0.226 / 0.0 % | **+145 vs +141** (sym!) | +240.0 | -1.7 pp | +7.4 / **+39.1** | -0.47 / -0.53 / +0.96 |
| `GRILLE_WALK` | 0.230 / 0.0 % | **+74 vs +79** (sym!) | +251.8 | +1.1 pp | +0.4 / +0.7 | **+15.66** / -0.19 / -0.55 |
| **Currier B ZL / IT** | **0.48 / 68 %** | **+134 vs +8 (17× FWD!)** | **+20–24** | **+26.1–26.5 pp** | **+0.6..+1.2** | **+1.2 / +0.6 / +1.25** |

No variant of the 2D Cardan grille produces the **17× forward asymmetry of the `E→P` seam (`+134 vs +8 mbit`)**, the **`SH → q` (`+26.5 p. b.`)** ladder, `Hapax = 68 %`, or the anti-phase `sE1/sM1/sM2`, and the fixed masks moreover blow up on `SamePhasePair(P=3,4)` (`+29..+39 p. b.`).

## Verdict 2 — full decomposition of all `3 324` (`ZL`) / `3 246` (`IT`) hapaxes of Currier B (`99.2 %` of words come from the closed skeleton!)
- `GLUED_2`: **`60.5 %` ZL / `56.3 %` IT**; `KNOWN_PME`: **`12.3 / 15.7 %`**; `GLUED_3WORDS`: **`6.7 / 4.2 %`**;
- `EDIT1_OF_KNOWN_M` (`edit_dist = 1` from a known core `M`, of which **`63 %` on the same folio** `191/302` ZL, `209/361` IT!): **`9.1 / 11.1 %`**;
- `PF_OF_KNOWN_M` (`p/f` variant of a known core): **`2.9 / 4.4 %`**; `RARE_OR_UNCERTAIN_CHAR`: **`2.4 / 0.7 %`**;
- **`TRUE_ALIEN_CORE` (the remainder):** only **`185` words ZL (`0.80 %` of tokens) / `228` IT (`1.00 %` of tokens)** — of which more than half (`94/185` ZL, `127/228` IT) on `FIRST_LINE` (`p/f` compounds like `pcheoepchy`, `cphhofy`), and in the whole `14 343`-word interior `BODY_INT` only **`59` words (`0.41 %`)** remain (mostly long compounds or extra `e/i`: `kedaiiin`, `chckheody`, `okechoked`).

## Forced condition going forward
In Currier B there is no hidden open lexicon of hapaxes (`99.2 %` of tokens lie in the closed set `P, M, E` + compounds of 2–3 words + 1-character mutations of the same folio), and at the same time Currier B is NOT the classical Rugg 2D Cardan grille either (which fails on the 17× forward asymmetry of the `E→P` seam and the `+26.5 p. b.` jump of `SH→q`). The real mechanism is a **strictly forward 1-step compositional process (`P|M|E`) with a 2-word local memory and gluing**.
