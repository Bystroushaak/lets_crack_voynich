# T144 challenger: the negative turn result holds under the legacy 22-group wheel grouping and under the IT transcription; the rs_hook variant is void (plant gate 3/5, low power)

```toml
datum = "2026-12-27"
jmeno = "t144_legacy"
rodina = ""
co = "Reruns the T144 turn scan of mark groups between rings 1 and 3 (68 turns) under the legacy 22-group wheel grouping, under rs_hook readings and under the IT transcription, each with its own 2000-draw N_words and N_all nulls and 5 planted turns."
otazka = "Does the T144 verdict (no turn of ring 3 against ring 1 unites the mark groups of rings 1 and 3 with the seam beyond a dealt wheel; W4.MACHINE.01) change under the legacy wheel grouping (seam_table.ring_items / seam_table.groups, 22 groups), under rs_hook readings, or under the IT transcription?"
mira = "hits(k) = number of the groups whose cross-ring partner under turn k is a word with seam_table.fit >= 0.5 (same fit as I90); maximum over 68 turns, drawn turn k=0, max mean fit, sum and normalised rate over turns, frame hits; scan size 68 x 22 = 1496 pairs (legacy) or 68 x 20 = 1360 pairs (canonical grouping)."
nula = "2000 draws each per variant, fresh seeds: N_words (word texts dealt among word slots within each ring, marks stay) and N_all (all item texts with their word/mark class dealt among all slots within each ring), each taking the maximum over the 68 turns; p = (1 + count of null >= observed) / (draws + 1)."
kontrola = "Mechanical plant at k* in {5, 17, 29, 34, 51} per variant: fitting wheel words are put into the partner slots at k*; the gate needs the planted turn as the unique best turn with hits above the 95th percentile of the N_words null maxima and p <= 0.05. Legacy 5/5, IT 5/5, canonical sanity check 5/5; rs_hook 3/5 (k*=34 and k*=51 give 9 hits, p=0.1059, while the smallest hit count with p <= 0.05 under the rs_hook N_words null is 10), so the rs_hook manuscript p is void."
skript = "data/results/2026-12-27_t144_legacy/t144_legacy.py"
verdikt = "partly"
vysledek = "Legacy grouping (22 groups, plant 5/5): best turn k=18 has 7/22 hits (p 0.9530 N_words / 0.4568 N_all) and drawn k=0 has 4 (p 0.4808 / 0.3173), verdict no. IT transcription (plant 5/5): best turn k=22 has 8/20 hits (p 0.2174 / 0.0990) and drawn k=0 has 3 (p 0.4918 / 0.4958), verdict no. rs_hook: control failed 3/5 (low power of the 9-hit planted turns), so that variant is inconclusive; the negative T144 verdict is unchanged in the two variants whose controls passed."
fakta = []
skripty = ["data/results/2026-12-27_t144_legacy/t144_legacy.py"]
soubory = ["data/results/2026-12-27_t144_legacy/t144_legacy_run.txt", "data/results/2026-12-27_t144_legacy/t144_legacy_canon_check_run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

**Where the question comes from.** Challenger brief `W6.CHAL.W4M01.LEGACY` for brick `W4.MACHINE.01` (T144, "Wheel plan 3: frame and seam under a turn"). The parent test found no turn of ring 3 against ring 1 that unites the 20 canonical mark groups of rings 1 and 3 with the seam better than a dealt wheel (best turn k=22, 7/20 hits, p 0.609 / 0.270; drawn k=0, 2 hits, p 0.786 / 0.752; plant 5/5). This brick asks whether that verdict depends on (a) the grouping of the marks (the legacy `seam_table.ring_items` / `seam_table.groups` reading gives 22 groups from raw `f57v_prstence.tsv` texts, splitting canonical `saly`, `dydas`, `saiin` into `sal`+`y`, `dy`+`das`, `s`+`aiin`), (b) the canon rule that `r` and `s` are distinct (`rs_hook` reads bare r/s as either), or (c) the transcription (IT instead of REVA).

**What was run (pre-registered in the script docstring and printed before each manuscript scan).** Same operationalization as W4.MACHINE.01 so that only the named variable changes: 68 turns of ring 3 against ring 1; a thread through the middle of the group's last mark; partner on the other ring only where `box.wheel.cut.cross(ring, angle, cut.SIGN)` finds a sign under the line (legacy variant maps that ray to the legacy item whose angular span holds it); seam-explained = partner is a word and `seam_table.fit(starts, reader, last_mark, partner_word) >= 0.5` (I90 code, `FLOOR_I90=5`); frame-explained = I68 rule (runs of 2+ marks). Text and reader: legacy and canonical check = REVA `pages(hands='123')` with `CANON` (27,383 pairs, 33,176 words); rs_hook = REVA with `Alphabet(rs_hook=True)` (27,383 pairs); IT = `pages(reading='it', hands='123')` with `CANON` (27,851 pairs, 32,680 words). Scan size: 68 x 22 = 1,496 pairs (legacy), 68 x 20 = 1,360 pairs (canonical variants). Verdict rule per variant (identical to the parent): YES if best-turn or drawn-turn hits have p <= 0.05 against either null; NO if the plant gate passes and no p <= 0.05; CONTROL FAILED if the plant gate fails. Overall: the verdict changes if any variant with a passing plant gate is YES.

## Results by variant

| variant | groups | plant gate | best turn (hits) | p N_words | p N_all | drawn k=0 (hits) | p k0 N_words | p k0 N_all | verdict |
|---|---|---|---|---|---|---|---|---|---|
| legacy 22-group | 22 (13 + 9) | 5/5 | k=18 (7/22) | 0.9530 | 0.4568 | 4 | 0.4808 | 0.3173 | **no** |
| rs_hook | 20 (11 + 9) | 3/5 | - | - | - | - | - | - | **control failed (void)** |
| IT transcription | 20 (11 + 9) | 5/5 | k=22 (8/20) | 0.2174 | 0.0990 | 3 | 0.4918 | 0.4958 | **no** |
| canon sanity check | 20 (11 + 9) | 5/5 | k=22 (7/20) | 0.6027 | 0.2589 | 2 | 0.7726 | 0.7416 | no (matches parent) |

**Legacy 22-group variant (REVA, CANON).** Drawn same-ring check: seam fit >= 0.5 in 11/13 judged groups (I90 legacy: 12/14), frame fits 2/22 groups (the two known `o d` + `okeeod`, `l o` + `lkeeol`). Nulls (2000 draws each, seeds 2026122701 and 2026122711): N_words max hits mean 7.69 sd 0.85, 95th pct 9, max 12, frame max mean 1.00, frame sum mean 1.98; N_all groups mean 21.0 (range 14-31), max hits mean 6.48 sd 1.04, 95th pct 8, max 11, normalised hit rate mean 0.1344, frame max mean 0.19. Plant gate: k*=5 planted 13, hits 12, p 0.0010 PASS; k*=17 planted 16, hits 16, p 0.0005 PASS; k*=29 planted 11, hits 11, p 0.0045 PASS; k*=34 planted 11, hits 10, p 0.0255 PASS; k*=51 planted 13, hits 10, p 0.0255 PASS (5/5). Manuscript: top turns k=18 (7 hits, 9 valid, mean fit 0.778), k=22 (7/10, 0.700), k=49 (6/8, 0.750), k=15 (6/9, 0.667); drawn k=0 hits 4, valid 7, mean 0.571, frame 0; spread hits mean 3.66, valid mean 8.19, frame max 1, frame sum 2 of 1,496. Pairs at k=18: ring 1 `y -> dal` 1.00, `o d -> aiin` 1.00, `l g -> otal` 1.00, `f o -> daiin` 1.00, `v r -> chedaiin` 1.00, `s -> ch'` 1.00, ring 3 `vo -> dy` 1.00; misses `vs ar -> daiin` 0.00, `d o l -> deeodal` 0.00. Comparisons: best-turn hits 7 at k=18 vs N_words mean 7.69 (p 0.9530) and N_all mean 6.48 (p 0.4568); drawn 4 vs 3.50 (p 0.4808) and 2.84 (p 0.3173); max mean fit 0.800 vs 0.866 (p 0.8476) and 0.950 (p 0.9685); frame max 1 vs 1.00 (p 1.0000) and 0.19 (p 0.1869); frame sum 2 vs 1.98 (p 0.8256) and 0.35 (p 0.1134); sum of hits over turns 249 (rate 0.1664) vs 254.6 (p 0.7236) and N_all normalised 0.1344 (p 0.0425). **Verdict: no.**

