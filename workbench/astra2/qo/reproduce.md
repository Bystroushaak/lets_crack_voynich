# How to repeat the checks

For the small, independent examples start with [the Czech guide](CTI-ME.txt).
The [portable archive](out/kolecka.zip) contains that file, thirteen PDF
documents, twenty-one Python files and thirty-eight TSVs. The scripts there use Python
3.10+ and the standard library only. Keep the directory layout. They
run without a checkout. For instance, from the extracted directory,

```sh
python3 finger.py --key ad
python3 finger.py --key ad --start 35 --decode keodyqokeodyqokar
python3 eight.py
python3 word_start.py --edges --trace --alphabet tbcadefighlmnrosu
```

The inverse on the first two commands recovers `adunoaduno` and
the starting position 35. The third prints the two holdout traces
and ends with `453 joined forms 1 15 148 1120 3114 2363 137 0`.
The last command needs the displayed spaces. Changing the names
of the 17 slots only changes the spelling of the recovered words.

## Full workbench

The analysis uses the project at `e56d5b80`. Put this directory
at `workbench/astra2/qo` and run the commands from here. The other
Astra's I585 export comes from `1fe5f792`. A copy of the contact
menus is already in [pointer_domains.tsv](out/pointer_domains.tsv).
The rest of the I585 checks can use that file directly.

Use the Voynich virtual environment and the data normally mounted in
the project. The run here used CPython 3.13, NumPy 2.5.3, SciPy 1.18.1,
Matplotlib 3.11.2, Pillow and a C++17 compiler (`g++`). Selected scripts
build their adjacent C++ helpers in temporary directories. The
illustrated papers use the project's scans. Keep Python assertions
enabled. Set BLAS and OpenMP thread counts to one for the larger tests.

[common.py](common.py) locates project scripts and the contact-budget
and inner-key result directories. [patterns.py](patterns.py) uses the
43-book selection from I563 and checks each folded length.
[pointer_clear.py](pointer_clear.py) uses all 61 sources from `latin`,
`italian` and `italianmed`. [local54.py](local54.py)
retains word boundaries for spelling checks. The number of letters
depends on the agreed folding. A position in folded text is a zero-based
offset. Positions on the paper templates are numbered from one.
Check the plan and the output columns for the sample used in a given
test. ZL and IT are readings of the same manuscript. In this snapshot
only f49v, f58r, f66r and f85r1 have custom RemoteFox readings.
Elsewhere RemoteFox mode supplies ZL. [Provenance](evidence.md).

## Execution order

Each name in a code block below stands for one Python program in this
directory. Work from left to right and continue on the next line.
For instance `zero_words zero_gaps eight_data` means

```sh
python3 zero_words.py --out replay
python3 zero_gaps.py --out replay
python3 eight_data.py --out replay
```

Here `replay` denotes a new output directory. Reuse it for dependent
steps. Use a fresh directory for a new run, since some large experiments
resume from intermediate files. To check a single final stage you can
also give it a copy of the supplied `out` directory. The lists below
show the dependencies for the different questions. The scripts ending in `_paper` generate the figures
and also check key numbers against the input tables.

### Compulsory q and the two 17-place cutouts

```text
zero_words zero_test zero_free zero_verify zero_controls zero_gaps zero_order
eight_data eight_omit eight_motion eight_joint eight_slots eight_paper
```

The independent search takes just the exported examples.

```sh
python3 eight.py --file replay/eight_sites.tsv
python3 eight_hands.py --card A f84v.13
python3 eight_hands.py --card B f107v.8
```

The counts for the first one, two, three and four written words are
in [eight_counts.tsv](out/eight_counts.tsv). The omitted rows and
the larger sample have separate identifiers.

### Four pointers on f108v.40

First obtain the contact menus. With the I585 checkout available
locally, the complete extraction here used

```sh
python3 pointer_domains.py --out replay --source ~/voynich-astra-release
```

For a replay from the supplied menus the following works instead.

```sh
mkdir -p replay
cp out/pointer_domains.tsv replay/pointer_domains.tsv
```

Then run the following programs with `--out replay`.

