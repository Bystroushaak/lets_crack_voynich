# Does the hook on sh leave a device-state trace across the space? (I605)

```toml
datum = "2026-12-19"
jmeno = "sh_forward_qo"
rodina = "neon"
co = "Measure the one-word forward trace across the space after initial sh vs ch on the following word's initial qo-, continuing from I604."
otazka = "While I604 found that incoming hand states fail to distinguish sh from ch, does sh leave a directional trace of device state across the space into the following word's opening?"
mira = "Mantel-Haenszel risk difference (sh - ch) on P(next word begins with qo), stratified by page, line position, word ending and exact remainder, plus 500 within-stratum permutations."
nula = "Within-stratum sh/ch permutation, backward check on the preceding word w[i-1], lag+2 check on w[i+2], line-initial i=0 check, and planted two-step cipher with switch on vs off."
kontrola = "Both transcriptions (ZL, IT), firm agreed boundaries (ZL∩IT), all seven language/hand groups separately, internal sh vs ch, and reversible planted Latin round-trip control. Limit: does not decide between a one-word carried state switch and a mark written looking ahead to the next word."
skript = "data/results/2026-12-19_sh_forward_qo/sh_forward.py"
verdikt = "positive"
vysledek = "Across interior words, initial sh vs ch leaves a one-word forward trace of device state across the space raising next-word qo- by +14.35 pp in B (z=+8.89, p=0.002) and +10.72 pp in A (z=+5.49, p=0.002) under page+position+ending stratification, holding in ZL, IT, firm ZL∩IT, and all 7/7 hand groups; backward difference is negative (-3.99 / -2.60 pp) and lag+2 vanishes (+1.63 / +0.72 pp). Open limit: it is not decided whether sh is a one-word state switch or a mark written ahead."
fakta = ["I605"]
skripty = ["data/results/2026-12-19_sh_forward_qo/sh_forward.py"]
soubory = ["summary.tsv", "stratified.tsv", "hands.tsv", "next_classes.tsv", "examples.tsv", "planted.tsv"]
data_v_gitu = true
vyplneno = "19 Dec 2026"
```

[Earlier test on the incoming side (I604)](../2026-12-19_pointer_marked/README.md)

## Motivation

In [I604](../2026-12-19_pointer_marked/README.md), Astra tested whether the incoming wheel state before a bench predicts the hook (`sh` vs `ch`) and found a negative result: adjacent lines `f76v.13–14` share eleven incoming settings yet write `qol sheedy` and `qol cheedy`. Looking right instead of left — directly on the same line `f76v.13` (`sheedy qol`) and on `f58r` facing the `f57v` wheel (`shal qopaim`, `sheody qokalchar`, `shokalol qokaly`, `sheol qokor`, `sheol qockhy`) — shows a sharp one-word directional jump: words with `sh` are followed by `qo-` far more often than otherwise identical words with `ch`.

## Main result across ZL, IT and firm agreed boundaries (ZL∩IT)

For every interior word (`1 <= i <= L-2`) starting with `sh` or `ch`, we compare `P(w[i+1] starts with qo)` (`fwd`) against `P(w[i-1] starts with qo)` (`bwd`) and `P(w[i+2] starts with qo)` (`lag2`). Stratification holds `(page, line-position bucket, final unit)` (`MH ppe`) or `(page, line-position bucket, exact word remainder)` (`MH ppt`) fixed, with 500 exact within-stratum permutations (`summary.tsv`).

| Source | Lang | n(sh) / n(ch) | fwd raw | MH (page,pos,end) | perm p | MH (page,pos,exact tail) | perm p | bwd MH | lag+2 raw | i=0 raw | cross-line | internal sh |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ZL | B | 1825 / 3026 | +16.98 pp | **+14.35 pp** (z=+8.89) | 0.0020 | **+12.27 pp** (z=+5.03) | 0.0020 | -3.99 pp | +1.63 pp | +0.41 pp | +3.94 pp | +14.45 pp |
| ZL | A | 827 / 1852 | +10.74 pp | **+10.72 pp** (z=+5.49) | 0.0020 | **+7.47 pp** (z=+2.62) | 0.0080 | -2.60 pp | +0.72 pp | -1.99 pp | +1.20 pp | +2.61 pp |
| IT | B | 1825 / 2973 | +16.46 pp | **+13.71 pp** (z=+8.47) | 0.0020 | **+10.84 pp** (z=+4.43) | 0.0020 | -3.41 pp | +1.05 pp | +5.64 pp | +3.05 pp | +14.72 pp |
| IT | A | 829 / 1811 | +10.17 pp | **+11.07 pp** (z=+5.61) | 0.0020 | **+9.88 pp** (z=+3.56) | 0.0020 | -2.80 pp | +1.36 pp | -1.85 pp | +2.91 pp | +1.54 pp |
| ZL∩IT | B | 925 / 1590 | +20.06 pp | **+14.38 pp** (z=+6.25) | 0.0020 | **+8.89 pp** (z=+2.52) | 0.0080 | -4.81 pp | +0.98 pp | +8.28 pp | +4.29 pp | +11.72 pp |
| ZL∩IT | A | 394 / 862 | +10.97 pp | **+9.23 pp** (z=+3.21) | 0.0020 | **+8.36 pp** (z=+2.10) | 0.0339 | -5.09 pp | +2.08 pp | -1.26 pp | +5.09 pp | -2.34 pp |

Adding the previous word's final unit to the stratum (`page+pos+end+prev_last`, `stratified.tsv`) still leaves `+12.11 pp (z=+5.54, N=2036)` in Currier B and `+12.00 pp (z=+3.70, N=373)` in Currier A (ZL).

