# 2026-11-07 thread_point

```toml
name = "thread_point"
date = 2026-11-07
what = "The point of the thread in a sign of the row as a choice of the scribe for each letter (item 10 of the thread of the wheel; RemoteFox 7 Nov via Fable: \"I agree that it's not any inaccuracy\", \"yeah, the VM should be extended\"). The scribe lays the thread on the start, the middle or the end of the arc of a row sign (signs 1.5–6.9°, median 2.6°, places 5.3° apart). The VM can do it generally: short programs `steps.Wheel(points=…)`, a piece between the threads with `any` and with points, a ring chosen per piece `ring_span_book`, layer 1 `build_tables(row_points=…)`, Program 0 `Options(point=…)` as CHOOSE per letter or the state of a word or section. Step 0 on f66r and f58r, three sieves, the null of the dealt wheel."
question = "Does the wheel with the thread point as a choice of the scribe write the words of f58r and f66r without filler (coverage ≥ 0.95) so that a reader with the same wheel reads them unambiguously? Does the point carry text (babble `qokeeody` / `qokeody` as a trace of the choice), or does it only add freedom?"
measure = "Three sieves, his reading, the best setting per paragraph (the one that writes the most words), without a gap rule: coverage (words that the program writes: `reading.Coverage.paths`, for a piece between the threads the chain `spans.chain_paths`); readings per written word (different sequences of letters that a reader with the key and the setting gets: `Coverage.readings`, `spans.chain_readings`), the median and the share of words with a single reading; the shape of the plant (Latin by the program, `sieves.py`: words of the book, bigrams, `q` at the start, starts, ends, babble) against the manuscript and the null `kllmt`. Always with the point at the middle (today) and with three points. In addition by paragraphs how many words one point writes alone and how many only a mix of points in a word, and f66r l. 4 word by word."
null = "the dealt wheel (`box.wheel.angle_rings.dealt`): the items of rings 1, 3, 4 dealt among the arcs of the items, signs evenly in the arc, without runs of marks; the same programs with the same points, the same code; 10 draws for all programs, for a ring chosen per piece 30"
control = "gate: with the point at the middle all books, tables of layer 1, worlds of VM2 and Program 0 agree bit by bit with the code before the point (`thread_point_gate.py`, 24 of 24 fingerprints); round trip: Program 0 reads a plant written by points per word with a choice of the point 0.768 of the letters, with only the middle 0.424, shuffled 0.556, with the point as the state of a word 0.841; a plant of a piece between the threads with copies has the true letters among the readings at 100 % / 90 % of the words (`any` × 3 points / q1 × 3 points), dealt atoms the reader reads only from 0.55 / 0.35 (tests `tests/bruteforcers/test_short_programs_points.py`); the known answer with the point at the middle fits exactly: one ring r1 0.077 / 0.131, r3 0.108 / 0.174, r4 0.049 / 0.131 (Fable's `any_spans.py`), 10a `any+find3+opposite+thread1+sign` 0.969 / 0.938; a ring per piece see Limits"
script = "scripts/bruteforcers/short_programs/thread_point.py (`known`, `measure`, `null`, `structure`); gate scripts/bruteforcers/short_programs/thread_point_gate.py; components steps.py, spans.py, reading.py, sieves.py, box/wheel/angle_rings.py (dealt), box/wheel/geometry_vm.py, vm2/views.py, vm2/program0.py"
commit = "b049d8cf"
verdict = "no"
result = "With the thread point as a choice of the scribe the coverage rises (a ring chosen per piece with `any`, f66r 0.502 → 0.774, f58r 0.517 → 0.724), but the dealt wheel with the same points catches up most of it (30 draws 0.676 ± 0.033 and 0.664 ± 0.029, z 3.0 and 2.1), the readings per word increase (median 10–11, a single reading 4–6 % of the words) and the point does not hold across a paragraph. Line 4 of f66r with full freedom falls apart into one glyph per letter (a substitution with homophones). As a rule no."
facts = ["I291"]
files = ["known_run.txt", "thread_point_run.txt", "null_run.txt", "null_rings_run.txt", "structure_run.txt", "fable_rings_rerun.txt", "gate_before.json", "gate_after.json", "gate_after_middle.json"]
data_in_git = true
```

**Operation.** At each letter the scribe lays the thread into a row sign at one of three points: the first cell of the arc of the sign, its middle, the last cell. The point is a choice like the quadrant at `any`: the codebook has the choices quadrant × points, a jump to another quadrant keeps the point. For a piece between the threads the state of the reader is a copy of the thread (letter × quadrant × point), the piece of a letter runs from its thread to the thread of the next letter. A ring chosen per piece: the piece of a letter from ring 1, 3 or 4 by the choice of the scribe (rule `free`), one ring per word (`word`) or per paragraph (`section`).

**Coverage with a null** (f66r / f58r; the null the dealt wheel with the same points; a ring per piece 30 draws, the others 10):

