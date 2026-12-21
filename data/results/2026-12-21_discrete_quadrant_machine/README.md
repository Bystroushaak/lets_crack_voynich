# Discrete Two-Step-Per-Word Quadrant-Carry Machine (`Working Machine #17`) and Zero-Parameter Quadrant-Transition Test (I640)

```toml
datum = "2026-12-21"
jmeno = "discrete_quadrant_machine"
rodina = "discrete_wheel_machine"
co = "Two-part constructive test on discrete f57v items (NO 0.2-deg angular slits, NO box.wheel.thread): Part 1 builds Working Machine #17 (WM17, script machine14.py + machine14_diagram.svg), a 100% lossless, zero-mental-arithmetic, two-letters-per-word quadrant-carry cipher (pieces and quadrants are verified cuts of drawn f57v; the choice of 17 heads per quadrant and 17 tails and their assignment to letters is hand-made, not fitted to the text) tested spaced and space-free on 10,000 folded letters of Caesar Latin plus an honest manuscript audit with equal-size vocabulary and PAGE_SHUF baselines; Part 2 runs a zero-parameter physical test of whether drawn f57v's 4-quadrant (QUAD4) or 2-beak (BEAK2) item placement captures cross-word transitions (I_HH, I_TH, SAME_HH) better than 200x PAGE_SHUF, 200x END_MATCH_SHUF, 200x DEALT_MATCHED, and 200x DEALT_POOLED_MATCHED"
otazka = "Can a discrete two-letters-per-word quadrant-carry wheel machine using verified cuts of drawn f57v losslessly round-trip Latin without spaces and avoid I579's capacity wall — and does drawn f57v's physical 4-quadrant (QUAD4) or 2-beak (BEAK2) item placement organize cross-word transitions in real Voynich prose better than word-order shuffles, ending-matched shuffles, and matched dealt wheels?"
mira = "Part 1: exact 100% spaced & space-free round-trip on 10,000 folded Caesar Latin letters + honest coverage/carry-run audit against equal-size vocabulary and PAGE_SHUF baselines; Part 2: a (partition, metric, null) cell is evaluable iff exact real-density PLANT_100 clears >= 196/200 (strict '<'), and passes H_quadrant_carry iff drawn f57v clears >= 196/200 against ALL FOUR nulls (PAGE_SHUF, END_MATCH_SHUF, DEALT_MATCHED, DEALT_POOLED_MATCHED) in both ZL and IT"
nula = "200x PAGE_SHUF (within-page interior word-order shuffle), 200x END_MATCH_SHUF (within-page shuffle preserving exact ending buckets {-dy, -y, -n, -l, -r, oth}), 200x DEALT_MATCHED (box.wheel.dealt_items.dealt_rings matched=True, pooled=False), and 200x DEALT_POOLED_MATCHED (matched=True, pooled=True)"
kontrola = "Part 1: 100% lossless spaced & space-free round-trip verified on 10,000 Caesar Latin letters (5,000 words) + 1,000 random strings; Part 2: all 16/16 PLANT_100 AND all 16/16 PLANT_50 cells pass 196-200/200 across all 4 nulls (all cells evaluable)"
skript = "data/results/2026-12-21_discrete_quadrant_machine/quadrant_carry_test.py"
verdikt = "partly"
vysledek = "Part 1 (Working Machine #17, WM17) succeeds as a constructive benchmark on Latin: pieces and quadrants are verified cuts of drawn f57v, while the choice of 17 heads per quadrant and 17 tails and their assignment to letters is hand-made (not fitted to the text); it achieves 100% lossless spaced and space-free decoding on 10,000 folded Caesar Latin letters (5,000 words, mean length 4.78, H=8.55 b, zero 0.2-deg slits, zero mental arithmetic, clearing I579/I590 walls), while falling far short of manuscript prose (864 unique word-forms cover 26.44%/26.91% of Currier B vs 79.13%/78.76% for the top-864 B vocabulary; carry pairs 3.28%/3.41% vs 3.11%/3.18% PAGE_SHUF). Part 2 (zero-parameter physical QUAD4 & BEAK2 test; all 16/16 PLANT_100 and 16/16 PLANT_50 pass 196-200/200): 0/2 partitions pass all 4 nulls — drawn f57v QUAD4 on Currier B beats both word-order nulls 200/200 in ZL and IT even after exact ending matching (I_HH 0.0132/0.0147 b, I_TH 0.0203/0.0216 b, SAME_HH +2.83/+3.02 pp: PAGE_SHUF 200/200, END_MATCH_SHUF 199-200/200; BEAK2 I_TH also beats PS/ES 200/200 on Currier A), yet sits squarely inside matched dealt wheels (QUAD4 Currier B DM 89-142/200, DP 73-138/200; BEAK2 Currier B I_HH ~0.0000 b, DM 5/1; Currier A DM 116-179/200, DP 119-182/200; f58rv 0 cells >= 196/200). This reflects the known cross-word dependence (I479, I605, I609, I615) seen through one four-way partition of word starts; matched dealt wheels reproduce the same, so drawn f57v's static Q1..Q4 and 2-beak item placements do not drive the transitions."
fakta = ["I640"]
skripty = [
  "data/results/2026-12-21_discrete_quadrant_machine/machine14.py",
  "data/results/2026-12-21_discrete_quadrant_machine/quadrant_carry_test.py",
]
soubory = [
  "data/results/2026-12-21_discrete_quadrant_machine/plan.md",
  "data/results/2026-12-21_discrete_quadrant_machine/machine14_diagram.svg",
  "data/results/2026-12-21_discrete_quadrant_machine/machine14_audit.tsv",
  "data/results/2026-12-21_discrete_quadrant_machine/quadrant_carry_results.tsv",
]
data_v_gitu = true
vyplneno = true
```

