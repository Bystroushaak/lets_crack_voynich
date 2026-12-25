# M87 (Wave 4 — Family H6): Audit of all 5 scribal hands (Davis Hands 1–5) across all live traces (`ZL` + `IT`)

```toml
datum = "2026-12-25"
jmeno = "lab_m87_five_hands_live_traces"
rodina = "astrolab_lab"
co = "A per-hand audit of the live traces (local surface walls, K3/STEP4, within-line clocks M64, the `<->` break M65, the cross-line `k/t` and `e/ee` wave M84/I394 and the downward `w0` flow M79 N4_End) over the 5 hands of Lisa Fagin Davis (Hand 1: 112 fol. / 10.5k tok. A; Hand 2: 46 fol. / 10.8k B; Hand 3: 31 fol. / 11.7k B; Hand 4: 10 fol. / 541 Astro/Zod; Hand 5: 7 fol. / 873 B), on both transcriptions ZL + IT."
otazka = "Which of the live traces are invariant across all 5 hands and which split sharply between the hands?"
mira = "Per hand: E->P, SH->q, Hapax, TTR1k, AA/ABA, K3/STEP4, b_t, o-_t, b_ee, qo_ee and g4 clock statistics with z, the `<->` split (q_in -> brk, t_pre -> post), FWD_MI, ADV_FR, r_kt and r_ee (150x within-paragraph shuffle) and N4_End zT/zS of the w0 flow (150x)."
nula = "The 150x shuffles and permutations of the per-hand tests (M84 and M79 N4_End procedures); the small-sample power is calibrated by the plant on 7 folios."
kontrola = "Passed as the author writes it: the power calibration PLANT_SMALL_N_CLOCK on 7 folios (the size of Hand 5; 77 reversible edits, 100% RT) is detected with b_t = +6.67 pp (z = +4.6)."
skript = "data/results/2026-12-25_lab_m87_five_hands_live_traces/machine.py"
verdikt = "partly"
vysledek = "The `<->` break holds in all 5 hands (q- after `<->` falls, e.g. H1 9.5 -> 1.5%, H3 17.7 -> 0%, while `k->t` rises across it), the within-line `k->t` shift holds in 4 of 5 hands (all except Hand 5: b_t = +0.24 / +0.81 pp, z = +0.2 / +0.7) and the downward `w0` flow holds in the 3 large hands (N4_End zT: H1 +6.7 / +7.2, H2 +3.8 / +4.7, H3 +2.1 / +1.9), while K3 + STEP4 is null in all 5 hands and SH->q, ee decrease, the `o-`/`qo-` split, AA/ABA and the I394 wave differ between hands."
fakta = []
skripty = ["data/results/2026-12-25_lab_m87_five_hands_live_traces/machine.py"]
soubory = ["data/results/2026-12-25_lab_m87_five_hands_live_traces/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m87_five_hands_live_traces, lab code M87), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** all 5 physical scribes according to Lisa Fagin Davis (`Hand 1`: 112 fol./10.5k tok. A; `Hand 2`: 46 fol./10.8k B; `Hand 3`: 31 fol./11.7k B; `Hand 4`: 10 fol./541 Astro/Zod; `Hand 5`: 7 fol./873 B), both transcriptions `ZL` + `IT`. Power calibration by the 100% RT `PLANT_SMALL_N_CLOCK` on 7 folios (`Hand 5` size): `b_t = +6.67 pp (z = +4.6)`.
- **1. What is INVARIANT across hands (a shared system / rules of the aid):**
  - **`<->` two-layer break (`M65`):** holds in **ALL 5 HANDS (`H1–H5`)** on `ZL`+`IT` — `q-` after `<->` falls to a half or to zero (`H1 9.5→1.5 %`, `H2 19.8→8.7 %`, `H3 17.7→0 %`, `H4 7.1→0 %`, `H5 11.6→5.6 %`), while **`k→t` rises smoothly across `<->` in all 5 hands** (`H1 46→57 %`, `H2 21→27 %`, `H3 46→49 %`, `H4 0→37.5 %`, `H5 35→40 %`).
  - **Within-line shift `k→t` (`LINE_FE` `w1..w_{-2}`):** holds in **4 of 5 hands** — including **Hand 1 (Currier A!)** (`b_t = +3.83/+3.59 pp, z=+5.9/+5.6`, `int_gal4 = +17.7/+16.8 pp`), `Hand 2` (`+2.23/+2.36, z=+4.9/+5.2`), **`Hand 3` (strongest: `+3.51/+3.44, z=+9.4/+9.3`, `g4 = +18.2/+20.7 pp`)**, and `Hand 4` (`+7.99/+6.02, z=+2.5/+1.9`). The only exception is the small `Hand 5` (`+0.24/+0.81, z=+0.2/+0.7`).
  - **Vertical flow of line starts `w0` (`N4_End`, `150×`):** holds in **all 3 large hands** — `Hand 1` (`zT=+6.7/+7.2, 0/150`), `Hand 2` (`zT=+3.8/+4.7, zS=+3.4/+3.3, 0/150`), `Hand 3` (`zT=+2.1/+1.9, zS=+2.1/+2.0, p=3–5/150`).
  - **`K3 + STEP4`:** null in **all 5 hands** (`STEP4 = 0/0, 0/11, 0/4, 0/0, 0/0` ZL; `0/0, 0/10, 0/3, 0/0, 0/0` IT) — no small hand (`H4`, `H5`) hides a rotation cipher.
- **2. What SPLITS sharply between hands (individual habit / regime):**
  - **`Hand 1` (A) vs `Hand 2 & 3` (B):** `Hand 1` has `k→t` (`+17.7 pp`), the `<->` break and the `w0` flow (`+7`), but **completely lacks** the `o-`/`qo-` split of the clocks (`o- -0.98/+0.30`, `qo- ee +0.71/+0.99`), the decrease of `ee` (`-0.69/-0.36`), the cross-line wave `I394` (`r_kt +0.017/+0.011`, `r_ee -0.016/-0.046`) and a strong `SH→q` (`+3.3` vs `+20.1/+13.2`).
  - **`Hand 2` vs `Hand 3` (both ~11k tok. of Currier B):** `Hand 2` has the strongest `SH→q` (`+20.1 pp`), `ABA > AA` (`1.22 > 1.03`), the lowest `TTR1k` (`0.437`) and the strongest within-paragraph wave (`r_kt = +0.111/+0.124, r_ee = +0.089/+0.087, 0/150`); in contrast **`Hand 3` has 2× stronger within-line clocks** (`o- t +5.85/+5.38 z=+7.9`, `qo- ee -4.91/-4.84 z=-6.4`, `g4 +18.2/+20.7 pp`) and the strongest cross-line transfer `last→first` (`FWD_MI +11.16/+9.02, p=2–3/150, ADV +4.41/+3.24 pp`), but a balanced `AA==ABA` (`0.79/0.79`).
- **Forced condition going on:** `k→t` along a line (even in A!), the two-layer break `<->` (all 5 hands) and the vertical flow `w0` (H1–H3) are **core properties of the whole system**, shared across scribes; the strength of `SH→q`, the decrease of `ee`, the `o-/qo-` split, `AA/ABA` and the `I394` wave are **knobs that differ between Hand 1, 2, 3 and 5**.
