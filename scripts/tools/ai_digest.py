"""
Write the map for AI agents: `llms.txt` in the project root and one-line-per-record digests in `docs/ai/`.

The registries are too large to load whole (`docs/fakta/fakta.toml` is over a megabyte), so each digest keeps one
line per record with its code, state and one sentence, and points back to the registry for the rest. The site
build runs `generate` before it reads the project; `PYTHONPATH=scripts python3 -m tools.ai_digest` does the same
by hand.
"""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

from tools.refaktor.register_keys import load_facts
from tools.refaktor.register_keys import load_theories
from tools.refaktor.results_readme import parse_header

FACTS = "docs/fakta/fakta.toml"
THEORIES = "docs/teorie/teorie.toml"
TASKS = "docs/todo/todo.toml"
FAMILIES = "docs/distributed/rodiny/rodiny.toml"
MACHINES = "remotefox/astra/machines.toml"
RESULTS = "data/results"
DIGESTS = "docs/ai"
MAP = "llms.txt"
SENTENCE_LIMIT = 200

LINK = re.compile(r"\[([^\]]+)\]\([^)]*\)")
TITLE = re.compile(r"\[(.+?)\]\(")
RESULT_FOLDER = re.compile(r"data/results/([^/)\s`]+)/")


def generate(root: Path) -> list[Path]:
    """
    Write the digests and the map under `root`; return the files whose content changed.

    Raises:
        ValueError: A result README has no toml header.
    """
    digests = {
        "facts.tsv": facts_digest(root),
        "theories.tsv": theories_digest(root),
        "results.tsv": results_digest(root),
        "families.tsv": families_digest(root),
    }
    written = [root / DIGESTS / name for name, text in digests.items() if write_if_changed(root / DIGESTS / name, text)]
    if write_if_changed(root / MAP, project_map(root, digests)):
        written.append(root / MAP)

    return written


def facts_digest(root: Path) -> str:
    facts = load_facts(root / FACTS)
    rows = [("code", "state", "section", "sentence", "result_folder")]
    for fact in facts:
        rows.append((fact["code"], fact.get("state", ""), fact["section"], fact_sentence(fact), result_folder(fact)))

    return to_tsv(rows)


def fact_sentence(fact: dict) -> str:
    """The one-sentence claim: the `sentence` field, else the linked title the row opens with, else the whole claim."""
    if "sentence" in fact:
        return clean(fact["sentence"])

    title = TITLE.match(fact["fact"])
    if title:
        return clean(title.group(1))

    return clean(fact["fact"])


def result_folder(fact: dict) -> str:
    for field in ("fact", "numbers", "check"):
        found = RESULT_FOLDER.search(fact.get(field, ""))
        if found:
            return found.group(1)

    return ""


def theories_digest(root: Path) -> str:
    theories = load_theories(root / THEORIES)
    rows = [("id", "state", "sentence", "facts")]
    for theory in theories:
        rows.append((theory["id"], theory.get("state", ""), first_sentence(theory["text"]), theory.get("facts", "")))

    return to_tsv(rows)


def results_digest(root: Path) -> str:
    rows = [("folder", "date", "verdict", "question", "result", "facts")]
    for readme in sorted((root / RESULTS).glob("*/README.md")):
        header = parse_header(readme.read_text(encoding="utf-8"), str(readme.relative_to(root)))
        if header is None:
            raise ValueError(f"{readme.relative_to(root)}: no ```toml header")
        if isinstance(header.get("family"), dict):
            continue

        facts = header.get("facts", [])
        rows.append(
            (
                readme.parent.name,
                str(header.get("date", "")),
                str(header.get("verdict", "")),
                first_sentence(str(header.get("question", ""))),
                first_sentence(str(header.get("result", ""))),
                ", ".join(facts) if isinstance(facts, list) else str(facts),
            )
        )

    return to_tsv(rows)


def families_digest(root: Path) -> str:
    families = load(root, FAMILIES)["family"]
    rows = [("id", "status", "title")]
    for family in families:
        rows.append((family["id"], family.get("status", ""), clean(family.get("title", ""))))

    return to_tsv(rows)


def project_map(root: Path, digests: dict[str, str]) -> str:
    def size(text: str) -> str:
        return f"{len(text.encode()) // 1024} kB, ~{len(text) // 4 // 1000}k tokens"

    def file_size(relative: str) -> str:
        return size((root / relative).read_text(encoding="utf-8"))

    def count(text: str) -> int:
        return text.count("\n") - 1

    digest_rows = "\n".join(
        f"- `{DIGESTS}/{name}`: {count(text)} rows, {size(text)}. {DIGEST_PURPOSE[name]}"
        for name, text in digests.items()
    )
    registry_rows = "\n".join(f"- `{path}`: {purpose} {file_size(path)}." for path, purpose in REGISTRY_PURPOSE.items())
    return MAP_TEXT.format(digests=digest_rows, registries=registry_rows)


