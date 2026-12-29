# 2026-11-14 paragraph_start

```toml
name = "paragraph_start"
date = 2026-11-14
what = "The first line of a paragraph against the wheel: is it composed of whole words of the wheel and the text crumbles only afterwards (RemoteFox 14 Nov), or not? And a printout of all benches with their surroundings."
question = "Are the words at the start of a paragraph composed from the wheel from fewer, larger pieces than the words further on?"
measure = "Per word (box.wheel.envelope, output rings 1, 3, 4): the smallest number of pieces of the wheel from which it can be composed, per sign; a word of one piece; a word as a whole item; a word that carries a whole item (3+ signs) and at most two signs extra (`f` read as `p`); a word with a section of 3+ signs that has a single place on the wheel. By the line of the paragraph and by the order of the word from its start."
null = "As many lines of each page as it has paragraphs, drawn as first lines (2,000 draws): the difference first lines minus other lines against the draws. The words of a line stay together."
control = "tests/analysis/test_paragraph_start.py; planted text no (counts over the text against draws of its own lines)"
script = "scripts/analysis/kolo/paragraph_start.py"
commit = "see git log"
verdict = "no, reversed: the first line of a paragraph is the finest relative to the wheel; whole words of the wheel do not predominate on it, not even with an inserted sign"
result = "First lines take 0.042 pieces per sign more than other lines (draws −0.003 ± 0.012, z +3.7, 0 of 2,000 draws that far), in 17 paragraphs of 20. Words of one piece 13 % against 18 to 27 % (z −2.5), whole items 6 % against 9 to 14 % (z −2.3). Item + at most two signs extra 21 % against 24 to 27 % (z −1.6, does not differ from draws). There are 53 benches; `cph`/`cfh` stand on the first line of a paragraph 9× of 15, `ckh`/`cth` 1× of 38; what follows in the word after a bench does not depend on whether `k` or `t` is in it."
facts = ["I321"]
files = ["paragraph_start_run.txt", "paragraph_start_benches_run.txt"]
data_in_git = true
filled = "by hand (write-up, 14 Nov 2026)"
```

