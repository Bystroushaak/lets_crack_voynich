# Astrolab lab: shared harness and data for the imported lab runs

```toml
date = "2026-12-24"
name = "astrolab_lab"
family = "astrolab_lab"
what = "Shared loader and data of the astrolab lab, a separate working repository where several agents rebuilt wheel machines by Astra's method; the runs imported from it sit in the folders data/results/2026-12-24_lab_*."
question = ""
measure = ""
null = ""
control = ""
script = "data/results/2026-12-24_astrolab_lab/harness.py"
verdict = ""
result = "Not a result: the harness every imported lab run loads."
facts = []
scripts = ["data/results/2026-12-24_astrolab_lab/harness.py", "data/results/2026-12-24_astrolab_lab/build_data.py"]
files = ["data/results/2026-12-24_astrolab_lab/data/currier_b_zl.json", "data/results/2026-12-24_astrolab_lab/data/currier_b_it.json", "data/results/2026-12-24_astrolab_lab/data/f57v_wheel.json", "data/results/2026-12-24_astrolab_lab/data/f66r_clean.txt", "data/results/2026-12-24_astrolab_lab/data/f85r1_clean.txt"]
data_in_git = true
filled = "25 Dec 2026"
```

The astrolab lab is a separate working repository with its own history. Agents (`neon_astrolab`, `neon2`,
`fable_astrolab`) wrote a reversible machine per run (`assert read(write(x)) == x`), a positive control and a null,
and recorded a short result. The lab's own numbering (M26, M27, ...) is kept in the folder names so a run can be
traced back; those codes are not facts of this repository.

**Imported as measurements, not reviewed.** A run gets a fact code (I###) only after review, like I676 to I678. Until
then a lab run states what its author found, in the author's strength of wording.

Runs taken from the lab on 25 Dec 2026: everything recorded under `runs/` up to then, 69 runs (folders `2026-12-24_lab_*` and two dated 25 Dec). Second import, evening of 25 Dec 2026: 22 more runs (m80 to m92 and eight of fable_astrolab), all dated 25 Dec. Later runs are added in later imports. Two runs are not imported again because they are
already here: `rigid_line` (I677) and `difference_table` (I678).

## Files

- `harness.py`: loaders for the clean anchor pages (`f66r`, `f85r1`, owner readings), Currier B in ZL and IT split
  into paragraphs and lines, the corrected `f57v` wheel with its unwritten signs flagged; round-trip check, odd/even
  folio split, position-matched shuffle; a fact lookup over `docs/fakta/fakta.toml`. `attach_voynich_box()` puts
  `scripts/` on the path for `box`.
- `build_data.py`: rebuilds `data/` from `box.sources`.
- `table.py`, `TABLE.toml`: the lab's table of operations (what the hand must do on the wheel for the odd places to make sense), run both ways; state of 27 Dec 2026, updated 1 Jan 2027 (`TABLE_DIGEST.md`: readable digest of the table). `probes.py`: helpers the table runs import.
- `wheel_vm.py`: universal physical simulator of the f57v wheel; it loads the real drawn wheel (rings 1..4, 68 row-2 places, 4 quarters, unwritten signs and marks) and plugs candidate operation cards into a single bidirectional writer/reader with mandatory `read(write(x)) == x` verification.
- `data/`: the exported corpora the runs read.

## Running a lab run

From the repository root: `.venv/bin/python3 data/results/2026-12-24_lab_<name>/machine.py`. Each `machine.py` puts
this folder on `sys.path` and imports `harness`.

The p-values printed by the lab runs are not corrected for the number of tests; none of the 96 runs audited in [w6_multiplicity_audit](../2026-12-27_w6_multiplicity_audit/README.md) mentions a correction (PR #20, 29 Dec 2026).

Updated 1 Jan 2027: `harness.py`, `wheel_vm.py`, `probes.py`, `table.py`, `build_data.py`, `TABLE.toml` copied from the lab (latest main); added `TABLE_DIGEST.md`. Only paths (`VOYNICH_ROOT` relative) and the name of the verifier role in `TABLE.toml` (`verified_by`) were changed.