Directly calls `box.sources.wheel.glyphs`, `box.wheel.dealt_items.dealt_rings`, `box.wheel.knife.SPECIAL`, and `box.sources.pages` (does **not** use `box.wheel.thread` or continuous `0.2°` angular slits). Blind pre-registration: [plan.md](plan.md) (committed before code at `56785e0b`, seed `20261221`, zero parameter deviations). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

## 1. Pre-Registered Verdict — By the Letter First

1. **Part 1 — Working Machine #17 (`WM17`, script `machine14.py` + `machine14_diagram.svg` + `machine14_audit.tsv`; numbered #17 as the next free slot after `I606` WM14, `I609` WM15B, and `I610` WM16):**
   - **Constructive benchmark PASSES:** pieces and quadrants are verified cuts of drawn `f57v`, while the choice of 17 heads per quadrant and 17 tails and their assignment to letters is hand-made (not fitted to the text). It achieves `100%` lossless round-trip both spaced (`read_words`) and completely space-free (`read_joined`) across `10,000` folded letters of `data/latin_caesar.txt` (`5,000` words: `579` unique types, `mean_len = 4.78` chars vs real Currier B `5.09` / Currier A `4.79`, `H_word = 8.55 b` vs `f58rv 8.36 b` / Currier B `9.82 b`) plus `1,000` random strings — with zero `0.2°` slits and zero mental arithmetic.
   - **Honest manuscript audit with baselines (hand-made key, `864` unique output word-forms):** covers `26.44%` (`5,905/22,333` `ZL`) / `26.91%` (`5,914/21,979` `IT`) of Currier B tokens (`24.44%`/`24.32%` of `f58rv`) — far below an equal-sized top-864 Currier B vocabulary (`79.13%` `ZL`, `78.76%` `IT`) — and writes only `3.28%`/`3.41%` of adjacent Currier B pairs with valid quadrant carry (barely above `50× PAGE_SHUF` `3.11%` `ZL` / `3.18%` `IT`, `48/50`; longest uninterrupted run `4` words in Currier B, `3` words on `f58rv`).
2. **Part 2 — Zero-Parameter Physical Quadrant/Beak-Carry Test (`quadrant_carry_results.tsv`):**
   - **Control gate (`16/16` evaluable):** ALL `16/16` `PLANT_100` cells pass `199–200/200` AND ALL `16/16` `PLANT_50` cells pass `196–200/200` on their target metric across all 4 nulls (`PAGE_SHUF`, `END_MATCH_SHUF`, `DEALT_MATCHED`, `DEALT_POOLED_MATCHED`).
   - **Pre-registered `H_quadrant_carry` verdict (`verdikt = "partly"`, `stav = "⚠"`):** **`0/2` partitions pass all 4 nulls in both `ZL` and `IT`**, with a sharp 2×2 separation:
     - **Word-order nulls (`PAGE_SHUF` & `END_MATCH_SHUF`) — CLEAN PASS:** on `Currier_B`, `QUAD4` beats BOTH `PAGE_SHUF` (`200/200` `ZL` & `IT`) AND exact ending-matched `END_MATCH_SHUF` (`200/200` on `I_HH` and `I_TH`, `199–200/200` on `SAME_HH` in both `ZL` & `IT`); on `Currier_A`, `BEAK2` `I_TH` beats BOTH `PAGE_SHUF` (`200/200`) and `END_MATCH_SHUF` (`200/200`) in both `ZL` & `IT`.
     - **Matched dealt-wheel nulls (`DEALT_MATCHED` & `DEALT_POOLED_MATCHED`) — CLEAN FAIL (`0` cells `>= 196/200`):** `QUAD4` `Currier_B` sits squarely in the middle of dealt wheels (`I_HH`: `DM 89/99`, `DP 83/94`; `I_TH`: `DM 135/142`, `DP 130/138`; `SAME_HH`: `DM 84/93`, `DP 73/85`), `BEAK2` `Currier_B` is flat zero (`I_HH ~0.0000 b`, `DM 5/1`, `DP 5/2`), `BEAK2` `Currier_A` sits at `DM 116–179` / `DP 119–182`, and `f58rv` clears `0` cells (`DM 67–192`, `DP 62–187`).
   - **Interpretation:** This reflects the known cross-word dependence (`I479`, `I605`, `I609`, `I615`) seen through one four-way partition of word starts; matched dealt wheels reproduce the same mutual information, showing that drawn `f57v`'s static `Q1..Q4` and `2-beak` item placements do not drive those transitions.

