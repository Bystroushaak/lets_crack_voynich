# Core ring: B's commonest cores do not fold into a ring, so the in-line fall is not a drifting place

```toml
datum = "2026-12-26"
jmeno = "lab_core_ring"
rodina = "astrolab_lab"
co = "Seriation of B's top 40 cores by co-occurrence at distance 1-3 in a line over an in-line shuffle (20x), eigenvectors of the normalised affinity; a drifting ring lifts lambda2 (cos/sin pair) above the shuffle; writer = move_steps' KeyMove with B's core slots and as many core types as B (2977)."
otazka = "If cores are homophones of places and the place drifts, do cores of near places stand near each other in a line, so that the neighbourhood graph of the commonest cores folds into a ring?"
mira = "lambda2 of the affinity of the top 40 cores and the angles of the recovered order against the true places in plants."
nula = "In-line shuffle (mean and max of lambda2)."
kontrola = "Round trip per line; plants: ring 68, 34 and 17, 3 seeds each; a place drifting on one ring of 34-68 places lifts lambda2 above every shuffle in 5 of 6 plants (ring 68: 3/3)."
skript = "data/results/2026-12-26_lab_core_ring/machine.py"
verdikt = "partly"
vysledek = "lambda2 of B ZL / IT is 0.368 / 0.427 against the in-line shuffle 0.421 / 0.428 (max 0.449 / 0.460), while the plant rings 68 and 34 give 0.46-0.64 against 0.41-0.46; the ring order cannot be read off the text (angles match the true places only at 0.33-0.54 even in the plant); the later correction in the text says a 17-place move wheel stays open."
fakta = []
skripty = ["data/results/2026-12-26_lab_core_ring/machine.py", "data/results/2026-12-26_lab_core_ring/seeds.py"]
soubory = ["data/results/2026-12-26_lab_core_ring/run.txt", "data/results/2026-12-26_lab_core_ring/seeds.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-26_core_ring), author opus_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_move_steps`.

Anchor: B's core repeat curve falls below 1 at k = 5-8 (0.80; move_steps). A move wheel on 17 places does
not reach it; a place drifting on 34-68 places (R2 has 68 items) with steps <= 8 does. Forced: if cores
are homophones of places and the place drifts, cores of near places stand near each other in a line, and
the neighbourhood graph of the commonest cores folds into a ring (direction 1: the layout from the text).
Machine (`machine.py`): writer = move_steps' KeyMove (Latin, s = 0, frequent letters -> small steps), B's
core slots, as many core types as B (2977, Zipf variants per place); round trip per line. Seriation: top
40 cores, co-occurrence at distance 1-3 in a line over in-line shuffle (20x), excess clipped at 0,
eigenvectors of the normalised affinity; a drifting ring lifts lambda2 (cos/sin pair) above the shuffle.

| text | lambda2 | in-line shuffle (mean / max) | angles vs true places |
|---|---|---|---|
| plant ring 68, 3 seeds (`seeds.txt`) | 0.583 / 0.607 / 0.525 | 0.41-0.43 / 0.42-0.46 | 0.33 (seed 8) |
| plant ring 34, 3 seeds | 0.527 / 0.638 / 0.460 | 0.43-0.45 / 0.44-0.46 | 0.54 (seed 8) |
| plant ring 17, 3 seeds | 0.409 / 0.397 / 0.385 | 0.41 / 0.43-0.45 | |
| **B ZL / IT** | **0.368 / 0.427** | 0.421 / 0.428 (max 0.449 / 0.460) | |

**Verdict:** (1) **holds (calibrated 5/6):** a place drifting on one ring of 34-68 places at B's density
lifts lambda2 above every shuffle in 5 of 6 plants (ring 68: 3/3); B's top cores lie at or below their
shuffle. **Correction (move_pairs, #317):** the step from here to "no single-ring move wheel" is wrong: a
17-place move wheel with inverse pairs on frequent bigrams makes the fall. Only the drifting 34-68 ring falls.
A 17-place move wheel for the letters stays open.
(2) **unevaluable:** reading the ring order off the text: even in the plant the angles match the true
places only at 0.33-0.54, so a text of B's size would not give the wheel's order this way.
B ZL circle order (for the record, no claim): chcth t ko teo ta chckh pche tee sha to kche che ka ...
**Next:** the in-line fall as copy: does fable's in-line copy (I394, ~1/5 of body returns) alone give the
curve 1.13 1.24 ... 0.64 when laid on a 17-place move wheel?
Limits: Zipf homophones (B's top 10 cores carry 42 %); one affinity (distance <= 3, top 40); ZL, IT dependent.
