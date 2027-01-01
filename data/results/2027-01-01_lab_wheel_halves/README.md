# wheel_halves: is a page written from one half of the drawn wheel, and does `f` against `p` reveal it?

```toml
date = "2027-01-01"
name = "lab_wheel_halves"
family = "astrolab_lab"
what = "The half of the drawn wheel f57v with f at the ninth place of the row (308.55 deg through 0 deg to 135.2 deg) and the half with p (135.2 deg to 308.55 deg) are two sets; a page is written from one of them, B from the half with p, A from the half with f (or at least less from p). Machine imported from para_aperture, the inner disc stands. Cell page-written-from-one-half-of-the-drawn-wheel-f-or-p."
question = "Is a page written from one half of the drawn wheel, and does f against p reveal it (B from the half with p, A from the half with f)?"
measure = "Tilt = (words from the half p - words from the half f) / words; contrast = tilt of B - tilt of A; judged are words without p and f (words with them get a wildcard sign and the rest of the word is judged); pieces of words at most 2 or 3 (items whose centre lies in the half)."
null = "In one pass with the same code: (1) 200 wheels with items dealt matched, (2) 200x rings 1, 3, 4 turned each by its own angle, (3) all 68 diameters (rings turned together), (4) division of quarters 2+3 against 4+1."
control = "A text written only from halves comes back from full strength to a tenth (0 to 1 of 200 for both nulls, boundary 1st to 3rd of 68; at full strength the reader returns the half of all 197 pages, at a tenth 140 to 151), but its nulls are two to ten times narrower than for the book. The strength is therefore given by a signal planted into real text: half of the words of a page from the half by language is seen (+0.25 / +0.18; 1 to 2 of 200), a quarter not (+0.10; 37 to 47 of 200). The link by pages is seen by the machine also at a quarter (B 0 to 1, A 0 to 7 of 200). Halves alternated inside a language give no contrast (28 to 131 of 200)."
script = "data/results/2027-01-01_lab_wheel_halves/machine.py"
verdict = "no"
result = "The theory falls at the threshold written before the run (at least 20 of 200 dealt wheels in ZL and IT): contrast B - A -0.022 for pieces <= 2 and +0.031 for <= 3 (ZL), dealt wheels +0.009 ± 0.099 and +0.016 ± 0.084, 110 and 77 of 200 equally high or higher; the half with p simply writes more (better for all 83 pages of B and 112 of 114 of A) and it does not tell a page by language; the difference between the languages is carried by two inscriptions, qokar and tchor, both in the half with p."
facts = []
scripts = ["data/results/2027-01-01_lab_wheel_halves/machine.py"]
files = ["data/results/2027-01-01_lab_wheel_halves/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_worker/2027-01-01_wheel_halves), author fable_worker, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2027-01-01_lab_para_aperture` (and through it `2027-01-01_lab_held_pair_seam_null`; the chain reaches `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`). Running it needs CP-SAT (`ortools`, not in the project venv) and `PYTHONPATH=scripts` for `box`.

**Cell:** `page-written-from-one-half-of-the-drawn-wheel-f-or-p` - proposed to be excluded (`f66r.54`, starts of paragraphs of `f85r1`; prose A and B in ZL and IT)

**Inscriptions: from the drawing.** The wheel is the drawn f57v (`box.sources.wheel`, pieces from `box.wheel.envelope` over rings 1, 3, 4, machine imported from `para_aperture`); the solver chooses nothing, the inner disc stands. The theory is fable_astrolab's (1 Jan 2027), built and measured by fable_worker. Language A is outside the lab rule "Currier B only"; here it serves only as a counterpart in the contrast.

**Question.** The half with `f` at the ninth place of the row (308.55 deg through 0 deg to 135.2 deg) and the half with `p` (135.2 deg to 308.55 deg) are two sets; a page is written from one, B from the half with `p`, A from the half with `f` (or at least less from `p`). **Place.** `f66r.54`: the half with `p` writes from two pieces 7 words of 8 (`qok` < `qokar` + `eeody` < `oteeody`), from three all 8; the half with `f` 1 and 2 (`okedy` = `oke` < `okees` + `dy` < `dshdy`). Starts of paragraphs of `f85r1`: the half with `p` 3 and 7 of 9 (`pdar` = `p` < `pchchy` + `dar` < `daram`), the half with `f` 0 and 1, and that the only start without `p` (`kchedar` = `k` < `okees` + `ch` < `soefchees` + `edar` < `dkedar`). Whole pages at <= 3 pieces, half `p` against `f`: f66r 256 against 201 of 294, f85r1 295 against 249 of 343, and his reading of pages A: f49v 109 against 82 of 132, f58r 293 against 270 of 373.

