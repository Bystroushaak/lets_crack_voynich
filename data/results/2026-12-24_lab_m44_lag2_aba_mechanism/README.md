# M44: Within-paragraph analysis of the residual `dL2` (`ABA` on `ME_col`) — a sharp 2-word window of rare-body echoes

```toml
datum = "2026-12-24"
jmeno = "lab_m44_lag2_aba_mechanism"
rodina = "astrolab_lab"
co = "A within-paragraph decomposition of the dL2 residual (ABA on ME_col) in Currier B ZL and IT by lag +1 to +6, against 120 strict within-paragraph shuffles, with the reversible codec M44TwoStepReturnCodec."
otazka = "Where within a paragraph does the lag-2 ABA excess on ME_col come from, and is it carried by echoes of rare bodies?"
mira = "Excess of ME_col matches at lag +1 to +6 over the strict within-paragraph shuffle, split into exact words, mutated forms (w1 != w2) and rare bodies (> top10), with the count of shuffles reaching the observed value."
nula = "120 strict within-paragraph shuffles, which remove all the paragraph jump from M37."
kontrola = "Passed: PLANT_AA_SUPPRESS gives a deep hole at lag +1 (-2.48 pp) and only a weak remainder +0.28 at lag +2..+3, and PLANT_2STEP_RETURN (+1 %) gives a sharp peak only at lag +2 (+1.02 pp, 0/100) including rare bodies (+1.08 pp)."
skript = "data/results/2026-12-24_lab_m44_lag2_aba_mechanism/machine.py"
verdikt = "holds"
vysledek = "Rare bodies (> top10) show +0.45 / +0.44 pp at lag +1 and +0.46 / +0.37 pp at lag +2 (0/120, ZL / IT), cut to +0.07 / +0.06 pp at lag +3; ME_col excess is +1.19 / +1.26 pp at lag +2 and about zero (-0.04 / -0.02 pp) at lag +5."
fakta = []
skripty = ["data/results/2026-12-24_lab_m44_lag2_aba_mechanism/machine.py"]
soubory = ["data/results/2026-12-24_lab_m44_lag2_aba_mechanism/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m44_lag2_aba_mechanism, lab code M44), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchors & corpora:** `f66r_clean` (`33/33` RT), `f85r1_clean` (`35/35` RT), Currier B ZL (`483` paragraphs) + IT (`483`), **120× strict within-paragraph shuffle** (removes all the paragraph jump from M37).
- **Machine:** `M44TwoStepReturnCodec` (100 % reversible, `assert read(write(line)) == line` on `68/68` clean lines).
- **Calibration:** `PLANT_AA_SUPPRESS` gives a deep hole at `lag +1` (`−2.48 pp`) and a weak remainder `+0.28` at `lag +2..+3`; `PLANT_2STEP_RETURN` (+1 %) gives a sharp peak only at `lag +2` (`+1.02 pp`, `0/100`) including rare bodies (`+1.08 pp`).

## Verdict on Currier B (ZL / IT alike, 120× STRICT within-paragraph shuffle)
| `lag` | `ME_col` excess (ZL / IT) | `exact_w` exc | `mut_only` (`w1!=w2`) exc | **Rare bodies (`> top10`) exc** |
|---|---|---|---|---|
| `+1` | **+0.74 / +0.68 pp** (0/120) | +0.12 / +0.13 pp | **+0.61 / +0.55 pp** | **+0.45 / +0.44 pp (0/120)** |
| `+2` | **+1.19 / +1.26 pp** (0/120) | +0.42 / +0.33 pp | **+0.78 / +0.93 pp** | **+0.46 / +0.37 pp (0/120)** |
| `+3` | +0.65 / +0.64 pp (0/120) | +0.23 / +0.28 pp | +0.42 / +0.36 pp | **+0.07 / +0.06 pp (24–30/120, ZERO!)** |
| `+4` | +0.42 / +0.36 pp (0/120) | +0.23 / +0.26 pp | +0.18 / +0.09 pp | +0.11 / +0.16 pp (7–15/120) |
| `+5` | **−0.04 / −0.02 pp** (70–77/120) | +0.05 / −0.02 pp | −0.09 / −0.00 pp | +0.22 / +0.06 pp |
| `+6` | **−0.03 / −0.09 pp** (69–88/120) | +0.10 / −0.04 pp | −0.13 / −0.04 pp | +0.02 / −0.01 pp (50–66/120) |

## Forced condition onward
1. At `lag +5..+6` inside a paragraph the excess is **exactly zero** (`−0.02` to `−0.09 pp`).
2. On **rare bodies (`> top10`)** Currier B has a **sharp 2-word window (`lag +1 = +0.45 pp`, `lag +2 = +0.46 pp`, `0/120` ZL+IT)**, which is **cut to zero at `lag +3` (`+0.06–0.07 pp`)**.
3. `70–80 %` of the excess is made of **altered forms (`mut_only`: different `P` or `B1`)** — the peak `lag +2 > lag +1` arises from the combination of the 2-word window of rare-body echoes and the suppression of the literal `AA` (`exact_w` at `lag +1` only `+0.12` vs `+0.42` at `lag +2`).

Review note (25 Dec 2026, wheel agent): m47 corrects m45 (the drop across a line end was a margin artefact, zero after matching). Untested objection: I646 says the peak two words apart comes from alternation of words with and without `qo-`; nobody has taken that out of 'the same core two words apart'. No fact.

Review note (25 Dec 2026): echo_chain_check answers the objection above: the same core with another end two words apart stays above a one-step chain (+1.29 vs +0.52 +- 0.21; inner words z +2.4 and +3.1), not in A; thin and not recounted. See I646.
