# Recounts behind the wheel agent's numbers in the facts I679 to I692, B2 and I394

```toml
datum = "2026-12-29"
jmeno = "wheel_agent_recounts"
rodina = ""
co = "One script with a subcommand for every fact whose numbers were recounted by the wheel agent between 25 and 29 Dec 2026, so that each number has a command and a recorded output."
otazka = "Can every number quoted in the facts as 'recounted by the wheel agent' be produced again from the repository, and where does a fixed definition give another value than the fact?"
mira = "The measure of each fact as stated there: shares at places of the line, slopes inside a line, agreement by distance, mutual information, each against its own null."
nula = "Per fact: words of the same length from inside lines (whole language or same page), values dealt inside the page, lines mixed inside the line, a word chain, rewiring inside pages. Seed 20261229 for every subcommand."
kontrola = "No planted text here; the plants belong to the lab runs the facts cite. This folder only fixes the definitions and repeats the counts."
skript = "data/results/2026-12-29_wheel_agent_recounts/recounts.py"
verdikt = "partly"
vysledek = "All headline numbers of I679 to I692, B2 and I394 come out again within the noise of the deals; four quoted numbers do not and are listed below (second line of I682 in B, the word count of I683, three ending shares of I679 in A, and the unit and population of the I679 seam)."
fakta = ["I679", "I680", "I682", "I683", "I684", "I685", "I686", "I687", "I690", "I691", "I692", "B2", "I202", "I394"]
skripty = ["data/results/2026-12-29_wheel_agent_recounts/recounts.py"]
soubory = ["data/results/2026-12-29_wheel_agent_recounts/recounts_run.txt"]
data_v_gitu = true
vyplneno = "29 Dec 2026"
```

Written by the wheel agent after the red team of PR #20 (`2026-12-27_w6_recount_stops`) showed that several numbers
in the facts could not be traced: the recounts had been run from throwaway code and only their results were
reported. The numbers in the facts were right in size, but the facts did not say which lines, which reading and
which unit they stood on.

## How to run

From `data/`, the whole run takes about six minutes:

```
PYTHONPATH=../scripts python3 results/2026-12-29_wheel_agent_recounts/recounts.py all > results/2026-12-29_wheel_agent_recounts/recounts_run.txt
```

One fact alone: replace `all` by the subcommand of the table. Readings are RemoteFox's reading (his pages, ZL
elsewhere) and IT; `foot` also runs ZL alone. Tokens that are not plain letters are left out everywhere except in
`stops` and `core_at_stops`, which keep the lines as `box.sources` gives them.

## Which subcommand gives which number