| program | point | wheel | dealt wheel, mean ± sd | max of the null | z |
|---|---|---|---|---|---|
| a ring per piece `any`, tail item | middle | 0.502 / 0.517 | 0.449 ± 0.029 / 0.461 ± 0.024 | 0.526 / 0.515 | 1.8 / 2.3 |
| a ring per piece `any`, tail item | three | 0.774 / 0.724 | 0.676 ± 0.033 / 0.664 ± 0.029 | 0.742 / 0.718 | 3.0 / 2.1 |
| a ring per piece `any`, tail one | three | 0.794 / 0.743 | 0.690 ± 0.033 / 0.673 ± 0.030 | 0.756 / 0.745 | 3.2 / 2.3 |
| `q1+next2+above+thread3+sign` | middle | 0.652 / 0.649 | 0.398 ± 0.078 / 0.390 ± 0.054 | 0.491 / 0.458 | 3.3 / 4.8 |
| `q1+next2+above+thread3+sign` | three | 0.746 / 0.732 | 0.686 ± 0.058 / 0.693 ± 0.049 | 0.774 / 0.799 | 1.0 / 0.8 |
| `any+find3+opposite+thread1+sign` | three | 0.976 / 0.962 | 0.819 ± 0.047 / 0.824 ± 0.031 | 0.885 / 0.877 | 3.3 / 4.5 |

On f58r with three points and the tail one, one draw of 30 equals the wheel. With a fixed quadrant the points give the dealt wheel more (0.40 → 0.69) than the real one (0.65 → 0.74): it is freedom. A piece from one ring is 0.05–0.19 and lies at the null.

**Readings per written word** (median / share of words with a single reading, f66r; f58r in `thread_point_run.txt`):

| program | middle | three points |
|---|---|---|
| a ring per piece `any`, tail item | 4 / 0.174 | 10 / 0.059 |
| `q1+next2+above+thread3+sign` | 1 / 0.636 | 12 / 0.042 |
| `any+find3+opposite+thread1+sign` | 24 / 0.004 | 24 / 0.011 |

On f58r a ring per piece with three points has a median of 11 (tail item) and 13 (tail one), a single reading 0.037 and 0.054.

**The shape of the plant** (f66r / f58r; a ring per piece with three points, tail item):

| | words of the book | bigrams | starts | ends | babble |
|---|---|---|---|---|---|
| manuscript | 0.808 / 1.0 | 0.998 / 0.998 | 0.749 / 0.689 | 0.92 / 0.855 | 0.042 / 0.043 |
| null `kllmt` | 0.038 / 0.061 | 0.679 / 0.674 | 0.288 / 0.29 | 0.319 / 0.32 | 0.003 / 0.003 |
| a ring per piece, item | 0.597 / 0.618 | 0.905 / 0.902 | 0.339 / 0.358 | 0.696 / 0.702 | 0.102 / 0.108 |
| a ring per piece, one | 0.636 / 0.634 | 0.733 / 0.726 | 0.351 / 0.306 | 0.339 / 0.353 | 0.435 / 0.458 |

The programs `sign` have the shape `kllmt` and the points do not change it (words of the book 0.03–0.08).

**Does the point hold across a paragraph?** A ring per piece `any`, tail item, three points: of the written words (222 / 270) one point alone writes under the best setting of the paragraph 112 / 115 / 89 (f66r: start / middle / end) and 144 / 157 / 155 (f58r), only a mix of points inside a word 59 / 59. One point fixed for the whole paragraph (with its own best setting) writes 147 / 194 words, so 0.512 / 0.520, almost like the middle alone (0.502 / 0.517). The gain thus comes entirely from the point jumping between words and inside a word. For q1 it is the same: 102 / 184 words are written only by a mix of points.

**f66r l. 4** (`qokeeody qokeody qokeody qokar`, a ring per piece, three points, the best setting of the paragraph): the first path writes one glyph per letter, `qokeeody` = q (place 51, start, r1), o (52, end, r1), k (53, start, r1), e e (r3), o (r4), d (r1), y (r3); `qokeody` the same without one `e`; `qokar` whole from r1 by glyphs; paths 140 / 118 / 118 / 140. The pair `qokeeody` / `qokeody` differs by an extra letter, not by the point.

**Limits:** two outputs of a piece between the threads (`arc_item`, `arc_one`), a thread from the row straight to a ring (`threadK`), three codebooks 10a; only three points (the end cells and the middle of the arc), not continuous; reading counted under the best setting of the paragraph, without a language model (a reader with the key); a ring per piece is measured only by the number of paths (`chain_paths`), a reading program of VM2 for a book with more rings does not yet exist; the dealt wheel null has no runs of marks, so the output `run` in it is an item. **A difference against Fable's `any_spans_rings.py`:** two different threads between which no sign center lies on the ring `span_book` does not write (one sign is copied only by a doubled letter on the same thread, 6 Nov), Fable copies one sign; with the point at the middle a ring per piece is therefore 0.502 / 0.517 against Fable's 0.509 / 0.528 (with Fable's rule exactly 0.509 / 0.528, `fable_rings_rerun.txt` is Fable's script over the same code); as an axis of `span_book` not now. The results are over the reading with `ch` and `sh` as signs of the wheel (T139).

**Files:** `known_run.txt` (the known answer, the point at the middle), `thread_point_run.txt` (three sieves, both modes of the point, the manuscript and `kllmt`), `null_run.txt` (the dealt wheel, 10 draws, all programs), `null_rings_run.txt` (draws 10–29 for a ring per piece, the field `values`), `structure_run.txt` (points by paragraphs, f66r l. 4), `fable_rings_rerun.txt` (Fable's ring per piece over the same code), `gate_before.json`, `gate_after.json`, `gate_after_middle.json` (gate).
