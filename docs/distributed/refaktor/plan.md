# Refactoring scripts/ and data/: plan

State of 29 Oct 2026. Script manifest: [manifest_souhrn.md](manifest_souhrn.md) (data in `manifest.toml`). Data manifest: [data_souhrn.md](data_souhrn.md) (D0), data in `data_manifest.toml` (recomputed for D1), move map `data_moves.tsv`.

## Why (RemoteFox 29 Oct 2026)

- "scripts has hundreds of scripts dumped in the toplevel. i'd like to split it up and structure it"
- "so that i can find my way around it and so that it's clearly structured and easy to survey for the subagents too, so that the ballast of this month's history gets thrown out"
- "i'd like to start digging into the code a bit more, so far it's 100% vibecoded and architecturally it's starting to fall on our heads"
- Boxes: "no agent has to invent standard components and could simply import them"; the new cracker "imports the loading of voynichese, plugs its theorem verifier into it as code, plugs a progress bar into it and the output checking".
- `analysis/`: "one place where all the analyses we do in modern ways over the pages validated by me are … the current view of the voynich in the form of code".
- Archive: "it's ok that the archive stops being runnable".
- Tests: "i want agents to be able to add code and run only a relatively small subset of tests that finishes in under five minutes"; "it makes no sense to test the alphabet loaders again when adding a bruteforcer … already debugged components".
- Data: "folders by date with a clear readme of what it was, what it measured, what the result is, maybe a link to the script or bruteforcer"; `results/yyyy-mm-dd_name/`, possibly `results/yyyy-mm-dd_family/yyyy-mm-dd_name/`; "data probably shouldn't be in git. results if they are small can be".
- The VM and sources switch the reading of the alphabet (TODO T128, [VM2 brief](../vm/wheel_vm2_zadani_2026-10-29.md)); the VM stays outside the box, in the top level of `scripts/`.

## Target tree

```
scripts/
  lamac_queue.py        runner (the systemd units on the machines call it by this path)
  box/                  library: sources, wheel, language, plaintext, score, control, report, memory, job, native
  bruteforcers/<name>/  cracker = README + theorem verifier; the rest from box
  analysis/<topic>/     live analyses over the canon and its readings
  wheel_vm/             VM (unchanged until VM2)
  pool/ figures/ tools/ glyphs/ plants/
  archive/ archive/analysis/   frozen evidence, not runnable, README with a line per script
tests/                  mirrors the tree; an agent runs only the tests of her code
data/results/yyyy-mm-dd_name/   README (what, measure, result, script, commit, FAKTA) + dumps
```

## Decisions

| item | decision | why |
|---|---|---|
| archive | frozen, not runnable; archive tests go to `tests/archive/`, pytest does not collect them (RemoteFox: "we can probably move the tests to the archive too, we don't have to delete them") | an old fact is reproduced by checking out the commit |
| imports | absolute from the root of `scripts/` (`from box.language import lines`), every folder a package, `PYTHONPATH=../scripts` unchanged | one rule; no `PYTHONPATH` across all folders (name collisions, hidden structure) |
| runner | stays in the top level | moving = rewriting the units on the machines; separately after review (T130) |
| pool | the bundle carries all live subfolders; runner map with paths; a job without a prefix = error (today it runs `lamac.py`, which goes to the archive) | fail loud |
| links in documents | after each move the paths (`scripts/X.py`, `data/…`) in documents and `remotefox/` are rewritten according to the manifest (RemoteFox: "you can rewrite the documents and remotefox/ if it's about some links"); a missing target = build error | agents read markdown from files, not from the web: a map only in the build would leave them with the old paths |
| `wheel_vm_power_merge` | stays in `wheel_vm/` | `wheel_vm*` locked until VM2 |
| `verify_collect` | archive | verifies only sieve checkpoints; the oversight round in the skill is adjusted |
| `fingerprints` | archive | the canonical reader is `box.sources`; the skill `voynich` (Canon, point 3) is adjusted |
| outputs | `data/results/…`; `checkpoints/`, `pool/`, `try/` stay | the runner on the machines writes into them |
| tests | the test tree mirrors the code; a group under 5 min; the whole suite when merging into `main` | debugged components are not tested again |

