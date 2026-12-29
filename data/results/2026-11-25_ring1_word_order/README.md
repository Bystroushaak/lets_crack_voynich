# 2026-11-25 ring1_word_order

```toml
name = "ring1_word_order"
date = 2026-11-25
what = "Gate before building the procedure \"letter = step along ring 1\": do the beginnings of consecutive words of a line stand on neighbouring items of ring 1 of wheel f57v?"
question = "Among pairs of consecutive words of a line of f66r that move on ring 1, are there more steps of 1 or 2 items than on a wheel with the same items elsewhere?"
measure = "For each word, the set of ring 1 items with which it shares a beginning of at least 2 units (axes: at least 1, at least 3, longest common beginning; a word without an item is skipped / breaks the chain). For a pair of consecutive words of a line, the smallest circular step in items between the sets, signed. Step 0 (the same item) separately. Value = share of steps 1 or 2 among steps of at least 1."
null = "With the same code: N1 the wheel dealt as `matched` (`box.wheel.dealt_items`), 500 draws; N2 the items of ring 1 in random order, 500 draws; N3 words shuffled within the line, 200 draws. The verdict rests only on N1 and N2. N1 and N2 both keep the word sets, and so every step 0."
control = "`box.control`, registration before measuring the manuscript (sha256 of the rule in the output `walk_run.txt`). Planted texts of the shape of f66r, 20 of each: P1 the finger walks along ring 1 by a step of −2 to +2 items per word, word = beginning of an item (2 to 4 units) + ending of an item of ring 4; P2 the finger jumps randomly; the walk only in half, a third and a fifth of the words. PASSED: P1 found in 20 of 20, P2 in 0 of 20. Sensitivity threshold: walk in half of the words 18 of 20, in a third 6 of 20, in a fifth 3 of 20."
script = "workbench/b0/2026-11-25_poradi/order_common.py (measure, nulls, planted text), order_walk.py (registration, check, manuscript, axes, steps, lines), order_break.py (post hoc view of the break), test_order_common.py"
commit = "see git log"
verdict = "No (check passed): word starts do not walk along ring 1. The \"no\" reaches walking at half the words; walking at a third of the words and a weaker measure it does not see."
result = "f66r: 0.225 (16 steps of 1 or 2 out of 71 pairs that move; 27 pairs stand on the same item), N1 0.160 ± 0.090 (p 0.279), N2 0.172 ± 0.097 (p 0.331), N3 0.222 (p 0.458). With the direction 7, against the direction 9. Planted walk P1 0.64 to 0.86. Other pages: f80r 0.119, f85r1 0.152, f85r2 0.053, f58r 0.045, f49v 0.000 (only 2 pairs), none above the mean of both nulls. Ring 3 on f66r: 0.206 (N1 0.175, p 0.257; N2 0.220, p 0.545)."
facts = ["I404"]
files = ["walk_run.txt", "break_run.txt"]
data_in_git = true
filled = "builder (worktree poradi_1125), 25 Nov 2026"
```

**Where this comes from.** RemoteFox, 25 Nov 2026 (chat of the wheel agent): "maybe you have some specific output words, so from qokar you copy qo or qok sometimes more times, because you don't jump randomly along circle 1." The idea that the scribe walked along neighbouring items and that a letter of the plaintext was a step is a hypothesis of the wheel agent, not his. All the axes below are choices of the agents.

**Result:** Ne. On f66r the share of short steps is 0.225 against 0.160 (N1, p 0.279) and 0.172 (N2, p 0.331); the planted walk gives 0.64 to 0.86 and the check passed. None of the five other pages is above the mean of both nulls.

## Text and sources

- f66r: paper transcription (`box.sources.f66r.lines("paper")`), 32 lines of text, 287 words; column and margin not included.
- f85r1, f58r, f49v: his reading (`remotefox/cteni`). **f80r and f85r2 have no reading of his in `box.sources`** (the template is not filled in), they are measured on ZL.
- Readings in the wheel alphabet according to the canon (`ch`, `sh` signs of the wheel), every reading of a word counts.

