# Does the motion reveal how many input words were written? (I602)

```toml
datum = "2026-12-18"
jmeno = "pointer_join"
rodina = "astra"
co = "Hide one recoverable input space or give two final inputs the same motion."
otazka = "Can a visible token distinguish a hidden boundary from an ending?"
mira = "Exact input recovery, full lines, one-contact costs and agreement after each word."
nula = "I601, reassigned halves and 199 within-line shuffles with or without fixed initials."
kontrola = "Two transcriptions, shifted spaces, forced endings, Latin plants and independent forward replay."
skript = "data/results/2026-12-18_pointer_join/joined.py"
verdikt = "open"
vysledek = "At f76r.56 identical hand settings follow six visible words from six or seven input words. The broad rule gives 40 unique ZL lines vs 38.54 expected with fixed initials. All twelve newly unique long lines contain a one-contact half."
fakta = ["I602"]
commit = "2af35708"
skripty = ["data/results/2026-12-18_pointer_join/compare_cuts.py", "data/results/2026-12-18_pointer_join/dual.py", "data/results/2026-12-18_pointer_join/join_score.py", "data/results/2026-12-18_pointer_join/joined.py", "data/results/2026-12-18_pointer_join/stress.py", "data/results/2026-12-18_pointer_join/tail_score.py", "data/results/2026-12-18_pointer_join/tails.py", "data/results/2026-12-18_pointer_join/verify_joins.py"]
soubory = ["counts.tsv", "dual.tsv", "dual_lines.tsv", "ending_plan.md", "examples.tsv", "lines.tsv", "matched.tsv", "plan.md", "plant.tsv", "plant_length.txt", "second.tsv", "shared_cuts.tsv", "stress.tsv", "stress_examples.tsv", "stress_lines.tsv", "stress_plan.md", "tail_controls.tsv", "tail_examples.tsv", "tail_lines.tsv", "tail_plant.tsv", "tails.tsv"]
data_v_gitu = true
vyplneno = "19 Dec 2026"
```

[I601 writer](../2026-12-18_pointer_first_read/README.md) · [Initial plan](plan.md) · [Short words](stress_plan.md) · [Ending trial](ending_plan.md)

## Two ways to write the same six visible words

