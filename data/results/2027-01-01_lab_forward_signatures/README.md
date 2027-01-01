# forward_signatures: hands on the drawn wheel judged by the text they write when run forward

```toml
date = "2027-01-01"
name = "lab_forward_signatures"
family = "astrolab_lab"
what = "Twelve hands from five machines (writers only, imported) run forward on the drawn wheel f57v over Latin (Egerton 747, Trotula, De Balneis folded to 17 letters), the same Latin with shuffled letters and uniform letters, and judged by the seam of the text they write (mutual information between the last unit of a word and the first of the next, against the same text with the words of lines shuffled). Cell seam-as-the-state-between-two-turning-discs-forward-run."
question = "Theory 8: a hand is judged not by how many words of the book it writes but by how the text behaves that it writes with the drawn wheel. A hand whose piece depends also on where the second turning disc stopped produces a seam from any input, only one step and only forward; a hand whose piece depends only on the disc just set does not."
measure = "Seam = I(last unit of a word; first unit of the next) in a line, against the same text with shuffled words of lines, in mbit: forward / backward / over two words; units of the canon; also the share of AA and ABA and the endings and hapaxes of the text written."
null = "The same text with the words of its lines shuffled; 100 wheels with the items dealt matched with the same hand table; uniform letters and Latin with shuffled letters as inputs; Currier B by the same code."
control = "On B the code returns +252 mbit (in glyphs +232, ratio of the raw directions 15.0), backward +1, over two words +3, AA 0.92 %; B with shuffled lines +3.5. mutual_bits = Neon's mi_bits; the writer is the writer of knife_between and its reader reads in one way (50 messages). On the 637 words of the clean pages the sd of the shuffle is 17 to 28 mbit (B alone +163): a seam below 70 mbit is not evaluable there."
script = "data/results/2027-01-01_lab_forward_signatures/machine.py"
verdict = "open"
result = "A knife between two turning discs (a readable table with 2 pieces per word, discs held in a quarter) makes from uniform letters a seam of the size of B (+219 mbit, forward only, one step only) and zero once the state is cut off; but a hand without a state makes from Latin a seam of the same shape (+142 to +242), and the copy nearest makes it from uniform letters without a knife between the discs (+231 to +308): the seam does not prove a state between the discs, the cell stays open as a possible step, not a forced one."
facts = []
scripts = ["data/results/2027-01-01_lab_forward_signatures/machine.py"]
files = ["data/results/2027-01-01_lab_forward_signatures/run.txt", "data/results/2027-01-01_lab_forward_signatures/tables/"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_worker/2027-01-01_forward_signatures), author fable_worker, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2026-12-31_lab_dial_table`, `2026-12-31_lab_knife_between`, `2027-01-01_lab_self_setting`, `2027-01-01_lab_dial_count`, `2026-12-27_lab_r2r4_rotor` and `2027-01-01_lab_em_seam_anatomy_and_chain_pme` (the chain reaches `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`). The hand tables are in `tables/`. Running it needs CP-SAT (`ortools`, not in the project venv) and `PYTHONPATH=scripts` for `box`.

**Cell:** `seam-as-the-state-between-two-turning-discs-forward-run` - added, open (`f66r.51`, `f66r.54`)

**Inscriptions: from the drawing.** The inscriptions, angles and marks of f57v are constants from `box.wheel`; nothing is chosen on the rings, the solver only searched for a readable table of the hand. Since the last machine: 0 measurements. RemoteFox, 31 Dec 2026 (chat of fable_astrolab): "hey, the wheel, its geometry, texts and degrees of freedom are clearly given, we are looking for how it was used"; 14 Nov 2026 19:41 (desk, `kde_jsme.md`): "the seam is obviously an imprint of a state". The theory and the change of the judge are fable_astrolab's, not his.

**Question (theory 8).** A hand is judged not by how many words of the book it writes but by how the text behaves that it writes with the drawn wheel from Latin (Egerton 747, Trotula, De Balneis in 17 letters), from the same Latin with shuffled letters and from uniform letters. The claim: a hand whose piece depends also on where the second turning disc stopped produces a seam from any input, only one step and only forward; a hand whose piece depends only on the disc just set does not. Twelve hands from five machines (writers only, by import), copy of the sign of the row `first` / `random` / `alternate` / `nearest`, 1 to 3 pieces per word, line lengths of B prose, 5 texts per cell. `f66r.51`: `sair shekey qokeedar okal okedy qokeedy qokal okedy qokshd`.