## Battery of analyses (goal of phase 3a)

RemoteFox 29 Oct: "those analysis scripts should maybe be runnable all at once somehow. all of them return some results. a collector takes all the results and dumps them into two files, analysis_results.toml for you and analysis.md for me, which will be somewhere in the page. that's the view of voynich through statistics and analyses. when we form a new hypothesis about the interpretation of the alphabet, or make a clean transcription of pages with errors, we just run it again, read the results and keep working with them".

- Contract: every analysis `run(sources) -> Result`; `sources` = `box.sources` with a choice of transcription (his reading / ZL / new transcription) and of alphabet profile (T128). `Result`: the question, named numbers, null and check (passed / no), verdict in a word, FAKTA code. A script can also be run on its own.
- Runner `analysis/run_all.py --transcription … --alphabet … [--fast]`; heavy analyses through the pool.
- Collector: `data/results/YYYY-MM-DD_analysis_<transcription>_<alphabet>/analysis_results.toml` (agents) and `analysis.md` (RemoteFox, on the web), with a diff against the previous run: what moved and where.
- An analysis with a failed check is marked in `analysis.md`; its number is not a fact.
- One list of pages that carry results (one TOML, not one per analysis; RemoteFox: "that's more like one sheet, say a toml with a list of places. ideally i'd like to get rid of lots of pages over time, on the other hand when we recompute it, i currently want to update them"): after a run of the battery they are updated according to it; hypotheses on his pages only with his confirmation. The list is at the same time a map of which pages to retire over time.
- `Result` and the collector are a component of the box (phase 2), crackers report in the same shape.
- Two kinds of pages (RemoteFox 29 Oct): **wiki** = only the current state, at most a link to the old (FAKTA, KARTA, SIFRA, smer, TODO, alphabet…; the wheel analysis too in time); **research and log** = gradual entries with history (ZMENY, log, EXPERIMENTY, attempts on the wheel), eventually to the archive. FAKTA as wiki: the battery overwrites the numbers at a code with the current ones, the history of values is in EXPERIMENTY and in git; withdrawn ones stay in FAKTA in a section of their own at the bottom (RemoteFox: "it's basically like the scientific method … the withdrawn ones should be somewhere at the bottom so it doesn't bother but it's ok to have them there"). The list of pages with results carries the field `druh = "wiki" | "log"`.
- The first run over his readings also recomputes the seam table (I145; RemoteFox: "recompute it again, you're right") and the result goes to him before anything is overwritten.

## Web: directives and the build as a package

RemoteFox 29 Oct on synced blocks and data in markdown: "ideal would be something like synced blocks that are taken from a canonical source somehow and displayed elsewhere"; "in markdown a special snippet code that causes toml data to be inserted … so that it doesn't have to be only a table, but maybe a visualization that is rebuilt based on the data. but i don't want to slow down generating the web when the source hasn't changed"; on the proposal "i agree, good idea"; build "you can also refactor it somehow … split it more into submodules".

- Directive = fenced block with an info string: `include` (a section of another page by heading anchor = synced block; the canonical place stays where it is), `fakta`, `todo`, `teorie` (rows from TOML), `results` (results of the battery / README header of a result, `view = …`).
- Renderer = a module with `depends(args) -> [paths]` and `render(args, data) -> html`; next to the README of a result there may be a `view.py` (its own view).
- Cache: page key = sha of the markdown + sha of the dependencies + sha of the renderer code; with the source unchanged nothing is computed.
- Fail loud: unknown directive, missing anchor, nonexistent code = build error.
- `FACTS.md` and `TODO.md` = introduction + directive; only the TOML is written by hand. Agents: the state is written once at the canonical place, elsewhere `include`.
- `build_site.py` (2,756 lines in one file) → a package (cache, documents, directives and renderers, links, galleries and scans, previews, CLI) with a README and tests by parts. After phase 1a (which changes the link rule in `build_site.py`).

## Data (manifest [data_souhrn.md](data_souhrn.md))

