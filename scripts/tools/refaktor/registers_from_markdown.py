"""
One-shot: fill docs/fakta/fakta.toml and docs/todo/todo.toml from docs/FACTS.md and TODO.md word for word, so that
the {fakta} and {todo} directives can render the pages back. The markdown is the source here: every cell of a fact
row and the whole text of a task go to the register as they stand (links, formatting), nothing is reworded.

FAKTA: every row of the tables of sections A-I (code and state, claim, numbers, check), O (our facts, state, who),
P (code, observation, who, note) and N (code, what was claimed, why it does not hold) overwrites the `[[fact]]` of
the same code, in the order of the page; `link` goes (the link stands in the cell). TODO: every item overwrites the
`[[ukol]]` of the same name; `co` is the text after the bold name up to the last " · <date>: ", which gives `pohled`
and `stav`; an item without it gets neither (the "Pohled" line of its section says it). A numbered item keeps its
number (`cislo`), a paragraph that stands inside a section before an item goes to that item (`uvod`).

`fill` prints what changed per field, codes and names only in the markdown or only in the register, and fails on
a row it cannot read. `switch` (after `fill`) replaces every table of facts and every run of items of a section by
the directive that renders it; the prose around stays.

Run from the project root: PYTHONPATH=scripts python3 -m tools.refaktor.registers_from_markdown fill | switch
"""

from __future__ import annotations

import re
import json
import tomllib
import argparse
from pathlib import Path
from collections import Counter

from tools.refaktor.register_keys import FACT_TABLE
from tools.refaktor.register_keys import load_facts

ROOT = Path(__file__).resolve().parents[3]
FACTS_PAGE = ROOT / "docs" / "FACTS.md"
FACTS = ROOT / "docs" / "fakta" / "fakta.toml"
TASKS_PAGE = ROOT / "TODO.md"
TASKS = ROOT / "docs" / "todo" / "todo.toml"

SECTION = re.compile(r"^## ([A-Z])\. ")
CODE_AND_STATE = re.compile(r"^([A-P]\d{1,3})(?: (.+))?$")
LEADING_CODES = re.compile(r"^((?:[A-P]\d{1,3}(?:–[A-P]\d{1,3})?(?:, )?)+)")
LINK_TARGET = re.compile(r"\]\(([^)\s]+)\)")
COLUMNS = {
    "standard": ("code", "fact", "numbers", "check"),
    "O": ("fact", "state", "who"),
    "P": ("code", "fact", "who", "note"),
    "N": ("code", "fact", "why"),
}
HEADERS = {
    "standard": ["#", "fakt", "čísla", "kontrola / skript"],
    "O": ["naše fakta", "stav", "kdo"],
    "P": ["#", "pozorování", "kdo", "pozn."],
    "N": ["#", "co se tvrdilo", "proč neplatí"],
}
# Cells holding a bare `|` that markdown takes for a border: (code, first cell, last cell) to join back.
UNESCAPED_BARS = {"I119": (2, 4), "I223": (1, 4)}
O_EXTRA_CODE = "O/L (zkratka)"
FACT_FIELDS = ("code", "state", "section", "withdrawn", "fact", "numbers", "check", "who", "note", "why")
FACTS_HEADER = """\
# fakta.toml: registry of the rows of the FAKTA tables, source of truth. docs/FACTS.md carries the introduction, the prose and the {fakta} directives
# that render the tables from this file; it is written by hand only here.
# Fields: code, state (✔ ⚠ ✖ and other marks; missing when the row has none), section (section letter), withdrawn = true
# (section N), fact, numbers, check (check / script). Cell content verbatim in markdown, links relative
# to docs/FACTS.md. Sections with other columns: O (fact = our facts, state, who), P (fact = observation, who,
# note), N (fact = what was claimed, why = why it does not hold). Row order = order on the page.
"""

