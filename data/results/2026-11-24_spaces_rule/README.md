# 2026-11-24 spaces_rule

```toml
name = "spaces_rule"
date = 2026-11-24
what = "The space between words as the output of a rule over a stream of signs: a line fused into a stream of canon units and the simplest space rules return it back; the same rule on the rings of the wheel read round and round as a stream"
question = "Is the space in the text the output of a rule over a stream of signs (then a \"word\" is not a unit of transcription from the wheel and nothing is \"cut\"), or does it carry its own information? RemoteFox on 8 Nov 10:44 (`remotefox/loupani_obalky_teorie.toml`, L20): \"Voynichese can be fused all together, and some relatively primitive model can recover the spaces between words with almost 100% success\""
measure = "Precision and recall of word boundaries and the share of words returned whole (both edges found, no false boundary inside). Rules: (i) pair sign before · sign after, (ii) a window of two signs from each side, (iii) three signs from each side; a space where the learning text has it in more than half of the spaces with the same surroundings, (ii) and (iii) back off to a smaller window when the given surroundings have not been seen at least twice. Learned on some pages, measured on others."
null = "The manuscript (ZL) with spaces in each line dealt anew: the same stream, lengths of the words of the line in a new order. On the rings: items of the same ring in a new order (200)."
control = "The same code on Latin and on Middle High German (MHG) written into the 17 classes of the row (`latin17.fold`) with their spaces, and on Latin by its letters; 35 thousand words each, learned on some blocks of 50 lines, measured on others. The check passed: languages in 17 classes have a recall of the pair rule 0.38 and 0.54, null 0.003."
script = "`workbench/b0/2026-11-24_zdi/spaces_rule.py measure | show | rings` (a probe, not a component)"
commit = "see git log"
verdict = "holds for the most part: the space is returned by the context of two signs with precision 0.90 and completeness 0.88 (languages in 17 classes completeness 0.38 to 0.78, null 0.04 and lower); the rest is open, not random (`l` inside a word, `y` before a gallows, uncertain spaces of the transcription)"
result = "ZL, pair rule 0.862 / 0.855, 68 % words whole; window 2+2 0.899 / 0.881, 74 %; f66r from paper window 0.904 / 0.922, 82 %; Latin in 17 classes 0.735 / 0.378 (window 0.808 / 0.649), MHG 0.723 / 0.544; null 0.28 / 0.003. Uncertain spaces (`,`) are returned by the rule only in 0.52. A false space after `l` inside a word 0.187 of spaces against 0.032 mean; boundaries of items of ring 1 are not the place of errors (0.095 against 0.129 for shuffled orders). Ring 1 as a stream: the rule puts spaces at the boundaries of items less than at items in a new order (0.53 against 0.62, 197 of 200)"
facts = ["I372"]
files = ["spaces_measure_run.txt", "spaces_show_run.txt", "spaces_rings_run.txt"]
data_in_git = true
filled = "subagent of thread b0 (worktree `zdi_1124`), 24 Nov 2026; FAKTA is written by the wheel agent"
```

**Why.** Inventory of load-bearing assumptions on 24 Nov: all families stand on the space being a boundary of a unit (a word), and nobody tried to knock it down. RemoteFox on 24 Nov: "I don't know why it either cuts the words, or makes the words look like Voynichese even without cutting". The old model `scripts/archive/analysis/found_spaces.py` and `space_info.py` (EVA, old reading: 94 to 96 % of spaces from two signs from each side); here in today's canon and with a check by languages.

**Text.** ZL, paragraphs of all pages (35,075 words), pages alternately into two halves, each measured by a rule learned on the other. His reading only of f49v (`remotefox/cteni`) and f66r (`papir_prepis.txt`, that is `box.sources.f66r.lines("paper")`), measured by a rule learned on ZL without them. Canon units from `box.sources` (the first reading of a word): `ch`, `sh`, benches and family `a` (`aiin`, `al`, `ar` …) one unit each. A break by a drawing (`/`) divides a line into two pieces; an uncertain space (`,`) counts as a space and its recall is separate.

**Result** (`spaces_measure_run.txt`; precision / recall / words whole):

| text | pair | window 2+2 | 3+3 |
|---|---|---|---|
| ZL, two halves of pages | 0.862 / 0.855 / 0.681 | 0.899 / 0.881 / 0.744 | 0.901 / 0.876 / 0.738 |
| his f49v | 0.924 / 0.768 / 0.652 | 0.862 / 0.853 / 0.720 | 0.860 / 0.842 / 0.697 |
| his f66r (paper) | 0.830 / 0.878 / 0.666 | 0.904 / 0.922 / 0.815 | 0.903 / 0.914 / 0.801 |
| null: spaces dealt anew | 0.283 / 0.003 / 0.008 | 0.277 / 0.022 / 0.013 | 0.271 / 0.037 / 0.017 |
| Latin, 17 classes | 0.735 / 0.378 / 0.177 | 0.808 / 0.649 / 0.439 | 0.838 / 0.667 / 0.474 |
| MHG, 17 classes | 0.723 / 0.544 / 0.307 | 0.848 / 0.762 / 0.588 | 0.862 / 0.776 / 0.613 |
| Latin, own letters | 0.792 / 0.346 / 0.163 | 0.824 / 0.650 / 0.446 | 0.850 / 0.667 / 0.477 |