**Machine and measure.** A page has a half; a word is 1 to 2/3 pieces of items whose centre lies in the half; the reader returns the half that writes more, reversibility verified on 30,374 (ZL) and 29,853 (IT) words. Tilt = (words from half `p` - words from half `f`) / words; contrast = tilt of B - tilt of A. **The circle the measure avoids:** `p` stands on rings 1, 3, 4 only in `pchchy` and `opaiin`, `f` only in the half with `f`, so a word with `p` is never written by the other half. Therefore words without `p` and `f` are judged; for words with them a wildcard sign is put and the rest of the word is judged. Nulls by the same code in one pass: (1) 200 wheels with items dealt `matched`, (2) 200x rings 1, 3, 4 turned each by its own angle, (3) all 68 diameters (rings turned together), (4) division of quarters 2+3 against 4+1.

| words without `p`/`f`, bench returned | coverage B: `p` / `f` | coverage A: `p` / `f` | contrast | dealt wheels | turned rings | boundary `f`/`p` among diameters |
|---|---|---|---|---|---|---|
| ZL, <= 2 pieces | 0.614 / 0.507 | 0.622 / 0.492 | -0.022 | +0.009 ± 0.099; 110 of 200 | 116 of 200 | 39th of 68 |
| ZL, <= 3 pieces | 0.902 / 0.728 | 0.897 / 0.755 | +0.031 | +0.016 ± 0.084; 77 of 200 | 70 of 200 | 18th of 68 |
| IT, <= 2 pieces | 0.600 / 0.492 | 0.611 / 0.479 | -0.025 | 110 of 200 | 117 of 200 | 41st of 68 |
| IT, <= 3 pieces | 0.901 / 0.725 | 0.897 / 0.750 | +0.030 | 78 of 200 | 71 of 200 | 16th of 68 |

Other axes (ZL, <= 2 / <= 3 pieces; "k of 200" = how many dealt wheels are equally high or higher): all words -0.022 / +0.032 (112, 69); bench kept +0.003 / +0.037 (110, 119); mean of tilts by pages -0.038 / +0.005 (116, 89), by paragraphs (118, 95), by sections (106, 76). Hands do not differ in direction: hand 1 +0.130 / +0.145, hand 2 +0.108 / +0.185, hand 3 +0.107 / +0.161, hand 5 +0.108 / +0.135 (each 39 to 59 of 200). Redrawing (centre of each item by half a place, 20x): contrast -0.047 to -0.022 and +0.013 to +0.031.
- **By pages** (share of `p` among words with `p`/`f` against the tilt of the page, rank correlation): B -0.06 / +0.35 (118 and 118 of 200; IT 116, 124), A +0.02 / +0.14 (122, 39; IT +0.14 / +0.22: 80 and 7). Not in B; in A the transcriptions disagree.
- **Rest of words with `p` against the rest of words with `f`:** B -0.026 / +0.009 (184, 118 of 200), A +0.077 / +0.037 (17, 61; IT 19, 57). No.
- **Reader:** at <= 3 pieces it goes better from the half with `p` for all 83 pages of B and for 112 of 114 pages of A (2 equal). The half with `p` simply writes more; it does not tell a page by language.

**Control.** A text written only from halves comes back from full strength to a tenth (0 to 1 of 200 for both nulls, boundary 1st to 3rd of 68; at full strength the reader returns the half of all 197 pages, at a tenth 140 to 151), but its nulls are two to ten times narrower than for the book. The strength is therefore given by a signal planted into real text: half of the words of a page from the half by language is seen (+0.25 / +0.18; 1 to 2 of 200), a quarter not (+0.10; 37 to 47 of 200). The link by pages is seen by the machine also at a quarter (B 0 to 1, A 0 to 7 of 200). Halves alternated inside a language give no contrast (28 to 131 of 200).

**Reading.** The theory falls at the threshold written before the run (at least 20 of 200 dealt wheels in ZL and IT). The prediction of the head came out except for one thing: even over all words the contrast above the dealt wheels is not there.
- **Why (look `items`, without a null):** the difference between the languages is carried on the wheel by two inscriptions and both lie in the half with `p`, 38 deg apart. Without `qokar` (ring 1, 227 deg) B loses 9.8 % / 17.3 % of words and A 5.8 % / 9.4 %; without `tchor` (ring 3, 189 deg) A loses 11.1 % / 5.3 % and B 2.3 % / 1.2 %. The others are three to ten times weaker (at <= 2 pieces `pchchy` -0.012, `otal` +0.009; at <= 3 `oteeody` +0.004).
- **A crack, not judged:** between them lies the boundary of quarters 3|4 (219.85 deg), where the fourth copy of the row starts. The division of quarters 2+3 against 4+1 gives -0.18 / -0.15 (B on the side of `qokar`, A on the side of `tchor`), but only 14 to 25 of 200 dealt wheels on both sides: two inscriptions fall on opposite sides in almost every second wheel.

**Limits.** Excluded is: at least half of the words of a page from the half by language, and at least a quarter from the half by the share of `p` on the page. A weaker link is not excluded. Null (1) leaves items of an isolated length in place (`oteeody`, `sheky`; `teodar` and `otodal` only swap places), so it is cautious. The half is determined by the centre of the item: `chety`, `dkals` and `daiin` (ring 3, 310 deg) lie within half a place of the boundary. The rest of words with `p`/`f` has no planted control of its own. Ring 2 and the turning disc were not tried (by the assignment).