**IT transcription variant (canonical grouping, CANON).** Drawn same-ring check 11/12 judged, frame 2/20. Nulls (seeds 2026122703 and 2026122713): N_words max hits mean 6.95 sd 0.83, 95th pct 8, max 10, frame max mean 1.00, frame sum mean 2.04; N_all groups mean 20.2 (range 11-27), max hits mean 6.14 sd 1.05, 95th pct 8, max 11, normalised rate mean 0.1265, frame max mean 0.21. Plant gate: k*=5 planted 10, hits 10, p 0.0045 PASS; k*=17 planted 14, hits 14, p 0.0005 PASS; k*=29 planted 9, hits 9, p 0.0410 PASS; k*=34 planted 9, hits 9, p 0.0410 PASS; k*=51 planted 10, hits 10, p 0.0045 PASS (5/5). Manuscript: top turns k=22 (8 hits, 9 valid, mean 0.889), k=15 (6/8, 0.750), k=50 (6/8, 0.750), k=49 (5/5, 1.000), k=18 (5/7, 0.714), k=36 (5/7, 0.714); drawn k=0 hits 3, valid 5, mean 0.600, frame 0; spread hits mean 3.13, valid mean 6.96, frame max 1, frame sum 2 of 1,360. Pairs at k=22: ring 1 `f o -> daro` 1.00, `s y -> shes` 1.00, `v r -> aros` 1.00, `d o l -> chety` 1.00, ring 3 `o d -> otey` 1.00, `s y -> daram` 1.00, `k -> okal` 1.00, `vo -> sher` 1.00; miss `l o -> oty` 0.00. Comparisons: best-turn hits 8 at k=22 vs N_words mean 6.95 (p 0.2174) and N_all mean 6.14 (p 0.0990); drawn 3 vs 2.50 (p 0.4918) and 2.59 (p 0.4958); max mean fit 1.000 vs 0.925 (p 0.5457) and 0.966 (p 0.8016); frame max 1 vs 1.00 (p 1.0000) and 0.21 (p 0.2059); frame sum 2 vs 2.04 (p 0.8781) and 0.41 (p 0.1304); sum of hits 213 (rate 0.1566) vs 213.3 (p 0.5387) and N_all normalised 0.1265 (p 0.0490). **Verdict: no.**

