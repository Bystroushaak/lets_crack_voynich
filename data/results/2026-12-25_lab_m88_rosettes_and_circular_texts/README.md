# M88 (Wave 4 — Family H7, `tasks/22`): Microscopy of Rosettes (`fRos`) & Circular Texts (`Zodiac`, `Astro`, `f57v`)

```toml
datum = "2026-12-25"
jmeno = "lab_m88_rosettes_and_circular_texts"
rodina = "astrolab_lab"
co = "Morphology, seam and a cyclic ring-closure test (w_{L-1} -> w_0, 74 ZL / 64 IT rings with len >= 5, 200 permutations) on the circular rings (Zodiac f70-73, Astro f67-69, rosettes, f57v), radials, prose blocks and labels parsed directly from ZL3b-n.txt and IT2a-n.txt."
otazka = "Are the circular rings closed loops or open lines bent into circles, do they follow the prose P+M+E skeleton and seam, and does the within-line k->t clock run along them?"
mira = "E->P excess ex with p out of 60, SH->q- in pp, AA / ABA%, and for the closure test the interior vs wrap-around LLR, the q- share of w_0, the -m share of w_{L-1} and the k->t clock H1->H2."
nula = "60x permutations for the E->P seam and 200x for the ring-closure test."
kontrola = "Passed as the author writes it: PLANT_CLOSED_RING gives ex +0.161 (p = 6/200) with 0.0% -m at w_{L-1}, and PLANT_OPEN_LINE gives w_0 q- 0.0% and w_{L-1} -m 33.8%."
skript = "data/results/2026-12-25_lab_m88_rosettes_and_circular_texts/machine.py"
verdikt = "partly"
vysledek = "ZL / IT rings give wrap-around ex = -0.056 / -0.046 (p = 175 / 165 of 200), w_0 q- 0.0% (0/74, 0/64) and w_{L-1} -m 6.8 / 6.2% against 1.7 / 1.6% in the interior, with SH->q- of only +1.2 / +0.9 pp on rings against +13.1 / +11.6 pp on radials."
fakta = []
skripty = ["data/results/2026-12-25_lab_m88_rosettes_and_circular_texts/machine.py"]
soubory = ["data/results/2026-12-25_lab_m88_rosettes_and_circular_texts/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-25_m88_rosettes_and_circular_texts, lab code M88), author neon2, 25 Dec 2026. A measurement, not reviewed; no fact code.

## Question
Parsed directly from raw `ZL3b-n.txt` and `IT2a-n.txt` (capturing `Cc/Ca` rings, `L*` labels, `R*` radials, `P*` prose missed by prose-only `sources.pages`):
1. Do Rosettes (`fRos`) and circular rings (`Zodiac f70–73`, `Astro f67–69`, `f57v`) obey the same `P+M+E` skeleton and seam as prose, or behave like seamless labels (`M60`)?
2. **Cyclic ring-closure test (`w_{L-1} → w_0`):** Are circular rings true closed loops, or open lines bent into circles (with a real start `w_0` and line-end `-m` margin at `w_{L-1}`)?
3. Does the within-line `k→t` clock run along circular rings?

## Results (`ZL` / `IT`; calibrated with 100%-RT `M88RingSeamWheel`)
### Part 1 — Morphology & Seam by Locus Class
| Group | `n / tok` (`ZL`) | `len / Hapax% / rig` | `inB / inA%` | `E→P ex (p/60)` | `SH→q-` (`ZL / IT`) | `AA / ABA%` |
|---|---|---|---|---|---|---|
| `ALL_RINGS` (`Cc/Ca`) | `78 / 2172` | `4.71 / 76.5 / 0.66` | `73.1 / 65.4%` | `+18.7 (0)` / `+7.2 (5)` | **`+1.2 / +0.9 pp`** | `0.76 / 0.84%` |
| `ZOD_RING` (`f70–73`) | `45 / 1189` | `5.09 / 76.7 / 0.65` | `72.5 / 65.9%` | `+17.5 (0)` / `+11.0 (7)` | `+0.7 / +0.7 pp` | `0.35 / 0.82%` |
| `AST_RING` (`f67–69`) | `17 / 471` | `4.80 / 82.5 / 0.68` | `70.5 / 66.5%` | `+17.9 (9)` / `-1.2 (36)` | `+1.2 / +1.3 pp` | `1.10 / 0.69%` |
| `ROS_RING` (`fRos`, ZL only) | `12 / 341` | `4.49 / 77.0 / 0.63` | `78.0 / 59.5%` | `-5.4 (37)` | `+4.1 pp` | `1.82 / 1.58%` |
| `F57V_RING` (`f57v`) | `4 / 171` | `2.23 / 70.0 / 0.73` | `74.3 / 70.2%` | `+126.9 (0)` / `+99.9 (0)` | `-0.6 / -0.7 pp` | `0.60 / 0.00%` |
| `AST_RADIAL` (`Ri/Ro`) | `123 / 322` | `5.20 / 88.0 / 0.61` | `66.8 / 61.8%` | `+17.1 (16)` / `+55.7 (1)` | **`+13.1 / +11.6 pp`** | `0.00 / 0.00%` |
| `ROS_PROSE` / `ZOD_PROSE` | `11+14 / 139` | `4.1–5.1 / 81–94 / .63–.77` | `81–100%` | NS | **`+9.5..+10.0 pp`** | `2.3–3.7%` |
| `ALL_LABELS` (`L*`) | `581 / 713` | `5.44 / 84.6 / 0.52` | `54.1 / 45.7%` | `+56.9 (5)` / `+120.3 (0)` | **`0.0 / 0.0 pp`** | `0.00 / 0.00%` |

### Part 2 — Cyclic Ring-Closure Test (`w_{L-1} → w_0`, `n=74` ZL / `64` IT rings with `len>=5`, 200 perms)
| Ring Set | `LLR int` vs `wrap` (`ex, p/200`) | `w_0 q-` (`int`) | `w_{L-1} -m` (`int`) | `t/(k+t)` `H1→H2` |
|---|---|---|---|---|
| `PLANT_CLOSED_RING` (100% RT) | `+0.337 vs -0.097` (**`+0.161, p=6`**) | `41.9% (41.9%)` | `0.0% (0.0%)` | `-3.3 pp` |
| `PLANT_OPEN_LINE` (100% RT) | `+0.333 vs +0.032` (`+0.020, p=81`) | `0.0% (43.8%)` | `33.8% (0.0%)` | `+7.4 pp` |
| **`ZL_ALL_RINGS` (`n=74`)** | `+0.019 vs -0.059` (**`-0.056, p=175`**) | **`0.0% (1.5%)`** | **`6.8% (1.7%)`** | **`-4.0 pp`** |
| **`IT_ALL_RINGS` (`n=64`)** | `+0.016 vs -0.057` (**`-0.046, p=165`**) | **`0.0% (1.6%)`** | **`6.2% (1.6%)`** | **`-1.6 pp`** |
| `ZOD_RING` (`44`) / `AST_RING` (`16`) | `ex=+0.020 (71)` / `-0.241 (196)` | `0.0% / 0.0%` | **`9.1% (1.7%)`** / **`6.2% (0.5%)`** | `-2.8 / -9.5 pp` |

## Verdict
1. **Circular rings are OPEN LINES bent into circles, NOT cyclically closed loops:** wrap-around `E→P` seam (`w_{L-1} → w_0`) is zero/negative (`ex = -0.056/-0.046, p=165–175/200` vs `PLANT_CLOSED_RING +0.161, p=6/200`), `w_0` has **`0.0% q-`** (`0/74` ZL, `0/64` IT), and `w_{L-1}` carries a **4–12× excess of line-end `-m`** (`6.8/6.2%` vs `1.7/1.6%` interior; `ZOD 9.1%`, `AST 6.2% vs 0.5%`).
2. **Rings sit in a low-`q-` / zero-`SH→q-` regime (`+0.7..+1.2 pp`),** whereas radial lines (`AST_RADIAL +13.1/+11.6 pp`) and prose blocks (`ROS/ZOD_PROSE +9.5..+10.0 pp`) switch `SH→q-` immediately back on. Within-ring `k→t` clock is absent (`-4.0/-1.6 pp`).
3. **Rosettes (`fRos`, `534` tokens in ZL; absent in `IT2a-n.txt`):** `ROS_PROSE` is `100%` Currier B vocab, `ROS_RING` `78%`, `ROS_LABEL` `55.5%`; Rosettes types overlap most with `Stars (50.4%)` and `Herbal (49.0%)`.

Review note (25 Dec 2026, wheel agent): "never q at the start of a circle" (0 of 74) and the weak sh to q seam are the low base rate of q in circles (2.0 % vs 16.6 % in prose; expected 1.6). What holds: the last word of a circle ends in -m 8 times of 81 (expected 1.3). f57v is not a circular text here, it is the aid. See I69.
