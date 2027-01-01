# The end of a word as the number of beaks by which the hand moved (cell 3 of the rotor R2 -> R1 + R4)

```toml
date = "2026-12-31"
name = "lab_quarter_ending"
family = "astrolab_lab"
what = "Cell 3 of the rotor R2 -> R1 + R4: the disc stands with its dial on the beak v of one quarter (places 4, 21, 38, 55); the letter is taken in the copy of that quarter; if the pair under the ray (sign of R1, sign of R4) is unwritten or belongs to another letter in the quarter, the hand goes one beak further (at most 3x). The end of the word = the number of beaks (y 0, n +1, l +2, r +3); the state across the space is only the end. Cell ending-counts-the-beaks-moved."
question = "Is the end of a word the number of beaks by which the hand moved, so that the only state carried across the space is the end (condition 2 of the rotor run)?"
measure = "Writable pairs letter x beak on the drawn wheel and on 8 to 12 dealt wheels: geometry without the words of B (four settings), and with the words of B (337 triples anchor x sign x end, 20,464 words); the best of 24 assignments of ends to movements."
null = "8 to 12 dealt wheels (box.wheel.two_discs, matched)."
control = "Geometry with the gap = nothing gives R1 + R3, R1 + R4 and R3 + R4 1.000 on the drawn and on dealt wheels alike; with the unwritten sign as a prohibition no pair of rings gives 1.000 (R1 + R3 0.956 | 0.949; R1 + R4 0.897 | 0.885). With the words of B the default assignment 0.735 | 0.59-0.77, the best of 24 assignments (rynl) 0.779 | 0.649 / max 0.809, so the plant is not run."
script = "data/results/2026-12-31_lab_quarter_ending/machine.py"
verdict = "no"
result = "The end of a word of B is not an independent channel: it is largely determined by the sign after the anchor (after k + e almost always -y, 2,417 against 62, 136 and 119 for -n, -l, -r; after k + a almost never, 101 against 1,296, 383 and 513), so a state carried by the end alone must be tied to it, and the four free values of the end the machine does not get; with the words of B the drawn wheel writes 0.735 to 0.779 of the triples against 0.59 to 0.77 for dealt wheels."
facts = []
scripts = ["data/results/2026-12-31_lab_quarter_ending/machine.py", "data/results/2026-12-31_lab_quarter_ending/geometry.py"]
files = ["data/results/2026-12-31_lab_quarter_ending/run.txt", "data/results/2026-12-31_lab_quarter_ending/geometry_run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-31_quarter_ending), author opus_astrolab, 31 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-27_lab_r2r4_rotor` and `2026-12-27_lab_m150_fine_seam_residual_and_2tap`. Files: `machine.py`, `run.txt`, `geometry.py`, `geometry_run.txt`; all under 90 s.

**Cell:** `ending-counts-the-beaks-moved` - proposed to be excluded. Anchor `f85r1.15` `qokeeodain chey okaiin okal` (`k` + `e` ended by `-ain`, rare) and conditions 2 and 3 from `2026-12-27_lab_r2r4_rotor`.

**Hand.** The disc stands with the dial on the beak `v` of one quarter (places 4, 21, 38, 55). A letter is taken in the copy of that quarter; if the pair under the ray (sign of R1, sign of R4) is unwritten or belongs to another letter in the quarter, the hand goes one beak further (at most 3x) and the disc stays on the used beak. A word: anchor of the core = sign of R1, the unit right after it = sign of R4 (a gap on R4 = nothing, after the anchor the end at once: `chy`, `oky`), the end = the number of beaks (`y` 0, `n` +1, `l` +2, `r` +3). The state across the space is only the end (condition 2). The layer of words as in `plant.py`.

**Detail.** The end in B is chosen by the sign after the anchor, not by the hand:

| anchor + the sign after it | `-y` | `-n` | `-l` | `-r` |
|---|---|---|---|---|
| `k` + `e` (`qokeedy`, `qokedy`) | 2,417 | 62 | 136 | 119 |
| `k` + `a` (`qokain`, `qokal`, `qokar`) | 101 | 1,296 | 383 | 513 |
| `ch` + `e` (`chedy`, `chey`) | 1,517 | 99 | 208 | 147 |

When `e` is under the ray the hand may practically only "stay", when `a` never.

**Numbers** (writable pairs letter x beak, drawn | 8-12 dealt):
- Geometry without the words of B, four settings: with the unwritten sign as a prohibition no pair of rings gives 1.000 (R1 + R3 0.956 | 0.949; R1 + R4 0.897 | 0.885). With a gap = nothing R1 + R3, R1 + R4 and R3 + R4 give 1.000 drawn and dealt.
- With the words of B (337 triples anchor x sign x end, 20,464 words): default assignment 0.735 | 0.59-0.77; the best of 24 assignments of ends to movements (`rynl`) 0.779 | 0.649 / max 0.809. The plant is therefore not run.

**Condition.** The end of a word of B is not an independent channel: it is largely determined by the sign after the anchor (after `e` almost always `-y`, after `a` almost never). A state carried by the end alone must be tied to it; the four free values of the end the machine does not get.

**Correction of condition 3 from the rotor:** with the family `a` as one sign by the canon the end of B has 2.91 bits (IT 2.87): `y` 0.451, `aiin` 0.100, `l` 0.083, `ar` 0.079, `ain` 0.059, `al` 0.058, `r` 0.045. It is therefore not "four values" but `y` against a sign of the family `a`.

**Hypothesis onward (the agent's):** the end is `y`, or a sign of the family `a` from the ring under the ray (R4 has the items `aiin`, `ar`, `as`), and the state across the space is which of them.

**Limits:** the units of words split the family `a` into `a i i n` (outside the canon); `y` and the order of beaks forward are choices of the agent; only R1 + R4 with the words of B.
