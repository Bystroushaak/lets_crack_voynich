# 2026-11-19 joints

```toml
name = "joints"
date = 2026-11-19
what = "Joints and prohibitions: what the text writes inside a word and no item of the wheel has (a joint), what free assembling of signs would give often and the text does not write (a prohibition); then where on the wheel the joints might lie."
question = "RemoteFox 19 Nov 2026 (the wheel agent's chat): \"when you see what follows what and what never follows, maybe even at the level of a trigram or sign … are we not able to somehow reconstruct backwards the way the wheel is used?\"; to the agent's proposal: \"yeah, ok, good idea … can you do it then?\""
measure = "Pairs of neighbouring signs inside a word (a bench, `ch`, `sh` one sign): the share of pairs that stand inside some item of rings 1 to 4; joints with counts and words; prohibitions (free assembling gives at least 25, the text at most 4 % of that). `turns`: the turn of one ring against another by 0.5° that puts the most joints on a ray (the second sign on the ray of the first, or just after its end) and violates the fewest prohibitions. `borders`: a joint as a boundary of neighbouring items along the circumference. `slots`: the share of pairs, triples, foursomes inside an item when a gallows, `ch`/`sh`, the number of `e` and the number of `i` are free places. `after`: after `l`, `r`, `y`, `d`, `o`, `n`, `s` what follows in a joint and what across a space."
null = "`turns`: a rotated ring with the items in a new order (40 wheels, each with its best turn); `borders`: the items of a ring in a new order (300). `table`, `slots`, `after` are a description without a null."
control = "Without a planted text: every \"ne\" is weak."
script = "scripts/analysis/kolo/joints.py table | turns | borders | slots | after"
commit = "see git log"
verdict = "description holds: 0.84 / 0.80 / 0.88 of pairs inside a word stand inside an item of the wheel, the links are a short list, the same on four pages, in A and in B; a turn of two rings that would lay the links on a ray no (weak); a link as the boundary of neighbouring items no (weak); free places raise triples only to 0.58 to 0.66"
result = "Pairs inside an item 0.84 / 0.80 / 0.88 (four pages / A / B), triples 0.43 / 0.43 / 0.47, words as one run of one item 0.20 / 0.24 / 0.21. Turns: of 48 combinations (12 pairs of rings, two views, A and B) the best 4 of 40 wheels with items in a new order. Boundaries along the circumference: z at most +1.3. With all free places triples 0.59 / 0.58 / 0.66. After `l` in a joint almost the same as across a space (distance 0.35 / 0.36 / 0.30), after `y` inside a word a bare gallows (`k` 0.52 to 0.53), across a space `q`/`o`."
facts = ["I344", "I345", "I346", "I347"]
files = ["table_run.txt", "turns_A_run.txt", "turns_B_run.txt", "borders_run.txt", "slots_run.txt", "after_run.txt"]
data_in_git = true
filled = "by hand (write-up, 20 Nov 2026)"
```

## Why

The text writes pairs of signs that stand on the wheel inside items, and in addition pairs that the wheel has nowhere. The latter (joints) are places where the scribe joined two pieces of the wheel; what it never writes (prohibitions) is the boundary of what the procedure allows. If the joints lay on the wheel on one ray at some turn of two rings, that turn would be read from it. Text: his four pages (f66r, f58r, f49v, f85r1 in his reading), the rest of the manuscript in the ZL transcription by languages A and B. A word is decomposed into signs of the wheel: `ckh`, `cth`, `cph`, `cfh`, `ch`, `sh` one sign, the others by letter.

## What came out

**Result:** the table of joints and prohibitions holds as a description; none of the positions of the wheel where joints might lie stands above the null (weak ne).

**How much of the text is inside items** (`table_run.txt`, `slots_run.txt`):

| | four pages | language A | language B |
|---|---|---|---|
| pairs inside a word | 4,214 | 35,781 | 83,906 |
| of that inside some item | 3,551 (0.84) | 28,646 (0.80) | 74,090 (0.88) |
| triples inside an item | 0.43 | 0.43 | 0.47 |
| words that are one run of one item | 0.20 | 0.24 | 0.21 |

**The most frequent joints** (a pair that no item has; count, words):

| joint | four pages | language A | language B |
|---|---|---|---|
| `sh`·`o` | 49 (`shol`, `shor`) | 640 (`shol`, `sho`, `shor`) | 281 |
| `ch`·`d` | 40 (`chdy`, `otchdy`, `qokchdy`) | | 708 (`chdy`, `qokchdy`) |
| `k`·`ch` | 35 (`qokchdy`, `chokchy`) | 462 (`qokchy`, `kchy`) | 500 (`qokchedy`, `kchedy`) |
| `l`·`a` | 31 (`dalal`, `alam`) | | 237 (`olaiin`, `laiin`) |
| `ch`·`a` | 30 (`chal`, `char`) | 264 (`chaiin`, `char`) | 191 (`char`, `chal`) |
| `l`·`d` | 27 (`qokaldy`, `daldy`) | 202 (`choldy`, `oldaiin`) | 205 (`ldy`, `oldy`) |
| `l`·`o` | 25 (`otalor`, `dalol`) | 122 | 374 (`lol`, `lor`, `olor`) |
| `y`·`k` | 24 (`ykeeody`, `ykal`) | 258 (`ykeey`, `ykchy`) | 357 (`ykaiin`, `ykeey`) |
| `l`·`ch` | 24 (`lchey`) | | 621 (`lchedy`, `lchey`) |
| `d`·`o` | 16 (`dol`, `dor`) | 247 (`dol`, `dor`) | 193 (`dol`, `dor`) |

