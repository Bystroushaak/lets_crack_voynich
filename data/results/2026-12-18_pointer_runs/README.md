# Does uninterrupted motion favour the manuscript order? (I603)

```toml
datum = "2026-12-18"
jmeno = "pointer_runs"
rodina = "astra"
co = "Set the disc once and read until the first failure in recorded and shuffled passages."
otazka = "Does I599 carry enough state to distinguish the recorded order across several gaps?"
mira = "Words reached beyond the second, survival by length and complete passages."
nula = "All within-passage orders keeping the first word, first two or first word and every initial. Joint totals by convolution and 19999 draws."
kontrola = "I594, two transcriptions, firm agreement, true line starts, unknown initial phase and synthetic I599 messages."
skript = "data/results/2026-12-18_pointer_runs/survival.py"
verdikt = "open"
vysledek = "124/930 ZL runs finish vs 121.40 after shuffling. Beyond the second word 589 vs 557.25, tail 0.0943. With the first two fixed 589 vs 586.41. Random-phase planted messages read from zero finish 503 vs 179.32."
fakta = ["I603"]
commit = "b6d9fc99"
skripty = ["data/results/2026-12-18_pointer_runs/check_runs.py", "data/results/2026-12-18_pointer_runs/distribution.py", "data/results/2026-12-18_pointer_runs/fast.py", "data/results/2026-12-18_pointer_runs/initial.py", "data/results/2026-12-18_pointer_runs/repeats.py", "data/results/2026-12-18_pointer_runs/runs.py", "data/results/2026-12-18_pointer_runs/survival.py"]
soubory = ["curves.tsv", "distribution.tsv", "initial.tsv", "initial_curves.tsv", "loop_plan.md", "orders.tsv", "phase_plan.md", "phases.tsv", "plan.md", "plants.tsv", "repeated_words.tsv", "repeats.tsv", "reproduce.sh", "summary.tsv"]
data_v_gitu = true
vyplneno = "18 Dec 2026"
```

