# Reorganization of data/: summary of the manifest (phase D0)

State as of 29 Oct 2026 (main `60ab226c`). File by file everything is in `data_manifest.toml` next to this file. Nothing has been moved yet. The numbers are computed by a script; the independent check (below) returns all zeros.

## Today

Top level of `data/`: 1,042 files (828 in git, 518 MB) and 60 subfolders.

| kind | files | proposed target |
|---|---|---|
| vysledek | 764 | `results/` |
| job_list | 132 | 88 to `results/`, 44 stay (read by `verify_collect.py` and the tests) |
| input | 51 | 48 stay (they have readers), 3 without a reader |
| pool | 48 | 21 stay (dashboard, `results_log.jsonl`, `lamac_jobs_*`), 27 operational snapshots to be dropped (11 MB) |
| err | 30 | `results/` next to the output of the same run |
| odpad | 9 | drop (`pytest_*`) |
| cache | 8 | `cache/` |

Folders: 22 result folders go to `results/` (13 of them merge with the job list of the same group), `cut_cache/` and `kostra_canon_sh_cache/` go to `cache/`. The proposal is to drop `.ruff_cache/`, `diag_lost_messages/` and `kostra_purge_20261018/`. The others stay: inputs, `checkpoints/`, `pool/`, `try/`, `lamac_status/` and 10 result folders that another script reads (listed as `input`: `controls/`, `extreme/`, `gibberish/`, `naibbe/`, `unglued/` …).

## Target

```
data/
  results/YYYY-MM-DD_name/                        README.md + outputs, images, tsv, err, job list
  results/YYYY-MM-DD_family/YYYY-MM-DD_name/      several runs of one family; README.md in the envelope too
  results/README.md                               a catalogue generated from the README headers
  cache/                                          regenerable, outside git
  inputs, job lists with readers, pool operation  stay at the top level
  checkpoints/ pool/ try/ lamac_status/           unchanged
```

- **460 items arise in `results/` over 30 days** (29 Sep to 28 Oct). Most of them fall on 26 Oct (52), 8 Oct (42) and 12 Oct (39). It is 47 family envelopes with 297 sheets (and 28 files directly in an envelope: the job list of a whole wave), 404 standalone sheets made from files and 22 folders.
- **A family** is taken from `docs/distributed/rodiny/rodiny.toml` only when it has evidence of a run in the pool (a job list, `.err`, `lamac_*`). That is how 11 envelopes arise: `geo_readback2`, `geo_readback2e`, `geo_readback3`, `geo_readback3d`, `hruba_old`, `kostra_p2v2`, `kostra_p4c`, `label_readback`, `sito`, `solver`, `solverkolo`. Without that condition the register swallows unrelated things: the pattern `f66r` caught 45 different analyses and the pattern `kolo` caught `table_solver`. The remaining 36 envelopes are series of the same script (≥ 2 groups). A family with a single group does not get an envelope.
- **The date of a sheet** is the date of the oldest file. For versioned files it is the commit that added the file. For unversioned ones (210) it is the mtime. For 58 files from the initial import of 3 Oct the mtime is older (29 Sep to 3 Oct), so the mtime is taken. The date of an envelope is the date of the first run.
- **After the move 113 files remain at the top level**: 48 inputs, 44 job lists, 21 operational files of the pool.

## Inputs: I recommend not moving them now

51 inputs, 48 of them with readers. 152 different scripts read them together. `ZL3b-n.txt` alone is opened directly by 87 scripts, through `box.sources` only 2. Then `f57v_prstence.tsv` 20, `latin_caesar.txt` 14 and `italian_boccaccio.txt` 12. 16 period texts at the top level are read by 30 scripts. 20 files are intermediate outputs (a result that another script reads: `sieve_pool_survivors.txt`, `wheel_vm_known_run.txt`, `burst_scan.tsv` …). These stay and the manifest lists them as `input`.

- **Recommendation:** do not create an `input/` folder. Only 3 files are without a reader and the inputs will remain the only content of the top level anyway.
- **After the refactor of `scripts/`:** recompute the manifest and count readers only outside `archive/`. The core (ZL, rings, the columns of f66r, `period/`) goes through `box.sources.paths`, so a move is one line per file plus `DATA_PATTERNS` in `lamac_api_setup.py`. For the transition a pattern `pool_outputs.find/glob` is ready in the code: the new place first, then the old one.

## Links in documents

