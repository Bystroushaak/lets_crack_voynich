# 2026-12-04 edit_sequence

```toml
name = "edit_sequence"
date = 2026-12-04
what = "Does the sequence of edits have a structure of text? From each word only the edit is taken (runs of `e`, ending, prefix), the stem is discarded as a symbol and kept only as a condition, and the chain of edits along a line asks whether a symbol knows about the symbols before it; against that, edits dealt among words of the same stem and a planted message."
question = "How many bits per symbol do the edits of the words 1, 2 and 3 places back take off the prediction of the edit of a word on held-out pages, over what the stem of the word, the position in the line, the seam and the stem of the neighbour give; and is it more than for edits dealt among words of the same stem and the same as for a planted message from Latin?"
measure = "`window w` = by how many bits per symbol the cross-validated loss on HELD-OUT PAGES (five folds in rotation) falls when tables [symbol k places back][symbol] for k = 1..w are added to the baseline (iterative scaling, 2 passes, smoothing 20). Baseline = counts by nested contexts stem → position → seam → stem of the neighbour (Dirichlet 2) and one table [position and seam][symbol] common to all stems. Main value `window 3` on S1 = (runs of `e`, ending), lines except the first lines of paragraphs, all words. `same 3` = the same when the table may say only \"the same symbol as k places back\"; `beyond 3` = `window 3` − `same 3`."
null = "The same code on a text where the edits are dealt among words of the same stem (a) within a page, (b) within a line, (s) as (a), but only among words of the same position in the line, the same kind of line and the same seam before them; (c) lines of a page in a new order (only for the step across the end of a line). 200 draws for the manuscript, 100 for planted texts; p = (1 + number of nulls ≥ value) / (1 + draws)."
control = "`box.control`, registration before measuring the manuscript (rule sha256 6858a06c…, every part prints the same). FAILED, as written in the prediction: the measure sees the planted message (Latin in ternary digits `e` × ending, a letter over three words, without state, 5 % local errors) above null (a) at p ≤ 0.01 in 1 of 20 texts; texts without memory in 0 of 20 (passed); texts from surroundings and seam above null (s) in 1 of 4 (difference 0.0014 bit, failed). On the side: the letter class per word is seen in 2 of 5 texts, diluted to 0.7 in 2 of 5, at 0.5 and 0.35 in none."
script = "workbench/b0/2026-12-04_retez/chain_common.py (chains, layout, baseline, measure, nulls, planted texts), chain_sequence.py (registration, parts of the run, gate), chain_battery.py (battery), chain_show.py (example on words), test_chain_common.py; stem and edit by import from workbench/b0/2026-12-04_kmen/stem_common.py and workbench/b0/2026-12-04_uprava/edit_common.py"
commit = "see git log"
verdict = "Undecided by the registration (check failed): a message in digits without a state is invisible in the order, so the order neither excludes nor confirms it. What the data say aside: hand 2 is not \"a choice without memory\" (0.0273 bit against 0.0099 for the null a, p 0.005; against the null s 0.0184, p 0.005) and lies above the range of the planted message (0.0024 to 0.0138); hand 3 has 0.0083 against 0.0034 (p 0.075) and nothing above the nulls (b) and (s); A nothing. It is 1 % of the bits of the edit, 40 % of it a repetition of the same symbol, and it survives a redeal within a line (p 0.030 and 0.915): edits are held along lines, the order within a line is not visible."
result = "S1, other lines, window 1 / 2 / 3: hand 2 0.0145 / 0.0219 / 0.0273 (null a 0.0061 / 0.0081 / 0.0099, all p 0.005; null b 0.0125 / 0.0189 / 0.0240, p 0.050 / 0.025 / 0.030; null s 0.0087 / 0.0141 / 0.0184, p 0.005); hand 3 0.0108 / 0.0122 / 0.0083 (null a 0.0050 / 0.0050 / 0.0034, p 0.005 / 0.005 / 0.075; null b p 0.095 / 0.448 / 0.915; null s p 0.010 / 0.015 / 0.572); A 0.0099 / 0.0141 / 0.0165 (null a p 0.070 / 0.229 / 0.532). Runs of words of the same stem in B (611 pairs): window 1 0.118 against 0.040 (p 0.005), of which repetition 0.092. The same symbol in neighbours in B: 4,118 of 20,701 pairs against 3,889 for null a (z +8.5). Battery: the manuscript nothing (C z +0.24 and −0.97), it does not recognize the planted message in digits (z +0.23)."
facts = ["I413"]
files = ["plants_1_run.txt", "plants_2_run.txt", "plants_3_run.txt", "plants_4_run.txt", "plants_5_run.txt", "manuscript_B_hand_2_run.txt", "manuscript_B_hand_3_run.txt", "beside_A_hand_1_run.txt", "beside_B_hands_2_and_3_run.txt", "beside_f66r_run.txt", "battery_B_hand_2_run.txt", "battery_B_hand_3_run.txt", "battery_planted_message_run.txt", "battery_planted_reduced_run.txt", "show_run.txt", "rows_plants-1.json", "rows_plants-2.json", "rows_plants-3.json", "rows_plants-4.json", "rows_plants-5.json", "rows_manuscript_B_hand_2.json", "rows_manuscript_B_hand_3.json", "rows_beside_A_hand_1.json", "rows_beside_B_hands_2_and_3.json", "rows_beside_f66r.json"]
data_in_git = true
filled = "builder (worktree retez_1204), 4 Dec 2026"
```

