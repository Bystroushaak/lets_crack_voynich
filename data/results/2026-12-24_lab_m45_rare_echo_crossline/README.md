# M45: The 2-word window of rare-body echoes (`> top10`) across the line end and the anti-phase of `same_M` vs `same_E`

```toml
datum = "2026-12-24"
jmeno = "lab_m45_rare_echo_crossline"
rodina = "astrolab_lab"
co = "A test whether the 2-word window of rare-body echoes (> top10) in Currier B ZL and IT carries across the line end, plus a split of the echoes into same-ending and same-core matches, with the reversible codec M45RareEchoCrossLineCodec."
otazka = "Does the 2-word echo window of rare bodies flow across the line break, and how do same_E and same_M matches differ by lag within a line?"
mira = "Excess of rare ME_col matches within a line (lag +1 to +3) and across the line end (w_-1 -> w0, w_-2 -> w0, w_-1 -> w1) over the shuffle, split into same_E_diff_M, same_M_diff_E and edit_dist == 1, by section."
nula = "100 strict within-paragraph shuffles."
kontrola = "Passed: PLANT_FLOW_ECHO keeps +1.19 pp (0/80) across the line end on x1 and +0.78 pp (2/80) on x2, and PLANT_RESET_ECHO falls to -0.40 pp (60/80)."
skript = "data/results/2026-12-24_lab_m45_rare_echo_crossline/machine.py"
verdikt = "holds"
vysledek = "Within a line rare-body echoes give +0.46 / +0.44 pp at lag +1 and +0.46 / +0.38 pp at lag +2 (0/100, ZL / IT) but -0.46 / -0.53 pp across the line end (p = 95-100/100); same_E_diff_M is +1.17 / +1.23 pp at lag +1 while same_M_diff_E is +0.22 / +0.11 pp at lag +1 and +1.19 / +1.28 pp at lag +2."
fakta = []
skripty = ["data/results/2026-12-24_lab_m45_rare_echo_crossline/machine.py"]
soubory = ["data/results/2026-12-24_lab_m45_rare_echo_crossline/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m45_rare_echo_crossline, lab code M45), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchors (`100 %` RT `M45RareEchoCrossLineCodec`):** `f66r` (`5/5` paragraphs: `shdy·qotedy·chdy`, `keody·chdy·keody`), `f85r1` (`9/9`: `tchedy->kchedy`, `qotchdy·opchsd·qokchdy`, `keody->oteody`, `otshey->qokshey`, `opchdy->qofchdy`).
- **Calibration (`80×` strict within-paragraph shuffle):** `PLANT_FLOW_ECHO` keeps `+1.19 pp (0/80)` across the line end on `x1` and `+0.78 pp (2/80)` on `x2`; `PLANT_RESET_ECHO` falls to `−0.40 pp (60/80)`.

## Verdict on Currier B (ZL / IT alike, 100× STRICT within-paragraph shuffle)
1. **The 2-word window of rare-body echoes (`> top10`) is HARD-RESET AT THE LINE END (it does not flow across the line break!):**
   - Within a line: `lag +1 = +0.46 / +0.44 pp (0/100)`, `lag +2 = +0.46 / +0.38 pp (0/100)`, `lag +3 = +0.07 / +0.06 pp` (zero).
   - **Across the line end:** `w_{-1}->w0 = −0.46 / −0.53 pp (p = 95–100/100)`; `w_{-2}->w0, w_{-1}->w1 = −0.33 / −0.28 pp (p = 98–99/100)`.
   - The same for 1-character twins (`edit_dist == 1`): within a line `+0.56/+0.42` (`+1`), `+0.68/+0.70` (`+2`, `0/100`), across the line end **`−1.20 / −1.18 pp (99–100/100)`**!
   - Holds in all 3 sections (`BALNEO`, `HERBAL_OTHER`, `STARS` — all `0–2/40` in ZL and IT).
2. **Sharp anti-phase `same_E` vs `same_M` within a line:**
   - **`same_E_diff_M` (same ending):** a smooth decline from `lag +1`: **`+1.17 / +1.23 pp (0/100)`** → `+0.60 / +0.58` (`+2`) → `+0.21 / +0.30` (`+3`).
   - **`same_M_diff_E` (same core, different ending):** at `lag +1` almost zero (**`+0.22 / +0.11 pp`, `p = 10–28/100`**), but at `lag +2` a sharp 6–10× jump to **`+1.19 / +1.28 pp (0/100)`**, at `+3` `+0.66 / +0.60 pp`!

## Forced condition onward
Both the 2-word window of rare-body echoes and the 1-character twins (`edit_dist == 1`) are **purely within-line** (they reset at the line end just like the `E1` seam). And at `lag +1` the body splits: the ending `E` holds inertia (`+1.2 pp`), while the core `M` alternates at `lag +1` and returns at `lag +2` (`+1.2–1.3 pp`).

Review note (25 Dec 2026, wheel agent): m47 finds the drop across a line end here to be a margin artefact, zero after matching. Untested objection: I646 (alternation of words with and without `qo-`) has not been taken out of the echo. No fact.

Review note (25 Dec 2026): see echo_chain_check and I646 for the check against alternation of classes.