[Walkthrough](../../../remotefox/astra/working_machines.md#can-the-wheel-tell-the-order-of-the-words) ·
[Initial plan](plan.md) · [Unknown start](phase_plan.md) · [Repeat follow-up](loop_plan.md)

## Reading rule and sample

Freeze the three exact contacts in [I599](../2026-12-18_pointer_distance/README.md).
Start once at phase zero, admit all four initial pointers, keep all
written gaps active and carry the last pointer, slot and disc position
on each surviving path. Stop at the first word for which no path
survives. Each reported prefix has a continuous path from the start.
This measures reach, regardless of ambiguity.

Use eligible paragraph lines of at least four words in the I588 sample.
Exclude numbered folios 40, 58, 80 and 108 used to fit earlier choices,
plus 54, 57 and 107 used for examples. The table and rules were
developed with knowledge of the manuscript. ZL and IT transcribe the
same work. These are exploratory comparisons.

* **Line starts.** Keep the entire line, including individually
  unreachable words. The q contact looks at the actual following
  initial in each order. Only 2 of 3,269 ZL lines finish, f32r.8
  and f35v.13. The shuffled expectation is 1.63. IT gives 1 of
  3,368 against 1.30. The minimum length and excluded folios
  differ from the earlier all-line counts.
* **Runs.** Select every maximal consecutive block of at least
  four words whose separate path sets are nonempty and invariant
  to the next initial. Select before testing any gap. Never
  concatenate blocks or move the start after a failure.
* **Firm runs.** Keep ZL runs whose spellings and positions agree
  with IT and whose internal spaces are dots in both sources.

## Where the reader stops

Keep the first word fixed and permute the rest. The primary statistic
adds one point for each word reached after the second. For example,
reaching five words gives three points. The tail is the probability
of meeting or exceeding the observed score under independent uniform
permutations within passages.

| I599, phase zero | Passages | Points | Mean shuffled | Upper tail | Complete | Mean complete shuffled |
|---|---:|---:|---:|---:|---:|---:|
| ZL runs | 930 | 589 | 557.25 | 0.0943 | 124 | 121.40 |
| IT runs | 854 | 546 | 517.06 | 0.1012 | 116 | 116.75 |
| Firm runs | 377 | 244 | 235.08 | 0.2765 | 54 | 59.67 |
| ZL runs, first two words fixed | 930 | 589 | 586.41 | 0.4553 | 124 | 123.47 |
| ZL runs, first word and all initials fixed | 930 | 589 | 589.64 | 0.5296 | 124 | 129.76 |

The first gap accounts for much of the apparent advantage. In ZL,
565 runs reach word two against 533.94 expected. At word three,
312 survive against 309.33. Only one reaches word eight against
1.44. The earlier I594 comparison gives 528 points against 490.09
with just the first word fixed and 528 against 525.37 with two fixed.

Of the 930 ZL runs, 516 cannot finish in any order with their first
word fixed and 31 always finish. Among the remaining 383 runs, 93
finish in the actual order against 90.40 expected. The upper tail
for the number completed is 0.3817. On f81r.22 the first eight
words finish in 2,112 of 5,040 indexed orders, or 352 of 840
distinct orders because `ol` occurs three times. Word nine fails.

## Could a wrong initial phase conceal the effect?

Allow any of the 17 starting positions once per order. The best
uninterrupted length is checked against 17 independent readings.
Completion rises to 328 ZL runs against 319.05 shuffled, 299 IT
against 304.21, and 146 firm against 145.65. With the first two
words fixed, ZL gives 1,298 points against 1,304.89.

[Known-input messages](plants.tsv) use the lengths of the 930 ZL
runs. For each word independently, draw one input group from the
pool of individually unique word occurrences. Draw the initial
pointer uniformly and use the same I599 writer with active gaps.
The resulting spellings can differ from the sampled words.

| Synthetic text | Reader starts | Complete | Mean complete shuffled |
|---|---|---:|---:|
| Phase zero | Zero | 930 | 219.61 |
| Random phase | Zero | 503 | 179.32 |
| Random phase | Any one phase | 930 | 415.67 |

None of 19,999 joint draws reaches the recorded primary score in
these three controls. A separate random shuffle of the manuscript
runs scores 524 against 557.25 expected. The test can detect the
writer under these generated inputs. Their distribution, perfect
spelling and active gaps limit the historical inference. A weak
result for I599 leaves other machines and other gap rules open.

## Repeated words

On f89v1.14, `ykeey ykeey` uses P2 with 16 16 1 4 16 twice.
Each copy ends on P2 at 16 with phase zero. The first six words
pass in 8 of 120 orders with the first fixed. Both orders preserving
initials work. The last word `chody` itself has two paths there.

After inspecting this example, count adjacent equal words with at
least one stable path whose identical repetition leaves the full
state unchanged from phase zero. Here the control permutes **all**
positions within each line. ZL has 20 such pairs against 31.73
expected. IT has 20 against 22.07. Excluding one-sign words after
inspecting the discrepancy gives 20 against 22.94 in ZL and 20
against 19.46 in IT. This gives no consistent excess of repetitions.
[Counts](repeats.tsv) · [Word locations](repeated_words.tsv).

## Reproduce

From the repository root with the project environment active, use a
fresh directory for the output.

```sh
export PYTHONPATH="$PWD/scripts" && cd data/results/2026-12-18_pointer_runs && sh reproduce.sh "$(mktemp -d)"
```

* [Prefix histograms](orders.tsv) encode length and indexed permutation
  count. The dynamic program counts every possible continuation at a
  failed branch. Identical remaining words are counted by multiplicity.
  [Distribution](distribution.tsv) combines the per-run probabilities
  by direct floating-point convolution. Tails are rounded to nine
  decimal places. A displayed zero may be below that precision.
* [Phase-zero scores](summary.tsv) and [curves](curves.tsv) use
  19,999 draws for the columns `ge`, `le` and `full_ge`. Expectations
  are calculated from the histograms. [Unknown phase scores](initial.tsv),
  [curves](initial_curves.tsv) and [planted phase settings](phases.tsv)
  use the same conventions.
* [Checks](check_runs.py) compare 21,316 observed prefix lengths
  against a second traversal, full readings against the I599 reader,
  and 390 short histograms against explicit permutation enumeration.