- 1,042 files and 60 folders: results 764, job lists 132, inputs 51, pool 48, err 30, waste 9, cache 8. `results/`: 460 items over 30 days, 47 family envelopes, 404 standalone.
- Inputs stay in place (48 have readers, `ZL3b-n.txt` is read by 87 scripts); `input/` is not created until the readers go through `box.sources`.
- Links: the paths in documents and `remotefox/` are rewritten according to the manifest (92 markdown links, 1,368 paths in backticks). A link to a missing target is today only printed by the build → it will be an error.
- Git (RemoteFox 29 Oct: "data probably shouldn't be in git. results if they are small can be", narrowed: "yes, exactly"): out only what grows or is regenerated — big results (list threshold 1 MB), caches, operational snapshots (checkpoints are not in git). Static inputs that are already in git (scans, `period/`, `plants/`, `kolo_pomucka`) stay: history is not rewritten, so `git rm --cached` would save nothing and a clone would lose source material.
- Before changing `.gitignore`, `wt.py` must link ignored items into the worktree too (today only unversioned non-ignored ones).
- Waste (operational snapshots, `pytest_*` except timing measurements, 3 folders) is deleted after a dry-run listing.
- The generator and check of the manifest go to `scripts/tools/refaktor/` (today outside the repo); before the move the manifest is recomputed (`data/` grows).
- **D1 (branch `data_d1`, 29 Oct):** 2,549 files and 18 folders into `data/results/` (694 runs, 45 family envelopes), a README with a header in every folder and the catalog [data/results/README.md](../../../data/results/README.md); out of git 1,516 files (68 MB: lists over 1 MB and caches), static inputs stayed; wave 3d and job lists with readers (even through an f-string and a module constant) stayed in the top level; waste deleted. After the merge, the step `data_move.py main` in the main tree ([README of the tools](../../../scripts/tools/refaktor/README.md)).

## The sources ratchet

`tests/box/test_sources_only_door.py` (sources are read only through `box.sources`) today scans only `scripts/*.py`; `scripts/tools/site/scans.py` and `scripts/tools/refaktor/` read ZL outside its sight and after phase 3 it would see nothing. In phase 2: a deep scan (outside `archive/`), exceptions for tools as named lines with a reason.

## Order

1a archive of scripts → package `build_site` (directives, missing target = error) + rewrite of paths according to the manifests → D1 data move (+ `wt.py`, `.gitignore`) → 1b (after the verdict of 3d and the deploy of the runner) → 2 → 3, 3a → 4.

## Phases

| phase | what | when |
|---|---|---|
| 0 | script manifest ✔ (closure 0 / 0); data manifest | 29 Oct |
| 1a | archive of everything that has no pulled-out names or cut edges; README of the archive; rule in `build_site` | now |
| 1b | pulling out the names (`vytahnout`) into the box (`box/job` from `lamac.py`, `box/wheel` from `geo_readback`…), the rest to the archive | after the verdict of wave 3d and after the deploy of the runner fix (sha registration `geo_readback3`) |
| D | data according to the data manifest; D1 in branch `data_d1`, waits for the merge and the `main` step | after 1a (the same documents) |
| 2 | box: language, plaintext, score (three floors → one, parity test on finished checkpoints), memory, job, native, alphabet profile | after the reset of 30 Oct |
| 3 | `analysis/`, `bruteforcers/`, `pool/`, `figures/`, `tools/`; runner map; deploy | between waves |
| 3a | unify the analyses on `box.sources` (his readings where they exist; RemoteFox: "this probably wants to be unified and the analyses gone through again and then the documents with the measurements updated"): 23 of 55 read text outside the box (21 only `canon_alphabet` / `corpus` / `cipher_units` / `core_vocabulary`, 2 mixed; estimate from imports of 29 Oct) → rewrite; then all 55 again, outputs into `data/results/`, a table old number → new, changes into FAKTA, documents and measurements on his pages | after phase 2 (box.language) |
| 4 | cracker template, README everywhere (the section "How it works in code" of the [Bruteforcer](../bruteforcer.md#how-it-works-in-code) moves into the READMEs of the boxes), skills | last |

Every phase in a worktree; the controller merges, after the merge a build in the main checkout, the whole test suite, a check of closure 0.
