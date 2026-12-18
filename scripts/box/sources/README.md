# Where to get data: box 1, `box.sources`

**Every new script takes the manuscript, the f57v wheel, folio f66r and the period corpora from here, not from files.** Only this package opens the raw source (`data/ZL3b-n.txt`, `remotefox/cteni/`, `papir_prepis.txt`, `data/f57v_prstence.tsv`, `data/period/` …); a script that opens it itself fails the test `tests/box/test_sources_only_door.py`.

- **The default reading is RemoteFox's** where he read the page himself (`remotefox/cteni/*.txt`, today f49v, f58r, f66r and f85r1), elsewhere ZL, except single words he read from the scan (`data/remotefox_word_readings.tsv`, `sources.word_readings()`; the page's source says so in its note). This default is REVA. ZL is given only to whoever writes `reading="zl"`.
- **Alternatives per occurrence, all of them:** a word carries every variant `{a|b}` that RemoteFox wrote, not just the first, and every reading of the units according to the canon: `ch` and `sh` are signs of the wheel, one unit each (T139, RemoteFox 1 Nov: "they're on the wheel so we won't deal with them and they won't be ee and stuff"; 7 Nov: "ch is not supposed to be read as ee"), bench gallows (`ckh`, `cth`, `cph`, `cfh`) and a bare `c` before a gallows (`ct` …) one unit as written (RemoteFox 9 Nov: "i don't want to keep decomposing cth into ete and so on"); the wheel has no item for it. The reading before 9 Nov (bench `e` + sign + `e` in three orders) is the named profile `sources.BENCH_BEFORE_9NOV` (`bench="split"`), the reading before 7 Nov (additionally `ch` = `e e`, `sh` a bench with `s`, `r`, `d` or `y`, twelve readings) `sources.BENCH_BEFORE_7NOV` (`sh_bench` + `ch_bench` + `bench="split"`), both for reproducing old runs; nine readings without `y` as `Alphabet(sh_bench=True, ch_bench=True, sh_letters=SH_BEFORE_26OCT, bench="split")`. `word.readings()` gives them all, the canonical first.
- **Every output carries its source** (`Source`: file, sha256, reading, note). The first line of every printout is `sources.banner(...)`.
- **Paths are taken from `__file__`** (`paths.py`), not from the working directory: the same from the repo root, from `data/` and from another folder.
- **Only local for now.** The runner can already handle a code bundle with `scripts/box/**` (`.py`, `.json`, `.md`, `.tsv`), but a pool job may stand on `box.sources` only after the deploy of a bundle with `box/` (two-phase deploy, step 1 of the data architecture design); the probe `scripts/pool/box_bundle_probe.py` verifies it.
- **Small data that the data bundle of the pool does not carry travel in the code bundle** in `scripts/box/sources/data/` (`paths.BUNDLED`): the table of glyph angles of f57v lives only there; `papir_prepis.json` is an exact copy of `papir_prepis.txt` (the text and the sha256 of the same bytes). The original in the repo root is the truth and stays where it is; the test `tests/box/test_sources_bundled_data.py` fails when the copy drifts apart, `python -m box.sources f66r copy` renews it. Extensions other than `.py`, `.json`, `.md`, `.tsv` the runner does not unpack (a test guards that).

## How to call it

`box` lies in `scripts/` and imports are flat, so `scripts/` must be on `sys.path` as for every script of the project: from the repo root `PYTHONPATH=scripts`, from `data/` `PYTHONPATH=../scripts`.

```python
from box import sources

text = sources.pages()                       # the whole manuscript: pages → paragraphs → lines → words
print(sources.banner(text))                  # first line of a printout: sources with sha256 and the alphabet
for word in text.words():
    word.readings()                          # all readings of a word in letters of the wheel, the canonical first
```

## What I want → what to call

