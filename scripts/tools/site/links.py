"""
Links of the text: every link, picture and path written as code points at the generated page of its target, and the
codes of the project (A1, M11) and pages of the manuscript (f57v) lead to their row, machine or scan.
"""

from __future__ import annotations

import re
import html
import posixpath
from urllib.parse import quote
from urllib.parse import unquote

from markdown_it.token import Token

from tools.site import config
from tools.site.paths import is_image
from tools.site.paths import parent_of
from tools.site.paths import suffix_of
from tools.site.markdown import Heading
from tools.site.paths import URL_SCHEME
from tools.site.markdown import Document
from tools.site.markdown import MARKDOWN
from tools.site.paths import unique_slug
from tools.site.markdown import ImageNote
from tools.site.markdown import PATH_LIKE
from tools.site.markdown import link_text
from tools.site.config import FACTS_SOURCE
from tools.site.markdown import html_token
from tools.site.markdown import plain_text
from tools.site.paths import relative_href
from tools.site.config import CODED_SOURCES
from tools.site.config import FACTS_REGISTER
from tools.site.config import MACHINES_SOURCE
from tools.site.config import UNLINKED_SOURCES
from tools.refaktor.register_keys import load_facts

CODE = re.compile(r"(?<![\w/.-])(M\d{1,2}b?|[A-PSTW]\d{1,3})(?![\w-])")
FOLIO = re.compile(r"(?<![\w/.-])(f\d{1,3}[rv]\d?)(?!\w)")
FACT_CODE = re.compile(r"^[A-P]\d{1,3}$")
MACHINE_CODE = re.compile(r"\b(M\d{1,2}b?|[FOPWGST]\d{1,2})\b")
MACHINE_RANGE = re.compile(r"\b([FOPWGSTM])(\d{1,2}) (?:až|to) \1(\d{1,2})\b")
SHEET_BEFORE = re.compile(r"(arch|archu|archy|archem|archů|sheet|sheets|složk[ay]|folder|folders)\s*$")
FACTS_BEFORE = re.compile(r"FAKTA\s*$")
OWN_NUMBER_BEFORE = re.compile(r"(oddíl|oddílu|oddíly|Hypotéza|hypotéza|hypotézy|section|sections|Section|Hypothesis|hypothesis|hypotheses)\s*[„\"]?$")
MACHINE_TALK = re.compile(r"stroj|Stroj|pomůck|[Mm]achine|\baid\b|\b(M\d|O\d|W\d|S[123])\b")


