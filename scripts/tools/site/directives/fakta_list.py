"""
{fakta}, view `seznam`: rows of docs/fakta/fakta.toml as a list, one claim per line. Arguments as the table.
"""

from __future__ import annotations

from pathlib import Path

from tools.site.directives.rows import cell
from tools.site.directives.rows import FACTS
from tools.site.directives.fakta import FILTERS
from tools.site.directives.rows import FACTS_PAGE
from tools.site.directives.rows import load_facts
from tools.site.directives.fakta import ARGUMENTS
from tools.site.directives.rows import select_rows
from tools.site.directives.rows import rooted_links
from tools.site.directives.rows import check_arguments
from tools.site.directives.rows import english_arguments
from tools.site.directives.fakta import LEGACY_ARGUMENTS


def depends(args: dict) -> list[Path]:
    check_arguments(english_arguments(args, LEGACY_ARGUMENTS), ARGUMENTS)
    return [FACTS]


def render(args: dict, data: dict[Path, str]) -> str:
    args = english_arguments(args, LEGACY_ARGUMENTS)
    rows = select_rows(load_facts(data), "code", args, "codes", FILTERS, FACTS)
    lines = []
    for row in rows:
        state = f" {row['state']}" if row.get("state") else ""
        numbers = f" ({cell(row['numbers'])})" if row.get("numbers") else ""
        lines.append(f"- **FAKTA {row['code']}**{state} {rooted_links(cell(row['fact']), FACTS_PAGE)}{numbers}")

    return "\n".join(lines) + "\n"
