"""
{teorie}, view `tabulka`: rows of docs/teorie/teorie.toml as a table of theory, whose it is, state, verdict and FAKTA
codes. Arguments: `id` (one or a list, in this order), or the filters `state`, `who`; the old Czech names and
values (`LEGACY_ARGUMENTS`, tools.refaktor.register_keys) are still accepted with a warning.
"""

from __future__ import annotations

from pathlib import Path

from tools.site.directives.rows import cell
from tools.site.directives.rows import THEORIES
from tools.site.directives.rows import select_rows
from tools.site.directives.rows import load_theories
from tools.site.directives.rows import check_arguments
from tools.site.directives.rows import english_arguments
from tools.refaktor.register_keys import english_theory_value

ARGUMENTS = {"id", "state", "who"}
LEGACY_ARGUMENTS = {"stav": "state", "kdo": "who"}
FILTERS = {"state": "state", "who": "who"}


def depends(args: dict) -> list[Path]:
    check_arguments(english_arguments(args, LEGACY_ARGUMENTS), ARGUMENTS)
    return [THEORIES]


def render(args: dict, data: dict[Path, str]) -> str:
    lines = ["| theory | who | state | verdict | FAKTA |", "|---|---|---|---|---|"]
    for theory in chosen_theories(args, data):
        lines.append(
            f"| `{theory['id']}` | {theory['who']} | {theory['state']} | {cell(theory.get('verdict', ''))} "
            f"| {cell(theory.get('facts', ''))} |"
        )

    return "\n".join(lines) + "\n"


def chosen_theories(args: dict, data: dict[Path, str]) -> list[dict]:
    args = english_arguments(args, LEGACY_ARGUMENTS, english_theory_value)
    return select_rows(load_theories(data), "id", args, "id", FILTERS, THEORIES)