In [f76r.56](https://voynich.rfox.eu/site/g/i/data/scans/f76r.jpg.html#f76r.56.3)
ZL and IT agree on **qokaiin ol shedy qokeey or shdy** with
firm spaces. Set P3 at follower zero. The following two input
messages give the same visible line and the same hand after every
visible word. A slash marks an input word boundary.

| Visible | Six input words | Seven input words | Hand after writing, row / slot / phase |
|---|---|---|---|
| qokaiin | 1 12 9 8 | 1 12 9 8 | 4 / 8 / 7 |
| ol | 10 14 | 10 14 | 4 / 14 / 11 |
| shedy | **16 4 10 16** | **16 4 / 10 16** | 2 / 16 / 5 |
| qokeey | 1 16 1 4 16 | 1 16 1 4 16 | 2 / 16 / 3 |
| or | 10 10 | 10 10 | 4 / 10 / 3 |
| shdy | 16 10 16 | 16 10 16 | 2 / 16 / 3 |

The hand writes **she** on P4 and P3. For the last two inputs
it takes a new entry, P3 d followed by P2 y. The writer may have
hidden a real boundary, or the two inputs may form an ending inside
one word. Both trials are reversible given their own convention.
The distinction between conventions has left no trace in the hand.

Among 4027 outside ZL excerpts admitting a path that uses the
ending, **3034** have a path with the same initial arm, inputs and
intermediate settings under the hidden-space rule below. The IT
count is 2870/3850. Four of five complete ZL lines using an ending
have this property. See [counts](dual.tsv) and [line traces](dual_lines.tsv).

At [f78r.24](https://voynich.rfox.eu/site/g/i/data/scans/f78r.jpg.html#f78r.24.1)
the readings diverge. At P2 the first qokeedy admits **qok eedy**,
**qoke edy** and **qokee dy**. The rule that demands a unique
hidden boundary fails. The specified ending allows only qokee · dy.

## Trial 1. Hide one recoverable space

Keep the I601 entry and spelling at every input boundary. Write
at most two input words as one visible token. Given the current
hand, first try the visible spelling as an ordinary word. Only
if that fails may the reader try one internal boundary. Each half
must be writable, passing the full hand from the first to the second.
The writer can omit that space only if the reader will recover
exactly this division. Two omissions cannot share an input word.

The `l` trial restricts the cut to a preceding l, inspired by I374.
Trials after y, r or s, or with a one-contact first or last half
are controls. The `any` rule considers all positions. The `min2`
rule first removes candidate splits containing a one-contact half,
then demands uniqueness. Removing rivals can create new unique
choices. [join_score.py](join_score.py) checks recovered inputs
with the forward writer.

All rules returned every input of the 19652 two-singleton messages
over all initial arms and phases and all 1000 five-word Latin and
1000 shuffled messages. The greedy `any` writer omitted 1280 of
4000 Latin spaces and 1264 shuffled spaces. See [plants](plant.tsv).

### Does the position after l help?

Of 3311 tested internal l sites in ZL, 1957 have independently
readable halves and 1167 have a continuous handoff. Reassigning
right halves on the same page side gives 1171.98 expected handoffs.
At the comparable internal l sites aligned between transcriptions,
14 predicted ZL positions coincide with a space in IT against
14.5 expected within tokens. See [matched halves](matched.tsv)
and [other transcription](second.tsv).

The l rule adds 715 individually readable occurrences and 658
excerpts but no full ZL line. An internal l can be a good place
to recognize two vocabulary items without telling the hand how
to get from one to the other.

### How many lines survive?

Use the I601 outside sample, with a free initial arm and follower
zero at each excerpt. All gains and losses of uniqueness refer to
the four possible first arms taken together.

| Rule | ZL admitted excerpts | Unique | ZL complete / unique | IT complete / unique |
|---|---:|---:|---:|---:|
| I601 | 6300 | 5459 | 13 / 12 | 15 / 14 |
| After l | 6958 | 5944 | 13 / 12 | 16 / 15 |
| Any unique cut | 14801 | 9703 | 47 / 40 | 50 / 40 |
| Both halves at least two | 11721 | 8540 | 30 / 27 | 31 / 28 |

The unrestricted rule adds 34 complete ZL lines, 32 with a unique
start, and makes four old unique lines ambiguous. Of the 32, **23**
use a one-contact half of an omitted boundary. All 12 newly unique
lines of at least four visible words do so. The 32 lines have 51
singleton input words out of 186. The first 5000 words of the
folded Latin control have 25 singletons. This is a scale comparison
with one control text. It assumes no historical identification.
Three of the four deliberately moved spaces also become readable.
See [counts](counts.tsv), [moved spaces](examples.tsv) and
[recovered words](stress_lines.tsv).

In 199 within-line shuffles preserving sides of drawings the mean
number of unique ZL lines is 30.31 for `any`, reaching or exceeding
40 in one draw. Holding the initial sign of every word in place
raises the mean to 38.54, with 69 draws reaching or exceeding 40.
For at least four words the recorded total is 13 against 13.95
under that stricter match. The `min2` total is 27 against 24.49
at all lengths. See [shuffles](stress.tsv) and [two exact examples](stress_examples.tsv).

## Trial 2. Treat the last two inputs as an ending

After examining the longer lines, keep one input word for every
visible word. For at least four contacts ending in 10 14 or 10 16,
try treating the prefix as a complete word and the last two inputs
as a fresh entry without drawing a space. Across all 1156 hands
the two endings give **ol** and **dy**. The 10 10 control gives
**or**. Use the special spelling only if the ordinary I601 reader
cannot already read that result at the same hand. Otherwise use
the ordinary spelling of the full input. In the strict version
a reader must reject any ordinary form that the writer would
have replaced. In the optional control the writer can decline
the change. The final hand passes to the next visible word.

At P4, phase zero, the four inputs 16 4 10 16 ordinarily give
**shekak**. The special motion gives **shedy**. In f76r.56
the relevant phase is 11. The shorter shdy there is an ordinary
word with only three contacts.

On every successful ending the corresponding division is also
among the `min2` candidates. When unique it has exactly the same
two movements. Otherwise another division blocks it, as at f78r.24.
[dual.py](dual.py) checks this claim on every admitted path and
writes back both input messages where they coincide.

The strict rule gains 3194 and loses 434 ZL excerpts, admitting
9060 of 127390. It yields 18/3587 complete lines, 17 unique.
The matched means preserving initials are 16.85 and 15.53.
IT gives 21/3694 complete lines with 20 unique. The rule loses
the original f40r.5 and accepts the moved f108r.33. See
[ending counts](tails.tsv), [examples](tail_examples.tsv),
[shuffles](tail_controls.tsv) and [complete lines](tail_lines.tsv).

**Result.** Two input conventions can agree contact for contact
while differing in the number of input words. Broad permission
to hide a space is costly in singleton words and false positives.

**Limits.** The ending rule follows inspection of these same data.
The first 5000 Latin words did not exercise the special writing
under this fixed alphabet. Additional controls forced each tail
after every two-input prefix and in 1000 longer five-word groups.
These check recovery only. No preference for either interpretation
of the manuscript follows from a round trip. The header commit
identifies the starting checkout.

**Files.** [Joined writer](joined.py), [ending writer](tails.py),
[stress test](stress.py), [forced endings](tail_plant.tsv).
Run the first two commands from `data/` to produce the two copies
of f76r.56. The remaining commands reproduce the measurements.

```sh
PYTHONPATH=../scripts python results/2026-12-18_pointer_join/tails.py "1 12 9 8 / 10 14 / 16 4 10 16 / 1 16 1 4 16 / 10 10 / 16 10 16" --start 3 --write
PYTHONPATH=../scripts python results/2026-12-18_pointer_join/joined.py "1 12 9 8 / 10 14 / 16 4 / 10 16 / 1 16 1 4 16 / 10 10 / 16 10 16" --start 3 --rule min2 --write --omit-after 3
PYTHONPATH=../scripts python results/2026-12-18_pointer_join/verify_joins.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_join/join_score.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_join/compare_cuts.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_join/stress.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_join/tail_score.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_join/dual.py
```
