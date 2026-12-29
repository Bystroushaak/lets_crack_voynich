# 2026-11-24 reader_table

```toml
name = "reader_table"
date = 2026-11-24
what = "Reader: finds a piece of a word on rings 1, 3, 4 and reads along the ray the sign of the row under it (the input alphabet that the text does not write); table word → decompositions → places of the piece → signs of the row for f66r and his three other pages, what the setting of a line would have to say (quadrant, half, ring, turn of a disc), a stream of signs from unambiguous pieces and the battery"
question = "Does a piece of a word have a single place on the wheel, or is it made unambiguous by one piece of information per line (quadrant, half f/p, ring, turn of disc 34 or of two discs), and is that information related to the sign of the f66r column? Does a word carry one letter (one unambiguous piece) and is the frame spelling?"
measure = "Words with a single reading on the row and the bits that a line lacks (sum of log2 of the number of sequences of signs of the row over words); for a setting the best value per line; for a turn 68 stops (68 × 68 for two turns); for H1 the conditional entropy of the frame and the battery on a stream of signs."
null = "Wheel dealt `matched` (`box.wheel.dealt_items.dealt_rings`, an item to the place of an item with the same number of signs, marks stand), by the same code and with the same freedom (100 draws for A and C, 20 for the turn on f66r, 10 to 20 on the other pages); words of a page dealt among lines (20 draws); the sign of the column dealt among lines (10,000 permutations); for the frame the piece, the previous ending and the position dealt among words (200 draws); battery with the null `dealt`."
control = "planted Latin: the literal procedure (item above a sign of the row → piece) is NOT read back even by the writer (it is not injective); the writer `clean` (a piece that in a quadrant reads only its own sign) is read back entirely (238/238, 263/265, 169/170 words) and the test of the column finds the planted tie (p < 0.0001); turn: the check has no power (see Result); H1: a planted letter = a piece of one place in a random frame is read back from 0.87 to 0.93 and the battery reads it as Latin (A z 4.6 to 6.1, C z 3.5 to 6.8)"
script = "workbench/b0/2026-11-24_ctenar/reader_table.py (table, settings, read, control), reader_turns.py (lines, pages, control; H2), reader_frame.py (frame, stream; H1)"
commit = "see git log"
verdict = "no: on f66r and its pages 3 to 15 % of words are read uniquely; no single piece of information per line (quadrant, half, ring, ring + quadrant, turn `12|34`, `12|3|4`, `1|2|34`) reads a line and nothing is above the wheel `matched`; with the column nothing; one unique piece has only 20 to 38 % of words, the frame given by it is not, and the battery does not read the stream of signs. The literal procedure \"letter → sign of the row → item above it → piece\" is not simple even for the writer."
result = "f66r: one reading 32 / 19 / 18 words (reader mid / head / tail); a piece with more places under the same sign 0.00 (dealt 0.002 to 0.005); a line lacks a median of 33.6 / 37.4 / 16.9 bits; the best turn takes off ~1 bit per line, sum 992.7 against dealt 965.2 to 1,022.9; H(frame | piece) 1.82 against 1.92 to 2.24 with a dealt piece; battery on the manuscript C z −2.5 to 0.8"
facts = ["I377", "I378", "I379"]
files = ["*_run.txt", "f66r_reader_table.tsv"]
data_in_git = true
filled = "subagent of the wheel agent (worktree ctenar_1124), 24 Nov 2026"
```