- **Markdown links:** 92 links to 40 moved files and all 92 go through a path with a folder, so they will break. `build_site` does not fail because of it, it just silently prints the link as text.
  - `docs/distributed/rodiny/*.md`: 60 (`geometricke_hledani` 20, `README` 11, `kostra` 9, `wheel_vm` 6, `hruba_sila` 4, `sito_stroju` 3, seven files with 1 each)
  - **`remotefox/`: 27** (`remotefox_bruteforcer.md` 16, `remotefox_sifra_zjisteni.md` 11)
  - `docs/smer.md` 2; `docs/distributed/system.md`, `docs/archiv/KARTA_2026-10-29.md`, `TODO.md` 1 each
- **Paths in `code`:** in addition 1,368 paths that `build_site` turns into links. After the move they will stay as bare text. Most of them are in `docs/archiv/EXPERIMENTY_do_2026-10-29.md` (312), `docs/FACTS.md` (262), `CHANGELOG.md` (154), `remotefox/remotefox_analyza_kola_pokusy.md` (124), `docs/archiv/log_08.md` (83), `docs/fakta/fakta.toml` (77) and `scripts/INDEX.md` (47). **In `remotefox/` there are 191**, 18 of them in `remotefox_analyza_kola.md`, which does not change without his instruction.
- **Names that are not unambiguous:** 18 moved files do not have an unambiguous name in the repo (`wheel_table_rules_*`, `line_start_run.txt` …). A bare name will therefore not find them after the move.
- **Recommendation:** do not rewrite documents. It is enough that `build_site` gets a map of moves from the manifest (old path → new path) and redirects the old path. In `remotefox/` nothing is touched that way, it works for `CHANGELOG.md`, `docs/archiv/log_08.md` and `docs/archiv/` too, and it also solves the ambiguous names. A mechanical rewrite of paths in `remotefox/` only on his instruction.

## Git: data out, small results in

- **The threshold for a "small result": a sheet `results/…/` up to 1 MB.**
  - 701 of 729 sheets (96 %) fit under the threshold. The median is 12 kB, 90 % of sheets have up to 141 kB, 95 % up to 460 kB.
  - Above the threshold are 28 sheets with 124 MB: `f66r_programs_c23_m5_k2/k4` 15 and 12 MB, `l2xd2_compl` 15 MB, `reverse_index` 14 MB, `wheel_letter_turn_counter_*` 10 MB each, `hruba_s3*` 1 to 3 MB …
  - For a large sheet only `README.md` goes to git; the data stays next to it.
- **Inputs** under 1 MB stay in git (ZL, `f57v_prstence.tsv`, `fRos_remotefox_readings.tsv`, `line_boxes_by_hand/`, `labels/` …). This holds for small job lists with readers too. Larger inputs go out of git.
- **What leaves git** (`git rm --cached`, the files stay on disk): about 5,290 files and 2.1 GB of the working tree.
  - 45 files from the top level (86 MB): 21 large job lists, 8 inputs over 1 MB, 8 large results, 8 caches.
  - 5,241 files in 18 folders (2,013 MB): `scans/` 1,056 MB, `kolo_pomucka_2026-10-09/` 323, `period/` 270, `plants/` 270, `metrics/` 54 …
- **What newly enters git:** 95 small unversioned results (3.3 MB: 60 outputs, 26 job lists, 9 `.err`). 13 files with paths of machines (`/root/`, `/home/…`) do not go to git, the reason stands in the field `poznamka`.
- **The history of git is not rewritten** (force-push is forbidden). The pack of the repo has 2.56 GiB and will not get smaller, it will only stop growing.
- **What `git rm --cached` does not break** (verified in the code):
  - The data bundle of the pool (`lamac_api_setup.build_data_bundle`) takes `data/period`, `corpus`, `metrics` and `data/*.txt|tsv|md|jsonl` from the working tree, not from git.
  - The deploy (`lamac_deploy`, code bundle) carries only `scripts/`, including `scripts/box/sources/data/`, which stays in git.
  - `build_site` walks the working tree. There is no CI.
- **What it breaks:**
  1. **The worktrees of agents.** `wt.py` links only `ls-files --others --exclude-standard`, so what is in `.gitignore` is not seen by the worktree. Tests and scripts in a worktree would lose `period/`, `scans/` and others. Today `lamac_jobs_*` is missing this way. Before `.gitignore`, `wt.py` needs to link the ignored items too.
  2. **A fresh clone from GitHub** will not have the corpora, the scans or the large results. Tests that read `data/` (`tests/box/test_control_examples.py`, `test_geo_readback*.py`, `test_lamac_sito.py`, `test_label_readback.py`, `tests/box` through `box.sources`) will fail on the clone. Today nobody runs them elsewhere.
- After the results are moved to `results/` the data bundle of the pool also gets smaller, because today it takes every top-level `*_run.txt`.

Lines for `.gitignore` (only after `wt.py` is modified):

