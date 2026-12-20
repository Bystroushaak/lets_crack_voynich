# Does a discrete four-quadrant two-track wheel permute word heads? (I606)

```toml
datum = "2026-12-20"
jmeno = "twotrack_quadrants"
rodina = "neon"
co = "Build and invert a self-synchronizing discrete four-quadrant + slow sh->qo two-track cipher (Working Machine #14) encoding two letters (HEAD, END) per word."
otazka = "Does the cross-space four-quadrant state q or slow sh->qo register M act as a polyalphabetic permutation scrambling HEAD -> END identity?"
mira = "Odd/even folio held-out within-word mutual information I(unwound HEAD; END) after blind Hungarian alignment, compared against raw I(HEAD; END) and 100 within-page word shuffles, plus model-free I(END_i; state_i | HEAD_i)."
nula = "Raw un-unwound I(HEAD; END) on held-out folios, 100 within-page word shuffles preserving line lengths and page word multisets, and planted Latin round-trip ciphertext from the same machine."
kontrola = "100% round-trip assertion on 123,598 folded Caesar letters, blind power calibration on planted Latin, two-fold odd/even folio split across both ZL and IT in Currier B and A, and pre-registered plan.md committed before code."
skript = "data/results/2026-12-20_twotrack_quadrants/machine14.py"
verdikt = "negative"
vysledek = "Planted Latin gains +0.1451 bits (+59%, 100/100) after blind odd/even unwinding, whereas real Voynich loses MI below I_raw in all 12/12 ZL and IT rows (-0.0025 to -0.0494 bits), refuting polyalphabetic HEAD permutation. Model-free I(END_i; END_QUAD[i-1] | HEAD_i) survives 100/100 in both folds in Currier B (ZL 0.0947 vs 0.0744; IT 0.0988 vs 0.0746)."
fakta = ["I606"]
skripty = ["data/results/2026-12-20_twotrack_quadrants/machine14.py"]
soubory = ["plan.md", "walkthrough.txt", "generative.tsv", "gate3.tsv"]
data_v_gitu = true
vyplneno = "20 Dec 2026"
```

**Verdict: `✖` (Refuted as a polyalphabetic `HEAD` permutation cipher; live `END[i-1] → END[i] | HEAD[i]` coupling survives `100/100` in both `ZL` and `IT`.)**

Pre-registered in [plan.md](plan.md) before writing [machine14.py](machine14.py).

## 1. What Was Built and Tested

A 100% reversible, self-synchronizing discrete two-track cipher encoding 2 plaintext letters `(a, b) ∈ {0..16}²` per Voynich word `(HEAD, END)` using the top-17 `HEAD` inventory (`97.7%` Currier B, `95.6%` Currier A) and top-17 `END` inventory (`90.8%` B, `89.9%` A):
- **Fast state `q_i ∈ {0, 1, 2, 3}`:** ending quadrant of `w[i-1]` (`END-Q0..Q3`, capturing `67.7%` of full 17×17 cross-space MI; top 3 SVD modes = `88.0%`).
- **Slow state `M_i ∈ {0, 1}`:** frozen across the body of `w[i]`; set to `1` by `sh`, discharged to `0` by `HEAD-Q2` (`qo*`) or `HEAD-Q0` (`ok/ot/op`), carried across neutral words.
- **Hypothesis under test:** `s_i = (q_i, M_i)` selects a discrete Ring-2 permutation `π_{s_i}` mapping plaintext letter `a_i` to `HEAD_i`, while `E_i = φ(b_i)` encodes `b_i`.

## 2. Results Across the Three Pre-Registered Gates

### Gate 1 — Exact Reversibility & Concrete Walkthroughs (`PASS`)
- `assert read(write(text)) == text` passed on **123,598 / 123,598** folded letters of `data/latin_caesar.txt` (**61,799** encoded words, zero errors).
- Step-by-step state traces on `f58v.18`, `f58v.23`, `f58v.25`, `f58v.28`, and `f75r.38` are saved in [walkthrough.txt](walkthrough.txt) (coverage `8/10`, `7/8`, `8/10`, `6/7`, `6/6` of top-17 `(H, E)`).

### Gate 2 — Generative Realism on Planted Latin (`MIXED / FAIL on burstiness & length`)
Saved in [generative.tsv](generative.tsv):
- `HQ0` (`ok/ot/op`) invariance under `sh` vs `ch`: **`+0.83 pp`** (matches manuscript).
- Same-quadrant runs (`f75r.38`-style): `len >= 4`: **165**, `len >= 5`: **43** (clears `I579/I580/I585` capacity wall).
- Cross-space MI: **`0.462 bits`** (top-3 SVD = `64.3%`).
- **Where Gate 2 failed against real Voynich:**
  - `sh → qo` did **not** stay length-invariant on planted Latin (`len<=4: +28.2 pp`, `len=5: +5.0 pp`, `len>=6: -12.8 pp`, because ending length couples to `END-Q` and Latin bigrams).
  - Rare-word (`3–10×`) burstiness was only **`1.44×`** and **collapsed to `0.91×`** under within-page `(HEAD, END)` recombination (whereas real Voynich keeps `2.32× → 2.02×` in B and `3.81× → 2.98×` in A).

