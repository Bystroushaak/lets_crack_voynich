# 2026-11-01 vm2_gate

```toml
name = "vm2_gate"
date = 2026-11-01
family = ""
what = "VM2 gate: profile legacy (the old VM through macros of eight instructions) against the old VM, three tiers"
question = "Does the VM2 core with today's opcodes as macros do exactly what the old VM (wheel_vm.c) does? Gate = 0 differences; a difference fixes the macro, not the reference."
measure = "Tier 1: transition tables LETTER and WORD (for wave 1 also WORD0) against the tables of the old VM (the oracle exports compile_letter and word_map, wheel_vm.c compiled unchanged). Tier 2: writing Latin on f66r, the units of every word and the number of letters, or the same rejection. Tier 3: reading back, letters and the state before and after every word identical, the value of the word ending within 1e-9 relative."
null = "None (agreement, not a measurement)."
control = "Probe before the run: one program of the human space identical on f66r; a sample of every 499th program of the human space and of two batches of wave 1 in all three tiers identical. The copy of vm_decode in the oracle (because of the value of the word ending) is compared with the own decode of the old VM every 25th program."
script = "scripts/vm2/gate.py"
scripts = ["scripts/vm2/gate.py", "scripts/vm2/oracle_vm1.c", "scripts/vm2/legacy.py", "scripts/vm2/macros.py", "scripts/vm2/vm2.c"]
commit = "f16ccd65"
verdict = "holds"
result = "holds: 0 differences in all three tiers. Tables: 395,280 programs (10,368 machines of wave 1, 384,912 combinations of the human space), 260,393,448,288 items. Writing: 72,180 programs, 21,026,700 words. Reading back: 72,740 programs (wave 1, 61,812 live ones of the human space, 560 on the plants of wheel_vm_known), 20,876,380 words, letters, states and the value of the word ending identical."
facts = []
files = ["vm2_gate_tables_0_run.txt", "vm2_gate_tables_1_run.txt", "vm2_gate_forward_run.txt", "vm2_gate_decode_0_run.txt", "vm2_gate_decode_1_run.txt"]
data_in_git = true
filled = "by hand (agent vm2_core, 1 Nov 2026)"
```

**What is compared.** A program of the old VM (image `wheel_vm.assemble`) translated into VM2 (`scripts/vm2/legacy.py`: static registers as holes, cursor as state, today's opcodes as macros of eight instructions `scripts/vm2/macros.py`) on the world, page and scorer of the old `Machine` (one reading of a word `Page.canonical`, first reading of a piece, old views). The reference is the old VM itself: `scripts/vm2/oracle_vm1.c` `#include`s `scripts/wheel_vm.c` unchanged and exports the loops `compile_letter` and `word_map`; writing goes through the old `Machine.forward`.

**Set.** Tier 1: wave 1 = 216 batches × 4 programs (direction, sense) × 17 alphabet starts, WORD0 for all 10,368 machines on the events of f66r; human space = all 384,912 combinations of `wheel_vm.HUMAN_AXES` with the unit `letter` (also the dead ones; the twin `verbose` has the same tables, the unit only changes the sections of the page) × 17 starts, `1|2|3|4` × D2 ∈ {0, 5, 34, 67}. Tier 2: all 10,368 machines of wave 1 (Latin of the plant in the word lengths of f66r and also by words; verbose one letter per word) and all 61,812 live programs of the human space at a drawn setting (start, D2, B per line, marks; seed 1101). Tier 3: f66r (wave 1 and the live human space at the same draw) and the plants `wheel_vm_known` (his seed and order of draws, three phases, the whole space of the true program, text and random words, setting written during encryption).

**Result (holds).** 0 differences.

| tier | programs | compared | differences | time (12 processes, x86) |
|---|---|---|---|---|
| tables LETTER / WORD / WORD0 | 395,280 | 260,393,448,288 items | 0 | 1,465 + 1,627 s |
| writing | 72,180 | 21,026,700 words | 0 | 103 s |
| reading back | 72,740 | 20,876,380 words | 0 | 1,625 + 1,576 s |

Rejection on both sides did not occur in the set (neither the old VM nor VM2 rejected any program, no write was `Unwritable`). Speed of the native reading back on the same set (one core): old VM 1,059 to 1,084 words/s, VM2 3,331 to 3,358 words/s.

**Limits.** The old VM does not export the value of the word ending; it is compared with a copy of its `vm_decode` in the oracle (the same code, one more output), the copy is checked against the original every 25th program. On D2 tier 1 is a sample of 4 values (in tiers 2 and 3 a draw). The unit `verbose` in tier 1 only through the twin. The agreement holds for the profile legacy; another alphabet profile (all readings of a word, `sh`/`ch` as signs of the wheel) is another grid, not the same gate.

**Files.** `vm2_gate_tables_0_run.txt`, `vm2_gate_tables_1_run.txt` (tier 1 in two parts, `--part 0/2`, `1/2`: every second task), `vm2_gate_forward_run.txt`, `vm2_gate_decode_0_run.txt`, `vm2_gate_decode_1_run.txt` (printouts), `*_err.txt` (progress).
