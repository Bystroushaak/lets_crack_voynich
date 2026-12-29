# 2026-11-18 reader_sweep

```toml
name = "reader_sweep"
date = 2026-11-19
what = "Which places of a word carry a letter and how the state is held: every split of a word into two symbols under every reader (a family for the pool)"
question = "Readers for a cipher with a state read a text of symbols, but the cut of a word into symbols has so far been the agents' choice (four schemes). Does some other split of the ten places of a word unit into symbols give a reading under some reader?"
measure = "A word unit has ten places (prefix, bench, gallows, second bench, number of `e`, `a`/`o`, strokes `i`, `d`, final sign, `y`; A13). A scheme takes the places in order, drops at most two and cuts the rest into two symbols; only schemes with 17 to 60 symbols per kind (106 of 460). Readers: `letters`, `one disc`, `two discs`, `first:letters`, `page:letters` (move_reader, disc_reader, setting_reader). Log2 likelihood per symbol, the text over its null, minus the same for a text from its own chain of symbols."
null = "The words of a line in another order; for readers with a turn of the label dealt among lines anew. A text drawn from the chain of symbols of the manuscript itself and its null. A unit is judged against all units of its reader (median and spread)."
control = "Every unit has its own Latin written as its reader reads; only units where at least 0.9 of letters came back are judged. Verified before inclusion on every machine of the pool."
script = "scripts/analysis/slovo/reader_sweep.py"
commit = "see git log"
verdict = "no: no splitting of a word into two symbols gives under any of the five readers more than a few hundredths of a bit per symbol above a text from its own chain; planted Latin gives 0.3 to 0.5"
result = "530 units (106 schemes × 5 readers); the text over its null minus the same for a text from the chain, the most: `letters` +0.0074, `one disc` +0.0247 (25 schemes with a passed check), `two discs` +0.0150, `first:letters` +0.0564, `page:letters` +0.0378; medians −0.027 to +0.001."
facts = ["I341"]
files = ["reader_sweep_run.txt", "probe_run.txt"]
data_in_git = true
filled = "by hand (write-up, 19 Nov 2026)"
```

**Question.** RemoteFox 18 Nov 2026 (the wheel agent's chat): "do we have some hypothesis that can be searched by brute force?"; to the agent's answer (a split of a word into symbols × a reader): "well ok", then "well, ok, then put it in the pool".

**Verdict: ne.** Eight pages (four of his reading, four ZL), 7,638 symbols per scheme, Latin. 530 units, 263 parts, 198 core-hours. The column "the most" is the text over its null minus the same for a text from the chain, in bits per symbol:

| reader | units with a passed check | median | spread | the most | scheme |
|---|---|---|---|---|---|
| `letters` | 102 of 106 | −0.027 | 0.015 | +0.007 | |
| `one disc` | 25 of 106 | −0.003 | 0.015 | +0.025 | `btB\|eaidc` |
| `two discs` | 93 of 106 | +0.001 | 0.008 | +0.015 | |
| `first:letters` | 77 of 106 | −0.005 | 0.017 | +0.056 | `Pt\|Baidcy` |
| `page:letters` | 68 of 106 | −0.020 | 0.017 | +0.038 | `PtB\|eaicy` |

- Planted Latin has under its reader +0.3 to +0.5. The best unit of the manuscript is a ninth of that and is at a reader with a turn, where learning jumps between starts by ~0.04 (a test part: true labels under dealt ones) and where the gain of true labels is a sorting of lines by vocabulary, not a turn (`2026-11-18_setting_reader`, dealt orders of the rows of the table give the same).
- For readers without a turn there is nothing over a text from the chain.

**Limits.**
- All 106 schemes have two symbols per unit and hold at least eight places of ten: a scheme with one symbol and at most two dropped places always has over 60 kinds of symbols. One-symbol schemes with more dropped places (`core`, `front`) are in `2026-11-18_move_reader` and `2026-11-18_disc_reader`.
- `one disc` is judged only on a quarter of the schemes: elsewhere the planted Latin was not found with six starts.
- A symbol is formed by neighbouring places; the alphabet on the row in order (shifted, mirrored and stepped orders are the same for these readers, a shuffled one is not searched); Latin; four of eight pages ZL.
- The cut of a word into units of ten places is an assumption of all schemes.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/reader_sweep.py schemes
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/reader_sweep.py summary checkpoints/reader_sweep_*.json
```