**The hypothesis "carrier stem and edit".** The stem of a word is the carrier, the message sits in the edit. `stem_edit_capacity` measured that the edit is free with respect to its surroundings (96 % of its bits remain). Free is not carrying: a scribe who chooses the length of the run of `e` and the ending without memory gives the same. This test tells the two possibilities apart by order: a text has dependences between neighbours, a choice without memory does not.

**Result.** It cannot be told apart by order, and it is visible why. A message written without state in digits (a letter over three words, ~0.7 bit per word) has 0.009 to 0.014 bit between neighbouring digits already in pure Latin, and after dilution with words that carry nothing the measure sees it in 1 of 20 texts. The manuscript itself is not without memory, though: in hand 2 the edit of a word knows about the edits of the three words before it 0.027 bit, against 0.010 for edits dealt by page. It is little (1 % of 1.74 bits), 40 % of it is repetition of the same symbol and almost all of it survives dealing within a line: edits hold a line, not the order of words in it. Hand 3 has it three times weaker and nothing above nulls (b) and (s).

> !! The verdict by registration is "undecided", because the check failed (it was written in advance as expected). The numbers of the manuscript below are a description, not a verdict.

## What the chain and the measure are (written before measuring)

- **Word** = (stem N4, prefix, runs of `e`, ending) from `stem_common` and `edit_common`, the first reading of a word from `box.sources`. `qokeedy` = stem `k y`, `qo` / `2` / `dy`.
- **Chains:** S1 = (runs of `e`, ending), S2 = (prefix, runs of `e`, ending), S3 = runs of `e`, S4 = ending, S5 = prefix. A symbol that a unit has fewer than five times is `other`. A chain goes along the words of a line, the end of a line ends it. First lines of paragraphs are measured separately.
- **Baseline** (what is known without the edits before the word): the stem of the word, its position in the line (first / last / inside / sole, third), the seam (last unit of the word written before it) and the stem of the word one back. The seam of stems and the position are thus not counted as order.
- **Measure** is described in the header. The values are small and for a text without memory they are not zero (the estimate on 8,000 symbols gives +0.002 to +0.010 for nulls), so only the difference against a null by the same code is read.
- **Null (b)** moves only words whose stem is in the line several times, so it has little strength: for a planted letter class it leaves 60 % of what is above null (a).
- **Null (s)** holds position and seam: what position or seam determines stays in place. The measure also reports a rule of position or seam valid across stems (most stems are rare and the baseline does not learn it by stems).
- **Variants:** "only words with the stem of a wheel item" = a chain only of those words (words between them are skipped; stems of rings 1, 3, 4), against 30 random sets of other stems of the nearest frequencies; "runs of words of the same stem" = only a word whose stem is the stem of the word before it; "across the end of a line" = the first word of a line after the last words of the line above, against null (c).

## Verdict in advance

For B hand 2 and hand 3, from the range of `window 3` of twenty planted messages on the words of that hand: "`e` and ending do not carry the letters of a message along the row without state" when the hand is under the range and p against nulls (a) and (b) is over 0.05; "has order like a planted text" when it lies within the range; otherwise undecided. The word only with a passed check. The registration's prediction said that a stream of ternary digits of Latin has 0.009 to 0.014 bit between two digits (measured on pure Latin), that a message in digits would be almost invisible, the check "message seen" would fail and the verdict would be undecided by construction. That is how it came out.

