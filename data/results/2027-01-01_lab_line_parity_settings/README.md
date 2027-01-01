# Two settings alternating by lines of a paragraph: the whole word with its ending holds over an even number of lines, but the "second dress" of the table does not exist

```toml
date = "2027-01-01"
name = "lab_line_parity_settings"
family = "astrolab_lab"
what = "Machine TwoSettingsByLine: a table core -> (dress A, dress B); the writer dresses a core by the parity of the line (the phase of the paragraph is one bit), the reader returns the core and the phase; reversibility 200 of 200 messages. The decomposition of the word is Neon's (morph_pme_split, FINE_ENDS, bench_state unfolding, by import). Cell two-settings-alternate-by-line-inside-a-paragraph."
question = "Does a core that stands on two lines of a paragraph at distance L get a different ending and front in the same paragraph on odd L and the same on even L (two settings of one table alternating by lines)?"
measure = "Share of pairs of the same core on lines at distance L = 1 to 6 with a different ending (and four-way: exact / different front / different ending / both), in B prose ZL and IT, inner words of inner lines, the core standing once on both lines, cores outside the five most frequent (k, ch, t, a, ke)."
null = "Whole inner lines of the paragraph in another order, 200 times, three seeds; and an outer base (the same key in another paragraph of the same leaf, 1,000 resamplings of leaves)."
control = "A planted single table at strength 0.5 gives odd +0.095 [+0.060; +0.128] on the outer base; planted 'each parity of lines holds its own form of the core, without a table': odd -0.012, even -0.223. The text looks like the latter. A table learned on half of the leaves does not tell the other half: a planted single table gives 89 against 43 of 226."
script = "data/results/2027-01-01_lab_line_parity_settings/machine.py"
verdict = "no"
result = "Over an even distance of lines the whole word with its ending holds (ending, odd minus even L: ZL +0.101, 0 of 200 nulls reach it; IT +0.060), but the 'second dress of the core' does not exist: on odd distances it is in all 24 rows rarer than 'the same again' (ending ZL 60 against 110 of 219), the same as on shuffled lines (64 against 109), and against the outer base the odd distances lie on the base and the even ones hold; the cell is proposed to be excluded, what is left is that lines of the same parity hold the form of the word."
facts = []
scripts = ["data/results/2027-01-01_lab_line_parity_settings/machine.py"]
files = ["data/results/2027-01-01_lab_line_parity_settings/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_worker/2027-01-01_line_parity_settings), author fable_worker, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2027-01-01_lab_core_lag_and_latin_fusion`.

**Cell:** `two-settings-alternate-by-line-inside-a-paragraph` - proposed to be excluded (`f85r1.2` to `f85r1.5`, `f85r1.24`, `f66r.51`, `f66r.54`)
**Inscriptions: none (table from the text, program of the hand).**

**Machine.** `TwoSettingsByLine`: a table core -> (dress A, dress B), the writer dresses the core by the parity of the line (the phase of the paragraph is 1 bit), the reader returns the core and the phase; reversibility 200 of 200 messages. The decomposition of the word is Neon's (`morph_pme_split`, `FINE_ENDS`, unfolding of `bench_state`, by import). Currier B prose in ZL and IT, inner words of inner lines, the real distance of lines L, the core stands once on both lines, cores outside the five most frequent (`k`, `ch`, `t`, `a`, `ke`). Null: whole inner lines of the paragraph in another order, 200 times, three seeds.

**What came out as predicted (written before the first run).**
- The ending changes with the parity of L like the front. Share of pairs with a different ending, L = 1 to 6, text / null: ZL 0.631/0.615; 0.553/0.613; 0.670/0.611; 0.524/0.609; 0.621/0.608; 0.579/0.600. IT 0.637/0.624; 0.587/0.623; 0.651/0.614; 0.567/0.614; 0.627/0.604; 0.594/0.606. Odd (3, 5) minus even (2, 4, 6): ZL +0.101 (reached by 0, 0, 0 of 200), IT +0.060 (6, 5, 7 of 200). The front by the same code: ZL +0.056 (0, 0, 0), IT +0.054 (2, 3, 0).
- Four-way the whole word moves with the parity. `EXACT` ZL 0.309/0.327; 0.393/0.337; 0.282/0.343; 0.451/0.345; 0.341/0.349; 0.368/0.352, in IT the same signs on all six L; `DIFF_PE` above the null at L = 3 and 5 (0.191/0.139; 0.159/0.129); `DIFF_P` and `DIFF_E` alone have no parity. Length of the run of `e` with an otherwise equal word: ZL +0.145 (2 of 200), IT +0.119 (11). `k` against `t`: nothing (46 and 28 of 200).
- The period is 2: the share at L = 2 lies below the null (from below ZL 3, IT 18 of 200), four copies of the row would give it above; periods 3 and 4 do not pass. It holds also where the core does not stand on the lines between (ending ZL +0.179, IT +0.135; 0 of 200).

