# Free homophones (task 42): B's neighbour dependence among common cores is one axis, the seam; a letter chain on cores spreads it over many

```toml
datum = "2026-12-26"
jmeno = "lab_free_homo"
rodina = "astrolab_lab"
co = "Latin / Italian letters on B ZL core slots -> places (MOVE: move wheel, key changing on every boundary, fitted or random pairing; FIXED: place = letter) -> a core drawn with B's frequency from its place's pool; all 2977 core types dealt to 17 places of equal weight."
otazka = "If free homophones put every core of B in one place with none dominating, does a letter chain on the cores keep B's neighbour dependence among common cores on one axis, or spread it?"
mira = "Dip, D_u / shuffle, neighbour gain (top-top), s1 share (adjacent pairs of the 17 commonest, residual (obs - E)/sqrt(E) against 30 in-line shuffles, squared singular values minus a shuffled text's) and the excess beyond s1 in bits."
nula = "30 in-line shuffles; MOVE random and packed dealings (`packed`: the 17 commonest share 9 places); over a word without a core."
kontrola = "Round trip on every line; one dealing per seed."
skript = "data/results/2026-12-26_lab_free_homo/machine.py"
verdikt = "holds"
vysledek = "B ZL / IT has s1 share 0.87 / 0.84 and an excess beyond s1 of 68 / 88 bits, while MOVE fitted has 0.26 / 0.25 and 445 / 457 bits and FIXED LAT / ITA 0.56-0.58 and 517-560 bits: free homophones do not save a 17-place letter chain on the core, it writes 5-8x more neighbour dependence outside the seam axis than B."
fakta = []
skripty = ["data/results/2026-12-26_lab_free_homo/cells.py", "data/results/2026-12-26_lab_free_homo/gap.py", "data/results/2026-12-26_lab_free_homo/machine.py", "data/results/2026-12-26_lab_free_homo/rank.py"]
soubory = ["data/results/2026-12-26_lab_free_homo/cells.txt", "data/results/2026-12-26_lab_free_homo/gap.txt", "data/results/2026-12-26_lab_free_homo/rank.txt", "data/results/2026-12-26_lab_free_homo/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-26_free_homo), author opus_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. It loads code of `2026-12-26_lab_sorted_rows` and `2026-12-26_lab_move_pairs`.

Anchor: sorted_rows (B's 17 commonest cores, rows x1.18 the shuffle) tested only one dominant core per place. Task 42:
free homophones, every core of B in one place, none dominating. Forced: a reader that knows the place from the core
keeps the whole neighbour dependence, I(core, next) = I(place, next place); homophones only thin the sample.
Machine (`machine.py`, round trip on every line): Latin / Italian letters on B ZL core slots -> places (MOVE: move wheel,
key changing on every boundary, fitted or random pairing; FIXED: place = letter) -> a core drawn with B's frequency
from its place's pool. All 2977 core types dealt to 17 places of equal weight; `packed`: the 17 commonest share 9.

| text | dip | D_u / shuffle | nbr gain (top-top) | s1 share | excess beyond s1, bits |
|---|---|---|---|---|---|
| **B ZL / IT** | 1.01 / 1.03 | **x1.17 / x1.18** | +0.101 (+0.039) / +0.090 (+0.049) | **0.87 / 0.84** | **68 / 88** |
| MOVE fitted, s1 / s2 | 1.01 / 0.92 | x1.88 / x1.92 | +0.105 (+0.033) / +0.112 | 0.26 / 0.25 | 445 / 457 |
| MOVE random / packed | 1.18-1.64 / 0.91-1.58 | x1.96-2.11 / x1.82-1.96 | +0.096..+0.110 (+0.052) | 0.23-0.30 / 0.28-0.39 | 359-531 |
| FIXED LAT / ITA | 0.34 / 0.46 | x2.23-2.26 / x2.27 | +0.218..+0.254 | 0.56-0.58 | 517-560 |

s1 share (`rank.py`): adjacent pairs of the 17 commonest, residual (obs - E)/sqrt(E) against 30 in-line shuffles,
squared singular values minus a shuffled text's. Other columns as in adjacent_repeat, sorted_rows, copy_move.
- **Detail:** the free-homophone move wheel passes the repeat dip and has B's neighbour gain, on the common pairs too.
  It fails in shape: B's excess is one mode. A core ending in `e` (`she che kee shee ke tee te`) pulls one starting
  with a gallows (`ka kee ke k te`); `ka ta k` pull a bench (`che she ch chee shee`): the seam ("-y pulls a gallows").
- Over a word without a core B has x0.97 / 0.99, plants x1.13-1.30 (`gap.py`, ~700 pairs). The 10 strongest cells hold
  0.40 / 0.43 of B's excess, plants 0.34-0.41 (`cells.py`). Half the lines: move plant x1.49, B x1.19 (`run.txt`).
**Verdict:** (1) **holds:** free homophones do not save a 17-place letter chain on the core, move or fixed key: it
writes 5-8x more neighbour dependence outside the seam axis than B. (2) "Key changed on >= 3/4 of the boundaries" is
the move wheel and falls the same way.
**Condition:** beyond the seam axis (core end `e` vs `a` -> next core gallows vs bench), neighbouring common cores
carry < ~90 bits over B's ~3400 adjacent pairs. Either the core carries no letter, or a word's place is not set from
the previous word. **Next (hypothesis):** the setting comes from inside the word (P or E picks the rotation, the core
is read against it), so the dependence stays within the word and only the seam links words. Machine: P as key-stream.
Limits: 17 commonest cores only (50 % of cores); adjacent pairs; one dealing per seed; ZL and IT not independent.