## Check (`plants_1_run.txt` to `plants_5_run.txt`)

Planted texts have the words and stems of hand 2 (10,843 words, 8,249 symbols in the other lines; the hand has a plug-in H(S1 | stem) of 0.937 bit per word); only the edit changes.

- **Message (main):** a letter of Latin = its rank by frequency in the text (0 to 22) as three digits of base 3, first digit first; each carrying word writes the next digit. The values of S1 of the hand are numbered by frequency and the value number r belongs to the digit r mod 3; a word writes the most frequent value OF ITS stem among the values of that digit (a digit thus has several values according to what the stem takes), and when the stem has none, its own most frequent value. A stem carries when it has values of at least two digits (0.572 of the words of hand 2). The other words and the prefix of each word are drawn from the distribution of the stem. 5 % of carrying words write instead of the digit a value drawn from the stem (the digit is consumed, nothing shifts). The capacity came out H(S1 | stem) 0.71 to 0.72 bit per word.
- **Letter class per word (on the side):** the same notation, the letters divided by frequency into three classes of roughly equal weight, the class is the digit (H 0.77 to 0.78).
- I tried both; the main one is the digit message, as specified. A reader would not read this notation unambiguously (a stem without a value of the digit writes its most frequent), which does not matter for finding the order.

| planted | texts | `window 3` median [min, max] | null (a), median | p ≤ 0.01 against (a) | check |
|---|---|---|---|---|---|
| message in digits, hand 2 | 20 | 0.0072 [0.0024, 0.0138] | 0.0052 | 1 of 20 (window 1: 2 of 20) | should be at least 18: FAILED |
| message in digits, hand 3 (range only) | 20 | 0.0010 [−0.0041, 0.0055] | | | |
| without memory (edit of a random word of the same stem) | 20 | 0.0016 [−0.0033, 0.0068] | 0.0022 | 0 of 20 (smallest p 0.030) | passed |
| from surroundings (position, first line) | 2 | 0.0378 and 0.0444 | 0.0117 and 0.0106 | 2 of 2; against null (s) p 1.000 | |
| from seam (ending of the word before, position) | 2 | 0.0530 and 0.0704 | 0.0138 and 0.0186 | 2 of 2; against null (s) 0.0516 (p 0.010) and 0.0701 (p 0.505) | against (s) 1 of 4: FAILED |
| letter class per word | 5 | 0.0232, 0.0267, 0.0060, 0.0046, 0.0056 | 0.0050, 0.0052, 0.0027, 0.0046, 0.0031 | 2 of 5 (window 1: 4 of 5); against (b) 2 of 5 | |
| letter class, 0.7 of words | 5 | 0.0025 [−0.0010, 0.0106] | 0.0020 | 2 of 5 | |
| letter class, 0.5 of words | 5 | 0.0025 [−0.0025, 0.0054] | 0.0024 | 0 of 5 | |
| letter class, 0.35 of words | 5 | 0.0015 [0.0012, 0.0030] | 0.0018 | 0 of 5 | |

- **Strength out of 20:** 1. A message in digits without state of the capacity of the manuscript is not seen by the measure.
- **Smallest visible link:** null (a) has sd 0.002 to 0.003 bit, so an excess from ~0.007 bit per symbol is visible (the weakest planted text that passed: letter class at 0.7 of words, 0.0087 against 0.0020). A letter class on every carrying word gives an excess of 0.018 to 0.022 in two texts and 0.000 to 0.003 in three: even that depends on how the letters of the text fall into classes.
- **Surroundings and seam:** against nulls (a) and (b) the measure reports them (0.04 to 0.07 bit). Null (s) evens them out; for one text from the seam 0.0014 bit remains (sd of the null 0.0005), because the edit of the word before changes the seam. The value of the manuscript above (a) and (b) is therefore read with null (s) beside it.
- The tool was changed three times before registration according to planted texts (smoothing 1 → 20, shared table of position and seam, null (s)); that is in the field `changes` of the registration. The manuscript was measured once.

## Manuscript (`manuscript_*_run.txt`, `beside_*_run.txt`)

**S1, other lines, all words: windows** (bits per symbol; p in brackets)