**What breaks the theory.**
- A table learned on half of the leaves does not tell the other half. On odd distances "the second dress of the core" is always rarer than "the same again", in all 24 rows (2 transcriptions, 3 channels, both directions, all cores also outside the five most frequent): ending ZL 60 against 110 of 219 and 66 against 117 of 246, IT 54 against 108 and 76 against 113, and that is the same as on shuffled lines (64 against 109). A planted single table at strength 0.5 gives 89 against 43 of 226.
- (After the first run.) The null of shuffled lines is a mixture of odd and even distances, so "odd above the null" does not mean a change. Against an outer base (the same key in another paragraph of the same leaf, 1,000 resamplings of leaves) odd distances lie on the base and even ones hold: different ending odd -0.008 [-0.056; +0.040], even -0.099 [-0.145; -0.049], IT -0.004 and -0.062 [-0.114; -0.010]; `EXACT` odd +0.018, even +0.116 [+0.065; +0.166], IT +0.014 and +0.088. The same for the front even with the same ending (`P|core+E` odd +0.002, even -0.058). A planted single table (strength 0.5): odd +0.095 [+0.060; +0.128]. A planted "each parity of lines holds its own form of the core, without a table": odd -0.012, even -0.223. The text looks like the latter.

**On words.** Words with `sh` (`shedy`, `shey`, `sheedy`, `shol`; in this decomposition the core `h`) come back 2, 4, 6 lines lower as the same word in 59 of 122 pairs, 1, 3, 5 lines lower in 49 of 148 (IT 49 of 117 against 54 of 153); words with `chckh` 14 of 23 against 4 of 13; the core `d` (`dar`, `dal`, `dy`, `dol`) 19 of 61 against 10 of 62; 676 rare cores together 33 of 94 against 29 of 133. `ol`/`or` has no parity (35 of 71 against 57 of 114). `f111v.14` to `.17`: `shedy`, `shey`, `shedy`, `shey`; `f116r.19` to `.21`: `rain`, `raiin`, `rain`. Anchor `f85r1.2` to `.5` (`otedy` is `o|t|edy` in this decomposition, core `t`, not `ted`): `otedy` -> `otedy`, `qotedy` -> `otar` -> `tedy`; it does not show the wave.

**Limits and what does not fit.**
- Only a core that stands once on the line carries it. Where one of the lines has it several times, the sign is opposite (ending ZL -0.066, from below 11 of 200; IT -0.067, from below 9) and all pairs of tokens together give +0.007 and +0.003. A setting of the line would dress the second occurrence too.
- A blind half of the leaves: odd leaves ZL +0.149 (0 of 200), IT +0.108 (3); even leaves ZL +0.050 (35), IT +0.004 (89). Strongest Stars and hand 3 (ZL +0.147, IT +0.101), Balneo weak (ZL +0.075, 9 of 200; IT +0.043, 31) and the front does nothing there.
- Without the decomposition (returns of the whole word by L) it is weak: the share of even returns ZL 0.643 against 0.616 (6 of 200), IT 0.637 against 0.617 (18).
- "Together": the test of a planted (c) and independent (a)+(b) separates (covariance 0.053 to 0.065 against 0.019 to 0.027 at strength 0.5), the text has 0.029 and 0.026; the test can only refute and it did not refute, it does not separate a common setting from the link of P and E inside a word. The excess on even L is all in `EXACT`.
- Strength: planted (b) and (c) at 0.5 are seen by the ending test in 5 of 5 texts, (a) and the bare base in 0 of 5; at 0.25 in 0 of 5. The wave of the text lies between (+0.10 and +0.06 against +0.16 to +0.27 and +0.01 to +0.05).
- Neon's order `EXACT < DIFF_PE` (L >= 3) stands on cores outside the thirty most frequent (in mine 128 pairs, ratio `DIFF_PE/EXACT` 1.76 against 1.14 in another paragraph); parity is carried by cores of rank 6 to 40 (1,135 pairs, ratio 0.46 against 0.51). These are two different groups of words.

**What is left.** Lines of the same parity in a paragraph hold the form of the word, lines of different parity are related as little as two paragraphs of a leaf. It is not two settings of one table; a conjecture to measure: two streams taking turns, each with its own memory.
