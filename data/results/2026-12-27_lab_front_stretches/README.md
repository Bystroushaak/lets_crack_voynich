# Does the front `qo` against `o` hold over a few words? No: it is a share of the page, not a state in the line

```toml
datum = "2026-12-27"
jmeno = "lab_front_stretches"
rodina = "astrolab_lab"
co = "Whether the front qo against o before a gallows holds over a few words inside a line (a slow state), or only follows the share of qo on the page."
otazka = "Does the front of one word say anything about the front of words one to six places beside it, once the page and the seam are held?"
mira = "Share of pairs in a line with the same front (qo or o), by the number of words between them, for words whose body begins with a gallows (3,970 in ZL)."
nula = "Each word gets the front of a word from the same page after the same last sign (with the same body where the page has enough of them)."
kontrola = "z for different bodies, 1 to 4 words apart: text with the seam alone -1.2 -0.7 -0.8 -0.8 / -1.1 -0.9 -0.6 -0.7; text where every page has its own share of q +0.6 -0.5 +0.1 +0.3 / +0.2 -0.5 -0.3 +0.2; a state that holds about five words +4.6 +2.7 +1.7 +1.1 / +4.5 +2.8 +1.5 +1.2. Passed."
skript = "data/results/2026-12-27_lab_front_stretches/machine.py"
verdikt = "no"
vysledek = "With a null from the same page the front of one word says nothing about the front of words one to six places beside it (z -0.1 to +1.2, at 6 words -1.1); with a null from the whole of B it looks like stretches (z +3.7 to +4.4), which is the share of qo on the page; the end of a paragraph is not touched by this trap (last three words q z -6.5 / -3.1 / -3.6 in ZL)."
fakta = []
skripty = ["data/results/2026-12-27_lab_front_stretches/machine.py"]
soubory = ["data/results/2026-12-27_lab_front_stretches/run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-27_front_stretches), author fable_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech.

**Anchor:** f85r1.29 `... qokchdy qotol okar otar otchy okam`: twice `qo`, then four times `o`, each time before a gallows. The run `ends_inside_paragraphs` left a trace that `q` comes in stretches.

**Machine:** `SlowFront`: the message is words without `q` and a state that changes now and then; the writer puts `q` only while the state is on, the reader drops every `q`. `read(write(x)) == x` on 1,343 / 1,336 lines.

**Measure and null:** words whose body begins with a gallows and whose front is `qo` or `o` (3,970 in ZL); share of pairs in a line with the same front by the number of words between them. Each word gets the front of a word from the same page after the same last sign (with the same body where the page has enough of them).

**Control (ZL / IT), z for different bodies, 1 to 4 words apart:** text with the seam alone `-1.2 -0.7 -0.8 -0.8` / `-1.1 -0.9 -0.6 -0.7` (the null reads a little under one higher); text where every page has its own share of `q`, `+0.6 -0.5 +0.1 +0.3` / `+0.2 -0.5 -0.3 +0.2`; a state that holds about five words `+4.6 +2.7 +1.7 +1.1` / `+4.5 +2.8 +1.5 +1.2`. Passed.

| words apart | the same front, different bodies, % | dealt within the page | z | z with a null from the whole of B (ZL) |
|---|---|---|---|---|
| 1 | 57.9 / 57.8 | 58.0 / 57.8 | -0.1 / +0.0 | +3.7 |
| 2 | 59.6 / 59.8 | 58.4 / 58.2 | +0.8 / +1.1 | +4.4 |
| 3 | 59.8 / 59.0 | 57.6 / 57.2 | +1.2 / +1.1 | +4.4 |
| 4 | 57.5 / 56.4 | 57.1 / 55.8 | +0.2 / +0.3 | +2.9 |
| 5 | 57.5 / 56.2 | 56.5 / 55.7 | +0.4 / +0.2 | +2.7 |
| 6 | 53.4 / 53.4 | 56.1 / 56.2 | -1.1 / -1.1 | +0.5 |

1. **FALLS (calibrated): a slow state of the front in the line.** With a null from the same page the front of one word says nothing about the front of words one to six places beside it.
2. **Trap:** with a null from the whole of language B it looks like stretches (`z +3.7` to `+4.4`). It is the share of `qo` on the page. The same trap was trace 3 in `ends_inside_paragraphs` (corrected there).
3. **The same body (a copy of a word, I394):** with a null from the page nothing above `z +1.6` (60 to 116 pairs); the test has no power for that.
4. **The trap does not touch the ends of paragraphs.** An internal check in the same lines (added to `q_needs_a_follower`): the front with the same body is as dealt on the fourth to sixth word from the end (`q` `z -0.9 / -0.6`, `o` `-0.7 / -0.8`, `ol/al` `+0.4 / -0.5`), on the last three it is not (`q` `-6.5 / -3.1 / -3.6` in ZL).

**What follows for the machine:** the front `qo` against `o` is decided by three things the reader sees: the page (share), the seam (end and bench of the word before it) and the end of a paragraph (the last three words). There is no memory in the line in between; a machine that would hold `qo` as a setting over several words does not write the manuscript.

**Limits:** only pairs `qo`/`o` before a gallows. A state shorter than two words or weaker than the planted one (mark left out in 0.9 of cases, persistence 0.8 per word) is not seen by the test. Currier A: without power (planted `+0.8`).
