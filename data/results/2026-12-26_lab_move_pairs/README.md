# Move pairs: a 17-place move wheel gives B's core curve when its inverse pairs sit on frequent bigrams

```toml
datum = "2026-12-26"
jmeno = "lab_move_pairs"
rodina = "astrolab_lab"
co = "A 17-place move wheel (place += key[letter]) writing letters on B ZL core slots; the place returns after two moves iff the two letters have opposite steps (+d, -d) or are both the step-0 letter, so lag 2 depends only on which letters the key pairs as inverses."
otazka = "Which pairing of inverse letters on a 17-place move wheel gives B's core repeat curve, and is the curve enough to identify the key?"
mira = "Curve k = 1..8 and its distance to B for MAX pairing, MIN pairing, 60 random pairings and hill-climbed keys; P(two cores of one line are equal); runs of 4+ expected under in-line shuffle."
nula = "60 random pairings (k2 median 1.05, 90 % [0.81, 1.30], max 1.36); cores of B shuffled across the text; plant with cores from B's own types dealt at random to the 17 places."
kontrola = "Round trip; the plant's curve is noise (dist 0.13-0.24); hill-climbed keys re-scored (`fit.txt`)."
skript = "data/results/2026-12-26_lab_move_pairs/machine.py"
verdikt = "holds"
vysledek = "The hill-climbed keys give `1.10 1.21 1.07 0.96 0.88 0.88 0.77 0.67` at distance 0.013-0.030 to B (ZL vs IT 0.006) while B's k2 is in the top ~10 % of random pairings; P(two cores of one line are equal) is B 0.0434, B with cores shuffled across the text 0.0270, plant 0.0114; runs of 4+ expected B 4.0, plant 0.1; the three fitted keys have different pairings, so the curve does not identify the key."
fakta = []
skripty = ["data/results/2026-12-26_lab_move_pairs/fit.py", "data/results/2026-12-26_lab_move_pairs/line_concentration.py", "data/results/2026-12-26_lab_move_pairs/machine.py", "data/results/2026-12-26_lab_move_pairs/signature.py"]
soubory = ["data/results/2026-12-26_lab_move_pairs/fit.txt", "data/results/2026-12-26_lab_move_pairs/line_concentration.txt", "data/results/2026-12-26_lab_move_pairs/run.txt", "data/results/2026-12-26_lab_move_pairs/signature.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-26_move_pairs), author opus_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. It loads code of `2026-12-26_lab_copy_move`.

Anchor: B's core repeat curve ZL `1.13 1.24 1.08 1.01 0.91 0.87 0.76 0.64`; fable's "the whole word comes
back one word later" (I394). Forced: on a 17-place move wheel (place += key[letter]) the place returns
after two moves iff the two letters have opposite steps (+d, -d) or are both the step-0 letter (Latin `s`,
move_runs); so lag 2 depends only on which letters the key pairs as inverses.
Machine (`machine.py`, round trip; letters on B ZL core slots, other words do not turn the wheel).

| key (Latin, s = 0) | curve k = 1..8 | dist to B |
|---|---|---|
| MAX pairing (a-r b-d c-o e-t f-l gh-p i-n m-u) | 0.89 1.53 1.11 0.97 0.86 0.77 0.69 0.75 | |
| MIN pairing | 1.35 0.48 1.00 1.06 1.02 1.07 1.13 1.08 | |
| RANDOM pairings (60): k2 median 1.05, 90 % [0.81, 1.30], max 1.36 | | |
| hill-climbed, 3 starts (`fit.txt`), re-scored | 1.10 1.21 1.07 0.96 0.88 0.88 0.77 0.67 | 0.013-0.030 (ZL vs IT 0.006) |
The three fitted keys have different pairings: the curve does not identify the key.
**Correction (#317):** move_steps' verdict (1) and core_ring's "no single-ring move wheel explains the fall"
are wrong: a peak at k = 2 takes repeats from far pairs in the same line, so the fall comes with it.

With cores from B's own types dealt at random to the 17 places (`signature.txt`, `line_concentration.txt`):
P(two cores of one line are equal): **B 0.0434**, B with cores shuffled across the text 0.0270, plant 0.0114;
runs of 4+ expected under in-line shuffle: B 4.0, plant 0.1; the plant's curve is noise (dist 0.13-0.24).
**Verdict:** (1) **holds:** a 17-place move wheel (Latin, s = 0) can write B's core curve; the inverse pairs
must lie on frequent Latin bigrams (B's k2 is in the top ~10 % of random pairings). (2) **holds:** the core
for a place is not drawn from a random share of B's types: B's cores agree 2.4x more often than such a
plant (0.027 against 0.011), as if each place wrote one dominant core about 2/3 of the time; and a line
adds 1.6x on top (0.043): the line's choice of cores is weathered.
**Next:** pools with one dominant core per place (B's 17 commonest cores as the 17 places), plus a line
state that shifts the homophone choice; then the blind solver on the move wheel with these pools.
Limits: 8 numbers fitted with a free key (overfit); one Latin text; cores only on core slots; ZL only.

Review note (28 Dec 2026, wheel agent): the number two cores of one line the same 0.0434 against 0.0270 with cores shuffled across the text is the page-null trap (a same-line likeness needs a same-page null that keeps the seam); the main point, that three different keys imitate the core curve, stands.
