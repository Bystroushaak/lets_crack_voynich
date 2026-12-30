# The project website: the `tools.site` package

A static website without a server: `index.html` in the root of the repo, everything else in `site/` (not in git). The entry point stays `scripts/build_site.py` (skills and people call it), the code is here.

```
python3 scripts/build_site.py [--jobs N] [--full]
```

**The menu** is a tree of folders with documents (`config.FOLDER_TITLES`, `MENU_ROOTS`): first the root of the repo, Distributed analysis and RemoteFox analysis, then the rest; the `README.md` of a folder is its page (a link on the folder heading), not an item; in the folders `OVERVIEW_FOLDERS` it is also the first item, with the label "overview". The documents of a folder go by `document_sort_key` (pinned ones, then alphabetically), in the folders `NEWEST_FIRST_FOLDERS` from the newest to the oldest by the date the file was created in git (`git log --follow --diff-filter=A`, across moves; uncommitted = now). `MENU_PLACEMENTS` shows a document in the menu of another folder after a given document and no longer in its own folder; the file is not moved. **Data** (`data/`) is not on the website, except for the images in the gallery: a link to a file or folder under `data/` leads to GitHub, and only to what git would show there (tracked, or new and not ignored); any other target is a missing target. The build therefore runs only in a git checkout. The files `config.GIT_ONLY_FILES` ("in git yes, on the website no", e.g. `docs/teorie/README.md`) behave like data: no page, a link to them leads to GitHub (the folders above them do not); a file that does not exist is a build error. The folders `config.GIT_ONLY_DIRS` (`workbench/`, the workspaces of the people and agents) behave like data entirely, pictures included: no page, a link to a file or folder in them leads to GitHub.

The build is incremental. A link to a nonexistent target (a markdown link, an image, a link in an SVG), a broken link or anchor in the generated HTML, a script in `IMAGE_ORIGINS` that does not exist, and every directive error = a build error (`ValueError`, return code 1). A path in backticks that leads nowhere is not an error (it often names a planned or deleted file); it is just not linked.

## Modules

| module | what it does |
|---|---|
| `cli.py` | `main()` (arguments, summary, build error) and `build()` (the order of the steps; it first writes the pages `config.GENERATED_PAGES` from their registers, today `remotefox/loupani_obalky.md` by the script `scripts/tools/loupani_obalky.py`) |
| `site.py` | `Site`: the state of the whole website and finding the files of the project; composed of the classes of the modules below |
| `config.py` | what makes up the website: where to write, the menu, the tiles of the home page, documents with project codes, who draws which images |
| `paths.py` | paths of the project and the website, slugs, sizes and times |
| `markdown.py` | the parser, `[toggle]`, plain text of tokens, records of a document (`Document`, `RenderedDocument` …) |
| `documents.py` | `Documents`: rendering of markdown (in workers, from the cache), pages of documents and files |
| `directives/` | directives in markdown and their renderers (below) |
| `links.py` | `Links`: links, images, paths in code and project codes (A1, M11, f57v) point to the generated pages |
| `link_check.py` | `LinkCheck`: a check of every `href` and `src` of all pages against files and anchors |
| `scans.py` | `Scans`: which scan shows which page, the transcription under a scan, lines and labels on a scan |
| `gallery.py` | `Gallery`: the gallery, the image page, the origin of an image, labels under images in documents |
| `previews.py` | `Previews`: previews of images and their sizes |
| `pages.py` | `Pages`: the page frame, the menu, the search index, writing a file only on change; `assets/` = the CSS and JS of the website |
| `cache.py` | `BuildCache` and the code version |
| `workers.py` | forked workers |

The module classes (`Documents`, `Links` …) have no state of their own; they share the state of `Site` and divide its work by topic.

## Cache

`site/.cache/site.pickle`: two pickles, first the code version (sha of the package without the directive renderers, assets and `label_pages.py`), then `BuildCache`; a different version = the cache is not used. Keys:

- markdown of a document: sha of the source + a fingerprint of the surroundings (where each file and folder leads, the codes and claims from `docs/fakta/fakta.toml`, the page of machines, SVGs, which images have a preview) + sha of the directives of the document (for each: name, view, arguments, sha of the renderer code and sha of each dependency from `depends`);
- anchors and links of a generated page: sha of the page;
- dimensions of an image: size and mtime of the file; a preview is made again only when the image is newer.
- the creation date of a document in `NEWEST_FIRST_FOLDERS`: the path, only for files in HEAD (git per file ~0.4 s, a cold cache asks in parallel); another file under the same path between two builds (deleted and added again at once, moved to the place of an old one) carries the old date until `--full`.

