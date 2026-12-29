# 2026-11-23 autokey_probes

```toml
name = "autokey_probes"
date = 2026-11-23
what = "Probes of the hole \"autokey onto the plaintext letter with an unknown alphabet order\": can the order and the table be found at once, can the table be found with a given order, and does a cut across the space read the manuscript"
question = "The measure recognises the truth for an autokey onto the plaintext letter; the five searches from 20 Nov did not find it. Where does the search break: on the alphabet order, on the table symbol → place, or on the word cut? And does the manuscript read with a cut where the word ending and the front piece of the next word are one symbol (`across`)?"
measure = "Planted Latin in the shape of the manuscript (eight pages, 3,815 symbols, 17 classes on the row in a secret order, hidden multiple 5): likelihood of the found one against the true table, share of letters returned back, share of symbols on the correct row. For `across`: `move_reader` with the scheme `across`, score by letter triples, margin from the null, battery (`box.battery`)."
null = "Words of a line in a different order, by the same code (2 to 4 starts)."
control = "All the probes are themselves a check with planted text (manuscript shape, without filler, without scribe errors). For `across` planted Latin without a step 1.00 letters back at 68 kinds of symbols and score by triples (at 113 kinds and with score by pairs not); with a step per page 16 of 16, with a step per line 10 of 16."
script = "probes in this folder (`given_order.py`, `soft_em.py`, `window_climb.py`, `pair_rows.py`, `across_pieces.py`; they are not components, they were run from `workbench/b0/2026-11-23_autokey/` of the thread's branch); the scheme `across` is in `scripts/analysis/slovo/move_reader.py` and `state_sweep.py`; `scripts/analysis/slovo/autokey_reader.py` arose from `given_order.py`"
commit = "see git log"
verdict = "the order of the alphabet and the table at once cannot be found from a random start (six searches, 0 successes); with the order given EM finds the table (0.97 to 0.99 letters); the cut `across` does not read the manuscript, no"
result = "without an order: 0 successful starts of more than 50, found 0.35 to 0.49 bit per symbol below the truth, 0.06 to 0.10 letters; order with two places swapped 0 of 6; with a given order starts in two levels (−4.89 and −5.37), successful 9 of 28 on eight pages and 2 of 18 on four; `across` without a step manuscript +0.074 above the nulls, dictionary 0.54 against 0.72 for planted Latin"
facts = ["I367", "I368"]
files = ["given_order_*_run.txt", "soft_em_*_run.txt", "window_climb_*_run.txt", "pair_rows_*_run.txt", "across_*_run.txt", "*.py"]
data_in_git = true
filled = "wheel agent, 24 Nov 2026"
```

**Question.** RemoteFox on 10 Nov 2026: "I set the disc to the last letter of the previous word, or something like that"; on 19 Nov: "then brute force over autokeys on X different variants". The autokey onto the plaintext letter with the alphabet on the row in an unknown order had remained since 20 Nov as a named hole: the measure recognises the truth, the search does not find it. The probes say where it breaks.

**Order and table at once: not possible.** Planted Latin, eight pages, cut `core`, hidden multiple 5.

| search | listing | found against the truth | letters back |
|---|---|---|---|
| soft EM, order from a random start | `soft_em_order_restarts_random_run.txt`, `soft_em_order_learnt_random_run.txt` | −5.38 against −4.92 | 0.08 to 0.10 |
| soft EM, true order with two places swapped | `soft_em_order_two_swaps_run.txt` | −5.37 to −5.39 | 0.07 to 0.28 (0 of 6) |
| soft EM, four places swapped; spoilt table; spoilt order | `soft_em_order_four_swaps_run.txt`, `soft_em_table_spoilt_*_run.txt`, `soft_em_order_restarts_spoilt_run.txt` | below the truth | low |
| window score, climbing | `window_climb_starts_run.txt`, `window_climb_landscape_run.txt` | −5.68 to −5.72 against −5.20 | 0.06 to 0.07 |
| window score, annealing | `window_climb_anneal_run.txt` | −5.62 against −5.20 | 0.06 |
| rows of pairs (free, Latin square) | `pair_rows_free_run.txt`, `pair_rows_latin_square_run.txt` | −5.35 against −4.91 | 0.07 to 0.09 |

The truth stands 0.35 to 0.49 bit per symbol above everything found, so the information is in the text and the search locks up: the order must fit exactly. A start from the truth holds (`window_climb_starts_run.txt`, last run: 1.000). By brute force over the orders it is out of reach (17! orders). Do not try again.

**With a given order: possible** (`given_order_*_run.txt`). EM starts fall into two levels: eight pages, `core`, k = 5: −4.89 (the truth) and −5.37; a successful start returns 0.97 to 0.99 letters and all symbols on the correct row. 9 of 28 starts successful on eight pages, 2 of 18 on four (1,577 symbols; there two of three seeds find nothing). The null from words in a different order does not reach the true level. From this the family `autokey_orders` (`../2026-11-23_autokey_orders/`): the order is not searched for, it is taken from a list.

**Cut across the space (`across`)**: word ending and the front piece of the next word as one symbol; eight pages, 6,000 symbols.

- Check: planted Latin is read at 68 kinds of symbols and score by triples (`across_control_triples_run.txt`: 0.999 letters); at 113 kinds or score by pairs not (0.09 and 0.02).
- Without a step (`across_none_triples_run.txt`): manuscript −4.561, four nulls −4.635 to −4.663, margin +0.074 (that much the seam does); battery dictionary 0.54 against 0.72 for planted Latin (which has 1.00 letters back). The readings are pairs "te co ta fe re tu ta te".
- Fixed step per page 1 to 16 (`across_page_*_run.txt`): planted text 16 of 16; manuscript −0.06 to +0.23 above the nulls, battery where it ran (steps 6, 8, 16), dictionary 0.41 to 0.46.
- Fixed step per line 1 to 16 (`across_line_*_run.txt`): planted text 10 of 16 (steps 1, 2, 6, 7, 9, 13 not, those are unjudged); manuscript +0.02 to +0.34 above the nulls, dictionary 0.43 to 0.50.
- With every step the manuscript stands 0.95 to 1.4 bit per symbol lower than without a step (−5.51 to −5.96 against −4.56); planted text with the true step has −5.08. So a step breaks up the structure of the manuscript, it does not read it.

**Limits.** One length of planted text and one hidden multiple for the search without an order; margins up to 0.34 for the step per line lie within the search noise (up to 0.4 bit per symbol between runs, see `../2026-11-22_untwist_tongues/`) and nobody repeated them with a different seed, what decides is the battery dictionary and the score against the cut without a step. The trap of test E for two-sign symbols: the battery reads short words even for nulls.
