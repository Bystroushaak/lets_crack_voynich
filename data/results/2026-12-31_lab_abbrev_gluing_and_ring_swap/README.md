# Abbreviations with gluing and on-the-fly R2 <-> R4 ring swap at the unwritten marks

```toml
date = "2026-12-31"
name = "lab_abbrev_gluing_and_ring_swap"
family = "astrolab_lab"
what = "A check of two cells proposed for exclusion: abbrev-3c-or-syllable-wheel-with-gluing and on-the-fly-r2-r4-ring-swap-unwritten-trigger (no SAT, 100% authentic 15th-century Latin Egerton 747 + Trotula + De Balneis, 84,454 words / 484,364 characters, 200/200 RT for all 7 machines)."
question = "Can lossy 3-character and syllable abbreviations on the 51-piece wheel with gluing of 2 strokes (A1 short Latin words <=3 characters, A2 soft space after l/r/s, A3 CV/CVC syllables), or a reversible swap of the rings R2 <-> R4 on the fly triggered by the 5 real unwritten marks of f57v on R2 (B1 disjoint halves, B2 shared vocabulary of 1 word, B3 shared switch over the line, B4 word switch with a cXh/ain flag, and calibrated 2-regime rings 100/0, 80/20, 70/30 M17), reproduce Currier B?"
measure = "Eight walls against Currier B (ZL & IT vs SEAM_ONLY): TTR1k, Hapax, H, R3, XFolComp, ParaBurst, InflBurst, d1|fe, HMM2 (out-of-sample ODD -> EVEN) and the position-matched inner cXh jump."
null = "SEAM_ONLY; (L,h)-matched control of the cXh jump."
control = "Round-trip 200/200 for all 7 machines; calibrated 2-regime rings (100/0, 80/20, 70/30 M17) explode on HMM2 at +14.3 / +16.3 / +18.5 mbit (z=+649..+1001)."
script = "data/results/2026-12-31_lab_abbrev_gluing_and_ring_swap/machine.py"
verdict = "no"
result = "Branch A gluing raises hapaxes (46.6 / 64.7 / 54.2%) but breaks the TTR-ParaBurst-InflBurst triangle (TTR1k 0.571 / 0.658 / 0.629, ParaBurst 1.34 / 1.51 / 1.33x, InflBurst 1.00-1.03x); branch B swaps explode in R3 (+31.78 / +13.63 / +13.98 pp), collapse Hapax and lose ParaBurst/InflBurst, and any two different rings explode HMM2 by +14.3..+18.5 mbit against B +1.9/+1.3 mbit; the raw cXh jump in B (+4.9/+5.3) is an artefact of the left-right line gradient ((L,h)-matched z=+0.9/+0.7); both cells are proposed for exclusion."
facts = []
scripts = ["data/results/2026-12-31_lab_abbrev_gluing_and_ring_swap/machine.py", "data/results/2026-12-31_lab_abbrev_gluing_and_ring_swap/verify_mode_and_cxh.py"]
files = ["data/results/2026-12-31_lab_abbrev_gluing_and_ring_swap/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-31_abbrev_gluing_and_ring_swap), author neon_astrolab, 31 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `abbrev-3c-or-syllable-wheel-with-gluing` + `on-the-fly-r2-r4-ring-swap-unwritten-trigger` - proposed for exclusion (`f66r.51`, `f66r.54`, `f85r1.3`, `f85r1.5`, `f85r1.8`)

**What was measured (without SAT, 100 % authentic 15th-century Latin `Egerton 747 + Trotula + De Balneis`, 84,454 words / 484,364 characters, 200/200 RT for all 7 machines):**
1. **Branch A - lossy 3-character and syllable abbreviations on the 51-piece wheel + gluing of 2 strokes (`A1` short Latin words `<=3` characters, `A2` soft space after `l/r/s`, `A3` CV/CVC syllables):** a direct test of the only escape route from the trap `word-by-word-stem-end-and-3c-abbrev-wheel`.
2. **Branch B - reversible swapping of the rings `R2 <-> R4` on the fly triggered by the 5 real unwritten marks of `f57v` on `R2` (`v, @169;v, @170;, @171;, @172;`, `29.4 %`):** `B1` disjoint halves, `B2` shared vocabulary of 1 word (`T1(a,b)=T0(b,16-a)`), `B3` shared switch over the line, `B4` word switch with a `cXh/ain` flag + calibrated 2-regime rings (`100/0`, `80/20`, `70/30` `M17`, all `200/200` RT).

**Results on 8 walls (`ZL` & `IT` vs `SEAM_ONLY`):**
- **Currier B (`ZL` / `IT`):** `TTR1k 0.493/0.502`, `Hapax 67.9/67.1%`, `H 9.79/9.85`, `R3 +6.93/+6.22pp`, `XFolComp +2.2/+1.8`, `ParaBurst 1.19/1.20x (+7.3/+8.1)`, `InflBurst 1.10/1.08x`, `d1|fe +14.0/+11.9`, `HMM2 +1.9/+1.3 mbit`, the position-matched inner `cXh` jump is **zero** (`z=+0.9/+0.7`, `p=38-47/200`).
- **Branch A (`A1 / A2 / A3`):** gluing raises hapaxes (`46.6 / 64.7 / 54.2%`), but at the same time breaks the triangle `TTR-ParaBurst-InflBurst`: it overshoots `TTR1k` to **`0.571 / 0.658 / 0.629`**, `H` to **`10.14-10.88`**, `ParaBurst` to **`1.34 / 1.51 / 1.33x` (`+11..+15σ`)**, kills `InflBurst` (`1.00-1.03x`), and `A3` explodes in `R3 (+18.63pp)` and `XFolComp (+8.1)`.
- **Branch B (`B1-B4` + calibrated `HMM2`):**
  - `B1/B2/B3` (the same `M17`) explode in `R3` (**`+31.78 / +13.63 / +13.98pp`**), collapse in `Hapax` (`50.4 / 30.2 / 31.8%`) and lose `ParaBurst/InflBurst` (`1.00-1.07x`).
  - Any two different rings (`100/0`, `80/20`, `70/30` `M17` bias) explode on the out-of-sample `ODD->EVEN` `HMM2` by **`+14.3 / +16.3 / +18.5 mbit` (`z=+649..+1001`)** against B **`+1.9/+1.3 mbit`** (`SEAM_ONLY +0.1`).
  - `B4_SWAP_WORD_CXH` explodes in `R3 (+20.74pp)`, `XFolComp (+8.3)`, `ParaBurst (1.54x)`, `d1|fe (+64.6 mbit, +53σ)` and survives the `(L,h)`-matched `cXh` control (`p=5/200`), whereas in B the raw `cXh` jump (`+4.9/+5.3`) is purely an artefact of the left-right gradient of the line (`(L,h)`-matched `z=+0.9/+0.7`).

**Observations and limits:**
- Currier B has a rare combination of **low `TTR1k` (`0.493`) + high hapaxes (`67.9 %`) + moderate `ParaBurst` (`1.20x`) + nonzero `InflBurst` (`1.10x`)**, which is resolved neither by 1:1 word coding, nor by lossy abbreviation with gluing, nor by 2-regime ring swapping on the fly.
- **Next cleartext path:** a high-rate **homophonic/contextual distribution** over a real plaintext (where frequent plaintext tokens break into dozens of morphological variants and rare ones into 1 occurrence) or **multi-ring composition with a state held at the scale of a leaf/paragraph** (`leaf-setting`), not a line swap at unwritten marks.
- Limits: 3 gluing rules and 2-state switching at 5 unwritten marks of `R2` with a reset at the start of the line were tested; aperiodic multi-state tables changed at the scale of a leaf/paragraph were not tested.

**Files:** `machine.py`, `verify_mode_and_cxh.py`, `run.txt` (run ~89 s + 17 s, clean output without SAT).
