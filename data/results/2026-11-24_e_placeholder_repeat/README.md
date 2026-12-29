# 2026-11-24 e_placeholder_repeat

```toml
name = "e_placeholder_repeat"
date = 2026-11-24
what = "Repeat of I380 (S8: a run of `e` as a placeholder for unwritten neighbours in the f57v row) without changing the registration on halves of language A by alternating pages and by hands; and a new registration beforehand for a variant from the place where I380 breaks: `ch` is the spelling of the sign of place 16 and its unwritten right neighbour `172` allows one `e` after `ch`"
question = "Does the f57v row stay among the best rearranged rows on both halves of A separately and by hands? Does the rule \"one `e` after `ch`\", tuned on the odd pages of A, repair the break in B and does it hold on the even pages of A, which it has not seen?"
measure = "As I380: V = share of runs of `e` longer than the limit from unwritten neighbours in the row (16=e, orientation left, sum of sides), p = rank of the f57v row among rearranged rows. Variant `ch`: `ch` is the sign of place 16 (written), a bare `e` is only a run, the limit after `ch` = its right unwritten neighbours (in the f57v row `172`, so 1), the rest as I380."
null = "rearrangement of the 17 places of the row on a circle (the same number of written and unwritten), 5,000 draws (repeat), 2,000 (variant `ch`); place 16 moves together with its rule"
control = "repeat: the same registration (sha c0867ff3…, the same script e_placeholder.py, new header 05:15:00Z), plant 9 of 10, negatives 0 of 10 and 0 of 10; variant `ch`: new registration e_placeholder_ch (sha 01bc4831…, 05:19:40Z) with the prediction recorded after tuning on the odd pages of A and before the run, plant (each run cut to the limit of a secret row with the same rule) p <= 0.01 in 9 of 10, negatives (unplanted text, runs moved within a word) 0 of 10; both passed"
script = "workbench/b0/2026-11-24_znak/e_placeholder.py (unchanged; new text sets only in common.py), workbench/b0/2026-11-24_znak/e_placeholder_ch.py (explore, judge)"
commit = "see git log"
verdict = "I380 holds on both halves of A and by hands (p 0.0018 and 0.0008), but not blind: the hypothesis arose on the whole of A; outside A (B) still weak. The variant `ch` holds on the even pages of A (p 0.001) and in B it improves V from 0.35 to 0.18 and p from 0.10 to 0.019, but it does not go below 0.01: weak. By hands: hand 1 holds (also with the bench read as a bare gallows), hands 2 and 3 not; inside hand 3 A pages hold and B not, so the tie goes with language as the behaviour of the bench, but the reading of the bench does not explain it: two properties of language A, whether one mechanism, open"
result = "repeat, canon 16=e left sum: odd pages of A V 0.110, p 0.0018 (9th of 5,000), corrected 0.006; even V 0.098, p 0.0008 (4th of 5,000), corrected 0.002; hand 1 p 0.0018; other hands of A (hand 3, 2 pages, 167 runs) p 0.0006; 16=c: 0.0016 / 0.0006. Variant `ch` (selected on odd pages: V 0.094, p 0.0025 against I380 0.110, 0.0020): even pages of A V 0.075, p 0.0010; B V 0.176, p 0.019 (I380 0.346, 0.099); his pages V 0.175, p 0.010 (I380 0.288, 0.044)"
facts = ["I380"]
files = ["halves_run.txt", "ch_tune_run.txt", "ch_judge_run.txt", "hands_bench_run.txt", "hand3_b_run.txt", "hand_pages_run.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree znak_1124), 24 Nov 2026"
```

**Question.** The wheel agent after the write-up of I380 (24 Nov 2026): I380 is the first positive tie of the order of the row to the text, but the hypothesis arose on language A and the registration was corrected when the numbers of the manuscript were already visible. Before anything is built on it, the same registration is to repeat it on data that she has not seen.

**Result.**

- **Repeat without change** (`halves_run.txt`). The sha of the registration is the same (c0867ff3). The f57v row is among the rearranged rows:

  | set | rank of 5,000 | p | corrected p |
  |---|---|---|---|
  | odd pages of A (57 pages, 1,374 runs) | 9th | 0.0018 | 0.006 |
  | even pages of A (57 pages, 1,353 runs) | 4th | 0.0008 | 0.002 |
  | hand 1 | | 0.0018 | |
  | rest of A (hand 3, 2 pages, 167 runs) | | 0.0006 | |

  V is on both halves 0.10 to 0.11, so the prediction V = 0 does not hold even here. **It is not blind:** the heretic devised the hypothesis (the row, the unwritten signs, the orientation left) on the whole of A. The halves show that the tie does not stand on a few pages, not that she predicted unseen data. The unseen data is B and there I380 stays weak (p 0.099).
- **Variant `ch` as a new registration** (`ch_tune_run.txt`, `ch_judge_run.txt`).
  - *Tuning*, only on the odd pages of A:

    | variant | V | p |
    |---|---|---|
    | I380 | 0.110 | 0.0020 |
    | "`ch` = place 16, right neighbour after `ch`" | 0.094 | 0.0025 |
    | "`ch` = place 16, left" | 0.138 | 0.0070 |
    | "`ch` and `sh` = place 16" | 0.080 | 0.0030 |

    The variant stated beforehand with only `ch` was selected. In A the rule lowers V, but so does the null with it, so the rank of the row does not improve.
  - *Judgement*: on the even pages of A (the tuning had not seen them) p 0.0010, V 0.075. In B V 0.176, p 0.019; the prediction was V 0.20 to 0.25 and p 0.02 to 0.10, so V came out better than expected and p at the lower edge. His pages p 0.010.
  - It is not blind in B: the rule arose from the break `ch_d` + `e` in B.

