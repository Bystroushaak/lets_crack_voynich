# M54: Physical Codex (Leaf & Bifolio) vs Sequential Page Drift (I202)

```toml
datum = "2026-12-24"
jmeno = "lab_m54_codex_bifolio_drift"
rodina = "astrolab_lab"
co = "Reversible M54CodexDriftWheel with 4 planted modes (PLANT_SEQ_RW, PLANT_BIFOLIO, PLANT_LEAF, PLANT_SECTION_ONLY), tested with the exact quire ($Q) and bifolio ($B) tags from ZL3b-n.txt on ZL (83 pages) and IT (82 pages)."
otazka = "Does the page-to-page autocorrelation I202 of Currier B (r(1)=+0.44 -> 0 at lag 8-16) come from a sequential cipher/wheel state drifting across folio order, or from physical codex production (section/hand blocks + per-leaf/per-bifolio batching)?"
mira = "10 macro-knobs (ee, q-, -aiin, -edy, k/(k+t), o-, sh/(sh+ch), len, -y, ol) residualized within (Section, Hand), plus ME lexical cosine similarity, compared for page pairs at the same leaf, facing pages and far pages of the same bifolio."
nula = "200 matched permutations."
kontrola = "Four planted modes with 100 % round-trip over all 83 Currier B pages serve as calibration: PLANT_SEQ_RW keeps within-(I,H) residual r(2) at +0.206 while Currier B has -0.016, and PLANT_SECTION_ONLY shows no same-leaf or same-bifolio excess."
skript = "data/results/2026-12-24_lab_m54_codex_bifolio_drift/machine.py"
verdikt = "holds"
vysledek = "Sequential state drift is refuted (within-(I,H) r(2) = -0.016 ZL / -0.013 IT); same-leaf vs facing knobs +0.335 vs +0.128 (p=6/200), far same-bifolio knob d=+0.212 ZL / +0.229 IT (p=1/200 and 5/200)."
fakta = ["I681"]
skripty = ["data/results/2026-12-24_lab_m54_codex_bifolio_drift/machine.py"]
soubory = ["data/results/2026-12-24_lab_m54_codex_bifolio_drift/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m54_codex_bifolio_drift, lab code M54), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Question
Does Currier B's page-to-page autocorrelation `I202` (`r(1)=+0.44 -> 0` at lag 8–16) come from a sequential cipher/wheel state drifting across folio order, or from physical codex production (section/hand blocks + per-leaf/per-bifolio batching)?

## Setup
- Reversible `M54CodexDriftWheel` (4 modes: `PLANT_SEQ_RW`, `PLANT_BIFOLIO`, `PLANT_LEAF`, `PLANT_SECTION_ONLY`) verified 100% round-trip across all 83 Currier B pages.
- Exact `$Q` (quire) and `$B` (bifolio) codicological tags parsed from `ZL3b-n.txt` and evaluated independently on **ZL** (83 pages) and **IT** (82 pages).
- Metrics: 10 macro-knobs (`ee, q-, -aiin, -edy, k/(k+t), o-, sh/(sh+ch), len, -y, ol`) residualized within `(Section, Hand)`, plus `ME` lexical cosine similarity (`slot_cut.cut(w)[1:]`), 200× matched permutations.

## Results
| Corpus | Global `r(1,2,4)` | Within-`(I,H)` `r(1), r(2)` | `Q=M / Q=T` `r(1), r(2)` | `SAME_LEAF` vs `FACING` knobs | `SAME_BIFOLIO_FAR` ALL knobs | `Q=M,T` (`\|i-j\|>=6`) knobs / `ME_lex` |
|---|---|---|---|---|---|---|
| `PLANT_SEQ_RW` | `+0.65,+0.46,+0.20` | `+0.345 (0/200), +0.206` | `+0.67,+0.40 / +0.63,+0.38` | `+0.559 vs +0.606 (d=-0.048, p=136)` | `d=+0.097 (28/200)` | `+0.196 (6/200) / +0.060 (56/200)` |
| `PLANT_BIFOLIO` | `+0.50,+0.15,-0.06` | `+0.226 (0/200), -0.085` | `+0.43,-0.02 / +0.22,-0.37` | `+0.714 vs +0.037 (d=+0.677, p=0)` | `d=+0.821 (0/200)` | `+0.922 (0/200) / +0.439 (0/200)` |
| `PLANT_LEAF` | `+0.44,+0.12,-0.02` | `+0.206 (0/200), -0.063` | `+0.34,-0.12 / +0.36,-0.18` | `+0.719 vs -0.029 (d=+0.748, p=0)` | `d=-0.077 (136/200)` | `-0.029 (110/200) / +0.041 (64/200)` |
| `PLANT_SECTION_ONLY` | `+0.53,+0.47,+0.46` | `-0.039 (94/200), -0.068` | `+0.17,-0.07 / -0.04,-0.03` | `+0.056 vs +0.075 (d=-0.019, p=99)` | `d=-0.113 (178/200)` | `-0.114 (162/200) / -0.004 (116/200)` |
| **Currier B ZL** | **`+0.44,+0.27,+0.17`** | **`+0.097 (0/200), -0.016`** | **`+0.20,-0.06 / +0.20,-0.09`** | **`+0.335 vs +0.128 (d=+0.207, p=6)`** | **`d=+0.212 (1/200)`** | **`+0.254 (11/200) / +0.069 (8/200)`** |
| **Currier B IT** | **`+0.43,+0.27,+0.17`** | **`+0.093 (0/200), -0.013`** | **`+0.18,-0.04 / +0.23,-0.08`** | **`+0.317 vs +0.103 (d=+0.214, p=6)`** | **`d=+0.229 (5/200)`** | **`+0.254 (19/200) / +0.073 (11/200)`** |

## Verdict
1. **Sequential page-to-page state drift (`PLANT_SEQ_RW`) is REFUTED.** Once `(Section, Hand)` means are subtracted, `r(2)` drops immediately to zero/negative (`-0.016/-0.013`; within `Q=M` and `Q=T`, `r(2) = -0.04..-0.09`).
2. **Currier B `I202` is a two-layer physical codex signature (`SECTION/HAND` + `PHYSICAL BIFOLIO/LEAF`).** At equal distance `|i-j|=1`, `SAME_LEAF (r<->v)` is nearly 3× stronger than `FACING (v<->next r)` (`+0.335 vs +0.128`, `p=6/200` ZL+IT), AND opposite halves of the **same physical parchment bifolio** (`f75<->f84`, `f103<->f116`, etc., `|i-j| >= 6`) share both macro-knobs (`d=+0.212/+0.229`, `p=1-5/200`; `Q=M,T`: `+0.254`) and `ME` vocabulary (`+0.069/+0.073`).
3. **Physical implication:** Currier B was written **by unfolded physical bifolio** (one parchment sheet per sitting/setting), not by a continuous sequential state stepping across bound page order.
