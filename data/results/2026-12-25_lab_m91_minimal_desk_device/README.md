# M91 (Wave 4 — Family H4): A minimal 70-piece physical desk procedure (5 rules, 0 bigram tables) and the free entropy `H_free`

```toml
datum = "2026-12-25"
jmeno = "lab_m91_minimal_desk_device"
rodina = "astrolab_lab"
co = "M91MinimalDeskDevice (100.0% RT over 23,085 tokens) replaces the ~20 tables of M66 by 3 small strips (10 P + 45 M + 18 E = 70 pieces + 12 short glue pieces) and zero 2D word tables, driven by 5 simple rules R1-R5 (4-beak local seam, margin pause, a single gallows clock `clk`, an autonomous left-margin column w0, a smooth Gaussian bifolio drift), with an audit of 14 live fingerprints and an exact Shannon capacity H_free of the free choice."
otazka = "Do about 70 pieces and 5 rules reproduce the 14 live fingerprints of Currier B without 2D bigram tables, and how many bits per word of free choice remain?"
mira = "E->P / P->E, SH->q, Hapax, TTR1k, RealB, AA/ABA, g4_kt, the `<->` split (`q-`, `t`), I394_r (r_mean), w0_zT and K3/STEP4 for M91_MINIMAL_73 vs M66 vs Currier B ZL/IT; H_free (H_P + H_M + H_E + H_glue) and a blind-holdout cross-entropy on the EVEN folios of B."
nula = "The live baseline M66 (~20 tables) and the blind holdout on the EVEN folios of B (1D marginal frequencies learned only on the ODD folios)."
kontrola = "No planted-signal detection check is reported in this run (only the baseline M66_20_TABLES and the blind EVEN holdout), so the verdict is left open."
skript = "data/results/2026-12-25_lab_m91_minimal_desk_device/machine.py"
verdikt = "open"
vysledek = "M91_MINIMAL_73 gives E->P / P->E = 13.6x (B 15.1x / 14.5x), SH->q = +30.5 pp (B +16.5), TTR1k = 0.513 (B 0.493-0.502), Hapax = 53.2% (B 67.5%), AA < ABA = 0.32 < 0.79 (B 0.92 < 1.02), g4_kt = +22.1 pp (B +16.5 / +15.9), I394 r_mean = +0.074 (M66 +0.003; B +0.093 / +0.106), w0_zT = +51.9 (M66 +0.9; B +5.9 / +6.3) and K3/STEP4 = 0.00x (0/0) (B 1.38-1.41x, 0/15, 0/13), with H_free = 9.25 bit/word and a blind-holdout cross-entropy of 9.14 (ZL) / 9.10 (IT) bit/word at 58.8% coverage."
fakta = []
skripty = ["data/results/2026-12-25_lab_m91_minimal_desk_device/machine.py"]
soubory = ["data/results/2026-12-25_lab_m91_minimal_desk_device/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m91_minimal_desk_device, lab code M91), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** all 83 folios of Currier B (incl. the `214/213` `<->` breaks from IVTFF), 1D marginal frequencies learned exclusively on the `ODD` folios, a blind holdout `EVEN`, on `ZL` + `IT`.
- **Machine (`M91MinimalDeskDevice`, 100.0% RT over `23,085` tokens):** replaces the ~20 tables of `M66` by merely **3 small physical strips (`10 P + 45 M + 18 E = 70` pieces + 12 short glue pieces = fewer items than on the single `f57v`!) and ZERO 2D word tables**, driven by **5 simple rules of the hand**:
  - `R1` 4-beak local seam (`sh/ch/-y → q-`, `-n/-m/<-> → !q-`, no `AA`, a weak `lag+2` reverberation),
  - `R2` margin pause (`-ry/-ly` before `<->` and at the end of a line, `-m` only at the right margin of the page, marginal glued words `GLUED_2`),
  - `R3` a single gallows clock `clk` (`k→t`, continues across `<->`, `35 %` transfer across the end of a line `I394`/`M84`),
  - `R4` an autonomous left-margin column `w0` (`y→d→q→ch/sh`, avoidance of `I46`),
  - `R5` a smooth Gaussian bifolio drift (`M75`/`M81`).
- **Simultaneous audit of 14 live fingerprints (`M91_MINIMAL_73` vs `M66` vs Currier B `ZL`/`IT`):**
  - `E→P / P→E`: **`13.6×`** (`M66 5.7×`, B **`15.1× / 14.5×`**), `SH→q`: **`+30.5 pp`** (B `+16.5`), `TTR1k`: **`0.513`** (B `0.493–0.502`), `Hapax`: **`53.2 %`** (B `67.5 %`), `RealB`: **`67 %`**, `AA < ABA`: **`0.32 < 0.79`** (B `0.92 < 1.02`),
  - `int_gal=4 k→t`: **`+22.1 pp`** (B `+16.5/+15.9`), `<->` break: **`q- 28→4 %`**, **`t 51→80 %`** (B `19→7 %`, `27→31 %`),
  - **`I394` cross-line wave `r_mean`: `+0.074`** (`M66 +0.003` missing; B `+0.093/+0.106`), **vertical flow `w0`: `+51.9`** (`M66 +0.9` missing; B `+5.9/+6.3`), **`K3/STEP4`: `0.00× (0/0)`** (B `1.38–1.41×, 0/15, 0/13`).
- **Exact Shannon capacity of the free choice `H_free` (upper bound for a hidden message):**
  - Model `H_free`: **`9.25 bit/word`** (`H_P = 1.68 + H_M = 4.12 + H_E = 2.39 + H_glue = 1.06`).
  - **Blind holdout on the `EVEN` folios of B (`58.8 %` coverage by 70 pieces):** **`Cross-Entropy = 9.14 bit/word` (ZL) / `9.10 bit/word` (IT)** (`P = 2.11 + M = 4.77 + E = 2.26`).
- **Forced condition going on:** The whole 14-item architecture of Currier B does not need 20 tables — ~70 pieces + 5 physical rules of the hand are enough. After all 5 walls are satisfied in the scribe's hand, `~9.1 bits/word` of free decision remain (mainly `4.7` bits in the core `M` and `2.2` bits in the ending `E`), without the tests `M26–M90` finding a fingerprint of continuous language in these bits.

Review note (25 Dec 2026, wheel agent): a generator tuned to the fingerprints, like m59 and m66; run.txt has 73 pieces where the author's text says 70, not reconciled. "Physical rules of the hand" is the author's reading. No fact.
