# 2026-10-31 neighbour_swap_steps

```toml
name = "neighbour_swap_steps"
date = 2026-10-31
family = ""
what = "Swaps between similar neighbours in a line as steps along the row of the wheel (RemoteFox 31 Oct: \"after a word with t a word with k\")"
question = "Are pairs of similar neighbouring words the same piece of plaintext under a wheel that turned between the words? Then the swaps of units between them sit on fixed steps along the row of seventeen (t ↔ k = step 4); otherwise (Timm & Schinner) it is a copy of the neighbouring word with a variation unrelated to the row."
measure = "Neighbours within a line (without the first and last word, within one part of the line), similar = Levenshtein on wheel-alphabet units ≤ 1 for words of 3–4 units, ≤ 2 from 5, all readings per occurrence; swap x → y = shift place(y) − place(x) mod 17 (r = 4, f/p = 9, q s i n and the a family off the row). Decided by the coherence κ = share of the most frequent shift on the row of f57v minus its mean over 200 shuffled rows, z of κ against the null (a). Alongside: distribution of shifts, H, excess after the shift, share of pairs with 2+ swaps with the same shift, t → k."
null = "(a) similar ordered pairs of the same page that are not neighbours, both words inside the line, seam of the second word held (the word before it ends with the same unit as the first), drawn per page in the number of neighbouring pairs of that page, 200 draws; (b) box.control.seam_shuffle (seam and page held), 40 draws; alongside the controller's swap of inner words within a line."
control = "Plant on manuscript words shuffled by seam_shuffle per page, in 1.2 % of inner neighbouring places the second word is the first word again with 1 swap (from 5 units half with 2) and scribe errors 4 % per unit. POS: swaps of +4 along the row, the most frequent shift 4 must come out and z of κ ≥ 2; NEG: swap for a unit drawn from the text frequencies (Timm), z of κ < 2. Prediction written in the printout before the measurement."
script = "scripts/analysis/slovo/neighbour_swap_steps.py"
scripts = ["scripts/analysis/slovo/neighbour_swap_steps.py", "data/results/2026-10-31_neighbour_swap_steps/salts.py"]
commit = "0a6cfd27"
verdict = "no"
result = "no: swaps between similar neighbours do not sit on a fixed step along the row of the wheel. Rerun 16 Dec 2026 (today's readings, row and canon; seam of null (a) inside one part of the line): the coherence along the row is LOWER for neighbours than for non-neighbouring similar pairs of the same page. Today's canon κ 0.045 against 0.079, z −2.61 (salts −2.88 to −2.31; ZL −2.59); alphabet of 31 Oct κ 0.029 against 0.048, z −2.38 (salts −2.11 to −1.78; rs_hook −2.20, ZL −2.43); published on 31 Oct z −2.12. t → k 71 against 89.0 in the null (a). The check passes (POS z of κ +14.48 and +10.80, NEG −0.37 and −2.91), but quarter strength gives only +2.72 and +2.96 (published +4.91). Similar neighbours 1,899 against 1,608 after shuffling the page (z +9.9) and 1,849 after shuffling within a line (z +1.7): similarity is a matter of the line, not of neighbourhood."
facts = ["I249"]
files = ["neighbour_swap_steps_run.txt", "neighbour_swap_steps_rs_hook_run.txt", "neighbour_swap_steps_bench_unit_run.txt", "neighbour_swap_steps_zl_run.txt", "neighbour_swap_steps_salts.txt", "rerun_2026-12-16_canon_run.txt", "rerun_2026-12-16_canon31_run.txt", "rerun_2026-12-16_rs_hook_run.txt", "rerun_2026-12-16_bench_unit_run.txt", "rerun_2026-12-16_zl_run.txt", "rerun_2026-12-16_zl_today_run.txt", "rerun_2026-12-16_canon_salts.txt", "rerun_2026-12-16_canon31_salts.txt", "rerun_2026-12-16_before_pr6_canon_run.txt", "rerun_2026-12-16_before_pr6_canon31_run.txt", "rerun_2026-12-16_before_pr6_rs_hook_run.txt", "rerun_2026-12-16_before_pr6_bench_unit_run.txt", "rerun_2026-12-16_before_pr6_zl_run.txt", "rerun_2026-12-16_before_pr6_zl_today_run.txt", "rerun_2026-12-16_before_pr6_canon_salts.txt", "rerun_2026-12-16_before_pr6_canon31_salts.txt"]
data_in_git = true
filled = "by hand (agent sousede, 31 Oct 2026 22:16; rerun 16 Dec 2026)"
```