```text
start_check start_edges pointer_paths pointer_clear
pointer_delta pointer_four pointer_reset pointer_paper
```

The I585 fit, its fixed table, the enlarged set of free prefixes
and the starting rule in `word_start.py --edges` have different
denominators. See [the word rule](pointer.md) and [the source
check](pointer_source.md). With fewer than four pointer changes,
`pointer_counts.tsv` distinguishes changes between words from
changes inside them.

### Two lengths at f66r, the bench and the wolf

```text
short54 inner54 fixed54 source54 broad54 check54 local54 transfer54
qor_words qor_source qor_compare qor_check same_book same_letters ad_paper
literal_end wolf_fit wolf_check wolf_source finger_check wolf_paper
```

The two portable ways of reading the same cycle use different
coordinates for the two-disc and one-disc instruments. See
[finger_trace.tsv](out/finger_trace.tsv) and the [controls with
altered motion](out/finger_controls.tsv). The fitted ten-turn exercise
in `out/kolo.html` is a separate local illustration.

### Earlier experiments on cuts, prefixes and transfer

The following lists give one order for the shorter checks and the
earlier demonstrations. The original plans describe how the search
space expanded after each failure.

```text
menus depth arrival return_reader length_fit length_verify examples paper
short_fit two two_fit fourth left same loops head head_check
patterns tail_counts fixed_blocks span near near_tail
cycle three diverge diverge_three cross cut_schedule
pins pin_supply gap_returns residues pairs_check
duet mixed gap anchor anchor_books anchor_spokes
herbal_controls card_controls verify_cards compact sparse sucus_paper
mixed_k mixed_k_check audit78 audit_margin audit_card audit_paper
fork spoke_check forced_k forced_control third_cut
ink171 ink171_cost rewrite column66 triple_paper
kq edge edge_order followers follow_check
```

The fitted Kempis example reappears downstream. In particular
`mixed_k_cases.tsv` and `audit_card.tsv` are needed by several
of the later checks through imported functions.

### Repeated bodies and four returns

```text
three_bodies bodies_next bodies_delay exit_states reading_paper
route_wheel amore_paper route_audit
```

`reading_paper` also uses the last row of the previous block.
Run each of the five batches once. Here and below a command containing
`--batch 0` is followed by the same command with 1, 2, 3 and 4.

```sh
python3 four_routes.py --out replay --batch 0
```

After all five batches run `route_grid` and `grid_audit` with
`--out replay`. For the version that permits pieces to cross a
space, use the subdirectory `replay/spaces` and again run all
five batches.

```sh
python3 cross_spaces.py --out replay/spaces --batch 0
```

Join that second set with the controls from the first.

```sh
python3 cross_spaces.py --out replay/spaces --controls replay
python3 grid_audit.py --out replay/spaces --controls replay
```

Continue with `--out replay`.

```text
short_core half_memory half_visible half_context half_trigger
quarters bare56 four_homes dy_choice supply68 four_paper
```

### Whole-line keys and neighbours

```text
scot_line scot_free scot_starts
```

Run `scot_shift` once for each group, then once without a group
to read and check the accumulated files.

```sh
python3 scot_shift.py --out replay --group 4
python3 scot_shift.py --out replay --group 0
python3 scot_shift.py --out replay --group 1
python3 scot_shift.py --out replay --group 2
python3 scot_shift.py --out replay --group 3
python3 scot_shift.py --out replay
```

Continue with `--out replay`.

```text
scot_witness scot_key fit_full line40_check line40_paper
line66 line_transfer line_screen line_anchor
```

### Supplied word starts and line starts

The following full run starts with `zero_extended.tsv` from `zero_gaps`
and `pointer_books.tsv` from `pointer_clear`. Use the same `--out replay`
for each bare name. The three counts in `gate_min` are separate runs.

```text
word_forms word_origins word_gate gate_extend gate_chain gate_172
gate_copy gate_whole gate_few
```

```sh
python3 gate_min.py --out replay --count 0
python3 gate_min.py --out replay --count 3
python3 gate_min.py --out replay --count 4
python3 gate_cuts.py --out replay --check-all
```

