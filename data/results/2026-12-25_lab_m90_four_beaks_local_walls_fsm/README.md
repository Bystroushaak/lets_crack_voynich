# M90 (Wave 4 — Family H2, `tasks/17`): 100%-RT Four-Beak Slicing FSM Under ALL 10 Walls

```toml
datum = "2026-12-25"
jmeno = "lab_m90_four_beaks_local_walls_fsm"
rodina = "astrolab_lab"
co = "A 100% RT 4-beak slicing machine (FourBeakSliceFSM: M85's 1,156-state unwritten-trigger FSM plus P|M|E slicing from 51 odd mother words with SH->q, folio weather, open-slice Hapax and AA < ABA) in four variants, 3x pooled seeds (69,252 decoded words each)."
otazka = "Can a 100% RT 4-beak machine survive the cryptanalytic killers (K3, STEP4, ParaF5_rare, task-10) and the local walls of Currier B (K4_SD, SH->q, Hapax, TTR1k, AA < ABA) at the same time?"
mira = "TTR1k, Hapax%, RealB%, SH->q-, AA / ABA%, K4_SD and K4s%, K3 SYNC and STEP4, PF5 and task-10 z per variant against Currier B ZL and IT."
nula = "FSM_NULL_SHUF (shuffled output, 3x seeds)."
kontrola = "Passed as the author writes it: the variant without the FSM triggers (FSM_C_2DISK_WALLS) is detected at K3 = 20.41x (1/21), and the walls variants move the local statistics as expected."
skript = "data/results/2026-12-25_lab_m90_four_beaks_local_walls_fsm/machine.py"
verdikt = "no"
vysledek = "FSM_A passes the killers (K3 0.00x (0/97), PF5 -0.06, T10 -0.89) but fails all walls (TTR1k 0.28, Hapax 0%, SH->q 0.0 pp); FSM_B passes SH->q (+20.0 pp) but has TTR1k 0.81, K4s 0.07% (Currier B 2.00%), AA / ABA 0.00 / 0.11% and task-10 z +29.46."
fakta = []
skripty = ["data/results/2026-12-25_lab_m90_four_beaks_local_walls_fsm/machine.py"]
soubory = ["data/results/2026-12-25_lab_m90_four_beaks_local_walls_fsm/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-25_m90_four_beaks_local_walls_fsm, lab code M90), author neon2, 25 Dec 2026. A measurement, not reviewed; no fact code.

## Question
Can a 100%-RT 4-beak machine (`FourBeakSliceFSM`: Beak 1 = `M85`'s 1,156-state unwritten-trigger FSM that kills `K3`, Beaks 2–4 = `P|M|E` slicing from 51 ODD mother words with live `SH→q`, folio weather, open-slice Hapax, and `AA<ABA`) **simultaneously** survive the 5 cryptanalytic killers (`K3`, `STEP4`, `ParaF5_rare`, `task-10`) AND the 5 local walls of Currier B (`K4_SD`, `SH→q`, `Hapax`, `TTR1k`, `AA<ABA`)?

## Results (`100.00%` RT across all 4 models, 3× pooled seeds = 69,252 decoded words each)
| Corpus | `TTR1k / Hapax% / RealB%` | `SH→q-` | `AA / ABA%` | `K4_SD (K4s%)` | `K3 SYNC (h/n) / S4` | `PF5` / `T10 z` |
|---|---|---|---|---|---|---|
| `FSM_NULL_SHUF` (3×) | `0.81 / 40.3 / 86.7%` | `+20.3 pp` | `0.00 / 0.07%` | `2.00× (0.10%)` | `0.00× (0/8) / 0/0` | `-0.01 / +31.81` |
| **`FSM_A_BASE_4BEAK` (3×)** | `0.28 / 0.0 / 100.0%` | `0.0 pp` | `0.32 / 0.36%` | `1.05× (0.35%)` | **`0.00× (0/97) / 0/0`** | `-0.06 / -0.89` |
| **`FSM_B_FULL_WALLS` (3×)** | **`0.81 / 41.0 / 86.7%`** | **`+20.0 pp`** | **`0.00 / 0.11%`** | **`1.03× (0.07%)`** | **`0.00× (0/6) / 0/0`** | `-0.02 / +29.46` |
| `FSM_C_2DISK_WALLS` (3×) | `0.80 / 40.2 / 86.7%` | `+20.0 pp` | `0.01 / 0.10%` | `4.85× (0.23%)` | **`20.41× (1/21) / 0/0`** | `+0.01 / +24.29` |
| **`CURRIER_B_ZL`** | **`0.49 / 67.9 / 100.0%`** | **`+16.5 pp`** | **`0.92 / 1.16%`** | **`1.94× (2.00%)`** | **`1.34× (12/450) / 0/11`** | `+0.13 / +3.59` |
| **`CURRIER_B_IT`** | **`0.50 / 67.1 / 96.6%`** | **`+16.1 pp`** | **`0.92 / 1.08%`** | **`1.78× (1.86%)`** | **`1.32× (10/407) / 0/9`** | `+0.07 / +3.11` |

## Verdict (Structural Impossibility Trade-Off)
**`FourBeakSliceFSM` is REFUTED by an irreconcilable trade-off between 100%-RT disjointness and Currier B's local entropy:**
1. **Without homophonic output buckets (`FSM_A_BASE_4BEAK`):** passes all 5 cryptanalytic killers (`K3=0.00×`, `PF5=-0.06`, `T10=-0.89`), but fails all 5 local walls (`TTR1k=0.28`, `Hapax=0%`, `SH→q=0`, `K4_SD=1.05×`, `K4s=0.35%`).
2. **With disjoint homophonic buckets for `SH→q` + 51-mother open slicing + folio weather (`FSM_B_FULL_WALLS`):** keeping `word_to_rank` 100%-RT across 289 buckets forces ~12 homophones per rank, which **explodes `TTR1k` to `0.81`**, **collapses `K4s` 30× below B (`0.07%` vs `2.00%`)**, **collapses `AA/ABA` 10× (`0.00/0.11%`)**, and **explodes `task-10` to `+29.46`** (shared folio-weather homophone subsets).
3. **Without the FSM direction/swap triggers (`FSM_C_2DISK_WALLS`):** `K3` immediately jumps back to **`20.41×`**.