An empty cell: the joint is not among the most frequent there. A bench + an ending (`cth`·`y`, `ckh`·`y`) and `ch` before a bench (`ch`·`ckh`) are joints too; the wheel does not have a bench gallows (only `ocfhor` in the middle).

**Prohibitions inside a word** (free assembling would give / the text has): four pages `o·o` 91/0, `o·y` 82/0, `a·o` 70/2, `a·e` 67/0, `a·a` 65/0; A `o·o` 1,457/34, `i·o` 663/8, `a·o` 638/3, `e·i` 366/0, `i·e` 364/5, `a·a` 308/0, `ch·l` 304/9, `e·l` 288/0, `d·i` 285/2; B `o·y` 1,641/36, `a·e` 1,548/1, `o·o` 1,314/30, `i·e` 1,240/1, `e·i` 1,240/5, `e·l` 866/5, `a·a` 849/3, `d·i` 731/2. Across a space between words no prohibition.

**The turn of two rings** (`turns_A_run.txt`, `turns_B_run.txt`): joints without benches with at least 8 occurrences (A 83 kinds, 5,334 occurrences; B 104, 7,599), prohibitions (A 71, B 95). For each pair of rings (12), two views (the second sign on the ray of the first, or just after its end) and each turn by 0.5°: how many joints lie on a ray minus violated prohibitions. The best turn of the drawn wheel is always within the range of 40 wheels with the items of the rotated ring in a new order; the best A `2 > 1` (4 of 40), B `3 > 4` just after the end (4 of 40). A fixed turn of two rings at which the scribe would jump along a ray, no.

**A joint as a boundary of neighbouring items** (`borders_run.txt`, joints without benches): along a ring in the direction of reading and against it; at most z +1.3 (B ring 3 against the direction, 32 of 300). Ne.

**Free places** (`slots_run.txt`): a gallows (`k t p f` one sign), `ch`/`sh` one sign, a run of `e` and a run of `i` one sign, finally a bench read as a bare gallows:

| free places | four pages: pairs / triples / words | A | B |
|---|---|---|---|
| none | 0.84 / 0.43 / 0.20 | 0.80 / 0.43 / 0.24 | 0.88 / 0.47 / 0.21 |
| a gallows | 0.87 / 0.54 / 0.23 | 0.84 / 0.55 / 0.28 | 0.90 / 0.58 / 0.25 |
| + `ch`/`sh` | 0.90 / 0.57 / 0.25 | 0.87 / 0.57 / 0.31 | 0.92 / 0.62 / 0.28 |
| + the number of `e`, `i` | 0.90 / 0.57 / 0.28 | 0.86 / 0.55 / 0.35 | 0.92 / 0.64 / 0.33 |
| + a bench read through | 0.92 / 0.59 / 0.29 | 0.90 / 0.58 / 0.39 | 0.94 / 0.66 / 0.34 |

Triples stay around 0.6: the text is not a word of the wheel with one sign exchanged. What remains (pairs, B): `l`·`ch`/`sh` 882, `l`·`o` 374, `ch`/`sh`·`a` 264, `l`·`a` 237, `l`·`d` 205, `d`·`o` 193, `y`·`ch`/`sh` 183, `e`·`ch`/`sh` 172; triples `e d y` 4,027 (`chedy`, `shedy`, `qokeedy`, `qokedy`), `ch`/`sh`·`e o` 960 (`cheol`, `sheol`), a gallows + `ch` + `d` 394 (`qokchdy`, `otchdy`).

**After `l` in a joint almost the same as across a space, after `y` the opposite** (`after_run.txt`, shares in a joint / across a space; distance = half of the sum of differences):

| sign | four pages | language A | language B |
|---|---|---|---|
| `l` | 0.35: `ch` 0.18/0.21, `o` 0.19/0.19, `d` 0.21/0.14 | 0.36: `d` 0.35/0.21, `ch` 0.15/0.24, `o` 0.21/0.16 | 0.30: `ch` 0.32/0.20, `o` 0.19/0.21, `sh` 0.14/0.14 |
| `y` | 0.72: `k` 0.53/0.05, `o` 0.02/0.21, `q` 0.00/0.19 | 0.58: `k` 0.53/0.08, `q` 0.00/0.15 | 0.67: `k` 0.52/0.03, `q` 0.02/0.32, `o` 0.02/0.20 |

After `l` only `q` and `k` are missing in a joint; after `y` a bare gallows stands inside a word, across a space `q` or `o`. The wheel agent's reading (not measured): `l` in the middle of a word is a seam without a space, `y` at the front stands in the place of the prefix `o` / `qo`.

**Limits:** without a planted text; the turn of only two rings at once and by 0.5° (a glyph precision that a reader with a redrawn copy does not have, I349); a ray is the middle of a sign and its width; prohibitions are a chosen threshold (25 and 4 %); joints with a bench are left out of the turn; `after` is a description without a null.

**Files:** `table_run.txt` (joints, prohibitions, pairs of the wheel that the text does not write), `turns_A_run.txt`, `turns_B_run.txt` (turns), `borders_run.txt` (boundaries along the circumference, joints of three signs), `slots_run.txt` (free places and what remains), `after_run.txt` (a joint against a seam).

The probes were run on 19 Nov outside the repo; the script in the repo gives the same numbers. `after` arose as code written on the command line; in the repo it is a command and rows with the same share stand in it alphabetically (earlier by the random order of a set), the numbers are the same.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py table
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py turns --words A
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py turns --words B
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py borders
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py slots
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py after
```