```
data/cache/
data/checkpoints/
data/pool/
data/try/
data/lamac_status/
data/lamac_fronta/
data/scans/
data/period/
data/plants/
data/metrics/
data/corpus/
data/line_boxes/
data/substitution/
data/sheet_period/
data/vyrezy/
data/*.tar.gz
data/lamac_dashboard*
data/results_log.jsonl
```

A large sheet gets its own `.gitignore` (`*` and under it `!README.md`). That way the catalogue is in git whole and the data stays outside. Large inputs at the top level (period texts over 1 MB, large job lists) are listed by name; their list is in the manifest (`git = "ne"`).

## The README of a result

The header is the first `toml` block in `README.md`. On the website it shows as a block, and both the catalogue and the website read it through `tomllib`.

````markdown
```toml
jmeno = "seam_table_canon"
datum = 2026-10-21
rodina = ""                       # id from docs/distributed/rodiny/rodiny.toml, empty = standalone
skript = "scripts/analysis/sev/seam_table_canon.py"
commit = "ab12cd34"
prikaz = "--cuts 23 --reading remotefox"
otazka = "…"                      # from the docstring of the script
mira = "…"
nula = "…"
kontrola = "…"                    # planted text: did it pass? (rank, gain)
zdroj_textu = "remotefox"         # remotefox / zl
verdikt = "platí"                 # platí / ne / slabé / zčásti / nerozhodnuto / staženo
vysledek = "…"                    # 1 to 3 sentences with numbers
fakta = ["I145"]
soubory = ["seam_table_canon_run.txt"]
vyplneno = "auto"                 # auto (old results, by machine) / zapis (protocol)
```

Free text: what follows from it, the limits.
````

The envelope of a family has a header `[rodina]` with the fields `id`, `datum`, `title` and `description` from `rodiny.toml`. The list of sheets is generated.

`results/README.md` is a table by days (date, name, family, verdict, FAKTA, script) generated from the headers. It is the same pattern as `fakta.toml` → `FACTS.md`.

**Old results (filled in automatically)**, 729 sheets:

- `skript`: the producer is known for 670 sheets. `otazka`, `mira`, `nula` and `kontrola` come from the docstring of the script. Of 401 scripts, 134 have the label "Measure", 116 "Null", 105 "Control" and 75 "Question"; elsewhere the first paragraph is taken for `otazka`.
- `vysledek` and `verdikt`:
  - for 230 sheets from the FAKTA row (sentence, numbers, ✔ ⚠ ✖ → verdict),
  - for 85 sheets from `**Výsledek:**` in `docs/archiv/EXPERIMENTY_do_2026-10-29.md`, where a section names the file.
- `datum` and `commit` from git.
- **Without a result:** 444 sheets have neither FAKTA nor EXPERIMENTY, so they get `verdikt = ""` and `vyplneno = "auto, výsledek nezapsán"`. For 46 of them the producer is missing too. The catalogue shows these sheets separately.

**New results:** the README is filled in by the write-up protocol. Step 2 ("the output `data/<name>_run.txt`") changes to "the output in `results/<today>_<name>/`".

## How the code will enforce it (a proposal only)

- **`box.result`:** `with box.result.run("seam_table_canon", rodina=None) as out:` creates `data/results/<today>_<name>/` (for a family `<date of the family>_<family>/<today>_<name>/`). It writes the skeleton of the README with `skript` (`__file__` of the caller), `commit` (`git rev-parse HEAD`, possibly dirty), `prikaz` (argv) and the fields from the docstring. It lets stdout go to `out/<name>_run.txt` and to the console, and returns the path for tsv and png. "Run from data/: … > x_run.txt" then goes away.
- **Pool:** `box.job` (writing a job list) writes the job list into the envelope of the family. The verdict of a wave (a summary script over `checkpoints/`) is written to the same envelope. `checkpoints/` stays.
- **Guards (fail-loud):**
  - `pre-commit` (already exists because of links) rejects a new file directly in `data/` outside the list of inputs,
  - a test in `tests/box` rejects a script that writes `*_run.txt` outside `box.result` (the list of exceptions may only shrink),
  - `build_site` rejects a sheet without a README header.

## To verify by hand

The notes are with each file in the field `poznamka`. The main disputed points:

- 161 files aimed at `results/` have no producer (outputs of `try`, manually started runs).
- 5 files have more than one writer.
- `hruba_old` is the name from the register for an envelope of 32 sheets of brute force.
- The folders `controls/`, `crib_read/`, `nospace_read/` and `kostra_p2v2/` stay only cautiously (a script names them, I am not sure about the role).
- Readers that compose the name at run time (an f-string) are not seen by the detection.
- The manifest is a snapshot; 2 files were added during the computation. Recompute it before moving.
