# 2026-11-02 vm2_l34

```toml
name = "vm2_l34"
date = 2026-11-02
family = ""
what = "VM2, layers 3 and 4: segments, envelope as input, profile wheel, best path across a segment and sum over paths; Program 0 with switches; plants of every function; Program 0 over f66r and f58r; sample of the gate of layer 2"
question = "Does VM2 return a plant encrypted by every new function, and not without it? Does layer 2 with the switches off still give 0 differences against the old VM? Does Program 0 read the manuscript under the drawing?"
measure = "Share of plant letters returned by the reading (latin17.letters_back); score = sum of the best paths of segments per word (log2); sum over paths against the null. Gate: tables, writing, reading back identical with the old VM."
null = "Words shuffled within segments, the same code (plant and manuscript)."
control = "Plants: Latin of the plant (outside the language model), 160 words, 4 % local errors of the scribe (pointer one place off, copy error); every function on / off / shuffled text; layer 3 against an enumeration of all paths (tests/vm2/test_sections.py)."
script = "scripts/vm2/run0.py"
scripts = ["scripts/vm2/vm2.c", "scripts/vm2/core.py", "scripts/vm2/segments.py", "scripts/vm2/lattices.py", "scripts/vm2/program0.py", "scripts/vm2/check.py", "scripts/vm2/run0.py", "scripts/vm2/gate.py"]
commit = "b7c678f8"
verdict = "holds"
result = "holds for the machine: every function of layers 3 and 4 returns its plant (0.61 to 0.82 letters) and markedly worse without it (0.00 to 0.50), a shuffled text has a lower score; sample of the gate of layer 2 0 differences. Program 0 does not read the manuscript under the drawing (gain against the null -0.02 bits per word; a search of 170 settings gives at the top only a property of the view r4 page 1, not a key)."
facts = []
files = ["program0_run.txt", "program0_trace.jsonl", "program0_search_run.txt", "gate_sample_run.txt", "gate_sample_decode_run.txt"]
data_in_git = true
filled = "by hand (agent vm2_l34, 2 Nov 2026)"
```

**What.** Layers 3 and 4 of VM2 (`scripts/vm2/README.md`, sections Layer 3, Layer 4, Check, Program 0 on the manuscript). Text source: his reading through `box.sources` (f66r from the paper `papir_prepis.txt`, f58r `remotefox/cteni/f58r.txt`); paragraphs of `box.sources` = his empty lines (verified on f49v, f58r, f85r1, f85r2, f66r for paragraph text).

**Plants** (tests/vm2/test_layer34.py, numbers: plant with the function / without it / shuffled): `gap=next` 0.784 / 0.028 / 0.561; sign operations 0.822 / 0.126 / 0.539; beak hit 0.787 / 0.308 / 0.536; bench as an exception 0.748 / 0.020 / 0.171; beak shift 0.606 / 0.001 / 0.213; segments per line / per page 0.802 / 0.449; envelope, profile wheel / bench 0.802 / 0.266; piece as a choice with a cost / only a whole item 0.813 / 0.496; first sign of a segment as a setting / under the drawing 0.786 / 0.017; word = step / Program 0 / shuffled 0.617 / 0.000 / 0.058; scribe errors (30 % of words): pointer slipped through `CHOOSE` / without 0.614 / 0.456, copy error through tolerance / without 0.740 / 0.065.

**Program 0 on the manuscript** (`program0_run.txt`, `--gap bench+next --view r4.whole`, ORIGIN 0, drawing): 660 words, 35 segments (f66r per line, f58r per paragraph), almost every word a slip, gain against the null −0.02 bits per word. Search (`program0_search_run.txt`): 170 settings (ORIGIN × 5 views × page) under the drawing, at the top a gain of 0.14 bits per word (z 3.4), all eight highest r4 / whole item / page 1 at different ORIGIN: a property of the view against the null, not a key. Trace `program0_trace.jsonl` (1,649 lines; example: `dar` f66r.53 → `g`, place of the row 7, Q 1 → 2, thread at r4:27 `dar`).

**Gate** (sample locally, 2 processes): tables 11,140 programs, 1,093,326,304 items, writing 10,492 programs, 3,322,244 words, reading back 5,763 programs, 1,653,981 words, 0 differences (`gate_sample_run.txt`, the first run of the reading back was cut off by a time limit; `gate_sample_decode_run.txt` a sparser sample in full).

**Limits:** plants written by the same machine that reads them, with known holes (the search is at most ORIGIN of 17); settings of the plants chosen so that the function changes most words; `CHOOSE` of scribe errors above the tolerance W adds only 0.02; the best path of a segment returns 3 points fewer letters than reading word by word (but it is continuous). The full gate waits for the deploy.

**Files:** `program0_run.txt`, `program0_trace.jsonl`, `program0_search_run.txt`, `gate_sample_run.txt`, `gate_sample_decode_run.txt` (printouts), `*_err.txt` (progress).