## Check and manuscript (`walk_run.txt`)

Main variant: common beginning of at least 2 units, a word without an item is skipped.

| text | value | moves / stays | N1 (p) | N2 (p) | N3 (p) | with / against the direction |
|---|---|---|---|---|---|---|
| P1 walk (20 texts, median) | 0.767 | 101 / 47 | 0.229 (0.002) | 0.217 (0.002) | 0.640 (0.005) | 38 / 36.5 |
| P2 jumps | 0.161 | 141 / 9 | 0.199 (0.853) | 0.208 (0.883) | 0.169 (0.535) | 10.5 / 10.5 |
| walk in half of the words | 0.400 | 128 / 25 | 0.205 (0.002) | 0.210 (0.002) | 0.256 (0.005) | |
| walk in a third of the words | 0.300 | 134 / 19 | 0.194 (0.017) | 0.199 (0.021) | 0.208 (0.005) | |
| walk in a fifth of the words | 0.241 | 134 / 13.5 | 0.195 (0.165) | 0.206 (0.222) | 0.186 (0.020) | |
| **f66r** | **0.225** | 71 / 27 | 0.160 (0.279) | 0.172 (0.331) | 0.222 (0.458) | 7 / 9 |
| f80r (ZL) | 0.119 | 135 / 54 | 0.139 (0.599) | 0.168 (0.667) | 0.152 (0.975) | 6 / 10 |
| f85r1 | 0.152 | 92 / 24 | 0.174 (0.601) | 0.188 (0.663) | 0.147 (0.443) | 9 / 5 |
| f85r2 (ZL) | 0.053 | 19 / 7 | 0.096 (0.665) | 0.137 (0.778) | 0.041 (0.662) | 0 / 1 |
| f58r | 0.045 | 88 / 16 | 0.183 (0.972) | 0.187 (0.988) | 0.065 (0.905) | 2 / 2 |
| f49v | 0.000 | 2 / 2 | 0.112 (1.000) | 0.117 (1.000) | 0.000 (1.000) | 0 / 0 |

**What N3 does not distinguish.** Shuffling the words within a line leaves the same words in the line. The planted walk gives 0.640 on it (almost as much as the unshuffled one, 0.767), because the finger stays close within a line. N3 therefore does not distinguish a walk from a line whose words simply begin alike; that is why the verdict rests only on N1 and N2.

The output of `box.control` ends with the word `weak`: a box without a declared strength gives no "no". The gate written into the registration (no when f66r does not come out and the check passes; it reaches only as far as the weak walk shown by the planted texts) gives NE.

### Axes on f66r (no verdict)

| ring, set, gap | value | moves / stays | N1 (p) | N2 (p) |
|---|---|---|---|---|
| 1, at least 1, skip | 0.673 | 153 / 46 | 0.595 (0.172) | 0.618 (0.212) |
| 1, at least 1, break | 0.669 | 121 / 40 | 0.596 (0.184) | 0.618 (0.234) |
| 1, at least 2, skip (main) | 0.225 | 71 / 27 | 0.160 (0.279) | 0.172 (0.331) |
| 1, at least 2, break | 0.275 | 40 / 16 | 0.179 (0.220) | 0.180 (0.240) |
| 1, at least 3, skip | 0.714 | 14 / 12 | 0.241 (0.186) | 0.217 (0.152) |
| 1, at least 3, break | 0.857 | 7 / 6 | 0.265 (0.130) | 0.245 (0.112) |
| 1, longest, skip | 0.276 | 156 / 43 | 0.272 (0.473) | 0.289 (0.611) |
| 1, longest, break | 0.298 | 124 / 37 | 0.288 (0.437) | 0.302 (0.509) |
| 3, at least 2, skip | 0.206 | 68 / 16 | 0.175 (0.257) | 0.220 (0.545) |

No axis under p 0.1. "At least 3" has a high value on 14 and 7 pairs; it is the same triple of items as below.

