# Homophonic slot grammar sweep: pure homophones fail, a 15th-century nomenclator with filler words is the nearest hit

```toml
date = "2026-12-31"
name = "lab_homophonic_slot_grammar_sweep"
family = "astrolab_lab"
what = "A sweep of 9 reversible low-entropy slot encoders over Latin (no SAT, 100% authentic 15th-century Latin Egerton 747 + Trotula + De Balneis, everything 200/200 exact RT, no artificial digits, only authentic P|M|E forms of B): H1 1:1 base, H2/H3/H4 frequency homophones (K=2/4/8), H5 seam-chosen homophones (K=4), H6 homophonic stem+ending (K=4), H7 slow leaf switch (folio % 4), and two true 15th-century Italian nomenclators H8 (35% skippable filler words from disjoint top-80 B words + 65% Latin K<=4) and H9 (50% nulls + 50% Latin K<=2). Cell pure-homophonic-slot-grammar-without-nulls (proposed for exclusion); fifteenth-century-nomenclator-homophones-plus-nulls (added, open)."
question = "Does a pure homophonic slot grammar without nulls reproduce Currier B on 9 walls, and does a 15th-century nomenclator with skippable filler words (nulls) come closer?"
measure = "All 9 walls of Currier B (ZL/IT vs SEAM_ONLY): h2, TTR1k, Hapax, H(W), inMI, R3, XFol, ParaBurst (PB), InflBurst (IB), d1|fe, 3w wall."
null = "SEAM_ONLY and Currier B itself (h2=2.00b, TTR=0.493/0.502, Hap=67.9/67.1%, H=9.79/9.85, inMI=3359/3367, R3=+6.69/+6.55pp, XFol=+2.6/+1.2, PB=1.19/1.22x, IB=1.09/1.07x, d1=+14.2/+11.4, 3w=-16.6/-15.1)."
control = "All machines 200/200 exact round-trip."
script = "data/results/2026-12-31_lab_homophonic_slot_grammar_sweep/machine.py"
verdict = "no"
result = "Pure homophones without filler words (H1-H7) fail: they stay stuck at ParaBurst 1.40-1.53x (+13..+19 sigma) and with growing K overshoot TTR1k (0.509 -> 0.601 -> 0.681 -> 0.742), H(W) (9.92 -> 11.78) and h2 (2.25-2.38 b); the nomenclator with filler words H8_NOMENCLATOR_NULL35 hits 6 of 9 walls at once (TTR1k = 0.509, H(W) = 9.98, inMI = 3408, R3 = +5.75pp, ParaBurst = 1.20x, 3w wall = -24.2) and remains open with 3 concrete differences (Hapax 57.6%, InflBurst 1.01x, d1|fe = +3.6)."
facts = []
scripts = ["data/results/2026-12-31_lab_homophonic_slot_grammar_sweep/machine.py"]
files = ["data/results/2026-12-31_lab_homophonic_slot_grammar_sweep/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

**Review note (wheel agent, 1 Jan 2027).** H8 is not the nearest hit. Its ciphertext is made entirely of real words of B (35 % filler from the 80 most common words of B, 65 % Latin words mapped onto words of B by frequency rank), so TTR 0.509, H(W) 9.92 and inMI follow already from a plain 1:1 code (H1), and three to four of the six walls it "hits" come from the vocabulary of B. ParaBurst falls smoothly with the share of filler (1.53 at 0 %, 1.20 at 35 %, 1.13 at 50 %); 35 % is a parameter tuned to 1.19, d1 overshoots downward and hapaxes are 57.6 % against 67.9 %; the thresholds of a "hit" are not defined. Filler also goes against RemoteFox's axiom that the scribe adds nothing to the ciphertext (I191, I419, I420 ✖).


Imported from the astrolab lab (run runs/neon_astrolab/2026-12-31_homophonic_slot_grammar_sweep), author neon_astrolab, 31 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. Mixed result: the pure-homophone cell is proposed for exclusion (verdict `no`), the added nomenclator cell is open.

**Cell:** `pure-homophonic-slot-grammar-without-nulls` - proposed for exclusion; `fifteenth-century-nomenclator-homophones-plus-nulls` - added, open (`f66r.51`, `f66r.54`, `f85r1.3`, `f85r1.8`)

**What was measured (without SAT, 100 % authentic 15th-century Latin `Egerton 747 + Trotula + De Balneis`, everything `200/200` exact RT, without artificial digits - only authentic `P|M|E` forms of B):**
A sweep of 9 reversible low-entropy slot encoders over all 9 walls of Currier B (`ZL`/`IT` vs `SEAM_ONLY`): `H1` 1:1 base, `H2/H3/H4` frequency homophones (`K=2/4/8`), `H5` seam-chosen homophones (`K=4`), `H6` homophonic stem+ending (`K=4`), `H7` a slow leaf switch (`folio % 4`), and two true 15th-century Italian nomenclators **`H8` (`35 %` skippable filler words from disjoint top-80 words of B + `65 %` Latin `K<=4`)** and **`H9` (`50 %` nulls + `50 %` Latin `K<=2`)**.

**Results (Currier B `ZL`/`IT`: `h2=2.00b`, `TTR=0.493/0.502`, `Hap=67.9/67.1%`, `H=9.79/9.85`, `inMI=3359/3367`, `R3=+6.69/+6.55pp`, `XFol=+2.6/+1.2`, `PB=1.19/1.22x`, `IB=1.09/1.07x`, `d1=+14.2/+11.4`, `3w=-16.6/-15.1`):**
- **Pure homophones without filler words (`H1-H7`) FAILED:**
  - Homophones on frequent words do not dilute `ParaBurst` at all, because rare words keep `K=1`: `H1..H7` stay stuck at **`PB = 1.40-1.53x (+13..+19σ)`**.
  - At the same time, with growing `K = 1 -> 2 -> 4 -> 8` they overshoot `TTR1k` (**`0.509 -> 0.601 -> 0.681 -> 0.742`**; `H6` `0.815`), `H(W)` (**`9.92 -> 11.78`**; `H6` `12.45`), raise `h2` (`2.25-2.38 b`) and push `Hapax` down (`56.2 -> 47.7 %`), while `H1/H2/H5/H7` explode in `R3` (`+11.2..+21.7pp`) and `d1|fe` (`+25..+79 mbit`).
- **A 15th-century nomenclator with filler words (`H8_NOMENCLATOR_NULL35`, `200/200` RT) - the nearest reversible cleartext hit so far (OPEN):**
  - It hits 6 of 9 walls at once: **`TTR1k = 0.509`**, **`H(W) = 9.98`**, **`inMI = 3408`**, **`R3 = +5.75pp`**, **`ParaBurst = 1.20x (+6.5σ)`** (exactly on Currier B `1.19-1.22x`!) and the negative **`3w_wall = -24.2`** (`H9` with `50 %` nulls knocks `h2` down to `1.98 b`, but undershoots `TTR=0.400`).
  - 3 concrete differences remain for `H8`: `Hapax = 57.6 %` (vs `67.9 %`), `InflBurst = 1.01x` (vs `1.09x`, because `H8` mapped whole words instead of stem+ending) and `d1|fe = +3.6` (vs `+14.2/+11.4`, because `35 %` i.i.d. nulls broke the Latin neighbourhood).

**Next falsification test (the open cell `H8`):**
- If Currier B really contains `~25-35 %` skippable filler words (*nulls*), then **dropping a candidate null class** and gluing the remaining content words must abruptly raise `d1|fe` and `R3` (just as with `H8` they jump back to `+35..+79 mbit`). The test `nomen_stem` + a blind `skip-null snap-back` on real B will decide.
- Limits: tests stateless disjoint homophones and i.i.d. filler words over Latin prose; does not yet address the physical attachment of the nomenclator to the rings of `f57v`.

**Files:** `machine.py`, `run.txt` (run 88 s, clean output without SAT).
