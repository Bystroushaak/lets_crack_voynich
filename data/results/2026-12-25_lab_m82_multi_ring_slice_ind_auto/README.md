# M82 (Wave 3 — Family G3, `tasks/14`): Closing the `IND_CLASS_AUTO` Slit & 3-Ring 51-Mother Open-Slicing Wheel

```toml
datum = "2026-12-25"
jmeno = "lab_m82_multi_ring_slice_ind_auto"
rodina = "astrolab_lab"
co = "A 100% RT 3-ring plaintext-autokey cipher initialized by Currier B line-start w0 classes (IND_CLASS_AUTO), in real B words (G3_A) and with 51-mother open slicing of 1-4 characters (G3_B), checked against the local walls of Currier B and the K3 / STEP4 / w0-conditioned detectors."
otazka = "Does a 3-ring w0-keyed plaintext-autokey cipher (with or without 51-mother open slicing) survive the local walls of Currier B (K4, SH->q, L2, Hapax) and the K3 + STEP4 detectors?"
mira = "TTR1k, Hapax%, RealB%, SH->q-, L2, K4s%, K3 SYNC and STEP4, W0_SYNC same/diff and MI12 I(w0_cls; w2 | w1) on Currier B ZL and IT."
nula = "The paired G3_NULL_IND_AUTO corpus (5x pooled seeds) and 30x permutations for MI12 (p out of 30)."
kontrola = "Passed as the author writes it: the planted G3_A_IND_AUTO_3R is detected at K3 = 16.60x and STEP4 4/5 (80%) against the paired null 1.87x (0/1)."
skript = "data/results/2026-12-25_lab_m82_multi_ring_slice_ind_auto/machine.py"
verdikt = "no"
vysledek = "G3_A breaks at K3 = 16.60x, STEP4 4/5 and G3_B at K3 = 11.12x (RealB 26.1%, SH->q -0.1, L2 0.16%), while Currier B ZL / IT has K3 = 1.34x / 1.32x, STEP4 0/11 / 0/9, W0_SYNC 1.3 vs 3.3% / 2.5 vs 2.6% and MI12 -5.4 / +9.1 mbit (p = 19 / 7 of 30)."
fakta = []
skripty = ["data/results/2026-12-25_lab_m82_multi_ring_slice_ind_auto/machine.py"]
soubory = ["data/results/2026-12-25_lab_m82_multi_ring_slice_ind_auto/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-25_m82_multi_ring_slice_ind_auto, lab code M82), author neon2, 25 Dec 2026. A measurement, not reviewed; no fact code.

## Question
Does a 100%-RT **3-ring** plaintext-autokey cipher initialized by authentic Currier B line-start `w0` classes (`IND_CLASS_AUTO`, the last surviving slit from `M78`) — either in 100% real B words (`G3_A`) or with 51-mother-word open slicing `1–4` chars (`G3_B`, high Hapax) — survive both the local walls of Currier B (`K4`, `SH→q`, `L2`, `Hapax`) and targeted `K3+STEP4` / `w0`-conditioned detectors on `ZL` + `IT`?

## Results (`100.00%` RT across all 3 models; 5× pooled seeds for `G3_NULL`/`G3_A`, 3× for `G3_B`)
| Corpus | `TTR1k / Hapax% / RealB%` | `SH→q- / L2` | `K4s%` | **`K3 SYNC` / `STEP4`** | `W0_SYNC same/diff` | `MI12 (p/30)` |
|---|---|---|---|---|---|---|
| `G3_NULL_IND_AUTO` (5×) | `0.51 / 44.1 / 100.0%` | `+5.0 / 0.55%` | `0.45%` | `1.87× / 0/1` | `0.0 / 0.7% (0/58)` | `+3.2 (9)` |
| **`G3_A_IND_AUTO_3R` (5×)** | `0.51 / 44.0 / 100.0%` | `+4.2 / 0.50%` | `0.45%` | **`16.60× / 4/5 (80%)`** | `1.5 / 0.0% (1/67)` | `+0.3 (15)` |
| **`G3_B_OPEN_SLICE_51` (3×)** | `0.58 / 50.1 / 26.1%` | `-0.1 / 0.16%` | `0.26%` | **`11.12× / 0/1`** | `0.0 / 0.0% (0/30)` | `+12.5 (3)` |
| **`CURRIER_B_ZL`** | **`0.49 / 67.9 / 100.0%`** | **`+16.5 / 1.91%`** | **`2.00%`** | **`1.34× / 0/11`** | **`1.3 / 3.3% (1/78)`** | `-5.4 (19)` |
| **`CURRIER_B_IT`** | **`0.50 / 67.1 / 96.6%`** | **`+16.1 / 1.82%`** | **`1.86%`** | **`1.32× / 0/9`** | **`2.5 / 2.6% (2/80)`** | `+9.1 (7)` |

## Verdict
1. **`IND_CLASS_AUTO` (3-ring `w0`-keyed plaintext-autokey) is REFUTED:** even with 3 rings and authentic `w0` line starts, 5× pooled Turing synchronization breaks `G3_A_IND_AUTO_3R` at **`K3 = 16.60×`** and **`STEP4 = 80% (4/5)`** vs paired null `1.87× (0/1)` and Currier B `1.34×/1.32× (0/11, 0/9)` — while also collapsing 4× below B on `K4s`, `SH→q`, and `L2`.
2. **3-ring 51-mother open-slicing (`G3_B_OPEN_SLICE_51`) is REFUTED:** breaks on **`K3 = 11.12×`** and destroys all local B walls (`RealB=26.1%`, `SH→q=-0.1`, `L2=0.16%`, `K4s=0.26%`).
3. **Direct `w0`-conditioned check on Currier B (`ZL` + `IT`):** `W0_SYNC` (`1.3 vs 3.3%` ZL, `2.5 vs 2.6%` IT) and `I(w0_cls ; w2 | w1)` (`-5.4 / +9.1 mbit`, `p=7–19/30`) are pure zero, consistent with `M79`.
