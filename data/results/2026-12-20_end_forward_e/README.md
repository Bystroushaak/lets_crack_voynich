# Cross-space ending locality (`lag+1` vs `lag+2`) and `e >= 2` after `-ol/-or` vs `-al/-ar` in Currier B (I607)

```toml
datum = "2026-12-20"
jmeno = "end_forward_e"
rodina = "neon"
co = "Narrow the open I606 cross-space ending observation with column-position-preserving lag+1 vs lag+2 controls on true manuscript neighbors, and test whether Currier B words after -ol/-or vs -al/-ar carry e_run >= 2 more often under previous-word frame controls."
otazka = "How much of I(END_i; END_QUAD[i-1] | HEAD_i) in Currier B is 1-word adjacency vs line/paragraph locality (lag+2) on true manuscript neighbors, and does the -ol/-or vs -al/-ar -> e_run >= 2 difference survive exact previous-word frame matching?"
mira = "Exact-column-position within-page conditional MI I(END_i; END_QUAD[i-k] | HEAD_i) at lag k=1 and k=2 across 200 shuffles (preserving true manuscript adjacency), and Mantel-Haenszel risk difference (-ol/-or minus -al/-ar) on P(e_run >= 2 | e_run >= 1) with 500 exact permutations."
nula = "200 exact-column-position shuffles within each page (preserving line position, line lengths, page vocabulary, and true neighbor gaps), lag+2 comparison, exact previous-word frame strata (qokol/qokal, otol/otal, dol/dal, ol/al, or/ar), backward and lag+2 checks, and reversible planted Latin control."
kontrola = "Both transcriptions (ZL, IT), firm agreed boundaries (ZL∩IT), Currier B and A separately, hands separately, short (len<=3) vs long (len>=4) predecessors, exact prev-word frames, box.wheel ring inventory of o/e/l/r/al/ar, and 100% round-trip planted Latin (289/289 pair check). Limits: (1) Part 1 lag+2 is also positive (+0.0117/+0.0124 b), so ~40% of the column-null excess reflects line/paragraph locality while lag+1 is 2.2-2.5x larger; filtered-stream rows drop ~10% of words outside the 17x17 inventory, so true-adjacency rows (keeping out-of-inventory words as gaps) are primary. (2) Part 2 is carried primarily by Hand 2 (+14.0/+14.2 pp; Hand 3 ZL p=0.092), and adding HEAD[i] on top of exact prev_frame starves strata to n=129-137 (p=0.37/0.51), leaving pure-vowel isolation from word shape undecided."
skript = "data/results/2026-12-20_end_forward_e/end_forward_e.py"
verdikt = "partial"
vysledek = "In Currier B on true manuscript neighbors without same-HEAD repeats, I(END_i; END_QUAD[i-k] | HEAD_i) exceeds 200/200 column-position shuffles at both lag+1 (+0.0294 b ZL, +0.0276 b IT) and lag+2 (+0.0117 b ZL, +0.0124 b IT), leaving at most ~0.015-0.018 b for strictly adjacent 1-word coupling on top of line/paragraph locality (lag+1 is 2.2-2.5x lag+2; Currier A interior i>=2 vanishes). Words after -ol/-or vs -al/-ar carry e_run >= 2 more often in Currier B (ZL +9.92 pp, IT +11.22 pp, ZL∩IT +9.94 pp; p=0.002; e_prev==0 +10.95/+13.12/+10.90 pp; both len<=3 and len>=4 positive; carried mainly by Hand 2), staying +8.96 pp (p=0.074) ZL / +11.13 pp (p=0.020) IT under (page, prev_frame) but underpowered under (page, HEAD, prev_frame) (n=129-137, p=0.37/0.51)."
fakta = ["I607"]
skripty = ["data/results/2026-12-20_end_forward_e/end_forward_e.py"]
soubory = ["plan.md", "cmi_col_control.tsv", "oa_forward_e.tsv", "hands.tsv", "examples.tsv", "wheel_inventory.tsv", "planted.tsv"]
data_v_gitu = true
vyplneno = "20 Dec 2026"
```

Pre-registered in [plan.md](plan.md) before writing [end_forward_e.py](end_forward_e.py), with `lag+2`, true-adjacency, and previous-word frame controls added after review. Follows directly from the open control note in [I606](../2026-12-20_twotrack_quadrants/README.md) and compares with [I603](../2026-12-18_pointer_runs/README.md) and [I605](../2026-12-19_sh_forward_qo/README.md).

## 1. Narrowing the Open `I606` Control: `lag+1` vs `lag+2` on True Neighbors (`cmi_col_control.tsv`)

