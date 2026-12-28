"""
{fakta}, view `tabulka`: rows of docs/fakta/fakta.toml as the tables of FACTS.md. Most sections have four columns
(code and state, claim, numbers, check); O, P and N have their own (`LAYOUTS`). Rows that follow each other with
the same columns make one table. Arguments: `kody` (list, in this order), or the filters `sekce`, `stav`, `stazeno`.
"""

from __future__ import annotations

from pathlib import Path

from tools.site.directives.rows import cell
from tools.site.directives.rows import load
from tools.site.directives.rows import FACTS
from tools.site.directives.rows import rooted
from tools.site.directives.rows import FACTS_PAGE
from tools.site.directives.rows import select_rows
from tools.site.directives.rows import rooted_links
from tools.site.directives.rows import check_arguments

ARGUMENTS = {"kody", "sekce", "stav", "stazeno"}
FILTERS = {"sekce": "sekce", "stav": "stav", "stazeno": "stazeno"}
CODE = "#"
LAYOUTS = {
    "": (("#", CODE), ("fact", "fakt"), ("numbers", "cisla"), ("check / script", "kontrola")),
    "O": (("our facts", "fakt"), ("state", "stav"), ("who", "kdo")),
    "P": (("#", CODE), ("observation", "fakt"), ("who", "kdo"), ("note", "pozn")),
    "N": (("#", CODE), ("what was claimed", "fakt"), ("why it fails", "proc")),
}


def depends(args: dict) -> list[Path]:
    check_arguments(args, ARGUMENTS)
    return [FACTS]


def render(args: dict, data: dict[Path, str]) -> str:
    rows = select_rows(load(data, FACTS, "fakt"), "kod", args, "kody", FILTERS, FACTS)
    tables: list[list[str]] = []
    layout = None
    for row in rows:
        if layout_of(row) is not layout:
            layout = layout_of(row)
            tables.append(["| " + " | ".join(title for title, _ in layout) + " |", "|" + "---|" * len(layout)])
        tables[-1].append("| " + " | ".join(row_cells(row, layout)) + " |")

    return "\n\n".join("\n".join(table) for table in tables) + "\n"


def layout_of(row: dict) -> tuple:
    return LAYOUTS.get(row.get("sekce", ""), LAYOUTS[""])


def row_cells(row: dict, layout: tuple) -> list[str]:
    cells = []
    for _, field in layout:
        if field == CODE:
            cells.append(f"{row['kod']} {row['stav']}" if row.get("stav") else row["kod"])
            continue

        text = rooted_links(cell(row.get(field, "")), FACTS_PAGE)
        if field == "fakt" and row.get("odkaz"):
            text += f" ([odkaz]({rooted(row['odkaz'], FACTS_PAGE)}))"
        cells.append(text)

    return cells
