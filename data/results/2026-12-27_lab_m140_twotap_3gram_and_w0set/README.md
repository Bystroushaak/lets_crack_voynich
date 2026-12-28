# M140: 3-word slice test (`TWOTAP_1L` / `R17_2TAP`) + `w0` as a visible `SET` key (`ZL` + `IT`)

```toml
datum = "2026-12-27"
jmeno = "lab_m140_twotap_3gram_and_w0set"
rodina = "astrolab_lab"
co = "A 3-word slice test (TWOTAP_1L / R17_2TAP) and a test of w0 as a visible SET key (agreement of w1, w2, (w1, w2) inside lines with the same w0)."
otazka = "Does the visible first word w0 carry the SET setting of a 2-tap machine, and does a 3-word slice M_u[w_{t-2}, w_t] at fixed w_{t-1}=u show a 2-tap?"
mira = "Agreement of w1, w2 and (w1, w2) per 1k in lines sharing the exact w0 (z, p out of 80), MI(h0, h2) on BODY_OFFDIAG; the 3-word slice as Chi2 z, Imag, OffD, s1^2."
nula = "80x folio+seam null; 80x exact Markov null for the 3-word slice."
kontrola = "100 % RT assert on all 6 plant controls (19 s run): the w0=SET plants pass on w1/1k (z = +3.1 / +3.5, 0-1/80); for TWOTAP_1L the 3-word slice has no power (PLANT_2T_1L_LAT / ITA Chi2 z = +0.16 / -0.78, Imag -0.12 / +0.43; only GER Imag +2.54)."
skript = "data/results/2026-12-27_lab_m140_twotap_3gram_and_w0set/machine.py"
verdikt = "no"
vysledek = "A visible w0 as the SET key of a 2-tap (TWOTAP_1L and R17_2TAP) fails (PLANT +3.1/+3.5 vs B +0.9/+1.6 on w1/1k, w12 zero: ZL 0.2 (z -0.4, p 61/80), IT 0.0 (z -1.2, p 80/80)); an invisible 2-tap with a random key stays below the power threshold even for 3-word slices because the triples are sparse (351-379 triples over 15 slices)."
fakta = []
skripty = ["data/results/2026-12-27_lab_m140_twotap_3gram_and_w0set/machine.py"]
soubory = ["data/results/2026-12-27_lab_m140_twotap_3gram_and_w0set/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_m140_twotap_3gram_and_w0set), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_m134_t47_stateful_codec`, `2026-12-27_lab_m136_t49_medieval_3ring_zipf_codec`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 19 s, 100 % RT `assert` on all 6 plant controls, `80x` paired nulls)

## 1. Test of `w0` as a visible `SET` key (lines sharing the exact `w0`, `80x` folio+seam null)
`M136` showed that `R17_2TAP_SEED` survives `STEP4` *only* with a `SET` key at the start of a line. Here we check whether this setting is carried by the visible first word `w0` (agreement of `w1`, `w2`, `(w1, w2)` inside lines with the same `w0`):

| Dataset | `w1/1k (z, p/80)` | `w2/1k (z, p/80)` | `w12/1k (z, p/80)` | `MI(h0, h2)` (`BODY_OFFDIAG`) |
|---|---:|---:|---:|---:|
| **`REAL_B_ZL`** (`2413` l.) | `14.7 (+1.6, 8)` | `7.2 (+1.5, 6)` | **`0.2 (-0.4, 61)`** | `z = +1.2 (9/80)` (`ALL +6.2`) |
| **`REAL_B_IT`** (`2405` l.) | `14.2 (+0.9, 12)` | `6.9 (+1.4, 5)` | **`0.0 (-1.2, 80)`** | `z = +1.2 (12/80)` (`ALL +5.9`) |
| `PLANT_2T_W0SET` (`1L` `w0=SET`) | **`9.3 (+3.1, 0)`** | `5.0 (+0.9, 14)` | `0.1 (+0.6, 38)` | - (`ALL +0.1`) |
| `PLANT_R17_2T_W0` (`R17` `w0=SET`) | **`21.3 (+3.5, 1)`** | `6.5 (-0.5, 63)` | **`0.5 (+2.0, 3)`** | - (`ALL +0.1`) |
| `PLANT_2T_RND` / `R17_RND` | `6.6 (+0.2)` / `13.8 (+1.0)` | `-0.6..+0.3` | `+1.7 / +2.8` | - (`+0.3 / +0.8`) |

- **Autopsy of `MI(HEAD17(w0), HEAD17(w2))`:** on `ALL_LINES` it shot up to `z = +6.2 / +5.9 (0/80)`, but after throwing out `FIRST_LINE` (`BODY_ONLY`) it fell to `+1.7 / +2.2` and without the diagonal `ABA` (`BODY_OFFDIAG`) to a clean zero **`z = +1.2 / +1.2 (p = 9-12/80, 0 cells |z| >= 2.8)`**.
- **Verdict (`w0` as `SET`):** **FAILS** - the positive controls `w0=SET` pass on `w1/1k` (`z = +3.1 / +3.5`, `0-1/80`), real B has zero on both `w1/1k` and `w12/1k` (`p = 8-80/80`). If `R17_2TAP` or `TWOTAP` exists in B, its initial state does not sit in the visible `w0`.

## 2. 3-word slice test `M_u[w_{t-2}, w_t]` at fixed `w_{t-1}=u` (`80x` exact Markov null)
- **Not evaluable for `TWOTAP_1L`:** `TOP25 x TOP30` gives only `351-379` triples over 15 slices (~25 per `30x30` matrix), so the positive controls `PLANT_2T_1L_LAT / ITA` have no power (`Chi2 z = +0.16 / -0.78`, `Imag -0.12 / +0.43`; only `GER` `Imag +2.54`).
- `PLANT_R17_2T_W0/RND` (`420` triples): a marginal signal (`OffD +2.41`, `s1^2 +2.61`, `0/80`) vs `REAL_B_IT` (`+0.42 / +0.47`) and `REAL_B_ZL` (`+1.54 / +1.75`) - below the threshold of hard exclusion.

## Verdict
A visible `w0` as the `SET` key for a 2-tap (`TWOTAP_1L` and `R17_2TAP`) **fails** (`PLANT +3.1/+3.5` vs B `+0.9/+1.6`, `w12` zero). An invisible `2-tap` with a random key stays below the power threshold even for 3-word slices (sparse triples).
