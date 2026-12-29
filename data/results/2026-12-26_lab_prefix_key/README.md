# Prefix as key: E sets nothing; P as a key-stream falls on the repeat; neighbours sharing P still depend 3-5x more

```toml
datum = "2026-12-26"
jmeno = "lab_prefix_key"
rodina = "astrolab_lab"
co = "B ZL words keep their real P and E; a Latin letter l goes to place (l + rot[P]) mod 17 (KEY_P) or rot[E] (KEY_E), a core is drawn from free_homo's pools; P / E types dealt to 17 rotations of equal weight; reader l = place(core) - rot; CHECK: rot = 0."
otazka = "If the word's place is set from inside the word (the prefix P or the end E as a key-stream), do neighbours sharing the part behave like a fixed key, with letter bigram and repeat avoidance?"
mira = "Excess of the squared singular values of the residual against the in-line shuffle of whole words minus a shuffled text's (core > next core, beyond s1), split per 1000 pairs by same / different P and E; core repeat = obs / shuffle for same / different P."
nula = "In-line shuffle of whole words; the CHECK with rot = 0 (fixed key with free homophones)."
kontrola = "Round trip on every word; plants KEY_P, KEY_E (s1 / s2) and CHECK."
skript = "data/results/2026-12-26_lab_prefix_key/machine.py"
verdikt = "partly"
vysledek = "Same-E neighbours of B carry 10-29 per 1000 against 140-217 in the plant (E as key falls) and same-P neighbours repeat the core x0.98 / x1.01 against x0.52-0.59 for KEY_P (P as key-stream falls); B's neighbours with the same P depend 106 / 21 and 86 / 41 per 1000 (same / different P), a trace left open."
fakta = []
skripty = ["data/results/2026-12-26_lab_prefix_key/diag.py", "data/results/2026-12-26_lab_prefix_key/machine.py", "data/results/2026-12-26_lab_prefix_key/same_part.py"]
soubory = ["data/results/2026-12-26_lab_prefix_key/diag.txt", "data/results/2026-12-26_lab_prefix_key/run.txt", "data/results/2026-12-26_lab_prefix_key/same_part.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-26_prefix_key), author opus_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. It loads code of `2026-12-26_lab_free_homo`.

Anchor: free_homo left one way for a letter in the core: the word's place is set not by the previous word but from
inside the word. Forced: a key-stream part leaves only the seam between words (passes free_homo's test), and two
neighbours with the same part share the rotation, so for them it is a fixed key: letter bigram, repeat avoidance.
Machine (`machine.py`, round trip on every word): B ZL words keep their real P and E; a Latin letter l goes to place
(l + rot[P]) mod 17 (KEY_P) or rot[E] (KEY_E), a core is drawn from free_homo's pools; P / E types dealt to 17
rotations of equal weight. Reader: l = place(core) - rot. CHECK: rot = 0 (fixed key with free homophones).

| text | core > next core, beyond s1 | same P / diff P, per 1000 | same E / diff E | core repeat, same P / diff P |
|---|---|---|---|---|
| **B ZL / IT** | 67 / 70 | **106 / 21**, **86 / 41** | 29 / 18, 10 / 31 | **x0.98 / x1.14**, x1.01 / x1.14 |
| KEY_P s1 / s2 | 67 / 85 | 158 / 60, 185 / 50 | 117 / 24, 140 / 20 | x0.52 / x1.03, x0.59 / x0.88 |
| KEY_E s1 / s2 | 31 / 11 | 21 / 19, 32 / 8 | 140 / 15, 217 / 2 | |
| CHECK rot 0 | 511 | 196 / 143 | 223 / 140 | x0.40 / x0.35 |

Excess = squared singular values of the residual against the in-line shuffle of whole words, minus a shuffled text's
(as free_homo/rank.py); split columns per 1000 pairs (`same_part.py`); repeat = obs / shuffle (`diag.py`).
- Within the word (`run.txt`): B's P x core and E x core tables hold more spread structure beyond two modes (P 220 /
  235, E 1194 / 1398) than the plants put there (95-99, 521-574): the word's grammar hides a key, unevaluable.
- B's same-P excess is not repeated words: without the diagonal it stays 99 / 99 (KEY_P 146 / 161, CHECK 250).

**Verdict:** (1) **falls:** E as key: same-E neighbours of B carry 10-29 per 1000, the plant 140-217. (2) **falls:** P
as key-stream with Latin: same-P neighbours would avoid repeating the core (x0.52-0.59; Italian's fixed key 0.65),
B does not (x0.98 / 1.01). (3) **trace, open:** B's neighbours with the same P depend beyond the seam 3-5x more
than those with different P (99 off-diagonal); a mixture of per-prefix seams could make it and is not checked.
**Detail:** a core repeats next to itself more when the prefix changes (x1.14 / 1.14) than when it stays (x0.98).
**Condition:** a word's place is not set by its own P or E alone. Whatever sets it, a repeated core prefers a new P.
**Next (hypothesis):** two discs, P and core, and the hand moves one of them per word: same P -> the core moved,
different P -> the core may stay. Machine: per word the letter picks which disc moves and by how much.
Limits: Latin only; P has ~6 frequent types; 17 commonest cores; ZL and IT not independent.
