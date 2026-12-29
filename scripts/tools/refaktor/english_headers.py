"""
Rewrite the Czech keys of the toml headers of data/results/**/README.md to English (tools.refaktor.header_keys).

Only the lines of the first ```toml block change: a key at the start of a line, the table [rodina] and the value of
the verdict when it is a Czech verdict word (compound verdicts only when every part is in the map). Every rewritten
block must parse with tomllib to exactly the old header with the keys renamed (same number of keys, same values, same
order), else nothing is written. Keys outside the map are left and counted.

Run from the project root:
    PYTHONPATH=scripts python3 -m tools.refaktor.english_headers [--dry-run]
"""

from __future__ import annotations

import re
import sys
import json
import logging
import tomllib
import argparse
from pathlib import Path
from collections import Counter
from dataclasses import field
from dataclasses import dataclass

from tools.refaktor.header_keys import rename_keys
from tools.refaktor.header_keys import ENGLISH_KEYS
from tools.refaktor.header_keys import english_verdict

log = logging.getLogger("english_headers")

ROOT = Path(__file__).resolve().parents[3]
RESULTS = ROOT / "data/results"
BLOCK = re.compile(r"```toml\n(.*?)```", re.DOTALL)
KEY_LINE = re.compile(r"^(?P<key>[A-Za-z_][A-Za-z0-9_]*)(?P<rest>\s*=\s*)(?P<value>.*)$")
TABLE_LINE = re.compile(r"^\[(?P<key>[A-Za-z_][A-Za-z0-9_]*)\]\s*$")
VERDICT_KEYS = ("verdikt", "verdict")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true", help="count, write nothing")
    arguments = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    tally = Tally()
    for readme in sorted(RESULTS.rglob("README.md")):
        text = readme.read_text(encoding="utf-8")
        rewritten = rewrite_readme(text, str(readme.relative_to(ROOT)), tally)
        if rewritten != text and not arguments.dry_run:
            readme.write_text(rewritten, encoding="utf-8")

    log.info("README rewritten: %d, without a toml block: %d", tally.rewritten, tally.without_block)
    log.info(
        "verdicts translated: %d, Czech verdicts left: %d %s",
        tally.translated,
        sum(tally.left.values()),
        dict(tally.left),
    )
    log.info("keys outside the map: %s", dict(tally.unknown_keys))


@dataclass
class Tally:
    rewritten: int = 0
    without_block: int = 0
    translated: int = 0
    left: Counter = field(default_factory=Counter)
    unknown_keys: Counter = field(default_factory=Counter)


def rewrite_readme(text: str, source: str, tally: Tally) -> str:
    """
    The README with its header block rewritten; the rest of the text untouched.

    Raises:
        ValueError: When the rewritten block does not parse back to the renamed old header.
    """
    match = BLOCK.search(text)
    if match is None:
        tally.without_block += 1
        return text

    old_block = match.group(1)
    new_block = rewrite_block(old_block, tally)
    expected = rename_keys(tomllib.loads(old_block), source)
    got = tomllib.loads(new_block)
    if got != expected or list(got) != list(expected) or count_keys(got) != count_keys(tomllib.loads(old_block)):
        raise ValueError(f"{source}: the rewritten header does not parse back to the old one")
    if new_block == old_block:
        return text

    tally.rewritten += 1
    return text[: match.start(1)] + new_block + text[match.end(1) :]


def rewrite_block(block: str, tally: Tally) -> str:
    lines = []
    for line in block.split("\n"):
        table = TABLE_LINE.match(line)
        if table:
            key = table.group("key")
            lines.append(f"[{ENGLISH_KEYS.get(key, key)}]")
            continue

        entry = KEY_LINE.match(line)
        if entry is None:
            lines.append(line)
            continue

        key = entry.group("key")
        value = entry.group("value")
        if key in VERDICT_KEYS:
            value = rewrite_verdict(value, tally)
        if key not in ENGLISH_KEYS and key not in ENGLISH_KEYS.values():
            tally.unknown_keys[key] += 1
        lines.append(f"{ENGLISH_KEYS.get(key, key)}{entry.group('rest')}{value}")

    return "\n".join(lines)


def rewrite_verdict(value: str, tally: Tally) -> str:
    """The toml string of the verdict translated when every part of it is a known verdict word."""
    verdict = tomllib.loads(f"v = {value}")["v"]
    if not isinstance(verdict, str):
        return value

    english = english_verdict(verdict)
    if english is not None:
        tally.translated += 1
        return json.dumps(english, ensure_ascii=False)
    if re.search(r"[áčďéěíňóřšťúůýž]", verdict):
        tally.left[verdict] += 1
    return value


def count_keys(header: dict) -> int:
    return sum(1 + (count_keys(value) if isinstance(value, dict) else 0) for value in header.values())


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        log.error("%s", error)
        sys.exit(1)
