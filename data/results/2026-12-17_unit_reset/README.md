# When q fixes the reader's position (I563)

```toml
date = "2026-12-17"
name = "unit_reset"
family = "astra"
what = "Turn both discs to one of four copies of the input letter, read one unit and return the inner disc. Test a necessary consequence of q."
question = "Can a shared turn write any input one unit at a time, and can a fixed state after q account for manuscript repetitions?"
measure = "Universal alphabets, unique EVA decoding and a lower bound on unmatched six-unit sites over all equal-length excerpts."
null = "Arbitrary local relabelling of a prefix tree, with every substring position available even across words and lines."
control = "Second matcher, planted round trips, small exhaustive checks, two transcriptions, coarser units, whole books and interval certificates."
script = "data/results/2026-12-17_unit_reset/alphabet.py"
verdict = "open"
result = "39 common alphabets allow raw EVA decoding. With a fixed reset after q even the agreement and coarser-unit model misses at least 406 of 3541 sites on any tested equal excerpt. The best whole book misses 13."
facts = ["I563"]
commit = "a836aca9"
scripts = ["data/results/2026-12-17_unit_reset/alphabet.py", "data/results/2026-12-17_unit_reset/demo.py", "data/results/2026-12-17_unit_reset/nested.py", "data/results/2026-12-17_unit_reset/repeats.py", "data/results/2026-12-17_unit_reset/tree.py", "data/results/2026-12-17_unit_reset/verify.py", "data/results/2026-12-17_unit_reset/windows.py", "data/results/2026-12-17_unit_reset/writer17.py"]
files = ["after_o.tsv", "alphabet.txt", "alphabets.tsv", "books.tsv", "contacts.tsv", "counts.tsv", "demo.txt", "join_plan.md", "keys.tsv", "nested.tsv", "nested.txt", "nested_plan.md", "plan.md", "prefixes.tsv", "ranges.tsv", "repeats.txt", "reset.tsv", "spellings.tsv", "trace.tsv", "tree.tsv", "tree.txt", "verify.txt", "windows.tsv", "windows_plan.md", "writer17.txt"]
data_in_git = true
filled = "17 Dec 2026"
```

[Walk through the invented key](../../../remotefox/astra/working_machines.md)
or run `demo.py` in the project environment. It reads `qotkks` from
outer 1. Try `--start 2`, `--encode tastra` or `--decode qokar`.
The input alphabet is `abcdefghilmnorstu`. The demonstration gives no
reading of the manuscript.

## What the wheel supplies

Use the [shared turn](../2026-12-16_return/README.md) with the
[VM2 movement tables](../2026-12-17_unwritten/README.md).
A fixed key chooses a copy and ring from the current outer position
and the input. On a turn from s to inner spoke p with home h the
outer reaches s + p − h modulo 68. Read one unit directly under the
indicator on ring 1 there or on ring 3 or 4 at p. Ignore numbered
marks and v. Only the outer position survives. Positions in the
tables are one-based.

Among 20 units, 322 of 1,140 possible sets of 17 admit a complete
one-to-one assignment at **every** relative position. For the other
sets no nonempty closed group of states survives at home 19 or 32.
A universal set works at any home by reindexing relative positions.
All sequences of its units are writable. This last property makes
a spelling collision fatal when unit boundaries are missing.

* Set 195 covers 123,845 of 131,500 ZL units but `al` also spells
  `a l`. The numbers measure vocabulary coverage alone.
* Exhausting unmatched suffixes leaves 39 uniquely decodable sets,
  21 containing q. Set 999 covers 123,684 units. It has
  `aiin al am ar ch d e f k l o q r s sh t y`.
* Only outer 53 offers q. Any key that writes it this way must
  reach 53. On 1,200 folded Latin letters with set 999 and home 32,
  the 68 candidate starts give 61 readings up to and including the
  first q at step 23. All recover the remaining 1,177 letters.

## What q would require of the input

After q, identical continuations mean identical input letters.
The reverse implication also holds for a fixed deterministic writer
with one-to-one outputs at each step. The letter that produced q
itself can vary. Allow any unit inventory in this second test.
The key may relabel the children of each prefix independently. This
gives it more freedom than the wheel.

We use clean paragraph runs, skipping f57v and f66r. Split at line
ends, doubtful spaces and uncertain words. Parse units within words,
then cross clear spaces. ZL gives 5,298 occurrences of q, followed by
o in 5,178 cases. Of 4,585 with six further units, 306 continue with
`o k e e d y`. In a stricter sample the word and slot agree with IT
and joins are clear in both. This is a transcription check only.
A separate model treats a benched gallows as its middle sign and
normalizes positive counts of i in a + i + n or r to two. This tests
a different unit convention. It assumes the variants carry no state.

Compare all positions in folded Latin and Italian texts, ignoring
source lines and spaces. Of 43 texts, 21 have at least 131,500 letters.
For each prefix length 1 through 12, sort the counts of distinct
continuations and available source strings. Nine complete long books
survive these separate rank checks on ZL. No first excerpt survives.

For a stronger test, split the six-unit sites by their first departure
from `okeedy` and by the alternative unit there. Keep exact matches as
one more group. For every possible input prefix, reserve one next
letter for continuing the path and match the remaining children by
descending counts. The score for a pair is the smaller count. This
ordering maximizes the score since uncrossing two pairs cannot reduce
their sum. Also allow dropping the continuation entirely. Work back
from depth six, maximizing over the reserved letter. Each site belongs
to just one group. The test ignores later letters after a departure,
overlap and consistency of the rest of the machine.

| Six-unit sites | Sites | Shortfall from branching alone | Best whole book | Best first 131,500 | Best over all 131,500-letter excerpts |
|---|---:|---:|---:|---:|---:|
| ZL | 4,585 | 40 | 56 | 733 | 706–724 |
| Agreement, normalized | 3,541 | 8 | 13 | 461 | 406–429 |

The range bounds the minimum shortfall **within this relaxation**.
For each block of possible starts, count all substrings in the union
of the excerpts. Every excerpt has at most these counts, giving the
lower endpoint. Evaluating actual starts supplies upper endpoints.
The 21 books cover 4,686,141 starts. The best whole book in both
rows is Boccaccio's commentary, with 1,249,606 folded letters.
A separate calculation matches entire trees to depth four. On the
first equal excerpts it misses at least 957 ZL sites or 531 normalized
agreement sites, with different denominators. Do not add these counts.

These are failed starts, which may overlap. One damaged or misread
unit could affect several. A contiguous source of exactly 131,500
letters is a controlled comparison. The surviving manuscript has
gaps. Different source material, longer inputs, changing keys, a second
moving disc, another way to write q or variable output length could
change the result. This test cannot exclude Latin or Italian.

## Reproduction

1. In the project environment with the repository's scripts directory
   on the Python path, run `alphabet.py`, then `writer17.py` and
   `demo.py`. Use the default directory or the same existing scratch
   directory via `--out` for scripts that write tables.
2. Run `repeats.py`, `nested.py` and `tree.py` in that order. The
   artificial trace tests the bounds. Small instances use exhaustive
   injections. The wheel assignments have a separate SciPy check.
3. Run `windows.py` with `--shard` from 0 to 20 in turn, using
   `--limit 450` on shard 1 and the default 250 elsewhere. The scratch
   directory needs `nested.tsv`. Run it once without a shard to join
   the tables. Only the joined intervals and ranges are archived.
4. Run `verify.py`. It checks coverage, all 42 witnesses and the
   complete substring counts at tied best witnesses against direct
   byte-string counting. The four plans record the order of decisions.