| unit | symbols | baseline | window 1 | window 2 | window 3 | range of the planted message |
|---|---|---|---|---|---|---|
| B hand 2 | 8,249 | 1.737 | 0.0145 | 0.0219 | 0.0273 | 0.0024 to 0.0138 |
| null (a) | | | 0.0061 (0.005) | 0.0081 (0.005) | 0.0099 (0.005) | |
| null (b) | | | 0.0125 (0.050) | 0.0189 (0.025) | 0.0240 (0.030) | |
| null (s) | | | 0.0087 (0.005) | 0.0141 (0.005) | 0.0184 (0.005) | |
| B hand 3 | 7,121 | 1.840 | 0.0108 | 0.0122 | 0.0083 | −0.0041 to 0.0055 |
| null (a) | | | 0.0050 (0.005) | 0.0050 (0.005) | 0.0034 (0.075) | |
| null (b) | | | 0.0094 (0.095) | 0.0120 (0.448) | 0.0109 (0.915) | |
| null (s) | | | 0.0068 (0.010) | 0.0082 (0.015) | 0.0086 (0.572) | |
| A hand 1 | 7,449 | 1.173 | 0.0099 | 0.0141 | 0.0165 | |
| null (a) | | | 0.0081 (0.070) | 0.0129 (0.229) | 0.0165 (0.532) | |
| null (b) | | | 0.0093 (0.154) | 0.0136 (0.318) | 0.0160 (0.338) | |
| null (s) | | | 0.0096 (0.323) | 0.0145 (0.701) | 0.0172 (0.806) | |

- **Hand 2:** a word 1, 2, 3 places back adds 0.0145, 0.0074 and 0.0054 bit (for null a 0.0061, 0.0020, 0.0018). Above null (a) it is 0.017 bit, above null (s) 0.009: half is explained by position and seam. Above null (b) 0.003 (p 0.030).
- **Hand 3:** above null (a) only windows 1 and 2 (0.006 and 0.007 bit); position and seam explain almost all of it (null s 0.0068 and 0.0082) and window 3 does not differ from any null.
- **A:** nothing.
- **Gate:** both hands lie ABOVE the range of the planted message; by registration undecided (the check failed). By the fixed p from the first brief (both hands, nulls a and b under 0.01) also undecided: the largest p 0.915, the smallest 0.005.

**Chains S1 to S5, other lines: `window 3` against nulls, with and without repetition** (value; null a (p); null b (p))

| chain | B hand 2: `window 3` | `same 3` | `beyond 3` | B hand 3: `window 3` | `same 3` | `beyond 3` | A hand 1: `window 3` |
|---|---|---|---|---|---|---|---|
| S1 `e`, ending | 0.0273; 0.0099 (0.005); 0.0240 (0.030) | 0.0102 | 0.0171; 0.0083 (0.005); 0.0160 (0.199) | 0.0083; 0.0034 (0.075); 0.0109 (0.915) | 0.0045 | 0.0038; 0.0019 (0.244); 0.0065 (0.945) | 0.0165; 0.0165 (0.532); 0.0160 (0.338) |
| S2 prefix, `e`, ending | 0.0291; 0.0064 (0.005); 0.0253 (0.035) | 0.0041 | 0.0251; 0.0049 (0.005); 0.0220 (0.060) | 0.0085; 0.0006 (0.020); 0.0094 (0.687) | 0.0030 | 0.0055; −0.0009 (0.025); 0.0063 (0.682) | 0.0089; 0.0063 (0.134); 0.0076 (0.139) |
| S3 `e` | 0.0083; 0.0031 (0.005); 0.0072 (0.060) | 0.0043 | 0.0040; 0.0020 (0.015); 0.0034 (0.149) | 0.0063; 0.0033 (0.010); 0.0068 (0.776) | 0.0022 | 0.0041; 0.0024 (0.055); 0.0045 (0.716) | 0.0210; 0.0175 (0.005); 0.0207 (0.294) |
| S4 ending | 0.0156; 0.0055 (0.005); 0.0140 (0.025) | 0.0080 | 0.0076; 0.0026 (0.005); 0.0070 (0.139) | 0.0119; 0.0063 (0.005); 0.0110 (0.194) | 0.0066 | 0.0052; 0.0024 (0.020); 0.0048 (0.249) | 0.0014; 0.0016 (0.647); 0.0011 (0.109) |
| S5 prefix | 0.0120; 0.0065 (0.005); 0.0101 (0.015) | 0.0074 | 0.0046; 0.0021 (0.020); 0.0035 (0.035) | 0.0085; 0.0034 (0.005); 0.0073 (0.050) | 0.0045 | 0.0040; 0.0010 (0.005); 0.0029 (0.015) | 0.0020; 0.0013 (0.239); 0.0019 (0.433) |