PRIORITY = re.compile(r"^(P[0-2]) · ")
TASK = re.compile(r"^(- |(\d+)\. )\*\*(.+?)\*\*(.*)$")
STATE = re.compile(r" · (\d{1,2}\. \d{1,2}\.): ")
TASK_FIELDS = ("id", "priorita", "oddil", "cislo", "nazev", "remotefox", "uvod", "co", "pohled", "stav", "fakta")
TASKS_HEADER = """\
# todo.toml: rejstřík položek TODO, zdroj pravdy. TODO.md nese úvod, prózu oddílů a direktivy {todo}, které
# z tohohle souboru vykreslí seznamy; ručně se píše jen sem.
# Pole: id (stabilní), priorita (P0/P1/P2; chybí-li, vynecháno), oddil (nadpis oddílu bez závorky), cislo (číslo
# položky číslovaného seznamu), nazev (tučný název doslova, bez předpony priority), remotefox = true (oddíl
# „Od RemoteFoxe“ nebo jeho slova s datem v položce), uvod (odstavec, který na stránce stojí před položkou),
# co (text za tučným názvem doslova), pohled a stav (konec položky „ · <pohled>: <stav>“; chybí-li, platí řádek
# „Pohled …“ oddílu), fakta (kódy FAKTA zmíněné v položce). Pořadí položek = pořadí na stránce.
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("command", choices=("fill", "switch"))
    if parser.parse_args().command == "fill":
        fill_facts()
        print()
        fill_tasks()
        return

    switch_facts()
    switch_tasks()


def switch_facts() -> None:
    lines = []
    section = ""
    in_table = False
    for line in FACTS_PAGE.read_text(encoding="utf-8").split("\n"):
        found = SECTION.match(line)
        if found:
            section = found.group(1)
        if not line.startswith("|") or layout_of(section) is None:
            in_table = False
            lines.append(line)
            continue

        if not in_table:
            in_table = True
            argument = "stazeno = true" if section == "N" else f"sekce = {json.dumps(section)}"
            lines += ["```{fakta}", argument, "```"]

    FACTS_PAGE.write_text("\n".join(lines), encoding="utf-8")


def switch_tasks() -> None:
    lines = []
    section = ""
    in_tasks = False
    for line in TASKS_PAGE.read_text(encoding="utf-8").split("\n"):
        if line.startswith("#"):
            section = re.sub(r" \(.*$", "", line.lstrip("#").strip())
            if in_tasks:
                lines.append("")
            in_tasks = False
        elif TASK.match(line) and not in_tasks:
            in_tasks = True
            lines += ["```{todo}", f"oddil = {json.dumps(section, ensure_ascii=False)}", "```"]
        if not in_tasks:
            lines.append(line)

    TASKS_PAGE.write_text("\n".join(lines).rstrip("\n") + "\n", encoding="utf-8")


def fill_facts() -> None:
    register = load_facts(FACTS)
    by_code = {row["code"]: row for row in register}
    written = read_fact_rows(by_code)

    changed: Counter = Counter()
    dropped_links = []
    rows = []
    for code, fields, row_text in written:
        old = by_code.get(code, {})
        new = {key: value for key, value in old.items() if key not in ("link", "numbers", "check", "state")}
        new.update(fields)
        for key in FACT_FIELDS:
            if old.get(key) != new.get(key):
                changed[key] += 1
        if old.get("link") and f"]({old['link']}" not in row_text:
            dropped_links.append(f"{code}: {old['link']}")
        rows.append({key: new[key] for key in FACT_FIELDS if key in new})

    codes = [code for code, _, _ in written]
    only_toml = [code for code in by_code if code not in codes]
    print("== docs/FACTS.md -> docs/fakta/fakta.toml")
    print(f"rows on the page: {len(written)}, in the register before: {len(register)}")
    print(f"codes repeated on the page: {sorted(code for code, count in Counter(codes).items() if count > 1)}")
    print(f"codes only on the page (added): {[code for code in codes if code not in by_code]}")
    print(f"codes only in the register (kept at the end): {only_toml}")
    print("fields changed: " + ", ".join(f"{key} {changed[key]}" for key in FACT_FIELDS if changed[key]))
    print(f"`link` removed from {sum(1 for row in register if 'link' in row)} rows; its target not on the page row:")
    print("\n".join(f"   {line}" for line in dropped_links) or "   none")

    rows += [{key: by_code[code][key] for key in FACT_FIELDS if key in by_code[code]} for code in only_toml]
    FACTS.write_text(FACTS_HEADER + "".join(as_toml(FACT_TABLE, row) for row in rows), encoding="utf-8")


def read_fact_rows(by_code: dict[str, dict]) -> list[tuple[str, dict, str]]:
    """
    Returns:
        (code, fields, the row as written) for every row of a table of facts, in the order of the page.

    Raises:
        ValueError: A table of a section of facts has other columns, or a row other cells, than expected.
    """
    rows = []
    section = ""
    header: list[str] | None = None
    for number, line in enumerate(FACTS_PAGE.read_text(encoding="utf-8").splitlines(), 1):
        found = SECTION.match(line)
        if found:
            section = found.group(1)
        if not line.startswith("|"):
            header = None
            continue

        layout = layout_of(section)
        if layout is None:
            continue

        cells = split_cells(line)
        if header is None:
            header = cells
            if header != HEADERS[layout]:
                raise ValueError(f"FACTS.md:{number}: section {section} has the columns {header}")
            continue

        if set(line) <= set("|-: "):
            continue

        code, fields = read_fact_row(number, section, layout, line, by_code)
        rows.append((code, fields, line))

    return rows


def layout_of(section: str) -> str | None:
    if section in "ABCDEFGHI":
        return "standard"

    return section if section in ("O", "P", "N") else None


def read_fact_row(number: int, section: str, layout: str, line: str, by_code: dict[str, dict]) -> tuple[str, dict]:
    columns = COLUMNS[layout]
    cells = split_cells(line)
    first = CODE_AND_STATE.match(cells[0]) if layout != "O" else None
    if first and first.group(1) in UNESCAPED_BARS:
        start, end = UNESCAPED_BARS[first.group(1)]
        raw = re.split(r"(?<!\\)\|", line.strip())[1:-1]
        cells = cells[:start] + ["|".join(raw[start : end + 1]).strip()] + cells[end + 1 :]
    if len(cells) > len(columns):
        raise ValueError(f"FACTS.md:{number}: {len(cells)} cells, the table has {len(columns)}")

    fields: dict = {"section": section}
    if section == "N":
        fields["withdrawn"] = True
    for column, text in zip(columns, cells):
        if text:
            fields[column] = text

    if layout == "O":
        fields["code"] = o_code(cells[0], by_code)
        return fields["code"], fields

    if first is None:
        raise ValueError(f"FACTS.md:{number}: no code in {cells[0]!r}")

    fields["code"] = first.group(1)
    if first.group(2):
        fields["state"] = first.group(2)

    return first.group(1), fields


def o_code(cell: str, by_code: dict[str, dict]) -> str:
    """The code of a row of section O: the register's code whose list of codes the cell starts with, the longest."""
    codes = LEADING_CODES.match(cell)
    if codes is None:
        return O_EXTRA_CODE

    matching = [code for code in by_code if code.startswith("O/") and cell.startswith(code_list(code))]
    if not matching:
        raise ValueError(f"FACTS.md section O: no code in the register for {cell!r}")

    return max(matching, key=lambda code: len(code_list(code)))


