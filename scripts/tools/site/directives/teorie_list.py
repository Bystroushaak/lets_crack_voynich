"""
{teorie}, view `seznam`: rows of docs/teorie/teorie.toml as a list, one theory per item: its name, whose it is, the
theory, the verdict and the FACTS codes. Arguments as the table.
"""

from __future__ import annotations

from pathlib import Path

from tools.site.directives.rows import cell
from tools.site.directives.rows import THEORIES
from tools.site.directives.teorie import ARGUMENTS
from tools.site.directives.rows import check_arguments
from tools.site.directives.rows import english_arguments
from tools.site.directives.teorie import chosen_theories
from tools.site.directives.teorie import LEGACY_ARGUMENTS

WHOSE = {"both": "RemoteFox and the agents", "agent": "an agent", "RemoteFox": "RemoteFox"}


def depends(args: dict) -> list[Path]:
    check_arguments(english_arguments(args, LEGACY_ARGUMENTS), ARGUMENTS)
    return [THEORIES]


def render(args: dict, data: dict[Path, str]) -> str:
    lines = []
    for theory in chosen_theories(args, data):
        whose = WHOSE.get(theory["who"], theory["who"])
        parts = [f"- **`{theory['id']}`** ({whose}) {cell(theory['text'])}"]
        if theory.get("verdict"):
            parts.append(f"*Verdict:* {cell(theory['verdict'])}")
        facts = theory.get("facts")
        if facts:
            parts.append("*Facts:* " + (", ".join(facts) if isinstance(facts, list) else cell(facts)))
        lines.append(" ".join(parts))

    return "\n".join(lines) + "\n"
