"""
Directives in markdown: a fenced block whose info string is a name in braces, with arguments in TOML as its body.
The block is replaced by the markdown its renderer writes, which then goes through the same rendering as the text of
the document. A renderer is a module of this folder with `depends(args) -> list[Path]` (paths from the project root
whose content the output depends on) and `render(args, data) -> str` (markdown; `data` holds the text of every
dependency); the name of the directive and `view` choose it.
"""

from __future__ import annotations

import re
import tomllib
from pathlib import Path
from types import ModuleType
from dataclasses import dataclass

from markdown_it.token import Token

from tools.site import config
from tools.site.directives import todo
from tools.site.paths import sha256_of
from tools.site.directives import fakta
from tools.site.directives import obalka
from tools.site.directives import teorie
from tools.site.directives import teorie_list
from tools.site.markdown import MARKDOWN
from tools.site.directives import include
from tools.site.directives import results
from tools.site.directives import fakta_list

RENDERERS: dict[tuple[str, str], ModuleType] = {
    ("include", "oddil"): include,
    ("fakta", "tabulka"): fakta,
    ("fakta", "seznam"): fakta_list,
    ("todo", "seznam"): todo,
    ("teorie", "tabulka"): teorie,
    ("teorie", "seznam"): teorie_list,
    ("results", "vety"): results,
    ("obalka", "tabulky"): obalka,
}
DEFAULT_VIEWS = {
    "include": "oddil",
    "fakta": "tabulka",
    "todo": "seznam",
    "teorie": "tabulka",
    "results": "vety",
    "obalka": "tabulky",
}
OPENING_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})\s*\{([^}]*)\}\s*$")
INFO = re.compile(r"^\{([^}]*)\}$")


def find_directives(source: str, text: str) -> list[Directive]:
    """
    The directives of a document by its lines, without rendering it; for the key of its cache.
    """
    found = []
    lines = text.split("\n")
    position = 0
    while position < len(lines):
        opening = OPENING_FENCE.match(lines[position])
        position += 1
        if opening is None:
            continue

        fence, body = opening.group(1), []
        while position < len(lines) and not lines[position].strip().startswith(fence):
            body.append(lines[position])
            position += 1

        position += 1
        found.append(Directive.parse(source, position, opening.group(2), "\n".join(body)))

    return found


def key_of(source: str, text: str) -> str:
    """
    sha256 of what the directives of a document render from: their arguments, the code of their renderers and the
    content of every dependency. Empty for a document without directives.
    """
    directives = find_directives(source, text)
    if not directives:
        return ""

    parts = []
    for directive in directives:
        renderer = directive.renderer()
        parts.append(repr((directive.name, directive.view, sorted(directive.args.items()))).encode())
        parts.append(Path(renderer.__file__).read_bytes())
        for path in renderer.depends(directive.args):
            parts.append(path.as_posix().encode() + read_dependency(path).encode())

    return sha256_of(b"\0".join(parts))


def expand(source: str, tokens: list[Token]) -> list[Token]:
    """
    Replace every directive among the tokens of a document by the tokens of the markdown its renderer writes.
    """
    expanded: list[Token] = []
    heading_level = 1
    for position, token in enumerate(tokens):
        if token.type == "heading_open" and token.level == 0:
            heading_level = int(token.tag[1])

        info = INFO.match(token.info.strip()) if token.type == "fence" else None
        if info is None:
            expanded.append(token)
            continue

        line = token.map[0] + 1 if token.map else 0
        if token.level != 0:
            raise ValueError(f"{source}:{line}: a directive must stand at the top level of the document")

        directive = Directive.parse(source, line, info.group(1), token.content)
        directive.args.setdefault("_heading_level", heading_level)
        renderer = directive.renderer()
        data = {path: read_dependency(path) for path in renderer.depends(directive.args)}
        rendered = MARKDOWN.parse(renderer.render(directive.args, data))
        if any(INFO.match(inner.info.strip()) for inner in rendered if inner.type == "fence"):
            raise ValueError(f"{source}:{line}: the output of directive {directive.name} holds a directive")

        expanded += rendered

    return expanded


def read_dependency(path: Path) -> str:
    file = config.ROOT / path
    if not file.is_file():
        raise ValueError(f"a directive depends on {path.as_posix()}, which does not exist")

    return file.read_text(encoding="utf-8")


@dataclass
class Directive:
    source: str
    line: int
    name: str
    view: str
    args: dict

    @classmethod
    def parse(cls, source: str, line: int, name: str, body: str) -> Directive:
        args = tomllib.loads(body)
        name = name.strip()
        if name not in DEFAULT_VIEWS:
            raise ValueError(f"{source}:{line}: unknown directive {{{name}}}")

        view = args.pop("view", DEFAULT_VIEWS[name])
        if (name, view) not in RENDERERS:
            raise ValueError(f"{source}:{line}: directive {{{name}}} has no view {view!r}")

        return cls(source=source, line=line, name=name, view=view, args=args)

    def renderer(self) -> ModuleType:
        return RENDERERS[self.name, self.view]
