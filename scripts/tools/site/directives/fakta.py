"""
{fakta}, view `tabulka`: rows of docs/fakta/fakta.toml as the tables of FACTS.md. Most sections have four columns
(code and state, claim, numbers, check); O, P and N have their own (`LAYOUTS`). Rows that follow each other with
the same columns make one table. Arguments: `codes` (list, in this order), or the filters `section`, `state`,
`withdrawn`; the old Czech names (`LEGACY_ARGUMENTS`) are still accepted with a warning.
"""

from __future__ import annotations

from pathlib import Path

from tools.site.directives.rows import cell
from tools.site.directives.rows import FACTS
from tools.site.directives.rows import rooted
from tools.site.directives.rows import FACTS_PAGE
from tools.site.directives.rows import load_facts
from tools.site.directives.rows import select_rows
from tools.site.directives.rows import rooted_links
from tools.site.directives.rows import check_arguments
from tools.site.directives.rows import english_arguments

ARGUMENTS = {"codes", "section", "state", "withdrawn"}
LEGACY_ARGUMENTS = {"kody": "codes", "sekce": "section", "stav": "state", "stazeno": "withdrawn"}
FILTERS = {"section": "section", "state": "state", "withdrawn": "withdrawn"}
CODE = "#"
LAYOUTS = {
    "": (("#", CODE), ("fact", "fact"), ("numbers", "numbers"), ("check / script", "check")),
    "O": (("our facts", "fact"), ("state", "state"), ("who", "who")),
    "P": (("#", CODE), ("observation", "fact"), ("who", "who"), ("note", "note")),
    "N": (("#", CODE), ("what was claimed", "fact"), ("why it fails", "why")),
}


def depends(args: dict) -> list[Path]:
    check_arguments(english_arguments(args, LEGACY_ARGUMENTS), ARGUMENTS)
    return [FACTS]


def render(args: dict, data: dict[Path, str]) -> str:
    args = english_arguments(args, LEGACY_ARGUMENTS)
    rows = select_rows(load_facts(data), "code", args, "codes", FILTERS, FACTS)
    tables: list[list[str]] = []
    layout = None
    for row in rows:
        if layout_of(row) is not layout:
            layout = layout_of(row)
            tables.append(["| " + " | ".join(title for title, _ in layout) + " |", "|" + "---|" * len(layout)])
        tables[-1].append("| " + " | ".join(row_cells(row, layout)) + " |")

    return "\n\n".join("\n".join(table) for table in tables) + "\n"


def layout_of(row: dict) -> tuple:
    return LAYOUTS.get(row.get("section", ""), LAYOUTS[""])


def row_cells(row: dict, layout: tuple) -> list[str]:
    cells = []
    for _, field in layout:
        if field == CODE:
            cells.append(f"{row['code']} {row['state']}" if row.get("state") else row["code"])
            continue

        text = rooted_links(cell(row.get(field, "")), FACTS_PAGE)
        if field == "fact" and row.get("link"):
            text += f" ([link]({rooted(row['link'], FACTS_PAGE)}))"
        cells.append(text)

    return cells
