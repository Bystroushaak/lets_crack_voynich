"""
What the renderers of directives share: checking their arguments, choosing rows of the registers in TOML, and
cells of markdown tables. Not a renderer itself, so it belongs to the version of the code of the whole site.
"""

from __future__ import annotations

import re
import logging
import tomllib
import posixpath
from pathlib import Path
from urllib.parse import unquote
from collections.abc import Callable

from tools.site import config
from tools.site.paths import URL_SCHEME
from tools.refaktor.register_keys import english_facts
from tools.refaktor.register_keys import english_theories

log = logging.getLogger("rows")

FACTS = Path(config.FACTS_REGISTER)
FACTS_PAGE = config.FACTS_SOURCE
TASKS = Path("docs/todo/todo.toml")
THEORIES = Path("docs/teorie/teorie.toml")
LINK_TARGET = re.compile(r"(\]\()([^)\s]+)")


def check_arguments(args: dict, allowed: set[str]) -> None:
    """
    Fail on an argument the renderer does not know; the framework's own arguments start with an underscore.
    """
    unknown = sorted(name for name in args if name not in allowed and not name.startswith("_"))
    if unknown:
        raise ValueError(
            f"unknown arguments of a directive: {', '.join(unknown)} (known: {', '.join(sorted(allowed))})"
        )


def english_arguments(
    args: dict, legacy: dict[str, str], translate: Callable[[str, object], object] | None = None
) -> dict:
    """
    The arguments with their old Czech names renamed, logged and accepted until every page carries the new ones;
    `translate(name, value)` turns an old value of a renamed or new argument into the new one.

    Raises:
        ValueError: An argument is given under both its old and its new name.
    """
    renamed = {}
    given = {}
    for name, value in args.items():
        english = legacy.get(name, name)
        if english in renamed:
            raise ValueError(f"a directive has both {given[english]!r} and {name!r}")

        if english != name:
            log.warning("Czech directive argument %r, use %r", name, english)
        renamed[english] = translate(english, value) if translate else value
        given[english] = name

    return renamed


def select_rows(
    rows: list[dict], key: str, args: dict, wanted: str, filters: dict[str, str], register: Path
) -> list[dict]:
    """
    Rows named by `args[wanted]` in the order given, every one of which must exist; otherwise the rows whose fields
    match every filter given (`filters` maps an argument to its field; a list matches any of its values).

    Raises:
        ValueError: A named row does not exist, or the filters choose nothing.
    """
    if wanted in args:
        by_key = {row[key]: row for row in rows}
        names = as_list(args[wanted])
        missing = [name for name in names if name not in by_key]
        if missing:
            raise ValueError(f"no {key} {', '.join(missing)} in {register.as_posix()}")

        return [by_key[name] for name in names]

    chosen = [
        row
        for row in rows
        if all(
            row.get(field, default_of(args[argument])) in as_list(args[argument])
            for argument, field in filters.items()
            if argument in args
        )
    ]
    if not chosen:
        raise ValueError(f"the filter {args} chooses no row of {register.as_posix()}")

    return chosen


def default_of(value: object) -> object:
    """A missing field of a row compares as False for a boolean filter and as nothing otherwise."""
    return False if isinstance(value, bool) else None


def as_list(value: object) -> list:
    return list(value) if isinstance(value, list) else [value]


def load(data: dict[Path, str], register: Path, table: str) -> list[dict]:
    return tomllib.loads(data[register])[table]


def load_facts(data: dict[Path, str]) -> list[dict]:
    return english_facts(tomllib.loads(data[FACTS]), FACTS.as_posix())


def load_theories(data: dict[Path, str]) -> list[dict]:
    return english_theories(tomllib.loads(data[THEORIES]), THEORIES.as_posix())


def cell(text: object) -> str:
    return " ".join(str(text).split()).replace("|", "\\|")


def rooted(target: str, page: str) -> str:
    """
    A link written in `page` as it has to be written elsewhere: from the project root, the way the site resolves it
    (from the root first, then relative to the page). Links that lead nowhere are left for the build to report.
    """
    if URL_SCHEME.match(target):
        return target

    if target.startswith("#"):
        return page + target

    path, hash_mark, fragment = target.partition("#")
    cleaned = unquote(path)
    if (config.ROOT / posixpath.normpath(cleaned)).exists():
        return target

    from_page = posixpath.normpath(posixpath.join(posixpath.dirname(page), cleaned))
    if (config.ROOT / from_page).exists():
        return from_page + hash_mark + fragment

    return target


def rooted_links(text: str, page: str) -> str:
    return LINK_TARGET.sub(lambda found: found.group(1) + rooted(found.group(2), page), text)
