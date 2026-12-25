# M35: Position-indexed wheel (`col = 0..L-1`) and decomposition of the gradient on the clean line interior `w2..w_{-3}`

```toml
datum = "2026-12-24"
jmeno = "lab_m35_line_pos_gradient"
rodina = "astrolab_lab"
co = "A position-indexed wheel with K=8 columns indexed by the position of the word in the line, tested on the clean line interior w2..w_{-3} of Currier B, plus a decomposition of the within-line gradients into left-index and right-distance parts."
otazka = "Does a position-indexed table or wheel col = 0..K-1 determine the content (P, M, E) of the words in the interior of a line?"
mira = "Blind ODD -> EVEN gain in mbit on P, M and E from the left index idx_left and the right distance on w2..w_{-3}, and controlled per-word slopes of the line profile at fixed (folio, L) with 200x within-group shuffle."
nula = "200x within-group shuffle at fixed (folio, L)."
kontrola = "Calibration on PLANT_POS_WHEEL passed: blind ODD -> EVEN gain M +32.0 mbit and E +197.8 mbit, with controlled slopes at fixed L of a-fam +0.070 per word, t/(k+t) +0.037 and -edy/-dy -0.032 (0/200, all purely on idx_left)."
skript = "data/results/2026-12-24_lab_m35_line_pos_gradient/machine.py"
verdikt = "no"
vysledek = "Blind ODD -> EVEN gain from idx_left on Currier B is P +0.9 / -0.3, M +5.7 / +1.9 and E -4.5 / -6.7 mbit against +197.8 mbit on the planted wheel, while t/(k+t) rises +1.92 / +1.85 pp per word (0/200) purely from the left."
fakta = []
skripty = ["data/results/2026-12-24_lab_m35_line_pos_gradient/machine.py"]
soubory = ["data/results/2026-12-24_lab_m35_line_pos_gradient/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m35_line_pos_gradient, lab code M35), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchors & corpora:** Currier B ZL (`12,978` clean interior words `w2..w_{-3}` on lines `L >= 7`) + IT (`12,694`).
- **Machine:** `M35PositionIndexWheel` (`K=8` columns indexed by the word position in the line, 100 % round-trip `200/200` lines).
- **Calibration (`PLANT_POS_WHEEL`, blind `ODD -> EVEN` on `w2..w_{-3}`):** `M: +32.0 mbit`, `E: +197.8 mbit`; controlled slopes at fixed `L`: `a-fam +0.070/word`, `t/(k+t) +0.037`, `-edy/-dy -0.032` (`0/200`, all purely on `idx_left`).

## Verdict on Currier B (ZL and IT alike)
1. **REFUTED - a position-indexed table/wheel `col = 0..K-1` does not determine the content of the word `(P, M, E)`:**
   - The blind `ODD -> EVEN` gain from `idx_left` on `w2..w_{-3}` is practically zero on Currier B: **`P: +0.9 / −0.3 mbit`**, **`M: +5.7 / +1.9 mbit`**, **`E: −4.5 / −6.7 mbit`** (vs `+197.8 mbit` on `PLANT_POS_WHEEL`).
2. **SPLIT of the interior line gradient (`w2..w_{-3}`, fixed `(folio, L)`, 200× within-group shuffle):**
   - **`t/(k+t)` rises by `+1.92 / +1.85 pp` per word (`0/200` ZL+IT) purely from the left (`idx_left | d_R = +1.80 / +1.70 pp`, `0/200`; `dist_right | i_L = 0`, `p=105-145/200`)** - from `26.5 %` at `w2` to `41.0-42.7 %` at `w-2`!
   - **`has ee` falls by `−0.85 / −0.87 pp/word` (`0/200` ZL+IT)** (dominantly `idx_left`, `−1.33 pp`, `0/200`), **`q-` falls by `−0.88 / −0.95 pp/word` (`0/200`)**, **`-edy/-dy` is completely flat in the interior (`p = 145-187/200`)**.
   - **The `a`-family (`I95`) rises by `+1.01 / +1.00 pp/word` (`0/200`)**, but in ZL it goes purely with **proximity to the right margin** (`dist_right | i_L = −1.00 pp`, `p=1/200`; `idx_left | d_R = +0.06 pp`, `p=171/200`) hand in hand with the shortening of words (`len(w) −0.05/word`, `5.25 → 4.59`).
   - In interior lines of a paragraph (`1..plen-2`, without the first and last), `-aiin/ain` rises only weakly (`+0.21-0.24 pp/line`, `p=10/200`).

## Forced condition going forward
Words in the line interior do not come from a positional table/columns by `col` (`E` gain `< 0`). From `I95/I96` two separate subtle effects remain: right-margin shortening + the `a`-family (`dist_right`), and a purely left-sided slope of the `k → t` swap (`+1.8 pp/word`) + a decrease of `ee` (`−0.9 pp/word`), that is a drift of free/pull parameters of the hand, not a switching of the alphabet.
