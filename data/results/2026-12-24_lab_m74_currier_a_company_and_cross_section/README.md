# M74: Currier A Company of Rare Words (`task-10`), Currier A Turing Sync (`K3+STEP4`), and Cross-Section Herbal <-> Stars

```toml
datum = "2026-12-24"
jmeno = "lab_m74_currier_a_company_and_cross_section"
rodina = "astrolab_lab"
co = "Company of rare words and K3+STEP4 Turing sync-run on Currier A, plus co-occurrence of rare word pairs between Herbal folios (f1..f66) and the Q20 Stars paragraphs (f103..f116)."
otazka = "Does Currier A show topic-driven rare-word co-occurrence across bifolios, any two-speed autokey synchronization, or shared rare pairs between Herbal folios and Stars paragraphs beyond within-bifolio rewiring?"
mira = "z of observed against rewired-null co-occurrence counts (full word, [COL] body, merged-bench M), K3 with STEP4, and cross-section pair co-occurrence z."
nula = "Rewiring within Quire (60 permutations) for Part 1 and within Stars bifolios (80 permutations) for Part 3."
kontrola = "PLANT_LATIN_A (1:1 and 1:3 codebook, 100% RT on 11231 Latin tokens) is run as a planted control and gives full word z +9.60 and +3.01, so the probe sees a planted signal."
skript = "data/results/2026-12-24_lab_m74_currier_a_company_and_cross_section/machine.py"
verdikt = "no"
vysledek = "Currier A [COL] body z is +0.27 (ZL) and -0.55 (IT) against +9.60 full word on PLANT_LATIN_A, K3_rare is 0/15 and 0/14 with STEP4 0/0, and the Herbal to Stars cross-section is null (z +0.20 to +1.25 ZL, +0.45 to +1.68 IT)."
fakta = ["I683"]
skripty = ["data/results/2026-12-24_lab_m74_currier_a_company_and_cross_section/machine.py"]
soubory = ["data/results/2026-12-24_lab_m74_currier_a_company_and_cross_section/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m74_currier_a_company_and_cross_section, lab code M74), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Question
1. Does **Currier A** (114 pages, mostly Herbal) show topic-driven co-occurrence of rare words across different bifolios (`task-10`, order-free, BODY lines only), where Currier B was null (`z=+0.3/+0.1`)?
2. Does Currier A show any two-speed autokey synchronization (`K3` + `STEP4`)?
3. **Cross-section hypothesis:** Do pairs of rare words/cores appearing together on the same Herbal folio (`f1..f66`) also co-occur inside the same `Q20` Stars/Recipes paragraph (`f103..f116`) more often than expected under within-bifolio rewiring?

## Results
### Part 1 — Company of Rare Words on Currier A (BODY only, diff bifolios, rewired within Quire, 60 perms)
| Corpus | Full word `z` (`obs / null`) | `[COL]` body `z` | Merged-bench `M` `z` (`n_rare`) |
|---|---|---|---|
| `PLANT_LATIN_A` (1:1 codebook, 100% RT) | **`+9.60`** (`2851 / 2204.2`) | `+1.07` | `+1.81` (`506`) |
| `PLANT_LATIN_A` (1:3 homophonic, 100% RT) | **`+3.01`** (`1057 / 932.5`) | `+1.88` | `-1.71` (`567`) |
| **`CURRIER_A_ZL`** | `+1.49` (`15400 / 14867.2`) | **`+0.27`** | **`+0.50`** (`246`) |
| **`CURRIER_A_IT`** | `+2.52` (`13461 / 12677.9`) | **`-0.55`** | `+2.71` (`243`) |

### Part 2 — Turing Sync-Run `K3 + STEP4` on Currier A (`ZL` + `IT`)
- **`CURRIER_A_ZL`:** `K4=1.65%`, `K3=2.04% (1/49)`, **`SYNC=1.24×`**, **`K3_rare=0.00% (0/15)`**, **`STEP4=0/0`**.
- **`CURRIER_A_IT`:** `K4=1.52%`, `K3=2.38% (1/42)`, **`SYNC=1.57×`**, **`K3_rare=0.00% (0/14)`**, **`STEP4=0/0`**.
- The **single** 3-word folio match in all 114 pages of Currier A is `f56v`: `chol chol daiin` (`AA` repeat of top-3 words).

### Part 3 — Cross-Section Herbal (`f1..f66`, A+B) <-> Stars (`Q20 f103..f116`, rewired within Stars bifolios, 80 perms)
- **`ZL`:** FullWord **`z=+0.69`** (`36606 / 36130`, `n=761`) | **`[COL]` `z=+0.20`** (`n=472`) | `MergedM z=+1.25` (`n=285`).
- **`IT`:** FullWord **`z=+1.12`** (`30944 / 30256`, `n=773`) | **`[COL]` `z=+0.45`** (`n=470`) | `MergedM z=+1.68` (`n=282`).

## Verdict
1. **Currier A mirrors Currier B on every input-dependent and cryptanalytic probe:** no Latin-like rare-word company (`[COL] z=+0.27/-0.55` vs `PLANT_LATIN_A +9.60`), zero rare Turing sync (`K3_rare=0/15, 0/14`, `STEP4=0/0`), and only a single boilerplate `chol chol daiin` repeat in 114 pages.
2. **Cross-Section Herbal <-> Stars shared rare-pair co-occurrence is NULL (`z=+0.20..+1.25` ZL, `+0.45..+1.68` IT):** rare vocabulary pairs from individual Herbal folios do not travel together into `Q20` Stars paragraphs beyond within-bifolio chance.
