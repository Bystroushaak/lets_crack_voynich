# M43 (Direction c from M38): Minimal reversible 1-step table automaton (no natural language) vs Currier B — residual map

```toml
datum = "2026-12-24"
jmeno = "lab_m43_minimal_1step_residuals"
rodina = "astrolab_lab"
co = "A fully reversible table generator driven by uniform random choices only (zero plaintext), holding just the 1-step seam (E_t, B_t) -> P_{t+1}, the blocker -m -> w0 and a paragraph vocabulary, compared on 12 metrics with Currier B."
otazka = "Which residuals of Currier B does a minimal 1-step table automaton without natural language not produce?"
mira = "Twelve metrics of M43 against Currier B ZL and IT (h2, rigidity A3, I(M;E), paragraph jump, dF5_tok and dF5_typ, TTR1k, AA% vs ABA%, dL1 and dL2 on ME_col, E->M and E->E information) and the residual B minus M43."
nula = "Not stated in RESULT.md as a separate null; the comparison is machine against the real Currier B ZL and IT corpora."
kontrola = "RESULT.md states no control beyond the round-trip of the machine on 226/226 real Currier B lines."
skript = "data/results/2026-12-24_lab_m43_minimal_1step_residuals/machine.py"
verdikt = "partly"
vysledek = "The machine hits h2 2.01 b, rigidity 0.817, I(M;E) 0.401 b and paragraph jump +0.78 pp, but misses TTR1k 0.357 vs 0.495, dL2 -0.22 vs +0.95 pp, E->M -1.0 vs +26.6 mbit and E->E +9.4 vs +25.8 mbit."
fakta = []
skripty = ["data/results/2026-12-24_lab_m43_minimal_1step_residuals/machine.py"]
soubory = ["data/results/2026-12-24_lab_m43_minimal_1step_residuals/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m43_minimal_1step_residuals, lab code M43), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Machine:** `M43Minimal1StepTableMachine` — a 100 % reversible (`226/226` real Currier B lines) table generator driven purely by uniform random choices (zero plaintext), containing only the 1-step seam `(E_t, B_t) -> P_{t+1}`, the blocker `-m -> w0` and the paragraph vocabulary.

## Comparison of 12 metrics (`M43` vs Currier B ZL / IT)
| Metric | `M43` (0 plaintext) | Currier B ZL | Currier B IT | Residual (`B - M43`) |
|---|---|---|---|---|
| `h2` / rigidity `A3` | 2.01 b / 0.817 | 2.01 b / 0.818 | 2.01 b / 0.819 | **hit** (0.00) |
| `I(M; E)` / `Para jump` | 0.401 b / +0.78 pp | 0.397 b / +0.84 pp | 0.376 b / +0.76 pp | **hit** |
| `[COL] dF5_tok / dF5_typ` | +2.22 / +0.96 pp | +3.22 / +0.39 pp | +2.42 / +0.27 pp | **hit** (vs +14..22 for languages) |
| **`TTR1k`** | 0.357 | **0.495** | **0.502** | **`+0.138 / +0.146` (M43 fails)** |
| **`AA%` vs `ABA%` (words)** | 1.16 % vs 1.17 % | **0.91 % vs 1.20 %** | **0.92 % vs 1.12 %** | **`AA −0.25 pp`** |
| **`dL1` / `dL2` (`ME_col`)** | −0.40 / −0.22 pp | **+0.46 / +0.95 pp** | **+0.40 / +1.01 pp** | **`+0.83 / +1.20 pp` (opposite sign!)** |
| **`E->M \| (f, P2!='')`** | −1.0 mbit (21/40) | **+26.6 mbit** (0/40) | **+27.4 mbit** (0/40) | **`+28 mbit` (M43 = 0)** |
| **`E->E \| (f, P2, M2)`** | +9.4 mbit | **+25.8 mbit** (0/40) | **+20.3 mbit** (0/40) | **`+11..+16 mbit`** |

## Verdict and compass onward
The 1-step seam plus the paragraph vocabulary alone, without natural language, explain `h2`, the rigidity `A3`, `I(M; E)`, the paragraph jump and the low `dF5_typ ≈ 0`. **The clean residuals that a 1-step table automaton does NOT produce** are exactly four: (1) **`E->M|(f, P2!='') = +28 mbit`**, (2) **`dL2 (ABA on ME_col) = +1.20 pp`** (opposite sign), (3) **`E->E|(f, P2, M2) = +11..+16 mbit`** and (4) **simultaneously high `TTR1k = 0.50` with paragraph clustering `+0.8 pp`**.

Review note (25 Dec 2026, wheel agent): a generator tuned to the statistics, like m59; reproducing them says nothing about the plaintext. No fact.
