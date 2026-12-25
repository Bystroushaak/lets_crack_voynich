# M47: Margin-matched audit of M45 across the line end & the constructive `M47UnifiedLocalWheel` (no natural language)

```toml
datum = "2026-12-24"
jmeno = "lab_m47_margin_matched_echo_and_unified"
rodina = "astrolab_lab"
co = "A margin-matched shuffle audit of the M45 cross-line echo in Currier B ZL and IT, and a constructive reversible M47UnifiedLocalWheel (zero plaintext) built from three local rules and compared with Currier B."
otazka = "Is the negative cross-line echo of M45 real once line-end margins are matched, and do three local rules without natural language reproduce the Currier B battery?"
mira = "Part 1: excess of cross-line echoes (x1, x2a, x2b, x3) over a matched shuffle; Part 2: TTR1k, AA and ABA, dF5, dL1 and dL2, paragraph jump and E->M and E->E information of the machine against Currier B."
nula = "300 matched shuffles (w_-1 only with w_-1, w0 only with w0) for Part 1; the real Currier B ZL and IT corpora for Part 2."
kontrola = "RESULT.md states no control beyond the round-trip of the machine on 226/226 real Currier B lines."
skript = "data/results/2026-12-24_lab_m47_margin_matched_echo_and_unified/machine.py"
verdikt = "partly"
vysledek = "Cross-line echo after margin matching is zero (x1 rare ME_col +0.03 / +0.03 pp, p = 149/300 ZL, 142/300 IT); the unified machine hits dF5_tok +2.38, dL2 +1.23, E->M +20.5 mbit and ParaJump +0.57 but misses TTR1k 0.379 vs 0.495-0.502 and E->E +4.5 vs +20-26 mbit."
fakta = []
skripty = ["data/results/2026-12-24_lab_m47_margin_matched_echo_and_unified/machine.py"]
soubory = ["data/results/2026-12-24_lab_m47_margin_matched_echo_and_unified/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m47_margin_matched_echo_and_unified, lab code M47), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Part 1 — Margin-matched audit of M45 (`300×` matched shuffle: `w_{-1}` only with `w_{-1}`, `w0` only with `w0`)
- The negative drop `−0.46 / −1.20 pp` from M45 was a margin artifact (`-am` vs `y/d/s`), **but after removing it the cross-line echo remains exactly ZERO (ZL / IT):**
  - `x1 (w_{-1} -> w0) rare ME_col`: **`+0.03 / +0.03 pp` (`p = 149/300` ZL, `142/300` IT)**.
  - `x1 (w_{-1} -> w0) edit_dist == 1`: `+0.34 / +0.26 pp` (`p = 31–44/300`).
  - `x2a (w_{-2} -> w0)`: `+0.12 / −0.07 pp` (`p = 92–202/300`); `x3 (w_{-2} -> w1, pure interior)`: `+0.23 / +0.02 pp` (`p = 53–152/300`).
- **Conclusion of Part 1:** the 2-word window of rare-body echoes (`+0.45 pp`, `0/100` within a line) really **does not carry across the line end** (a purely within-line phenomenon).

## Part 2 — Constructive reversible `M47UnifiedLocalWheel` (ZERO plaintext, `226/226` RT) vs Currier B
Adding just 3 local rules (the M40 seam `(E_t, B_t)->(P, M)`, the M44/45 2-word within-line echo + `E_t` inertia, open paragraph memory) **without any natural language** lines up almost the whole battery:
- **Hit:** `dF5_tok = +2.38 pp` (B: `+1.52..+2.36`), `dL2 = +1.23 pp` (B: `+0.96..+1.06`), `E->M|(f,P2!='') = +20.5 mbit (0/40)` (B: `+26.6–27.4`), `ParaJump = +0.57 pp` (B: `+0.76–0.84`).
- **2 remaining differences:** (1) `TTR1k = 0.379` vs B **`0.495–0.502`** (and with it the higher `AA/ABA = 1.50/1.72 %` vs `0.91/1.16 %`) — because `M47` draws from a finite list of the folio's words, while Currier B builds words **compositionally from the parts `P+M+E`** (never-ending hapaxes); (2) `E->E|(f,P2,M2) = +4.5 mbit` vs B `+20–26 mbit` (weaker weight of the `E_t` inertia).
