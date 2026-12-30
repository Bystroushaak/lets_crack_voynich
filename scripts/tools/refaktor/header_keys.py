"""
English keys of the toml header of a README of data/results/ and the Czech keys and verdict words they replaced.

The headers were rewritten to English on 29 Dec 2026 and their side keys on 30 Dec (tools.refaktor.english_headers). Until every writer and every
branch carries the English keys, a header read with a Czech key is renamed on load and logged, never refused.
"""

from __future__ import annotations

import logging

log = logging.getLogger("header_keys")

ENGLISH_KEYS = {
    "datum": "date",
    "jmeno": "name",
    "rodina": "family",
    "co": "what",
    "otazka": "question",
    "mira": "measure",
    "nula": "null",
    "kontrola": "control",
    "skript": "script",
    "verdikt": "verdict",
    "vysledek": "result",
    "fakta": "facts",
    "skripty": "scripts",
    "soubory": "files",
    "data_v_gitu": "data_in_git",
    "vyplneno": "filled",
    "datum_zdroj": "date_source",
    "zdroj_vysledku": "result_source",
    "zdroj": "source",
    "listy": "runs",
    "kod": "code",
    "teorie": "theory",
    "vstup": "input",
    "vystup": "output",
    "nuly": "nulls",
    "metriky": "metrics",
    "prah": "threshold",
    "prepis": "transcription",
    "meze": "limits",
    "poznamka": "note",
}
LEGACY_VERDICTS = {
    "platí": "holds",
    "ne": "no",
    "slabé": "weak",
    "zčásti": "partly",
    "nerozhodnuto": "undecided",
    "staženo": "withdrawn",
}
VERDICT_SEPARATOR = " / "


def english_header(header: dict, source: str) -> dict:
    """
    The header with its Czech keys renamed, in the family table too, and a Czech verdict word translated.

    Args:
        header: The parsed toml header.
        source: Where it was read from, for the warning.

    Returns:
        A new dict in the same key order.

    Raises:
        ValueError: When a table holds a Czech key next to its English one.
    """
    renamed = rename_keys(header, source)
    if renamed != header:
        log.warning("Czech header key in %s", source)

    return renamed


def rename_keys(table: dict, source: str) -> dict:
    renamed = {}
    for key, value in table.items():
        english = ENGLISH_KEYS.get(key, key)
        if english in renamed:
            raise ValueError(f"{source}: header has both {key!r} and {english!r}")

        if isinstance(value, dict):
            value = rename_keys(value, source)
        elif english == "verdict" and isinstance(value, str):
            value = english_verdict(value) or value
        renamed[english] = value

    return renamed


def english_verdict(verdict: str) -> str | None:
    """The verdict with every Czech word translated; None when it has none or a part is not in LEGACY_VERDICTS."""
    parts = verdict.split(VERDICT_SEPARATOR)
    if not any(part in LEGACY_VERDICTS for part in parts):
        return None
    if not all(part in LEGACY_VERDICTS or part in LEGACY_VERDICTS.values() for part in parts):
        return None

    return VERDICT_SEPARATOR.join(LEGACY_VERDICTS.get(part, part) for part in parts)
