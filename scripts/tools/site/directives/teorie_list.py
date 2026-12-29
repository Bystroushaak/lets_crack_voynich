"""
{teorie}, view `seznam`: rows of docs/teorie/teorie.toml as a list, one theory per item: its name, whose it is, the
theory, the verdict and the FACTS codes. Arguments as the table.
"""

from __future__ import annotations

from pathlib import Path

from tools.site.directives.rows import cell
from tools.site.directives.rows import load
from tools.site.directives.rows import THEORIES
from tools.site.directives.rows import select_rows
from tools.site.directives.rows import check_arguments
from tools.site.directives.teorie import FILTERS
from tools.site.directives.teorie import ARGUMENTS

WHOSE = {"oba": "RemoteFox and the agents", "agent": "an agent", "remotefox": "RemoteFox"}


def depends(args: dict) -> list[Path]:
    check_arguments(args, ARGUMENTS)
    return [THEORIES]


def render(args: dict, data: dict[Path, str]) -> str:
    lines = []
    for theory in select_rows(load(data, THEORIES, "teorie"), "id", args, "id", FILTERS, THEORIES):
        whose = WHOSE.get(theory["kdo"].lower(), theory["kdo"])
        parts = [f"- **`{theory['id']}`** ({whose}) {cell(theory['text'])}"]
        if theory.get("verdikt"):
            parts.append(f"*Verdict:* {cell(theory['verdikt'])}")
        facts = theory.get("fakta")
        if facts:
            parts.append("*Facts:* " + (", ".join(facts) if isinstance(facts, list) else cell(facts)))
        lines.append(" ".join(parts))

    return "\n".join(lines) + "\n"
