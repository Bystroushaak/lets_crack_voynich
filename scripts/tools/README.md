# Tools: `tools/`

Web, maintenance and refactoring. Import `from tools.site.cli import main`; from the repo root `PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m tools.<…>` or `scripts/tools/<script>.py`.

| what | where |
|---|---|
| building the web (`index.html`, `site/`); the entry point stays `scripts/build_site.py`, because skills call it | [site/](site/README.md) |
| refactoring tools for `scripts/` and `data/` (manifests, moves, path rewriting) | [refaktor/](refaktor/README.md) |

| script | what it does |
|---|---|
| `by_ear_lines.py` | Selects matching lines from the project reading, ZL and IT for [Voynich by ear](../../tools/by_ear.md). Use `--write` to refresh the offline player. |
| `machine_pool.py` | Summarise collected jobs by dashboard family for the [machine search guide](../../remotefox/astra/searches.md). |
| `cteni_editor.py` | Editor of his reading in the browser: the scan of a page with the text of the lines over the positions from `data/line_boxes`, text in EVA (`{ch}`, `{sh}`, `{ckh}` …), for each line a ZL conversion and highlighted differences, autosave back into the reading file in the wheel notation (conversion `cteni_notation.py`). Stdlib only: `python3 scripts/tools/cteni_editor.py [page]` from the repo root. |
| `cteni_notation.py` | Conversion of the notation of reading files to EVA in brackets and back (bijective on the wheel benches) and a reading file as editable lines that return byte for byte when unedited. |
| `clean_sync.py` | Deletes Syncthing conflict copies whose content is already in the live file or in git; lists the others. |
| `corpus_table.py` | Writes docs/distributed/korpusy/jazyky_skupiny.md: every language group from data/period with its size, script and a link to the source manifest. |

The descriptions come from the pages of [scripts/INDEX.md](../INDEX.md) (agents wrote them from the docstrings, and nobody verified them line by line); what a script does exactly is stated by its docstring.
