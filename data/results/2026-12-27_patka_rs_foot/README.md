# Does the `r`/`s` foot after `o` carry information? Theory `patka_r_s` (pre-registered v1 void; post-hoc gate repair v2 exploratory)

```toml
datum = "2026-12-27"
jmeno = "patka_rs_foot"
rodina = ""
co = "Five-channel mutual-information test of whether the r vs s foot after unit o is predicted by hand, page, the unit before o, the unit after the foot, or the first unit of the next word, with permutation nulls and synthetic foot plants."
otazka = "In the wheel alphabet, when a unit o is directly followed by r or s, does the choice of the foot (r vs s) carry observable information about its context (theory patka_r_s)?"
mira = "S = sum over five channels (hand, page, before, after, next_start) of empirical mutual information I(foot; context) in bits, against a shared 2000-draw permutation null of the foot labels; per-channel MI, z and one-sided permutation p."
nula = "Foot labels permuted among the 2701 eligible occurrences (hands 1-3, REVA default reading), margins of foot and every context held; seed 20261227."
kontrola = "Pre-registered v1 gate: four positive plants (foot set by alternating sorted categories of after/hand/page/next_start, eps=0.10) must each give z>=3 and the planted channel must have the top MI; three random-foot negatives must give z<3; power plant eps=0.50. v1 gate FAILED (void). Post-hoc v2 gate (ledger/logs/W2.THEORY.01/prereg_patka_v2.json): planted MI >= 0.5 x max channel MI, power plant eps=0.40; v2 PASSED."
skript = "data/results/2026-12-27_patka_rs_foot/patka_rs_foot.py"
verdikt = "partly"
vysledek = "v1 is void (control gate design flaw: a hand plant also raises MI(page) because page is nested in hand; eps=0.50 is a zero-effect level). In the exploratory v2 gate repair the foot after o is strongly predicted by the unit before o (z=+18.8), hand (z=+15.1) and page (z=+14.1), not by the unit after the foot (z=+1.4), with total S=0.206 bits vs null 0.081+-0.006 (z=+20.4, p=0.0005); the same pattern holds on ZL (z=+20.5) and IT (z=+22.1); under RS_HOOK all 2701 feet become ambiguous r/s."
fakta = ["I692"]
skripty = ["data/results/2026-12-27_patka_rs_foot/patka_rs_foot.py"]
soubory = ["data/results/2026-12-27_patka_rs_foot/patka_rs_foot_run.txt", "data/results/2026-12-27_patka_rs_foot/patka_rs_foot_results.json"]
data_v_gitu = true
```

**Result in one word: partly (exploratory after a void pre-registered control gate).**

## What was asked

Theory `patka_r_s` is in `docs/teorie/teorie.toml` as `nezkouseno` (not tested):
"The foot after `o` (`r` against `s`) carries information." The alphabet page
(`remotefox/remotefox_abeceda.md`) notes that the final sign's foot (stroke `n r m`,
small arc `b s g`) is determined by the sign before it, and that after `o` both
forms stand (`r` 2,185, `s` 409 in EVA); P51 (withdrawn) said that only after `o`
can the foot carry something not fixed by the preceding sign. The transcription
confuses `r` and `s` (canon point 6).

## What was run

- Reading: `box.sources.words()` (default REVA, canonical wheel alphabet). Primary
  universe: hands 1, 2, 3, 33,176 words, 2,701 occurrences of unit `o` directly
  followed by unit `r` (2,371) or `s` (330).
- Five pre-registered context channels: `hand` (3), `page` (188), `before` (unit
  before `o`, or START), `after` (unit after the foot, or END), `next_start`
  (first unit of the next word on the same line/page with separator space or
  comma, else NA).
- Measure: S = sum of the five empirical mutual informations in bits. Null: 2,000
  permutations of the foot labels (seed 20261227), margins held; z = (S - mean)/sd;
  one-sided p = (1 + count(null >= S))/2001.
- Pre-registration: `voynich-ledger/logs/W2.THEORY.01/prereg_patka.json` (v1,
  written before the manuscript was scored) and `prereg_patka_v2.json` (post-hoc
  gate repair, written after v1 output was seen; NOT blind).

Exact command (from `data/`):

```
PYTHONPATH=../scripts uv run --no-sync --project .. python results/2026-12-27_patka_rs_foot/patka_rs_foot.py
```

Output: `patka_rs_foot_run.txt` (sha256 3a7c6c10b7941d76db29fcab9f9d798bb2de9251bb23f7b897a5cb1ff6f4ecaa),
tables: `patka_rs_foot_results.json`.

## Controls (run before the manuscript is scored)

| control | what | result |
|---|---|---|
| plant_hand, eps=0.10 | foot set from hand | S z +135.20; MI(hand) 0.4062, MI(page) 0.4634 -> top channel is page, so v1 FAIL / v2 PASS |
| plant_page, eps=0.10 | foot set from page | S z +83.18; MI(page) 0.6080 -> v1 PASS / v2 PASS |
| plant_before, eps=0.10 | foot set from unit before o | S z +62.04; MI(before) 0.4110 -> v1 PASS / v2 PASS |
| plant_after, eps=0.10 | foot set from unit after foot | S z +71.30; MI(after) 0.2942 -> v1 PASS / v2 PASS |
| plant_next_start, eps=0.10 | foot set from next word start | S z +86.79; MI(next_start) 0.5138 -> v1 PASS / v2 PASS |
| power, plant_after eps=0.00 / 0.25 / 0.35 / 0.40 / 0.45 / 0.50 / 0.75 | z +154.17 / +25.00 / +9.57 / +5.34 / +2.53 / +1.26 / +23.72 | eps=0.50 is a NO-effect level (z +1.26); power at eps=0.40 = YES (z +5.34) |
| negative random feet, seeds 101 / 102 / 103 | Bernoulli(p=0.85) foot | S z -0.13 / -0.95 / -1.15, all under 3 |

