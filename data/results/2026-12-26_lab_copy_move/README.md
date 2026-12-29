# Copy + move: an in-line copy cannot be marked by being the same word

```toml
datum = "2026-12-26"
jmeno = "lab_copy_move"
rodina = "astrolab_lab"
co = "A machine with a move wheel of 17 places for the letters (place += key[letter], Latin, s = 0), B ZL's 2977 core types dealt to the places, and with probability c a copy of a word at distance 2 + Geom(1/2); the reader skips a word equal to an earlier word at distance >= 2 and takes equal to the previous word as step 0."
otazka = "If the in-line copy that carries no letter is marked only by being the same word, can the reader tell copies from letters, and does that write B's repeat curve?"
mira = "Curve of core repeats k = 1..8, its distance to B ZL, R/shuffle, runs of 4+ against the shuffle, neighbour gain."
nula = "In-line shuffle (R/shuffle); the plant with c = 0 (2 keys), 0.1, 0.2, 0.3."
kontrola = "Round trip on every line of the machine."
skript = "data/results/2026-12-26_lab_copy_move/machine.py"
verdikt = "holds"
vysledek = "B ZL core curve `1.12 1.26 1.07 1.00 0.91 0.88 0.77 0.65`, R/shuffle 1.00, runs of 4+ 9 vs 4.0, neighbour gain +0.082; the plant with c = 0 gives `4.07 0.49 0.31 0.16 0.06 0 0 0` (distance 12.2-13.1), with c = 0.1 `0.44 2.01 1.41 1.13 0.75 0.59 0.44 0.36` (1.46-1.69) and runs of 4+ 0: marking a copy by identity splits repeats by kind, which B does not show."
fakta = []
skripty = ["data/results/2026-12-26_lab_copy_move/machine.py"]
soubory = ["data/results/2026-12-26_lab_copy_move/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-26_copy_move), author opus_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_move_steps`, `2026-12-26_lab_move_runs` and `2026-12-26_lab_core_ring`.

Anchor: B's core repeat curve (ZL `1.12 1.26 1.07 1.00 0.91 0.88 0.77 0.65`, IT alike), R/shuffle 1.00,
runs of 4+ 9 vs 4.0. fable (I394): about 1/5 of body returns in a line are an earlier word written again,
at distance >= 2. Left open by move_runs / move_steps / core_ring: a 17-place move wheel for the letters,
with the fall along the line coming from another step. Forced: if that step is a copy that carries no
letter, the reader must tell copies from letters.
Machine (`machine.py`, round trip on every line): place += key[letter] on 17 places (Latin, s = 0); B ZL's
2977 core types dealt to the 17 places, each place writing its own cores with B's frequencies (the plant's
core distribution is B's); with probability c the hand writes again a word at distance 2 + Geom(1/2).
Reader: equal to the previous word = step 0; equal to an earlier word (distance >= 2) = copy, skipped; so
the writer must change any genuine word that would equal an earlier one at distance >= 2.

| text (core slots of B ZL) | curve k = 1..8 | dist | R/sh | 4+ vs sh | nbr gain |
|---|---|---|---|---|---|
| **B ZL** | 1.12 1.26 1.07 1.00 0.91 0.88 0.77 0.65 | 0 | 1.00 | 9 vs 4.0 | +0.082 |
| c = 0 (2 keys) | 4.07 0.49 0.31 0.16 0.06 0 0 0 | 12.2-13.1 | | 0 | +0.08 |
| c = 0.1 | 0.44 2.01 1.41 1.13 0.75 0.59 0.44 0.36 | 1.46-1.69 | | 0 | +0.04-0.06 |
| c = 0.2 / 0.3 | 0.15 2.25 1.43 ... / 0.09 2.16 1.44 ... | 1.98-2.27 | (plant R/sh is noise) | 0 | -0.11-0.00 |

**Verdict (holds):** a reader that knows a copy by its being the same word forces the writer to avoid every
chance repeat at distance >= 2, so repeats split by kind: at k = 1 only zero steps (4.1x), at k >= 2 only
copies (2x at k = 2, 0.1-0.4 at k = 1). B has neither: its repeats at k = 1..8 stand at 0.65-1.26 of the
shuffle, mostly chance meetings of common cores, as a free homophone choice gives.
**Condition:** fable's in-line copies are not null words marked by identity. Either a copy carries a letter
itself (it is a move that happens to land on the same item), or something other than the word tells the
reader (a mark, a place in the line), or the reader does not skip them.
**Next:** the copy as a move: a return of the same body with its prefix two words later is the step pair
(+d, -d) on a 17-place wheel; which letter pairs would that be in Latin (s = 0), and is their rate B's?
Limits: one reader rule (exact identity) and one copy-distance law; ZL only for the plants.