def code_list(code: str) -> str:
    """`O/G5, G6` -> `G5, G6`; `O/G5 (slabiky)` -> `G5`."""
    return code[2:].split(" (")[0]


def fill_tasks() -> None:
    register = tomllib.loads(TASKS.read_text(encoding="utf-8"))["ukol"]
    by_name = {plain(task["nazev"]): task for task in register}
    if len(by_name) != len(register):
        raise ValueError("todo.toml: two tasks share a name")

    written = read_task_items()
    changed: Counter = Counter()
    tasks = []
    next_id = 1 + max(int(task["id"][1:]) for task in register)
    added = []
    for fields in written:
        old = by_name.get(plain(fields["nazev"]))
        if old is None:
            old = {"id": f"T{next_id:03d}"}
            next_id += 1
            added.append(f"{old['id']} {fields['nazev']}")
        new = {key: value for key, value in old.items() if key not in ("priorita", "stav", "pohled", "co")}
        new.update(fields)
        for key in TASK_FIELDS:
            if old.get(key) != new.get(key):
                changed[key] += 1
        tasks.append({key: new[key] for key in TASK_FIELDS if key in new})

    names = {plain(fields["nazev"]) for fields in written}
    only_toml = [task for task in register if plain(task["nazev"]) not in names]
    print("== TODO.md -> docs/todo/todo.toml")
    print(f"items on the page: {len(written)}, in the register before: {len(register)}")
    print(f"names only on the page (added): {added}")
    print(f"names only in the register (kept at the end): {[task['id'] + ' ' + task['nazev'] for task in only_toml]}")
    print("fields changed: " + ", ".join(f"{key} {changed[key]}" for key in TASK_FIELDS if changed[key]))
    without_state = [task["id"] for task in tasks if "stav" not in task]
    print(f"items without their own state (the section line says it): {len(without_state)}")
    moved = [
        f"{task['id']}: {task['oddil']} was {by_name[task['nazev']]['oddil']}"
        for task in tasks
        if plain(task["nazev"]) in by_name and by_name[plain(task["nazev"])]["oddil"] != task["oddil"]
    ]
    print(f"other section than before: {moved or 'none'}")
    order = [task["id"] for task in tasks if plain(task["nazev"]) in by_name]
    before = [task["id"] for task in register if task["nazev"] in names]
    print(f"order of the register changed: {'yes' if order != before else 'no'}")

    tasks += [{key: task[key] for key in TASK_FIELDS if key in task} for task in only_toml]
    TASKS.write_text(TASKS_HEADER + "".join(as_toml("ukol", task) for task in tasks), encoding="utf-8")


