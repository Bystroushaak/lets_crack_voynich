# Drift clock in a line (task 03), CORRECTED: the loss of the long run of `e` with gallows is for the most part the seam

```toml
datum = "2026-12-24"
jmeno = "lab_drift_clock"
rodina = "astrolab_lab"
co = "Machines in which a gallows word carries a letter, a mark (t with a chance growing by steps) and a run (long with a chance falling by steps), stepping by word, by use of a gallows, by use with other words giving part of the long run back, or only for the first gallows of a line; steps of the size found in the manuscript."
otazka = "What moves the drift of k to t and of long runs of e along a line: a step with every word, or only when a word with a gallows is written?"
mira = "Two slopes of the share of t (and of runs of two or more e, and of words beginning with q) among gallows words that are not first or last in their line, fitted together inside the line with the line mean taken off: per use (each further gallows word before it) and per word (each further word before it)."
nula = "The marks and runs of the counted words of a line dealt among their places in the line (500 deals)."
kontrola = "Both machines written into the lines of language B with the steps of the manuscript, 10 texts and 200 deals, seen = under 1 %: the stepping rules are seen (by use 7 of 10, by word 8 of 10, by use with others back 10 of 10), first only is not; but the planted texts had no seam, and a stateless word chain reproduces the give-back fully and the loss for 60 %, so the control did not hold for the manuscript."
skript = "data/results/2026-12-24_lab_drift_clock/machine.py"
verdikt = "open"
vysledek = "Run of 2 or more e per use -0.058 / -0.060 (z -5.26 / -5.33, 0/500) in ZL / IT, per word +0.018 / +0.019; but a word chain without state gives the give-back fully and the loss for 60 % (above the chain z -2.4 / -1.3); the drift of k to t (+0.012 / +0.007 per use, z +1.02 / +0.62) and the loss of q undecided."
fakta = []
skripty = ["data/results/2026-12-24_lab_drift_clock/machine.py"]
soubory = ["data/results/2026-12-24_lab_drift_clock/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_drift_clock), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** `f66r.53` `shdy qotedy chdy chedy qotedal chcpheor ykady dar qotey kolar` and M35 (neon2): from left to right in a line `t` grows against `k` and `ee` falls. After `discs_in_turn` (the memory of the gallows ticks with words with a gallows, the memory of the run of `e` with every word) the same question for the drift: a step with every word, or only when a word with a gallows is written?
- **Machines (round-trip `7 495 / 7 495` letters of `folded17`):** a word with a gallows carries the letter, a mark (`t` with a chance growing by steps) and a run (long with a chance falling by steps). `by word`: a step for every word of the line before it. `by use`: a step for every word with a gallows before it. `by use, others back`: the same, and every other word gives a part of the long run back. `first only`: only the first gallows of a line has a long run more often. Steps of the size of the manuscript.
- **Measure:** words with a gallows `k`/`t` other than the first and last word of a line. Two slopes of the share (`t`; run of 2 or more `e`; word begins with `q`) estimated **together and inside the line** (line mean taken off, so the composition of lines does not enter): **per use** = with each further word with a gallows before it, **per word** = with each further word before it. Null: values dealt among the counted words of the line.

## Calibration (10 texts, 200 deals, seen = under 1 %)
| machine | long run: per use | per word | `t`: per use | per word |
|---|---|---|---|---|
| `by word` | `-0.000` (0/10) | `-0.021`, `z -3.2` (8/10) | `-0.005` (0/10) | `+0.023`, `z +2.9` (7/10) |
| `by use` | `-0.032`, `z -2.8` (7/10) | `-0.004` (0/10) | `+0.033`, `z +2.7` (6/10) | `+0.002` (0/10) |
| `by use, others back` | `-0.057`, `z -4.8` (10/10) | `+0.019`, `z +2.6` | `+0.031` (5/10) | `+0.004` |
| `first only` | `+0.002` (0/10) | `-0.008` (0/10) | - | - |

## Result on Currier B (500 deals; ZL / IT; lines other than first lines of paragraphs, 6 000 / 5 986 words)
| property | per use | z | per word | z |
|---|---|---|---|---|
| **run of 2 or more `e`** (share 0.246) | **`-0.058 / -0.060`** | **`-5.26 / -5.33`** (0/500) | `+0.018 / +0.019` | `+2.70 / +2.91` (3/500, 0/500) |
| `t` against `k` (share 0.311) | `+0.012 / +0.007` | `+1.02 / +0.62` | `+0.010 / +0.014` | `+1.47 / +2.03` |

Word begins with `q` (share 0.389): per use `-0.020 / -0.019` (`z -1.7 / -1.6`), per word zero. First lines of paragraphs (1 589 / 1 610 words): long run per use `-0.047 / -0.057` (`z -2.28 / -2.74`). Course against the line mean by the number of words with a gallows before the word (ZL): `+0.061; +0.005; +0.007; -0.032; -0.035; -0.060`; `t`: `-0.054; -0.014; 0.000; +0.030; +0.051; +0.034`.

## Verdict (corrected by the check `2026-12-24_clock_null_check`)
1. **The numbers hold, the interpretation does not.** The slope of the long run of `e` per gallows (`-5.8` points at the same position) and the giving back by other words (`+1.8`) are for the most part given by a text composed as a **word chain without any state**: the word chain gives the giving back whole and the loss for 60 %; above the chain `z -2.4 / -1.3` remains. It is a selection through the seam: a word in `-y` (the one with a long run) has a gallows after it more often, so a word after which more gallows still come in the line is a selected kind of word.
2. **UNDECIDED** (unchanged): the drift `k → t` and the loss of `q`; `k → t` is above the word chain only by `z` about `+2`.

## Forced condition onward
No "part that is consumed by gallows" follows from this. My planted texts did not contain this check, none of them had a seam. Measure slopes along a line with the line mean taken off and against a word chain.

## Limits
Linear slopes on shares; "use" counts also `p`/`f` and the edge words of a line; "the room in the line is running out" excludes the sign (more written words at the same number of gallows gives more long runs), but the word chain gives that sign as well.

Review note (25 Dec 2026, wheel agent): corrected by clock_null_check; the content is in I680.