Shuffling words strictly within `(page, exact column index i)` preserves exact line position, exact line lengths, and exact page vocabulary (`200×` draws), but mixes words across different lines of the same page. To separate 1-word adjacency from line/paragraph locality, we run the exact same null at **`lag+2`** (`END_QUAD[i-2] → END_i | HEAD_i`). Because filtering out words outside the 17 heads / 17 endings drops ~10% of Currier B tokens and can create artificial neighbors, we report **`true_adj_*`** rows (keeping out-of-inventory words as `None` gaps so only genuine manuscript neighbors are counted) as primary alongside the filtered rows:

| Lang | Source | Slice | Lag | N | `real_cmi` | `col_shuf` | Delta | Beat `/200` |
|---|---|---|---:|---:|---:|---:|---:|---:|
| B | ZL | `true_adj_no_same_head_L1` | 1 | 14,245 | 0.0773 | 0.0479 | **+0.0294** | **200/200** |
| B | ZL | `true_adj_interior_i>=2_L1` | 1 | 14,353 | 0.0743 | 0.0474 | **+0.0269** | **200/200** |
| B | ZL | `true_adj_lag2_no_same_head` | 2 | 12,403 | 0.0652 | 0.0535 | **+0.0117** | **200/200** |
| B | IT | `true_adj_no_same_head_L1` | 1 | 14,284 | 0.0756 | 0.0480 | **+0.0276** | **200/200** |
| B | IT | `true_adj_interior_i>=2_L1` | 1 | 14,371 | 0.0747 | 0.0475 | **+0.0272** | **200/200** |
| B | IT | `true_adj_lag2_no_same_head` | 2 | 12,409 | 0.0661 | 0.0537 | **+0.0124** | **200/200** |
| A | ZL | `true_adj_interior_i>=2_L1` | 1 | 5,053 | 0.1117 | 0.1078 | +0.0039 | 151/200 |
| A | ZL | `true_adj_lag2_no_same_head` | 2 | 4,375 | 0.1246 | 0.1199 | +0.0047 | 165/200 |
| A | IT | `true_adj_interior_i>=2_L1` | 1 | 4,939 | 0.1089 | 0.1104 | -0.0015 | 76/200 |
| A | IT | `true_adj_lag2_no_same_head` | 2 | 4,270 | 0.1256 | 0.1228 | +0.0027 | 132/200 |

- **Decomposition in Currier B:** Roughly 40% (`+0.0117` ZL / `+0.0124` IT) of the column-null excess persists at `lag+2` (line/paragraph-level ending locality), while `lag+1` is `2.5×` larger in ZL and `2.2×` larger in IT (`+0.0294 / +0.0276` b), leaving **at most** `~0.015–0.018` bits attributable to strictly adjacent 1-word coupling (since locality itself may decay with distance) on interior gaps `i >= 2` without same-`HEAD` repeats.
- **Currier A:** On interior gaps `i >= 2`, both `lag+1` (`151/200` ZL, `76/200` IT) and `lag+2` vanish.

## 2. Forward `e >= 2` After `-ol/-or` vs `-al/-ar` and Previous-Word Frame Controls (`oa_forward_e.tsv`, `hands.tsv`)

Stratified by `(page, line_pos_bucket, HEAD[i])` with exact repeats excluded and `500×` exact within-stratum permutations, plus length splits and exact previous-word frame controls (`prev_frame`: replacing final `ol/al → Vl`, `or/ar → Vr`, matching `qokol/qokal`, `otol/otal`, `dol/dal`, `ol/al`, `or/ar`):

| Source (B) | `fwd_all` | `fwd_e_prev_0` | `short_prev<=3` | `long_prev>=4` | `(page, prev_frame)` | `(page, HEAD, prev_frame)` | `bwd_reverse` | `fwd_lag2` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **ZL** | **+9.92 pp** (`z=+4.02`, `p=0.002`) | **+10.95 pp** (`z=+3.72`, `p=0.002`) | +11.81 pp (`p=0.020`) | +7.70 pp (`p=0.044`) | +8.96 pp (`z=+1.90`, `p=0.074`, `n=436`) | +6.53 pp (`p=0.373`, `n=129`) | +2.77 pp (`p=0.34`) | +3.38 pp (`p=0.28`) |
| **IT** | **+11.22 pp** (`z=+4.61`, `p=0.002`) | **+13.12 pp** (`z=+4.63`, `p=0.002`) | +14.08 pp (`p=0.004`) | +8.94 pp (`p=0.006`) | **+11.13 pp** (`z=+2.48`, `p=0.020`, `n=467`) | +5.59 pp (`p=0.513`, `n=137`) | +1.37 pp (`p=0.64`) | +0.76 pp (`p=0.80`) |
| **ZL∩IT** | **+9.94 pp** (`z=+2.94`, `p=0.002`) | **+10.90 pp** (`z=+2.75`, `p=0.004`) | +14.33 pp (`p=0.070`) | +8.05 pp (`p=0.084`) | +10.93 pp (`z=+1.60`, `p=0.128`, `n=216`) | -3.66 pp (`p=0.866`, `n=57`) | -1.87 pp (`p=0.61`) | -1.46 pp (`p=0.72`) |