**v1 gate (pre-registered): FAIL -> the pre-registered run is void.** The gate asked
for the planted channel to have the largest MI for every plant. A hand plant also
raises MI(page), because every page belongs to one hand (page is nested in hand):
MI(hand) 0.4062 vs MI(page) 0.4634. In addition, v1 declared power at eps=0.50,
which is a zero-effect level (flipping a binary rule with probability 0.5 destroys
the dependence), so power could never pass.

**v2 gate (post-hoc, exploratory): PASS.** It only relaxes the planted-channel
condition to MI(planted) >= 0.5 x max channel MI and moves the power level to
eps=0.40, where the plant gives z +5.34. Because v2 was written after the v1 output
(including the manuscript numbers) was seen, v2 is exploratory, not confirmatory.

## Manuscript result (primary: REVA, hands 1-3, N=2701)

| channel | observed MI (bits) | permutation null (bits) | z | p |
|---|---|---|---|---|
| hand | 0.0082 | 0.0005 +- 0.0005 | +15.06 | 0.0005 |
| page | 0.1285 | 0.0565 +- 0.0051 | +14.10 | 0.0005 |
| before | 0.0428 | 0.0078 +- 0.0019 | +18.82 | 0.0005 |
| after | 0.0088 | 0.0063 +- 0.0017 | +1.43 | 0.0815 |
| next_start | 0.0173 | 0.0098 +- 0.0022 | +3.50 | 0.0040 |
| **TOTAL S** | **0.2057** | **0.0809 +- 0.0061** | **+20.42** | **0.0005** |

**VERDICT v1 (pre-registered): control failed (void).**
**VERDICT v2 (post-hoc gate repair, exploratory): yes** (z >= 3.0 and channels with
p < 0.01 exist). Sensitivities (same code, same null, each without a separate plant
gate run in this script): all hands N=2851 S=0.2297, z=+24.62; ZL hands 1-3 N=2701
S=0.2067, z=+20.52; IT hands 1-3 N=2828 S=0.2059, z=+22.06. All three show the same
pattern: hand, page, before and next_start significant, after not.

## Demonstration on words and positions

- The foot depends on the unit before `o`: `s`-share is 26.1% after `eo`
  (132/505), 14.6% after `alo` (7/48), 11.6% after `cho` (63/544), 9.8% after `sho`
  (16/164), 8.6% after `lo` (10/116), 6.5% at START (`or`/`os` alone, 36/552),
  5.4% after `to` (7/129), 4.9% after `ko` (7/144), 3.1% after `do` (4/129).
- s-share by hand: hand 1 12.2% (177/1450), hand 2 7.1% (44/618), hand 3 17.2%
  (109/633).
- Page s-share varies from 0% (f112r 0/24, f108r 0/15, f99r 0/20) to 60% (f87v
  9/15), 47.4% (f114r 9/19), 42.9% (f93r 9/21) among pages with n >= 15.
- Within a word, the unit after the foot does not predict it (`-or` vs `-os`
  followed by `o`/`y`/`aiin`/`ch` in similar shares; `after` z +1.43, p 0.08).
- Word-final seam: after `-or` the next word starts `ch` 22.4%, `o` 20.8%, `sh`
  12.8%, `aiin` 5.4%, NA 6.6% (n=1959); after `-os` `o` 21.3%, `ch` 15.4%, `aiin`
  11.8%, NA 11.0%, `sh` 9.6% (n=272). This channel is confounded with the already
  known seam of the final sign `r` vs `s` (D15, I672): `-os` ends in `s`, `-or` in
  `r`, so the `next_start` association is not specific evidence about `o`.

## Limits and what would show this was done wrong

- **RS_HOOK:** under `sources.RS_HOOK` all 2,701 occurrences have both `r` and `s`
  readings (0 unambiguous kept), so the result is conditional on the canon
  assumption that `r` and `s` are distinct letters; under RS_HOOK the foot is
  unidentifiable by construction.
- The measure is observable context dependence, not plaintext bits. The `before`
  association can be lexical/stem structure (`eo` stems favour `-os`), not a cipher
  state; the `page` association can be page vocabulary, not a page setting. A
  stratified test (holding the stem / before-unit fixed) is needed to separate
  those.
- The `next_start` effect is confounded with the generic final-sign seam (D15,
  I672; r vs s final). It cannot be attributed to `o` without a matched contrast.
- v2 was not blind: the gate repair was chosen after v1 output was seen. A future
  blind replication with an independent implementation and a fresh seed is needed.
- The test would be shown wrong if an independent code gives a different MI/z on
  the same data, if the permutations leak margins, or if the result disappears when
  the `before` chain is stratified or when words with multiple readings are handled
  differently (58 words in REVA have >1 reading; the canonical first reading is
  used here).

## Related facts checked first

`B1` (k/t, p/f, ckh/cth, ch/sh interchangeable), `B2` (choice between them not
predicted by anything), `P51` (withdrawn), `I79` (hooks of ring 4 of f57v one
shape), `I526` (r/s marks reader test), `D15` / `I672` (seam after `-r` / `-s`),
`I96` / `I680` (k/t with line position and earlier gallows words). No prior fact
tested the `r`/`s` foot after `o` directly.
