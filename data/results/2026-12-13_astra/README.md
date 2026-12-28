# Displacements on the wheel and projected word positions

```toml
[rodina]
id = "astra"
datum = 2026-12-13
title = "Displacements and repeated inputs on f57v"
description = "Tests of projected positions, moving pointers, repeated groups and Latin17 recovery."
zdroj = "Local readings, measured slots and simulated controls"
listy = ["positions", "2026-12-13_qo", "2026-12-13_counts", "2026-12-13_motion", "2026-12-13_phase", "2026-12-13_delta"]
soubory = ["tests_run.txt"]
verdikt = "weak"
vysledek = "The same inputs can give different outputs. Reordered controls often pass the same constraints."
fakta = ["I449", "I450", "I451", "I452", "I453", "I454", "I455", "I456", "I457", "I458", "I459", "I460", "I461", "I462"]
vyplneno = "14 Dec 2026"
```

[Measurements I449 to I462](../../../docs/FACTS.md) cover six experiments. The displacement folder includes [the five-line replay and controls](2026-12-13_delta/SEAM.md).

**Verdict: no** for the adjacent-word Latin17 reader. **Undecided** for the physical interpretation of the wheel. The offset reduction is conditional on the cuts and equality constraints below. All examples and controls are exploratory.

**Hypothesis.** A letter could specify the change from one position to the next. I tested this at two different levels. The first projects a whole word to one position. The second uses a physical displacement for each movement, allowing several movements per word.

**Files.** Scripts are local to each experiment. Run them from data/ with the project environment. The source revision was ff89720e.

| Experiment | Question | Outcome |
|---|---|---|
| [Projected positions](positions/README.md) | Does the difference between adjacent projected words read as Latin? | No held-out separation from all controls |
| [Alternate labelling and gaps](positions/SECOND.md) | Does a learned alphabet or a different segmentation help? | No supported reading. Some matching strings cross different gaps |
| [qo](2026-12-13_qo/README.md) | Can different spellings share input residues? | Examples exist |
| [Slots](2026-12-13_counts/README.md) | Can we work on the 68 measured places? | Defines the cut tables and limitations |
| [Motion](2026-12-13_motion/README.md) | What happens when the outer pointer moves? | Some paths converge. Weak prediction |
| [Cycle](2026-12-13_phase/README.md) | Can identical physical movements repeat qokeedy? | Yes under a particular offset |
| [Displacements](2026-12-13_delta/README.md) | Does one rule predict other fragments? | No supported Latin key. The short counterexample is sensitive to transcription |

[Reader's guide](../../../remotefox/astra/README.md). [Local test output](tests_run.txt). Rebuild the test binary and run the suites in separate interpreters to isolate experiment modules.

~~~sh
A=results/2026-12-13_astra
P=$A/2026-12-13_phase
export PYTHONPATH=$A/2026-12-13_delta:$P:$A/2026-12-13_motion:../scripts
export TWO_BINARY=$(mktemp -d)/two
g++ -std=c++17 -O3 "$P/two.cpp" -o "$TWO_BINARY"
for f in "$A"/2026*/test_*.py
do
    python3 "$f" || exit 1
done
~~~
