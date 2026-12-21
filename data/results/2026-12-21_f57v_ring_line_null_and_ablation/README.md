# `f57v` Ring Adjacency vs. Manuscript-Line Null and Single-Ring Dealt Ablation (I613)

```toml
datum = "2026-12-21"
jmeno = "f57v_ring_line_null_and_ablation"
rodina = "neon"
co = "Close the two open follow-ups from I611 Part 2 using box.wheel.Wheel(discs='12|34') and box.wheel.dealt_items.dealt_rings(..., matched=True): (A) compare f57v Ring 1 (33 multi-char items) and Ring 3 (21 multi-char items) adjacent 2-gram Jaccard similarity and vocabulary-controlled sequential order lift (obs - within_perm) against 500x real contiguous Voynich manuscript slices across ZL_A, ZL_B, IT_A, IT_B, and ZLandIT_B; and (B) run a single-ring dealt ablation (ONLY_R1, ONLY_R3, ONLY_R4 vs R1+R3+R4, 200x matched draws each) on the exact I611 +-15 deg window-stem metric."
otazka = "Does physical neighbor similarity on f57v Ring 1 or Ring 3 exceed ordinary contiguous Voynich manuscript text (both raw and after controlling for vocabulary overlap), and which individual ring drives the I610/I611 +-15 deg window-stem deficit?"
mira = "Part A: linear and circular adjacent 2-gram Jaccard (NORM and RAW), within-sequence permutation mean (1000x for real/planted/shuffled, 50x per manuscript slice), vocabulary-controlled sequential lift (adj_jac_lin - within_perm_mean), normalized head/last-char adjacency, and exact adjacent repeat rate vs 500x contiguous manuscript slices of matched length L=33 (R1) and L=21 (R3). Part B: exact I611 +-15 deg 36-bin mean_stems_per_bin and best_tok_cov_pct on ZL_B, IT_B, and f66r under ONLY_R1, ONLY_R3, ONLY_R4, and R1+R3+R4 matched dealt rings."
nula = "500x contiguous manuscript slices from ZL_A, ZL_B, IT_A, IT_B, and ZLandIT_B plus sorted-ring positive controls and 20x shuffled negative controls (Part A); 200x length-matched box.wheel.dealt_items.dealt_rings(..., matched=True) per ablation plus single-ring sorted positive controls (Part B)."
kontrola = "Pre-registered plan.md committed before code (e6453d9e); executed with zero parameter deviations (seed 20261221, 500 slices, 1000/50 perms, 20 shuffled negative controls, 200 dealt draws). Calls box.wheel.Wheel(discs='12|34') and box.wheel.dealt_items.dealt_rings directly; both item identity and physical ring order/position drive every metric. ZL and IT are two transcriptions of the same manuscript sites (transcription independence, not independent replication). Limits: (1) Positive sorted-ring control reaches 500/500 on R1 seq_lift and 484-493/500 on R3 seq_lift in ZL_B/IT_A/IT_B/ZLandIT_B (473/500 in ZL_A), but stays at 364-447/500 on raw adj_jac_lin because f57v's sparser vocabulary (within_perm 0.051 R1, 0.081 R3 vs prose 0.120-0.133) caps raw Jaccard even when sorted — showing seq_lift is the sharper test. (2) Ring 3 has only L=21 multi-char items (small-sample variance limits power for modest sequential lifts around +0.04..+0.05). (3) Single-ring ablation tests only the I610/I611 +-15 deg 2-piece stem-composition metric, not other wheel-reading mechanisms."
skript = "data/results/2026-12-21_f57v_ring_line_null_and_ablation/f57v_ring_line_null_and_ablation.py"
verdikt = "partial"
vysledek = "Pre-registered above-prose clustering criterion (H_above_prose) is not met: neither f57v Ring 1 nor Ring 3 exceeds ordinary Voynich manuscript lines on raw adjacent 2-gram Jaccard or on vocabulary-controlled sequential order lift (NORM: R1 raw 0.0653 vs prose 0.1210-0.1367, 25-33/500, lift +0.0140, 297-340/500; R3 raw 0.1276 vs prose 0.1174-0.1399, 228-299/500, lift +0.0464 vs prose -0.0035..+0.0072, 411-446/500, below 475/500 in all corpora; exact adjacent repeat okal|okal occurs in 22.6-28.8% of 33-word manuscript slices). Positive sorted-ring control passes seq_lift on R1 (500/500) and 3/4 full corpora on R3 (484-493/500; 473/500 ZL_A), while capping at 364-447/500 on raw Jaccard due to f57v's sparser vocabulary. Single-ring dealt ablation shows the I610/I611 +-15 deg window-stem deficit is shared by BOTH Ring 1 (ONLY_R1: ZL_B/IT_B 6/200, z=-2.10/-2.24; best_cov 0/200) and Ring 3 (ONLY_R3: ZL_B 3/200, IT_B 0/200, f66r 0/200, z=-2.05/-2.20/-2.82), while Ring 4 moves opposite (ONLY_R4: 180/200 ZL_B/IT_B, z=+1.63/+1.61)."
fakta = ["I613"]
skripty = ["data/results/2026-12-21_f57v_ring_line_null_and_ablation/f57v_ring_line_null_and_ablation.py"]
soubory = ["plan.md", "ring_vs_manuscript_lines.tsv", "single_ring_ablation.tsv"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

Pre-registered in [plan.md](plan.md) (`e6453d9e`) before writing [f57v_ring_line_null_and_ablation.py](f57v_ring_line_null_and_ablation.py) and executed with zero deviations from the plan. Directly closes limits 4 and 5 of [I611](../2026-12-21_mod_capacity_and_wheel_clustering/README.md) Part 2. Calls `box.wheel.Wheel(discs="12|34")` and `box.wheel.dealt_items.dealt_rings(..., matched=True)` directly; item identity and physical position/order on `f57v` drive every metric.

**Pre-registered `H_above_prose` criterion is not met:** neither `f57v` Ring 1 nor Ring 3 exceeds ordinary Voynich manuscript prose in adjacent 2-gram similarity or vocabulary-controlled sequential order lift, and the `I610`/`I611` `±15°` window-stem deficit is shared between **both** Ring 1 and Ring 3 rather than isolated to one ring.

## 1. Part A — `f57v` Ring Adjacency vs. Ordinary Manuscript Lines (`ring_vs_manuscript_lines.tsv`)

Comparison of `f57v` Ring 1 (`L = 33` multi-char alphabetical items) and Ring 3 (`L = 21`) against `500×` contiguous manuscript slices of matched length from `ZL_A` (`114` folios), `ZL_B` (`83`), `IT_A` (`114`), `IT_B` (`82`), and agreed `ZL∩IT_B` (`66`). Shown for the pre-registered `NORM` (`I611` `norm_wheel_piece`) representation; `RAW` shows the same pattern (all rows in `ring_vs_manuscript_lines.tsv`):

| Ring (`L`) | Corpus | Real `adj_jac_lin` | Prose mean (`real > ms`) | Real `within_perm` | Prose `within_perm` | Real `seq_lift` | Prose `seq_lift` (`real > ms`) | Planted sorted (`lin` / `lift` `> ms`) |
| --- | --- | ---: | --- | ---: | ---: | ---: | --- | --- |
| `R1` (`33`) | `ZL_A` | `0.0653` | `0.1358` (`29/500`) | `0.0512` | `0.1306` | `+0.0140` | `+0.0052` (`307/500`) | `387/500` / **`500/500`** |
| `R1` (`33`) | `ZL_B` | `0.0653` | `0.1210` (`33/500`) | `0.0512` | `0.1207` | `+0.0140` | `+0.0003` (`331/500`) | `447/500` / **`500/500`** |
| `R1` (`33`) | `IT_A` | `0.0653` | `0.1367` (`25/500`) | `0.0512` | `0.1305` | `+0.0140` | `+0.0062` (`297/500`) | `388/500` / **`500/500`** |
| `R1` (`33`) | `IT_B` | `0.0653` | `0.1211` (`30/500`) | `0.0512` | `0.1202` | `+0.0140` | `+0.0008` (`323/500`) | `443/500` / **`500/500`** |
| `R1` (`33`) | `ZL∩IT_B` | `0.0653` | `0.1259` (`26/500`) | `0.0512` | `0.1267` | `+0.0140` | `-0.0008` (`340/500`) | `421/500` / **`500/500`** |
| `R3` (`21`) | `ZL_A` | `0.1276` | `0.1399` (`228/500`) | `0.0812` | `0.1328` | `+0.0464` | `+0.0072` (`411/500`) | `364/500` / `473/500` |
| `R3` (`21`) | `ZL_B` | `0.1276` | `0.1174` (`299/500`) | `0.0812` | `0.1208` | `+0.0464` | `-0.0035` (`446/500`) | `429/500` / **`490/500`** |
| `R3` (`21`) | `IT_A` | `0.1276` | `0.1346` (`237/500`) | `0.0812` | `0.1301` | `+0.0464` | `+0.0045` (`425/500`) | `377/500` / **`493/500`** |
| `R3` (`21`) | `IT_B` | `0.1276` | `0.1219` (`287/500`) | `0.0812` | `0.1231` | `+0.0464` | `-0.0011` (`436/500`) | `402/500` / **`484/500`** |
| `R3` (`21`) | `ZL∩IT_B` | `0.1276` | `0.1263` (`282/500`) | `0.0812` | `0.1262` | `+0.0464` | `+0.0001` (`431/500`) | `392/500` / **`487/500`** |

- **Raw Jaccard vs. prose:** Ring 3 (`0.1276` linear, `0.1310` circular) sits near the center of ordinary Voynich manuscript slices (`228–299/500` linear, `251–323/500` circular). Ring 1 (`0.0653` linear, `0.0693` circular) sits well *below* prose (`25–33/500`) because `f57v`'s rings have lower baseline vocabulary overlap (`within_perm = 0.0512` R1, `0.0812` R3 vs prose `0.120–0.133`).
- **Vocabulary-controlled sequential lift (`seq_lift`):** Controlling for baseline vocabulary overlap, Ring 1 (`+0.0140`) stays inside ordinary prose (`297–340/500`; `RAW`: `326–381/500`), while Ring 3 (`+0.0464`) sits at the 82nd–89th percentile (`411–446/500`; `RAW`: `400–445/500`), below the pre-registered `475/500` threshold in every corpus.
- **Supporting checks & controls:**
  - Exact adjacent word repeat (`okal | okal` on R1) occurs in `113–144/500` (`22.6–28.8%`) of 33-word manuscript slices.
  - Adjacent normalized-head match (`R1 0.2188` vs prose `0.172–0.190`, `300–339/500`; `R3 0.1000` vs `0.172–0.194`, `61–89/500`) and adjacent last-char match (`R1 0.2500`, `105–240/500`; `R3 0.1000`, `10–19/500`) likewise do not exceed prose.
  - Negative shuffled control (`20×` random permutations of `f57v` rings) gives `seq_lift = +0.0074` (R1) and `-0.0076` (R3) (`RAW`: `-0.0096 / -0.0099`), confirming an unbiased estimator.
  - **Planted control calibration nuance:** Lexicographically sorting `f57v` items reaches `500/500` on `R1 seq_lift` and `484–493/500` on `R3 seq_lift` in `ZL_B`, `IT_A`, `IT_B`, `ZL∩IT_B` (`473/500` in `ZL_A`), whereas raw `adj_jac_lin` stays at `364–447/500` because `f57v`'s sparser vocabulary caps raw Jaccard even when sorted. This confirms `seq_lift` is the sharper control — and on `seq_lift`, real `f57v` still does not separate from ordinary manuscript prose.

## 2. Part B — Single-Ring Dealt Ablation (`single_ring_ablation.tsv`)

Dealing one ring at a time (`200×` `box.wheel.dealt_items.dealt_rings(..., matched=True)`) on the exact `I611` `±15°` 36-bin `mean_stems_per_bin` and `best_tok_cov_pct` metrics:

| Ablation | `ZL_B` `mean_stems` (`real=111.97`) | `ZL_B` `best_cov` (`real=24.59%`) | `IT_B` `mean_stems` (`real=114.92`) | `f66r` `mean_stems` (`real=16.97`) |
| --- | --- | --- | --- | --- |
| `ONLY_R1` (R3, R4 drawn) | `116.99` (`z=-2.10`, **`6/200`**) | `28.48%` (`z=-2.03`, **`0/200`**) | `120.26` (`z=-2.24`, **`6/200`**) | `17.74` (`z=-1.28`, `22/200`) |
| `ONLY_R3` (R1, R4 drawn) | `115.79` (`z=-2.05`, **`3/200`**) | `28.84%` (`z=-2.75`, **`0/200`**) | `119.29` (`z=-2.20`, **`0/200`**) | `18.11` (`z=-2.82`, **`0/200`**) |
| `ONLY_R4` (R1, R3 drawn) | `109.16` (`z=+1.63`, **`180/200`**) | `25.02%` (`z=-0.74`, `21/200`) | `112.20` (`z=+1.61`, **`180/200`**) | `16.81` (`z=+0.48`, `122/200`) |
| `R1+R3+R4` (all three dealt) | `119.72` (`z=-2.53`, **`2/200`**) | `29.72%` (`z=-2.20`, **`0/200`**) | `123.47` (`z=-2.75`, **`2/200`**) | `18.34` (`z=-2.12`, `7/200`) |

- **Shared driver (`R1` + `R3`), opposite `R4`:** Both `ONLY_R1` (`6/200` `ZL_B`/`IT_B`, `0/200` `best_cov`) and `ONLY_R3` (`3/200` `ZL_B`, `0/200` `IT_B`, `0/200` `f66r`) independently produce a below-null deficit, whereas `ONLY_R4` moves in the opposite direction (`180/200` `ZL_B`/`IT_B`, `z = +1.63/+1.61`; real R4 has only `7` multi-char items, `4` of them adjacent at `places 29..32`).
- **Planted single-ring verification:** Sorting R1 alone (`plantR1`) drops `ZL_B` to `98.25` (`0/200` under every ablation); sorting R3 alone (`plantR3`) drops `ZL_B` to `105.00` (`0/200`) while raising `best_cov` (`27.43%`, `42–65/200`).
- **Combined takeaway:** Combining Parts A and B resolves `I611` Part 2: the `I610`/`I611` below-null deficit against `dealt_rings(matched=True)` arises from mild local ordering shared across both Ring 1 and Ring 3 (offsetting Ring 4), **and** that local ordering does not exceed the neighbor similarity of ordinary Voynich manuscript lines, so `I611` Part 2 is not evidence of a purpose-built clustered table on `f57v`.