| what I want | call | source | default |
|---|---|---|---|
| the manuscript by pages, hands, languages | `sources.pages(hands="23", language="B", kind="P")` | his reading + `data/corpus/tokens.tsv` (ZL) | his reading where there is one |
| one page | `sources.page("f66r")` | the same | his reading where there is one |
| lines / words | `sources.lines(...)`, `sources.words(page="f66r", hand="1")` | the same | the same |
| possible extra letters on the first word of a paragraph or line | [`box.language.attached`](../language/README.md#possible-extra-letters-at-paragraph-and-line-starts) → `attached.candidates(scope="paragraph")`, `attached.evidence()` | A21 uses ZL `word.sign` and `word.sign_kind`. The table also includes E14 and gallery links. | both kinds of opening |
| only ZL | `sources.pages(reading="zl")` | `data/corpus/tokens.tsv` (built by `corpus.py build` from `data/ZL3b-n.txt`) | – |
| Takahashi's transcription (a second witness, to check a result against the transcriber) | `sources.pages(reading="it")` | `data/corpus/tokens_it.tsv` (built by `corpus.py build it` from `data/IT2a-n.txt`) | – |
| layers of `corpus.py` | `sources.pages(reading="zl", layers=metrics.LAYERS["careful"])` | the same | without layers |
| which pages he read | `sources.read_pages()` | `page_readings.READ_BY_REMOTEFOX` | – |
| his reading against ZL | `sources.diff("f66r")` | `page_readings.line_changes` | – |
| another alphabet | `alphabet=sources.RS_HOOK`, `sources.Alphabet(merge_pf=True)` | `canon_alphabet.unit_readings` | `sources.CANON` |
| sources set by a transcription and a profile (battery of analyses) | `sources.using("remotefox", "canon")` → `.pages(...)`, `.page`, `.lines`, `.words`, `.hooked()`, `.describe()`; a profile by name `sources.alphabet.named("rs_hook+bench=mark")` | as `pages`; under `remotefox` layers learned on the text (`bucket` …) only on ZL pages, his pages keep his division of words | `remotefox`, `canon` |
| profile of the alphabet (name and sha) | `sources.CANON.profile()` → `{"name": "canon", "sha": …}`; name = the switches that differ from the canon (`rs_hook`, `bench=mark`) | sha256 of the canonical form of the switches (`Alphabet.switches()`) | `canon` |
| what a bench is (T128) | `sources.Alphabet(bench="mark")`, `bench="split"` | bench = mark `^` + sign (`cth` = `^ t`; with `ch_bench` also `ch` = `^`) / `e` + sign + `e` in three orders (`BENCH_BEFORE_9NOV`) | `bench="unit"`: a unit as written (`cth`; with `ch_bench`, `sh_bench` also `ch`, `sh`) |
| wheel f57v, rings 1 to 4 | `sources.wheel.rings()`, `items(2)` | `data/f57v_prstence.tsv` + `f57v_reading.joined` | his reading of the wheel |
| the row of seventeen (68 items) | `sources.wheel.row()` | the same | the same |
| geometry, centre | `sources.wheel.geometry()`, `sources.wheel.centre()` | the same, the words of the centre from `f57v_drawing` | the same |
| a machine for programs | `sources.wheel.device()` | `box.wheel.programs.Wheel` over `rings()` | the same |
| the angle of every glyph and unit in an item (rings 1–4, centre = 0, `dairal` = 5) | `sources.wheel.glyphs(1)`, `glyph_rings()` | `scripts/box/sources/data/f57v_glyph_angles.tsv` (measured on the scan, `scripts/f57v_glyph_angles.py`) | his reading of the wheel |
| ruler, thread, turning discs | `box.wheel` (`scripts/box/wheel/README.md`) | over `glyphs()` | discs `12\|34` |
| where a word stands: the piece of a line after the drawing, an extra sign before the line, the type of the locus (subtype of a label), the picture of the page | `word.part`, `word.sign` + `word.sign_kind` (`"L"` / `"P"`), `word.locus_type` (`P0`, `Lz`, `Lf` …), `page.picture` | ZL: `corpus` (`part`, layer `letters`), the mark of the locus in `data/ZL3b-n.txt`; his pages: his `/`, the sign of the locus from ZL | section "Where a word stands" |
| the separator before a word and the division of a line at an uncertain space (8 Nov; RemoteFox: "those spaces in voynich are pretty .. ambigious") | `word.before` (`"\|"` start of a line, `" "` space, `","` uncertain space, `"/"` break by a drawing; `"+"` a layer cut off, omitted or shifted the word before it, `"?"` a `Word` built without a separator; `sources.SEPARATORS`), `sources.divisions(line)` (all 2^n divisions, as written first, every `,` merged once), `sources.joined(words)` (neighbours across `,` as one word) | his `,` and `/` (`page_readings.parse_line`); ZL `.` `,` `<->` (`corpus.Token.before`); paper f66r only a space and `,` (his `/` is `{a/b}`) | as written |
| f66r lines | `sources.f66r.lines()`; `"paper"`, `"zl"` | `remotefox/cteni/f66r.txt`; `papir_prepis.txt`; ZL | `cteni` |
| f66r columns with heights | `sources.f66r.column()` | `data/f66r_sloupce.tsv` + his texts from `cteni` | – |
| f66r blocks (word of the column + signs + lines) | `sources.f66r.blocks()`; `by="height"` | division by `papir_prepis.txt` (where it is not available, its copy `scripts/box/sources/data/papir_prepis.json`); by the height on the scan | by the paper |
| three forms of his f66r | `sources.f66r.forms()` | `cteni`, `papir_prepis.txt`, `remotefox/remotefox_f66r_alt_prepis.md` | – |
| period corpora | `sources.corpora.languages()`, `texts("latin")`, `words("latin")` | `data/period/*.txt` | tokenization `metrics` |

## Alphabet profile and the bench (T128, 30 Oct)

Profile = an `Alphabet` with a name and a sha (`profile()`): the sha256 of its switches in canonical form, the name `canon` for the switches of the canon, otherwise the switches that differ from the canon. The registration of a run carries it (`box.control` through `fingerprint()["profile"]`), so a run under another alphabet is a different registration. VM2 should build tables from the profile and the trace carries its name ([VM2 assignment](../../../docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md), addendum of 29 Oct).

A plug point for hypotheses about the bench: the switch `bench` (RemoteFox 28 Oct, TODO T128: "toggle for the interpretation of the sign in the bench", three interpretations: the bench as a separate unit / `e` + sign + `e` / the bench as a mark; 9 Nov: "i don't want to keep decomposing cth into ete and so on"; 29 Oct: what the scribe takes from the wheel for a bench, "it's an open question for now … an option for when we find out, something will fit in there"). It changes only the benches in the text (`ckh` `cth` `cph` `cfh`, a bare `c` before a gallows; `ch` and `sh` only under `ch_bench` and `sh_bench`, otherwise they are signs of the wheel); everything else it reads as the canon. Under `unit` (the default) and `mark` the text contains signs that the wheel does not have (`cth`, `^`; only the centre has `ocfhor`): by which item of the wheel they are written (his question of 29 Oct: is the `e` on the wheel a letter, or the `c` of `ch` that sends a sign into the bench) is a hypothesis of the cracker or the VM, not a choice of the sources. Test `tests/box/sources/test_sources_profile.py`. A new hypothesis = a new value in `BENCHES` and a branch in `Alphabet.bench_readings`.

## Where a word stands (30 Oct 2026)

Data about the place of a word, not the reading (the reading does not change by it, one can only ask where a word stands; before, analyses took this from `corpus.tokens()` outside the door):

| field | what | ZL | his pages |
|---|---|---|---|
| `word.part` | the piece of the writing of a line in which the word stands (a line, or part of a line on one side of a drawing; FAKTA A35: the scribe starts again after a drawing), from 1 | `corpus` `part` (ZL `<->`) | his `/` in `remotefox/cteni` |
| `word.sign`, `word.sign_kind` | an extra sign before a line, which the layer `letters` of the corpus takes away from the first word (FAKTA A23): `"L"` in a line, `"P"` on the first line of a paragraph; only on the first word, which gives the first token of the line, elsewhere `""` | `corpus` `letter` (`L:y`) | the sign that the layer gives the same locus in ZL (his first word need not start with it) |
| `word.locus_type` | the type of the locus in ZL: the kind and the letter after it (`P0`, `Pb`, `Lz`, `Cc` …); subtypes of labels `Lz` `Ln` figure, `Lt` water, `Ls` star, `Lf` `Lp` plant, `Lc` vessel, `L0` `La` `Lx` other | the mark of the locus in `data/ZL3b-n.txt` (`manuscript.locus_types()`) | the same locus in ZL |
| `page.picture` | the picture of the page (`$I`: `H`, `A`, `Z`, `B` …) | `corpus` `picture` | ZL |

For possible attached signs (A21), use `from box.language import attached` and `attached.candidates(page="f66r", base="daiin")`. This keeps the original ZL word beside its proposed split. A sign from ZL can disagree with the RemoteFox spelling at the same locus.

The word itself (`written`, `units`) does not change by the layers: under the layer `letters` the sign is already taken away on ZL pages (stem), on his pages not (the learned layers do not touch them, `setting.py`). Tests `tests/box/sources/test_sources_placement.py` (every ZL word against its token `corpus`, his `/`, the sign of his locus, the picture).

## The reading and its limits

- **His pages.** The truth is `remotefox/cteni/<page>.txt`, the only file of a folio that RemoteFox edits himself. It is loaded by `page_readings` (on the pool from `scripts/page_readings.json`; an old bundle against the file = an error). A page whose template he has not filled in yet (f58r, f85r1, f85r2) is ZL and the source says so in the note "not filled yet (= ZL)".
- **Word** (`sources.Word`): `written` = the main EVA, `variants` = all EVA forms (for ZL one), `units` = the units of the main form with all readings, `alternatives` = the units of every form, `page`, `locus` (`f66r.50`), `line`, `index` (from 0), `hand`, `language`, `kind`, `uncertain` (his `?`), `source`, `before` (the separator before a word). Variants that cut a word differently (`dai{r|s}` = `d air` / `d a i s`) hold both.
- **The ZL alternative** `[a:b]` enters as the first, as in `corpus`.
- **Layers of `corpus.py`** (noise, letters, careful … merged) apply to ZL words exactly like `corpus.words_of`. On his pages for now only the layers that omit a word (`unreadable`, `noise`). The others are learned on the whole text and `corpus` today learns them only on the first variant of his words, so it would discard his alternatives; that is why it is an error on his page, not a silent loss. It comes in step 4 of the design.
- **The old `corpus.py` does not change:** its default reading stays ZL for all existing scripts. Live families will move to `box.sources` later, with a new tag `_rf` in the job name, so that old and new results are not mixed.

## f66r: three forms of his reading

`remotefox/cteni/f66r.txt` is the truth. `papir_prepis.txt` (11 Oct) is his reading from paper in his own notation (`(ch)`, `(sh)`, `{a/b}`, `|p|`) and you get it as `f66r.lines("paper")`; where the repo root is not available (the pool), it is read from the exact copy in the bundle and `Source` says so by the file name (the sha256 is the same, `f66r.paper_text()`). The page `remotefox/remotefox_f66r_alt_prepis.md` carries it verbatim. `sources.f66r.forms()` compares them word by word, with separators (state of 26 Oct: 32 lines of text identical; sign 22 of the column differs, paper `c`, `cteni` `e`, and in the label under the drawing paper `cheg`, `cteni` `chem` by the canon `g` = `m`; the `.md` page lacks the commented end of the file with the label).

## From the command line

```
PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.sources words f66r          # from the repo root
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.sources words f66r       # from data/
```

| command | what it prints |
|---|---|
| `words f66r [--reading zl] [--alts] [--rs-hook] [--kind L]` | the words of a page in letters of the wheel; `--alts` all readings `[a\|b]` |
| `pages [--hand 1] [--language B] [--reading zl]` | pages: hand, language, lines, words, source |
| `diff f66r` | his reading against ZL |
| `wheel rings [--ring 2] [--reading transliteration]`, `wheel geometry`, `wheel centre` | the wheel |
| `wheel glyphs [--ring 5]` | the angle of every unit in an item |
| `wheel ruler 202.3`, `wheel thread 202.3` `[--discs 1\|2\|34] [--stacked] [--turn 1=5.3]` | what the ruler (θ and θ+180) or the thread crosses on every ring (`box.wheel`) |
| `f66r blocks [--by height]`, `f66r column`, `f66r forms` | folio f66r |
| `f66r copy` | renews the copy of `papir_prepis.txt` in the code bundle |
| `corpora list`, `corpora words latin [--limit 50] [--tokenizer model]` | corpora |
| `where` | every raw source: file, sha256, reading, the door into it |

The first line of every printout is a banner with the sources and their sha256.

## Tripwire

`tests/box/test_sources_only_door.py` walks through all `scripts/*.py` (without `scripts/box/`) and looks for the names of raw sources. Today's violations stand in `tests/box/door_allowlist.txt` (a pair script, source) and the list may only shrink:
- a new script that opens a source itself fails the test; the list is not extended by it, the script is rewritten onto `box.sources`;
- an item whose script no longer opens the source also fails the test; it is deleted. The command in the docstring of the test rewrites the list without it (it never adds anything).

The list of programs (`wheel_programs_list`) is not yet watched by the tripwire, because the package does not offer it yet.

## What is not here yet (step 4 onwards)

- the list of programs (`programs()`) and derived tables (seam I145, `seam_table()`);
- the column of f49v (`f49v.column()`);
- the tokenization of `period_battery` (it takes the whole folder at once) and the decision on the canonical tokenization of corpora (until then `metrics`);
- layers of `corpus.py` over his pages with all alternatives;
- ZL alternatives `[a:b]` as variants of a word.

## Files of the package

| file | what it does |
|---|---|
| `paths.py` | the only place with paths to raw files |
| `provenance.py` | `Source`, `banner()`, `fingerprint()` (the alphabet, its profile (name, sha) + one sha256 over the reading layer: modules `box.sources`, their data, `canon_alphabet`, `corpus`, `page_readings` with the bundle, `f57v_reading`, `f57v_drawing`; goes into the registration of `box.control`) |
| `alphabet.py` | `Alphabet`, `CANON`, `RS_HOOK` over `canon_alphabet.unit_readings`; `profile()` (name, sha), the switch `bench` (`unit` / `split` / `mark`, `BENCH_MARK`, `bench_slots`), `BENCH_BEFORE_9NOV`, `BENCH_BEFORE_7NOV` |
| `setting.py` | `Sources`, `using()`: transcription + alphabet profile for the battery of analyses (`box.result`); mixed layers on his pages |
| `manuscript.py` | `pages`, `page`, `lines`, `words`, `read_pages`, `diff`, `locus_types`; `Word` (also where it stands: `part`, `sign`, `locus_type`), `Page` (`picture`), `Text` over `corpus` and `page_readings` |
| `wheel.py` | `rings`, `items`, `row`, `geometry`, `centre`, `device` over `f57v_prstence.tsv` and `f57v_reading` (that one does not change); `glyphs`, `glyph_rings`, `pieces`, `unit_spans` over `f57v_glyph_angles.tsv` |
| `f66r.py` | `lines`, `column`, `blocks`, `forms` |
| `corpora.py` | `languages`, `texts`, `words` over `metrics` and `language_model` |
| `__main__.py` | the command line |
| `data/` | data that the data bundle of the pool does not carry: `f57v_glyph_angles.tsv` (the only copy), `papir_prepis.json` (a copy of the original from the repo root) |

Tests: `tests/box/test_sources_*.py` (default reading, alternatives, agreement with the old modules, sources and the command line, tripwire, data in the code bundle).

## Pulled out in phase 1b of the refactoring (30 Oct 2026)

| module | what | from |
|---|---|---|
| `labels` | labels: `read()` (pages → lines → words from ZL), `SCANS`, `MINIMUM` | `label_pages.py` |
| `glue` | glued words: `Cutter`, `manuscript_cutter`, `cut_by`, `fits`, `glue`, `glue_rates` | `unglued.py` (archive) |
| `ring_table` | `load_rings` (rings with arcs from `f57v_prstence.tsv`), `middle`, `CLICK`, `TURNS` | `lamac_kolo.py` (archive) |
| `slot_cut` | `cut` of a word into places (`PATTERN`) | `slot_rings.py` (archive) |

New readings of data should go through `sources.wheel`, `sources.pages` etc.; these modules hold the old readers verbatim until their users rewrite them.
