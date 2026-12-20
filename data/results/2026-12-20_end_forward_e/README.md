# Does an ending vowel o vs a leave a device-state trace on the next word's e-count? (I607)

```toml
datum = "2026-12-20"
jmeno = "end_forward_e"
rodina = "neon"
co = "Resolve the open I606 cross-space ending control with column-position-preserving and no-repeat nulls, and measure the directional one-word device-state trace from final -ol/-or vs -al/-ar to next-word e_run >= 2."
otazka = "Does I(END_i; END_QUAD[i-1] | HEAD_i) survive exact-column-position shuffles without adjacent repeats on interior gaps i>=2, and does final -ol/-or vs -al/-ar leave a one-word forward trace raising P(e_run >= 2 | e_run >= 1) on the next word?"
mira = "Exact-column-position within-page conditional MI I(END_i; END_QUAD[i-1] | HEAD_i) across 200 shuffles, and Mantel-Haenszel risk difference (-ol/-or minus -al/-ar) on P(e_run >= 2 | e_run >= 1) stratified by (page, line_pos, HEAD[i]) with 500 exact permutations."
nula = "200 exact-column-position shuffles within each page (preserving line position, line lengths, and page vocabulary), no-exact-repeat and no-same-HEAD-repeat slices, e_run(w[i-1]) == 0 slice, backward and lag+2 checks, and reversible planted Latin control."
kontrola = "Both transcriptions (ZL, IT), firm agreed boundaries (ZL∩IT), Currier B and A separately, hands separately, ol vs al and or vs ar separately, gap 0->1 vs i>=2, box.wheel ring inventory of o/e/l/r/al/ar, and 100% round-trip planted Latin (289/289 pair check). Limit: documents a device-state trace across the space in Currier B (absent in Currier A); does not decide between a one-word carried state switch and a mark written looking ahead, and does not build a full wheel reader."
skript = "data/results/2026-12-20_end_forward_e/end_forward_e.py"
verdikt = "positive"
vysledek = "In Currier B, I(END_i; END_QUAD[i-1] | HEAD_i) beats 200/200 exact-column-position shuffles in both ZL and IT even after removing all same-HEAD repeats (+0.0269 ZL, +0.0262 IT) and on interior gaps i>=2 (+0.0245 ZL, +0.0254 IT); in Currier A interior i>=2 vanishes. Specifically, final -ol/-or vs -al/-ar leaves a one-word forward trace in Currier B raising next-word P(e>=2 | e>=1) by +9.92 pp in ZL (z=+4.02, p=0.0020), +11.22 pp in IT (z=+4.61, p=0.0020), and +9.94 pp in ZL∩IT (z=+2.94, p=0.0020), holding when w[i-1] has zero e (+10.95/+13.12/+10.90 pp) while backward (+2.77/+1.37 pp) and lag+2 (+3.38/+0.76 pp) vanish; Currier A shows no effect (-0.57/+0.26 pp)."
fakta = ["I607"]
skripty = ["data/results/2026-12-20_end_forward_e/end_forward_e.py"]
soubory = ["plan.md", "cmi_col_control.tsv", "oa_forward_e.tsv", "hands.tsv", "examples.tsv", "wheel_inventory.tsv", "planted.tsv"]
data_v_gitu = true
vyplneno = "20 Dec 2026"
```

Pre-registered in [plan.md](plan.md) before writing [end_forward_e.py](end_forward_e.py). Follows directly from the open control note in [I606](../2026-12-20_twotrack_quadrants/README.md) and compares directly with [I603](../2026-12-18_pointer_runs/README.md) and [I605](../2026-12-19_sh_forward_qo/README.md).

## 1. Resolving the Open `I606` Control (`cmi_col_control.tsv`)

Shuffling words strictly within `(page, exact column index i)` preserves exact line position, exact line lengths, and exact page vocabulary (`200×` draws). Excluding adjacent exact repeats (`w[i] == w[i-1]`) and all adjacent same-`HEAD` repeats (`HEAD[i] == HEAD[i-1]`, removing `qokeedy qokeedy` etc.) shows a sharp Currier B vs. Currier A split:

| Lang | Source | Slice | N | `real_cmi` | `col_shuf` | Delta | Beat `/200` |
|---|---|---|---:|---:|---:|---:|---:|
| B | ZL | `no_exact_repeat` | 17,513 | 0.0618 | 0.0388 | **+0.0231** | **200/200** |
| B | ZL | `no_same_head_repeat` | 15,415 | 0.0709 | 0.0439 | **+0.0269** | **200/200** |
| B | ZL | `only_gap_0_1` | 2,451 | 0.2248 | 0.2199 | +0.0049 | 139/200 |
| B | ZL | `only_interior_i>=2` | 15,062 | 0.0693 | 0.0448 | **+0.0245** | **200/200** |
| B | IT | `no_exact_repeat` | 17,400 | 0.0623 | 0.0390 | **+0.0233** | **200/200** |
| B | IT | `no_same_head_repeat` | 15,305 | 0.0703 | 0.0441 | **+0.0262** | **200/200** |
| B | IT | `only_gap_0_1` | 2,440 | 0.2308 | 0.2217 | +0.0091 | 168/200 |
| B | IT | `only_interior_i>=2` | 14,960 | 0.0703 | 0.0449 | **+0.0254** | **200/200** |
| A | ZL | `only_gap_0_1` | 1,505 | 0.2697 | 0.2394 | +0.0303 | 199/200 |
| A | ZL | `only_interior_i>=2` | 5,722 | 0.0982 | 0.0956 | +0.0026 | 141/200 |
| A | IT | `only_gap_0_1` | 1,506 | 0.2705 | 0.2482 | +0.0223 | 192/200 |
| A | IT | `only_interior_i>=2` | 5,549 | 0.0988 | 0.0973 | +0.0014 | 122/200 |

