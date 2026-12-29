# 2026-10-26 wheel_ring_state

```toml
name = "wheel_ring_state"
date = 2026-10-26
datum_zdroj = "git: commit 3306ae3a, which added the oldest file"
family = ""
what = "Output ring as a hidden state and a graph of figures (I211, I212)"
question = "Does a hidden state \"which part of the wheel the scribe copies from\" explain the words of the manuscript better than the same wheel with its items dealt anew between the rings, and do the transitions between the states of consecutive words follow the graph of the figures of the centre?"
measure = "held-out log-likelihood per word (EM on half the pages, scored on the other half, both ways; f66r and plants of one page: odd and even lines), z of the best variant against the wheel null, the share of words explained by one whole item / one half / without letters / by the escape (at the Viterbi state), the mean run of the same ring, the free transition matrix and the share of its transition mass on the edges of the hands' and the gazes' graph (z against the words shuffled in their lines), BIC beside."
null = "(1) the wheel: the items of rings 1 to 4 dealt anew over the places of all four rings (the count of items of every ring and the stock of pieces kept; what a ring holds broken; the geometry of the places kept, so quarters and rays stay), 20 draws for the manuscript, 10 for plants; (2) the text: the words shuffled in their lines (the sequence broken), 10 draws (plants 6)."
control = "box.control (scripts/box/control/README.md), two registrations printed before anything is measured: EMISSION (holds z_wheel >= 3) and GRAPH (holds z_graph >= 3). Plants: Latin from box.sources.corpora, every plain letter one cipher word, written through the key letter -> item of the state's part (D: the item of the input ring, then its ray's item on the output ring), whole 0.7 / half 0.15 / one unit 0.15, the graph component of the state walked along the hands' graph (figure k = ring / quarter k), the other component uniform; the seam start, local errors and the shape of hand 2 by box.control. Negatives in the plant's frame: the same key with the state drawn at random every word (\"random\"),…"
script = "scripts/analysis/kolo/wheel_ring_state.py"
scripts = ["scripts/analysis/kolo/wheel_ring_state.py"]
commit = "3306ae3a"
verdict = "holds / no"
result = "emission holds (z +4.1 / +5.3 / +6.9, f66r +7.9; best input → output ring, output mainly rings 1 and 3, row nowhere); figure graph no for the hands (z +0.3 / +0.6 / −3.1, power 1.00), f66r weak (−2.3, power 0.12). · I211: Output ring as a hidden state (HMM over the words of a line, emission = pieces of items of a part of the wheel): words come from pieces of one ring better than on a wheel with items dealt anew among rings; best input → output ring (D), output mainly rings 1 and 3, row nowhere. It measures composition from one ring, not a sequence of states (z_wheel hands +4.1 / +5.3 / +6.9, f66r +7.9 (rs_hook +4.5); output occupancy D ring 1 0.34 / 0.68 / 0.60, f66r 0.55; ring 3 0.57 / 0.24 / 0.32, f66r 0.34; ring 2 0.00 everywhere; leak 0.15 / 0.17 / 0.19, f66r 0.14; whole item 0.07 to 0.08) · I212: Graph of the figures of the centre as state transitions (hands 1 → 2, 4; 2 → 4; 3 → 4, 2; 4 → 3, or views) between neighbouring words of a line: no for the hands, f66r weak (z_graph hands +0.3 / +0.6 / −3.1 (power 1.00), f66r −2.3 (power 0.12); transition mass on the hand edges 0.43 / 0.38 / 0.39 against shuffled words 0.43 / 0.37 / 0.43)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Output ring as a hidden state and a graph of figures (I211, I212); docs/fakta/fakta.toml I211; docs/fakta/fakta.toml I212"
facts = ["I211", "I212"]
files = ["wheel_ring_state_run.txt"]
data_in_git = true
filled = "auto"
```

Output ring as a hidden state and a graph of figures (I211, I212)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_ring_state_run.txt](wheel_ring_state_run.txt).
