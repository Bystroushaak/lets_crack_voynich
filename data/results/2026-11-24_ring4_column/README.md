# 2026-11-24 ring4_column

```toml
name = "ring4_column"
date = 2026-11-24
what = "Ring 4 of the f57v wheel (36 items) against the column of signs of f66r (34) and the column of f49v (26): is ring 4 a sequence written in the same alphabet as the columns (a key, the order of settings), and is it the same sequence?"
question = "Does ring 4 share with the f66r or f49v column a longer common subsequence, a longer common stretch or more agreeing positions than ring 4 with shuffled items gives? Does it behave as a key in order (the i-th item ↔ the i-th line of f66r)?"
measure = "Longest common subsequence, longest common stretch, number of agreeing positions, always the best over every start and both directions of the circle; inventory and frequencies; post hoc the most items that a window of six items of the ring shares with a window of six signs of the column; key in order: number of lines of f66r one of whose words contains the i-th item."
null = "The same code with the items of ring 4 shuffled (multiset kept), 2000× (key in order 500×); best over starts and directions also in the null."
control = "none: without planted text; a comparison of sequences against shuffling"
script = "workbench/b0/2026-11-24_sloupec/ring4_column.py (an exploratory probe, without box.report)"
commit = "see git log"
verdict = "no: ring 4 is not the same sequence as the column of f66r or f49v; the key in the order says nothing (saturated by one-letter marks)"
result = "f66r: subsequence 13 against 12.3 (p 0.38), stretch 3 (p 0.19), agreeing positions 4 against 5.2; f49v: subsequence 10 (p 0.66); post hoc best window 5 of 6 (`d 170 e f s y` / signs 17–22 `y o d s f e`), a shuffled ring ≥ 5 in 15 %; key 24 of 32 lines against 22.9 (p 0.15); column f66r against f49v subsequence 13 against 11.2 (p 0.026, one of nine numbers)"
facts = ["I393"]
files = ["ring4_column_run.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree sloupec_1124), 24 Nov 2026"
```

**Question.** RemoteFox on 24 Nov 2026 (wheel agent's chat) on the agent's reasoning "ring 2 is the alphabet as a scale, ring 4 is a sequence written in that alphabet (key, order of settings), just like the f66r column": "very interesting thought. definitely verify it." The reasoning is the agent's, not his.

**Result.**

- **Ring 4 against the f66r column** (circle, every start, both directions; null 2000 shuffles of the ring):
  - longest common subsequence 13, null mean 12.33, max 16, p 0.38;
  - longest common stretch 3, null 2.19, p 0.19;
  - agreeing positions 4, null 5.23.
- **Against the f49v column:** subsequence 10, null 9.77, p 0.66; stretch 2 (p 0.94); agreeing positions 4 (p 0.79).
- **Inventory** (ring 4 / f66r / f49v):
  - `l` 5 / 1 / 0, `o` 2 / 5 / 4, `f` 1 / 4 / 1, `s` 4 / 2 / 1, `e` 1 / 1 / 4;
  - only on the ring are the multi-sign items `teodar`, `otodal`, `sheky`, `oteeody`, `aiin`, `ar`, `as` and further `m`, `v`, 170, 171';
  - only in the f66r column are `sh`, `air`, 169, 172, 195; only in the f49v column 140, 164, 192;
  - as multisets ring 4 shares with the f66r column 17 items of 34, with f49v 12.
- **Post hoc** (seen by eye only after looking, `d 170 e f s y` against `d s f e 172 x`):
  - the most, 5 of 6, is shared by the pair ring 4 `d 170 e f s y` / signs 17–22 of the column `y o d s f e` (`f66r.32` to `.37`), not the eye-seen `d s f e 172 x` (signs 19–24, shares 4);
  - a shuffled ring reaches ≥ 5 in 15 % of draws;
  - by eye also noticed `x l r 171' ar o` against the end of the column `x t o 195 l r` (shares 4).
- **Key in order** (the i-th item of the ring ↔ some word of the i-th line of f66r, `f66r.50` onwards): 24 of 32 lines, null 22.9, max 25, p 0.15. Single-letter marks (`o`, `l`, `d`, `y`) find a word in almost every line, so this measure says nothing.
- **In addition the f66r column against the f49v column** (f49v as a circle): subsequence 13 against 11.17, p 0.026. It is one of nine numbers of this table, weak.

**Limits:**
- An item or sign is one symbol as written (`aiin`, `teodar`, `sh`, `@170;`). A decomposition into signs and reading 170/172 as one sign were not tried.
- The columns are read from top to bottom. f49v is taken as a circle when compared with the f66r column, although it is not a circle; the null does the same.
- Key in order only against the lines of f66r, not against the words of other pages.
- Without planted text.

**Files:** `ring4_column_run.txt`.

**Command** (from `data/`, W = `../workbench/b0/2026-11-24_sloupec`):

```
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/ring4_column.py > results/2026-11-24_ring4_column/ring4_column_run.txt
```