- **Which component:** in B the excess above null (a) is carried mainly by the ending (S4: 0.010 in hand 2, 0.006 in hand 3), then the prefix (0.006 and 0.005) and the runs of `e` (0.005 and 0.003). The prefix alone is seen also by null (b) in both hands (p 0.015 and 0.050), which fits the seam. In A only `e` is seen (0.0035 above null a, p 0.005).
- **Repetition:** "the same symbol as the word before" gives in S1 0.0102 bit of 0.0273 (hand 2) and 0.0045 of 0.0083 (hand 3). Without repetition in hand 2 there remains above null (a) 0.009 bit (p 0.005), above null (b) nothing (p 0.199); in hand 3 nothing (p 0.244).
- **Against I394** (neighbouring words have the same run of `e` more often, +0.08): in B the same symbol of S1 is in 4,118 of 20,701 pairs of neighbours, for null (a) 3,889 (sd 27; z +8.5), so 1.1 percentage points more. It is the same phenomenon: "it keeps the same". Above it in hand 2 there is another 0.009 bit of a different link, which however does not survive dealing within a line.

**Variants (S1)**

| variant | B hand 2 | B hand 3 | A hand 1 | B hands 2 and 3 |
|---|---|---|---|---|
| first lines of paragraphs, `window 3` | 0.0306 (1,366 symbols); a 0.0112 (0.010); b 0.0274 (0.204) | 0.0168 (2,746); a −0.0015 (0.005); b 0.0135 (0.129) | 0.0265 (1,647); a 0.0170 (0.010); b 0.0283 (0.881) | |
| only words with a stem of an item, `window 3` | 0.0166 (1,747); a −0.0060 (0.005); b 0.0171 (0.522); `same 3` 0.0193 | −0.0039 (1,379); a −0.0114 (0.144); b −0.0060 (0.343) | 0.0079 (820); a 0.0026 (0.124) | 0.0242 (3,126); a −0.0015 (0.005); b 0.0252 (0.622); `same 3` 0.0224 |
| the same above null (a) against 30 random sets of stems of the same frequencies | +0.0235; sets median 0.0000, range −0.0115 to +0.0142; 0 of 30 equally or more | +0.0056; median +0.0114; 19 of 30 | +0.0050; median −0.0047; 3 of 30 | +0.0243; median +0.0055, range −0.0048 to +0.0252; 1 of 30 |
| runs of words of the same stem, window 1 / `window 3` | 0.0913 / 0.1188 (324 pairs); a 0.0408 / 0.0596 (0.015 / 0.005); b 0.0791 / 0.0985 (0.214 / 0.080) | 0.0843 / 0.1307 (287); a 0.0442 / 0.0854 (0.010); b 0.0537 / 0.0928 (0.005) | 0.0676 / 0.0772 (166); a 0.0537 / 0.0584 (0.070 / 0.060) | 0.1182 / 0.1390 (611); a 0.0402 / 0.0578 (0.005); b 0.0920 / 0.1113 (0.030 / 0.025) |
| across the end of a line, `window 3` | −0.0031 (1,182); c −0.0072 (0.328) | −0.0072 (1,072); c −0.0085 (0.443) | 0.0066 (1,365); c 0.0001 (0.149) | |

- **Words with the stem of a wheel item:** in hand 2 they have in their chain 0.0235 bit more than after dealing and none of the 30 random sets of stems of the same frequencies has so much. It is all repetition (`same 3` 0.0193, `beyond 3` −0.0026) and survives dealing within a line (p 0.522): words of the stems `k y` and `t y` have the same edit more often on a line. In hand 3 it is not there (19 of 30 sets have more), in A weakly.
- **Runs of words of the same stem** (babble; 611 pairs in B): the second word knows about the edit of the first 0.118 bit, against 0.040 after dealing on the page and 0.092 after dealing in the line (p 0.030). Of the 0.139 bit of window 3, 0.092 is repetition; without it there remains 0.047 against 0.025 (null a, p 0.010) and 0.041 (null b, p 0.224). In hand 3 the runs stand even above null (b) (p 0.005): there the order inside a run carries something, and it is repetition.
- **Across the end of a line** nothing: the first word of a line knows nothing about the end of the line above it.
- **f66r** (257 symbols, all lines, folds by lines): 0.009 / −0.007 / −0.015, null (a) 0.012 / 0.002 / −0.010 (p 0.62 to 0.73). On one page nothing can be said.

