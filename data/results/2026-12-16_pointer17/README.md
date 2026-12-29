# Fixed sign steps cannot exactly connect the margins on three pages (I548)

```toml
date = 2026-12-16
name = "pointer17"
family = "astra"
what = "Check whether the margin records a pre-line pointer on a counted copy of ring 2."
question = "Can arbitrary fixed movements per written unit, word and line connect successive observed positions on three pages?"
measure = "Rank over the field of 17 residues, exact compatibility and minimum exceptions up to three events."
null = "199 shuffles within runs. Post hoc independent and page-shuffled margins with and without selection of readings."
control = "Planted steps with zero, one or two errors, independent rank and support enumeration, all 6144 written choices."
script = "data/results/2026-12-16_pointer17/run.py"
verdict = "no"
result = "Each page separately allows any column. No shared exact solution across the listed readings. Five CANON choices need one exception, a common result on unrelated margins."
facts = ["I548"]
scripts = ["data/results/2026-12-16_pointer17/gaps.py", "data/results/2026-12-16_pointer17/linear.py", "data/results/2026-12-16_pointer17/run.py", "data/results/2026-12-16_pointer17/audit.py", "data/results/2026-12-16_pointer17/alternatives.py", "data/results/2026-12-16_pointer17/selection.py", "data/results/2026-12-16_pointer17/supports.py", "data/results/2026-12-16_pointer17/test_linear.py"]
commit = "cd065f9e"
files = ["gaps.tsv", "full_canon.tsv", "full_eva.tsv", "fixed_canon.tsv", "fixed_eva.tsv", "summary.tsv", "run.txt", "contradictions.tsv", "witnesses.tsv", "shuffles.tsv", "supports.txt", "pages.tsv", "controls.tsv", "audit.txt", "alternatives.txt", "one_event.tsv", "selection.tsv", "selection.txt"]
data_in_git = true
filled = "16 Dec 2026"
```

**Fitting one page is free in this model.** On each of f49v, f76r and f66r
separately, a solver can reproduce *any* sequence of retained positions.
Only the demand for the same steps on all three pages creates constraints.
Both proposed ways of counting fail the exact joint test. Even choosing among
all the recorded text alternatives in these intervals does not give an exact
solution. The near matches are common with random columns too.

## A test that does not need the plaintext

Suppose the margin shows the pointer **before** its line. Take a counted copy
of ring 2 of f57v and number positions clockwise from `o` at zero. Each visible
unit has its own fixed movement, from staying still to moving 16 places.
The solver may assign a different movement to every unit, a step at the end
of every word and another at the end of every line. Zero is allowed throughout.
The plaintext may affect which signs get written. The restriction is that
the visible writing suffices to reconstruct the *net movement* by addition.

For instance the first three observed marks on f49v are `f o r`. The first
line must take the pointer from 8 to 0, nine places clockwise. The next
line must move it from 0 to 3. So the steps for the writing
`qokchy qokchod sho ckhy`, four word steps and one line step must together
give three places modulo 17. All other intervals constrain exactly the same
unknown steps. Mirrors simply negate all steps and shifting the origin
leaves differences unchanged.

This is a necessary condition, not a decryptor. It cannot test a hidden
plaintext-dependent movement, changing tables, a non-additive operation
such as reversing direction, or a margin that instructs the writer to set
a new position. No alphabet key or Latin reading is inferred.

## Input and frozen results

[Criteria](criteria.md) were committed in `b34abfab` before fitting. The
[38 intervals](gaps.tsv) use the project's RemoteFox source with its usual
ZL fallback. Ordinary margin signs must have a unique place across copies
of the row, with `f` and `p` both at 8. Count all text from the first marked
line inclusive to the next usable one exclusive, within one paragraph.
This includes intervening lines at unassigned marks. On f66r require paper
and scan-height agreement, reject shared nearest lines and cut out f66r.54
(I290) without bridging it. See [the extractor](gaps.py).

CANON counts the first project units, including a single `aiin`. EVA
counts `a i i n` separately. Both keep `ch`, `sh` and each benched gallows
as individual units. Full uses first readings. Fixed drops all nine
intervals containing explicit alternatives without joining across them.
No other uncertain words occurred inside the retained intervals.