def read_task_items() -> list[dict]:
    """
    Returns:
        The fields of every item of the lists of TODO.md, in the order of the page.

    Raises:
        ValueError: A line inside a section of tasks is neither an item, a heading, a paragraph nor empty, or an
            item spans more lines.
    """
    items = []
    section = ""
    paragraph = None
    in_tasks = False
    for number, line in enumerate(TASKS_PAGE.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("#"):
            if paragraph is not None:
                raise ValueError(f"TODO.md: a paragraph after the last item of {section!r}: {paragraph[:40]!r}")
            section = re.sub(r" \(.*$", "", line.lstrip("#").strip())
            paragraph, in_tasks = None, False
            continue

        found = TASK.match(line)
        if found is None:
            if line.startswith(("  ", "\t")):
                raise ValueError(f"TODO.md:{number}: an item continues on the next line")
            if line.strip() and in_tasks:
                paragraph = line
            continue

        in_tasks = True
        title, rest = found.group(3), found.group(4)
        priority = PRIORITY.match(title)
        fields: dict = {"oddil": section, "nazev": title[priority.end() :] if priority else title}
        if priority:
            fields["priorita"] = priority.group(1)
        if found.group(2):
            fields["cislo"] = int(found.group(2))
        if paragraph is not None:
            fields["uvod"] = paragraph
            paragraph = None

        states = list(STATE.finditer(rest))
        if states:
            last = states[-1]
            fields["pohled"], fields["stav"] = last.group(1), rest[last.end() :]
            rest = rest[: last.start()]
        if rest.startswith(" "):
            rest = rest[1:]
        elif rest and rest[0] not in ":;,.)":
            raise ValueError(f"TODO.md:{number}: the text sticks to the bold name: {rest[:20]!r}")
        fields["co"] = rest
        items.append(fields)

    return items


def plain(name: str) -> str:
    """A name without backticks: the register wrote some names without them."""
    return name.replace("`", "")


def split_cells(line: str) -> list[str]:
    return [cell.strip().replace("\\|", "|") for cell in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def as_toml(table: str, row: dict) -> str:
    lines = ["", f"[[{table}]]"]
    for key, value in row.items():
        lines.append(f"{key} = {toml_value(value)}")

    return "\n".join(lines) + "\n"


def toml_value(value: object) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"

    if isinstance(value, int):
        return str(value)

    if isinstance(value, list):
        return "[" + ", ".join(toml_value(item) for item in value) + "]"

    return json.dumps(value, ensure_ascii=False)


if __name__ == "__main__":
    main()