**Rerun, 16 Dec 2026: the verdict "no" stands, the numbers moved.** The whole published series was run again on the repository of 16 Dec 2026. Four things changed since 31 Oct, and only the last one is a correction of this analysis:

1. **The row of the wheel** (2 Nov 2026): the twelfth place, read doubtfully before, is read `s`. Swaps with `s` now have a shift; before they were off the row.
2. **His readings** (31 Oct to 9 Nov 2026): f85r1 is read by him, f58r.24 and f66r.68 are read anew. The paragraph text has 35,050 words, not 35,052.
3. **The canon** (7 and 9 Nov 2026): `ch` and `sh` are signs of the wheel and a bench gallows is one sign as written. The alphabet published here as "canon" is today the named profile `sh_bench+ch_bench+bench=split`; today's canon finds the same 1,255 similar pairs as the row published as `bench=unit`, and today the two profiles give identical numbers.
4. **Null (a)** (16 Dec 2026, external pull request 6, commit `0a6cfd27`): the seam of the second word was taken from the word before it even when a drawing stood between them. The word before must now lie in the same part of the line, as the neighbour pairs always required.

To tell the correction from the rest, every run was made twice on the same data: with the script as it stood before the pull request and with the corrected one. The published column is the printout of 31 Oct.

z of κ of the manuscript (deciding number; "no" below 2):

| reading | published 31 Oct | today, before the correction | today, corrected | κ neighbours / null (a), corrected | t → k (null a) | similar neighbours |
|---|---|---|---|---|---|---|
| canon of today | — | −2.64 | **−2.61** | 0.045 / 0.079 | 58 (76.7) | 1,255 |
| alphabet of 31 Oct (published as canon) | −2.12 | −2.34 | **−2.38** | 0.029 / 0.048 | 71 (89.0) | 1,899 |
| alphabet of 31 Oct + rs_hook | −2.03 | −2.20 | **−2.20** | 0.029 / 0.048 | 71 (89.2) | 1,903 |
| bench=unit of 31 Oct | −2.61 | −2.64 | **−2.61** | 0.045 / 0.079 | 58 (76.7) | 1,255 |
| ZL everywhere, alphabet of 31 Oct | −2.17 | −2.39 | **−2.43** | 0.029 / 0.048 | 71 (89.3) | 1,902 |
| ZL everywhere, canon of today | — | −2.61 | **−2.59** | 0.045 / 0.079 | 58 (76.8) | 1,255 |

The check, z of κ (POS must give shift 4 and 2 or more, NEG under 2):

| | published 31 Oct | today, before the correction | today, corrected |
|---|---|---|---|
| alphabet of 31 Oct: POS | +11.39 (204 pairs) | +10.91 (209 pairs) | **+10.80**, shift 4 (share 0.277 against 0.164) |
| alphabet of 31 Oct: POS quarter strength | +4.91 (46 pairs) | +3.10 | **+2.96** |
| alphabet of 31 Oct: NEG | −1.93 (209 pairs) | −2.86 | **−2.91** |
| canon of today: POS | +14.82 (203 pairs, as bench=unit) | +14.91 (204 pairs) | **+14.48**, shift 4 (share 0.461 against 0.226) |
| canon of today: POS quarter strength | +2.77 (44 pairs, as bench=unit) | +2.68 | **+2.72** |
| canon of today: NEG | −0.31 (207 pairs, as bench=unit) | −0.30 (209 pairs) | **−0.37** |

Salts 1 to 5, lowest to highest z of κ:

| | published 31 Oct | today, before the correction | today, corrected |
|---|---|---|---|
| alphabet of 31 Oct: manuscript | −2.05 to −1.41 | −2.16 to −1.57 | **−2.11 to −1.78** |
| alphabet of 31 Oct: POS | +10.52 to +12.98 | +10.57 to +12.70 | **+10.20 to +12.63** |
| alphabet of 31 Oct: NEG | −3.11 to −1.53 | −3.21 to −1.49 | **−3.05 to −1.41** |
| canon of today: manuscript | — | −2.89 to −2.24 | **−2.88 to −2.31** |
| canon of today: POS | — | +15.78 to +19.74 | **+15.22 to +20.13** |
| canon of today: NEG | — | −2.60 to +0.56 | **−2.72 to +0.40** |

