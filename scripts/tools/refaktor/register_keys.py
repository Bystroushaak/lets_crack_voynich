"""
English names of the tables, keys and theory values of docs/fakta/fakta.toml and docs/teorie/teorie.toml, and the
Czech names they replaced.

The registers were rewritten to English on 30 Dec 2026 (tools.refaktor.english_registers). Until every writer and
every branch carries the English names, a register read with a Czech name is renamed on load and logged, never
refused.
"""

from __future__ import annotations

import logging
import tomllib
from pathlib import Path

log = logging.getLogger("register_keys")

FACT_TABLE = "fact"
THEORY_TABLE = "theory"
LEGACY_TABLES = {"fakt": FACT_TABLE, "teorie": THEORY_TABLE}
FACT_KEYS = {
    "kod": "code",
    "stav": "state",
    "sekce": "section",
    "fakt": "fact",
    "cisla": "numbers",
    "kontrola": "check",
    "veta": "sentence",
    "pozn": "note",
    "kdo": "who",
    "stazeno": "withdrawn",
    "proc": "why",
    "odkaz": "link",
}
THEORY_KEYS = {
    "kdo": "who",
    "stav": "state",
    "verdikt": "verdict",
    "fakta": "facts",
    "osa": "axis",
    "poznamka": "note",
}
THEORY_VALUES = {
    "state": {
        "nezkouseno": "untested",
        "zkouseno": "tested",
        "zkouseno_blbe": "tested_badly",
        "bezi": "running",
    },
    "who": {"oba": "both", "remotefox": "RemoteFox"},
}


def load_facts(path: Path) -> list[dict]:
    return english_facts(tomllib.loads(path.read_text(encoding="utf-8")), str(path))


def load_theories(path: Path) -> list[dict]:
    return english_theories(tomllib.loads(path.read_text(encoding="utf-8")), str(path))


def english_facts(register: dict, source: str) -> list[dict]:
    """
    The rows of a parsed fakta.toml with English keys, read from `[[fact]]` or the old `[[fakt]]`.

    Raises:
        ValueError: When the register holds both table names, or a row a Czech key next to its English one.
    """
    return english_rows(register, FACT_TABLE, FACT_KEYS, {}, source)


def english_theories(register: dict, source: str) -> list[dict]:
    """
    The rows of a parsed teorie.toml with English keys and English values of `state` and `who`.

    Raises:
        ValueError: When the register holds both table names, or a row a Czech key next to its English one.
    """
    return english_rows(register, THEORY_TABLE, THEORY_KEYS, THEORY_VALUES, source)


def english_theory_value(field: str, value: object) -> object:
    """An old value of a theory's `state` or `who` in English; anything else as it is."""
    if isinstance(value, list):
        return [english_theory_value(field, item) for item in value]

    return THEORY_VALUES.get(field, {}).get(value, value)


def english_rows(register: dict, table: str, keys: dict, values: dict, source: str) -> list[dict]:
    legacy = next(old for old, new in LEGACY_TABLES.items() if new == table)
    if legacy in register and table in register:
        raise ValueError(f"{source}: register has both [[{legacy}]] and [[{table}]]")

    czech = legacy in register
    rows = []
    for row in register.get(table, register.get(legacy, [])):
        renamed = {}
        given = {}
        for key, value in row.items():
            english = keys.get(key, key)
            if english in renamed:
                raise ValueError(f"{source}: a row has both {given[english]!r} and {key!r}")

            translated = values.get(english, {}).get(value, value) if isinstance(value, str) else value
            czech = czech or english != key or translated != value
            renamed[english] = translated
            given[english] = key
        rows.append(renamed)

    if czech:
        log.warning("Czech register key in %s", source)
    return rows
