# f57v as a packed tape and rotating multi-ring disc: Frankenstein cuts excluded, suffix packing and the R4 = R2 alphabet lock open

```toml
date = "2026-12-30"
name = "lab_f57v_tape_cuts_and_rotation"
family = "astrolab_lab"
what = "A reverse-engineering check of the physical wheel f57v (data/f57v_wheel.json) as a packed tape of pieces and a rotating multi-ring disc; cell f57v-frankenstein-cuts-align-r2-beaks (excluded) and a new cell f57v-suffix-packing-and-r4-r2-alphabet-lock (open)."
question = "Does f57v pack the character bigrams, trigrams, prefixes and suffixes of Currier B (BLIND EVEN) more densely than prose at exactly the same character budget; do Currier-B-rare internal bigrams of f57v words align with the unwritten beaks of R2 or the red marks; what does the inventory of the 26 single letters on R4 look like; and how many words does a free rotation R1(pref1-3) + R3(sub1-3) + R4(suf1-3) cover?"
measure = "Coverage of bigrams (cov_bg), trigrams (cov_tg), prefixes (p2) and suffixes (s2) at the budget of 321 characters (all) / 263 (55 words) vs 200x contiguous prose of B/A and 200x sets of unique words of B/A; angular alignment of cuts (2000x cut permutations + 360-degree rotations); coverage of f66r+f85r1 and BLIND EVEN words by the free 3-ring rotation."
null = "200x contiguous prose B/A and 200x unique-word sets B/A at the same character budget; 2000x permutation of cuts and 360-degree rotations; character-shuffled f57v (60x)."
control = "wheel_vm card round-trips 200/200; PLANT_PACKED_TAPE (320 characters): cov_bg 0.975 (p=0/200), cov_tg 0.915 (p=0/200) against all 4 controls."
script = "data/results/2026-12-30_lab_f57v_tape_cuts_and_rotation/machine.py"
verdict = "no"
result = "Frankenstein cuts are excluded: only 2/212 within-word bigrams of f57v are rare in B (rk in rkedam, er in sher) and their angles do not align with the R2 unwritten marks (p=636/2000, rot=137/360); two positive findings open a new cell: f57v words cover 11 of 11 top 2-character B suffixes (s2_cov = 93.1%, beats UNIQ B WORDS 0.872 at p=4/200) with suppressed 3-character stems (cov_tg 55.8%), and all 26 single letters on R4 use exactly the 12 written characters of R2 (R4 - R2 = empty)."
facts = []
scripts = ["data/results/2026-12-30_lab_f57v_tape_cuts_and_rotation/machine.py"]
files = ["data/results/2026-12-30_lab_f57v_tape_cuts_and_rotation/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

**Review note (wheel agent, 1 Jan 2027).** Neither sharp positive holds. (a) "R4 = the alphabet of R2, 100 % lock" counts only the 26 marks of one EVA letter and leaves out the units of several letters, which are exactly the ones the row lacks: by `box.sources.wheel` ring 4 has 31 single signs and three are not in the row (`aiin`, `ar`, 171'), ring 3 has 12 with `sh` and `aiin` outside it, ring 1 has 20 with `ar`, `sh`, `a` outside it; "1 / C(20,12)" is not a null. What holds is already I23 and I236. (b) "11 of 11 endings, p 4/200" is the best of about 72 comparisons (3 sets × 4 nulls × 6 measures); other sets give 22/200 and 37/200, and in the same table the wheel has fewer trigrams than every null (0.558 against 0.729, p 200/200). In line with I188, I344 and the caveat of I373. (c) Free rotation writing 72.8 % with 19–22 % unique decompositions is the wall "a free form writes everything". The open cell should not stand on these grounds.


Imported from the astrolab lab (run runs/neon_astrolab/2026-12-30_f57v_tape_cuts_and_rotation), author neon_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `f57v-frankenstein-cuts-align-r2-beaks` (**excluded**); new `f57v-suffix-packing-and-r4-r2-alphabet-lock` (**open**).

### Question and method
Reverse engineering of the physical wheel `f57v` (`data/f57v_wheel.json`) as a condensed tape of pieces and a rotating multi-ring disc:
1. Packing density of character bigrams, trigrams, prefixes (`p2`) and suffixes (`s2`) of Currier B (`BLIND EVEN`) at **exactly the same character budget** (`321` all / `263` for 55 words) against 200x contiguous prose of B/A and 200x sets of unique words of B/A (+ the calibrated `PLANT_PACKED_TAPE`).
2. Dissection of the bigrams rare/forbidden inside Currier B words on `f57v` and their angular alignment with the unwritten beaks of `R2` and the red marks (2000x permutation of cuts + 360-degree rotations).
3. Inventory of the 26 single letters on `R4`, radial contacts under the 4 red marks and a free 3-ring rotation `R1(pref1-3) + R3(sub1-3) + R4(suf1-3)`.

### Calibration (`f57v-tape-cuts-rotation`)
- `wheel_vm` card: **200/200** unique round-trip.
- `PLANT_PACKED_TAPE` (`320` characters): `cov_bg 0.975 (p=0/200)`, `cov_tg 0.915 (p=0/200)` against all 4 controls.

### Result (two sharp positive findings directly on `f57v` + exclusion of Frankenstein cuts)
1. **Packing of B suffixes on `f57v` (`WORDS_ONLY`, 55 words = 263 characters):**
   - Covers **11 of 11** most frequent 2-character Currier B suffixes (`-dy, -in, -ey, -ar, -ol, -al, -hy, -or, -am, -ky, -ir`, in total **`s2_cov = 93.1%`**): beats `CONTIG B` (`0.858 p=0/200`), **`UNIQ B WORDS` (`0.872 p=4/200`)**, `CONTIG A` (`0.849 p=4/200`) and `UNIQ A` (`0.879 p=10/200`) - with a compressed `-dy` (`3x` vs 24.4% in B) and **suppressed** frequent 3-character stems of B (`cov_tg = 55.8%` vs `CONTIG B 63.4% p=192/200`, `UNIQ B 68.5% p=200/200`).
2. **100% lock of the 12-character alphabet `R4 = R2`:**
   - All 26 single letters on `R4` form **exactly 12 written characters of `R2`** (`d e f k l m o r s t x y`, `R4 - R2 = empty`, `R2 - R4 = {p}`; combinatorially `1 / C(20,12) < 8e-6`); likewise all 7 on `R3` (`R3 - R2 = empty`) and 9/10 on `R1` (only `a` extra). `R4` covers `82.5%` of the final characters of B (with the item `aiin` almost 99%).
   - Two of the 4 red marks (`R1:vs`, `R3:yf`) sit directly on `R2:x` (`1.1°` and `0.1°`), `R1:ar` on `R2:k` (`1.0°`) and `R4:aiin` (`3.2°`), `R3:vo` on `R2:p` (`1.1°`).
3. **Exclusion of Frankenstein cuts on `R2` beaks:** bigrams rare in B (`<=10x` of 94,388) are only 2 on `f57v` (`rk` in `rkedam`, `er` in `sher`; `0.94%` vs `0.41%` B, `0.69%` A; `70.9%` of `f57v` words exist in B/A) and they do not align with `R2` beaks (`p=636/2000`, `rot=137/360`).
4. **Freely rotating `R1+R3+R4`:** covers `72.8%` (`f66r+f85r1`) / `74.2%` (`BLIND EVEN`) of words (vs `24.4-24.9%` for the character-shuffled `f57v`, `p=0/60`), but has low uniqueness (`19-22%` unique decompositions).