## 2. Working Machine #17 (`WM17`) — Hand-Traceable Example & Honest `f58v` Audit

![Working Machine #17 discrete 4-quadrant schematic and 5-word Latin trace](machine14_diagram.svg)

Try it directly from this directory (`python3 machine14.py --demo`, `--write`, `--read`, `--read-joined`):
- Plaintext `galliaestm` (10 folded letters, starting in `Q4`):
  - `g, a` (`Q4`): `l` + `aiin` → **`laiin`** (`→ Q4`)
  - `l, l` (`Q4`): `oke` + `in` → **`okein`** (`→ Q2`)
  - `i, a` (`Q2`): `l` + `aiin` → **`laiin`** (`→ Q4`) — *same written word `laiin` as step 1, disambiguated purely by the carried quadrant (`Q2` vs `Q4`)*
  - `e, s` (`Q4`): `dy` + `or` → **`dyor`** (`→ Q3`)
  - `t, m` (`Q3`): `sh` + `ir` → **`shir`** (`→ Q2`)
- Joined stream `laiinokeinlaiindyorshir` decodes instantaneously left-to-right from `Q4` with **zero spaces** back to `galliaestm`.

**Honest audit on real `f58v L30` (`daiin sheoikhy ykey sheky qokal qokeey okain okar ol dam`) and `L31` (`tcheor chor kar okal qokeey qokal shol qokain ar oetalchg`):**
- `f58v L30`: `daiin` HIT (`Q2/Q4→Q2`), `sheoikhy` MISS, `ykey` MISS, **`sheky` HIT (`Q1→Q4`) → `qokal` HIT (`Q4→Q4`) → `qokeey` HIT (`Q4→Q3`)**, `okain` HIT (`Q4→Q2`, carry breaks from `Q3`), `okar/ol/dam` MISS.
- `f58v L31`: `tcheor/chor` MISS, `kar` HIT (`Q2/Q4→Q1`), `okal` MISS, `qokeey` HIT (`Q4→Q3`), `qokal` HIT (`Q4→Q4`), `shol` HIT (`Q2/Q3→Q2`), `qokain/ar/oetalchg` MISS.
- Across all scopes (`machine14_audit.tsv`):

| Dataset | Words hit (`%`) | Carry pairs (`%`) | Max carry run | Mean len | `H_word` (bits) |
|---|---:|---:|---:|---:|---:|
| `CAESAR_LATIN_5000W` | 5,000/5,000 (100.0%) | 4,999/4,999 (100.0%) | 5,000 | 4.78 | 8.55 |
| `ZL` / `IT` `f58rv` | 184/753 (24.4%) / 178/732 (24.3%) | 20/673 (3.0%) / 19/652 (2.9%) | 3 / 3 | 4.94 / 5.08 | 8.36 / 8.46 |
| `ZL` / `IT` `Currier_B` | 5,905/22,333 (26.4%) / 5,914/21,979 (26.9%) | 653/19,934 (3.3%) / 668/19,592 (3.4%) | 4 / 4 | 5.09 / 5.16 | 9.82 / 9.86 |
| `ZL` / `IT` `Currier_A` | 2,281/11,194 (20.4%) / 2,256/10,991 (20.5%) | 211/9,663 (2.2%) / 217/9,460 (2.3%) | 3 / 3 | 4.79 / 4.88 | 9.79 / 9.81 |

## 3. Part 2 Results Summary (`quadrant_carry_results.tsv`, `N_NULL = 200`)

Win counts are reported as `wins_I_HH / wins_I_TH` out of `200` (strict `<`); `(sm:...)` gives `wins_SAME_HH`.

| Part. | Scope | Dataset | `nHH` / `nTH` | `I_HH` / `I_TH` (b) | `SAME_HH` | `PAGE_SHUF` | `END_MATCH` | `DEALT_MATCHED` | `DEALT_POOLED` |
|---|---|---|---:|---|---:|---|---|---|---|
| `QUAD4` | `Currier_B` | `PLANT_HH_100` / `50` | 3,203 / 2,986 | 1.850 / 0.441 (`HH`) | — | **200** / **200** | **200** / **200** | **200** / **200** | **200** / **200** |
| `QUAD4` | `Currier_B` | `PLANT_TH_100` / `50` | 3,203 / 2,986 | 1.901 / 0.497 (`TH`) | — | **200** / **200** | **200** / **200** | **200** / **200** | **200** / **200** |
| `QUAD4` | `Currier_B` | `ZL` | 3,203 / 2,986 | 0.0132 / 0.0203 | +2.83 pp | **200/200** (`sm:200`) | **200/200** (`sm:199`) | 89/135 (`sm:84`) | 83/130 (`sm:73`) |
| `QUAD4` | `Currier_B` | `IT` | 3,200 / 3,019 | 0.0147 / 0.0216 | +3.02 pp | **200/200** (`sm:200`) | **200/200** (`sm:200`) | 99/142 (`sm:93`) | 94/138 (`sm:85`) |
| `QUAD4` | `Currier_A` | `ZL` / `IT` | 519–527 / 1,044–1,072 | 0.035 / 0.018–0.020 | +7.5 / +7.3 pp | 179/195 \| 191/188 | 186/195 \| 181/187 | 153/146 \| 154/136 | 147/154 \| 152/152 |
| `QUAD4` | `f58rv` | `ZL` / `IT` | 73–76 / 120–122 | 0.104–0.084 / 0.078–0.052 | +7.0 / +6.3 pp | 158/139 \| 119/60 | 152/127 \| 137/66 | 83/149 \| 67/82 | 79/152 \| 62/93 |
| `BEAK2` | `Currier_B` | `PLANT_100` & `50` | 5,892 / 4,463 | 1.000–0.163 | — | **200/200** | **200/200** | **200/200** | **200/200** |
| `BEAK2` | `Currier_B` | `ZL` / `IT` | 5,892–5,898 / 4,463–4,526 | 0.0000 / 0.0001 | -0.15 / +0.03 pp | 4/111 \| 2/96 | 11/131 \| 2/100 | 5/37 \| 1/36 | 5/40 \| 2/39 |
| `BEAK2` | `Currier_A` | `ZL` / `IT` | 1,772–1,785 / 2,316–2,340 | 0.004–0.006 / 0.008–0.009 | +3.6 / +4.4 pp | 168/**200** \| 186/**200** | 150/**200** \| 186/**200** | 116/179 \| 136/175 | 119/182 \| 149/182 |
| `BEAK2` | `f58rv` | `ZL` / `IT` | 199–203 / 202–203 | 0.026–0.024 / 0.006–0.009 | +9.4 / +9.1 pp | 194/151 \| 188/171 | 192/137 \| 186/171 | 187/155 \| 192/176 | 180/150 \| 181/170 |

## 4. Startup Sanity Checks & Honest Limits

- **All 3 startup sanity checks passed `100%`:** (1) `machine14.py` verified every head/tail against drawn `f57v` items & quadrants, strict prefix-freeness, and `100%` lossless spaced & space-free round-trip on `10,000` folded Caesar Latin letters + `1,000` random strings; (2) `PAGE_SHUF`, `END_MATCH_SHUF`, `DEALT_MATCHED`, and `DEALT_POOLED_MATCHED` structural invariants verified; (3) exact MI identity verified (`max_diff < 1e-12`).
- **Honest limits:**
  - Part 1 (`WM17`, script `machine14.py`) is one hand-made, unfitted demonstration key (pieces and quadrants are verified cuts of drawn `f57v`, while the selection of 17 heads/quadrant + 17 tails and their letter assignments are hand-made) proving that a discrete 2-letters-per-word `f57v` quadrant-carry cipher can achieve space-free reversibility and Voynich-like word length/entropy without `0.2°` slits or `I579` echo walls; against equal-size vocabulary (`top-864` Currier B `79.13%/78.76%`) and `PAGE_SHUF` carry baselines (`3.11%/3.18%`), this specific fixed table is clearly not the manuscript's key.
  - Part 2 tests static drawn sector assignment (`Q1..Q4` and `2-beak` halves of Rings `1, 3, 4` by longest `>= 2`-char left/right cut) without rotating discs between words; note that dynamic relative-turn carry between two discs is already largely closed for fixed, per-folio, per-paragraph, per-line, and constant-step rotations (`I621`, `I625`, `I628–I630`).