In **Currier B**, unlike `I603`, the cross-space ending trace lives on **interior gaps `i >= 2` (`200/200` in both `ZL` and `IT`)** and grows slightly stronger after removing all same-`HEAD` repeats. In **Currier A**, the excess is confined to gap `0->1` and vanishes on `i >= 2`.

## 2. Directional Trace: `-ol/-or` vs `-al/-ar` → `e >= 2` (`oa_forward_e.tsv`, `hands.tsv`)

Stratified by `(page, line_pos_bucket, HEAD[i])` with exact repeats excluded and `500×` exact within-stratum permutations:

| Source (B) | `fwd_all` | `fwd_e_prev_0` (`w[i-1]` has no `e`) | `ol vs al` | `or vs ar` | `i >= 2` | `edy vs eedy` | `bwd_reverse` | `fwd_lag2` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **ZL** | **+9.92 pp** (`z=+4.02`, `p=0.002`) | **+10.95 pp** (`z=+3.72`, `p=0.002`) | +9.49 pp (`p=0.006`) | +10.92 pp (`p=0.024`) | **+9.89 pp** (`z=+3.70`) | +13.24 pp (`p=0.002`) | +2.77 pp (`p=0.28`) | +3.38 pp (`p=0.24`) |
| **IT** | **+11.22 pp** (`z=+4.61`, `p=0.002`) | **+13.12 pp** (`z=+4.63`, `p=0.002`) | +9.19 pp (`p=0.008`) | +10.26 pp (`p=0.022`) | **+10.71 pp** (`z=+4.06`) | +11.71 pp (`p=0.004`) | +1.37 pp (`p=0.60`) | +0.76 pp (`p=0.76`) |
| **ZL∩IT** | **+9.94 pp** (`z=+2.94`, `p=0.002`) | **+10.90 pp** (`z=+2.75`, `p=0.004`) | +7.88 pp (`p=0.12`) | +12.88 pp (`p=0.08`) | **+9.44 pp** (`z=+2.60`) | +10.30 pp (`p=0.08`) | -1.87 pp (`p=0.63`) | -1.46 pp (`p=0.73`) |

- **By hand (`hands.tsv`, Currier B):** Hand 2 is `+14.01 pp (z=+4.09, p=0.0020)` in `ZL` and `+14.22 pp (z=+4.21, p=0.0020)` in `IT`; Hand 3 is `+6.77 pp (z=+1.81, p=0.0918)` in `ZL` and `+8.82 pp (z=+2.42, p=0.0180)` in `IT`; Hand 5 (`n=33/30`) is `+2.43/+5.26 pp`.
- **Currier A:** Absent (`ZL -0.57 pp, p=0.98`; `IT +0.26 pp, p=0.98`; `ZL∩IT -8.68 pp, p=0.31`). Unlike `I605` (`sh -> qo`), this trace is specific to Currier B.
- **No `ee -> ee` carryover:** Restricting to `w[i-1]` containing **zero** `e` signs (`ol, qol, qokol, or` vs `al, qokal, dal, okal, ar`) leaves the effect slightly stronger (`+10.95 pp` ZL, `+13.12 pp` IT, `+10.90 pp` ZL∩IT).

## 3. Physical `f57v` Ring Inventory (`box.wheel`, `wheel_inventory.tsv`)

Querying `box.wheel.Wheel()` directly shows a stark structural asymmetry between `o` and `a` on `f57v`:
- **Ring 2 (68 items = `4 × 17`):** carries `o` (`4×`, slot `0`), `l` (`4×`, slot `1`), `d` (`4×`, slot `2`), `r` (`4×`, slot `3`), `y` (`4×`, slot `14`), and `e` (`4×`, slot `15`, two steps from `o`) — and **zero standalone `a`**.
- **Rings 1, 3, 4:** `al` and `ar` live inside word/composite items (`ar` exact at Ring 1[4] and Ring 4[18]; `a` exact only once at Ring 1[30]), while `o` appears standalone on every ring (`4×` Ring 1, `4×` Ring 2, `2×` Ring 3, `2×` Ring 4).

## 4. Reversible Planted Latin Control (`planted.tsv`)

A 100% round-trip verified two-step Latin cipher (289/289 head+ending pairs verified collision-free; 40,000 folded Caesar letters) confirms detector specificity:
- `planted_oa_switch_on`: `RT=OK`, `fwd = +88.92 pp (z=+10.32, p=0.0050)`, `bwd = -2.52 pp (z=-0.44)`, `lag2 = +0.04 pp (z=+0.01)`.
- `planted_oa_switch_off`: `RT=OK`, `fwd = +2.00 pp (z=+0.56, p=0.7512)`.

## 5. Honest Scope Limits

1. This documents a second independent one-word forward device-state trace across the space in Currier B (orthogonal to `I605`, which acts on `HEAD[i]`, whereas `I607` acts on `e_run` at fixed `HEAD[i]`).
2. As in `I605`, the measurement does not decide between a one-word carried state switch triggered by `-ol/-or` and a vowel choice written looking ahead to an upcoming `ee` word, and does not yet construct a full `f57v` wheel reader.
