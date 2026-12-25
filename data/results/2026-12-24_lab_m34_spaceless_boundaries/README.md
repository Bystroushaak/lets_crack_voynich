# M34: Reversible spaceless segmenter and decomposition of the seam + `E->M|(f,P)` on hard (`-y/-n/-m`) vs gluing (`-l/-r/-o`) boundaries

```toml
datum = "2026-12-24"
jmeno = "lab_m34_spaceless_boundaries"
rodina = "astrolab_lab"
co = "A reversible spaceless codec with a 1-character hand rule and a 2-character ODD -> EVEN rule, used to read lines without spaces and to split the seam signals by hard (-y/-n/-m) and soft (-l/-r/-o/-s/-d) word boundaries."
otazka = "Do the seam E->P, the SH->q jump and the residual transfer E->M|(folio,P) survive on long self-dividing boundaries, or are they an artefact of optional spaces on short glued pieces?"
mira = "Precision, recall and F1 of blind spaceless segmentation, and 80x within-group shuffle excess in mbit of E->P|f, E->M|(f,P) and E->E|(f,P,M) plus the share of q- after SH against NONE, per boundary subset."
nula = "80x within-group shuffle."
kontrola = "RESULT.md states only the round-trip of the codec (100 % of f66r, f85r1 and 200/200 blind EVEN lines), no planted-text control."
skript = "data/results/2026-12-24_lab_m34_spaceless_boundaries/machine.py"
verdikt = "holds"
vysledek = "On HARD boundaries E->P|f is +150 / +156 mbit, E->M|(f,P) +16.4 / +19.3 mbit (0/80) and SH->q 44 % vs 17 %, while SOFT_SHORT has E->M|(f,P) +2.6 / -2.4 mbit (26-47/80); spaceless F1 is 86.1 % ZL / 86.6 % IT."
fakta = []
skripty = ["data/results/2026-12-24_lab_m34_spaceless_boundaries/machine.py"]
soubory = ["data/results/2026-12-24_lab_m34_spaceless_boundaries/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m34_spaceless_boundaries, lab code M34), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchors:** `f66r_clean.txt` (`33` lines), `f85r1_clean.txt` (`35` lines), Currier B ZL (`20,696` transitions) + IT (`20,344`).
- **Machine:** `M34SpacelessBoundaryCodec` - a reversible spaceless codec (`assert read(write(line)) == line` on 100 % of `f66r`, `f85r1` and `200/200` blind `EVEN` lines) with a 1-character hand rule (`n/m/y/q`) and a 2-character rule `ODD -> EVEN`.

## Results (ZL and IT alike)
1. **Spaceless readability (blind `ODD -> EVEN`):**
   - 1-character hand rule (`after n/m, after non-initial y, before q`): **Prec = `96.7-96.8 %`**, Rec = `65.5-66.6 %`, F1 = `78.1-78.9 %` (`f66r/f85r1`: `75.5-78.3 %`).
   - 2-character local table `(L, R)`: **F1 = `86.1 %` ZL / `86.6 %` IT** (`f66r = 85.4 %`, `f85r1 = 87.0 %`). Almost all ambiguities (`FP` and `FN`) lie on **`l` and `r`** (`l+c`, `l+k`, `l+o`, `l+s`, `r+a`, `r+o` = glued pieces `I374`).
2. **Decomposition of the signals on hard (`HARD: -y/-n/-m`) vs soft (`SOFT: -l/-r/-o/-s/-d`) boundaries (80× within-group shuffle, mbit):**

| Subset | `N` (ZL/IT) | `E->P\|f` | `E->M\|(f,P)` | `E->E\|(f,P,M)` | `SH->q` vs `NONE->q` |
|---|---|---|---|---|---|
| `HARD (-y/-n/-m)` | 13,148 / 13,100 | **+150 / +156** (0/80) | **+16.4 / +19.3** (0/80) | +19.8 / +16.1 (0/80) | **44 % vs 17 %** |
| `HARD_LONG (≥5 chars)` | 7,751 / 7,897 | **+139 / +136** (0/80) | **+13.3 / +13.7** (0-1/80) | +18.4 / +15.2 (0/80) | **50 % vs 26 %** |
| `SOFT (-l/-r/-o/-s/-d)` | 7,548 / 7,244 | +143 / +133 (0/80) | +10.1 / +9.1 (2-5/80) | +25.0 / +19.9 (0/80) | **25 % vs 5 %** (5×) |
| `SOFT_SHORT (≤3 chars)` | 3,777 / 3,308 | +120 / +114 (0/80) | **+2.6 / −2.4** (26-47/80) | +31.1 / +20.6 (0/80) | 9-10 % vs 3 % |

## Forced condition going forward
Neither the seam `E->P`, nor the 5× jump `SH->q`, nor the real residual transfer `E->M|(folio,P) = +13..+19 mbit` (`0-1/80` ZL+IT) **is** an artefact of optional spaces on short glued pieces (`SOFT_SHORT` has `E->M|(f,P) = 0`) - they survive at full strength on long (`≥ 5` chars), 97 % self-dividing boundaries `-y/-n/-m`.

Review note (25 Dec 2026, wheel agent): no plant; reading without spaces is I372, hard and soft boundaries are I536 and I374. No fact.