## Battery (`battery_*_run.txt`)

The chain S1 of a unit as a reading of `box.battery`: page = section, line = word, symbol = place of the row. The symbols are laid on 17 places by frequency (the most frequent symbol on the place of the most frequent class of Latin in the 17 classes of the battery; symbols from the seventeenth on share the last place). `decrypt.measure(shifts=False, null="inside")` as it is; on the side the same against null (a), which holds stems (A on 40 dealings, C on 4).

Measures used: **A** = log-ratio of trigrams of the language against a common model of 27 period languages (alphabet laid in order); **C** = bits per letter of Latin after a free substitution place → letter that the solver finds (the order of the alphabet is thus not for me to solve); **E** = share of letters that after merging the text fall into Latin word shapes. d1 to d3 compare WORDS with Latin shapes and here a word is a line, so they mean nothing (they are in the outputs).

| text | C against `inside` (z) | C against null a (z) | A Latin against `inside` / null a (z) | A best language against null a | E (z) |
|---|---|---|---|---|---|
| B hand 2 | −4.642 against −4.649 (+0.24) | −0.71 | −2.44 / −1.57 | enhg, z +1.08 | +1.90 |
| B hand 3 | −4.774 against −4.743 (−0.97) | −2.55 | −2.51 / −1.39 | piedmontese, z +1.93 | −0.91 |
| planted message in digits | −4.494 against −4.499 (+0.23) | −0.19 | −0.28 / −0.25 | sicilian, z +0.92 | +0.95 |
| planted letter class per word | −4.421 against −4.490 (+3.60) | +3.19 | +3.17 / +1.50 | navarro, z +3.19 | −0.63 |

- The battery does not see the manuscript: after substitution it is not closer to Latin than lines with symbols in another order or than edits dealt by page.
- It does not see the planted message in digits either, so its silence on the manuscript does not refute that hypothesis. The letter class per word it records as order (C z +3.2 to +3.6), the text it does not read (three classes of letters cannot be converted to the Latin alphabet; E under the null).
- The battery was not run on the runs of words of the same stem (611 pairs); they are only in the example and in the counts.

## Example on words (`show_run.txt`; the whole of B, all hands, 23,179 words; description without registration)

**Letters of the symbols S1 by frequency in B:** a = `-/-` (7,461), b = `1/dy` (3,020), c = `-/aiin` (1,752), d = `1/y` (1,709), e = `-/y` (1,616), f = `1/-` (1,552), g = `2/y` (1,243), h = `2/dy` (1,191), i = `-/ain` (1,126), j = `-/dy` (1,002), k = `2/-` (556), l = `1/aiin` (152), m = `3/y` (132), n = `1/ain` (114), o = `1,1/y` (104), p = `1,1/dy` (84), q = `3/dy` (64), r = `3/-` (46), s = `2/aiin` (40), t = `1,2/y` (37), another 9 symbols (151 words) and `other` (27 words).

**f66r, lines 50 to 56** (his reading; under a word the stem, symbol S1 = runs of `e` / ending, letter):

```
f66r.50 (první řádek odstavce)
  slovo   pdaiin   oteedy  opchedy  chap    chefchy      shddy   ypches    cholpchd       okedals
  kmen    p d ain  t y     p ch y   ch a p  ch e p ch y  sh d y  p ch e s  ch o l p ch d  k e d al s
  S1      -/aiin   2/dy    1/dy     -/-     1/y          -/dy    1/-       -/-            1/-
  řetěz   c h b a d j f a f
f66r.51
  slovo   sair   shekey    qokeedar  okal  okedy  qokeedy  qokal  okedy  qokshd
  kmen    s air  sh e k y  k e d ar  k al  k y    k y      k al   k y    k sh d
  S1      -/-    1,1/y     2/-       -/-   1/dy   2/dy     -/-    1/dy   -/-
  řetěz   a o k a b h a b a
f66r.52
  slovo   ykshedy  chady   cthdy  qokees  cheeo   okchody   chekeey   chedy  chckhy
  kmen    k sh y   ch a y  cth y  k e s   ch e o  k ch o y  ch e k y  ch y   ch ckh y
  S1      1/dy     -/dy    -/dy   2/-     2/-     -/dy      1,2/y     1/dy   -/y
  řetěz   b j j k k j t b e
f66r.53
  slovo   shdy  qotedy  chdy  chedy  qotedal   chcpheor      ykady  dar   qotey  kolar
  kmen    sh y  t y     ch y  ch y   t e d al  ch cph e o r  k a y  d ar  t y    k o l ar
  S1      -/dy  1/dy    -/dy  1/dy   1/-       1/-           -/dy   -/-   1/y    -/-
  řetěz   j b j b f f j a d a
f66r.54
  slovo   qokeeody  qokeody  qokeody  qokar  sheky     qokeeody  okedy  kodary
  kmen    k e o y   k e o y  k e o y  k ar   sh e k y  k e o y   k y    k o d ar y
  S1      2/dy      1/dy     1/dy     -/-    1/y       2/dy      1/dy   -/y
  řetěz   h b b a d h b e
f66r.55
  slovo   ykeeody  choekeey    okeody   chekeody      qokeey  dyky     chctho    rotaiin
  kmen    k e o y  ch o e k y  k e o y  ch e k e o y  k y     d y k y  ch cth o  r o t ain
  S1      2/dy     1,2/y       1/dy     1,1/dy        2/y     -/y      -/-       -/aiin
  řetěz   h t b p g e a c
f66r.56
  slovo   dsheol      okaiin  sheodaiin
  kmen    d sh e o l  k ain   sh e o d ain
  S1      1/-         -/aiin  1/aiin
  řetěz   f c l
```

