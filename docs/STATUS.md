# Where we are

State of 28 Dec 2026: what the project does now, what the text forces and what is open. The codes in brackets are rows of the [measurement tables](FACTS.md); what is new day by day is in the [changelog](../CHANGELOG.md). The pages of the plan as they stood on 6 Nov are in the archive: [tasks](archiv/TODO_2026-11-06.md), [direction](archiv/smer_2026-11-06.md).

## The question

The wheel on f57v is an enciphering aid, and f57v together with f66r are instructions for it (RemoteFox's axiom). So the question is not whether the text is a cipher. It is how a scribe with a candle enciphers with the wheel, so that a reader with the same wheel reads the text back without ambiguity. Every sign of the text must be explained by the procedure, with no filler. The analysis of the wheel sign by sign is [here](../remotefox/remotefox_analyza_kola.md), his theory [here](../remotefox/remotefox_teorie.md).

## How we look

We take one odd place in the text and ask what the hand on the wheel had to do there. That one forced operation is kept, and a small machine is built that writes the line and reads it back. Where the machine breaks, a new condition comes out. The operations are collected in a table: each is forced, excluded or open, and each has a place in the text and a run that decided it. This is a reverse solving of the procedure from its traces, instead of guessing a procedure and measuring it. The runs are imported as measurements into `data/results/*_lab_*` (195 so far, not reviewed one by one), with the shared code in [the lab folder](../data/results/2026-12-24_astrolab_lab/README.md).

## What the text forces (December)

- **The places where writing stops leave traces.** At the end of a line, before a drawing in a line and at the end of a paragraph, the text changes in three ways against words of the same length inside lines. Words with a run of `e` are about half as frequent (I685), a gallows or a bench is rarer (I686), and `q` thins out towards the end of a paragraph (I687). Across a drawing the word before it takes the line-end endings `-ry` / `-ly`, but not `-m` (I679).
- **A line carries a state.** Inside a line of B the share of `t` against `k` grows with the number of gallows words already written (I680). The first sign of a line changes one way down a paragraph (I682). In A the extra first sign of a line goes with the line above (I684).
- **A gallows inside or before a bench follows one state of the hand** in B (`ckh` / `cth` against `kch` / `tch`; I690). This is the first forced operation of the table with a place on a clean page.
- **Sheets.** The pages of one sheet are more alike than section and hand explain (I681, weak).

## What is excluded (December)

- A whole word does not carry a plaintext word through a code book (I683).
- The drawn wheel read as a 4 × 17 syllable table writes only a small part of the text (I688).
- A frame of four pointers and 17 inputs does not write the clean pages better than the same frame over a dealt ring (I689).
- A fixed key that writes one plain letter into the core of every word (I691).

## What is open

- **Two brute forces over the wheel with a criterion written before the results:** [ring 2 to ring 4 as a rotor](../data/results/2026-12-27_wheel_r2r4_rotor/README.md) (in preparation) and [the syllable table](../data/results/2026-12-27_wheel_syllable_table/README.md) (stopped at stage 0, I688). The criterion: fit on odd leaves, test on even leaves, a plant must come back, three nulls and dealt wheels must be beaten. Discussion in [issue #19](https://github.com/Bystroushaak/lets_crack_voynich/issues/19).
- **Which operations the table still lacks.** Every place where writing stops (I685 to I687), the state of the line (I680, I682) and the sheets (I681) wait for an operation of the wheel that would make them.

## How to help

- **Human gibberish for comparison:** text invented by people, handwritten or typed, with the source in the header. See [the contributed texts](../data/gibberish_contributed/README.md).
- **Issues and pull requests** on [GitHub](https://github.com/Bystroushaak/lets_crack_voynich). A measurement is most useful with a script, a null computed by the same code, and a check that the method finds a planted signal.