### Steps on f66r (main variant)

| step | −3 | −2 | −1 | 0 | +1 | +2 | +3 | further |
|---|---|---|---|---|---|---|---|---|
| f66r | 0 | 0 | 9 | 27 | 7 | 0 | 0 | 55 |
| N1 (mean) | 2.0 | 2.1 | 3.3 | 27 | 3.4 | 2.5 | 2.1 | 55.6 |
| N2 (mean) | 2.3 | 2.8 | 3.2 | 27 | 3.2 | 3.0 | 2.4 | 54.1 |
| planted walk (one text) | 3 | 13 | 20 | 41 | 37 | 8 | 4 | 25 |

### What a walk does not look like: two lines

```
f66r.54
  qokeeody  -> 39:qokar                                  -> start
  qokeody   -> 39:qokar                                  -> 0
  qokeody   -> 39:qokar                                  -> 0
  qokar     -> 39:qokar                                  -> 0
  sheky     -> 49:sher                                   -> +10
  qokeeody  -> 39:qokar                                  -> −10
  okedy     -> 5:okees 12:okey 37:okeey 40:okal 41:okal  -> +1
  kodary    -> bez položky
f66r.55
  ykeeody   -> bez položky
  choekeey  -> bez položky
  okeody    -> 5:okees 12:okey 37:okeey 40:okal 41:okal  -> start
  chekeody  -> bez položky
  qokeey    -> 39:qokar                                  -> −1
  dyky      -> 46:dydas                                  -> +7
  chctho    -> bez položky
  rotaiin   -> bez položky
```

The scribe stays on `qokar`, jumps ten items to `sher` and comes back. The planted walk for comparison: `yts ytyar … otv` (21:`yty` → +4 to `otey`), `daiirk … sar ddy` (24:`daiir` → −5 → +1).

## Where it breaks (`break_run.txt`, after looking, without registration and without a planted text)

- **All 16 short steps are inside one triple of neighbours**: `daram` (38), `qokar` (39), `okal` (40). Eleven of them are `qok…` next to `ok…`, five concern `dar…`. There is no step of 2 on f66r (the nulls expect 4.6 to 5.8 of them).
- **There are few beginnings.** 130 of 287 words have a ring 1 item; 44 stand on `qokar`, 32 on `sher`, 16 on `ok…`. The other pages are the same (`qokar` 109 of 232 on f80r), only f58r stands most on `otey` and `oty`.
- The window of five neighbouring items touched by the most words is not above the dealt wheel on any page (f66r 65 of 130, N1 63.8, p 0.375; the others p 0.46 to 0.90). So the beginnings do not sit in any one section of the ring more than chance gives.

> ?? Builder's hypothesis (not his): the finger on ring 1 does not move with the letter. It stays, and what changes is the number of units copied (`qo` / `qok`, as his sentence says) and which of the neighbouring items `daram` | `qokar` | `okal` is read. The letter would then be carried by the count and the choice within the triple, not by a step. Test: words standing on the same item one after another (27 pairs) would have to differ in the number of units copied more often than words dealt between lines; and the 157 words without a ring 1 item would have to have the same triple of neighbours on ring 3.

**Limits:**
- Only 130 of 287 words of f66r have a ring 1 item (at least 2 units), so the gate stands on 98 pairs, of which 71 move; f49v has 4 pairs and says nothing.
- Sensitivity: the measure sees a walk in half of the words (18 of 20), not in a third (6 of 20). A weaker walk is not refuted by this test.
- The planted text is clean (no scribe errors) and its words have an item more often than the manuscript.
- N1 leaves items with a special mark in place and moves only between places with the same number of signs; N2 is a free order. Both give the same.
- Distance is counted in items including the one-sign marks of ring 1.
- f80r and f85r2 are ZL, not his reading.
- The view of the break is post hoc; the hypothesis from it is not measured.

**Files:** `walk_run.txt` (registration, check, manuscript, axes, steps, lines), `break_run.txt` (post hoc break).