**rs_hook variant (void; control failed).** Nulls (seeds 2026122702 and 2026122712): N_words max hits mean 7.51 sd 0.82, 95th pct 9, max 11, frame max mean 1.00, frame sum mean 2.07; N_all groups mean 20.2 (range 12-26), max hits mean 6.55 sd 1.08, 95th pct 8, max 11, normalised rate mean 0.1410, frame max mean 0.19. Plant gate: k*=5 hits 10 p 0.0130 PASS; k*=17 hits 14 p 0.0005 PASS; k*=29 hits 10 p 0.0130 PASS; k*=34 planted 9 hits 9, p 0.1059 and hits = 95th pct 9, FAIL; k*=51 planted 11 hits 9, p 0.1059, FAIL. Gate 3/5: under the rs_hook null the smallest all-turns-max hit count with p <= 0.05 is 10, so the 9-hit planted turns cannot pass. The manuscript scan is therefore **not a verdict**; the printed void diagnostic (descriptive only) is best turn k=50 with 7/20 hits, drawn k=0 with 3 hits, void p 0.9275 / 0.4898. The rs_hook variant stays open for a control with adequate power.

**Canonical sanity check.** `--variant canon --draws 2000` (output `t144_legacy_canon_check_run.txt`, seeds 2026122704 and 2026122714) reproduces the parent's observed numbers and negative verdict: groups 20, same-ring 11/12, frame 2/20, plant 5/5 (k*=34 and 51 pass with p 0.0340, 95th pct 8), best turn k=22 7/20 vs N_words mean 6.79 (p 0.6027) and N_all mean 5.91 (p 0.2589), drawn k=0 2 vs 2.40 (p 0.7726) and 2.48 (p 0.7416), sum 207 (rate 0.1522) vs 203.2 (p 0.3518) and N_all 0.1213 (p 0.0430).

