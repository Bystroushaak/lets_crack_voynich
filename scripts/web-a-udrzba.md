# Scripts: Web and maintenance

10 scripts (presentation, tools, cleanup); 9× tool, 1× figure. State as of 13 Oct 2026. Back to the [overview](scripts/INDEX.md).

| script | kind | what it does | reads | writes | FAKTA | imported by |
|---|---|---|---|---|---|---|
| `scripts/build_site.py` | tool | Entry point of the web build (a static offline HTML presentation: index.html into the root, pages into site/); the code is the package `scripts/tools/site/` (README there, directives `{include}`, `{fakta}`, `{todo}`, `{teorie}`). | docs, images, data, docs/fakta/fakta.toml, docs/todo/todo.toml, docs/teorie/teorie.toml | index.html, site/ | - |  |
| `scripts/tools/refaktor/rewrite_paths.py` | tool | After files are moved rewrites paths in .md and .toml (links, code, TOML) according to renames in git or a map; a dry run lists, `--apply` writes. | git, .md, .toml | .md, .toml | - |  |
| `scripts/tools/refaktor/directive_parity.py` | tool | Compares the hand-written FACTS.md and TODO.md with what the directives `{fakta}` and `{todo}` render from the TOML registers, field by field. | docs/FACTS.md, TODO.md, fakta.toml, todo.toml | data/directive_parity_run.txt | - |  |
| `scripts/tools/refaktor/manifest_check.py`, `data_manifest.py`, `data_manifest_check.py` | tool | The manifest of the refactoring of scripts and data and its checks (README in `scripts/tools/refaktor/`). | scripts, tests, data | docs/distributed/refaktor/ | - |  |
| `scripts/tools/clean_sync.py` | tool | Deletes Syncthing conflict copies whose content is already in the live file or in git; lists the others. | project root, git | stdout | - |  |
| `scripts/archive/paper_transcript_pdf.py` | tool | From RemoteFox's paper transcription of folio f66r (papir_prepis.txt in the root) produces a table to print as a PDF, A4 portrait to landscape. | papir_prepis.txt | papir_prepis.pdf | - |  |
| `scripts/archive/reading_files.py` | tool | Produces files for reading by eye: the whole transcription in raw EVA by pages with the address of each line, cut into parts of roughly PART words. | ZL3b-n.txt | data/cteni/cast_N.txt | - |  |
| `scripts/reading_templates.py` | tool | Templates for RemoteFox's reading of selected pages from the scan: line by line the ZL transcription converted into the wheel alphabet (alternatives per unit, ZL uncertainties as notes); does not overwrite an existing template. | ZL3b-n.txt | remotefox/cteni/<page>.txt | - |  |
| `scripts/archive/reverse_index.py` | tool | Produces a reverse index of the words of the manuscript as they are written: for every word and kind of occurrence (paragraph, label, circle, ray, beginning and end of a line) one number per page. | ZL3b-n.txt, corpus/tokens.tsv | ? | - |  |
| `scripts/figures/system_diagram.py` | figure | Draws an SVG diagram of the measuring system: text sources, forms of the corpus, the set of measures and the comparison of two sources; each box links to its page. | metrics (STACKS, STUDIED) | docs/distributed/korpusy/system.svg | - |  |
