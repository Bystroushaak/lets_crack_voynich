"""
Pages of the site: the frame every page is written into, the menu at the side (a tree of folders), the index of the
search, the assets, and the writing of files only when their text changed.
"""

from __future__ import annotations

import html
import json
import posixpath
import unicodedata
from pathlib import Path
from dataclasses import field
from datetime import datetime
from urllib.parse import quote
from dataclasses import dataclass

from tools.site import config
from tools.site.config import SITE_DIR
from tools.site.paths import parent_of
from tools.site.paths import sha256_of
from tools.site.config import SITE_NAME
from tools.site.config import CACHE_FILE
from tools.site.markdown import Document
from tools.site.paths import natural_key
from tools.site.config import FOLDER_PAGE
from tools.site.paths import relative_href
from tools.site.paths import document_out_path
from tools.site.config import TOC_MAX_LEVEL
from tools.site.markdown import SearchSection

ASSETS = Path(__file__).resolve().parent / "assets"
STYLE = (ASSETS / "style.css").read_text(encoding="utf-8")
SCRIPT = (ASSETS / "site.js").read_text(encoding="utf-8")
REDIRECT_TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Moved · {site}</title>
<link rel="canonical" href="{href}"><meta http-equiv="refresh" content="0; url={href}">
<script>location.replace("{href}" + location.hash);</script></head>
<body><nav></nav><p>This page has moved to <a href="{href}">{title}</a>.</p></body></html>
"""


class Pages:
    """
    The part of the site that puts pages together and writes them.
    """

    def add_search_page(self, out: str, title: str, sections: list[SearchSection]) -> None:
        page_index = len(self.search_pages)
        self.search_pages.append({"u": quote(out), "t": title})
        for section in sections:
            text = unicodedata.normalize("NFC", " ".join(" ".join(section.texts).split()))
            if not text and not section.heading:
                continue

            self.search_sections.append(
                {
                    "p": page_index,
                    "h": unicodedata.normalize("NFC", section.heading),
                    "a": section.anchor,
                    "x": text,
                }
            )

    def write_search_index(self) -> None:
        index = {"p": self.search_pages, "s": self.search_sections}
        payload = json.dumps(index, ensure_ascii=False, separators=(",", ":"))
        self.write_text(f"{SITE_DIR}/a/search_index.js", f"window.SEARCH_INDEX={payload};\n")

    def write_assets(self) -> None:
        self.write_text(f"{SITE_DIR}/a/style.css", STYLE)
        self.write_text(f"{SITE_DIR}/a/site.js", SCRIPT)

    def write_redirects(self) -> None:
        """
        A page at the address of each document renamed in `config.REDIRECTS` that sends the reader to its new name,
        fragment kept. The old file may stay as a note for GitHub when it is in
        `config.GIT_ONLY_FILES`. Fails when the old document is still on the site or the new one is not a document of the site.
        """
        titles = {document.source: document.title for document in self.documents}
        for old, new in config.REDIRECTS.items():
            if (config.ROOT / old).exists() and old not in config.GIT_ONLY_FILES:
                raise ValueError(f"redirect from {old}, which still exists on the site")
            if new not in titles:
                raise ValueError(f"redirect from {old} to {new}, which is not a document of the site")

            out = document_out_path(old)
            href = relative_href(out, document_out_path(new))
            page = REDIRECT_TEMPLATE.format(site=SITE_NAME, href=href, title=html.escape(titles[new]))
            self.navigation_texts.setdefault("<nav></nav>", sha256_of(b"<nav></nav>"))
            self.pages[out] = (self.write_text(out, page), self.navigation_texts["<nav></nav>"])

    def write_page(self, out: str, title: str, body: str, toc: str = "", wide: bool = False) -> None:
        root_prefix = relative_href(out, ".") + "/" if "/" in out else ""
        full_title = SITE_NAME if out == "index.html" else f"{title} · {SITE_NAME}"
        navigation = self.render_navigation(out)
        page = PAGE_TEMPLATE.format(
            title=html.escape(full_title),
            root=root_prefix,
            navigation=navigation,
            classes="content wide" if wide else "content",
            toc=toc,
            body=body,
        )
        if navigation not in self.navigation_texts:
            self.navigation_texts[navigation] = sha256_of(navigation.encode("utf-8"))
        digest = self.write_text(out, page)
        self.pages[out] = (digest, self.navigation_texts[navigation])

    def render_navigation(self, page_out: str) -> str:
        """
        Pages that are not in the navigation themselves (files, pictures) get the same navigation as their
        neighbours in the folder, so it is rendered once for the folder.
        """
        listed = {document.out for document in self.documents} | {
            f"{SITE_DIR}/g/index.html",
            f"{SITE_DIR}/soubory.html",
        }
        if page_out in listed:
            return self.render_navigation_from(page_out)

        folder = posixpath.dirname(page_out)
        if folder not in self.shared_navigations:
            self.shared_navigations[folder] = self.render_navigation_from(page_out)

        return self.shared_navigations[folder]

    def render_navigation_from(self, page_out: str) -> str:
        """
        The first two roots of the menu are open, and every folder that holds the page.
        """
        parts = [
            render_menu_folder(page_out, folder, is_open=position < 2 or page_out in folder.outs)
            for position, folder in enumerate(self.menu)
        ]

        extras = [
            (f"{SITE_DIR}/g/index.html", "Gallery"),
            (f"{SITE_DIR}/soubory.html", "Files"),
        ]
        links = "".join(
            f'<a{" class=current" if out == page_out else ""} href="{relative_href(page_out, out)}">{label}</a>'
            for out, label in extras
        )
        parts.append(f"<details open><summary>Images and files</summary>{links}</details>")
        return "".join(parts)

    def write_text(self, out: str, content: str) -> str:
        """
        Write a file of the site unless it already holds the text: known from the cache, or else read.

        Returns:
            sha256 of the text.
        """
        self.written.add(out)
        digest = sha256_of(content.encode("utf-8"))
        self.next_cache.written[out] = digest
        file = config.ROOT / out
        if self.cache.written.get(out) == digest and file.exists():
            return digest

        if file.exists() and file.read_text(encoding="utf-8") == content:
            return digest

        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content, encoding="utf-8")
        self.rewritten += 1
        return digest

    def remove_stale_outputs(self) -> int:
        self.written.add(CACHE_FILE)
        removed = 0
        site_root = config.ROOT / SITE_DIR
        for file in sorted(site_root.rglob("*"), reverse=True):
            if file.is_file() and file.relative_to(config.ROOT).as_posix() not in self.written:
                file.unlink()
                removed += 1
            elif file.is_dir() and not any(file.iterdir()):
                file.rmdir()

        return removed


def render_toc(document: Document) -> str:
    headings = [heading for heading in document.headings if heading.level <= TOC_MAX_LEVEL]
    if headings and headings[0].level == 1 and headings[0].text == document.title:
        headings = headings[1:]
    if len(headings) < 2:
        return ""

    links = "".join(
        f'<a class="l{heading.level}" href="#{heading.anchor}">{html.escape(heading.text)}</a>' for heading in headings
    )
    return f'<details class="toc" open><summary>Contents</summary><nav>{links}</nav></details>'


def render_menu_folder(page_out: str, folder: MenuFolder, is_open: bool) -> str:
    """
    A folder of the menu: its title (a link to its page when it has one), its documents (led by its page in
    `OVERVIEW_FOLDERS`), then its folders. A folder with nothing but its page is a plain link.
    """
    title = html.escape(folder.title)
    if folder.page is not None:
        current = " class=current" if folder.page.out == page_out else ""
        title = f'<a{current} href="{relative_href(page_out, folder.page.out)}">{title}</a>'

    documents = folder.documents
    if folder.page is not None and folder.path in config.OVERVIEW_FOLDERS:
        documents = [folder.page, *documents]
    links = "".join(render_navigation_link(page_out, document, folder.page) for document in documents)
    inner = "".join(render_menu_folder(page_out, child, is_open=page_out in child.outs) for child in folder.folders)
    if not links and not inner:
        return title

    return f"<details{' open' if is_open else ''}><summary>{title}</summary>{links}{inner}</details>"


def render_navigation_link(page_out: str, document: Document, folder_page: Document | None) -> str:
    label = posixpath.basename(document.source).removesuffix(".md")
    if document is folder_page:
        label = config.OVERVIEW_LABEL
    current = " class=current" if document.out == page_out else ""
    subtitle = f"<small>{html.escape(document.title)}</small>" if document.title != label else ""
    return f'<a{current} href="{relative_href(page_out, document.out)}">{html.escape(label)}{subtitle}</a>'


def document_sort_key(document: Document) -> tuple[int, list[str | int]]:
    pinned = config.PINNED_DOCUMENTS
    pinned_rank = pinned.index(document.source) if document.source in pinned else len(pinned)
    return pinned_rank, natural_key(document.source)


def build_menu(documents: list[Document], created: dict[str, datetime]) -> list[MenuFolder]:
    """
    The tree of the menu from the documents in their order: every folder that holds a document, and every titled
    folder above one, sits in the nearest such folder above it; the roots of the menu and the top folders are roots.
    The documents of `NEWEST_FIRST_FOLDERS` go by when they were created, the newest first, after `FOLDER_LEADS`; a document of
    `MENU_PLACEMENTS` goes to its place in another folder.

    Args:
        documents: Every document, in the order of `document_sort_key`.
        created: When each document of `NEWEST_FIRST_FOLDERS` came into the project.

    Returns:
        The roots in the order of the menu.
    """
    folders: dict[str, MenuFolder] = {}
    placed = []
    for document in documents:
        if document.source in config.MENU_PLACEMENTS:
            placed.append(document)
            continue

        path = parent_of(document.source)
        for ancestor in titled_ancestors(path):
            folders.setdefault(ancestor, MenuFolder(path=ancestor))

        folder = folders.setdefault(path, MenuFolder(path=path))
        if posixpath.basename(document.source) == FOLDER_PAGE and path != ".":
            folder.page = document
        else:
            folder.documents.append(document)

    roots = []
    for path in sorted(folders, key=natural_key):
        folder, parent = folders[path], menu_parent(path, folders)
        folder.title = config.FOLDER_TITLES.get(path, path if parent is None else path[len(parent) + 1 :])
        (roots if parent is None else folders[parent].folders).append(folder)

    for folder in folders.values():
        folder.folders.sort(key=folder_rank)
        if folder.path in config.NEWEST_FIRST_FOLDERS:
            folder.documents.sort(key=lambda document: created[document.source], reverse=True)
            folder.documents.sort(key=lambda document: document.source not in config.FOLDER_LEADS)
    place_documents(folders, placed)
    roots.sort(key=folder_rank)
    for root in roots:
        collect_outs(root)

    return roots


def place_documents(folders: dict[str, MenuFolder], placed: list[Document]) -> None:
    """
    Put every document of `MENU_PLACEMENTS` right after its neighbour, which may itself be a placed document.
    """
    pending = list(placed)
    while pending:
        waiting = []
        for document in pending:
            path, previous = config.MENU_PLACEMENTS[document.source]
            neighbours = folders[path].documents
            sources = [neighbour.source for neighbour in neighbours]
            if previous in sources:
                neighbours.insert(sources.index(previous) + 1, document)
            else:
                waiting.append(document)
        if len(waiting) == len(pending):
            names = ", ".join(document.source for document in waiting)
            raise ValueError(f"menu placement after a document that is not in the folder: {names}")
        pending = waiting


def titled_ancestors(path: str) -> list[str]:
    ancestors = []
    while path != ".":
        path = parent_of(path)
        if path in config.FOLDER_TITLES and path != ".":
            ancestors.append(path)

    return ancestors


def menu_parent(path: str, folders: dict[str, MenuFolder]) -> str | None:
    if path in config.MENU_ROOTS:
        return None

    ancestor = parent_of(path)
    while ancestor != ".":
        if ancestor in folders:
            return ancestor
        ancestor = parent_of(ancestor)

    return None


def folder_rank(folder: MenuFolder) -> tuple[int, int, list[str | int]]:
    titled = list(config.FOLDER_TITLES)
    if folder.path in config.MENU_ROOTS:
        return 0, config.MENU_ROOTS.index(folder.path), []
    if folder.path in config.LAST_FOLDERS:
        return 3, 0, natural_key(folder.path)
    if folder.path in config.FOLDER_TITLES:
        return 1, titled.index(folder.path), []

    return 2, 0, natural_key(folder.path)


def collect_outs(folder: MenuFolder) -> set[str]:
    folder.outs = {document.out for document in folder.documents}
    if folder.page is not None:
        folder.outs.add(folder.page.out)
    for child in folder.folders:
        folder.outs |= collect_outs(child)

    return folder.outs


PAGE_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{root}site/a/style.css">
</head>
<body data-root="{root}">
<header class="topbar"><button id="ui-menu" type="button">Menu</button><a href="{root}index.html">Voynich</a></header>
<div class="layout">
<aside id="ui-side" class="side">
<a class="brand" href="{root}index.html">Voynich<small>manuscript research</small></a>
<input id="ui-q" type="search" placeholder="Search all documents…" autocomplete="off">
<nav>{navigation}</nav>
</aside>
<main>
<div id="ui-results" hidden></div>
<div id="ui-content" class="{classes}">
<article>
{body}
</article>
{toc}
</div>
</main>
</div>
<script src="{root}site/a/site.js"></script>
</body>
</html>
"""


@dataclass
class MenuFolder:
    """
    A folder of the menu: its page (README.md), its documents, its folders, and the outputs of all pages inside it.
    """

    path: str
    title: str = ""
    page: Document | None = None
    documents: list[Document] = field(default_factory=list)
    folders: list[MenuFolder] = field(default_factory=list)
    outs: set[str] = field(default_factory=set)