class Links:
    """
    The part of the site that points links, pictures, paths and codes of a document at their pages.
    """

    def index_codes(self) -> None:
        """
        Where every code of the project points: rows of the tables of measurements (A1, D18, P43) and the
        machines and tests of the page of mechanisms (M11, O2, S1, T5), each with a title for the tooltip.
        """
        outs = {document.source: document.out for document in self.documents}
        self.facts: dict[str, tuple[str, str, str]] = {}
        self.machines: dict[str, tuple[str, str, str]] = {}
        if FACTS_SOURCE in outs:
            for row in load_facts(config.ROOT / FACTS_REGISTER):
                if FACT_CODE.match(row["code"]):
                    claim = re.sub(r"[*`]", "", row["fact"]).strip()
                    self.facts[row["code"]] = (outs[FACTS_SOURCE], row["code"], claim)

        if MACHINES_SOURCE not in outs:
            return

        rank: dict[str, int] = {}
        used: set[str] = set()
        tokens = MARKDOWN.parse((config.ROOT / MACHINES_SOURCE).read_text(encoding="utf-8"))
        for position, token in enumerate(tokens):
            if token.type != "heading_open":
                continue

            title = plain_text(tokens[position + 1])
            anchor = unique_slug(title, used)
            codes = set(MACHINE_CODE.findall(title))
            for letter, first, last in MACHINE_RANGE.findall(title):
                codes |= {f"{letter}{n}" for n in range(int(first), int(last) + 1)}
            starts_with_code = bool(MACHINE_CODE.match(title))
            priority = 3 if starts_with_code else 2 if title.startswith(("Stroje", "Test")) else 1
            for code in codes:
                if priority > rank.get(code, 0):
                    rank[code] = priority
                    self.machines[code] = (outs[MACHINES_SOURCE], anchor, title)

    def code_target(self, document: Document, code: str, before: str, context: str) -> tuple[str, str, str] | None:
        """
        A code that is both a machine and a row of the tables (P1 to P10, F1 to F3, G1 to G4) is a machine on
        the page of mechanisms and wherever the sentence talks about machines, a row elsewhere.
        """
        if SHEET_BEFORE.search(before):
            return None

        fact, machine = self.facts.get(code), self.machines.get(code)
        if FACTS_BEFORE.search(before):
            return fact

        if (
            document.source not in CODED_SOURCES
            or document.source in UNLINKED_SOURCES
            or OWN_NUMBER_BEFORE.search(before)
        ):
            return None

        if document.source.endswith("kralyk.md") and code.startswith("S"):
            return None

        if fact and machine:
            return machine if document.source == MACHINES_SOURCE or MACHINE_TALK.search(context) else fact

        return fact or machine

    def link_codes(self, document: Document, inline: Token) -> None:
        context = plain_text(inline)
        children, inside_link = [], False
        for child in inline.children or []:
            if child.type in ("link_open", "link_close"):
                inside_link = child.type == "link_open"

            if child.type != "text" or inside_link:
                children.append(child)
                continue

            found_all = sorted([*CODE.finditer(child.content), *FOLIO.finditer(child.content)], key=lambda m: m.start())
            pieces, last = [], 0
            for found in found_all:
                if found.start() < last:
                    continue

                name = found.group(1)
                if found.re is FOLIO:
                    scan = self.scan_of(name)
                    if scan is None:
                        continue

                    link = f'<a class="folio" href="{relative_href(document.out, self.targets[scan])}" target="_blank" title="sken {posixpath.basename(scan)}">{name}</a>'
                    self.note_image(scan, document, mentioned=True)
                else:
                    target = self.code_target(document, name, child.content[: found.start()], context)
                    if target is None:
                        continue

                    out, anchor, title = target
                    link = f'<a class="ref" href="{relative_href(document.out, out, anchor)}" title="{html.escape(title, quote=True)}">{name}</a>'

                pieces.append(html.escape(child.content[last : found.start()]))
                pieces.append(link)
                last = found.end()

            if not pieces:
                children.append(child)
                continue

            pieces.append(html.escape(child.content[last:]))
            linked = Token("html_inline", "", 0)
            linked.content = "".join(pieces)
            children.append(linked)
        inline.children = children

    def note_image(
        self,
        image: str,
        document: Document,
        caption: str = "",
        embedded: bool = False,
        mentioned: bool = False,
    ) -> None:
        """
        Note that the document uses a picture (`mentioned`: names the page of its scan) under the heading
        being rendered.
        """
        section = document.headings[-1] if document.headings else Heading(level=1, text="", anchor="")
        self.rendering.image_notes.append(
            ImageNote(
                image=image,
                anchor=section.anchor,
                heading=section.text,
                caption=caption,
                embedded=embedded,
                mentioned=mentioned,
            )
        )

    def rewrite_references(self, document: Document, inline: Token, captioned: bool) -> None:
        children, inside_link = [], False
        for position, child in enumerate(inline.children or []):
            if child.type == "link_open":
                inside_link = True
                image = self.rewrite_link(document, child)
                if image is not None:
                    self.note_image(image, document, link_text(inline.children, position))
            elif child.type == "link_close":
                inside_link = False
            elif child.type == "image":
                caption = plain_text(child)
                image = self.rewrite_image(document, child, caption)
                if image is not None and not inside_link:
                    children.extend(self.frame_image(document, child, image, caption, captioned))
                    continue
            elif child.type == "code_inline" and not inside_link:
                self.link_code_path(document, child)

            children.append(child)
        inline.children = children

    def frame_image(self, document: Document, shown: Token, image: str, caption: str, captioned: bool) -> list[Token]:
        """
        A picture in the text leads to its page in the gallery and has a line under it that says what it is
        and where it comes from. The line is filled in after all documents are read, because it names the
        analysis and the overview of the folder. A diagram with links of its own is not wrapped in a link.
        """
        framed = [shown]
        if shown.type == "image":
            href = relative_href(document.out, self.targets[image])
            framed = [html_token(f'<a href="{href}">'), shown, html_token("</a>")]

        if captioned:
            framed.append(html_token(f"\x02{len(self.rendering.captions)}\x03"))
            self.rendering.captions.append((image, caption))

        return framed

    def rewrite_link(self, document: Document, link: Token) -> str | None:
        """
        Point a link of the text at the generated page.

        Returns:
            Project path of the picture when the link leads to one.
        """
        reference = str(link.attrGet("href") or "")
        if URL_SCHEME.match(reference) or reference.startswith("#"):
            return None

        path, _, fragment = reference.partition("#")
        found = self.find_referenced_path(document, unquote(path))
        if found is None:
            self.rendering.missing_references.append((document.source, reference))
            link.attrs.pop("href")
            link.attrSet("class", "missing")
            link.attrSet("title", "The target of the link does not exist in the project")
            return None

        link.attrSet("href", self.href_of(document.out, found, fragment))
        return found if is_image(found) else None

    def rewrite_image(self, document: Document, image: Token, caption: str) -> str | None:
        """
        Point an embedded picture at its file or preview and note that the document uses it.

        Returns:
            Project path of the picture; None for a picture from elsewhere and a missing one.
        """
        reference = str(image.attrGet("src") or "")
        if URL_SCHEME.match(reference):
            return None

        source = self.find_referenced_path(document, unquote(reference))
        if source is None or not is_image(source):
            self.rendering.missing_references.append((document.source, reference))
            image.type = "text"
            image.content = f"[image missing: {reference}]"
            return None

        self.note_image(source, document, caption, embedded=True)
        if suffix_of(source) == ".svg" and "<a " in (config.ROOT / source).read_text(encoding="utf-8"):
            image.type = "html_inline"
            image.content = self.inline_diagram(document, source)
            return source

        image.attrSet("src", relative_href(document.out, self.preview_of(source)))
        image.attrSet("loading", "lazy")
        return source

    def inline_diagram(self, document: Document, source: str) -> str:
        """
        An SVG with links goes into the page itself (links inside an <img> do not work); its links are
        paths from the project root and are rewritten and checked like the links of the text.
        """

        def rewritten(found: re.Match) -> str:
            path, _, fragment = found.group(1).partition("#")
            linked = self.find_referenced_path(document, unquote(path))
            if linked is None:
                self.rendering.missing_references.append((source, found.group(1)))
                return 'class="missing"'

            if is_image(linked):
                self.note_image(linked, document)

            return f'href="{self.href_of(document.out, linked, fragment)}"'

        return re.sub(r'href="(?!#)([^"]+)"', rewritten, (config.ROOT / source).read_text(encoding="utf-8"))

    def link_code_path(self, document: Document, code: Token) -> None:
        content = code.content
        if not PATH_LIKE.match(content) or not ("." in content or "/" in content):
            return

        found = self.find_referenced_path(document, content)
        if found is None:
            return

        if is_image(found):
            self.note_image(found, document)

        href = self.href_of(document.out, found)
        code.type = "html_inline"
        code.content = f'<a class="path" href="{href}"><code>{html.escape(content)}</code></a>'

    def find_referenced_path(self, document: Document, reference: str) -> str | None:
        """
        Find the file or folder of the project a path written in a document points to.

        Tries the path from the project root, then relative to the document, then
        as a unique path suffix (documents usually name scripts by bare filename).
        """
        cleaned = reference.rstrip("/")
        if not cleaned:
            return None

        candidates = [
            posixpath.normpath(cleaned),
            posixpath.normpath(posixpath.join(parent_of(document.source), cleaned)),
        ]
        for candidate in candidates:
            if candidate in self.targets or candidate in self.dir_targets or candidate in self.github_targets:
                return candidate

        same_name = self.paths_by_name.get(posixpath.basename(cleaned), [])
        suffix = re.sub(r"^(\.\./)+", "", cleaned)
        matching = [path for path in same_name if path == suffix or path.endswith("/" + suffix)]
        if len(matching) == 1:
            return matching[0]

        return None

    def href_of(self, page_out: str, path: str, fragment: str = "") -> str:
        """
        The href on a page for a file or folder of the project: relative to the page, or to GitHub for data.
        """
        if path in self.github_targets:
            return self.github_targets[path] + (f"#{quote(fragment)}" if fragment else "")

        target_out, target_fragment = self.target_of(path)
        return relative_href(page_out, target_out, fragment or target_fragment)

    def target_of(self, path: str) -> tuple[str, str]:
        """
        Returns:
            Output path from the project root of the page generated for a file or folder, and a fragment.
        """
        if path in self.targets:
            return self.targets[path], ""

        return self.dir_targets[path]
