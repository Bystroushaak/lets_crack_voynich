# right_tails: is the drawn wheel laid out for a reader of the ends of items, and does the text know it?

```toml
date = "2027-01-01"
name = "lab_right_tails"
family = "astrolab_lab"
what = "The machine is DialCount of the run dial_count taken by import, one variant written before the run (x written, rank, mixed/right): the best program of the hand (knife of disc 3, knife of disc 4) on the drawn wheel f57v, the end of the item under the standing mark read from the right. Cell tail-of-the-inner-item-under-a-standing-mark-read-from-the-right."
question = "Theory 7 of fable_astrolab (not RemoteFox's): the inscriptions of rings 3 and 4 stand so that the end of the item under a standing mark tells where the disc stood. In dial_count the drawing read more words than all 20 dealt wheels (103 against 72 to 99). Is that so on 500 new wheels and with foreign texts?"
measure = "Words of the clean prose (637) and of the rest of B (ZL, IT) read by the best program on each wheel; (A) positions of the dial with an end that no other position gives (no text); (B) calibration: the lead of the drawing (its count divided by the mean of 500 wheels) for Voynich and for 20 foreign texts written by the same machine on other dealt wheels."
null = "500 new wheels matched; 200 with rings 3 and 4 turned against the dial; 200 with items dealt among rings 1, 3, 4 onto places of the same length; 200 with items dealt regardless of length; 200 matched with the nearer item in a gap; 100 redrawings of the drawing by half a place. Thresholds T1 (at most 2 %), T2, T3 decided before the run."
control = "A text written on the drawn wheel is read whole by the drawing (637 against 213 to 552, none of the 500 wheels); planted into a quarter of the words 155 to 212 against 92 to 194 (0, 0, 0, 0, 4 and 1 wheel of 500 equally high)."
script = "data/results/2027-01-01_lab_right_tails/machine.py"
verdict = "no"
result = "The crack from dial_count was a chance of picking from 20 wheels and four variants: on 500 new wheels 8 to 9 of a hundred are as high as the drawing (47 of 500 on the clean pages, 38 ZL, 39 IT), the rule nearer item in a gap reverses the lead (179, 188, 177 of 200), threshold T1 does not hold, T2 does not hold (57 of 500), T3 does not hold (15 of 20); what is left of the lead (16 to 19 %) is carried by one knife and short pieces (o of vo, aiin of daiin, ar and dar of dkedar), not by the ends of long items."
facts = []
scripts = ["data/results/2027-01-01_lab_right_tails/machine.py"]
files = ["data/results/2027-01-01_lab_right_tails/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_worker/2027-01-01_right_tails), author fable_worker, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2027-01-01_lab_dial_count` (and through it `2026-12-31_lab_dial_table` and `2026-12-30_lab_wheel_residue`; the chain reaches `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`). Running it needs CP-SAT (`ortools`, not in the project venv) and `PYTHONPATH=scripts` for `box`.

**Cell:** `tail-of-the-inner-item-under-a-standing-mark-read-from-the-right` - proposed to be excluded (`f85r1.29`, `f66r.51`, `f66r.54`, `f85r1.3`)

**Inscriptions: from the drawing.** The inscriptions, angles and marks of f57v are constants from `box.wheel`; the machine is `DialCount` of the run `dial_count` taken by import, one variant written before the run ("x written, rank, mixed/right"). Since the last machine: 0 measurements.