**Question.** RemoteFox 14 Nov 2026 (~01:45, the wheel agent's chat): "maybe the beaks at the start point to whole words? and only after a few steps some fragmentation arises?" It fits the drawing: in the drawn position the beak of ring 4 points (305 to 309°) at the start of `daiin` of ring 3 (305.6°), at the gap before the start of ring 1 and at the first `o` of the row, so the piece cut there is a whole item. Beside it the wheel agent's sentence of the same night that the first lines of the paragraphs of f66r "go along a section of the ring" (f66r.50 along `daiin otey ofchey`): seen in three lines, here measured over all of them.

**Verdict: ne, the other way round.** The first line of a paragraph is composed from the wheel most finely and whole words of the wheel increase only from the second line. The wheel agent's sentence about the first lines does not hold: it fits the first three words of f66r.50 (`daiin` + `p`, `otey` + `e d`, `ofchey` + `d`), not the first lines.

**Numbers** (`paragraph_start_run.txt`; his four pages f66r, f58r, f49v, f85r1, 1,137 words, 20 paragraphs):

| line of the paragraph | words | pieces per sign | word of one piece | whole item | item | + 1 sign | + 2 signs | section with a single place |
|---|---|---|---|---|---|---|---|---|
| first | 188 | 0.508 | 0.13 | 0.06 | 0.04 | 0.07 | 0.10 | 0.38 |
| second | 198 | 0.460 | 0.27 | 0.14 | 0.10 | 0.09 | 0.07 | 0.42 |
| third | 161 | 0.472 | 0.18 | 0.09 | 0.06 | 0.12 | 0.10 | 0.41 |
| 4th to 6th | 296 | 0.465 | 0.24 | 0.14 | 0.08 | 0.06 | 0.13 | 0.43 |
| further | 294 | 0.466 | 0.20 | 0.13 | 0.09 | 0.05 | 0.10 | 0.41 |

Without words with `p` or `f` the first line has 0.505 pieces per sign (the others 0.458 to 0.472). It is not crumbling step by step: words 1 to 9 from the start of a paragraph have 0.505 to 0.531 pieces per sign, from the tenth 0.455 to 0.477; it is a step at the end of the first line.

First lines minus other lines against 2,000 draws (as many drawn lines of a page as it has paragraphs):

| measure | text | draws | ± | z | draws as far |
|---|---|---|---|---|---|
| pieces per sign | +0.042 | −0.003 | 0.012 | +3.74 | 0 |
| word of one piece | −0.089 | +0.001 | 0.037 | −2.45 | 31 |
| whole item | −0.067 | −0.009 | 0.026 | −2.27 | 45 |
| item and at most two signs extra | −0.048 | +0.011 | 0.036 | −1.63 | 210 |
| section with a single place on the wheel | −0.034 | +0.003 | 0.042 | −0.89 | 785 |

The first line takes more pieces per sign than the rest of its paragraph in 17 paragraphs of 20.

**On words.** f66r.50: `pdaiin` = `p` + `daiin`, `oteedy` = `otee` + `dy`, `opchedy` = `op` + `ched` + `y`, `chap` = `ch` + `a` + `p`, `chefchy` = `ch` + `efch` + `y`, `ypches` = `y` + `pch` + `es`, `cholpchd` = `cho` + `l` + `pch` + `d`. f58r.1: `cholfy` = `cho` + `l` + `f` + `y`, `shofchy` = `sh` + `ofch` + `y`, `chofchol` = `ch` + `ofch` + `ol`. f85r1.26: `qopchedy` = `q` + `op` + `ched` + `y`, `opchdy` = `o` + `pch` + `dy`, `qofchdy` = `q` + `ofch` + `dy`. The complete printout of the first lines word by word (pieces and an item with extra signs) is at the end of `paragraph_start_run.txt`.

**Benches** (`paragraph_start_benches_run.txt`; 53 on four pages: `ckh` 15, `cth` 23, `cph` 12, `cfh` 3; a printout of each with what stands before and after it in the word and in the line). RemoteFox 14 Nov 2026: "you keep ignoring cth and other benches; they tell you something. setting, a different disc than normal, another quadrant, something like that. it needs to be evaluated and taken into account".

It is not new, it is the same on his four pages in today's reading (`ch` and `sh` signs of the wheel, a bench one sign): I215 (a gallows in a bench behaves like a gallows with `e` after it, after the bench the family `a` and `q` is missing), I217 and I251 (at a bench the wheel does not jump by a quarter: "another quadrant" nor "resetting" no over the drawn wheel and the envelope), I241 (benches do not stand on a switch of a ring more often than the null), I252 (a bench interrupts a run of units) stand from 26 Oct and 1 Nov over the whole book in ZL and in the reading `ch` = `ee`.

- Before a bench in a word stand `ch` 16×, `sh` 7×, `qo` 6×, nothing 13×, the rest are `ch`/`sh` with `e` or `o`. After it almost always the end of the word: `y` 18×, `ey` 8×, `dy` 7×, `edy` 6×, `ol` 4×.
- `k` against `t` in a bench does not change what follows in the word: after `ckh` there is `y` in 7 of 15, after `cth` in 10 of 23; `dy` 2 and 3, `ey` 2 and 3.
- `cph`/`cfh` stand on the first line of a paragraph 9× of 15, `ckh`/`cth` 1× of 38 (on the first line of a paragraph stand 16.5 % of words). A gallows in a bench follows the same law as a bare one (`p`/`f` carries the whole first line of a paragraph).
**The wheel agent's reading (a hypothesis, RemoteFox did not confirm it).** The gallows in a bench is the same sign as outside it and the rest of the word does not depend on it; a bench is an extra flag on a step with a gallows, and what it says may be visible only in what is written afterwards (test: `data/results/2026-11-14_dial_quarters/`). The first line of a paragraph is a different regime: the gallows there takes place 9 of the row (`p`/`f`, the axis of the quarter) instead of 7 and 11 (`k`, `t`) and the words are the finest against the wheel.

**Limits.** Four pages, 20 paragraphs (of which two "paragraphs" of f66r are column breaks without `p` at the start). "Pieces" are exact pieces of the output rings: a word of the wheel with an inserted sign the measure counts as cut, which is why beside it the columns "item and extra signs". The words of the book arise from the items of the wheel (the book carries the fingerprint of the wheel, I295), so "fewer whole items" may say only that first lines have a different vocabulary; that they have is known. The printout of benches has no null.

**Commands** (from `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/paragraph_start.py run --show > results/2026-11-14_paragraph_start/paragraph_start_run.txt`; `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/paragraph_start.py benches > results/2026-11-14_paragraph_start/paragraph_start_benches_run.txt`.
