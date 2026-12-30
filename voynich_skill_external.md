---
name: voynich
description: How to work with the repo lets_crack_voynich when you want to try your own hypothesis about the Voynich manuscript. Contains a map of the repo (folders, the TOML registries of facts, theories, tasks and job families and how to query them, the generated digests for AI, which files are generated), the goal of the project, how the manuscript is read (the wheel alphabet), the wheel f57v, the standard components (box.sources, box.wheel, VM2, short programs, box.battery), the rules of measurement and the check with planted text, where what is measured, how to write down a result and what not to use (the pool). Load before the first work in the repo, before the first line of code and always when the matter is the Voynich manuscript, the wheel f57v, folio f66r, the EVA transcription or the wheel alphabet.
---

# Voynich: how to try your own hypothesis here

A skill for people and their agents who have cloned the repo and want to run their own hypothesis. Documents and scripts are in English. Web with the results: https://voynich.rfox.eu/

## For the human: how to use this with an AI

This file is a guide for an AI agent (Claude Code or similar), so that it does things in the repo the same way as the authors: reads the manuscript correctly, uses the ready-made tools and does not measure nonsense.

1. Clone the repo and install [uv](https://docs.astral.sh/uv/). Then run `uv sync` in the repo root.
2. Run Claude Code (`claude`) in the repo root.
3. The first message: **"Read the whole `voynich_skill_external.md` and stick to it."** It is better to give it as a skill, then the agent loads it by itself in later sessions too: `mkdir -p ~/.claude/skills/voynich && cp voynich_skill_external.md ~/.claude/skills/voynich/SKILL.md`.
4. Then tell it the hypothesis normally, in your own words, for example: "I think that after each word the scribe turns the inner wheel by a quadrant. Check it on f66r and show me which words it writes and where it breaks."

What to ask of the agent:
- **First ask whether it has not already been measured** ("look into FAKTA whether someone has not tried it already").
- **Have it show the check:** the planted text must come out, otherwise the result says nothing.
- **Have it show the result on words and positions of the wheel,** not just with a single number.
- When you do not understand something, ask it. Have it explain it to you on a picture of the wheel.

- **Have it write nothing from scratch** that is already in the repo ("use the ready-made components from `scripts/box` and VM2, do not write your own loading of the wheel or the manuscript").

The agent must not try the pool (section below). If it asks you for something like that (tokens, access, deploy), say no.

## Map of the repo

**Start with `llms.txt` in the repo root.** It is generated on every site build and says what to load whole and what only to query, with current sizes. Then the digests in `docs/ai/` (one line per record, each small enough to load whole), and only then the full registries, record by record.

### Folders

| where | what |
|---|---|
| `README.md`, `INTRO.md` | what the project is, an introduction |
| `MANUSCRIPT.md`, `PROPERTIES.md`, `SCRIBES.md`, `STRANGE.md`, `NOT_A_HOAX.md` | the manuscript and what its text does, in words |
| `TODO.md`, `CHANGELOG.md` | open tasks in short; what is new, newest on top (read only the top) |
| `remotefox/` | the author's pages: the wheel alphabet, the analysis of the wheel, his readings of pages (`remotefox/cteni/*.txt`), articles. His namespace, see "Code and git" |
| `remotefox/astra/` | pages and registries of Astra, an AI agent working on the project: `machines.toml` (wheel machines searched so far), `working_machines.md` |
| `docs/` | `fakta/`, `teorie/`, `todo/` (the registries below), `FACTS.md`, `EXPERIMENTS.md`, `HYPOTHESES.md` (pages rendered from them), `smer.md` (where the work is heading), `ai/` (digests), `distributed/` (job families of the pool, VM specs), `archiv/` (old wording, Czech) |
| `scripts/box/` | the standard components (`sources`, `wheel`, `control`, `report`, `language`, `battery`); each has a README |
| `scripts/vm2/`, `scripts/bruteforcers/` | the machine for hypotheses (VM2) and short programs |
| `scripts/INDEX.md` | every script with one line of description |
| `scripts/figures/` | scripts that draw the pictures of the pages; `scripts/tools/` the site build and maintenance |
| `tests/` | unit tests; `tests/box` also guards the rules (no raw data, no copies) |
| `data/` | the transcriptions and tables; scripts are run from here |
| `data/results/<date>_<name>/` | one folder per run: `README.md` with a TOML header, the script's printout, tables |
| `images/` | scans and pictures used by the pages |
| `workbench/` | agents' scratch work, not components; do not import from it |
| `tools/` | small interactive tools in the browser: the wheel f57v to turn, words by page |
| `site/`, `index.html` | the built web site; not edited by hand |

### TOML registries

Field names of the fact and theory registries are English, of the task registry Czech; the meaning is in the table. Load a registry with `tomllib` and filter, or `grep -n -A8 '^code = "I549"'`. The recipes are in `llms.txt`.

| file | records | key | main fields | digest |
|---|---|---|---|---|
| `docs/fakta/fakta.toml` (>1 MB, never load whole) | `[[fact]]`, every measured result | `code` (`I549`; the letter is the section) | `state` (✔ holds, ⚠ weak / partial / undecided, ✖ refuted, ▽ withdrawn), `fact` (one sentence with a link to the result README), `numbers`, `check`, `section`, `who`, `note`, `sentence` (short form for the digest) | `docs/ai/facts.tsv` |
| `docs/teorie/teorie.toml` | `[[theory]]`, hypotheses | `id` (`T167`) | `text`, `who` (`RemoteFox`, `agent`, `both`), `state` (`untested`, `tested`, `tested_badly` tested in a way that does not count, `running`), `verdict`, `facts` (codes), `remotefox` (what the author said) vs `agent` (what an agent added), `axis`, `note` | `docs/ai/theories.tsv` |
| `docs/todo/todo.toml` | `[[ukol]]`, open tasks | `id` | `nazev`, `co`, `stav`, `priorita` (P0 leads to reading, P1 narrows the search, P2 code), `fakta`, `remotefox` | (small, load whole) |
| `docs/distributed/rodiny/rodiny.toml` | `[[family]]`, families of brute-force jobs | `id` | `title`, `status`, `pattern`, `numbers`, `writeup`, `remotefox`, `agent` | `docs/ai/families.tsv` |
| `remotefox/astra/machines.toml` | tables by kind of machine (`letter_input`, `bench`, `simultaneous`, `other_searches`), one line of text per machine | the machine name (`bench.e_run`) | the fact code first, then what the machine kept fixed and what it found; `limits` says what the map does not cover | (small, load whole before proposing a machine) |
| `data/results/*/README.md` | the first ```` ```toml ```` block of every result | `jmeno` | see "How to write down a result" | `docs/ai/results.tsv`, catalogue `data/results/README.md` |

A field `remotefox` holds the author's words, a field `agent` what an agent added. Keep them apart: a hypothesis of the author is not an agent's guess, and the other way round.

### Generated files: do not edit by hand

`llms.txt`, `docs/ai/*.tsv`, `index.html`, `site/` and `data/results/README.md` are written by the build (`scripts/build_site.py`, `scripts/tools/ai_digest.py`, `scripts/tools/refaktor/results_readme.py catalog`). `docs/FACTS.md` and `docs/EXPERIMENTS.md` render the registries through directive blocks. Change the source (the TOML or the result README), not the output.

## Main rule: do not reinvent, use the verified components

**Do not write from scratch anything that the repo can already do.** Loading the manuscript, reading in the wheel alphabet, the wheel, angles, the thread, the decomposition of a word into pieces of the wheel, the machine for hypotheses (VM2), nulls and the language test are ready-made components. They have unit tests and the authors verified them on known answers. Your own EVA conversion or your own table of the wheel almost certainly makes a mistake that the components have already fixed: the rings are not aligned, the cut goes by glyphs, benches are read differently from bare EVA. The result then measures the error of the tool, not the manuscript.

- Before you write a class, a function or a script, **find the component** (section "Components").
- An analysis = a short script that imports the components and itself holds only the question, the measure and the null.
- Is something missing in a component? **Add it to it, with a test**, not to a copy beside it. So that others can build on it.
- Your own implementation only with a reason, written in the README of the result.
- `tests/box` makes sure that scripts do not read raw data directly and do not write their own copies, and it fails such a script.

## The point

**The goal is to read the text.** The project's working axiom: the wheel on f57v is a cipher aid and f57v together with f66r is the manual for it. Do not ask *whether* the wheel is used to encipher, ask *how*. What is sought is a procedure that a person with a candle can manage, a reader with the same wheel reads it unambiguously and it explains every sign of the text without filler.

- **The method is reverse engineering step by step backward.** The ciphertext is the output of the last step. What is sought is the rule by which the scribe took places of the wheel. It must hold unchanged also one line lower, not only where it was found. There will be several steps and each explains a piece. The decomposition of a word must follow from the rule, not be chosen word by word.
- **A demonstration, not statistics.** Show the result on real words and positions of the wheel, for example "the wheel set like this, the thread cuts off this, the scribe copies this". Measure only what narrows the space or reads something. Coverage is a necessary condition, not a proof.
- **An anomaly is a lead.** A place where the cipher does something odd is a trace. Refuting a hypothesis is not enough: from what does not fit, make a new one and try it on another piece of text.
- **The rules are human.** Rather by quadrants and halves or "the sign above it / below it" than by 32° and elsewhere by 84°. The scribe has a few operations per sign.
- **Drift** is the state when your step does not answer the question "how does this bring reading the text closer, or understanding how the scribe uses the wheel?". Typically it is the calibration of a gauge, statistics that nobody wanted, or remeasuring of what is solved. Before you start doing it, grep FAKTA (section "What is measured").

## Before you start: look at the wheel

Look at the wheel, do not just read about it. One thinks better on a picture.

- `images/teorie/f57v_kolo_sken_s_prepisem.jpg`: the scan of the wheel with the transcription above every item. It reads clockwise, the beginning is at the upper left at the word `dairal` outside the circle.
- `images/teorie/f57v_strips_q1.jpg` to `q4.jpg`: the wheel unrolled by angle, a column is a ray, zero is 308.55°.
- `images/teorie/f66r_kresba_dole.jpg`: the bottom of f66r with two circles and a cylinder, according to the author an unfolded sketch of two discs.
- The full analysis of the wheel: `remotefox/remotefox_analyza_kola.md`, large, read it by sections. An introduction to the project: `INTRO.md` and `README.md`.

**What stands on the wheel, from the outside inward:**
- **Ring 1:** 51 items, words and groups of marks. The only `q` on the wheel is `qokar`.
- **Ring 2:** the row of seventeen four times around, `o l d r v x k m f/p 169v t s? 170 171 y e 172`. The copies differ only in the 9th place (`f f p p`), one copy is one quadrant.
- **Ring 3:** 31 items.
- **Ring 4:** 36 items, mostly signs of the row.
- **Centre:** eight inscriptions.

The working model of turning: rings 1 and 2 stand, rings 3 and 4 turn together (discs `12|34`).

Places of the row are counted in the text from 1 (`o` = 1), in the code from 0. The wheel as a table is printed by `python -m box.sources wheel rings`. What a thread through a place of the row crosses is shown by `python -m box.wheel.geometry_vm pointer <place>`.

## Canon: how the manuscript is read

It holds before any code. Code that reads the bare EVA transcription measures something different from the rest of the project. The full wording is in `remotefox/remotefox_abeceda.md`.

1. **A word of the manuscript is composed of steps of the wheel.** The wheel emits items and signs step by step, a word arises by arranging them. Do not demand that a part of a word be a whole single item.
2. **The manuscript is read in the wheel alphabet, never as bare EVA:**
   - `ch` and `sh` are signs of the wheel;
   - a bench gallows (`ckh`, `cth`, `cph`, `cfh`) is not on the wheel; it is read as one unit as written. How the scribe writes it with the wheel is a hypothesis to test, not a choice of the reading: the switch `sources.Alphabet(bench=…)` has `unit` (the default), `mark` and `split` (`e` + sign + `e`, the reading before 9 Nov 2026, kept for old runs);
   - the family `a` (`aiin`, `ain`, `ar`, `al`, `am`, `air`) is one sign;
   - `g` = `m`, bare `h` = `e`, `b` = `in`, `u` = `an`.

   Alternatives are taken per occurrence: a word gets the reading that the wheel composes, not one fixed reading for the whole book.

   The article [Signs that are not there](remotefox/remotefox_eva_errors.md) shows on the scans where the ZL transcription is wrong. The author reads `b` as `n` and `u` as the ending `an` or `in` there; the code above still reads `b` = `in`. His corrections of single words are in `data/remotefox_word_readings.tsv` (`{a|b}` = either, `?` = uncertain), and `box.sources` applies them over the rules. The author's readings of whole pages plus these rules and corrections are called REVA.
3. **`k` and `t` are not merged**, they are different places of the row. `p`/`f` is open, the default is without merging.
4. **The rare letters of the ZL transcription are the transcriber's caution, not signs:** `j` → `d`, `I` → the `c` stroke of place 16, bare `c` → `e` or a begun bench.
5. **A cell of the key is a sign, not an item.** Every sign of the row stands on the wheel at least five times and all its occurrences carry the same letter. Homophones are built into the wheel.
6. **`r` and `s` are two letters, but ZL often confuses them.** Where a result stands on them, state it also with `canon_alphabet.unit_readings(rs_hook=True)`.

All this is done by `box.sources`. Read the manuscript through it and do not write your own conversion.

## Axioms

- **The text carries content, the wheel is an aid, not a generator.**
- **Direction of cause:** manuscript = cipher(plaintext, setting of the wheel, procedure). The wheel creates the words of the book and the book carries the fingerprint of the wheel, never the other way around. A pattern in the text is a trace of the setting of the wheel and of the plaintext, not "the page sets" or "the scribe chooses".
- **The scribe adds nothing to the ciphertext.** Every sign is an output of the procedure with the wheel, filler does not exist.
- **The scribe is a human without a computer:** few steps per sign, a small turn, recognizable pieces. Errors are only local, a wrong piece, never a state thrown off for the rest of the line. A cleanly written rare shape is not a scribe's error, it is an error of the theory.
- **Words do not link to each other, the cipher erased it.** Do not measure word linkage or a key in word frequencies.
- **The seam (the end of a word → the beginning of the next) is a fingerprint of the state of the wheel.** The seam table is ready in `box.language.seam_table`, do not compute it again.

## How to run

You need [uv](https://docs.astral.sh/uv/). Scripts are run from `data/`:

```
cd data && PYTHONPATH=../scripts uv run --project .. python ../scripts/<skript>.py > results/$(date +%F)_<jmeno>/<jmeno>_run.txt
```

First create the result folder with `mkdir -p`. Modules are run the same way: `PYTHONPATH=../scripts uv run --project .. python -m vm2 …`. The C core of VM2 is built in the repo (`scripts/vm2/vm2_lib.py`). After changing `vm2.c` rebuild it: `python -m vm2 build`.

Run tests only for the modules that you touched, and always with a hard timeout, because the whole suite is large:

```
timeout -s KILL 300 uv run pytest -q tests/box tests/<tvoje>.py
```

**Memory:** load nothing whole, neither all checkpoints nor large lists. Work in pieces. Chop a long computation into parts.

## Do not use the pool

The repo has a distributed pool that the authors use for brute force: `scripts/lamac_api.py`, `lamac_queue.py`, `try`, `deploy`, the job files `data/*_jobs.txt` and `box.job`. **Call none of it.** It is the authors' operation, it does not work without access anyway and you do not need the code for it. Run everything locally. `box.report.Progress` without the pool only prints progress to stderr, that you may use freely.

## Components: search first, then program

How to find what already exists:

1. The table "What I want → what to call" in `scripts/box/sources/README.md`.
2. `grep -n <topic> scripts/INDEX.md`, where every script is with a description.
3. `grep -n <topic> docs/fakta/fakta.toml`, whether someone has not measured it already.
4. What a component lacks, add to it, with a test.

A table of the wheel by angles built outside the components does not work: the rings are not aligned and the cut goes by glyphs, not by items.

### Data and the wheel

| I want | where |
|---|---|
| the manuscript, a page, words with all readings | `box.sources.pages()`, `page("f66r")`, `words(page=…)`, `word.readings()`; f66r: `box.sources.f66r`; where each thing comes from: `python -m box.sources where` |
| possible extra letters at paragraph and line starts, e.g. `pdaiin` → `p` + `daiin` | `from box.language import attached`, then `attached.candidates(scope="paragraph")` or `attached.candidates(base="daiin")` (A21, ZL only). `attached.evidence()` in the full repo includes E14, non-matches and gallery links. See `scripts/box/language/README.md`. |
| the separator before a word, uncertain spaces | `word.before`, `box.sources.divisions(line)`, `box.sources.joined(words)` |
| items of rings 1–4, the row (68 places) | `box.sources.wheel.rings()`, `items(k)`, `row()` |
| the angle of each glyph | `box.sources.wheel.glyphs(k)`; rings as arrays by 0.1° `box.wheel.angle_rings.load()` |
| what a line crosses and cuts out | `box.wheel.cut` (`cross`, `Rule`, `pieces`); overview in `scripts/box/wheel/README.md` |
| what lies under the thread or the ruler | `python -m box.wheel ruler <θ> [--discs "1\|2\|34"] [--turn 1=5.3]`, `thread <θ>` |
| where one line composes a word | `python -m box.wheel word <word> --most 3 [--thread]` |
| decomposition of a word into pieces of the wheel (envelope) | `box.wheel.envelope.decompose(word)` |
| beaks, aiming, turns, runs of marks | `box.wheel.geometry_vm` |
| an angle as a human setting ("the beak on a sign") | `box.wheel.thread.point_at(ring, angle)`, `row_place_named("170 q4")` |
| a mark as a knife between discs, a disc set by a mark | `box.wheel.knife`, `box.wheel.dialing` |
| all ways in which a wheel with three discs writes a word | `box.wheel.ways` |
| the seam table | `box.language.seam_table` |

`data/f57v_prstence.tsv` is a raw table without corrections of the reading of the wheel. Do not edit it and do not read it directly, the corrected reading is given only by `box.sources.wheel`.

### VM2 (`scripts/vm2/`, C core, README there)

A machine for verifying hypotheses and for brute force. A hypothesis is a program, not a new script. The model of the scribe from which the VM proceeds is in `docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md`, the sections "Requirements of 1 Nov" and "Requirements of 2 Nov".

| I want | where |
|---|---|
| to write a hypothesis as a program | a `.vm2` text, model `scripts/vm2/examples/program0.vm2`; `vm2.asm.parse`, `asm.compile_program` |
| to read backward, to write forward | `vm2.core.sections`, `core.decode`, `core.forward` |
| planted text and null | `vm2/check.py` |
| a program on pages against null | `python -m vm2 program0 --pages f66r,f58r --gap bench+next [--trace t.jsonl]` |
| step by step, what the VM does | `--trace` (JSONL: letter, view, angle of the line, a piece from the wheel, state) |
| the scribe's last step (outer layer) | `vm2.outer`, model `scripts/vm2/examples/two_pieces.vm2`, `python -m vm2 outer --file P --pages f66r …` |

### Short programs (`scripts/bruteforcers/short_programs/`)

| I want | where |
|---|---|
| a program of 1 to 3 scribe steps | `steps.py`: `INPUTS`, `STEPS`, `OUTPUTS`; `Composer.codebook` |
| how many words of a page the program writes | `reading.Coverage(…).per_setting(book)` |
| nulls | `reading.py`: `dealt_words`, `dealt_pieces`, `positional_dealt` |
| the state of the wheel as an operation (turn, aiming, autokey) | `wheel_rules.py` |
| a forward sieve without a key | `forward_sieve.py` |
| further families | `ei_step.py`, `instructions.py`, `word_grammar.py`, `two_turns.py`, `spans.py`, `bench_sieve.py` |

### Language test: `box.battery`

Reading backward gives for each word a sequence of places of the row. `box.battery.decrypt` asks whether a European language is behind it: languages in 17 classes, a free swap into Latin script, a dictionary. Each stage compares against a null computed by the same code. The description is in `scripts/box/battery/README.md`.

### Planted text: `box.control`

The check for a new family of programs, described in `scripts/box/control/README.md`.

## How to write an analysis

An analysis is a short script that **imports** the components and itself holds only the question, the measure and the null. The procedure:

1. **The question in one sentence** and a prediction: what comes out if the hypothesis holds, and what if not.
2. **Find the components** (section above) and the FAKTA on the topic. When something is missing in a component, add it to it, with a test.
3. **The measure and the null with the same code.** The null keeps everything known (word lengths, the page, the seam) and breaks only what you ask about.
4. **The check:** text planted by your hypothesis (`vm2/check.py`, `short_programs/plant.py`, `box.control`) must pass the measure and shuffled text must not. Only then the manuscript.
5. **The printout:** the source of the text, the number, the null, and above all a demonstration on words and positions of the wheel.
6. Write the result down (section "How to write down a result").

A skeleton (runs about 2 s, verified):

```python
"""
Question: do the words of a page fall apart into fewer pieces of the wheel than the same letters dealt among the words?

Measure: the mean of the fewest pieces of the wheel per word (box.wheel.envelope), over the words that decompose.
Null: the letters of the page dealt anew among its words, word lengths kept, the same code.
Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/<this>.py --page f66r
"""

import argparse
import random
import statistics

from box import sources
from box.wheel import envelope


def fewest(spelling: str) -> int | None:
    found = [n for v in envelope.decompose_spellings((spelling,)) if (n := v.fewest()) is not None]
    return min(found) if found else None


def measure(spellings: list[str]) -> tuple[float, int]:
    sizes = [n for s in spellings if (n := fewest(s)) is not None]
    return statistics.mean(sizes), len(sizes)


def dealt(spellings: list[str], rng: random.Random) -> list[str]:
    letters = [c for s in spellings for c in s]
    rng.shuffle(letters)
    out, at = [], 0
    for s in spellings:
        out.append("".join(letters[at : at + len(s)]))
        at += len(s)
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--page", default="f66r")
    parser.add_argument("--draws", type=int, default=200)
    args = parser.parse_args()

    words = sources.words(page=args.page)
    print(f"source: {words[0].source.name} ({words[0].source.reading}), {len(words)} words")
    spellings = [w.written for w in words]
    value, count = measure(spellings)
    rng = random.Random(1)
    nulls = [measure(dealt(spellings, rng))[0] for _ in range(args.draws)]
    print(f"manuscript: {value:.3f} pieces per word over {count} decomposable words")
    print(f"null: median {statistics.median(nulls):.3f}, as low or lower {sum(n <= value for n in nulls)} of {args.draws}")
    for w in words[:5]:
        print(f"  {w.written:12} fewest pieces {fewest(w.written)}")


if __name__ == "__main__":
    main()
```

On f66r it prints 2.18 pieces per word against a null of 3.73. **This null is deliberately weak, though:** dealt letters break the structure of words, so it is beaten by any text that has some word structure, even without the wheel. It is a "rigid word interior", not a proof about the wheel. A real analysis needs a null that holds the word structure (`reading.dealt_pieces`, `positional_dealt`, whole words shuffled), and a check with planted text. The error "the null is too weak, so everything comes out" is the most common trap of the project.

## Rules of measurement

- **The check must pass, otherwise the numbers say nothing.** It has three steps: planted text, shuffled text, the manuscript. Write the prediction into the printout before the run on the manuscript.
- **Planted text in the shape of the manuscript:** word lengths from the manuscript, the plaintext runs across word boundaries, without filler and without scribe errors. The planted text must come out first, clearly above the others, and the shuffled text must not win. When it fails, the tool is fixed; it says nothing about the manuscript.
- **The verdict is the gain of the manuscript over a null computed by the same code.** A stronger search also finds a deeper nonsense. A negative result without a passed check is "weak", not "ruled out".
- **The null must hold what is known:** the seam, the page, word lengths. For a candidate the nulls are `dealt` (places dealt among words) and `words` (whole words shuffled). Only above `words` does a plaintext that runs across words show up. A high score above `dealt` is also reached by a rigid word interior.
- **A candidate from a large family is an outlier against the whole family** (z over the median and MAD, with the number of programs), not "passed a fixed threshold". The best of thousands always passes. Verify it with other draws and shuffling.
- **Count distinct programs, not records.**
- Where there is a reading of the page by the author (`remotefox/cteni/*.txt`), `box.sources` takes it as the default. Otherwise the source is ZL with his single-word corrections (`data/remotefox_word_readings.tsv`). State the source of the text.

## What is measured

- FAKTA: `docs/fakta/fakta.toml` (grep by a word, or the digest `docs/ai/facts.tsv`), readable in `docs/FACTS.md`. Marks: ✔ holds, ⚠ weak / candidate, ✖ no, ▽ withdrawn.
- Wheel machines searched so far: `remotefox/astra/machines.toml`. Before proposing a machine, find the nearest one there and follow its fact code.
- Results: `data/results/<date>_<name>/README.md`, the catalogue in `data/results/README.md`, the overview of experiments in `docs/EXPERIMENTS.md`.
- Theories and tasks: `docs/teorie/teorie.toml`, `docs/todo/todo.toml`, `TODO.md`.
- Babble, i.e. neighbouring words differing in the number of `e` or `i`, is measured, do not measure it again: I213, I224, I225, I265, I269, I274, I278, I283.
- Results with the old VM (before VM2) are not taken as valid.

## How to write down a result

1. A script into `scripts/`, entirely in English (identifiers, docstrings, printouts). The docstring states the question, the measure, the null, the check and "Run from data/: …". Add a line to `scripts/INDEX.md` and a test to `tests/`.
2. The output into `data/results/<date>_<name>/<name>_run.txt`.
3. `README.md` in the result folder, in English:
   - what it says in human terms and the verdict in a word (holds / weak / no / undecided);
   - the check;
   - limits;
   - **the exact command for each printout**.

   **No number that is not in a printout.** The README starts with a header in a ```` ```toml ```` block; the site build fails without it. Copy it from a recent result, for example:

   ```toml
   date = 2026-12-18
   name = "my_check"
   family = ""
   what = "What the run does, in one sentence."
   question = "The question."
   measure = "The measure."
   null = "The null."
   control = "The check with planted text."
   script = "scripts/<path>.py"
   verdict = "weak"
   result = "The result in one sentence, with the numbers."
   facts = []
   ```

   `name` is the folder name without the date, `facts` the fact codes (left empty; the authors fill it in).
4. When you want to send it to the authors, send a fork or a pull request with the result. Do not write into FAKTA and `remotefox/`, the authors write those.

## Code and git

- Take data only from `box.sources`. A script that opens a raw source directly (ZL, `remotefox/cteni`, `f57v_prstence.tsv`) fails the tests in `tests/box`.
- `remotefox/` is the author's namespace: do not change his hypotheses and readings.
- A change of the reading layer (`box/sources`, `corpus.py`) changes the fingerprint of the reading. Older checkpoints are then not loaded, and that is intended.
- Do not name machines in printouts, only the architecture (x86, aarch64). State cost in core-hours.
