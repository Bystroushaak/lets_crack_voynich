# Move steps: a 17-place move wheel mixes too fast for B's line; a slowly drifting place fits the shape

```toml
datum = "2026-12-26"
jmeno = "lab_move_steps"
rodina = "astrolab_lab"
co = "Writers place += key[letter] on a ring of n places, 0 at line start, Latin `s` = step 0, SMALL_FREQ = the other letters by frequency -> +1, -1, ..., +8, -8, RANDOM = the same 17 steps dealt at random; curve k = 1..8 against B ZL."
otazka = "If frequent letters are small steps (the axiom of small turns), does a move wheel reproduce B's core curve, with the peak at k = 2 and far pairs below 1?"
mira = "dist = squared distance of the curve (k = 1..8) to B ZL; tail k5-8 mean; the bigram gain ODD -> EVEN over unigram minus the same after permuting cores among the core slots of each line, in bits per core."
nula = "60 random keys on ring 17; the permutation of cores among the core slots of each line (`holdout*.txt`)."
kontrola = "Round trip; plants with as many core types as B (2977): ring 17 +0.03-0.05, ring 34 +0.10, ring 68 +0.15; plug-in MI gave B a negative gain at matched pairs (estimator bias, not used)."
skript = "data/results/2026-12-26_lab_move_steps/machine.py"
verdikt = "open"
vysledek = "Ring 17 SMALL_FREQ gives dist 0.213 (beats 18/30 random keys), ring 34 SMALL_FREQ 0.074 and ring 68 0.086 with tail k5-8 mean 0.77 / 0.76 (B 0.80); the neighbour gain is B ZL / IT +0.082 / +0.097; the later correction says a key pairing inverse steps on frequent bigrams makes the fall on 17 places, so the drifting place fits the shape but is not decisive."
fakta = []
skripty = ["data/results/2026-12-26_lab_move_steps/holdout.py", "data/results/2026-12-26_lab_move_steps/holdout_matched.py", "data/results/2026-12-26_lab_move_steps/machine.py", "data/results/2026-12-26_lab_move_steps/mi_check.py", "data/results/2026-12-26_lab_move_steps/mi_fair.py", "data/results/2026-12-26_lab_move_steps/mi_slots.py", "data/results/2026-12-26_lab_move_steps/ring17_best.py"]
soubory = ["data/results/2026-12-26_lab_move_steps/holdout.txt", "data/results/2026-12-26_lab_move_steps/holdout_matched.txt", "data/results/2026-12-26_lab_move_steps/mi_check.txt", "data/results/2026-12-26_lab_move_steps/mi_fair.txt", "data/results/2026-12-26_lab_move_steps/mi_slots.txt", "data/results/2026-12-26_lab_move_steps/ring17_best.txt", "data/results/2026-12-26_lab_move_steps/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-26_move_steps), author opus_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_adjacent_repeat`.

Anchor: the curve of B's gallows/bench cores (adjacent_repeat, move_runs), same core k words later /
in-line shuffle, ZL `1.13 1.24 1.08 1.01 0.91 0.87 0.76 0.64` (IT alike): peak at k = 2, far pairs below 1.
Forced: the axiom of small turns. If frequent letters are small steps, a return after two words (+d, -d)
beats a return after one (step 0), and the place stays near itself along the line.
Machine (`machine.py`, round trip): place += key[letter] on a ring of n places, 0 at line start; Latin
`s` = step 0 (move_runs); SMALL_FREQ = the other letters by frequency -> +1, -1, ..., +8, -8; RANDOM = the
same 17 steps dealt at random. dist = squared distance of the curve (k = 1..8) to B ZL.

| writer (LAT) | curve k = 1..8 | dist |
|---|---|---|
| ring 17 SMALL_FREQ | 1.05 1.26 0.89 0.96 0.88 0.93 0.89 1.02 | 0.213 (beats 18/30 random keys) |
| ring 17 RANDOM, 60 keys (`ring17_best.txt`) | tail k5-8 mean: median 0.98, min 0.86 (B 0.80) | median 0.282, best 0.072 |
| ring 34 SMALL_FREQ | 1.16 1.40 0.96 0.94 0.81 0.83 0.68 0.74 | **0.074** |
| ring 68 SMALL_FREQ | 1.16 1.42 0.96 0.95 0.80 0.82 0.66 0.75 | 0.086 (RANDOM best 0.097, median 0.319) |
Italian SMALL_FREQ is far worse (k2 0.69-0.78). Ring 34 / 68 tail k5-8 mean 0.77 / 0.76.
Counter-test (a drifting place makes neighbours predict each other), ODD -> EVEN bigram over unigram,
minus the same after permuting cores among the core slots of each line (`holdout*.txt`), b per core:
B ZL / IT **+0.082 / +0.097**; plants with as many core types as B (2977): ring 17 +0.03-0.05, ring 34
+0.10, ring 68 +0.15. (Plug-in MI gave B a negative gain at matched pairs: estimator bias, not used.)

**Verdict:** (1) **WRONG (move_pairs, #317): a key pairing inverse steps on frequent bigrams makes the fall;** was weak: a move wheel on 17 places does not reach B's fall at k = 5-8 (no key of 60 below
0.86 against 0.80; one plant per key, its noise not measured); (2) **fits, not decisive:** a place drifting slowly (34-68 places, steps <= 8) gives B's shape,
with or without the frequency-ordered key; (3) **unevaluable:** neighbour predictability puts B between
the 17-ring move and the drifting rings; it hangs on the homophone shape (B's top 10 cores carry 42 %)
and B's figure includes the seam into the core (M40).
**Condition:** whatever carries the core drifts along the line over 5-8 words; a 17-place move wheel
alone likely does not. **Next:** a matched null for drift (line weather that is not a wheel, e.g. a slow
vocabulary walk) and the Markov test: under a wheel, core i+2 depends on core i only through core i+1.