**One line from f76r** (ZL reading; the first line of a page with two words of the same stem in a row):

```
f76r.1 (první řádek odstavce)
  slovo   potchokor         chcfhdy   opshdy  qolp     chcphy    chcphdy   opshey  qofshy  opchdy  sain   as   y
  kmen    p o t ch o k o r  ch cph y  p sh y  q o l p  ch cph y  ch cph y  p sh y  p sh y  p ch y  s ain  a s  y
  S1      -/-               -/dy      -/dy    -/-      -/y       -/dy      1/y     -/y     -/dy    -/ain  -/-  -/-
  řetěz   a j j a e j d e j i a a
```

On f66r.54 it is visible what is meant: three words of the stem `k e o y` in a row have `2/dy`, `1/dy`, `1/dy` and the fourth, two words further, again `2/dy`.

**Ten most frequent pairs of neighbouring symbols S1 in B** (20,701 pairs within lines; null (a), 200 draws):

| pair | letters | count | null (a) | sd | z |
|---|---|---|---|---|---|
| `-/-` → `-/-` | aa | 2,593 | 2,593.0 | 0.0 | given by stems (a word without `e` and without an ending has no other edit) |
| `-/-` → `1/dy` | ab | 796 | 784.6 | 13.5 | +0.8 |
| `1/dy` → `-/-` | ba | 708 | 736.2 | 15.3 | −1.8 |
| `1/dy` → `1/dy` | bb | 559 | 461.9 | 15.7 | +6.2 |
| `-/aiin` → `-/-` | ca | 540 | 535.6 | 9.2 | +0.5 |
| `1/-` → `-/-` | fa | 467 | 464.7 | 4.0 | +0.6 |
| `-/-` → `1/y` | ad | 448 | 478.7 | 12.1 | −2.5 |
| `1/y` → `-/-` | da | 437 | 423.8 | 12.0 | +1.1 |
| `-/-` → `-/y` | ae | 422 | 412.4 | 8.2 | +1.2 |
| `-/-` → `1/-` | af | 400 | 401.2 | 3.4 | −0.4 |

Of the ten most frequent pairs only one stands above the null: `1/dy` after `1/dy` (97 more than dealing by page gives).

**Five longest runs of words of the same stem in B** (566 runs, 640 pairs; 510 runs of two words, 42 of three, 11 of four, 2 of five, 1 of six; edit = prefix/`e`/ending):

| place | stem | words | edits |
|---|---|---|---|
| f81v.11 | `k y` | `qokeey okeey oky ykeey qoky oky` | qo/2/y, o/2/y, o/-/y, y/2/y, qo/-/y, o/-/y |
| f75r.13 | `k y` | `keedy qokedy qokedy qokedy qokedy` | -/2/dy, qo/1/dy, qo/1/dy, qo/1/dy, qo/1/dy |
| f75r.38 | `k y` | `qokeedy qokeedy qokedy qokedy qokeedy` | qo/2/dy, qo/2/dy, qo/1/dy, qo/1/dy, qo/2/dy |
| f103r.4 | `k y` | `qokedy okedy qokeey okey` | qo/1/dy, o/1/dy, qo/2/y, o/1/y |
| f104v.44 | `k y` | `okeeey qokeeey okeey okeey` | o/3/y, qo/3/y, o/2/y, o/2/y |