**What to do with `ch`.** The reading "`ch` is the written sign of place 16 and one `e` may stand after it (neighbour `172`)" removes the most frequent break in B and spoils nothing in A. B, however, does not get below 0.01: `sh_d` + `e` (748) and `t_d` + `ee` (258) remain. It is a repair of one break, not language B.

**Against the reservation in I380** (`2026-11-24_bench_choice`, `bench_row`: "`ch` as the spelling of place 16 did not come out, corrected p 0.27 to 0.39, it holds in the opposite orientation to the other signs"): it is not a contradiction, a different thing is measured.
- Here the orientation is fixed and mixed (left for all signs, after `ch` the right neighbour), selected beforehand on the odd pages of A, and p is a rank without correction.
- With a uniform orientation (`ch` = place 16, left) it comes out worse here too than I380 (odd pages p 0.0070 against 0.0020).
- So the rule holds only as an exception in the opposite orientation, exactly as the reservation says. The corrected p for such an exception would have to count also the choice of side for one sign, and that is not here.

Next to try `sh` with its own place (in A on odd pages it gave 0.080 / 0.0030; in B it is the second break) as a new registration with tuning on one half of B and judgement on the other.

## By hands, with the bench by hand (addendum)

The same registration (sha c0867ff3, `e_placeholder.py` unchanged). The bench is read as it behaves in the hand (`2026-11-24_bench_choice`, Addendum 2): hand 1 `cXh` = bare gallows `X` (axis `X e`, because on the right `e` is absorbed by all hands), hands 2 and 3 `cXh` = `e X e`. The canon rows are from `../2026-11-24_e_placeholder/e_placeholder_run.txt` (the same registration).

| hand | canon: p (V) | bench by hand: p (V) | rank of 5,000 (bench) |
|---|---|---|---|
| 1 (only A) | 0.0020 (0.103) | `X` 0.0014 (0.101); `Xe` 0.0010 (0.093) | 7th; 5th |
| 2 (B) | 0.19 (0.374) | `eXe` 0.10 (0.325) | 507th |
| 3 whole | 0.047 (0.320) | `eXe` 0.026 (0.291) | 132nd |
| 3, pages of A (2 pages, 167 runs) | 0.0006 (0.120) | – | 3rd |
| 3, pages of B | 0.053 (0.327) | `eXe` 0.023 (0.298) | 117th |

The check passed in all three runs (plant 9 of 10, negatives 0 of 10).

**Sample** (`hand_pages_run.txt`). Pages selected beforehand: in each hand the page with the most words of paragraph text (ZL); hand 1 `f101r` (227 words), hand 2 `f76r` (561 words). Limit by the f57v row (16=e, left, sum of sides).
- `f101r`: 105 runs counted, 9 over the limit (0.086), with the bench `X` also 9. Breaks: `ch`/`sh` + `ee` + `o` (`ycheeo`, `sheeol` f101r.4, `sheeor` f101r.6, `olcheeol` f101r.10; limit 1 from `172`), `oleeey` (`l` + `eee` + `y`, limit 2), `chees` (limit 0). These fit: `yteol` (`t` + `e` + `o`, limit 2), `qkeey` (limit 4), `cheey` (limit 2).
- `f76r`: 247 runs counted, 106 over the limit (0.429), with the bench `e X e` 115 of 312 (0.369). Breaks almost only `ch`/`sh` + `e` + `d` (86 + 9): `dshedy`, `shedy` (f76r.2), `chedy` (f76r.3). These fit: `qokeey`, `qokeed`, `okedy`, `qotedy`, `otedy`.
- The difference is made by `-edy` after `ch`/`sh`. Hand 1 hardly writes it, hand 2 writes it all the time. The bench changes nothing in this, because the break is at `ch`/`sh`, not at the gallows.

**One thing, or two?** Both properties go with the language, not with the hand: even inside hand 3 I380 holds on the pages of A (p 0.0006) and not on the pages of B (0.053), just as the bench behaves there according to the language. But one does not explain the other. Reading the bench by hand does not create the tie in hand 1 (canon 0.0020, `X` 0.0014) and does not complete it in hands 2 and 3 (0.10 and 0.026). The break in B lies on `ch`/`sh` + `e` + `d`, not at the bench.

**Verdict:** two properties of language A that go together (in A `e` is governed by neighbours in the row and the bench stands without `e` on the left; in B neither). One does not explain the other, so whether it is one mechanism (a different way of writing `e` in A) is open. Limit: pages of A outside hand 1 are only two (167 runs, 25 benches without power).

**Axes decided by the subagent (not him):**
- halves by alternating pages in the ZL order (odd = the 1st, 3rd, … page of A);
- "other hands of A" = hand 3 (two pages);
- variant `ch` only with `ch` (without `sh`), orientation left except the side after `ch`;
- `e` in it is not a sign of the row;
- 2,000 draws of the null for the new registration.

**Limits:**
- The repeat on A cannot be blind, because the hypothesis arose on the whole of A.
- The variant `ch` in B is not blind, because it arose from the breaks of B. It is blind only on the even pages of A, where the rule changes almost nothing.
- Without a declared power (rule on the rank), so "weak" in B is not "no".
- `ch_tune_run.txt` was printed by the script before a single change of the listing text (the label "scored runs" → "runs"; the numbers are all runs).

**Files:** (in this folder; scripts in `workbench/b0/2026-11-24_znak/`) `halves_run.txt` (repeat of I380 on halves and hands of A), `ch_tune_run.txt` (tuning on the odd pages of A), `ch_judge_run.txt` (new registration, judgement on the even pages of A and in B), `hands_bench_run.txt` (hands 1 to 3 with the bench by hand), `hand3_b_run.txt` (B pages of hand 3), `hand_pages_run.txt` (sample f101r and f76r).
