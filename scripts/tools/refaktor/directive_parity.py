"""
Do docs/FACTS.md and TODO.md, now an introduction, prose and the directives {fakta} and {todo}, say what the
hand-written pages said? Expands every directive of the page with its renderer over the registers in the working
tree and compares the result with the page at a git revision (the last hand-written one), line by line and as
rendered HTML.

Before the comparison the links of both sides are written from the project root the way the renderers write them
(`rows.rooted_links`), since the site resolves both forms to the same target. Every line that differs is listed
with both sides; so is every table row or list item whose HTML differs.

Run from the project root: PYTHONPATH=scripts python3 -m tools.refaktor.directive_parity <revision>
    > data/directive_parity_run.txt
"""

from __future__ import annotations

import re
import difflib
import argparse
from pathlib import Path

import sh

from tools.site import directives
from tools.site.markdown import MARKDOWN
from tools.site.directives.rows import rooted_links

ROOT = Path(__file__).resolve().parents[3]
PAGES = ("docs/FACTS.md", "TODO.md")
HTML_BLOCK = re.compile(r"<(?:tr|li|p|h\d)>.*?</(?:tr|li|p|h\d)>", re.DOTALL)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("revision", help="git revision of the hand-written pages")
    revision = parser.parse_args().revision
    git = sh.git.bake("--no-pager", "-C", ROOT, _tty_out=False)

    same = True
    for page in PAGES:
        written = str(git.show(f"{revision}:{page}"))
        generated = rooted_page(expand(page, (ROOT / page).read_text(encoding="utf-8")), page)
        same &= compare(page, rooted_page(written, page), generated)

    print()
    print(f"VERDICT: the generated pages say what the hand-written ones at {revision} said: {'yes' if same else 'no'}")


def compare(page: str, written: str, generated: str) -> bool:
    written_lines, generated_lines = written.split("\n"), generated.split("\n")
    print(f"== {page}: written {len(written_lines)} lines, generated {len(generated_lines)} lines")
    differences = 0
    for tag, w_start, w_end, g_start, g_end in difflib.SequenceMatcher(
        None, written_lines, generated_lines, autojunk=False
    ).get_opcodes():
        if tag == "equal":
            continue

        formatting = tag == "replace" and [unformatted(line) for line in written_lines[w_start:w_end]] == [
            unformatted(line) for line in generated_lines[g_start:g_end]
        ]
        differences += not formatting
        kind = "formatting only" if formatting else "CONTENT"
        print(f"-- {kind}, written lines {w_start + 1}-{w_end}, generated lines {g_start + 1}-{g_end}")
        for line in written_lines[w_start:w_end]:
            print(f"   md:  {line}")
        for line in generated_lines[g_start:g_end]:
            print(f"   gen: {line}")
    print(f"lines: {differences} places differ in content")

    written_html = HTML_BLOCK.findall(MARKDOWN.render(written))
    generated_html = HTML_BLOCK.findall(MARKDOWN.render(generated))
    html_differences = [
        (w, g)
        for tag, w_start, w_end, g_start, g_end in difflib.SequenceMatcher(
            None, written_html, generated_html, autojunk=False
        ).get_opcodes()
        if tag != "equal"
        for w, g in [("\n".join(written_html[w_start:w_end]), "\n".join(generated_html[g_start:g_end]))]
    ]
    print(
        f"HTML: {len(written_html)} / {len(generated_html)} blocks (rows, items, paragraphs, headings), "
        f"{len(html_differences)} places differ"
    )
    for w, g in html_differences:
        print(f"   md:  {w}\n   gen: {g}")
    print()
    return differences == 0


def unformatted(line: str) -> str:
    """A table row without escaped bars and empty cells at its end."""
    line = line.replace("\\|", "|").rstrip()
    while line.endswith("|  |"):
        line = line[:-3].rstrip()
    return line


def expand(page: str, text: str) -> str:
    """The page with every directive replaced by the markdown its renderer writes."""
    lines = text.split("\n")
    out = []
    position = 0
    while position < len(lines):
        opening = directives.OPENING_FENCE.match(lines[position])
        if opening is None:
            out.append(lines[position])
            position += 1
            continue

        fence, body = opening.group(1), []
        position += 1
        while not lines[position].strip().startswith(fence):
            body.append(lines[position])
            position += 1
        position += 1

        directive = directives.Directive.parse(page, position, opening.group(2), "\n".join(body))
        renderer = directive.renderer()
        data = {path: directives.read_dependency(path) for path in renderer.depends(directive.args)}
        out.append(renderer.render(directive.args, data).rstrip("\n"))

    return "\n".join(out)


def rooted_page(text: str, page: str) -> str:
    """Links of every line outside fenced code written from the project root."""
    lines = []
    fenced = False
    for line in text.split("\n"):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
        lines.append(line if fenced else rooted_links(line, page))

    return "\n".join(lines)


if __name__ == "__main__":
    main()