## Consistent across all seven language/hand groups

All 7/7 groups have a positive forward sign in both `ZL` and `IT`, while the backward check stays near zero or negative (`hands.tsv`). The smaller `A_H3` group (`n = 151`, which includes `f58r` facing `f57v`) also stays positive in both transcriptions (`+29.46 pp` ZL, `+20.32 pp` IT).

| Group | n(ZL) | ZL MH (page,pos,end) | ZL MH (page,exact tail) | IT MH (page,pos,end) | IT MH (page,exact tail) | ZL bwd MH |
|---|---:|---:|---:|---:|---:|---:|
| A_H1 | 2528 | +9.04 pp (z=+4.52) | +11.16 pp (z=+4.76) | +10.23 pp (z=+5.04) | +11.55 pp (z=+5.03) | -1.88 pp |
| A_H3 | 151 | +29.46 pp (z=+3.67) | +41.80 pp (z=+3.45) | +20.32 pp (z=+2.58) | +38.02 pp (z=+2.91) | -10.59 pp |
| B_H2 | 2220 | +14.49 pp (z=+6.24) | +13.24 pp (z=+4.72) | +13.21 pp (z=+5.67) | +11.60 pp (z=+4.14) | -6.50 pp |
| B_H3 | 2306 | +14.94 pp (z=+6.23) | +17.00 pp (z=+5.48) | +14.81 pp (z=+6.14) | +14.76 pp (z=+4.78) | -0.88 pp |
| B_H5 | 207 | +6.98 pp (z=+1.10) | +4.85 pp (z=+0.41) | +6.39 pp (z=+1.05) | +3.36 pp (z=+0.34) | -10.34 pp |
| B_H- | 113 | +11.07 pp (z=+0.77) | +35.09 pp (z=+2.31) | +18.12 pp (z=+1.21) | +36.00 pp (z=+2.19) | +3.50 pp |
| -_H4 | 105 | +16.88 pp (z=+1.55) | +11.11 pp (z=+0.58) | +18.92 pp (z=+1.71) | +10.20 pp (z=+0.58) | -4.70 pp |

## What exactly changes on the next word

The contrast is sharpest on `-l/-r` endings (`chol/chor` vs `shol/shor`), where the final unit normally suppresses `qo-`. Across both languages, `sh` multiplies next-word `qoK` by **3.4–4.1×**, roughly doubles `sh`, cuts `ch` in half, and leaves `oK` (`ok-/ot-`) almost untouched (`next_classes.tsv`, ZL):

| Lang / Slice | Bench | n | qoK | qo_oth | oK | bareX | ch | sh | d |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| B / end `-y` | ch | 1815 | 24.46% | 4.41% | 13.22% | 7.22% | 11.52% | 3.80% | 8.93% |
| B / end `-y` | **sh** | 1247 | **38.17%** | 5.77% | 12.51% | 6.09% | **7.86%** | **5.93%** | 4.89% |
| B / end `-l/-r` | ch | 672 | 7.29% | 1.64% | 12.95% | 10.86% | 20.54% | 7.29% | 3.87% |
| B / end `-l/-r` | **sh** | 312 | **24.68%** | 2.56% | 12.82% | 10.90% | **9.94%** | **14.74%** | 3.85% |
| A / end `-l/-r` | ch | 763 | 3.41% | 1.44% | 9.04% | 3.15% | 28.83% | 6.42% | 16.51% |
| A / end `-l/-r` | **sh** | 291 | **14.09%** | 3.44% | 6.87% | 7.22% | **13.06%** | **16.15%** | 12.37% |

In Currier B, the same jump also appears when `sh` occurs **inside** the word (`lsh/osh/dsh` vs `lch/och/dch`): `+14.45 pp` in ZL (`41.7%` vs `27.3%`) and `+14.72 pp` in IT (`40.8%` vs `26.1%`).

## Planted reversible control

A reversible two-step (2-letter/word) cipher on 46,000 letters of Latin Caesar (`planted.tsv`, 100% round-trip verified) confirms the detector's specificity and highlights a mechanical constraint:

| Variant | Round-trip | fwd MH | bwd MH | `-l/-r` fwd MH |
|---|---:|---:|---:|---:|
| `planted_sh_switch_on` (sh forces `qo`-heavy state for 1 word) | OK | +7.54 pp (z=+4.61) | -4.83 pp (z=-3.26) | **+58.60 pp** (z=+7.01) |
| `planted_sh_switch_off` (seam depends only on word ending) | OK | +1.53 pp (z=+1.02) | -4.07 pp (z=-2.84) | -5.38 pp (z=-1.81) |
| `planted_sh_switch_rot` (uniform +1/word rotation with fixed `qo` slot count) | OK | +0.28 pp (z=+0.15) | -1.03 pp (z=-0.47) | +4.12 pp (z=+0.65) |
| `planted_null_rot` (uniform +1/word rotation, no switch) | OK | +2.21 pp (z=+1.17) | -0.93 pp (z=-0.41) | +6.37 pp (z=+0.95) |

The `planted_sh_switch_rot` control shows why the manuscript effect is informative for wheel construction: merely reordering a fixed number of `qo` slots under uniform rotation cancels out; for `sh` to raise next-word `qo-` across all endings (especially `-l/-r`), the hook either acts as a **one-word state switch** into a `qo`-rich reading mode/quadrant (or a **one-word lookahead mark** drawn when the next word will start with `qo-` or `sh-`), active inside the line (`i >= 1`) and suppressed at line start (`i = 0`) and across line breaks.
