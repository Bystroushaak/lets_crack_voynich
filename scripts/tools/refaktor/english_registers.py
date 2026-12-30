"""
Rewrite the Czech table names, keys and theory values of docs/fakta/fakta.toml and docs/teorie/teorie.toml to English
(tools.refaktor.register_keys).

Only three kinds of line change: the table line (`[[fakt]]`, `[[teorie]]`), the key at the start of a line, and the
value of a theory's `stav` / `kdo` when it is in the map. Comments and every other value stay byte for byte. The
rewritten file must parse with tomllib to exactly the old rows renamed on load (same rows, same keys in the same
order, same values), else nothing is written.

Run from the project root:
    PYTHONPATH=scripts python3 -m tools.refaktor.english_registers [--dry-run]
"""

from __future__ import annotations

import re
import sys
import json
import logging
import tomllib
import argparse
from pathlib import Path
from dataclasses import field
from collections import Counter
from dataclasses import dataclass
from collections.abc import Callable

from tools.refaktor.register_keys import FACT_KEYS
from tools.refaktor.register_keys import FACT_TABLE
from tools.refaktor.register_keys import THEORY_KEYS
from tools.refaktor.register_keys import THEORY_TABLE
from tools.refaktor.register_keys import LEGACY_TABLES
from tools.refaktor.register_keys import THEORY_VALUES
from tools.refaktor.register_keys import english_facts
from tools.refaktor.register_keys import english_theories

log = logging.getLogger("english_registers")

ROOT = Path(__file__).resolve().parents[3]
TABLE_LINE = re.compile(r"^\[\[(?P<table>[A-Za-z_]+)\]\]\s*$")
KEY_LINE = re.compile(r"^(?P<key>[A-Za-z_][A-Za-z0-9_]*)(?P<rest>\s*=\s*)(?P<value>.*)$")


@dataclass
class Register:
    path: str
    table: str
    keys: dict
    values: dict
    english: Callable[[dict, str], list[dict]]


REGISTERS = (
    Register("docs/fakta/fakta.toml", FACT_TABLE, FACT_KEYS, {}, english_facts),
    Register("docs/teorie/teorie.toml", THEORY_TABLE, THEORY_KEYS, THEORY_VALUES, english_theories),
)


@dataclass
class Tally:
    tables: int = 0
    keys: Counter = field(default_factory=Counter)
    values: Counter = field(default_factory=Counter)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true", help="count, write nothing")
    arguments = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    for register in REGISTERS:
        path = ROOT / register.path
        text = path.read_text(encoding="utf-8")
        tally = Tally()
        rewritten = rewrite_register(text, register, tally)
        if rewritten != text and not arguments.dry_run:
            path.write_text(rewritten, encoding="utf-8")

        log.info(
            "%s: tables renamed %d, keys %s, values %s",
            register.path,
            tally.tables,
            dict(tally.keys),
            dict(tally.values),
        )


def rewrite_register(text: str, register: Register, tally: Tally) -> str:
    """
    The register with its table, keys and listed values renamed; everything else untouched.

    Raises:
        ValueError: When the rewritten text does not parse back to the old rows renamed on load.
    """
    legacy = next(old for old, new in LEGACY_TABLES.items() if new == register.table)
    lines = []
    for line in text.split("\n"):
        table = TABLE_LINE.match(line)
        if table and table.group("table") == legacy:
            tally.tables += 1
            lines.append(f"[[{register.table}]]")
            continue

        entry = KEY_LINE.match(line)
        if entry is None:
            lines.append(line)
            continue

        key = entry.group("key")
        english = register.keys.get(key, key)
        if english != key:
            tally.keys[f"{key} -> {english}"] += 1
        value = rewrite_value(entry.group("value"), register.values.get(english, {}), tally)
        lines.append(f"{english}{entry.group('rest')}{value}")

    rewritten = "\n".join(lines)
    check_round_trip(text, rewritten, register)
    return rewritten


def rewrite_value(value: str, names: dict, tally: Tally) -> str:
    if not names:
        return value

    old = tomllib.loads(f"v = {value}")["v"]
    if old not in names:
        return value

    tally.values[f"{old} -> {names[old]}"] += 1
    return json.dumps(names[old], ensure_ascii=False)


def check_round_trip(old_text: str, new_text: str, register: Register) -> None:
    expected = register.english(tomllib.loads(old_text), register.path)
    parsed = tomllib.loads(new_text)
    got = parsed.get(register.table, [])
    if list(parsed) != [register.table] or got != expected or [list(r) for r in got] != [list(r) for r in expected]:
        raise ValueError(f"{register.path}: the rewritten register does not parse back to the old one")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        log.error("%s", error)
        sys.exit(1)