- **Split by ending consonant and agreed subset:** In `ZL` and `IT`, both `ol vs al` (`+9.49 pp p=0.010` ZL; `+9.19 pp p=0.010` IT) and `or vs ar` (`+10.92 pp p=0.012` ZL; `+10.26 pp p=0.020` IT) are positive; on the smaller firm `ZL∩IT` subset only pooled totals (`fwd_all`, `fwd_e_prev_0`, `i>=2`) reach `p < 0.01`, while `ol vs al` (`+7.88 pp, p=0.132`) does not and `or vs ar` (`+12.88 pp, p=0.048`) is marginal (`n=180`).
- **By hand (`hands.tsv`, Currier B):** The signal is carried primarily by **Hand 2** (`+14.01 pp z=+4.09 p=0.0020` ZL; `+14.22 pp z=+4.21 p=0.0020` IT). **Hand 3** is weaker (`+6.77 pp z=+1.81 p=0.0918` ZL; `+8.82 pp z=+2.42 p=0.0180` IT), and Hand 5 is tiny (`n=33/30`, `+2.43/+5.26 pp`).
- **Shape vs. pure vowel limit:** Both short predecessors (`ol/qol/or` vs `al/qal/ar`, `len<=3`) and longer predecessors (`qokol/otol/dol` vs `qokal/otal/dal`, `len>=4`) are individually positive in `ZL` and `IT`, and `(page, prev_frame)` stays `+8.96 pp (p=0.074)` ZL / `+11.13 pp (p=0.020)` IT. However, adding `HEAD[i]` on top of exact `prev_frame` drops usable counts to `n=129–137` (`ZL∩IT n=57`) where significance disappears — so isolating a pure `o` vs `a` vowel effect completely from predecessor word shape remains undecided.
- **Currier A:** Absent (`ZL -0.57 pp, p=0.98`; `IT +0.26 pp, p=0.98`; `ZL∩IT -8.68 pp, p=0.31`).

## 3. Physical `f57v` Ring Inventory (`box.wheel`, `wheel_inventory.tsv`)

Querying `box.wheel.Wheel()` directly records the positions of `o`, `e`, `l`, `r`, `al`, and `ar` on `f57v`:
- **Ring 2 (68 items = `4 × 17`):** carries `o` (`4×`, slot `0`), `l` (`4×`, slot `1`), `d` (`4×`, slot `2`), `r` (`4×`, slot `3`), `y` (`4×`, slot `14`), and `e` (`4×`, slot `15`, two steps from `o`), and zero standalone `a`.
- **Rings 1, 3, 4:** `al` and `ar` occur inside word/composite items (`ar` exact at Ring 1[4] and Ring 4[18]; `a` exact once at Ring 1[30]), while `o` appears standalone on every ring (`4×` Ring 1, `4×` Ring 2, `2×` Ring 3, `2×` Ring 4).

## 4. Reversible Planted Latin Control (`planted.tsv`)

A 100% round-trip verified two-step Latin cipher (289/289 head+ending pairs verified collision-free; 40,000 folded Caesar letters) confirms detector specificity:
- `planted_oa_switch_on`: `RT=OK`, `fwd = +88.92 pp (z=+10.32, p=0.0050)`, `bwd = -2.52 pp (z=-0.44)`, `lag2 = +0.04 pp (z=+0.01)`.
- `planted_oa_switch_off`: `RT=OK`, `fwd = +2.00 pp (z=+0.56, p=0.7512)`.

## 5. Honest Scope Limits

1. Part 1 narrows `I606` rather than closing it: `~40%` of the column-null excess is shared at `lag+2` (line/paragraph locality), with a `2.2–2.5×` larger adjacent `lag+1` component on true neighbors in Currier B.
2. Part 2 is primarily a Hand 2 Currier B trace, undecided on exact `(page, HEAD, prev_frame)` due to sparse strata (`n=129–137`), undecided between a carried state switch and a lookahead choice, and does not construct a wheel reader.