| fact | subcommand | what it prints (RemoteFox's reading, language B unless said) |
|---|---|---|
| I679 | `seam` | share of words in `q-` after `-y` minus after another ending: inside the lines that hold a drawing +0.222 (167/624 against 30/659), across the drawing +0.026 (10/118 against 6/102), all lines +0.248; A +0.061, +0.006, +0.084 |
| I679 | `drawing_endings` | `-ry` / `-ly` and `-m`: word before a drawing 8.6 % and 2.3 %, last word of a line inside a paragraph 8.4 % and 20.3 %, inside 0.6 % and 0.5 % |
| I680 | `clock` | share of `t` +2.80 points per earlier word with a gallows, +0.79 per other word; chain by the whole word before +1.14 ± 0.51 (z +3.3, 0 of 40); `ee` -2.74 against -1.63 ± 0.41 |
| I682 | `line_starts` | 1233 pairs, one-way statistic 80.8 against 30.0 ± 7.2 dealt in the paragraph (z +7.1) and 48.5 ± 7.4 dealt at the same line rank (z +4.4); `y` over `d` 67:45, `d` over `q` 80:44; mirror r -0.37 (48 of 5000) |
| I683 | `company` | 480 paragraph bodies, 3483 different words, ratio 1.034, z +2.4; A 1.013; IT 1.033 and 1.020 |
| I684 | `extra_sign` | A: 92 lines where the base starts like the line above, 72 with an extra sign against 47.0 ± 4.0 (z +6.3); B 39 of 90 against 35.6 |
| I685 | `stops` | run of `e`: before a drawing 10.9 % against 22.2 ± 2.6, end of a line 11.0 against 24.8 ± 0.9, end of a paragraph 23.9 against 34.6 ± 2.1; lines of 3 or more words |
| I686 | `core_at_stops` | with a core: last in the line 54.5 % against 67.2 ± 0.8 (z -16.5), first 66.2 against 79.4, last in the paragraph 74.9 against 84.5; lines of 4 or more words |
| I686 | `fullness` | the loss by thirds of line fullness: 54.5 against 69.1, 52.6 against 66.7, 49.4 against 62.3 |
| I687 | `paragraph_end` | `q` in front: last word of a paragraph 7.0 % against 20.7 ± 1.7 (same page 6.7 against 19.3), second 12.9 against 18.1, third 14.4 against 19.2; last word of an ordinary line 11.8 against 16.3; fronts with the same body |
| I687, I663, E13, D9 | `q_base` | `q` among words in `o` / `qo` against the base: 1 to 4 words to the end of a paragraph 0.43 / 0.76 / 0.82 / 0.90, first and second word after a drawing 0.56 and 1.02, last word of a line 0.73, labels 3 of 79 against 42.1; second line of a paragraph 28 of 143 (19.6 %), later lines 252 of 380 (66.3 %) |
| I690 | `bench_state` | 2830 pairs, one state right in 87.2 % against 66.0 % always-before; right after a bench 424 inside / 13 before for `k` and `t`; A 59.8 % against 56.3 % |
| I691 | `adjacent_repeat` | the same middle in the next word against two to four words away 1.07 (A 1.03; IT 1.11 and 1.11); Latin letters 0.39, Italian 0.69 |
| B2 | `kt_information` | share of the choice of `k` against `t`: frame of the word 7.9 %, page 3.4 %, the gallows before it in the line 1.8 %, place in the line 1.3 %, earlier gallows words 1.0 %, last sign of the word before 0.7 % |
| I394, I202 | `line_unit` | gallows of five kinds, held: same line 1 to 3 words apart +0.069, across a line break -0.019, same line 4 to 10 apart +0.012, across a line break +0.033 |
| I692 | `foot` | `o` + `r` 2363, `o` + `s` 326; foot against the unit before `o` 0.0403 bit against 0.0127 ± 0.0027 with feet dealt inside the page (z +10.1); against the unit after the foot z +1.3 |

## Where this run differs from the numbers in the facts

1. **I679, the seam.** The fact gave +0.224 and +0.026 without a unit; it was read as bits and as all lines. It is
   a difference of shares, and "inside" means inside the lines that hold a drawing. This run gives +0.222 there;
   the two thousandths against the fact could not be traced. Over all lines of B the value is +0.248.
2. **I679, endings.** The fact's shares for A are not reproduced with lines of three or more words: inside lines
   `-ry` / `-ly` is 1.6 % (fact 0.6 %), at the line end 4.5 % (fact 4.0 %), and `-m` at the line end 11.5 % (fact
   13.1 %). In B `-m` inside lines is 0.5 % (fact 0.9 %). The population of the first count is not known.
3. **I682, second line of a paragraph in B.** Here 27 of 286 against 36.7, as few in 93 of 3000 draws. The fact has
   25 of 286 against 36.5 and 25 of 3000: that count took two tokens that are not plain letters as first words.
   PR #20 also counts 27. In A (12 of 207 against 32.5, 0 of 3000) and in IT (25 of 285 against 37.5, 21 of 3000)
   nothing changes. The point is E13 in any case.
4. **I683, "3544 different words".** That count kept 72 tokens with signs that are not plain letters. Without them
   RemoteFox's reading has 3483 different words in 18,230; ZL alone has 3476 in 18,237, as the lab and PR #20 have.
   The ratio here is 1.034 (z +2.4); the fact's 1.029 (z +1.8) came from the count with those tokens.
5. **I680.** +2.80 and +0.79 here against +2.84 and +0.76 in the fact, for the same reason; the whole-word chain
   gives z +3.3 (the fact says +3.0 to +4.1).
6. **I685 and I686** use different lines on purpose now stated in the output: three or more words in I685 (1976
   last words in B), four or more in I686 (1966).

## Limits

The script repeats the wheel agent's own definitions; it is not an independent check. The independent checks are
the lab runs the facts cite and the red team of PR #20. Values that come from deals change in the last digit with
the seed. ZL and IT read the same places and are not independent.