def first_sentence(text: str) -> str:
    text = clean(text)
    end = text.find(". ")
    if 0 < end < SENTENCE_LIMIT:
        return text[: end + 1]
    if len(text) <= SENTENCE_LIMIT:
        return text

    return text[:SENTENCE_LIMIT].rsplit(" ", 1)[0] + " …"


def clean(text: str) -> str:
    return " ".join(LINK.sub(r"\1", text).split())


def to_tsv(rows: list[tuple]) -> str:
    return "".join("\t".join(str(cell).replace("\t", " ") for cell in row) + "\n" for row in rows)


def load(root: Path, relative: str) -> dict:
    return tomllib.loads((root / relative).read_text(encoding="utf-8"))


def write_if_changed(path: Path, text: str) -> bool:
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return False

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return True


DIGEST_PURPOSE = {
    "facts.tsv": "Every measured result (FAKTA): code, state, section, one sentence, result folder. Load whole.",
    "theories.tsv": "Every hypothesis in the theory register: id, state, first sentence, fact codes. Load whole.",
    "results.tsv": "Every run in `data/results/`: folder, date, verdict, question, result, fact codes. Load whole.",
    "families.tsv": "Every family of brute-force jobs: id, status, title. Load whole.",
}

REGISTRY_PURPOSE = {
    FACTS: "Full fact rows: numbers (`numbers`), check (`check`), links. Never load whole; query by `code`.",
    THEORIES: "Full theories: verdict, what RemoteFox said (`remotefox`) and what an agent added (`agent`).",
    TASKS: "Open tasks with priority and linked facts. Small enough to load whole.",
    FAMILIES: "Full family records with parameters and numbers. Query by `id`.",
    MACHINES: "Map of the wheel machines searched so far, by kind. Load whole before proposing a machine.",
}

MAP_TEXT = """\
# Let's crack Voynich: map for AI agents

An open, measurement-first attempt to read the Voynich manuscript. The main working hypothesis treats the wheel on
folio f57v as a hand-operated enciphering aid; other approaches measure the text on its own or against period
languages and known ciphers. Every claim is a row in the facts with a script and a check that had to pass.

This file is generated by `scripts/tools/ai_digest.py` on every site build; sizes below are current.

## How to load

1. Read this file, then the digests in `docs/ai/`: one line per record, each small enough to load whole.
2. Go to a full registry only for the records you need, by code (recipes below). Never load `docs/fakta/fakta.toml`
   whole: it is over a megabyte.
3. For the details of one result, open `data/results/<folder>/README.md`: question, null, check, verdict, script.

## Digests (load whole)

{digests}

## Full registries (query, do not load whole unless small)

{registries}

## Read before working

- `voynich_skill_external.md`: how to work on this project (canon, rules of measurement, where things are).
- `remotefox/remotefox_abeceda.md`: the wheel alphabet. The manuscript is always read in it, never as raw EVA.
- `remotefox/remotefox_f57v_cipher_machine.md`: the wheel hypothesis, illustrated.
- `docs/smer.md`: where the work is heading. `PROPERTIES.md`: what the text does, in words.
- `CHANGELOG.md`: what is new, newest on top; read only the top.
- `scripts/box/`: the standard components (sources, wheel, control); use them rather than parsing files yourself.

## Recipes

```
python3 -c "import tomllib; f = tomllib.load(open('docs/fakta/fakta.toml', 'rb'))['fact']; print([x for x in f if x['code'] == 'I549'])"
python3 -c "import tomllib; t = tomllib.load(open('docs/teorie/teorie.toml', 'rb'))['theory']; print([x for x in t if x['state'] == 'untested'])"
grep -n -A6 '^code = "I549"' docs/fakta/fakta.toml
grep -w I549 docs/ai/results.tsv
```

States in facts: ✔ holds, ⚠ weak, partial or undecided, ✖ refuted, ▽ withdrawn as a finding; `*` and `~` qualify
the mark, the row says how. States of theories: `untested`, `tested`, `tested_badly` tested in a way that
does not count, `running`.
"""


if __name__ == "__main__":
    for path in generate(Path(__file__).resolve().parents[2]):
        print(path)
