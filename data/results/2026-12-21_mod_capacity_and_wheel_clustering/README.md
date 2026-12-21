# Modification Capacity `H(mod | stem, page)` and Physical `f57v` Ring Clustering Behind the `I610` A2 Below-Null Anomaly (I611)

```toml
datum = "2026-12-21"
jmeno = "mod_capacity_and_wheel_clustering"
rodina = "neon"
co = "Measure the two open follow-ups from I610: (1) per-word information capacity of the 5-axis modification vector H(mod_i | stem_i) and H(mod_i | stem_i, page) across ZL, IT, and ZL∩IT in Currier B and A, calibrated against folded 17-letter Latin and Italian; and (2) whether fewer distinct producible stems per +-15 deg window and physical clustering of similar items on f57v rings (re-measuring the Ring-3 cluster seen in I608) account for the 0/100 below-null anomaly of I610 Part A2 against 200x length-matched box.wheel.dealt_items.dealt_rings(..., matched=True)."
otazka = "How many bits per word does the 5-axis modification vector retain once normalized word stem and folio are fixed, and does lower distinct-stem diversity per +-15 deg window (linked to item clustering on f57v) account for why real f57v scored 0/100 below dealt_rings(matched=True) in I610 Part A2?"
mira = "Part 1: full word-entropy split H(word) = H(stem) + H(mod | stem), plug-in and Miller-Madow H(mod | stem, page) on all cells and on well-sampled n>=5 cells, plus held-out odd->even H_ce(mod | stem) for full_mod and each axis (pref, bench, e_cls, i_cls, oa). Part 2: distinct producible stems per +-15 deg bin (mean and max across 36 bins), token coverage normalized per distinct stem, and direct 2-gram Jaccard similarity of adjacent and within-+-15 deg items on f57v R1, R3, R4 vs 200x dealt_rings(matched=True)."
nula = "Folded 17-letter Caesar Latin and Boccaccio Italian reference entropies (Part 1); 200x length-matched box.wheel.dealt_items.dealt_rings(..., matched=True) plus a positive planted clustered-ring control sorting R1/R3/R4 items by normalized stem (Part 2)."
kontrola = "Pre-registered plan.md committed before code (faae7ca4); wording and limits refined after review. Tested on ZL, IT, and agreed ZL∩IT in Currier B and A (Part 1), and on ZL_B, IT_B, and f66r against 200x matched dealt rings via box.wheel.Wheel(discs='12|34') with a positive planted clustered-ring control passing 200/200 on every window-deficit and pooled Jaccard metric (Part 2). Limits: (1) Part 1 reports a bounded range rather than a whole-book average: raw plug-in (0.68-0.69 b B, 0.31-0.32 b A) is downward-biased by sparse n=1 cells, whereas n>=5 Miller-Madow (1.42-1.44 b B, 1.07 b A) covers only ~40% of Currier B tokens (frequent stems), and odd->even H_ce (2.71-2.91 b) is inflated by unseen rare stems. (2) These five axes (pref, bench, e_cls, i_cls, oa) omit the word-ending axis (present in the 4 Dec summary alongside prefix and e-count), so the capacity is a lower bound relative to an ending-inclusive modification channel. (3) 'Stem' here is a normalized manuscript word (H = 8.43-8.45 b), not a literal f57v wheel item. (4) Part 2 is not an independent confirmation: the Ring-3 cluster (dal, daiin, aiin, otal, ...) was already observed in I608 and motivated the hypothesis, while Ring 1 alone is inconclusive (179/200 adj, 170/200 win15), and no run deals Ring 3 alone to isolate its share. (5) Open alternative reading: adjacent words in ordinary manuscript lines are also similar to one another, so Ring 3 could simply be written like a line of text and say nothing about a device; testing that requires a manuscript-line-neighbor null instead of dealt rings. (6) The len>=2 cut constraint applies before stripping qo-/o- before gallows on R1 (so ok -> k leaves a 1-char normalized R1 piece pairing with 2-3 char R3/R4 endings -oin, -ol, -or; physical clustering here specifically reflects neighbors sharing openings like okeey/qokar/okal/okal or endings like dal/otal and daiin/aiin/daiin)."
skript = "data/results/2026-12-21_mod_capacity_and_wheel_clustering/mod_capacity_and_wheel_clustering.py"
verdikt = "partial"
vysledek = "(1) Given normalized word stem and folio, 5-axis modification capacity spans 0.682-0.687 b/word (plug-in, all cells, downward-biased) to 1.423-1.438 b/word (n>=5 Miller-Madow, ~40% of Currier B tokens; ZL∩IT_B 1.428 b; Currier A 0.315-0.318 b plug-in to 1.066-1.067 b n>=5 MM), led by pref (1.18-1.20 b) and bench (0.89 b). Across the entire A+B corpus, if a message sat solely in these five axes (excluding word endings), the whole book would carry ~19.4-45.1 kbit (~5.7-13.3k conditional 17-letter Latin characters at 3.39 b/char, only a few pages of prose), leaving ~85% of word entropy in the normalized stem. (2) Lower distinct-stem count per +-15 deg window (ZL_B 111.97 vs 120.08, z=-2.76, 0/200; IT_B 114.92 vs 123.85, z=-2.98, 0/200; f66r 16.97 vs 18.47, 4/200; planted clustered control 0/200) accounts for the I610 A2 below-null deficit on mean bin coverage once normalized per stem (Currier B 29-36/200; f66r 194/200). Direct 2-gram Jaccard neighbor similarity is higher at the pre-registered threshold on pooled R1+R3+R4 (adj 0.0867 vs 0.0589, z=+2.35, 195/200; win15 192/200) and Ring 3 (adj 192/200, win15 190/200 — re-measuring the cluster already seen in I608), while Ring 1 alone is inconclusive (179/200 adj, 170/200 win15) and an ordinary manuscript-line-neighbor null remains untested."
fakta = ["I611"]
skripty = ["data/results/2026-12-21_mod_capacity_and_wheel_clustering/mod_capacity_and_wheel_clustering.py"]
soubory = ["plan.md", "mod_capacity.tsv", "wheel_window_clustering.tsv"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

Pre-registered in [plan.md](plan.md) (`faae7ca4`) before writing [mod_capacity_and_wheel_clustering.py](mod_capacity_and_wheel_clustering.py); scope, whole-book capacity arithmetic, and non-independence/alternative-null limits refined after review. Directly follows up [I610](../2026-12-20_stem_mod_and_multislot/README.md) Parts A1 and A2.

## 1. Part 1 — Modification Capacity `H(mod | stem, page)` (`mod_capacity.tsv`)

Using the exact 5-axis decomposition from `I610` (`stem_i` = normalized manuscript word, not a literal `f57v` wheel item; `mod_i = (pref, bench, e_cls, i_cls, oa)`, omitting word endings), word entropy splits as `H(word) ≈ H(stem) + H(mod | stem)` (wheel-independent word-entropy calculation):

| Dataset | Axis | `n_tokens` | `H(word)` | `H(stem)` | `H(mod \| stem)` plug / `n>=5` MM | `H_ce` (`odd→even`) | `H(mod \| stem, page)` plug / `n>=5` MM |
| --- | --- | ---: | ---: | ---: | --- | ---: | --- |
| `ZL_B` | `full_mod` | `23,188` | `9.806 b` | `8.427 b` | `1.316` / `1.539 b` | `2.731 b` | `0.682` / **`1.423 b`** (`n=9,374`) |
| `IT_B` | `full_mod` | `22,823` | `9.849 b` | `8.453 b` | `1.333` / `1.567 b` | `2.710 b` | `0.687` / **`1.438 b`** (`n=9,117`) |
| `ZL∩IT_B` | `full_mod` | `9,325` | `9.348 b` | `8.022 b` | `1.275` / `1.559 b` | `2.910 b` | `0.531` / **`1.428 b`** (`n=2,589`) |
| `ZL_A` / `IT_A` | `full_mod` | `11,337 / 11,133` | `9.768 / 9.798 b` | `8.711 / 8.742 b` | `1.025` / `1.308–1.316 b` | `2.877–2.895 b` | `0.315–0.318` / **`1.066–1.067 b`** |
| `ZL_B` / `IT_B` | `pref` (gallows) | `8,434 / 8,373` | — | — | `1.21–1.22` / `1.35–1.36 b` | `1.45–1.47 b` | `0.71` / **`1.18–1.20 b`** |
| `ZL_B` / `IT_B` | `bench` (`sh`/`ch`) | `8,780 / 8,754` | — | — | `0.70` / `0.85–0.86 b` | `0.90–0.91 b` | `0.36` / **`0.89 b`** |
| `ZL_B` / `IT_B` | `i_cls` (`i>=1`) | `4,583 / 4,567` | — | — | `0.77` / `0.89–0.90 b` | `0.93–0.94 b` | `0.43` / **`0.74–0.75 b`** |
| `ZL_B` / `IT_B` | `e_cls` (`e>=1`) | `10,224 / 10,209` | — | — | `0.60` / `0.70 b` | `0.75–0.77 b` | `0.35` / **`0.69–0.70 b`** |
| `ZL_B` / `IT_B` | `oa` (`o`/`a`) | `14,054 / 14,002` | — | — | `0.38–0.39` / `0.46–0.47 b` | `0.72–0.75 b` | `0.17` / **`0.36–0.37 b`** |

- **Calibration & whole-book capacity arithmetic:** On folded 17-letter Caesar Latin and Boccaccio Italian, `H1_char = 3.84 / 3.83 b`, conditional `H2_char = 3.39 / 3.33 b`, and `H1_word = 10.66 / 9.68 b` (`6.01 / 4.78` chars/word). Across the entire `ZL` Currier A+B corpus (`23,188` B + `11,337` A words):
  - Applying the `n >= 5` Miller-Madow values (`1.423 b` B, `1.066 b` A — an upper-leaning estimate since `n >= 5` covers only ~40% of Currier B tokens on frequent stems, not a whole-book average) gives `~45.1 kbit`, or **`~13.3k` conditional 17-letter Latin characters** at `3.385 b/char` (`IT`: `~44.7 kbit`, `~13.2k` chars).
  - Using raw plug-in values across all cells (`0.682 b` B, `0.318 b` A — downward-biased by sparse `n = 1` cells) gives `~19.4 kbit`, or **`~5.7k` conditional 17-letter Latin characters** (`IT`: `~19.2 kbit`, `~5.7k` chars).
  - Thus, if a plaintext message sat **solely** inside these five modification axes, the entire manuscript would carry only a few pages of prose (~6–13k letters), while `~85%` of word entropy (`~8.4 b/word`) sits in the normalized stem.
- **Key limits:** (i) The five axes exclude the **word-ending axis** (which was part of the 4 Dec summary alongside prefix and `e`-count), so these figures are a **lower bound** relative to an ending-inclusive modification channel; (ii) `"stem"` here is a normalized manuscript word (`H = 8.43–8.45 b`), not a literal item from `f57v`.

## 2. Part 2 — Window Stem Diversity and Ring Clustering Behind the `I610` A2 `0/100` Deficit (`wheel_window_clustering.tsv`)

Part 2 calls `box.wheel.Wheel(discs="12|34")` and `box.wheel.dealt_items.dealt_rings(..., matched=True)` directly; both item identity and physical angular position on `f57v` directly drive every metric below (`200×` length-matched `dealt_rings` + positive planted clustered-ring control sorting `R1`, `R3`, `R4` items by normalized stem):

| Metric | Real `f57v` | `200× matched` mean | `z` | Real `> matched` | Planted clustered (`> matched`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `ZL_B_mean_stems_per_bin` | **`111.97`** | `120.08` | `-2.76` | **`0/200`** | `94.22` (`0/200`) |
| `IT_B_mean_stems_per_bin` | **`114.92`** | `123.85` | `-2.98` | **`0/200`** | `97.61` (`0/200`) |
| `f66r_mean_stems_per_bin` | **`16.97`** | `18.47` | `-2.42` | **`4/200`** | `13.33` (`0/200`) |
| `all_producible_mean_stems_per_bin` | `1,780.81` | `1,822.90` | `-1.59` | `11/200` | `1,576.50` (`0/200`) |
| `ZL_B_best_tok_cov_pct` | `24.59%` | `29.66%` | `-2.54` | `0/200` | `22.70%` (`0/200`) |
| `ZL_B_mean_cov_per_stem_pct` | `0.1771%` | `0.1812%` | `-1.13` | `29/200` | `0.1704%` (`2/200`) |
| `IT_B_mean_cov_per_stem_pct` | `0.1763%` | `0.1796%` | `-0.92` | `36/200` | `0.1683%` (`1/200`) |
| `f66r_mean_cov_per_stem_pct` | **`0.9067%`** | `0.8852%` | `+1.79` | **`194/200`** | `0.8725%` (`24/200`) |
| `jaccard_adj_R134_pooled` | **`0.0867`** | `0.0589` | `+2.35` | **`195/200`** | `0.1523` (`200/200`) |
| `jaccard_win15_R134_pooled` | **`0.0834`** | `0.0520` | `+1.90` | **`192/200`** | `0.1716` (`200/200`) |
| `jaccard_adj_R3` | **`0.1310`** | `0.0793` | `+2.02` | **`192/200`** | `0.1595` (`199/200`) |
| `jaccard_win15_R3` | **`0.1225`** | `0.0603` | `+1.80` | **`190/200`** | `0.2076` (`200/200`) |
| `jaccard_adj_R1` | `0.0693` | `0.0494` | `+1.29` | `179/200` | `0.1649` (`200/200`) |

- **Accounting for the `I610` A2 deficit:** Real `f57v` generates the exact same total vocabulary (`12,243` producible stems; `375` `ZL_B` stems) as `dealt_rings(matched=True)`, yet puts fewer distinct stems into each `±15°` window (`0/200` on `ZL_B` and `IT_B`, `4/200` on `f66r`, matching the planted clustered control `0/200`). Fewer distinct stems per window and lower token coverage are mechanically close; the new check is that **dividing mean-bin coverage by distinct stems removes the Currier B deficit (`29/200` `ZL_B`, `36/200` `IT_B`)** and turns `f66r` slightly positive (`194/200`, `z = +1.79`), while best-bin coverage per stem on Currier B remains modestly below null (`4–11/200`). Which ring drives the deficit is not yet isolated (no run deals Ring 3 alone).
- **Non-independence and open alternative reading:** Direct 2-gram Jaccard similarity of nearby items is higher at the pre-registered threshold (`>= 190/200`, `z ≈ +1.8..+2.35`) on pooled `R1+R3+R4` (`195/200` adj, `192/200` win15) and on **Ring 3** (`192/200` adj, `190/200` win15), while **Ring 1 alone is inconclusive** (`179/200` adj, `170/200` win15). Because the Ring-3 cluster (`dal, daiin, aiin, otal, ...`) was already observed in `I608` and motivated this hypothesis, the Ring-3 Jaccard measurement is a re-measurement rather than an independent confirmation. Moreover, adjacent words in ordinary manuscript lines are also similar to one another — so Ring 3 could simply be written like a line of text and say nothing about a cipher device. Separating those interpretations requires comparing Ring 3 against a **manuscript-line-neighbor null** rather than dealt rings.

### 2.1 Concrete Single-Window Example (`bin 33`, `330° ± 15°`)
The highest-coverage `ZL_B` window on physical `f57v` **for normalized carrier stems** is **`bin 33` (`330° ± 15°`, i.e. `Δ = R3/4 - R1 ∈ [315°, 345°]`)**, which hits `123` distinct `ZL_B` stems (`24.59%` of tokens; note that this optimum is specific to normalized stems — pairing e.g. `sher + oteeody` at `326.5°` — whereas raw unnormalized pieces in `I618` / `I290` peak at the mirror phase `Δ = +32°..+40°`, where `R1:qokar + R4:oteeody` sits at `+32.05°`). Inside this single window, clustered physical neighbors — notably the Ring-3 arc spanning places `24..2` across wheel zero (`308.55°`: `dal@227 | daiin@248 | aiin@260 | otal@273 | daro@285 | daiin@310 | otey@321`) and Ring 1 `206°–244°` (`okeey | daram | qokar | okal | okal`) — collide repeatedly onto the same stems instead of generating distinct ones:

| Stem in `bin 33` (`330° ± 15°`) | `ZL_B` tokens | Distinct item-pairs colliding in `bin 33` | Concrete `R1` + `R3/R4` pairs (`Δ`) |
| --- | ---: | ---: | --- |
| `chedy` | `1,048` | `1` | `R1:sher(che)` + `R4:oteeody(dy)` (`326.5°`) |
| `koin` | `927` | `1` | `R1:okey(k)` + `R4:aiin(oin)` (`318.4°`) |
| `key` | `591` | `1` | `R1:okees(k)` + `R3:otey(ey)` (`334.4°`) |
| `kol` | `367` | `2` (3 hits) | `R1:okeey(k)` + `R3:deeodal(ol)` (`315.9°`), **`R1:okal@236` + `R4:otodal` (`337.1°`)**, **`R1:okal@244` + `R4:otodal` (`329.6°`)** |
| `toin` | `365` | `1` | `R1:oty(t)` + `R3:chedaiin(oin)` (`325.4°`) |
| `kor` | `331` | **`5`** | `R1:okeey(k)` + `R3:tchor(or)` (`343.2°`), `R1:okeey(k)` + `R4:teodar(or)` (`340.7°`), `R1:qokar(k)` + `R3:tchor(or)` (`322.2°`), ... |
| `tor` | `252` | `2` | `R1:otey(t)` + `R3:aros(or)` (`325.7°`), `R1:otey(t)` + `R4:ar(or)` (`332.6°`) |
| `cheol` / `chol` | `212 / 200` | `2` | `R1:sh(ch)` + `R3:lkeeol(eol/ol)` (`342.1°`), `R1:sher(che)` + `R3:otal(ol)` (`340.4°`) |
| `soin` | `157` | **`4`** | `R1:soeos(so)` + `R3:daiin(in)` (`343.1°`), `R1:soefchees(so)` + `R4:aiin(in)` (`339.7°`), ... |