```text
gate_four_check gate_letters gate_book gate_leave gate_deal gate_seven
```

```sh
python3 gate_refit.py --out replay --check --closed --low 1 --high 199
```

```text
gate_rows gate_start gate_extra gate_seam gate_break gate_clean gate_break_null
```

```sh
python3 gate_joint.py --out replay --verify-all
python3 gate_joint.py --out replay --old
```

```text
gate_joint_check gate_one gate_transfer gate_plain gate_pin one_check
one_bench_check one_spell one_44 one_pairs one_spot one_anchor
one_dain one_short one_short_check one_echo_check one_echo_vocab
one_paper lap_paper gate_paper source_pairs source_paper
```

The [source comparison](souhrn.md) is independent of the selected
cipher examples. `source_pairs` reads the ring and column via
`box.sources`, verifies the reading choices and checks the exact
random pair counts on small examples by enumeration. `source_paper`
uses those three tables and the f57v and f66r scans.

For separate short processes, `gate_leave` may instead be run three
times with `--part cards`, `--part pairs` and `--part free`. The
results have the same names. Its enumeration sorts cards within
each selected geometry and split set. [The bench exercise](bench.md)
and [the ending exercise](dain.md) use the same earlier disc.
The independent hand check in `one_short_check` needs `dain_keys.tsv`
from `one_short` and the earlier `gate_joint.tsv`. The last two
sheets of `lap_paper` check `dain_books.tsv`, `dain_joins.tsv` and
`dain_vocab.tsv` from `one_echo_check` and `one_echo_vocab`. Use the complete
workbench to run these checks. The portable examples contain selected
tables and need only standard Python.

`--verify-all` replays the input and output on all 5,234 excerpts for
each feasible physical setting. The `--old` run uses the earlier chains
and has a different filename. The [initial screen](out/gate_17.tsv) and the [three f88r paths](out/gate_17_paths.tsv) have distinct outputs. The [space edits](out/gate_joins.tsv)
and [whole P-line pairs](out/gate_row_joins.tsv) are separate.
See [initial q](gate.md), [f88r.27](gate_holdout.md) and
[the f66r transfer](lines.md) for precise sample definitions.

### Lookahead, holding and angular checks

The following commands use an additional checkout with I586. Here
`~/public/tmp/voynich` has `3daa93b7`, corresponding to the other
Astra's `ec45ff06` for this result. The programs passed `--source`
load the I586 result and its dependencies from this location.
Continue to run from the workbench with the project environment.

```sh
python3 look_check.py --out replay --source ~/public/tmp/voynich
```

```text
look_bound look_source look_pool look_min look_gap look_pair look_stream
```

```sh
python3 look_angles.py --out replay --source ~/public/tmp/voynich
```

```text
look_angle_source aqua_check aqua_source
```

```sh
python3 aqua_angles.py --out replay --source ~/public/tmp/voynich
python3 aqua_bag.py --out replay
python3 hold_check.py --out replay
python3 hold_physical.py --out replay --source ~/public/tmp/voynich
python3 hold_source.py --out replay
python3 hold_heads.py --out replay
python3 reach.py --out replay --source ~/public/tmp/voynich
python3 reach_pair.py --out replay --source ~/public/tmp/voynich
python3 reach_reverse.py --out replay --source ~/public/tmp/voynich
python3 reach_fine.py --out replay --source ~/public/tmp/voynich
python3 reach_tails.py --out replay --source ~/public/tmp/voynich
```

```text
hold_paper look_paper reach_paper
```

See [the two-letter variant](look.md), [held letters](hold.md)
and [physical bounds](reach.md). The [lookahead counts](out/look_counts.tsv)
compare starts per token and continuous readings of whole lines.
`hold.py --fine` uses the revised nearest-centre table. The other
`hold.py` demonstrations default to the original rounded table.

### What is being checked

An exact round trip tests the selected card. Planted and altered
examples test the search and its failure cases. Holding the key fixed
at the edges of a fit checks whether it continues into the book.
A shuffled source controls for accidental matches under that specific
shuffle. A claimed impossibility is conditional on the assumptions
of its own test. None of the invented keys identifies a translation.
