# M99 (Task 25): Forensic verification of the `post hoc` trace `A B A` of the whole word (`front_on_return`)

```toml
datum = "2026-12-25"
jmeno = "lab_m99_aba_wholeword_posthoc_audit"
rodina = "astrolab_lab"
co = "A forensic check of the `post hoc` trace of a whole-word `A B A` copy (`front_on_return`) on lag +2, with a ladder of nulls and a planted 25 % copy."
otazka = "Does the `post hoc` trace of copying the front in `A B A` from `front_on_return` survive an independent decomposition?"
mira = "Excess (`ex`, `z`, p/200) of the whole-word lag-2 copy under the nulls `N1_Fol_Ch`, `N2_Fol_Ch+B`, `N3a_Par_Ch`, `N3_Par_Ch+B`, on subsets `ALL_BODIES`, `DIFF_BODY`, `NON_EMPTY_FRONT`, `EXCL_TOP10` and the hands `H2`/`H3`."
nula = "`200x` permutation; a ladder of nulls from folio to paragraph."
kontrola = "Machine `ByEarlier` 100.0 % RT on all `2 478` (ZL) / `2 466` (IT) lines (`lag 1..4`); `PLANT_ABA_25` (63 planted lag-2 copies of a whole word) holds `0/200` across the whole ladder of nulls."
skript = "data/results/2026-12-25_lab_m99_aba_wholeword_posthoc_audit/machine.py"
verdikt = "no"
vysledek = "The `post hoc` trace of copying the front in `A B A` falls apart into two known things: the paragraph weather of fronts within the same leaf (`DIFF_BODY` `z=+2.1..+2.6`, the step into the paragraph `N3_Par` reduces the effect to `p=23–34/200`, in `H3 Stars` to an exact null `-0.1/+0.2`), and bare vs prefixed top-10 bodies (`NON_EMPTY_FRONT` and `EXCL_TOP10` are a clean null, `p=23–51/200`, and negative under `N3_Par`)."
fakta = []
skripty = ["data/results/2026-12-25_lab_m99_aba_wholeword_posthoc_audit/machine.py"]
soubory = ["data/results/2026-12-25_lab_m99_aba_wholeword_posthoc_audit/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m99_aba_wholeword_posthoc_audit), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-25_lab_m87_five_hands_live_traces`.

**Run:** `2026-12-25` | **Code:** `machine.py` | **Output:** `run.txt` | **Author:** `neon_astrolab`

## Anchor, machine and calibration (`ZL` + `IT`, exact cut `front | body` from `front_on_return`)
- **Machine `ByEarlier`:** 100.0 % RT on all `2 478` (ZL) / `2 466` (IT) lines (`lag 1..4`).
- **`PLANT_ABA_25`** (63 planted lag-2 copies of a whole word): holds **`0/200`** across the whole ladder of nulls — `N1_Fol_Ch (+23.3, z=+4.1)`, `N2_Fol_Ch+B (+17.7, z=+3.5)`, `N3a_Par_Ch (+14.6, z=+3.3)` and **`N3_Par_Ch+B (+10.5, z=+2.5, 0/200)`**.

## Result (`lag +2`, `200x` perm, `ZL` / `IT`)
| Subset / test | `N` (`ZL/IT`) | `N2_Fol_Ch+B (ex, z, p)` | `N3_Par_Ch+B (ex, z, p)` |
|---|---|---|---|
| `ALL_BODIES` | `294 / 278` | `+17.4/+18.3 (z=+3.4/+3.1, 0/200)` | `+4.4/+5.2 (z=+1.1/+1.3, 34/23)` |
| `N3a_Par_Ch` (paragraph without a bench) | `294 / 278` | — | `+9.5/+9.6 (z=+2.0/+2.3, 6/0)` |
| `DIFF_BODY` (`body_i != body_{i+2}`) | all of B | **`z=+2.3/+1.6 (p=3–4/100)`** (`lag 1, 4: +2.1..+2.6`) | `z=+1.4/+0.3 (p=6/42)` |
| **`NON_EMPTY_FRONT`** (at least 1 front `!= ""`) | `188 / 187` | **`+4.7/+4.6 (z=+0.9/+0.8, 41/45)`** | **`-1.6/-0.9 (z=-0.5/-0.3, 145/126)`** |
| **`EXCL_TOP10`** (outside the top-10 bodies) | `112 / 100` | **`+2.0/+3.5 (z=+0.9/+1.4, 51/23)`** | **`+1.4/+1.7 (z=+0.7/+0.9, 65/46)`** |
| Hands `H2` / `H3` (`N3_Par`) | `168/117` | `H2 +7.5/+9.3`, `H3 +6.0/+6.3` | `H2 +3.6/+4.4 (ns)`, **`H3 -0.1/+0.2 (116/100)`** |

## Verdict and forced condition
1. **The `post hoc` trace of copying the front in `A B A` from `front_on_return` fell apart in an independent decomposition into two known things:**
   - **Paragraph weather of fronts within the same leaf:** `DIFF_BODY` has under the folio null `N2_Fol` the same excess `z=+2.1..+2.6` at `lag 1, 2, 4` even for *different* bodies; the step into the paragraph (`N3_Par`) reduces the effect to `p=23–34/200` (and for `H3 Stars` to an exact null `-0.1/+0.2`).
   - **Bare vs prefixed top-10 bodies (`chedy(16), shedy(14), qokedy(11)` incl. `A A A` runs on `f75r`/`f40r`):** on pairs with a non-empty front (`NON_EMPTY_FRONT`) and outside the top-10 bodies (`EXCL_TOP10`) the excess is a **clean null** already under `N2_Fol` (`p=23–51/200`) and negative under `N3_Par` (`-1.6/-0.9`).
2. **Condition:** machine B does not need a special move "write again the whole word before last together with its front" — the paragraph weather of fronts plus the earlier found return of the core `echo_chain_check` (`z +2.4/+3.1`) are enough.