Every page is assembled in memory at every build and written only when its text changed; the menu, labels and backlinks therefore do not go stale. `--full` ignores the cache.

## Directives

A fenced block with an info string in curly braces, the body = arguments in TOML. It stands at the top level of a document (not in a list or in a quotation).

````
```{fakta}
section = "A"
```
````

| directive | arguments | what it inserts |
|---|---|---|
| `include` | `stranka` (path from the root), `kotva` (anchor of a heading on the website), `uroven` (level of the inserted heading; by default one below the heading under which the directive stands) | a section of another page (synced block): from the heading to the next heading of the same or higher level, headings shifted, relative links rewritten from the root, a "source" link at the top; the canonical place stays where it is |
| `fakta` | `codes`, or a filter `section`, `state`, `withdrawn` (the old names `kody`, `sekce`, `stav`, `stazeno` still accepted with a warning); `view = "tabulka"` (default) / `"seznam"` | the rows of `docs/fakta/fakta.toml` in the form of the tables of `FACTS.md`: four columns, sections O, P and N their own (`fakta.LAYOUTS`); consecutive rows with the same columns = one table |
| `todo` | `id`, or a filter `priorita`, `oddil`, `remotefox`; `view = "seznam"` | the items of `docs/todo/todo.toml` in the form of `TODO.md`: `- **P0 · name** what · view: state`, `cislo` = a numbered item, `uvod` = the paragraph before it |
| `teorie` | `id`, or a filter `state`, `who` (the old names `stav`, `kdo` and old values such as `bezi` still accepted with a warning); `view = "tabulka"` | the rows of `docs/teorie/teorie.toml` |
| `results` | a filter `od` (the first day, `"2026-10-20"`), `rodina` (an id, or a list); `view = "vety"` | the runs of `data/results/` from the headers of their READMEs (parser `tools.refaktor.results_readme`) by day from the newest: a sentence `what — verdict; FAKTA codes · README` (a link to GitHub), runs of one day with the same sentence in one; runs without a result in a collapsible section at the bottom, runs of one family envelope there in one line |
| `obalka` | `tabulka` (one or a list of `stranky`, `kusy`, `nerozlozena`, `q`, `rodina_a`, `znaky_a`, `nejvic`; without it all), `souhrn` (another summary, a path from the root); `view = "tabulky"` | the numbers of the envelope catalogue from `data/results/2026-11-01_envelope_catalog/envelope_summary.json` (written by `scripts/analysis/kolo/envelope_catalog.py`) as tables: pages, the fewest pieces per word, undecomposed words and variants, `q`, words of family `a` (ZL, whole item, cheapest decomposition, without the `a` cut), signs of family `a` on the wheel, words with the most decompositions |

A renderer = a module in `directives/` with `depends(args) -> list[Path]` (paths from the root of the repo whose content determines the output) and `render(args, data) -> str`, where `data` is the text of each dependency; it returns markdown, which is inserted in place of the block and goes through the same processing as the text of a document (links, codes, anchors, search). The name of the directive and `view` select the renderer (`directives.RENDERERS`).

A build error: an unknown directive or view, an unknown argument, a missing page or anchor, a nonexistent code or id, a filter that selects nothing, a directive outside the top level, a directive in the output of another directive.

### A place for the results of the analysis battery (not there yet)

- `results` over the results of the battery (`data/results/…/analysis_results.toml`): another view (`view = …`: a table of numbers, a comparison with the previous run) next to `vety`, which already reads the README headers.
- `view.py` next to the README of a result: its own renderer of the same shape (`depends`, `render`) that the result brings with it; it is registered by path, not by name, and the sha of its code goes into the key of the page the same way as for the built-in renderers.

Both come with the analysis battery (plan, phase 3a); the contract of a renderer does not change for them.

## Tests

`tests/tools/site/` by modules (`test_site_cache.py`, `test_site_links.py`, `test_site_menu.py`, `test_site_markdown.py`, `test_site_gallery.py`, `test_site_directives.py`), the whole group under ten seconds:

```
timeout -s KILL 120 ~/voynich_venv/bin/python3 -m pytest -q tests/tools/site
```