**Detail (`kb.mixed10`: a readable table, discs held in quarter 1, 2 pieces per word).** Disc 4 on `y` copies `eodar` and the word ends. The next word starts with disc 3 on `x`: the mark `@172` of r3:25 now lies on `teodar` (r4:29), the word starts `teodar-`. If disc 4 had stayed on `k` (writing `aii`), the same `x` gives `sheky`; on `o` it gives `x`. The end of a word and the start of the next share a single thing, the position of disc 4. A line: `lkeeoleodar teodarp tchey fiin chedaiinlkeeol oteyyf iineodar chedaiinar`.

**Numbers** (seam = I(last unit of a word; first unit of the next) in a line over the same text with shuffled words of lines, mbit: forward / backward / over two words; units of the canon):

| 2 pieces per word, copy `first` | uniform letters | shuffled Latin | Latin | AA / shuffled, % |
|---|---|---|---|---|
| **Currier B by the same code, ZL and IT** | | | **+252 / +1 / +3 and +235 / -1 / +3** | 0.92 / 0.92 |
| `kb.mixed10` (10 cells of 34 between the discs) | +219 (216 to 220) / -3 / -3 | +208 / -3 / -3 | +396 / +31 / +30 | 0.23 / 0.26 |
| `kb.mixed6`; both readable tables with the state cut off (copy `random`) | +159 / -2 / -2; 0 and -1 | +173 / -3 / -3 | +349 / +22 / +25 | 0.30 / 0.30 |
| `kb.one.1`; `kb.cell.1` (knives between the discs without a reader) | +55; +24, backward and lag 2 zero | +73; +44 | +147; +98 | like shuffled |
| `dt.letter` (no state), 2 pieces; 3 pieces | 0; 0 | 0; -1 | +142 / +15 / +17; +242 / +6 / +11 | 0.29 / 0.80 |
| `dt.letter`, copy `nearest`, 3 pieces | +273 / +15 / +16 | +292 / +18 / +20 | +510 / +26 / +32 | above shuffled |
| `dc.best`; `ss.thread` (1 piece); `rotor` | 0; 0; +8 | 0; 0; +10 | +23; 0; +20 | like shuffled |

**The drawing against dealt wheels** (100 wheels `matched`, the same table of the hand): a seam only forward and only by one step the hand has on every wheel. The size for tables not chosen on the drawing lies inside the dealt ones (`kb.one.1` +55 against +32 to +131, 73 of 100 equally high; `kb.cell.1` 48 of 100). The readable table the solver chose on the drawing, therefore separately: six readable tables of the drawing +122 to +219, eight dealt wheels with a readable table of their own +59 to +153. They overlap, the drawing rather higher, undecided. The seam is a property of the hand, not of the drawing.

**Control and limits.** On B the code returns +252 (in glyphs +232, ratio of the raw directions 15.0), backward +1, over two words +3, AA 0.92 %; B with shuffled lines +3.5. `mutual_bits` = Neon's `mi_bits`; the writer = the writer of `knife_between` and its reader reads in one way (50 messages). On the 637 words of the clean pages the sd of the shuffle is 17 to 28 mbit (B alone +163): a seam below 70 mbit is not evaluated there. The prediction of the head: the shape came out, the size did not (I expected 5 to 40 mbit for a readable table and below 30 from Latin for a hand without a state). One table per hand; the order of letters on the row drawn at random; the seam measured on units, not on whole pieces.

**Reading.**
- The first half of the theory holds, with conditions: a knife between the discs gives from uniform letters a seam of the size of B, only forward and only by one step, and after cutting off the state zero. Only with an even number of pieces per word (with 1 and 3 pieces every second word starts with a different disc: +236 / +170 / +96) and only when the disc stays in a quarter: a knife between two turning discs sees only their mutual turn, with copy `random` the seam for one knife is exactly 0 and for a readable table +23.
- The second half falls twice. A hand without a state writes from Latin a seam of the same shape (+142 to +242) and with shuffled letters zero: it is made by the language running across the word boundary. And copy `nearest` makes it from uniform letters without a knife between the discs (+231 to +308): the state is the position of the same disc. The seam therefore does not prove a state between the discs; the cell stays open as a possible step, not a forced one.
- `AA` nowhere above the shuffled lines (`oteeody oteeody` does not occur, the discs take turns); with 1 piece per word `AA` is below and `ABA` above (1.55 / 2.93 and 4.68 / 2.85 %). Points 4 to 6 every hand has far from B (`kb.mixed10`: four most frequent endings 62 % against 90 %, hapaxes 1 % against 68 %). **Next:** tell on the text the seam from language from the seam from a state (the language one must be equally strong between neighbouring pieces inside a word).
