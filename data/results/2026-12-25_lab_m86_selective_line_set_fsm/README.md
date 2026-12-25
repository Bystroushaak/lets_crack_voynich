# M86 (Wave 4 — Family H1): Selective `SET` at the start of selected lines — a test on Currier B (`ZL`+`IT`) and the 100% RT `M86SelectiveSetFSM`

```toml
datum = "2026-12-25"
jmeno = "lab_m86_selective_line_set_fsm"
rodina = "astrolab_lab"
co = "A test whether candidate SET line starts (E14_MARK, RARE_W0, PF_W0, PREV_M, LONG_W0) break the cross-line `k/t` memory on clean `BODY -> BODY` transitions of Currier B (ZL + IT, N = 1,450 / 1,433), and a 100% RT M86SelectiveSetFSM (2 discs + dir + swap from M85 + an occasional SET from authentic w0) tested against K3/STEP4, SET depth and the local walls of B."
otazka = "Do candidate SET line starts interrupt the cross-line `k/t` memory, and does an occasional SET heal the avalanche of the FSM from M85 without breaking the local walls of B?"
mira = "Part 1: same_kt and r_mean of SET vs non-SET lines with p_drop (200x permutation); Part 2: 1-error avalanche rate, K3/STEP4, SetBG_ex (40x), K4_SD, SH->q, Hapax, TTR1k and AA/ABA."
nula = "The 200x permutation (Part 1), the 40x SET-depth null (Part 2) and the live 0-PT baseline M66_0PT_CODEX."
kontrola = "Passed as the author writes it: the 100% RT PLANT_SEL_SET_E14 is detected (r_mean diff = -0.265, p_drop = 0/200) and M66 is null everywhere (p = 31-181/200)."
skript = "data/results/2026-12-25_lab_m86_selective_line_set_fsm/machine.py"
verdikt = "partly"
vysledek = "E14_MARK and LONG_W0 do not interrupt the `k/t` memory, but PREV_M (r_mean -0.138 / -0.122, p = 6/200 and 3/200), RARE_W0 (same_kt -4.86 / -6.87 pp, p = 11/200 and 1/200) and PF_W0 (r_mean -0.277 / -0.274, p = 12/200 and 10/200) weaken it on both transcriptions, and an occasional SET cuts the 1-error avalanche from 83-99% to 6.3-8.3% while all 4 SELSET FSMs still break the local walls of B (K4_SD = 1.00-1.11x vs 1.78x, SH->q +6.9..8.0 vs +16.5 pp, TTR1k 0.33 vs 0.50, AA > ABA)."
fakta = []
skripty = ["data/results/2026-12-25_lab_m86_selective_line_set_fsm/machine.py"]
soubory = ["data/results/2026-12-25_lab_m86_selective_line_set_fsm/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m86_selective_line_set_fsm, lab code M86), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** clean `BODY → BODY` transitions (`r >= 1`, `N = 1,450 / 1,433`) of all 83 folios of Currier B (`ZL` + `IT`), following `M84`/`I394`, `M85` and a remark of RemoteFox about a selective `SET` on selected lines.
- **Result Part 1 — Do candidate `SET` line starts break the cross-line `k/t` memory (`200×` perm, calibrated by the 100% RT `PLANT_SEL_SET_E14`: `r_mean diff = -0.265, p_drop = 0/200`; `M66` null everywhere `p = 31–181/200`)?**
  - **`E14_MARK` (`d/y/s/o` before an ordinary word of B) does NOT break the `k/t` memory:** `same_kt diff = +1.89 / +4.05 pp (p_drop = 153–185/200)`, `r_mean diff = +0.022 / -0.029 (p = 63–129/200)`.
  - **`LONG_W0` (`len >= 6`)** is also a null (`p_drop = 99–193/200`).
  - **BUT 3 boundaries/rare transitions do weaken the cross-line `k/t` memory on BOTH transcriptions (`ZL` + `IT`):**
    1. **`PREV_M` (the previous line ends in `-m`, `n = 293/312`):** `r_mean` drops by **`-0.138 (p=6/200 ZL)` / `-0.122 (p=3/200 IT)`**, `same_kt -3.94 / -3.27 pp` — fits exactly the role of `-m` as a hard right-margin divider (`M32` blocker of `q-`)!
    2. **`RARE_W0` (`freq <= 2`, `n = 340/338`):** `same_kt` drops by **`-4.86 pp (p=11/200 ZL)` / `-6.87 pp (p=1/200 IT)`** (`r_mean -0.016 / -0.093`).
    3. **`PF_W0` (rare body `p/f` on `w0`, `n = 39/38`):** `r_mean` drops by **`-0.277 (p=12/200 ZL)` / `-0.274 (p=10/200 IT)`** (an inner sub-paragraph break).
- **Result Part 2 — the 100% RT `M86SelectiveSetFSM` (2 discs + `dir` + `swap` from `M85` + an occasional `SET` from authentic `w0`):**
  - **Candlelight avalanche solved:** an occasional `SET` cut the 1-error avalanche from **`83–99 %` (`M85`) to a mere `6.3–8.3 %`** (with per-para `SET` `14.5 %`)!
  - **Where it still fails:** the global `SELSET_E14_GLOB` and `SELSET_RARE_WORD` revive `K3` (`2.59×`, `3.72×`) and `SetBG_ex` (`+0.0041, 0/40`); the per-folio `SELSET_E14_FOLIO` does escape `K3 (1.48×)` and `SetBG (5/40)`, but all 4 `SELSET` FSMs still break the 4 local walls of B (`K4_SD = 1.00–1.11×` vs `1.78×`, `SH→q = +6.9..8.0` vs `+16.5 pp`, `TTR1k = 0.33` vs `0.50`, `AA > ABA`).
- **Forced condition going on:** The `E14` added character on `w0` is not a `SET`/reset of the wheel (`k/t` runs on smoothly through `E14`); the only weakenings of the cross-line `k/t` memory inside a paragraph lie at the hard divider after `-m` (`p=3–6/200`), body `p/f` (`p=10–12/200`) and rare `w0` (`p=1–11/200`). An occasional `SET` does heal the FSM avalanche (`6 %`), but does not solve the breaking of the 4 local walls of B.

Note at import (25 Dec 2026): what this run says about RemoteFox (his query, remark or intuition) is the lab author's paraphrase, not his words; his own wording is not quoted here.

Review note (25 Dec 2026, wheel agent): five candidates for the SET, three came out at p 3 to 12 of 200 with no correction for the number of candidates; the cure for the error avalanche is a property of the machine, not of the manuscript. No fact.
