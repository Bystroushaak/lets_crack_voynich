# Which wheel machines have been tried?

Start with the [compact TOML map](machines.toml). Look up one operation,
then follow its I-number in the [fact registry](../../docs/FACTS.md)
or search the [results catalogue](../../data/results/README.md).
The [older catalogue of 74 proposals](../../docs/archiv/hypotezy_agenti/mechanismus.md)
and [pool family definitions](../../docs/distributed/rodiny/rodiny.toml)
cover more designs. A proposal, a collected job and a successful blind
test answer different questions.

## Three different meanings of a switch

| What changes at the bench? | Where to start | What the test found |
|---|---|---|
| Which ring supplies the output | [I287](../../data/results/2026-11-06_instructions/README.md) | Coverage fell below the planted benchmark. |
| Which disc takes the first letter of a word | [I322](../../data/results/2026-11-14_dial_quarters/README.md) | 20 of 200 draws matched or exceeded the swap score. |
| Which disc undoes the current turn | [I556](../../data/results/2026-12-17_return_switch/README.md) | No advantage at matched bench locations. Copy choice matters for whether writing can continue. |

The [November dial search](../../data/results/2026-11-13_dial_sieve/README.md)
alternates two moving discs. Its [line log](../../data/results/2026-11-13_dial_sieve/dial_sieve_line_f66r54_sign_run.txt)
records 67,174,400 settings, of which 28,702 can write the opening
four words of f66r.54. That screen frees the position at a word with
a bench. In the [working example](working_machines.md) both discs
move to the same letter and only one returns. A program that recovers
its own test message with a known key can still miss the manuscript.

## What reached the pool?

[Snapshot by family](pool.tsv) from the collector log, 15 October to
12 December 2026. Of 81,611 rows, 48 were notes documenting stale
or missing data. The remaining 81,563 receipts contain 81,191 distinct
job names in 125 of 197 families, including 4,140 one-off names under
`try`. Dates are collection dates. A repeated name counts once even
if the command changed. A zero means no receipt under that registry
pattern in this snapshot. Some work ran locally or under other names.

For example, the [bench sieve log](../../data/results/2026-11-16_bench_sieve/pool_summary_all_run.txt)
reports 1,072 finished parts for 3,215 bases. The [experiment report](../../data/results/2026-11-16_bench_sieve/README.md)
counts 298,995 variants including controls. The pool table independently counts 1,072 names.
The [candidate was withdrawn](../../data/results/2026-11-16_bench_sieve/README.md)
after a jump from a gap was found to create spurious signs.

[Snapshot code](../../scripts/tools/machine_pool.py) uses the dashboard's
first matching family at registry revision 98b9ddf5. The public
snapshot contains only family identifiers, titles, counts and dates.
Keep the TOML small by adding a short entry with the nearest
predecessor, changed operation, result and control.