**Secondary statistics (exploratory, do not change a verdict).** The normalised N_all hit-rate over all 68 turns has uncorrected p 0.0425 (legacy) and 0.0490 (IT), the same direction as the parent's 0.0408; the raw N_words sum gives p 0.7236 / 0.5387, it is one of many secondary statistics, and it points to no turn. Uncorrected quadrant maxima: legacy quadrant 2 observed max 4 (p 0.0790 / 0.0845), IT quadrant 2 observed max 4 (p 0.0720 / 0.0715). None survives multiplicity; none is a finding.

**Overall.** The T144 negative verdict is unchanged under the legacy 22-group wheel grouping (plant 5/5) and under the IT transcription (plant 5/5). The rs_hook variant has no verdict because two of its five pre-registered planted turns lack power (9 hits equals the null 95th percentile; 10 hits are needed for p <= 0.05).

## Limits

- Legacy grouping is the raw `seam_table.ring_items()` reading of `f57v_prstence.tsv` with the classification of `seam_table.groups`: one glyph (or in `f57v_reading.RED`) = mark. This splits canonical `saly`, `dydas`, `saiin` into `sal`+`y`, `dy`+`das`, `s`+`aiin` and makes `@172;` a mark and `ch'` a word (under the canon alphabet `ch'` reads as two units `ch` + `'`, and `g` reads as `m`). The thread crossing still uses `box.wheel.cut.cross(..., cut.SIGN)` on the canonical measured glyphs; the legacy variant changes the grouping, texts and word/mark classification, not the physical crossing routine.
- Only rings 1 and 3 are turned; ring 4, the centre inscriptions and `dairal` are not in this test. Only hands 1 to 3. 2000 null draws per null per variant (the parent used 5000); seeds are fresh and recorded in the output.
- The rs_hook plant used the same 5 pre-registered planted turns as the parent; two of them have only 9 fitting partner slots and cannot reach p <= 0.05 under the rs_hook null, so the variant is inconclusive rather than negative.
- The frame rule is the I68 rule lifted to wheel signs and checked on item texts of runs with 2+ marks.

## What would show this was done wrong

- A wrong legacy classification (e.g. treating `ch'` as a mark or `vs`/`ar` as words) changes the 22-group set; the group list and same-ring check are printed for inspection.
- A wrong turn direction or a different world-angle convention for ring-1 groups would move partners; the canonical check reproduces the parent's k=22 pairs and counts, which guards the shared partner table.
- A null that deals texts across rings, or lets marks become words differently, would change the N_all group distribution; N_all reports the group count range (legacy 14-31, IT 11-27, rs_hook 12-26, canonical check 13-27) and uses the maximum over all turns.
- An rs_hook verdict read from the void diagnostic would be a misreading: the plant gate failed 3/5.

## Exact commands and hashes

Run from `data/`:

```
cd data && PYTHONPATH=../scripts uv run --no-sync --project .. python results/2026-12-27_t144_legacy/t144_legacy.py
cd data && PYTHONPATH=../scripts uv run --no-sync --project .. python results/2026-12-27_t144_legacy/t144_legacy.py --variant canon --draws 2000
```

- `t144_legacy.py` sha256 `e32f0178d012968b6df0d7ba5f823ab27290f810a72510005da27f9eabdf91f5`
- `t144_legacy_run.txt` sha256 `b94ac33f8aa04010e765d36a604a81fd77a3ca0f0c20efaff3331c8011ba8929` (a second run was byte-identical)
- `t144_legacy_canon_check_run.txt` sha256 `83990630c1782bc9e80c15c1d9d3b55a4e152dc9e99e7347f1edc712a2aca9c1`

Brick: `W6.CHAL.W4M01.LEGACY` in the swarm ledger (parent `W4.MACHINE.01`); no registries were edited; `fakta` left empty for the repository owner.
