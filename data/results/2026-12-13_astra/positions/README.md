# Astra — reading a change of position

```toml
name = "astra_positions"
date = 2026-12-13
family = "astra"
what = "Adjacent projected positions and Latin17"
question = "Does a fixed alphabet read differences between projected word positions?"
measure = "Held-out Latin log probability per letter in hands 1, 2 and 3."
null = "200 held-out permutations of each kind with a frozen key."
control = "Latin plants and independent VM replay."
script = "data/results/2026-12-13_astra/positions/readback.py"
scripts = ["data/results/2026-12-13_astra/positions/readback.py"]
commit = "4c20cf3b"
verdict = "no"
result = "Every hand has controls scoring above the manuscript in all three comparisons."
facts = ["I449"]
files = ["readback_run.txt", "check_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result**  Every hand has controls scoring above the manuscript in all three comparisons.

**Limits**  The controls keep the fitted key. This verdict covers only the fixed order.

**Files**  [readback_run.txt](readback_run.txt), [check_run.txt](check_run.txt).

Local exploratory experiment against ff89720e. Earlier counts are in runs.md.

## Model

The tall anchor of the N4 stem (box.battery.stem_runs) gives a zero-based place on the row. Add three shifts modulo 17, one per e unit, one for presence of e-o-d and one for the ending dy from edit_digits.edit. Each pair of consecutive positions gives the forward difference plus a constant. Read that number in the fixed latin17 order. The first word supplies the starting position. A drawing, unknown unit, missing anchor or line boundary breaks the chain. Retain the first reading in box.sources, user readings where present and ZL elsewhere. The samples for hands 1, 2 and 3 cover 7780/8423, 8559/9388 and 8870/10456 transitions after the preliminary split on drawings and unknown signs.

The four free residues give 83,521 keys. allkeys.cpp exhausts them by mean log probability using the bundled Latin model. The program delta.vm2 operates on these projected positions with a 17-state register, a start position and an offset. delta_vm.py uses the short-program Universe, a flat language model, core.sections and core.forward. It verifies the projection in both directions. It does not derive the projection from the physical cuts or choose a unique spelling at a position.

## Tests and result

Training and test pages alternate in source order within each hand, beginning with training. The test only uses the chosen key. The plant draws real words for positions prescribed by the held-out Bacon text. 5% of words are redrawn from the corresponding original line without changing the state. This tests the projection and search under the proposed model. It does not preserve the manuscript's seam distribution. Control keys must cover all 17 positions with at least 11 tokens each.

All 15 original controls recover the exact key (control.txt). Three further controls (check.txt) also beat 200 fixed-key draws for each of three nulls. The nulls permute the words within a line fragment, on a page within identical first and last units, or on a page at the same tall anchor. Reported ranges are min, median, max. No significance claims.

On the manuscript, held-out scores for hands 1/2/3 are -5.0813, -5.0887 and -5.0202 bits per letter. All lie within all three null ranges (readback.txt). The f66r and f75r strings illustrate candidate keys only. No plaintext recovered. This leaves other letter orders, encodings, operators, groupings, section boundaries and languages open.

## Reproduction

Run from data/. Set A in the current shell using the following line.

```
A=results/2026-12-13_astra/positions
g++ -O3 -fPIC -shared "$A/allkeys.cpp" -o "$A/allkeys.so"
for s in delta_vm experiment check readback; do OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=../scripts timeout -s KILL 120 python3 "$A/$s.py" || break; done
```

The preliminary independent-weight search (fit.py and search.cpp) failed its Latin controls. It was never used to judge the manuscript. Build search.so analogously if needed.

## Held-out scores and limits

Verdict **no** for this reading. My projection uses the N4 anchor and the three features above. The comparison to I422, I442 and I438 concerns the change in adjacent projected positions with a fixed latin17 order. [SECOND.md](SECOND.md) also tests a fitted order.

The table reports mean log probability in bits per letter. Each cell gives minimum, median, maximum and the number strictly above the manuscript in 200 permutations of the test set. See readback_run.txt.

| Hand | Manuscript | Same seam | Same fragment | Same anchor |
|---|---:|---|---|---|
| 1 | -5.0813 | -5.1361 / -5.0618 / -4.9646 (168) | -5.1619 / -5.0687 / -4.9641 (132) | -5.1042 / -5.0629 / -5.0159 (183) |
| 2 | -5.0887 | -5.2315 / -5.1513 / -5.0283 (6) | -5.2128 / -5.1250 / -5.0396 (25) | -5.2182 / -5.1362 / -5.0433 (6) |
| 3 | -5.0202 | -5.1354 / -5.0475 / -4.9620 (38) | -5.1153 / -5.0068 / -4.9045 (138) | -5.0674 / -4.9968 / -4.9250 (167) |

These permutations freeze the fitted key. They do not include a fresh search on each draw. A positive result would require that stronger control. check.txt records held-out planted letter recovery of 91.32%, 89.98% and 90.97% respectively. The plant does not preserve the manuscript's seam distribution.