What this says. The correction of null (a) alone moves z of κ of the manuscript by at most 0.04 in the registered draw (−2.34 to −2.38) and never across a threshold; the larger moves from the published numbers come from the row, the readings and the canon. In every reading and every salt the manuscript stays below zero, POS gives shift 4 far above 2 and NEG stays under 2, so by the rule fixed on 31 Oct the verdict is "no" as before. One published claim does not survive: the quarter-strength plant no longer reaches +4.9, it gives +2.7 to +3.1. A wheel effect a quarter as strong as the controller's rough excess (about 45 pairs in the book) would now be read as "weak", not as "holds". The numbers below are those of the corrected run in the alphabet of 31 Oct, to stay comparable with the tables as published; where today's canon differs it is said.

Counts of the draws removed by the correction were not taken here. Files of the rerun: `rerun_2026-12-16_*_run.txt` (`canon`, `canon31` = alphabet of 31 Oct, `rs_hook`, `bench_unit`, `zl`, `zl_today` = ZL under today's canon), `rerun_2026-12-16_*_salts.txt`, and the same with `before_pr6_` for the script before the correction. The printouts of 31 Oct are kept unchanged. Commands, from `data/` with `PYTHONPATH=../scripts`:

```bash
A="sh_bench+ch_bench+bench=split"
python3 ../scripts/analysis/slovo/neighbour_swap_steps.py > rerun_2026-12-16_canon_run.txt
python3 ../scripts/analysis/slovo/neighbour_swap_steps.py --alphabet "$A" > rerun_2026-12-16_canon31_run.txt
python3 ../scripts/analysis/slovo/neighbour_swap_steps.py --alphabet "$A+rs_hook" > rerun_2026-12-16_rs_hook_run.txt
python3 ../scripts/analysis/slovo/neighbour_swap_steps.py --alphabet "sh_bench+ch_bench" > rerun_2026-12-16_bench_unit_run.txt
python3 ../scripts/analysis/slovo/neighbour_swap_steps.py --transcription zl --alphabet "$A" > rerun_2026-12-16_zl_run.txt
python3 ../scripts/analysis/slovo/neighbour_swap_steps.py --transcription zl > rerun_2026-12-16_zl_today_run.txt
python3 results/2026-10-31_neighbour_swap_steps/salts.py > rerun_2026-12-16_canon_salts.txt
python3 results/2026-10-31_neighbour_swap_steps/salts.py --alphabet "$A" > rerun_2026-12-16_canon31_salts.txt
```

For the runs before the correction, take the script from `git show 00682bc9:scripts/analysis/slovo/neighbour_swap_steps.py`, run that file in place of the script and pass it to `salts.py --script`.

**Question.** RemoteFox 31 Oct (f58r.23–24, f85r1.8): "it seems to me that after a word with "t" a word with "k" often follows, like ala otar okar, chotar okeal, qokalchar otal, oteoos okeal, otalor cheoekar"; "when there is some word like ala otchedy then after it comes qokchdy, like instead of t there is simply k, the word in another shape, but strangely similar". The controller's interpretation, which he confirmed: are similar neighbours the same piece of plaintext under a wheel turned between the words? Then the swaps of units between them sit on fixed steps along the row (places 1–17, `o` = 1, `l d r k t` = 2, 3, 4, 7, 11, `t` ↔ `k` = step 4). Alternative Timm & Schinner: a copy of the neighbouring word with a variation unrelated to the row.

**Text source.** `box.sources.using("remotefox", …)`, paragraph text (207 pages, 35,050 words in the rerun, 35,052 on 31 Oct): his reading on f49v, f58r, f66r and since the rerun f85r1, elsewhere ZL through the canon, all readings per occurrence (the pair of readings with the smallest distance). The alphabet of the tables below is the canon of 31 Oct (`sh_bench+ch_bench+bench=split`). Alongside `rs_hook`, `bench=unit` (bench as a unit, closest to EVA; the canon since 9 Nov) and ZL everywhere.

**Measure.** Neighbouring pairs within a line (edge words out, words in one part of the line). Similar = Levenshtein on wheel-alphabet units ≤ 1 when the shorter word has 3–4 units, ≤ 2 from 5; distance 0 under some pair of readings = the same word. From the alignment, swaps x → y, shift = place(y) − place(x) mod 17. Places from `box.sources.wheel.row()`: `o` 1, `l` 2, `d` 3, `r` 4, `v` 5, `x` 6, `k` 7, `m` 8, `f`/`p` 9 (one place, canon point 5), `t` 11, `y` 15, `e` 16. **Place 12 was read doubtfully as `r` on 31 Oct (`r?`, `r` took its certain place 4); since 2 Nov it is read `s`, so `s` has place 12 in the rerun.** Swaps of `r` are a minority among the swaps on the row (`r → l` 28). `q i n` and the `a` family are off the row (330 swaps out of 1,581; on 31 Oct, with `s` off the row too, 504 out of 1,582), they have no shift. **Decided by the coherence κ:** a fixed step puts *different* pairs of letters on one shift, and only a real row can do that. One pair of letters that is swapped often (`t → k` of the dictionary, `x → e` of the scribe's variation) is concentrated on every row and κ subtracts it. κ = share of the most frequent shift on the row of f57v minus its mean over 200 rows with shuffled places, z of κ = neighbours against draws of the null (a).

**Null.** (a) similar ordered pairs of the same page that are not neighbours: both words inside the line, seam of the second word held (the word before it ends with the same unit as the first). It holds the page, the vocabulary, the similarity and the seam, it takes the order. Drawn per page in the number of neighbouring pairs of that page, 200 draws. (b) `box.control.seam_shuffle` (words with the same first and last unit swapped within a page: seam and page held), 40 draws; alongside the controller's null, inner words of the line shuffled (edges in place, seam not).

**Check** (prediction in the printout before the manuscript). The plant stands on manuscript words shuffled by `seam_shuffle` per page (neighbourhood gone, dictionary and seam remain). In 1.2 % of inner neighbouring places the second word is the first word again with one swap (from 5 units half with two), then scribe errors 4 % per unit (half a wrong unit, half a dropped one). 1.2 % ≈ the controller's rough excess (~230 pairs in the book), so the strength the phenomenon would have if it were entirely from the turns of the wheel.

| | prediction | result (registered draw) | salts 1–5 |
|---|---|---|---|
| POS (+4 along the row, 209 pairs) | most frequent shift 4, z ≥ 4 | shift 4 (share 0.277 against 0.164), z of κ +10.80 | +10.20 to +12.63 |
| POS quarter strength (46 pairs, printout only) | — | z of κ +2.96 | — |
| NEG (random swaps, 209 pairs) | z < 2 | z of κ −2.91 | −3.05 to −1.41 |
| manuscript | z < 2, "no" | z of κ −2.38 | −2.11 to −1.78 |

Numbers of the rerun of 16 Dec 2026; as published on 31 Oct: POS +11.39 (204 pairs, salts +10.52 to +12.98), quarter strength +4.91, NEG −1.93 (salts −3.11 to −1.53), manuscript −2.12 (salts −2.05 to −1.41).

**The check first failed and the tool changed (also recorded in the printout, "Changes after a look").** The first deciding number was "the largest excess of one shift over the null (a) against the largest in the draws of the null" (z of the step). The registered NEG draw passed (1.0 to 1.4), but in salts 1–5 it did not pass even once (z +2.15 to +8.37). Random swaps weighted by unit frequencies pile up on a few pairs of letters (`o → y`, `l → e`) and every change in *which* letters are swapped comes out as an excess of some shift. So the measure did not measure a fixed step. It was replaced by κ with a permuted row; similarity, nulls and plants stayed. The manuscript had been measured with the old measure by then (z of the step +2.61 at shift 11, not 4; in the rerun, with `s` on the row, +0.37 at shift 0). The second prediction for κ is written before the κ run. The verdict rule (z of κ ≥ 4 holds, 2 to 4 weak, < 2 no = the 2σ margin of the battery) was also set only after a look.

**Result: ne.** Swaps between similar neighbours do not sit on a fixed step along the row of the wheel, in any reading:

| reading | similar neighbours | seam_shuffle | in the line | κ neighbours | κ null (a) | z of κ | t → k (null a) |
|---|---|---|---|---|---|---|---|
| canon of 31 Oct | 1,899 | 1,608 (z +9.9) | 1,849 (z +1.7) | 0.029 | 0.048 | −2.38 | 71 (89.0) |
| rs_hook | 1,903 | 1,614 (z +9.9) | 1,854 (z +1.6) | 0.029 | 0.048 | −2.20 | 71 (89.2) |
| bench=unit = canon of today | 1,255 | 1,025 (z +8.4) | 1,172 (z +3.3) | 0.045 | 0.079 | −2.61 | 58 (76.7) |
| ZL everywhere | 1,902 | 1,612 (z +10.5) | 1,853 (z +1.7) | 0.029 | 0.048 | −2.43 | 71 (89.3) |
| ZL everywhere, canon of today | 1,255 | 1,024 (z +8.8) | 1,174 (z +3.2) | 0.045 | 0.079 | −2.59 | 58 (76.8) |

Rerun of 16 Dec 2026. As published on 31 Oct, z of κ was −2.12, −2.03, −2.61 and −2.17 in the first four rows (κ 0.028 against 0.046 in the first).

- Neighbours are *less* coherent along the row than non-neighbouring similar pairs of the same page (z of κ −1.8 to −2.9 over readings and salts). Entropy of the shifts 3.76 against 3.69 bits in the null (a), the most frequent shift 4 has 0.156 against 0.177. Pairs with two or more swaps on the row have all shifts equal in 0.056 (232 pairs) against 0.090 in the null (a), while POS gives 0.190. Under today's canon only 39 pairs have two or more swaps on the row and this side number does not separate (0.205 against 0.193; POS 0.500); it never decided.
- There are more similar neighbours than after shuffling the page (z +10), but only a little more than after shuffling within the line (z +1.7; in `bench=unit`, closest to EVA, z +3.3, as the controller's rough number). Word similarity is a matter of the line, not of neighbourhood. On the wheel this means that the setting is held rather by the line than by a step between words (hypothesis).
- `t → k` is 71 among neighbours, below the null (a) (89.0) and at the level of shuffling within the line (67.8). The opposite direction `k → t` is 84 against 59.1 (post hoc, untested). That fits I96 (`k` before `t` in a line), not "after t comes k".
- RemoteFox's examples from f58r (`eeot[ar] oke[al]`, `oteeos oke[al]`, `qok[al]ee[ar] ot[al]`, `ot[al]or eeeoek[ar]`) differ by 3 or more units in the wheel alphabet, so by the measure they are not similar neighbours. It is his first observation, "a word with t, after it a word with k", which the controller roughly measured below the null (z −2.1). In f85r1.8, `qoteedy` and `qokeedy` stand every other word (`qoteedy opeesd qokeedy`), not side by side.

**Most frequent swaps between similar neighbours** (wheel alphabet: `ee` = `ch`, bench with the sign `tee` / `kee` / `see`, the `a` family in square brackets as one sign; places on the row; neighbours against the null (a)):

| swap | places | shift | neighbours | null (a) | manuscript words |
|---|---|---|---|---|---|
| `k → t` | 7 → 11 | 4 | 84 | 59.1 | `okeeoy oteeol` (f1r.8), `keeoy teeey` (f5r.2), `eekeey seeteey` (f11v.2) |
| `e → k` | 16 → 7 | 8 | 82 | 100.3 | `eeey keey` (f1r.26), `eeol keol` (f2v.6), `eey key` (f4v.14) |
| `t → k` | 11 → 7 | 13 | 71 | 89.0 | `dyteey ykeey` (f14v.3), `eetol eekor` (f17v.13) |
| `o → e` | 1 → 16 | 15 | 65 | 57.6 | `seeol seees` (f3v.3), `deeol deees` (f7v.4) |
| `k → e` | 7 → 16 | 9 | 59 | 67.0 | `kesey eesey` (f8r.20), `okeol teeol` (f17v.16) |
| `e → o` | 16 → 1 | 2 | 58 | 70.4 | `oteey oteos` (f1r.4), `eeeor qoeor` (f3r.19) |
| `e → d` | 16 → 3 | 4 | 56 | 83.2 | `teeey teeody` (f21r.9), `eeey deey` (f31r.11) |
| `d → e` | 3 → 16 | 13 | 48 | 103.1 | `dykeey eekeey` (f7v.3), `ytedy eteey` (f41r.4) |
| `o → l` | 1 → 2 | 1 | 33 | 25.4 | `qokeedy olkeedy` (f75r.39), `qokedy lkedy` (f76r.5) |

No shift stands above the null (a) on different pairs of letters. In the rerun the only one at |z| ≥ 2 above it is shift 0, the four swaps between `f` and `p` (4 against 1.6); shift 1 (`o → l` 33 against 25.4) and shift 11 are at +1.8 and +2.0 (on 31 Oct +2.7 and +3.2). Below the null: shift 13 (`d → e`, `t → k`), 7 (`s → l` 4 against 21.6, new with `s` on the row) and 5 (`t → e` 28 against 47.9). His pages: f58r 11 similar neighbouring pairs (shifts 7, 14, 11, 5, each once), f66r 20, f49v 2. On a single page this is below the resolution limit.

**Limits.**
- The measure sees only pairs that differ by 1–2 units. A turn that shifts *every* unit on the row does not produce a similar word and this test is blind to it. The plant assumes that the wheel moves 1–2 units between the words (added by the agent, axis).
- One fixed step for the whole book. A step that changes by page or by pair is caught only by the share of equal shifts within a pair (0.055 against 0.080, no), on 163 pairs. A step per page was not measured separately.
- The similarity (1 / 2 edits by length), the certain place of `r` = 4, `f`/`p` one place, one optimal alignment (diagonal from the end) and the pair of readings with the smallest distance are choices of the agent (axes). The `a` family, `q`, `i`, `n` are off the row and their swaps (330; with `s`, off the row until 2 Nov, 504) have no shift.
- The plant stands on manuscript words (realistic vocabulary and seam), not on plaintext under the wheel. Its strength is the controller's rough excess; at quarter strength (about 45 pairs in the book) the rerun gives z of κ +2.7 to +3.0, which the rule would call weak, so the measure resolves an effect somewhere between a quarter of that strength and the whole of it (published on 31 Oct: +4.9 at quarter strength).
- The deciding number and the verdict rule were set only after a look at the manuscript (section Check); the old measure would have given "weak" at shift 11, not at 4.
- Only neighbours directly side by side. Pairs every other word (`qoteedy … qokeedy`, f85r1.8) are in the null (a), not in the measure.
- Related to I213 (`neighbour_wheel_steps`, 26 Oct, check failed): there swaps as adjacent and opposite items of the wheel against a shuffled wheel, here the shift along the row against a shuffled row and non-neighbours of the same page.

**Files of the rerun (16 Dec 2026):** [canon of today](rerun_2026-12-16_canon_run.txt), [alphabet of 31 Oct](rerun_2026-12-16_canon31_run.txt), [rs_hook](rerun_2026-12-16_rs_hook_run.txt), [bench=unit](rerun_2026-12-16_bench_unit_run.txt), [ZL](rerun_2026-12-16_zl_run.txt), [ZL under today's canon](rerun_2026-12-16_zl_today_run.txt), salts under [today's canon](rerun_2026-12-16_canon_salts.txt) and the [alphabet of 31 Oct](rerun_2026-12-16_canon31_salts.txt); the same eight with `before_pr6_` in the name are the script before the correction; [salts.py](salts.py) writes the salts.

**Files of 31 Oct (unchanged):** [neighbour_swap_steps_run.txt](neighbour_swap_steps_run.txt) (canon, registered draw), [neighbour_swap_steps_rs_hook_run.txt](neighbour_swap_steps_rs_hook_run.txt), [neighbour_swap_steps_bench_unit_run.txt](neighbour_swap_steps_bench_unit_run.txt), [neighbour_swap_steps_zl_run.txt](neighbour_swap_steps_zl_run.txt), [neighbour_swap_steps_salts.txt](neighbour_swap_steps_salts.txt) (salts 1–5, old and new measure). Locally 50 s and ~320 MB per run.
