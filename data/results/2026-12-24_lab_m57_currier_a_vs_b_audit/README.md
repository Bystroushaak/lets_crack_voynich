# M57: Full Structural & Codicological Audit of Currier A vs Currier B (ZL + IT)

```toml
datum = "2026-12-24"
jmeno = "lab_m57_currier_a_vs_b_audit"
rodina = "astrolab_lab"
co = "The same battery run on Currier A (ZL+IT), Currier B (ZL+IT) and a 100 % round-trip M57CurrierABWheel Latin plant (PLANT_LATIN_ON_A, 11,231 tokens packed into the exact Currier A pages and paragraphs), with the exact codicological tags $Q/$B from ZL3b-n.txt."
otazka = "Does Currier A (114 pages, about 11.2k tokens) hide a different linguistic/cipher mechanism from Currier B (83 pages, about 23.1k tokens), or is it the same compositional P+M+E bifolio-batched procedure with different knob settings?"
mira = "Battery of structural metrics (TTR1k, Hapax %, h2, rig, seam E->P and E->M, SH/CH -> q-, AA/ABA, lag echoes, FIRST_LINE layer) and the codex metrics of M54 (SAME_LEAF vs FACING, SAME_BIFOLIO_FAR d) on A, B and the Latin plant."
nula = "The Latin plant PLANT_LATIN_ON_A packed into the Currier A page geometry."
kontrola = "The Latin plant with 100 % round-trip shows no bifolio signature (BIF_FAR +0.006, p=53/100) while Currier A does (+0.197, p=0/100), so the plant check passed."
skript = "data/results/2026-12-24_lab_m57_currier_a_vs_b_audit/machine.py"
verdikt = "holds"
vysledek = "Currier A has the same bifolio signature as B (BIF_FAR d=+0.197 ZL / +0.196 IT, p=0/100), the same FIRST_LINE layer (hapax 30.5-32.0 % vs 14.1-14.5 % in the body) and P+M+E skeleton; it differs by 3 turned-down knobs (SH/CH -> q- gate +3.0 pp vs +16.6 pp in B, E->M leak, lag+2 echo)."
fakta = ["I681"]
skripty = ["data/results/2026-12-24_lab_m57_currier_a_vs_b_audit/machine.py"]
soubory = ["data/results/2026-12-24_lab_m57_currier_a_vs_b_audit/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m57_currier_a_vs_b_audit, lab code M57), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Question
Does Currier A (114 pages, ~11.2k tokens) hide a different linguistic/cipher mechanism from Currier B (83 pages, ~23.1k tokens), or is it the same compositional `P+M+E` bifolio-batched procedure with different knob settings?

## Setup
- Identical battery run on Currier A (ZL+IT), Currier B (ZL+IT), and a 100% round-trip `M57CurrierABWheel` Latin plant (`PLANT_LATIN_ON_A`, 11,231 tokens from medieval Latin `box.sources.corpora.words('latin')` packed into exact Currier A pages/paragraphs).
- Exact `$Q`/`$B` codicological tags from `ZL3b-n.txt` for both A and B.

## Results
| Metric | `PLANT_LATIN_ON_A` | `CURRIER_A_ZL` | `CURRIER_A_IT` | `CURRIER_B_ZL` | `CURRIER_B_IT` |
|---|---|---|---|---|---|
| Pages / Tokens | `114 / 11231` | `114 / 11231` | `114 / 11081` | `83 / 23084` | `82 / 22797` |
| `TTR1k / Hapax% / h2 / rig` | `0.732 / 69.0 / 2.10 / 0.56` | `0.528 / 68.9 / 1.88 / 0.77` | `0.534 / 69.8 / 1.87 / 0.77` | `0.494 / 67.9 / 1.73 / 0.72` | `0.502 / 67.1 / 1.73 / 0.71` |
| `E->P` / `E->M\|(f,P2!='')` ex | `297 / +10.2 (0/25)` | `303 / +4.1 (6/25)` | `314 / +6.6 (5/25)` | `201 / +17.0 (0/25)` | `200 / +13.1 (0/25)` |
| `SH/CH -> q-` vs other | `9.1% vs 7.8%` | `10.9% vs 7.9%` | `11.0% vs 8.2%` | `28.7% vs 12.1%` | `28.6% vs 12.5%` |
| `AA% / ABA%` | `0.05% / 0.26%` | `0.98% / 1.03%` | `1.07% / 1.00%` | `0.92% / 1.16%` | `0.92% / 1.08%` |
| `GlobF5[COL] tok / typ` | `+5.08 / +2.24 (0/80)` | `+4.30 / +1.31 (0/80)` | `+4.24 / +1.39 (0/80)` | `+5.24 / +1.78 (0/80)` | `+5.27 / +1.69 (0/80)` |
| `lag+1/+2/+3` rare (`>10`) | `-0.10/-0.05/+0.21` | `+0.19/+0.21/+0.24` | `+0.39/+0.28/+0.17` | `+0.54/+0.78/+0.09` | `+0.53/+0.74/+0.18` |
| `FIRST<->BODY / DIFF / BODY` | `0.61 / 0.60 / 0.59%` | `1.71 / 2.22 / 2.37%` | `1.67 / 2.11 / 2.33%` | `2.47 / 3.09 / 3.78%` | `2.56 / 3.14 / 3.76%` |
| `Hapax FIRST vs BODY_INT` | `30.3% vs 32.1%` | `30.5% vs 14.1%` | `32.0% vs 14.5%` | `24.9% vs 8.9%` | `24.3% vs 9.2%` |
| Codex `Res r(1,2)` | `+0.23, +0.19` | `+0.17, +0.02` | `+0.16, +0.01` | `+0.10, -0.02` | `+0.09, -0.01` |
| `SAME_LEAF` vs `FACING` | `+0.270 vs +0.289` | `+0.212 vs +0.127` | `+0.200 vs +0.113` | `+0.335 vs +0.128` | `+0.317 vs +0.103` |
| `SAME_BIFOLIO_FAR` `d` (`p`) | `+0.006 (53/100)` | **`+0.197 (0/100)`** | **`+0.196 (0/100)`** | **`+0.212 (0/100)`** | **`+0.229 (0/100)`** |

## Verdict
1. **Whole-manuscript bifolio production (197 pages A+B):** Currier A reproduces the exact same physical bifolio signature (`BIF_FAR d=+0.197/+0.196, p=0/100, n=105/372`; `LEAF > FACING`; `Res r(2) = +0.01..+0.02`) vs `PLANT_LATIN_ON_A` (`BIF_FAR +0.006, p=53/100`). Both Currier A and B were written **by unfolded physical bifolio**.
2. **Same `FIRST_LINE` layer & `P+M+E` skeleton:** Currier A shares `FIRST<->BODY < DIFF_PARA < BODY<->BODY`, `2.2×` higher hapax rate on `FIRST_LINE` (`30.5–32.0%` vs `14.1–14.5%`), `Hapax ~69%`, `rig=0.77`, and `AA ~1.0%` (20× higher than Latin).
3. **Exact A vs B knob differences:** Currier A is the **same mechanism with 3 knobs turned down**: `SH/CH -> q-` gate (`+3.0 pp` vs B `+16.6 pp`), forward `E->M|(f, P2!='')` leak (`+4.1/+6.6` vs B `+13.1/+17.0 mbit`), and the sharp `lag+2` rare echo (`+0.21/+0.28` vs B `+0.74/+0.78 pp`).

Note at import: the Latin comparison text `data/corpora/latin_circa_instans.txt` that `machine.py` reads is not in this repository, so the Latin rows of `run.txt` cannot be rerun from here.