**Question.** RemoteFox on 24 Nov 2026 (wheel agent's chat, verbatim): "when decrypting, the reader must perform the reverse operation and it _must_ be clear what to pick / map / do on the wheel and where. and it's simply not clear to me from that text"; "the input letter must enter either on 2 or 4. more likely on 2. the signs that are there and that the book does not write are very interesting; an input alphabet that is erased from the text of the book and is never taken."

The reasoning of the wheel agent (not his words): the reader has only the written word and the sign of the column. It finds a piece on ring 1, 3 or 4 and reads along the ray the sign of the row (ring 2), that is a letter in the input alphabet. For that to work, a piece must have a single place, or it must be made unambiguous by the setting of the line (the work of the f66r column). H1 and H2 are hypotheses of the subagent from the anomalies of the first part, assigned by the wheel agent.

**Line numbers:** loci of his reading of f66r, `f66r.50` = the first line of text, `f66r.54` = line 5 (I290). Assignment of the signs of the column: by order (`f66r.50` `y`, `.51` `o` … `.81` `d`) and geometrically (`box.sources.f66r.column`, the nearest line on the scan); both carried.

**Result.**

- **The literal procedure is not injective even for the writer.** The writer "letter → sign of the row → item above it → piece" gives on one ring and in one quadrant of 17 letters only 6 to 12 different pieces when copying the whole item, 10 to 17 when copying the head, and 9 to 17 when copying the end. The reader's anchor at the writer's own place returns the true place of the row for 178 of 204 (head) and for 109 of 204 (whole item). The planted text of such a writer is not read back even with the true ring and quadrant: correct 59 / 94 / 58 words of 271 / 271 / 173. For the reader to read, the writer must take a piece that is unambiguous under its sign (`clean`), and that is an extra step of selection. Some letters have no such piece in the given quadrant (38 to 197 lost letters) (`control_run.txt`).
- **A. Table** (`f66r_reader_table.tsv`, `table_run.txt`): f66r has 289 words and 18 are outside the wheel, all with a bench (`cthdy`, `chckhy`, `chcpheor`…).
  - One reading: 32 / 19 / 18 words (mid / head / tail).
  - A piece with a single place (about a third of the occurrences):
    - `qok` / `qo` / `q` (r1 `qokar`) → `l` q4;
    - `eeody` / `eody` (r4 `oteeody`) → `169v` q4;
    - `ky` (r4 `sheky`) → `x` q4;
    - `or` (r3 `tchor`) → `170` q3;
    - `ched` (r3 `chedaiin`) → `170` q2;
    - for the reader head `dy` (r1 `dydas`) → `s` q4, 74 occurrences.
  - A piece with more places NEVER lies twice under the same sign of the row (0.00). For a dealt wheel it is 0.002 to 0.005 (mean over 100 draws), so it is geometry (51 / 31 / 36 items against 68 places of the row), not a design of the wheel.
  - Mainly short pieces are ambiguous. `o` has 23 places under 13 signs, `d` 20 places under 14 signs, `che` stands under `170` q2 (`chedaiin`) and under `o` q3 (`chety`).
  - Other pages: one reading 3 to 15 % of words (f49v, f58r, f85r1).
- **B. A setting by one piece of information** (`settings_run.txt`): a line lacks in the median 33.6 / 37.4 / 16.9 bits. Without losing a word a quadrant is admissible in 14 / 1 / 0 lines of 32 and ring + quadrant in 7 / 0 / 0; no one reads a whole line. With the sign of the column: p 0.25 to 0.99, by order and geometrically. Lines with the same sign share the best half f/p less than at random (0.48 against 0.61 with signs dealt among lines).
- **C. What the reader reads** (`read_run.txt`): `f66r.54` (mid) is entirely in q4.
  - `qokeeody` = `qok` → `l` + `eeody` → `169v`; `qokar` → `d`; `sheky` → `v`.
  - The sequence is thus `l 169v | l 169v | l 169v | d | v | l 169v`. It repeats because the word repeats.
  - `f66r.55` and `.56` are almost entirely ambiguous (`ykeeody` 432 sequences), except `dsheol` = `dsh` → `e` q2 + `eol` → `172` q1.
  - Kinds of signs, entropy, special signs, repetitions and steps along the row are against a dealt wheel all |z| ≤ 2.0 (18 numbers).
- **H2: the turn of a disc as the setting of a line** (`turns_*_run.txt`). The result is structural: a piece with a single place reads unambiguously at every turn, only a different letter. So the measure of ambiguity recognises a turn only by the pieces whose places lie on two discs and fall under one sign at it. In `12|34` there are 7 to 10 such pieces (mid: `fch`, `de`, `of`, `ol`, `otey`, `tey`, `dk`, `ody`, `as`), each at only 1 to 7 stops, and a dealt wheel has as many (6 to 14 in two draws). The ambiguous pieces (`o`, `d`, `y`, `l`, `che`) have more places on ONE disc and a turn does not unify those.
  - The check therefore has no power. A writer with a secret turn finds a piece with places on two discs unified exactly at it only for 3 to 22 words of ~270. The secret turn is the best itself in 0 to 1 of 32 lines. Without that condition (pieces of one place) the secret turn is among the best in 26 to 32 lines, but never alone.
  - Manuscript, `12|34`: the best turn takes ~1 bit off a line. The sum of the best bits is 992.7 (mid), for a dealt wheel the mean 1,002.3 and a range of draws 965.2 to 1,022.9; words shuffled among lines 989.7 to 996.7. The same in `12|3|4` and `1|2|34` and on f49v, f58r, f85r1.
  - The "best" turn is mostly one for the whole page (55 for mid, 12 for head, 29 for tail), so it is a property of the wheel, not of a line. The difference to the next stop is 0.0 to 2.2 bits.
  - With the column (absolute position and change from the previous line, by order and geometrically) p is 0.05 to 1.00. The single p 0.046 (head, `12|3|4`, change, by order) is among 36 tests.
  - Lines with a special sign (`f66r.58` 169, `.59` x, `.71` 172, `.72` x, `.74` 195, `.79` x) have neither a jump nor another change.
  - The one small pattern: words of their own line share the best turn a little more than shuffled words. Words with one reading (mid, `12|34`) are 42 against 38 to 41, the sum of bits of f58r mid 1,490.6 against 1,490.7 to 1,503.0. It is 0.2 to 0.4 bit per line and it is explained by the similarity of words in a line, not by the turn.
- **H1: one piece carries a letter, the frame is spelling** (`frame_h1_run.txt`, `stream_*_run.txt`).
  - (a) An unambiguous piece with content is had only by 215 of 1,084 / 290 of 1,066 / 260 of 683 read words of his four pages. Most words have none (mid 626) or have more (mid 173).
  - The frame has 4.59 / 6.34 / 4.88 bits and a piece explains it only slightly more than a dealt piece: H(frame | piece) 1.82 against 1.92 to 2.24 (mid), 3.03 against 3.33 to 3.56 (head), 2.18 against 2.47 to 2.75 (tail). The end of the previous word and the position in the line are within the range of dealt ones or just below it.
  - So the frame is not given by the surroundings: a word carries more than one letter, or the frame is determined by something that is not here (a state).
  - Sample: `or` (r3 `tchor`) has frames `_` 10, `che_` 4, `_aiin` 4, `sh_` 3, `dal_` 3.
  - (b) The stream has 215 / 290 / 260 letters. Kinds, entropy and equal neighbours are within the range of the dealt wheel. For head 122 of 290 are `s`, and those are all `dy` from `dydas`.
  - Battery on the manuscript: C z 0.8 / −2.5 / −0.2, A best language z 1.1 / 2.0 / 0.7, E coverage z 0.3 / 0.4 / −4.6. A planted text of the same shape (letter = a piece of one place in a random frame of the manuscript) is read back from 0.87 / 0.91 / 0.93 and the battery reads it: A z 4.6 / 6.1 / 5.3, C z 6.8 / 4.1 / 3.5.
  - Sample `f66r.54` to `.56`: mid `d v s | x |`, head `r k s | s s |`, tail `l r s t | 169v x | 172 170`.
- **What stands on the writer `clean`** (an addition of the subagent, not his):
  - check of the tool in A and B (that a reader with the true setting reads and the test of the column finds the tie);
  - check of H2;
  - the verdicts on the manuscript do not stand on it.

  The planted text of H1 is different: letter = a piece of one place, the frame random.

**Hypotheses from the anomalies** (not built):
- The ambiguous ones are short pieces of the frame, the unambiguous ones longer pieces with a gallows and `ee`. So a word perhaps carries a letter in the group of the gallows and the reader needs to know only which ring gives it. Test: a reader that takes only pieces containing `k` / `t` / `p` / `f`.
- A setting that makes the reading unambiguous must separate the places of a piece on ONE disc: the number of the occurrence or the direction of reading, not a turn. Test: a reader that takes the k-th occurrence of a piece in the direction from the beak of the line.
- `dy` under `s` (the head of `dydas` above `s` q4) is for the reader head 42 % of the stream. The ending `-dy` is perhaps a mark of the end of a word, not a letter.

**Axes decided by the subagent (not him):**
- rings 1, 3, 4 (the row outside), mode `wheel`, piece = any continuous stretch of an item;
- three readers: mid (middle of the piece), head (head of the item, anchor the last sign), tail (end of the item, anchor the first sign);
- sign of the row under the anchor = the place with the nearest centre;
- decomposition into the fewest pieces;
- harmless ambiguity = the same sign of the row (place mod 17);
- a setting is admissible when the line does not lose a word;
- turn by 68 stops (centre of place 0 to the centre of place k), layouts `12|34`, `12|3|4`, `1|2|34`;
- unambiguous piece with content = the same single piece of one place in all decompositions;
- battery: section = page, word = a line of the stream, null `dealt`;
- writer `clean`;
- planted text H1 with the frame drawn at random from the manuscript.

**Limits:**
- The wheel without a turn in A to C; the turn only as the single setting of a line.
- Decomposition into the fewest pieces (`--all` is written but not run).
- A bench gallows is outside the wheel (18 words of f66r).
- `quarters_run.txt` and `frame_run.txt` (quadrants of one-place pieces against the dealt wheel; position and length of unambiguous pieces in a word) are from one-off computations over the functions of `reader_table.py`, not from a subcommand.
- There are 10 to 100 draws.
- The stream for the battery is short (215 to 290 letters). The check on the same length, however, passed.

**Files:**
- `control_run.txt`, `table_run.txt`, `settings_run.txt`, `read_run.txt`, `f66r_reader_table.tsv`: A to D (TSV: reader, line, word, decomposition, piece, number of places, places `r<ring>:<item>@<sign> q<quadrant>`, signs of the row);
- `quarters_run.txt`, `frame_run.txt`: quadrants and position of unambiguous pieces;
- `turns_lines_*_run.txt` (f66r by lines), `turns_pages_*_run.txt` (his pages), `turns_control_*_run.txt`: H2;
- `frame_h1_run.txt`, `stream_<reader>_run.txt`: H1.

**Commands** (from `data/`, one thread: `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_table.py control > results/2026-11-24_reader_table/control_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_table.py table > results/2026-11-24_reader_table/table_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_table.py settings > results/2026-11-24_reader_table/settings_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_table.py read > results/2026-11-24_reader_table/read_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_turns.py lines --layout "12|34" --seeds 20 > results/2026-11-24_reader_table/turns_lines_12_34_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_turns.py pages --layout "12|3|4" --seeds 10 > results/2026-11-24_reader_table/turns_pages_12_3_4_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_turns.py control --layout "12|34" > results/2026-11-24_reader_table/turns_control_12_34_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_frame.py frame > results/2026-11-24_reader_table/frame_h1_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_frame.py stream --reader head --seeds 20 --battery > results/2026-11-24_reader_table/stream_head_run.txt
```
