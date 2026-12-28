# M97 (Task 24): Dissection of `Lag+1 SHORT(<=3) → SHORT(<=3)` — split words vs `{o,a}{l,r}` pairs

```toml
datum = "2026-12-25"
jmeno = "lab_m97_short_pair_split_vs_move"
rodina = "astrolab_lab"
co = "A dissection of the `SHORT→SHORT` lag-1 signal, comparing split words against pairs of short `-l/-r` syllables, with two 100 % RT plants."
otazka = "Is the `SHORT(<=3) → SHORT(<=3)` lag-1 signal in Currier B made of split words (valid joins) or of pairs `{o,a}{l,r}` of short syllables?"
mira = "`Len_ex`, `S→S_ex` (pp), `JoinV2%`, `PME%`, `AA%` and `Len_ex` after the ablation (merging all attested joins), p/100, for `ZL` + `IT`, `BODY_INTERIOR` without edges and `<->`, hands `H1–H3`."
nula = "`100x` permutation; the input-free `M66_0PT_EVEN`."
kontrola = "100 % RT plants `PLANT_SPLIT_WORD` (367 split words: the ablation by merging valid joins erases both signals, `Len +0.017 p=10`, `S→S +1.18 p=12`) and `PLANT_SHORT_PAIR` (294 independent short pairs: survives the ablation, `Len +0.061`, `S→S +6.66 pp (0/100)`)."
skript = "data/results/2026-12-25_lab_m97_short_pair_split_vs_move/machine.py"
verdikt = "partly"
vysledek = "Currier A (`H1`) and Currier B (`H2/H3`) split: in A short pairs carry valid `P|M|E` joins (`PME +6.7/+5.4 pp`, `AA 1.0–1.7 %` = split words); in B the signal survives merging all attested joins (`+0.055/+0.058, 0/100`) and `PME_Valid` is null (`IT p=34/100`), the bulk being unjoinable neighbouring pairs of short `-l/-r` syllables with a `7–11×` excess of exact `AA` repeats (`6.9–10.1 %` vs `0.92 %` in the book)."
fakta = []
skripty = ["data/results/2026-12-25_lab_m97_short_pair_split_vs_move/machine.py"]
soubory = ["data/results/2026-12-25_lab_m97_short_pair_split_vs_move/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m97_short_pair_split_vs_move), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-24_lab_m65_inline_drawing_breaks`, `2026-12-24_lab_m77_enigma_depth_3_4_rings`, `2026-12-25_lab_m87_five_hands_live_traces`.

**Run:** `2026-12-25` | **Code:** `machine.py` | **Output:** `run.txt` | **Author:** `neon_astrolab`

## Anchor and calibration (100 % RT, blind `EVEN` Currier B, `ZL`+`IT`, `100x` perm)
- Anchors from the scans: `f66r.68: dal dol`, `f66r.69: oky ol`, `f85r1.14: dar al`, `f85r1.26: dar s ain`.
- **`PLANT_SPLIT_WORD`** (100 % RT, 367 split words): `Len_ex +0.076`, `S→S +7.32 pp (0/100)`, `JoinV2 56.0 % (+24.4 pp 0/100)`, `PME_Valid 50.0 % (+9.9 pp 0/100)`, `AA 0.3 %`; the ablation by merging valid joins erases both signals (`Len +0.017 p=10`, `S→S +1.18 p=12`).
- **`PLANT_SHORT_PAIR`** (100 % RT, 294 independent short pairs): `Len_ex +0.083`, `S→S +8.28 pp (0/100)`, `JoinV2 16.3 % (-0.6 pp)`, `PME_Valid 8.5 % (-0.3 pp)`; after the ablation `Len +0.061`, `S→S +6.66 pp (0/100)` survive.

## Result (`ZL` + `IT`, `BODY_INTERIOR` without edges and `<->`, hands `H1–H3`)
| Corpus | `N_SS` | `Len_ex (p)` | `S→S_ex (p)` | `JoinV2%` (`exAB`) | `PME%` (`exAB`) | `AA%` | `Len_ex` after the ablation |
|---|---|---|---|---|---|---|---|
| `M66_0PT_EVEN` | 173 | `+0.023 (3)` | `+1.13 pp (20)` | `11.0 % (-2.2)` | `3.5 % (-2.9)` | `0.6 %` | — |
| `CURRIER_B_ZL` | 203 | **`+0.079 (0)`** | **`+5.73 pp (0)`** | `35.0 % (+11.6, 0)` | `12.3 % (+1.4, 12)` | **`6.9 %`** | **`+0.055 (0/100)`** |
| `CURRIER_B_IT` | 158 | **`+0.079 (0)`** | **`+6.49 pp (0)`** | `34.2 % (+6.9, 1)` | `7.0 % (+0.6, 34)` | **`10.1 %`** | **`+0.058 (0/100)`** |
| `H1 (A) ZL/IT` | 97/59 | `+0.080/+0.066` | `+2.88/+1.40 pp` | `29.9/27.1 % (+13.7/+11.4, 0)` | **`36.1/27.1 % (+6.7/+5.4)`** | `1.0/1.7 %` | — |
| `H2/H3 (B) IT` | 96/64 | `+0.091/+0.086` | `+7.30/+7.61 pp` | `21.9/23.4 % (+1.1/+3.9, ns)` | `7.3/4.7 % (+0.6/+0.8, ns)` | **`10.4/9.4 %`** | — |

## Forced condition onward
1. **Currier A (`H1`) vs Currier B (`H2/H3`) split here:** in A short pairs carry valid `P|M|E` joins (`PME +6.7/+5.4 pp`, `AA 1.0–1.7 %` = split words).
2. **In Currier B the signal survives after merging all attested joins (`+0.055/+0.058, 0/100`) and `PME_Valid` is null (`IT p=34/100`):** the overwhelming majority is made of **unjoinable neighbouring pairs of short `-l/-r` syllables `{∅,d,s,q,t}{o,a}{l,r}`** (`ol, al, ar, or, dar, dal, dol, qol`), with a **`7–11×` excess of exact `AA` repeats** (`6.9–10.1 %` vs `0.92 %` in the book: `qol qol`, `ar ar`, `al al`, `dar ol`, `ar al`, `al ar`, `dal dol`).
3. **A condition for the machine of B:** the rule of suppressing `AA` (`0.92 % < ABA`) in B **does not hold for the short `-l/-r` family** — it is, on the contrary, written in pairs one after another (sometimes with a space `ar al`, sometimes without `aral`).
