# Red-team recomputation of I679 (seam across a drawing) and I685 (run of e at the line end) under REVA, ZL and IT

```toml
datum = "2026-12-27"
jmeno = "w6_redteam_stops"
rodina = ""
co = "Independent recomputation from box.sources of two newest claims: the seam -y to q- across an inline drawing break (I679) and the loss of words ending in a run of e at the line end (I685), in REVA, ZL and IT, with planted and null controls."
otazka = "Do I679 and I685 reproduce independently from box.sources under REVA, ZL and IT, and does the I685 loss survive a same-page same-length deal null?"
mira = "Seam: contrast P(next starts q | prev ends y) - P(next starts q | prev not y) in percentage points and indicator mutual information in bits, inside a line versus across a drawing break (next.before == '/'); run of e (regex e+(dy|y)$): share among last words of lines inside paragraphs versus same-page same-length interior words."
nula = "Within-page permutation of the prev-ends-y label (2000 draws) for the seam; same-page same-length interior deal (400 draws) for the run of e."
kontrola = "Seam: a planted seam (0.33 vs 0.06) is detected (+28.0 pp, z +21.5, p=0.0005), a seam-free plant is flagged in 1 of 20 seeds at p<0.05 and in 0 of 1 across; run of e: line ends drawn from the interior pool give mean z about 0 (0/50 with |z|>3), and a plant replacing half of the run-of-e line ends gives z -22 to -23 (B) and -10 to -11 (A), more negative than the real text."
skript = "data/results/2026-12-27_w6_redteam_stops/w6_redteam_stops.py"
verdikt = "partly"
vysledek = "Both claims reproduce in REVA, ZL and IT: seam B inside +24.8 to +24.9 pp (z +44 to +46, p=0.0005) against +2.1 to +2.6 pp across a drawing (z +0.2 to +0.5, p>=0.42), A inside +8.3 to +8.5 pp against -0.0 to +0.6 pp; run-of-e B line ends 10.8 to 11.0 % against 24.6 to 25.1 % same-page same-length (z -15.7 to -16.6), A 2.1 to 2.4 % against 8.4 to 9.2 % (z -8.9 to -9.8); rs_hook cannot change either measure."
fakta = []
skripty = ["data/results/2026-12-27_w6_redteam_stops/w6_redteam_stops.py"]
soubory = ["data/results/2026-12-27_w6_redteam_stops/run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

Red-team brick W6.CONTROL.01. It uses only `box.sources` (no raw-file parser).
Run from the repo root:

```
PYTHONPATH=scripts .venv/bin/python data/results/2026-12-27_w6_redteam_stops/w6_redteam_stops.py
```

The recorded printout is `run.txt`. Seeds and draw counts are fixed in the script
(SEED = 20261227, PERM_DRAWS = 2000, DEAL_DRAWS = 400). The prediction is printed
before any manuscript number.

## Result

| reading | seam B inside, pp (z, p) | seam B across drawing, pp (z, p) | seam A inside, pp | seam A across, pp | run-e B: line end vs same-page same-length (z) | run-e A: line end vs expected (z) |
|---|---|---|---|---|---|---|
| REVA | +24.9 (+45.6, 0.0005) | +2.6 (+0.5, 0.42) | +8.5 (+12.8, 0.0005) | +0.6 (+0.8, 0.36) | 11.0 % vs 25.1 ± 0.9 (-16.6) | 2.4 % vs 9.2 ± 0.8 (-8.9) |
| ZL | +24.9 (+45.1, 0.0005) | +2.6 (+0.5, 0.42) | +8.5 (+12.9, 0.0005) | +0.6 (+0.8, 0.36) | 11.0 % vs 25.0 ± 0.9 (-16.4) | 2.3 % vs 9.2 ± 0.7 (-9.8) |
| IT | +24.8 (+43.6, 0.0005) | +2.1 (+0.2, 0.53) | +8.3 (+12.3, 0.0005) | -0.0 (+0.1, 0.59) | 10.8 % vs 24.6 ± 0.9 (-15.7) | 2.1 % vs 8.4 ± 0.7 (-9.1) |

Seam pair counts: B inside 20 144 to 20 490, B across 213 to 220; A inside 9 020 to 9 258,
A across 522 to 556. Indicator mutual information inside B is 0.074 to 0.075 bits, across
0.0010 to 0.0018 bits. Run-of-e measure: 1 950 line ends (16 excluded for lack of a
same-length interior word on the page) in REVA/ZL, 1 938 in IT.

## Check (passed before the manuscript numbers)

- Seam positive plant (4 000 pairs, P(q | ends y) = 0.33, P(q | not y) = 0.06): +28.0 pp,
  z +21.5, p = 0.0005; seam-free plant over 20 seeds: mean -0.09 pp, flagged at p < 0.05
  in 1 of 20; across-drawing seam-free plant p = 0.545.
- Run-of-e negative control (line ends redrawn from the same-page same-length pool,
  50 draws): mean z between -0.20 and +0.13, |z| > 3 in 0 of 50.
- Run-of-e positive plant (half of the run-of-e line ends replaced by same-length
  non-run-of-e interior words): z -23.5 / -23.3 / -22.3 in B and -10.3 / -11.2 / -10.5
  in A, all more negative than the real text (-16.6 / -16.4 / -15.7 and -8.9 / -9.8 / -9.1).

## Sensitivity and limits

- `alphabet=sources.RS_HOOK` leaves the sequence of (written, before) identical over all
  35 075 words; the measure uses fixed EVA signs y, q, e, d, so rs_hook cannot change it.
- The seam measure uses the canonical reading in the sense of EVA signs; the bench
  reading (`ch`, `sh` as signs) does not enter `-y` or `q-`. Uncertain words are dropped
  as in the lab export; uncertain spaces (`,`) count as inside the line, drawings (`/`)
  as break.
- Same-page same-length expectation matches the fact's bracketed value for I685
  (25.0 ± 0.9, z -16.4) and the linked lab run's 1807-word row (25.0 ± 0.9, z -15.6);
  our line-end sample count (1 966 with the 16 excluded) agrees with the lab's 1966,
  not with the "1976" in the I685 fact row.
- The audit of the fact rows and the astrolab import is in
  `voynich-ledger/logs/W6.CONTROL.01/redteam.md` (outside the repo tree).

## What would show it was done wrong

A seam-free plant flagged at the nominal rate or a line-end draw from the interior pool
with |z| > 3 would void the controls. A sign change or loss of significance under IT or a
different treatment of uncertain spaces (`,`) would show the claim depends on the
transcription or the parser. The script prints the prediction and the controls before
the manuscript numbers, and the same code measures plant, null and manuscript.
