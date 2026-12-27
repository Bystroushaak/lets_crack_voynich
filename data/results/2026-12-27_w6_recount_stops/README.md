# Independent recount of facts I679–I686 over `box.sources` (W6.RECOUNT.02)

```toml
datum = "2026-12-27"
jmeno = "w6_recount_stops"
rodina = ""
co = "Independent committed recount over box.sources of the numbers quoted in facts I679-I686, with the W6 seam/run-of-e control reproduced first and a fact-vs-lab reconciliation table."
otazka = "Can the wheel agent's recount behind facts I679-I686 be committed as a result folder (script, output, hash) and its numbers reconciled with the linked lab outputs?"
mira = "Per fact: quoted numbers vs independent recount vs linked lab run.txt; W6 gate values (seam -y->q- pp; run-of-e share at line end vs same-page same-length deal, z)."
nula = "Same-length words dealt from inside lines (global and same-page), within-paragraph deals of line starts, rewired rare-word graph inside pages, within-page label permutation; linked lab outputs as ground truth."
kontrola = "Before manuscript numbers: W6 gate must reproduce B seam inside +24.9 pp, B run-of-e 11.0 % vs 25.0 +- 0.9 %, z -16.4 (ZL, 400 deals, seed 20261227), and a planted half-loss must give z < -8; the I680 synthetic plant must recover the planted +3 pp / -3 pp effects."
skript = "data/results/2026-12-27_w6_recount_stops/recount_stops.py"
verdikt = "partly"
vysledek = "The committed recount passes the W6 gate (seam B +24.9 pp; run-of-e B 11.0 % vs 25.0 +- 0.9 %, z -16.4; plant z -22.7) and reproduces most quoted numbers within 0-2 points / 0.1-1.0 z, but I679's seam 0.224/0.026 bits is not reproduced by any tested definition, I685 and I686 quote two different line populations (1976 vs 1966 words in B, 1316 vs 1268 in A), I683's '3544 words' is 3476, and I681 is lab-sourced only."
fakta = []
skripty = ["data/results/2026-12-27_w6_recount_stops/recount_stops.py"]
soubory = ["data/results/2026-12-27_w6_recount_stops/run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

Brick: `W6.RECOUNT.02` (parent `W6.CONTROL.01`). Commit at run: `a90339c6`.
Output `run.txt` sha256 `f53344da5d8158308a68233ef51cfeb289b1f8c54be3b5f1071e8ba0d78a4d7a`;
script sha256 `483c1b9e52c70d644921fcbd070c083f73144b24675400dbc852d3a5215461bb`.
The run is deterministic: two executions gave byte-identical output (seed 20261227).

## Command

From the repository root:

```
PYTHONPATH=scripts .venv/bin/python3 data/results/2026-12-27_w6_recount_stops/recount_stops.py > data/results/2026-12-27_w6_recount_stops/run.txt
```

The standard `uv` form is `PYTHONPATH=scripts uv run --project . python data/results/2026-12-27_w6_recount_stops/recount_stops.py`.
One command produces the whole printout; every number below is in `run.txt`.

## What was done

The review of I679–I686 said every row was "recounted by the wheel agent with own code over
`box.sources`", but no recount script, output or hash existed in the repository (W1.FACT.01,
W6.CONTROL.01). This brick writes that missing script independently, runs the W6 control gate
first, then recomputes each fact's quoted quantities from `box.sources` and places them next to
(a) the fact `cisla` text and (b) the linked lab `run.txt`. Data come only from `box.sources`
(plus the published E14 opening table through `box.language.attached.evidence()` for I684, whose
fact explicitly cites `starts.tsv`); the lab `run.txt` files are read only to verify the numbers
attributed to them. No fact row, theory or machine map is edited.

Definitions are the plain-EVA patterns used by the lab runs: run of e = `e+(dy|y)$`, core =
`(?:c[ktpf]h|[cs]h|[ktpf])+`, gallows = any of `k t p f` in the word, leaf = folio without the
final r/v. The line-stop populations are the ones that reproduce the quoted counts: I685 needs
lines with **>= 3** words and no split at drawing breaks; I686 needs lines with **>= 4** words and
no split at drawing breaks. This difference is itself a finding (see Discrepancies).

## Control gate (passed before any manuscript comparison)

| control | expected (W6) | this run (`run.txt`) | gate |
|---|---|---|---|
| seam `-y -> q-`, B inside (ZL) | +24.9 pp | +24.9 pp (REVA +24.9, ZL +24.9, IT +24.8) | PASS |
| seam `-y -> q-`, B across a drawing (ZL) | +2.1..+2.6 pp | +2.5 pp (REVA +2.5, ZL +2.5, IT +2.1) | PASS |
| run-of-e, B last word of a line (ZL, W6 definitions, same page+length deal, 400 deals) | 11.0 % vs 25.0 +- 0.9 %, z -16.4 | n=1950 usable (16 excluded), 11.0 % vs 25.0 +- 0.9 %, z -16.4 | PASS |
| run-of-e, A last word of a line (ZL) | 2.3 % vs 9.2 +- 0.7 %, z -9.8 | 2.3 % vs 9.2 +- 0.7 %, z -9.8 | PASS |
| planted half-loss of run-of-e line ends (ZL B) | z < -8, more negative than text | z -22.7 (changed 105) vs text -16.4 | PASS |
| I680 synthetic plant (+3 pp per earlier gallows word on t, -3 pp on ee) | recover both signs | t +2.69 pp (z +6.5), ee -2.92 pp (z -6.9) | PASS |

## Reconciliation per fact (ZL unless stated; full tables for REVA/ZL/IT in `run.txt`)

| fact | quoted in `cisla` | independent recount (`run.txt`) | agreement |
|---|---|---|---|
| I679 | B before drawing: -ry/-ly 8.6 %, -m 2.3 %; B line end 7.9 % / 20.3 %; B inside 0.6 % / 0.9 % | before 8.6 / 2.3 (n=220); line end 8.4 / 20.5 (n=1976); inside 0.7 / 0.6 | before-drawing exact; line end and inside within 0.5-0.6 pp |
| I679 | A line end -m 13.1 %; A inside -ry/-ly 0.6 % | A line end -m 11.1 % (REVA 11.5, IT 12.2); A inside 1.7-1.8 % | not matched (2.0 pp; 1.1-1.2 pp); likely stale/copied value |
| I679 | seam bits B inside +0.224, across +0.026; A +0.062, +0.006 | token MI B 0.265 bits, excess +0.251; across obs 0.396, excess +0.092; A 0.175/+0.143, across 0.214/+0.019; -y->q- pp confirms +24.9/+2.5 and +8.5/+0.6 | 0.224/0.026 NOT reproduced by any tested definition |
| I680 | ZL t +2.84 (z +7.3) / +0.76 (z +1.3); ee -2.79 (z -8.8) / +1.08 (z +2.2); IT +2.75 (z +7.1) / +1.08, -2.74 / +1.18; lab +2.80 / +0.67, -2.81 / +1.21 | ZL t +2.76 (z +7.0) / +0.67 (z +1.1); ee -2.76 (z -7.9) / +1.14 (z +2.1); IT +2.73 (z +7.1) / +0.98 (z +1.6), ee -2.71 (z -8.0) / +1.33 (z +2.4) | matches lab closely; fact differs slightly (2.84 vs 2.76; -2.79 vs -2.76; z -8.8 vs -7.9) |
| I681 | d +0.21/+0.23 in B, +0.20 in A; leaf +0.335 vs facing +0.128 | all quoted values found in lab m54/m57 `run.txt` (+0.335 vs +0.128, d +0.207/+0.212/+0.214/+0.229, A +0.197) | lab-sourced; not recountable from `box.sources` (no $Q/$B tags) |
| I682 | B 1231 pairs; y>d 67:45, d>q 80:44, q>ch 29:12, q>sh 30:13, o>q 48:27; one-way 80.9 vs 29.8+-7.6 z +6.7, rank 49.0+-7.5 z +4.3; A 968 pairs, z +8.1/+6.3; IT +7.6/+4.8, +7.9/+6.1 | B 1233 diff pairs (1510 pairs); table 67:45, 80:44, 29:12, 30:13, 47:28; one-way 77.77 vs 27.8+-6.5 z +7.7, rank 45.2+-7.8 z +4.2; A 968 diff pairs, one-way 72.01 z +7.8/+6.2; IT B z +8.0/+4.9, A +8.5/+6.8 | counts and table match within 1-2; one-way level 77.8 vs 80.9 differs; z within 0.1-0.6 |
| I682 | second line q: B 25/286 vs 36.5; A 12/207 vs 32.5 (0/3000); B o 67 vs 37; A d 68 vs 40 | B 27/286, later-line q share 17.8 %; A 12/207, later q share 17.0 %; B o 66, d 64, sh 4; A o 43, d 68, sh 6 | second-line counts close (27 vs 25; 12 exact; d 68 exact); the quoted B expected 36.5 is not reproduced |
| I683 | B 3544 words, ratio 1.029, z +1.8, 5/120; IT 1.036, z +2.4, 1/120; A 1.011, z +1.0; IT A 1.021, z +1.9; lab 1.031/1.034 | ZL B 3476 different words (18237 tokens), 1177 rare, ratio 1.033, z +2.2, 2/120; IT B 1.034, z +2.4, 0/120; ZL A 1.014, z +1.2; IT A 1.023, z +2.0 | ratio and z close to lab (1.031/1.034, z +2.1/+2.3); "3544 words" not reproduced (3476); reach differs by seed |
| I684 | A 92 of 1068 lines, 72 marked, expected 47.0+-3.9, z +6.5, 0/500; hand 1 70/88 vs 45.1 z +6.3; B 39/90 vs 35.4+-3.3 z +1.1; hand 2 18/42, hand 3 19/45 | A 92 clashes (1294 lines), 73 marked, expected 47.4+-4.0, z +6.4, 0/500; hand 1 88 clashes, 71 marked; B 92 clashes, 40 marked, expected 33.5+-3.7, z +1.8; hand 2 46 clashes/19, hand 3 43/19 | near-exact match for A (92/73 vs 92/72, z +6.4 vs +6.5); B null level differs (33.5 vs 35.4, z +1.8 vs +1.1) |
| I685 | B before drawing 220: 10.9 vs 21.7+-2.5 z -4.3 (-5.2); B line end 1976: 11.0 vs 24.8+-0.9 z -15.5 (-16.2); B para end 473: 23.9 vs 34.4+-2.1 z -5.0 (-4.7); A line end 1316: 2.5 vs 9.6+-0.8 z -8.6 (-9.5); A before drawing 521: 3.8 vs 8.4+-1.1 z -4.1 (-4.7); A para end 199: 8.5 vs 11.7+-2.2 z -1.4; next first 28.1, second 36.3; bare -dy 20.9/9.8/8.2 vs 6.2; -am 2.3/17.2/7.4 vs 0.5 | B before 220: 10.9 vs 21.6+-2.5 z -4.4 (same-page -4.2); B line end 1976: 11.0 vs 24.6+-0.9 z -15.1 (same-page -17.6); B para 473: 23.9 vs 34.5+-2.1 z -5.0 (-4.7); A line 1316: 2.5 vs 9.2+-0.9 z -7.9 (-8.7); A before 522: 3.8 vs 8.1+-1.2 z -3.6 (-2.9); A para 199: 8.5 vs 11.4+-2.3 z -1.3 (-0.8); next 28.0 / 36.4; bare -dy 20.9/9.8/8.2 vs 6.4; -am 2.3/17.3/7.4 vs 0.5 | all counts match except A before (522 vs 521); shares match within 0.3 pp; expected and z differ slightly from pool/seed (z -15.1 vs -15.5; same-page -17.6 vs -16.2); W6 gate separately reproduces 25.0 / -16.4 |
| I686 | inside B 77.2, A 74.8; B last in line 1966: 54.5 vs 67.2+-0.8 z -16.0 (-16.0), IT -16.0 (-16.4); B first 1933: 66.2 vs 79.3+-0.7 z -18.3 (-19.0), IT -17.5 (-20.0); B last para 447: 74.9 vs 84.5+-1.5 z -6.3 (-6.5), IT -6.2 (-5.8); B before drawing 220: 56.4 vs 61.2+-2.4 z -2.0 (-3.0), IT -2.3 (-3.6); B after 76.4 vs 76.5; B last-but-one 75.0 vs 76.8 z -2.6; A last in line 1268: 54.5 vs 71.5+-1.0 z -17.2 (-21.7); A before 58.5 vs 66.0 z -4.5 (-8.8); A para 57.0 vs 78.8 z -7.9; A after 68.1 vs 75.6 z -4.9 (-9.3); A first 71.9 vs 77.7 z -5.8 (-8.3); q|cored B para 6.7 vs 22.0+-2.0 z -7.6 (IT 6.3 vs 22.6, z -8.3), A 5.7 vs 14.5 z -3.1; B first 19.6 vs 25.1, A 18.8 vs 12.9 z +6.1; e|cored B last 35.8 vs 54.4+-1.3 z -14.7, before 32.5 vs 51.0 z -4.7, last-but-one 53.0 vs 59.0 z -5.2, first 67.6 vs 60.5 z +6.2 | B inside 76.9 (no alpha filter), A 73.5; B last 1966: 54.3 vs 66.8+-0.8 z -16.3 (-15.1), IT z -15.6 (-16.1); B first 1933: 66.1 vs 79.2+-0.7 z -18.6 (-19.7), IT -20.6 (-17.5); B para 447: 74.9 vs 84.3+-1.5 z -6.3 (-5.7); B before 220: 56.4 vs 61.3+-2.3 z -2.1 (-2.6); B after 76.4 vs 76.4; B last-but-one 75.0 vs 76.8 z -2.4; A last 1270: 54.3 vs 70.6+-1.0 z -16.9 (-19.8); A before 522: 58.2 vs 65.2+-1.5 z -4.7 (-5.4); A para 158: 57.0 vs 78.0+-2.9 z -7.2; A after 68.2 vs 75.0 z -4.2; A first 72.1 vs 77.2 z -4.6 (-7.0); q|cored B para 7.2 vs 22.7+-2.0 z -7.8 (IT 6.5 vs 22.5 z -7.7), A 5.6 vs 13.3 z -2.7; B first 19.3 vs 24.3 z -4.7, A 19.2 vs 13.1 z +5.8; e|cored B last 36.2 vs 53.7+-1.3 z -13.7, before 32.3 vs 51.8 z -4.7, last-but-one 52.8 vs 58.2 z -4.1, first 67.8 vs 59.7 z +6.4 | shares/z close to fact and lab; small differences from population filters and pool/seed; A n 1270 vs 1268, A para 158 vs 158 |

## Discrepancies found (the reason for verdict `partly`)

1. **I679 seam bits 0.224 / 0.026 / 0.062 / 0.006 are not reproducible.** Observed token MI
   is 0.265 bits inside B, 0.396 across B (small n=219), 0.175/0.214 in A; excess over a
   within-page permutation null is +0.251/+0.092/+0.143/+0.019. Wheel-alphabet unit MI and
   the lab m65 subset were tried in exploration and do not give the quoted values either.
   The quoted values need the exact estimator or replacement.
2. **I685 and I686 quote two different line populations for the same stops.** I685's
   counts (B line end 1976, paragraph end 473, A line end 1316, A paragraph end 199)
   require lines with **>= 3** words and no split at drawings; I686's counts (B 1966,
   1933, 447; A 1270) require **>= 4** words. Both are internally consistent, but the
   shared word "last in a line" / "line end" refers to different sets of words across the
   two facts. One population should be chosen and both rows recomputed.
3. **I681 has no recount script of its own**; its numbers are explicitly lab-sourced
   (m54/m57) and are present in those outputs, but `box.sources` does not expose the
   leaf/bifolio tags needed to recompute them.
4. **I683 "3544 words"** is 3476 different words (18237 tokens) on the same paragraph
   bodies as the lab's 3476; the origin of 3544 is unknown. Ratio and z agree with the lab
   within Monte-Carlo noise (1.033 vs 1.031, z +2.2 vs +2.1).
5. **I684 null slightly differs for B**: recount expected 33.5+-3.7 (z +1.8) vs fact
   35.4+-3.3 (z +1.1); A matches (47.4+-4.0 vs 47.0+-3.9, z +6.4 vs +6.5, 92 clashes,
   73 marked vs 72).
6. **I679 A inside -ry/-ly (1.7-1.8 % vs 0.6 %) and A line end -m (11.1 % vs 13.1 %)**
   are not reproduced; the B values match.

## Proposed corrected `cisla` notes (proposal only; `fakta.toml` is not edited)

- I679: cite this folder as the recount; replace the seam-bit numbers by a defined
  estimator (e.g. "token MI inside B 0.265 bits, across 0.396 observed / 0.092 excess over
  219 pairs"), or keep only the robust `-y -> q-` pp contrast; fix A inside and A line-end -m.
- I680: "recount ZL t +2.76 pp (z +7.0), n_oth +0.67 (z +1.1); ee -2.76 (z -7.9), +1.14
  (z +2.1); IT +2.73 (z +7.1) / +0.98, -2.71 (z -8.0) / +1.33" (matches lab m62).
- I682: "B 1233 different-sign pairs; one-way 77.8 vs 27.8+-6.5 inside (z +7.7), 45.2+-7.8
  rank (z +4.2); A 968 pairs, z +7.8 / +6.2; IT B +8.0 / +4.9, A +8.5 / +6.8."
- I683: "B 3476 different words (not 3544), ratio 1.033, z +2.2, 2/120 (seed 20261227)."
- I684: "A 92 clashes, 73 marked, expected 47.4+-4.0, z +6.4; B 92 clashes, 40 marked,
  expected 33.5+-3.7, z +1.8."
- I685: "line end 1976 usable: 11.0 % vs 24.6+-0.9 (global) / same-page, z -15.1 (W6 gate
  same-page 25.0+-0.9, z -16.4)."
- I686: "B last in line 1966: 54.3 % vs 66.8+-0.8, z -16.3; A last 1270: 54.3 % vs
  70.6+-1.0, z -16.9; q|cored B paragraph end 7.2 % vs 22.7+-2.0, z -7.8."

## Limits and what would show this was done wrong

- Plain EVA pattern definitions are used, not wheel-alphabet unit readings; the measures
  are the same sign-level measures as the facts and the lab (run-of-e, core, q, gallows,
  t/k). A wheel-alphabet recount could shift counts modestly; the seam result is reported
  both in EVA tokens and in wheel units.
- I685/I686 deals resample words of the same length with replacement, implemented as
  equivalent binomial/multinomial draws; they reproduce the W6 gate exactly (11.0 vs 25.0,
  z -16.4) and the I680 plant, but the global-pool expected values differ from the quoted
  ones by 0.2-0.4 pp, so the quoted `z` values shift by 0.3-1.0.
- I684 reads the published E14 cut (`starts.tsv`) through `box.language.attached.evidence()`,
  as the fact itself says; the alternative box.sources A21 mark gives the lab's 80/61, not
  the fact's 92/72.
- What would show it was done wrong: a reviewer finding a `box.sources` definition that
  reproduces the quoted 0.224/0.026 bits; a line-population rule that yields 1976 and 1966
  simultaneously; or a rerun whose `run.txt` hash differs from `f53344da...`.