Holds (for the most part): the space in the manuscript is given by the surroundings of the signs much more than in languages. RemoteFox's "almost 100 %" did not come out, it is 0.88 to 0.90. The uncertain spaces of the transcription (2,463 commas) are returned by the rule only in 0.52: the rule hesitates where the transcription hesitates.

**The pair rule as a list** (`spaces_show_run.txt`, learned on ZL without f49v and f66r): a space always after `aiin aiiin ain n an`, always before `q`; never after `ch sh e i k t p f d o q` and benches, never before `e i n an`. The other side decides after `y` (a space before `q o ch d l sh s …`, not before `k t air`), after `l` (before `ch o d sh q l r` and benches, not before `k y s t aiin e ar al …`), after `r`, `ar`, `al`, `s`.

**f66r lines 5 and 6** (`f66r.54`, `.55`, paper): `qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary` is returned by the pair rule whole except `okedy kodary` → `okedykodary` (`y|k`). The line under it `… dyky chctho rotaiin` → `chcthor otaiin` (`r|o` is a space for the rule). On f66r the pair errs mainly at `l` (`ol ar al` → `olar al`, `lshedy` → `l shedy`, `dalcheeeky` → `dal cheeeky`) and at the end of a line (`dard` → `dar d`, `ry` → `r y`).

**The shape of the failure** (ZL, two halves; rate of omitted / false space per space of the given kind): all 0.034 / 0.032; first space of a line 0.038 / 0.045; last 0.040 / 0.071; beside a bench 0.025 / 0.007; `l` inside a word – / 0.187; boundary of two neighbouring items of ring 1 0.048 / 0.047, but against ring 1 with items in a new order 0.095 against 0.129 (179 of 200 have at least as much), so the boundaries of items of ring 1 are not a place of errors; rings 3 and 4 neither (147 and 108 of 200). The most omitted spaces: `y|k` 526, `y|t` 356, `l|k` 259, `s|o` 230; the most false: `l|ch` 616, `l|o` 360, `l|d` 284, `l|sh` 254, `y|ch` 229.

**Rings as a stream round and round** (`spaces_rings_run.txt`, rules learned on ZL without f49v, f66r and his two pages; spaces beside the numbered signs 169 to 172 are not evaluated):

| ring | rule | precision / recall of item boundaries | new orders: recall, orders with at least as much |
|---|---|---|---|
| 1 | pair | 0.87 / 0.53 | 0.62 (0.47 to 0.75), 197 of 200 |
| 1 | window 2+2 | 0.89 / 0.61 | 0.63, 151 of 200 |
| 3 | pair | 0.83 / 0.52 | 0.53, 135 of 200 |
| 4 | pair | 1.00 / 0.50 | 0.45, 53 of 200 |
| 4 | 3+3 | 1.00 / 0.53 | 0.44, 14 of 200 |

The boundaries of items of ring 1 are read by the rule as the inside of a word (agrees with I327); from ring 1 it composes `vsaly`, `okeesodsoefchees`, `shofolsar`, `dol shkeal`, `dy dasoksher`. Ring 4 weakly the other way round, ring 3 nothing.

**What follows.** A mechanism that writes a stream of signs like Voynichese also writes the spaces; a separate step "cutting words" is not needed. The space carries its own information only at a few places (`l`, `r`, `y` before a gallows), where the transcription hesitates too. Continuation (places of failure against joints of the wheel): `../2026-11-24_joint_spaces/`.

**Limits.** One reading of a word (the first reading of the canon), alternatives not. The canon makes family `a` one unit, so a word has on average about 3.8 units and the space is 23 % of spaces (Latin 15 %, MHG 21 %): the share of spaces affects the precision. His reading only of f66r from paper and f49v; the rest is ZL. The threshold of the rule (a half) and the backoff of the window (seen at least twice) are a choice. "A small n-gram" is the window 3+3 with backoff, not a language model with Viterbi. On the rings the rule is learned on text and the wheel is not text: what is measured is whether the boundaries of items lie where the text puts a space, not whether the wheel is written like text.

**Files.** `spaces_measure_run.txt` (a, b), `spaces_show_run.txt` (c), `spaces_rings_run.txt` (d); probe `workbench/b0/2026-11-24_zdi/spaces_rule.py`, run from `data/`.