| Input | Equations | Unknowns | Independent equations | Checks left | Minimum exceptional events |
|---|---:|---:|---:|---:|---:|
| [Full CANON](full_canon.tsv) | 38 | 34 | 33 | 5 | 3 |
| [Full EVA](full_eva.tsv) | 38 | 25 | 25 | 13 | at least 4 |
| [Fixed CANON](fixed_canon.tsv) | 29 | 34 | 29 | 0 | 0 for any column |
| [Fixed EVA](fixed_eva.tsv) | 29 | 25 | 25 | 4 | 2 |

An event allows an arbitrary displacement in one interval or changes a
single margin position. The latter affects the entering and leaving
intervals in opposite directions. A change at an endpoint is equivalent
to one interval error. These are counts of exceptions to the equations.
They do not locate transcription errors.

For each inconsistent system the [certificate](contradictions.tsv)
gives multipliers for rows of its table. Multiply and add modulo 17.
Every step cancels, but the observed changes sum to 13, 10 and 6
respectively. This would require zero to equal a nonzero number. The
[example solutions](witnesses.tsv) subtract the listed exceptional
displacements from observed changes. Free coefficients are set to zero.
[Independent enumeration](supports.txt) checks every set of locations
up to the first success or size three. Full CANON admits 114 different
three-location repairs and none with fewer. The search stops at three
even when all sets fail.

The [summary](summary.tsv) gives minimum distances for planted step
vectors with zero, one and two inserted disturbances, 32 per condition
and system. All 128 clean plants are consistent. The recovered minimum
never exceeds the number inserted. Other step assignments can absorb
errors, especially in fixed CANON. In [199 within-run shuffles](shuffles.tsv),
37 full CANON draws require two exceptions and 162 require three.
All full EVA draws exceed three. In fixed EVA, 181 of 199 are within two.
There is no unusual proximity to the model at this resolution.

## Post hoc sensitivity checks

[Follow-up specification](followup.md). The [page audit](pages.tsv)
gives independent equation counts and unknowns used on each page. With
full input the counts are 19 of 29, 7 of 29 and 12 of 27 for CANON
on f49v, f76r and f66r respectively. For EVA they are 19 of 22, 7 of
22 and 12 of 24. Each page has full row rank. Dropping the ambiguous
intervals leaves 15, 7 and 7 independent equations for either family.

Across all three pages, independent uniform positions have exact fit
probability 17 raised to minus the number of checks. Each connected
run is a chain, so its consecutive differences are uniform and independent
when the positions are. Neither full system nor fixed EVA fits any of
[1,000 independent columns or 1,000 whole-page permutations](controls.tsv)
exactly with the readings fixed. Fixed CANON fits all of them.

### Can text variants rescue the pointer?

Twelve words inside the intervals have explicit alternatives. Their
[6,144 combinations](alternatives.txt) leave both models inconsistent.
In EVA, even a single exceptional event never suffices. In CANON there
are [five one-event choices](one_event.tsv). The exceptional intervals
are f49v rows 22–23 (two choices), f49v rows 18–19 (one) and f66r rows
2–3 (two). This does not nominate any change to the text.

The five choices were seen before adding the [selection audit](selection.tsv).
Give unrelated columns exactly the same 6,144 choices in CANON.

| Reference | Columns | Some exact choice | Some choice within one event | At least five choices within one event |
|---|---:|---:|---:|---:|
| Independent uniform positions | 1,000 | 1 | 856 | 323 |
| Permute retained positions on each page | 1,000 | 1 | 859 | 329 |
| Permute within uninterrupted runs | 199 | 0 | 179 | 59 |

The unit here is a column, not a choice of readings. The choices overlap
heavily. Near agreement after selecting readings is weak evidence even
if the exception count looks small. The bound concerns the recorded
alternatives, parser decisions, specific alignment and additive model only.

## Reproduction

Run from the root with the project environment. The audit and independent
support check read archived tables. The variants script writes all choices
in the scratch directory. The archive keeps just the five one-event rows.
The selection audit checks that it finds those same five rows.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd data
export PYTHONPATH=../scripts
d=results/2026-12-16_pointer17
out=$(mktemp -d)
python3 "$d/run.py" "$out"
python3 "$d/audit.py" "$out"
python3 "$d/supports.py"
python3 "$d/alternatives.py" "$out"
python3 "$d/selection.py" "$out"
python3 -m pytest -q "$d/test_linear.py"
```
