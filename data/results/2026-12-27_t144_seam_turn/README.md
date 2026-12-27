# T144 under a turn: no turn of ring 3 against ring 1 makes the marks of rings 1 and 3 explain more seam groups than a dealt wheel (plant recovered 5/5)

```toml
datum = "2026-12-27"
jmeno = "t144_seam_turn"
rodina = ""
co = "For all 68 turns of ring 3 against ring 1, 20 mark groups of rings 1 and 3 get a partner word on the other ring by a thread through the middle of the last mark; counted how many fit the seam rule I90 and the frame rule I68."
otazka = "Does some turn of ring 3 against ring 1 unite the mark groups of rings 1 and 3 with the seam (and frame) rule of the text better than the drawn wheel and a wheel with the same items dealt? (TODO T144, first geometry without language.)"
mira = "hits(k) = number of the 20 groups whose cross-ring partner under turn k is a word with seam_table.fit >= 0.5 (same code as I90); max over the 68 turns (1360 aligned pairs), drawn k=0, mean fit, frame hits, quadrant counts, sum over turns."
nula = "5,000 deals each: N_words (word texts dealt among word slots within each ring, marks stay) and N_all (all item texts dealt among all slots within each ring); each null takes the maximum over 68 turns; p = (1 + count >= observed)/(draws + 1)."
kontrola = "Mechanical plant at 5 planted turns (5, 17, 29, 34, 51): fitting wheel words placed at the partner slots; gate requires the scan to name the planted turn as the unique best and hits above the 95th percentile of N_words null maxima. Passed 5/5 (p 0.0002 to 0.0276)."
skript = "data/results/2026-12-27_t144_seam_turn/t144_seam_turn.py"
verdikt = "no"
vysledek = "Best turn k=22 has 7 of 20 groups seam-explained against a N_words null max mean 6.78 (p 0.609) and N_all mean 5.97 (p 0.270); drawn k=0 has 2 (p 0.786 / 0.752); frame fits 0 at k=0 and at most 1 at any turn, 2 of 1360 pairs in total; a turn does not unite the groups beyond a dealt wheel (plant 5/5)."
fakta = []
skripty = ["data/results/2026-12-27_t144_seam_turn/t144_seam_turn.py"]
soubory = ["data/results/2026-12-27_t144_seam_turn/t144_seam_turn_run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

**Where the question comes from.** TODO T144, "Wheel plan 3: frame and seam under a turn" (P0, status "not started"): a word is dressed on the wheel by two groups of marks (`o d` + `okeeod`, `l o` + `lkeeol`, I68); a group of marks reads as a seam rule in 12 of 14 groups (I90, I145); pairs of marks clockwise are seam pairs in 5 of 9 (I193). T144 asks for the first geometry without language: for every turn of ring 3 against ring 1 (68 places) count how many groups the frame and the seam explain, against a shuffled wheel and drawn turns, and with a plant. No code or result folder for T144 existed at commit `a90339c6`.

**Operational reading used here (pre-registered in the script docstring and printed before the manuscript scan).**
- Mark group = maximal run of `kind == "mark"` items on ring 1 or ring 3 (`box.sources.wheel.items`, canonical reading). Drawn wheel: 20 groups (11 on ring 1, 9 on ring 3). I90's legacy reading (`seam_table.ring_items`, raw `f57v_prstence.tsv`) had 22 groups (13 + 9); the same-ring check under the canonical grouping reproduces I90 in direction: seam fit >= 0.5 in **11/12 judged groups** (I90 legacy: 12/14), and the frame rule (I68 `f57v_rewrite_rule.frame`, signs of the wheel, groups of >= 2 marks) fits **2/20** groups — exactly the two known examples `o d` + `okeeod` and `l o` + `lkeeol`.
- Turn k in 0..67 turns ring 3 against ring 1 by k/68 of the circle (5.294 deg clockwise). A thread through the **middle of the last mark** of a group (geometry_vm default point 0.5) is placed on the turned wheel; the group's partner is the item of the **other ring** crossed by that thread. Seam-explained = partner is a word and `seam_table.fit(starts, reader, last_mark, partner_word) >= 0.5` (the text's most frequent next start after the last mark equals the partner word's start; same code as I90, `FLOOR_I90 = 5`). Frame-explained = partner starts with the first mark and ends with the last two marks in order or reversed.
- Text and seam table: `box.sources.pages(hands="123")`, canonical alphabet profile `canon` (sha256 `57224620a3be…`), 27,383 word pairs, 33,176 words. Scan size: **68 turns x 20 groups = 1,360 aligned pairs**.
- Statistic: hits(k), fixed denominator 20 (gap/non-word/unjudged partners are misses); both the manuscript and every null take the maximum over the 68 turns, so p includes the multiple comparison over turns.

**Exact command** (run from `data/`):

```
cd data && PYTHONPATH=../scripts uv run --project .. python results/2026-12-27_t144_seam_turn/t144_seam_turn.py
```

The recorded output is `t144_seam_turn_run.txt` (sha256 `b0ee4539343df2d18522cbc3deb84f5e6a2271ce86a3a00bfa899f2e69b44148`; the script sha256 is `24ca266e9fcaadea0c1acb03bb1415299830dc54d202e76a08ff123d3b073778`). The script imports only `box.sources`, `box.language.seam_table` and `box.wheel.cut` (numpy + scipy). The partner table was cross-checked on 72 samples (both rings, turns 0/5/17/22/51/67) against `box.wheel.disc.Wheel("12|34").rotate(1, t).thread(theta)`: 0 mismatches (`voynich-ledger/logs/W4.MACHINE.01/geom_check.py`). In this session `uv sync` was still compiling scikit-image, so the recorded run used a light venv with numpy 2.5.5 and scipy 1.18.1 and the same script; a second run was byte-identical apart from no longer printed timings.

## Control: the plant passes 5/5 before the manuscript is read

Each planted turn k* replaces the non-gap partner slots with wheel words that fit the group's last mark (seam fit >= 0.5). The scan must name k* as the **unique** best turn and its hits must exceed the 95th percentile of the N_words null maxima (8) with p <= 0.05.

| planted turn k* | planted slots | gaps (cannot be planted) | hits at k* | best turn | ties | p vs N_words max | gate |
|---|---|---|---|---|---|---|---|
| 5 | 11 | 6 | 10 | k=5 | 1 | 0.0044 | PASS |
| 17 | 14 | 2 | 14 | k=17 | 1 | 0.0002 | PASS |
| 29 | 10 | 6 | 10 | k=29 | 1 | 0.0044 | PASS |
| 34 | 9 | 9 | 9 | k=34 | 1 | 0.0276 | PASS |
| 51 | 11 | 5 | 9 | k=51 | 1 | 0.0276 | PASS |

Gate: **5/5 passed** (needs all). Power: an alignment of 9 to 14 fitting groups is detected; 9 hits at a planted turn sits above the 95th percentile of null maxima.

## Nulls (5,000 draws each; seeds 20261227 and 20261228)

| null | groups per wheel | max hits mean (sd) | 95th pct | max | normalised hit rate mean |
|---|---|---|---|---|---|
| N_words (word texts dealt among word slots, marks stay) | 20 always | 6.78 (0.81) | 8 | 11 | — |
| N_all (all item texts dealt among all slots, kind moves) | 20.3 (12–27) | 5.97 (1.01) | 8 | 11 | 0.1212 |

## Manuscript result

| statistic | observed | N_words null mean | p (N_words) | N_all null mean | p (N_all) |
|---|---|---|---|---|---|
| best turn hits (max over 68 turns) | **7** at k=22 | 6.78 | 0.6089 | 5.97 | 0.2701 |
| drawn turn k=0 hits | **2** | 2.44 | 0.7862 | 2.52 | 0.7522 |
| max mean fit over turns | 1.000 | 0.904 | 0.4583 | 0.960 | 0.7776 |
| sum of hits over 68 turns | 207 (rate 0.1522) | 203.2 | 0.3307 | rate 0.1212 | 0.0408 |

Top turns (hits / valid, mean fit): k=22 (7/9, 0.778), k=15 (6/8, 0.750), k=50 (6/8, 0.750), k=49 (5/5, 1.000), k=18 (5/7, 0.714), k=42 (5/8, 0.625), k=51 (5/8, 0.625), k=44 (5/9, 0.556), k=28 (5/10, 0.500), k=16 (4/5, 0.800). Drawn turn k=0: 2/5, mean 0.400.

Pairs at the best turn k=22 (`ring | marks -> partner word | fit | quadrant`): ring 1 `s y -> shes` 1.00 q1, ring 1 `v r -> aros` 1.00 q2, ring 1 `d o l -> chety` 1.00 q3, ring 3 `o d -> otey` 1.00 q1, ring 3 `s y -> daram` 1.00 q2, ring 3 `k -> okal` 1.00 q3, ring 3 `vo -> sher` 1.00 q3, ring 1 `f o -> daro` 0.00 q1, ring 3 `l o -> oty` 0.00 q2.
Pairs at drawn k=0: ring 1 `vs ar -> ofchey` 1.00 q0, ring 1 `f o -> lkeeol` 1.00 q1, ring 1 `l m -> okeeod` 0.00 q0, ring 1 `a r -> deeodal` 0.00 q2, ring 3 `k -> dshdy` 0.00 q1.

Frame rule across all 1,360 aligned pairs: **0** at k=0, **1** at the best turn, maximum over turns 1, total **2**. No frame excess under any turn.

Secondary quadrant counts (exploratory, 4 quadrants x 68 turns, uncorrected): q0 observed max 3 (p 0.808 / 0.578), q1 2 (p 1.000 / 0.968), q2 4 (p 0.066 / 0.055), q3 3 (p 0.645 / 0.471).

**Verdict: no.** With the plant gate passed, neither the best turn (p 0.609 / 0.270) nor the drawn turn (p 0.786 / 0.752) beats a dealt wheel; the frame rule fits no more than 1 group at any turn. The uncorrected p = 0.041 of the normalised hit rate against N_all is one of ten secondary statistics, does not survive multiplicity, and points to no turn; it is a lead for a challenger, not a finding.

## Limits

- The operationalization of T144 is ours: the named TODO gives no code and no definition of "unite". Only the thread through the **middle of the last mark** is the registered primary. Threads at the boundary of the mark run or through the following word's middle, and ruler (both-side) alignment, were not primary tests and are left to successors.
- Only ring 3 against ring 1 is turned; ring 4, the centre inscriptions and `dairal` are not part of this test. Only hands 1 to 3, canonical reading, no language model (T144 asks for geometry without language).
- The frame rule is checked on item texts (sign strings of the wheel) and only for runs of 2+ marks; it is the I68 rule lifted from glyphs to wheel signs.
- The plant verifies that the scan recovers an alignment **under the same partner table**; it does not verify the physical sign of the turn or the crossing routine. A challenger should recompute the partner table with `box.wheel.disc.Wheel("12|34").rotate(1, t).thread(...)` and with the opposite turn sign.
- The same-ring canonical grouping has 20 groups against 22 in I90's legacy grouping; the canonical same-ring fit is 11/12 judged (I90: 12/14), so the canonical grouping loses two single-mark groups and slightly changes the denominator.

## What would show this was done wrong

- A wrong turn direction or angle convention (ring 3 turned by +k instead of −k, or degrees taken from ring 1's frame) would move the partner slots; the plant would still pass because it uses the same table. Recompute the partner map with `disc.Wheel` and the turns negated.
- A wrong reading of "mark" (legacy `f57v_prstence.tsv` glyphs vs canonical `sources.wheel` kinds) changes the group set; rerun with `seam_table.groups` legacy reading (22 groups).
- Treating unjudged pairs (fewer than 5 text pairs for a mark/start cell, `FLOOR_I90`) as hits would inflate the counts; here they are misses, as in I90's fit which returns `None`.
