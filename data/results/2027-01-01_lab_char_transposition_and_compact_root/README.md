# Character intra-paragraph transposition and compact Latin roots with an exact 1-glyph seam

```toml
date = "2027-01-01"
name = "lab_char_transposition_and_compact_root"
family = "astrolab_lab"
what = "A direct cross-word character transposition scan on real Currier B (ZL and IT, CANON_A glyph stream) and four reversible 15th-century Latin encoders with a d-separated 1-glyph seam (character-transposition machines CHAR_COL_GRID_1G_SEAM and CHAR_RAILFENCE_1G_SEAM, compact-root machines COMPACT_ROOT_1G_SEAM_PROSE and COMPACT_ROOT_1G_SEAM_BAG_BIFOLIO), cell latin-char-transposition-and-compact-root-1g-seam-wheel."
question = "Does Currier B hide a cross-word character transposition, and can a character-transposed or compact-root 15th-century Latin encoder with an exact 1-glyph seam reproduce the structural laws of B?"
measure = "MI, netLn, netLineOrd and Dir in mb with z and p per transposition family (GLYPH_COL_GRID/PARA_COL_STRIDE, GLYPH_RAIL4/CHAR_LAG_4, GLYPH_VERT_COL/VERT_CHAR_LEFT), and for the encoders the seam laws (em-seam-strict-first-glyph-wall) plus TTR, H, OOV, Hap, h2, I(M;E), R3, K3, PB, IB, XFol, S1..S6 V4, LAG>=3 V0/V4, PPMI-SVD, STEP4, coreMI1/2, core_Dir_opt, dH_w7."
null = "Real Currier B (ZL / IT, n_perm=10) as reference; CHAIN_WORDS_ZL and CHAIN_WORDS for the chain baseline; SHUF_LINE_ORDER for the vertical profile; three reversible 200/200 RT 1-glyph/character plants for calibration."
control = "Three reversible 200/200 RT 1-glyph/character plants all caught at p=0/8: GLYPH_COL_GRID PARA_COL_STRIDE MI=231.4mb, netLn=+227.5mb (z=+753, p=0/8), Dir=+218.4mb; GLYPH_RAIL4 CHAR_LAG_4 MI=630.2mb, netLn=+623.0mb (z=+1431, p=0/8), Dir=+619.8mb; GLYPH_VERT_COL VERT_CHAR_LEFT MI=629.1mb, netLineOrd=+573.3mb (z=+295.3, p=0/8), Dir=+614.2mb; the four Latin encoders are 200/200 RT with 0 SAT and 0% CANON_A leak."
script = "data/results/2027-01-01_lab_char_transposition_and_compact_root/machine.py"
verdict = "no"
result = "Real Currier B has ZERO hidden transposition peaks: CHAR_LAG_2..16 is a smooth exponential tail of the 1-glyph seam (Dir k=2:+357.9/+356.3 -> k=16:+0.2/+0.3mb), PARA_COL_STRIDE only Dir=+5.5/+4.2mb (plant +218.4mb), and the apparent VERT_CHAR netLn=+9.2..+18.9mb is ~90 % horizontal line profile, falling under SHUF_LINE_ORDER to netLineOrd=+2.4/+1.6, +1.6/+0.5, +2.2/+1.6mb (plant +573.3mb). The two character-transposition encoders wipe out all spatial locality (PB=0.96/0.91x, LAG>=3 V4=0.986/1.003x) and blow up TTR=0.903/0.906, H=12.54/12.56b; COMPACT_ROOT_1G_SEAM_PROSE breaks TTR=0.662, R3=+11.2pp, K3=4.12, STEP4=6/47. COMPACT_ROOT_1G_SEAM_BAG_BIFOLIO passes all 5 structural laws but breaks on 5 walls, notably the differential LAG>=3 V4 > V0 (V0=1.352x vs V4=1.376x, d=+0.024x, p=7/25, against B V0=0.98x, V4=1.21x, d=+0.230x, p=0/25); the cell is proposed for exclusion."
facts = []
scripts = ["data/results/2027-01-01_lab_char_transposition_and_compact_root/machine.py"]
files = ["data/results/2027-01-01_lab_char_transposition_and_compact_root/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_char_transposition_and_compact_root), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `latin-char-transposition-and-compact-root-1g-seam-wheel` — proposed for exclusion (`proposed_exclude`, `f66r.51, f66r.54, f85r1.3, f85r1.24`)

## Part 1: Direct cross-word character transposition scan (`ZL` & `IT`, canonical `CANON_A` glyph stream)
- **Calibration (3 reversible `200/200` RT 1-glyph/character plants, all caught at `p=0/8`):**
  - `GLYPH_COL_GRID`: `PARA_COL_STRIDE` `MI=231.4mb, netLn=+227.5mb (z=+753, p=0/8), Dir=+218.4mb` (+ harmonics `k=3..12`, `z=+11..+63`).
  - `GLYPH_RAIL4` (`stride=4`): `CHAR_LAG_4` `MI=630.2mb, netLn=+623.0mb (z=+1431, p=0/8), Dir=+619.8mb` (+ harmonics `k=8:+237.8, k=12:+94.2, k=16:+41.6`).
  - `GLYPH_VERT_COL`: `VERT_CHAR_LEFT` `MI=629.1mb, netLineOrd=+573.3mb (z=+295.3, p=0/8), Dir=+614.2mb` (`VERT_CHAR_FRAC netLineOrd=+24.8mb, z=+71.1`).
- **Real Currier B (`ZL / IT`, `n_perm=10`) — NULL hidden transposition peaks:**
  - `CHAR_LAG_2..16`: a smooth exponential tail of the 1-glyph seam (`Dir`: `k=2:+357.9/+356.3 → k=4:+109.2/+107.2 → k=6:+30.4/+29.2 → k=8:+4.1/+3.8 → k=12:+0.9/+0.9 → k=16:+0.2/+0.3mb`, just above `CHAIN_WORDS_ZL` `+299.3 → +76.0 → +15.5 → +2.6 → 0.0mb`).
  - `PARA_COL_STRIDE`: only `Dir=+5.5/+4.2mb` (`+3.0/+1.8mb` above `CHAIN_WORDS` vs the plant `+218.4mb`).
  - `VERT_CHAR_LEFT/RIGHT/FRAC`: the apparent `netLn=+9.2..+18.9mb` is ~90 % the horizontal line profile (`w0/gal_ee/-am`); under `SHUF_LINE_ORDER` it drops to `netLineOrd=+2.4/+1.6, +1.6/+0.5, +2.2/+1.6mb` (`IT p=1..3/10`, vs `GLYPH_VERT_COL +573.3mb`).

## Part 2: 4 reversible (`200/200` RT, 0 SAT, 0% `CANON_A` leak) encoders of 15th-century Latin with a d-separated 1-glyph seam (`E_{t-1} ← first_glyph(w_t)`)
- **Scope:** authentic 15th-century Latin (`Egerton 747 + Trotula + De Balneis`, `folded17`). The conclusion holds strictly for these 4 encoders and the direct character scan (not as a general statement about the literal `f57v`). Thanks to the d-separated 1-glyph sandhi (`11 × K=2` seam-disjoint pairs), all 4 models **for the first time cleanly satisfy `em-seam-strict-first-glyph-wall`** (`P=='' head|E8=+140..+148mb`, `M|hd,E=0.0mb`, `P!='' M|P,E-P=0.0mb`, `ALL M|P,hd,E=0.0mb`).
1. **`CHAR_COL_GRID_1G_SEAM` (`602` M, `8 940` types) & `CHAR_RAILFENCE_1G_SEAM` (`606` M, `8 990` types):** 3-character packing after the character transposition wipes out all spatial locality (`PB=0.96/0.91x, IB=0.98/1.00x, XFol=-0.3/-1.5, LAG>=3 V4=0.986/1.003x`, completely flat `S1..S6 V4: 0.98..1.02x` incl. `S6=0.983/0.993x`), blows up `TTR=0.903/0.906, H=12.54/12.56b, OOV=34.1/34.0%, Hap=51%, h2=2.35b, I(M;E)=558/541mb, R3=+0.06/+0.10pp, K3=0.00, dH_w7(sm)=-218/-212mb` and lights up `PPMI-SVD` (`BOTH d_diffM=+0.066/+0.054, RIGHT=+0.036/+0.015`).
2. **`COMPACT_ROOT_1G_SEAM_PROSE` (`k=3` morphological roots, `1 401` M, `8 214` types):** Latin syntax breaks through `M|M,E-E=+371.9mb` (`BWD +322.5mb`), `coreMI1=+264mb`, `coreMI2=+113mb`, `core_Dir_opt=+416.7mb`, `dH_w7 core=+376mb`, lights up `BOTH/LEFT/RIGHT PPMI-SVD` (`d_top1=+0.085..+0.096, d_diffM=+0.050..+0.060`), and breaks `TTR=0.662, H=11.33b, OOV=33.8%, h2=2.28b, R3=+11.2pp, XFol=+16.8, PB=1.45x, IB=1.32x, K3=4.12, STEP4=6/47, S4=1.035x`.
3. **`COMPACT_ROOT_1G_SEAM_BAG_BIFOLIO` (`1 401` M, `8 221` types, bifolio-ordered Latin passages in bag/list order):** **for the first time passes all 5 structural laws at once** (`em-seam-strict-first-glyph-wall` `M|P,hd,E=0.0mb`, `M|M,E-E=+2.3mb`, null `BOTH/LEFT/RIGHT PPMI-SVD d_diffM=+0.000/−0.001/+0.002`, smooth ladder `S1..S6 V4: 2.55→1.59→1.32→1.15→1.00→0.76x`, `Hap=68.3%, I(M;E)=1680mb, core_w7=-276mb`), **but breaks on 5 sharp walls:** (a) type inflation `TTR=0.662, H=11.32b, OOV=34.4%, dH_w7(sm)=-181mb` (5 374 Latin forms × `K=2` sandhi × free `P`); (b) ~3× too much local clustering of Latin `PB=1.54/1.52x, IB=1.29x, XFol=+9.4, S1=2.55x`; (c) **the differential `LAG>=3 V4 > V0` fails** (`V0=1.352x` vs `V4=1.376x`, `d=+0.024x, p=7/25`, `EX=1.48x > DE=1.37x`, `ALL d=-0.040x` — the opposite of B `V0=0.98x, V4=1.21x, d=+0.230x, p=0/25, EX=1.12x < DE=1.33x`); (d) the bag order knocks down `R3=+1.15pp, coreMI1=+9.8mb (netLn=-1.7), core_Dir_opt=+1.9mb, EP=138/3` while blowing up `K3=11.10, STEP4=10/32`; (e) `h2=2.28b`.

## Conclusion and the condition forced forward
- **Character transposition and raw/root-reduced 15th-century Latin (prose and bifolio bag) are both closed.** The break #3c at `COMPACT_ROOT_1G_SEAM_BAG_BIFOLIO` reveals the deepest structural difference against real Latin: **Currier B within a paragraph suppresses literal word repetition (`LAG>=3 V0 = 0.98x`), while variants of the same core with a DIFFERENT ending (`DE = 1.33x`, `DPE = 1.27x`) carry the whole increase (`d = +0.23x`) — and it still keeps a low vocabulary (`4 771` types, `OOV=18.2%`, `TTR=0.493`), `R3=+6.5pp`, `K3=1.4` and `STEP4=0`!**
