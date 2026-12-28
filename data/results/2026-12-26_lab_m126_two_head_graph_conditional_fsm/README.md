# M126 (Task 41): Graph of 4 figures + 2 rotating rings (`TwoHeadGraphWheel`, 100 % RT 2-head conditional automaton) under local walls and a regime detector (`ZL` + `IT`)

```toml
datum = "2026-12-26"
jmeno = "lab_m126_two_head_graph_conditional_fsm"
rodina = "astrolab_lab"
co = "A 2-head conditional automaton over a graph of 4 figures and 2 rotating rings, tested against the local walls of Currier B and with a regime detector on prefix and ending classes."
otazka = "Does a 2-head conditional automaton (the vertex of the graph and the direction switched by the content under the second head) reproduce the local walls and the regime autocorrelation of Currier B?"
mira = "Condition of M114 (`I(P;M)`, `I(M;E)`), local walls (`E→P/P→E`, `SH→q`, `Hap%`, `TTR1k`, `AA / ABA`, `K4_SD`, `K3`, `STEP4`) and the regime detector (`P4` prefix and `E4` ending classes at lags 1, 2, 46; p/40)."
nula = "40x within-paragraph permutation (regime detector)."
kontrola = "`TwoHeadGraphWheel` 100.0 % RT over 15th-century Latin, in two variants: `2HEAD_A_MORPH4` (4 vertices = 4 prefix rings `q-/o-/ch,sh-/other`) and `2HEAD_B_MIXED4` (4 disjoint Zipf rings)."
skript = "data/results/2026-12-26_lab_m126_two_head_graph_conditional_fsm/machine.py"
verdikt = "no"
vysledek = "The 2-head conditional automaton brings `K3 → 0.00×` (`STEP4 = 0/0`) but (1) switching the 4 morphological rings (`2HEAD_A`) blows up on regime autocorrelation (`P4_L1 +45.6p, P4_L46 +5.3p` vs Currier B negative `-0.69/-0.82p, -0.31/-0.44p`); (2) both variants break 5 local walls of B (`E→P/P→E 1.1×`, `SH→q ≤ 0`, `Hapax 36–39 %`, `AA > ABA`, `K4_SD 0.83–1.14×`)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m126_two_head_graph_conditional_fsm/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m126_two_head_graph_conditional_fsm), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Machine (`TwoHeadGraphWheel`, 100.0 % RT over 15th-century Latin):** 4 vertices of the graph of figures `g in 0..3` + 2 rotating discs `(pos1, pos2)` + a direction `d in {±1}`; the switch of the vertex of the graph and of the direction is driven by the content under the **second head** `h2 = (pos2 + c) % 17`. Two variants: `2HEAD_A_MORPH4` (4 vertices = 4 prefix rings `q-/o-/ch,sh-/other`) and `2HEAD_B_MIXED4` (4 disjoint Zipf rings).

## 1. Geometric condition of M114, local walls and `K3/STEP4`

| Corpus | `I(P;M)` | `I(M;E)` | `E→P/P→E` | `SH→q` | `Hap%` | `TTR1k` | `AA / ABA` | `K4_SD` | `K3` | `STEP4` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `2HEAD_A_MORPH4` | `891m` | `1548m` | `26 (1.1×)` | `-13.9p` | `39.2%` | `0.525` | `1.02/0.72` | `1.14×` | `0.79×` | `0/1` |
| `2HEAD_B_MIXED4` | `836m` | `1541m` | `9 (1.1×)` | `-0.5p` | `36.5%` | `0.546` | `0.95/0.52` | `0.83×` | **`0.00×`** | **`0/0`** |
| `CURRIER_B_ZL / IT` | `847/874m` | `1548/1582m` | `249/234 (15×)` | `+16.5/+16.1p` | `67.9/67.1%` | `0.494/0.502` | `0.92/1.02` | `1.78×` | `1.38×` | `0/15, 0/13` |

## 2. Regime detector (`P4` prefix & `E4` ending classes, `40x` within-paragraph perm)

| Corpus | `P4_L1 (p/40)` | `P4_L2 (p/40)` | `P4_L46 (p/40)` | `E4_L1 (p/40)` | `E4_L2 (p/40)` | `E4_L46 (p/40)` |
|---|---:|---:|---:|---:|---:|---:|
| `2HEAD_A_MORPH4` | **`+45.59p (0)`** | **`+29.11p (0)`** | **`+5.34p (0)`** | `+0.88p (0)` | `+0.48p (1)` | `+0.01p (17)` |
| `2HEAD_B_MIXED4` | `+0.68p (0)` | `+0.55p (1)` | `+0.16p (5)` | `+0.91p (0)` | `-0.05p (24)` | `-0.11p (30)` |
| **`CURRIER_B_ZL / IT`** | **`-0.69/-0.82p (39–40)`** | `+0.97/+1.23p (0)` | **`-0.31/-0.44p (39)`** | `+0.53/+0.66p` | `+0.99/+0.91p` | `+0.34/+0.32p` |

## Verdict
**FAILED:** the 2-head conditional automaton does bring `K3 → 0.00×` (`STEP4 = 0/0`), but (1) switching the 4 morphological rings (`2HEAD_A`) blows up on regime autocorrelation (`P4_L1 +45.6p, P4_L46 +5.3p` vs Currier B negative `-0.69/-0.82p, -0.31/-0.44p`); (2) both variants break 5 local walls of B (`E→P/P→E 1.1×`, `SH→q ≤ 0`, `Hapax 36–39 %`, `AA > ABA`, `K4_SD 0.83–1.14×`).
