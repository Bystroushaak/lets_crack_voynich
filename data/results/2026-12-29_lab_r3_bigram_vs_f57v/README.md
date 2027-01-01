# r3 bigrams vs f57v: the residual word-bigram excess does not come from ring contacts on the wheel

```toml
date = "2026-12-29"
name = "lab_r3_bigram_vs_f57v"
family = "astrolab_lab"
what = "A check of the cell r3-bigrams-from-f57v-ring-contacts, with a refinement of the open cell minimal-b-residual-bigram-and-oov-gap: decomposition of the 6-7x residual excess of exact word bigrams R3 over the 1-line seam, and a direct test on the physical wheel f57v."
question = "What exactly makes up the residual excess of exact word bigrams R3 over the 1-line seam (+0.0344 ZL, +0.0339 IT): split short particles, full two-word connections, or exact repeats; and do these bigrams (and token pairs from f57v in general) arise from circumferential neighbourhood inside the rings R1, R3, R4 or from radial alignment (0/180 degrees) across the rings?"
measure = "Share of the excess by class (SPLIT_CAND, FULL_WORDS, EXACT_SAME) in ZL and IT; circumferential proximity and radial R1<->R3, R3<->R4, R1<->R4 alignment on f57v against the null."
null = "2000x permutation of ring items + 360-degree rigid rotations."
control = "wheel_vm card round-trips 200/200; PLANT_F57V_CIRC_AND_RADIAL catches R1 circumferential proximity (mean_ang 26.5 degrees p=0/1000, adj<=25 degrees 0.795 p=0, cw 0.791 p=0) and radial R1<->R3 (rad_d 47.4 degrees rot=5/360 perm=0/1000, hit0 0.529 rot=2 perm=0)."
script = "data/results/2026-12-29_lab_r3_bigram_vs_f57v/machine.py"
verdict = "no"
result = "Exact decomposition of the R3 gap: SPLIT_CAND 41.2% of the excess in ALL ZL (24.9% in IT), FULL_WORDS 42.2% in ALL ZL and 50.5% in ALL IT, EXACT_SAME 9.8-10.9%; the direct test on the physical wheel f57v fails everywhere (circumferential proximity inside R1, R3, R4 null in all splits, radial R1<->R3 and R3<->R4 null; only 4-7 of the top-50 excess bigrams have both words on f57v); the cell is excluded."
facts = []
scripts = ["data/results/2026-12-29_lab_r3_bigram_vs_f57v/machine.py"]
files = ["data/results/2026-12-29_lab_r3_bigram_vs_f57v/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-29_r3_bigram_vs_f57v), author neon_astrolab, 29 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `r3-bigrams-from-f57v-ring-contacts` (**excluded**); refinement of `minimal-b-residual-bigram-and-oov-gap` (**open**).

### Question and method
1. What exactly makes up the 6-7x residual excess of exact word bigrams `R3` over the 1-line seam (`+0.0344 ZL`, `+0.0339 IT`): split short particles (`SPLIT_CAND`, where `a+b` is a corpus word) vs full two-word connections (`FULL_WORDS`, `len>=4 & len>=4`, `a+b` does not exist) vs `EXACT_SAME` (`w w`)?
2. Do these bigrams (and token pairs from `f57v` in general) arise from circumferential neighbourhood inside the rings `R1, R3, R4` or from radial alignment (`0/180 degrees`) across the rings of `f57v` (2000x permutation of ring items + 360-degree rigid rotations)?

### Calibration (`r3-bigram-vs-f57v`)
- `wheel_vm` card: **200/200** unique round-trip.
- `PLANT_F57V_CIRC_AND_RADIAL`: catches `R1` circumferential proximity (`mean_ang 26.5° p=0/1000`, `adj<=25° 0.795 p=0`, `cw 0.791 p=0`) and radial `R1<->R3` (`rad_d 47.4° rot=5/360 perm=0/1000`, `hit0 0.529 rot=2 perm=0`).

### Result (Currier B `ZL` & `IT`, `BLIND EVEN`, `Hand 2/3`, `Currier A`)
1. **Exact decomposition of the residual `R3` gap:**
   - **`SPLIT_CAND` (split syllables):** `41.2%` of the excess in `ALL ZL` (`43.5%` in `BLIND EVEN ZL`, `37.0%` Hand 2, `40.9%` Hand 3), and in `IT` it drops to `24.9%` (`19.3%` EVEN), because `IT` joins part of the spaces (`s aiin` `35x` ZL -> `18x` IT; `saiin` `85x` -> `99x`). The seam before/after `s aiin` and `or aiin` corresponds to the unsplit `saiin`/`oraiin` (`next=qo 0.00-0.02` vs `0.00-0.01`).
   - **`FULL_WORDS` (`len>=4 & len>=4`, `a+b` does not exist):** **`42.2%` in `ALL ZL` and `50.5%` in `ALL IT`** (`39.8% / 54.8%` `BLIND EVEN`, `43.5%` Hand 3) - so half of the `R3` gap are genuine two-word links.
   - **`EXACT_SAME` (`w w`):** `9.8%-10.9%` of the excess.
2. **The direct test on the physical wheel `f57v` (`R1=48, R3=28, R4=33`) failed everywhere:**
   - Of the top-50 excess bigrams only `4-7/50` have both words on `f57v`.
   - Circumferential proximity inside `R1, R3, R4` is null in all splits (`ALL ZL p_lo=1240/1673/587`, `ALL IT p_lo=1321/1766/861`, `BLIND EVEN p_lo=988/1843/712`; `Currier A` null).
   - Radial `R1<->R3` (`rad_d 100-109° rot=291-351/360 perm=936-999/1000`) and `R3<->R4` (`rot=279-350`) are null. The only hint of `R1<->R4 hit0` in `IT` (`rot=9/13`, in `ZL` it fails with `rot=83/142`) is made by a single split pair `ar aiin` (`23x`, `3.2°`), while `s aiin` (`115°`), `aiin okal` (`99°`), `r aiin` (`143°`) and `qokar ar` (`137°`) lie off the radial.
