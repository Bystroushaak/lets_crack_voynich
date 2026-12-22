# Dual-transcription replications: I534 multiclass, I576 gradient & JF10R Skip-PPMI separation

```toml
datum = 2026-12-21
jmeno = "synthesis_replications"
rodina = "audit"
co = "Clean-room dual-transcription (ZL3b-n and IT2a-n) replication covering I534 multiclass, I576 context gradient, JF10R k_sig_99, and lag-separated/within-folio Skip-PPMI controls."
otazka = "Do I534 and I576 isolate specific mechanisms across ZL3b-n and IT2a-n, and how much of JF10R's Skip-PPMI signal reflects page clustering versus short-range non-edit structure?"
mira = "I534 line-position-controlled z-scores; I576 cXh/(cXh+Xch); global and within-folio Skip-PPMI k_sig_99 and excess_sv_mass across lag bands and strict edit<=1 zeroing."
nula = "I534: 2,000 within-page L permutations. Skip-PPMI: 80 global shuffles (JF10R exact match) and 200 global or within-folio shuffles."
kontrola = "Dual transcriptions (ZL3b-n, IT2a-n), bench-ligature removal (I534), peeled Latin/Italian controls, zero-MI and within-folio shuffles, exact JF10R exp17 match (57/101), and PYTHONHASHSEED invariance across {11, 42, 999}."
skript = "data/results/2026-12-19_synthesis_replications/synthesis_replications.py"
verdikt = "partly"
vysledek = "I534 H3 shifts p/f (+6.63/+6.57), k (-3.83/-4.21), and t (-2.63/-2.20) with zero gf shift (-0.10/-0.31); H1 is flat. I576 follows a monotone left-context gradient (y 4.4% to sh 94.0% ZL; generic reversible digraph spread hits 99-100 pp in natural languages). JF10R k_sig_99 matches 57/101 (69/112 canonical); 71-75% of Voynich B's global excess_sv_mass is page clustering (19.81->5.84 ZL, 20.00->5.06 IT), while F:NoEd (4.88-5.20; l8-16 0.07-0.08) separates B from copy-mutate W50, topic cache W8, Alberti, 3-ring wheels, and Naibbe. Raw-word Semitic/agglutinative and cross-line wrap tests are held out of this PR pending normalized lineated controls and physical scan checks."
fakta = ["I645"]
skripty = ["data/results/2026-12-19_synthesis_replications/synthesis_replications.py", "data/results/2026-12-19_synthesis_replications/lag_separation_audit.py"]
soubory = ["results.json", "lag_separation_results.json", "reproduce.sh"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

> **Disclosures (read first)**
> - **AI-assistance & feature-anchoring:** Code, cross-checks, and draft prose were produced with LLM assistance and verified programmatically against raw outputs (`results.json` `numeric_sha256: 7bba0326bd51d09d…`; `lag_separation_results.json` `numeric_sha256: 5064cbf146d994c6…`). Exploratory feature selection can reflect priors baked into LLM weights; treat non-replication statistics as exploratory.
> - **Materiality:** Digital IVTFF ASCII transcriptions (`ZL3b-n`, `IT2a-n`) drive all statistical outputs (not full-codex parchment imaging or multispectral stroke-order analysis; a separate 22-folio manual Mirador spot-check is logged outside this PR).
> - **Holdout & look-elsewhere status:** No blind 125-page holdout split is claimed (`arXiv:2612.17262` publishes SHA-256 digests and 19/226 folio IDs only). Across the parent audit workspace (`21` JSON outputs, `8,773` numeric leaves, `36` unique synthetic/Latin/Italian models), all Voynich findings used the full ~225-folio corpus; exact `I534 × I576` Fisher tests (`24` total) put table-local Bonferroni at `0.05/24 = 0.002083` (`ZL` `p = 0.002398` misses; `IT` `p = 0.000133` passes table-locally).
> - **Scope caveat on Section 3 controls:** Latin/Italian rows in Section 3 are peeled-skeleton comparisons only. Separate exploratory Unicode raw-word testing (`13` languages, `1` text each; held out of this PR pending normalized lineated controls) showed `Hebrew_Maimonides` (`drop 75.8%`, `l8–16 0.00`) and `Turkish_DedeKorkut` (`68.8%`, `0.03`) sit close to `Voynich_B_raw` (`78.0–80.4%`, `0.04–0.41`). Do **not** read Section 3 as isolating Voynich from all natural languages.

## Credits & License

- **License:** MIT (matching `Bystroushaak/lets_crack_voynich` and `JF10R/voynich`).
- **Attribution:** `jf_peel_skeleton`, `first_char_group`/`last_char_group`, and the seam-purged Skip-PPMI `k_sig_99` formula are reproduced in pure NumPy from **`JF10R/voynich`** (`695b2a4eb6bd04c2026e54ae8028bcd301228eb8`, MIT). Zero code is copied from unlicensed external repositories.
- **Credited:** René Zandbergen & Gabriel Landini (`ZL3b-n`, `IT2a-n`), Lisa Fagin Davis (hands), Bystroushaak / Astra / RemoteFox (`I534`, `I576`, `I603`, `plants.tsv`, period texts), Michael Greshko (Naibbe), P. E. Kummervold (`arXiv:2612.17262`, ID reference only), and P. Chunaev (`arXiv:2612.21159`, ID reference only).

## 1. `I534` multiclass null (`results.json`, 2,000 draws)

| Hand | Transcription | `pf_diff` (z) | `k_diff` (z) | `k_tok_diff` (z) | `t_diff` (z) | `gf_tok_diff` (z) |
|---|---|---:|---:|---:|---:|---:|
| H3 | ZL all | +0.2540 (**+6.63**) | -0.2610 (**-3.83**) | -0.1554 (**-3.69**) | +0.0070 (**-2.63**) | -0.0330 (**-0.10**) |
| H3 | IT all | +0.2572 (**+6.57**) | -0.2684 (**-4.21**) | -0.1632 (**-3.91**) | +0.0113 (**-2.20**) | -0.0299 (**-0.31**) |
| H3 | ZL no-lig | +0.2442 (**+6.22**) | -0.2551 (**-3.55**) | -0.1449 (**-3.75**) | +0.0108 (**-2.41**) | -0.0296 (**+0.83**) |
| H3 | IT no-lig | +0.2497 (**+6.29**) | -0.2615 (**-4.00**) | -0.1511 (**-4.00**) | +0.0118 (**-2.01**) | -0.0289 (**+0.58**) |
| H1 | ZL / IT all | +0.0561 (-0.25) / +0.0369 (-0.88) | -0.1092 (-0.03) / -0.1224 (-0.10) | -0.0363 (+0.85) / -0.0610 (+0.61) | +0.0530 (+0.32) / +0.0855 (+1.02) | -0.0387 (-1.59) / +0.0232 (-1.74) |

Hand 3 overhead room reallocates `k` and `t` directly into `p/f` with zero `gf` shift, even after removing `c[kptf]h` ligatures. Hand 1 is statistically flat (`pf_diff = +5.6 pp`, `z = -0.25` ZL vs. H3 `+25.4 pp`, `z = +6.63` — a quantitative rate difference, not "Hand 1 never draws `p/f` on top lines").

## 2. `I576` (`cXh` vs `Xch`) gradient (`results.json`)

| Left unit | `ZL` `cXh:Xch` (`%`) | `IT` `cXh:Xch` (`%`) |
|---|---:|---:|
| `y` | 12:261 (**4.4%**) | 10:278 (**3.5%**) |
| `l` | 9:135 (**6.2%**) | 8:136 (**5.6%**) |
| `o` | 347:1395 (**19.9%**) | 367:1440 (**20.3%**) |
| `START` | 795:806 (**49.7%**) | 844:794 (**51.5%**) |
| `e` | 218:81 (**72.9%**) | 221:86 (**72.0%**) |
| `q` | 13:2 (**86.7%**) | 19:2 (**90.5%**) |
| `ch` | 398:39 (**91.1%**) | 425:39 (**91.6%**) |
| `sh` | 142:9 (**94.0%**) | 149:10 (**93.7%**) |

Anti-bounce is not supported (`ch_sh|ch` `n=1`; separation holds across all right contexts). *Caveat:* generic reversible digraph spread reaches 99–100 pp in natural languages, so `I576` matters specifically because it splits the `ckh/cth/cph/cfh → C+K` unfolding in `arXiv:2612.17262`.

## 3. `JF10R` `k_sig_99` & lag/folio separation (`results.json`, `lag_separation_results.json`)

Exact `JF10R` `exp17` matches identically (`ZL_B_odd` = **57/159**, `9.9837`; `IT_B_odd` = **101/159**, `17.6056`); lexical tie-break/bucket traversal shifts it `+12/+11` (**69/112**). Plain global `excess_sv_mass > 10` can be triggered by `ADV_COPY_MUTATE_W50` (`22.22`), `ADV_TOPIC_CACHE_W8` (`55.09`), and `ADV_ALBERTI_4REG_LATIN` (`16.79`, low-rank `k=11`). Adding a **within-folio null**, **strict `edit ≤ 1` zeroing**, and **mid/long lag bands (`n_shuf=200`)** separates those synthetic families:

| Corpus | `G:l1-4` | `F:l1-4` | `F:NoEd` | `F:l8-16` | `F:l24-40` | `ΔEx8` | `ΔE1_8` | `ΔEx50` | `ex/k` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ZL_B_full` | **19.81** (104) | **5.84** (49) | **5.20** (45) | **0.07** (4) | **0.33** (6) | +3.15 | **+7.29** | +6.56 | 0.19 |
| `IT_B_full` | **20.00** (93) | **5.06** (34) | **4.88** (36) | **0.08** (6) | **0.01** (2) | +3.07 | **+7.59** | +6.91 | 0.22 |
| `WITHIN_FOLIO_SHUF_ZL_B` | 5.22 (62) | 0.09 (1) | 0.01 (2) | 0.00 (1) | 0.00 (0) | +2.05 | +4.12 | +5.16 | 0.08 |
| `GLOBAL_ZERO_MI_ZL_B` | 0.00 (0) | 0.00 (0) | 0.00 (0) | 0.05 (5) | 0.02 (4) | -0.02 | +0.14 | -0.39 | 0.00 |
| `LATIN_CAESAR_20k` | 16.10 (129) | 12.23 (125) | 11.72 (123) | 0.36 (9) | 0.00 (0) | +0.27 | +0.37 | +3.42 | 0.12 |
| `ITALIAN_BOCCACCIO_25k` | 40.88 (145) | 36.72 (143) | 36.78 (139) | 0.02 (3) | 0.00 (0) | +1.39 | +1.27 | +4.08 | 0.28 |
| `ADV_COPY_MUTATE_W50` | 22.22 (132) | 2.53 (71) | **0.66** (14) | **10.98** (120) | **7.74** (113) | +8.67 | +15.81 | **+29.50** | 0.17 |
| `ADV_TOPIC_CACHE_W8` | 55.09 (148) | 30.82 (132) | 18.39 (132) | **21.77** (129) | **14.28** (110) | **+37.70** | +30.79 | **+30.43** | 0.37 |
| `ADV_ALBERTI_4REG_LATIN` | 16.79 (11) | 17.64 (11) | **0.13** (2) | 2.46 (11) | 0.00 (0) | +2.92 | +12.44 | +3.54 | **1.53** |
| `ADV_WHEEL_3RING_LATIN` | 0.84 (23) | 0.70 (25) | 0.47 (11) | 0.00 (0) | 0.00 (1) | -0.11 | -0.39 | +0.03 | 0.04 |
| `NAIBBE_GRESHKO_RAW` | 0.03 (2) | 0.00 (1) | 0.05 (1) | 0.04 (3) | 0.00 (0) | -0.53 | -0.52 | -0.20 | 0.02 |
| `REF_VOYNICH_BIGRAM` | 67.02 (145) | 62.58 (145) | 52.19 (139) | 0.00 (0) | 0.05 (6) | +0.82 | +2.11 | +0.31 | 0.46 |

Note on `results.json` sample sizes: `I603_PLANTS` has `3,656` top-160 tokens (`k=0/159`, `excess=0.0000`) vs. `20,727` for `ZL_B_full`; `NAIBBE_GRESHKO_RAW` (`30,789`, `0.0527`), `WHEEL_17_LATIN_LINERESET` (`18,673`, `0.3930`), and `WHEEL_17_LATIN_CONTINUOUS` (`18,669`, `0.0076`) are size-matched or larger.

## Reproducing

```sh
cd data/results/2026-12-19_synthesis_replications
sh reproduce.sh .
```

Pure Python stdlib + NumPy (~4 minutes total CPU across both scripts; LF-normalized digests recorded in `sources_sha256_lf`).