**Question.** Theory 7 of fable_astrolab (not RemoteFox's): the inscriptions of rings 3 and 4 stand so that the end of an item under a standing mark tells where the disc stood. In `dial_count` the drawing read more words than all 20 dealt wheels (103 against 72 to 99). Here it is judged on 500 new wheels and with foreign texts.

**Detail on the wheel.** The best program of the hand: the knife of disc 3 is `x` of the second copy of the row (r2:22) over ring 3, the knife of disc 4 is `169v` (r2:26) over ring 4. `f66r.51`, `f66r.54` and `f85r1.3` it does not write at all (`okal` by three readings, `saiin` by two). From `f85r1.29` it writes six words of thirteen: `aiin` = the last 1 of `daiin` (the dial of disc 3 on `y`), `ol` = `o` of the mark item `vo` (on `t`) + `l` of a one-sign item of ring 4 (on `x`), `or` = `o` of `vo` + `r`, `s`, `okar` = `o` of `vo` + `k` + `ar` of `dkedar` (on `o`), `otar` the same with `t`. These are words spelled by one sign, not ends of long items.

| null (same code, best program on each wheel) | clean pages (637) | rest of B ZL | rest of B IT |
|---|---|---|---|
| drawing | 103 | 3,646 | 3,349 |
| `matched`, 500 new wheels (equally high) | 67 to 123, mean 89.1 (47) | 2,300 to 4,670 (38) | 2,102 to 4,314 (39) |
| rings 3 and 4 turned against the dial, 200 | 81 to 131 (46) | (47) | (53) |
| items dealt among rings 1, 3, 4 onto places of the same length, 200 | 59 to 142 (42) | (38) | (46) |
| items dealt regardless of length, 200 | 59 to 124 (5) | (1) | (2) |
| `matched`, a line in a gap takes the nearer item, 200 | drawing 65; 52 to 117 (179) | 2,102 (188) | 2,014 (177) |
| drawing redrawn by half a place of the row, 100 | 71 to 129, mean 95.5 | 2,391 to 4,033 | 2,151 to 3,741 |

**(A) without text.** The position of the dial with an end that no other position gives (both discs, best knife): drawing 47, `matched` 39 to 50 (57 of 500 equally high), turned 42 to 53 (101 of 200). Letters with an end of their own: 24 of 24 has the drawing and 208 of 500 wheels. Heads from the left: 46 against 40 to 54 (277 of 500). The only place where the drawing stands out is the mean over all knives (35.5; 2 of 500), equally for heads from the left (35.2; 6 of 500) and not against the turned rings (50 and 19 of 200): it is a matter of the order of items against dealing, not of ends.

**(B) calibration.** The lead of the drawing (its count divided by the mean of 500 wheels): Voynich 1.156 / 1.188 / 1.185 (from +1.4 to +1.6). On 20 foreign texts written by the same machine on other dealt wheels the drawing has a lead of 0.892 to 1.267, median 1.066; Voynich is above 15 of 20. A text written on the drawn wheel is read whole by the drawing (637 against 213 to 552, none of 500 wheels), planted into a quarter of the words 155 to 212 against 92 to 194 (0, 0, 0, 0, 4 and 1 wheel of 500 equally high).

**Reading.**
- The crack from `dial_count` was a chance of picking from 20 wheels and four variants: on 500 new wheels 8 to 9 of a hundred are as high as the drawing, and the rule "nearer item in a gap" reverses the lead. Threshold T1 (at most 2 %) does not hold, T2 does not hold (57 of 500), T3 does not hold (15 of 20).
- What is left of the lead (16 to 19 %) is carried by one knife (`x` r2:22 on disc 3; without it 91 and 3,094, that is the mean of the dealt) and short pieces: `o` of `vo` (without it 91 / 3,090 / 2,784), `aiin` of `daiin` (91 / 3,114 / 2,839), `ar` and `dar` of `dkedar`. Items named after looking (`lkeeol`, `tedar`, `teodar`, `deeodal`, `chety`) do not carry it: without all five 101 / 3,740 / 3,462 and the same lead.
- The drawing reads also foreign texts 7 % above the mean of the dealt wheels (I295 in small); the Voynich text does not lie above that scale.

**Limits.** One variant, one knife per disc, a word at most 3 steps. I set threshold T4 strict (above every foreign text of the same share): at a quarter it is met by 4 of 6 planted texts, but against wheels `matched` all 12 are seen (at most 4 of 500). A machine that would write a tenth of the words was not measured here. ZL and IT are two transcriptions of the same pages. `matched` leaves `oteeody`, `yf` and the mark items (also `vo`) standing, on ring 4 it may swap only `teodar` with `otodal`, `aiin` with `sheky`, `ar` with `as` and the one-sign items.