All five are the stem `k y`. The ending holds within a run (in f81v.11 six times `y`, in f75r three times the whole run `dy`), the run of `e` and the prefix change.

## Limits

- **The check failed.** The measure does not see a message written without state in digits of the capacity of the manuscript, so "the edit carries a message" cannot fail by this test. The capacity of the planted message (0.71 bit per word) is below the plug-in value of the manuscript (0.94).
- The values are hundredths of a bit and for a text without memory they are not zero; only the difference against a null is read. Null (b) has little strength (it moves only words with a stem that is in the line several times).
- The measure also reports a rule of position or seam valid across stems; null (s) evens it out down to 0.0014 bit in one text of four. In hand 2 there remains 0.009 bit above null (s).
- The notation of a letter in digits (rank by frequency, base 3) is a choice of the builder; another code (digits by alphabet, first digit as vowel / consonant) may have a larger link between digits. Not tried.
- The windows are cumulative (tables 1..w together); a word 2 and 3 places back alone was not measured, only as an increment.
- Nulls for planted texts have 100 draws (smallest p 0.0099), null (s) only for the main chain S1. The range of the planted message in hand 3 is without nulls.
- Except for the pages he read himself (named in the first line of each output), the text is ZL. f66r is not among the units of the verdict.
- The battery has a dictionary and a solver only for Latin and takes a line as a word; d1 to d3 say nothing here.
- Time on one core: parts of the check 4 to 12 minutes, a manuscript hand 10 to 11, A 9.5, battery 5.5 minutes per text; together about 1.7 core-hours.

## Where it breaks and a hypothesis

The edit of a word knows something about the edits before it, but what it knows survives shuffling words of the same stem within a line, and it is not carried across the end of a line. So it breaks on the line: a line has its own mixture of edits (more `1/dy` on one line, `2/y` on another), the words in it have no order.

> ?? Builder's hypothesis (not measured): the edit is not a stream of symbols but a state that is held along a line and is set anew with a new line; the same as I219 says about the number of `e` along a page, one level lower. Test: how many bits about the edit of a word the line gives over the stem and the page (edits dealt between the lines of a page), whether neighbouring lines have a mixture more alike than distant ones, and whether the mixture of a line goes with its first word. And to the question of the message: order will not decide it, legibility would, that is whether there is a table (stem, edit) → digit under which the runs of words of the same stem are read the same at two places of the text.

## How to run it

From `data/`; `chain_common.py` takes stem and edit from `edit_common.py` and `stem_common.py` and that takes nulls from `order_common.py`, so four workbench folders must be in `PYTHONPATH`:

```
cd data
export PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_retez OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_retez/test_chain_common.py -q
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part plants-1 > results/2026-12-04_edit_sequence/plants_1_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part plants-2 > results/2026-12-04_edit_sequence/plants_2_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part plants-3 > results/2026-12-04_edit_sequence/plants_3_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part plants-4 > results/2026-12-04_edit_sequence/plants_4_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part plants-5 > results/2026-12-04_edit_sequence/plants_5_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part manuscript --unit "B hand 2" > results/2026-12-04_edit_sequence/manuscript_B_hand_2_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part manuscript --unit "B hand 3" > results/2026-12-04_edit_sequence/manuscript_B_hand_3_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part beside --unit "A hand 1" > results/2026-12-04_edit_sequence/beside_A_hand_1_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part beside --unit "B hands 2 and 3" > results/2026-12-04_edit_sequence/beside_B_hands_2_and_3_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part beside --unit "f66r" > results/2026-12-04_edit_sequence/beside_f66r_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_battery.py --text "B hand 2" > results/2026-12-04_edit_sequence/battery_B_hand_2_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_battery.py --text "B hand 3" > results/2026-12-04_edit_sequence/battery_B_hand_3_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_battery.py --text "planted message" > results/2026-12-04_edit_sequence/battery_planted_message_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_battery.py --text "planted reduced" > results/2026-12-04_edit_sequence/battery_planted_reduced_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_show.py > results/2026-12-04_edit_sequence/show_run.txt
```

The parts of `chain_sequence.py` go in this order: each loads the rows of the earlier parts from `rows_*.json` and rejects them if they have another registration; the second hand loads also the rows of the first so that the gate sees both.