### Gate 3 — Non-Circular Odd/Even Held-Out Inversion & `I603` Control (`FAIL` on Voynich; `100/100` Power on Planted Latin)
Saved in [gate3.tsv](gate3.tsv) (two-fold odd→even and even→odd folio split; `100×` within-page word shuffles per fold):

| Dataset | Mode | N | `I_raw` | `I_real` | `I_shuf` | `I_real - I_raw` | `CMI_real` | `CMI_shuf` | `beatCMI` (o→e / e→o) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **Planted Latin (M14)** | `M` | 12,288 | 0.2471 | 0.2649 | 0.2090 | **`+0.0178`** | 0.0801 | 0.0315 | **`100/100`** |
| **Planted Latin (M14)** | `q` | 12,288 | 0.2471 | 0.3530 | 0.1272 | **`+0.1059`** | 0.3886 | 0.0955 | **`100/100`** |
| **Planted Latin (M14)** | `qM` | 12,288 | 0.2471 | 0.3922 | 0.0939 | **`+0.1451`** | 0.5504 | 0.2072 | **`100/100`** |
| Voynich B (`ZL`) | `M` | 17,711 | 0.2526 | 0.2501 | 0.2306 | `-0.0025` | 0.0263 | 0.0244 | `90/85` |
| Voynich B (`ZL`) | `q` | 17,711 | 0.2526 | 0.2418 | 0.2088 | `-0.0108` | **0.0947** | 0.0744 | **`100/100`** |
| Voynich B (`ZL`) | `qM` | 17,711 | 0.2526 | 0.2217 | 0.1928 | `-0.0309` | **0.1723** | 0.1571 | **`100/100`** |
| Voynich B (`IT`) | `M` | 17,590 | 0.2382 | 0.2357 | 0.2201 | `-0.0026` | 0.0265 | 0.0246 | `97/48` |
| Voynich B (`IT`) | `q` | 17,590 | 0.2382 | 0.2162 | 0.1941 | `-0.0220` | **0.0988** | 0.0746 | **`100/100`** |
| Voynich B (`IT`) | `qM` | 17,590 | 0.2382 | 0.1974 | 0.1669 | `-0.0408` | **0.1796** | 0.1586 | **`100/100`** |
| Voynich A (`ZL`) | `qM` | 7,335 | 0.3434 | 0.2953 | 0.2523 | `-0.0481` | 0.2778 | 0.2695 | `67/95` |
| Voynich A (`IT`) | `qM` | 7,169 | 0.3153 | 0.2659 | 0.2326 | `-0.0494` | 0.2824 | 0.2772 | `77/63` |

## 3. Honest Diagnosis & What This Permanently Closes

1. **Detector power verified, hypothesis cleanly falsified:** On planted Latin, blind odd/even Hungarian alignment recovered **`+0.1451 bits`** (`+59%` over raw `I(H; E)`) and beat `100/100` within-page shuffles. On real Voynich (`ZL` and `IT`, Currier B and A), unwinding `(q, M)` lowered held-out `I(a; E)` below raw `I(H; E)` in **all 12/12 rows** (`-0.0025` to `-0.0494 bits`).
   - *Control note:* Raw `I_real > I_shuf` (`100/100`) without `I_real > I_raw` would be a trap: the learned alignment leaves frequent real-order `(s, H)` pairs at identity and only adds noisy swaps on cells that are rare in real order but frequent after shuffling. Pre-registering `I_real > I_raw` prevented a false positive.
2. **Physical conclusion:** Neither the 4-quadrant ending state `q` nor the slow `sh → qo` state `M` acts as a polyalphabetic permutation scrambling `HEAD` identity (`qok` keeps the same `HEAD → END` meaning whether preceded by `sh`, `ch`, or any `END-Q`).
3. **Live signal surviving Gate 3 (`100/100` in both `ZL` and `IT` in Currier B):** The model-free conditional mutual information `I(E_i; q_i | H_i)` — direct coupling from `w[i-1]`'s ending quadrant to `w[i]`'s ending **even at fixed `HEAD[i]`** — exceeds within-page shuffles in **`100/100` draws on both folds in both `ZL` (`0.0947` vs `0.0744`) and `IT` (`0.0988` vs `0.0746`)**, whereas `M` alone adds virtually zero conditional coupling to `E_i` (`0.0263` vs `0.0244`).

## 4. Files

- [plan.md](plan.md) — pre-registered protocol committed before code.
- [machine14.py](machine14.py) — standalone reversible `write`/`read` script and Gate 1–3 harness.
- [walkthrough.txt](walkthrough.txt) — concrete line traces on `f58v.18`, `23`, `25`, `28`, and `f75r.38`.
- [generative.tsv](generative.tsv) — Gate 2 metrics on planted Latin.
- [gate3.tsv](gate3.tsv) — Gate 3 held-out inversion and `I603` shuffle results across all 5 datasets × 3 state modes.
