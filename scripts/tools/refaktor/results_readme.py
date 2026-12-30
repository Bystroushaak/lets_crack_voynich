"""
README of every folder of data/results/ and the catalog data/results/README.md.

fill:    a README.md for every leaf folder and every family folder the data move (data_move.py) made, filled by
         machine: the header is the first ```toml block (what, question, measure, null, control from the producing
         script's docstring, its old data paths rewritten by the move map; result and verdict from docs/fakta/fakta.toml rows and `**Výsledek:**` / `**Result:**` of
         docs/archiv/EXPERIMENTY_do_2026-10-29.md / remotefox/remotefox_analyza_kola_pokusy.md sections that name the folder's files;
         date and commit from git, as the data manifest has them); what cannot be found is "not written" ("nezapsáno" in older READMEs is read the same). A README
         whose header says anything but filled = "auto…" is left alone.
catalog: data/results/README.md, a table by day built only from the headers of the READMEs, so it serves results
         written later by the protocol too.

Run from the project root:
    PYTHONPATH=scripts python3 -m tools.refaktor.results_readme fill
    PYTHONPATH=scripts python3 -m tools.refaktor.results_readme catalog
"""

from __future__ import annotations

import re
import ast
import sys
import json
import logging
import tomllib
import argparse
import datetime
import functools
import posixpath
from pathlib import Path
from collections import defaultdict
from dataclasses import field
from dataclasses import dataclass

from tools.refaktor import register_keys
from tools.refaktor.data_move import MANIFEST
from tools.refaktor.data_move import read_plan
from tools.refaktor.header_keys import english_header
from tools.refaktor.rewrite_paths import PathRewriter
from tools.refaktor.header_keys import LEGACY_VERDICTS
from tools.refaktor.data_move import leaves_of_new_paths

log = logging.getLogger("results_readme")

ROOT = Path(__file__).resolve().parents[3]
RESULTS = ROOT / "data/results"
NOT_WRITTEN = "not written"
NOT_WRITTEN_FORMS = frozenset({NOT_WRITTEN, "nezapsáno"})
VERDICTS = (
    "holds",
    "no",
    "weak",
    "partly",
    "open",
    "undecided",
    "exploratory",
    "withdrawn",
)
FACT_VERDICT = {"✔": "holds", "✖": "no", "⚠": "with reservations"}
FILES_LABELS = ("**Files:**", "**Soubory:**")
RESULT_LABELS = ("**Výsledek:**", "**Result:**")
RESULT_BOLD_LABELS = ("**Výsledek: ", "**Result: ")
WRITEUPS = ("docs/archiv/EXPERIMENTY_do_2026-10-29.md", "remotefox/remotefox_analyza_kola_pokusy.md")
LABELS = {
    "question": r"Questions?",
    "measure": r"Measures?|Measured|Counted|Rule",
    "null": r"Nulls?",
    "control": r"Controls?|Checks?",
}
LABEL = re.compile(rf"^({'|'.join(LABELS.values())})\b:?\s+")
CODE_SPAN = re.compile(r"`([^`]+)`")
DAY = re.compile(r"^(\d{4}-\d{2}-\d{2})_(.+)$")
FIELD_LIMIT = 700
LISTED_FILES = 60


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("fill", "catalog"))
    arguments = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    if arguments.command == "fill":
        fill_readmes()
    write_catalog()


@dataclass
class Leaf:
    path: str
    files: dict[str, bool] = field(default_factory=dict)
    records: list[dict] = field(default_factory=list)


def fill_readmes() -> None:
    manifest = tomllib.loads(MANIFEST.read_text(encoding="utf-8"))
    leaves = collect_leaves(manifest)
    families = {posixpath.dirname(path) for path in leaves if path.count("/") == 3}
    facts = load_facts()
    writeups = load_writeups()
    family_records = load_families()

    written = skipped = with_result = 0
    for path, leaf in sorted(leaves.items()):
        if path in families:
            continue

        header = leaf_header(leaf, facts, writeups)
        if write_readme(path, header, leaf_prose(leaf, header)):
            written += 1
            with_result += header["result"] not in NOT_WRITTEN_FORMS
        else:
            skipped += 1
    for path in sorted(families):
        header = family_header(path, leaves, family_records, facts, writeups)
        if write_readme(path, header, family_prose(path, leaves)):
            written += 1
        else:
            skipped += 1

    log.info(
        "README written: %d (leaves with a result %d, without %d), families %d",
        written,
        with_result,
        written - len(families) - with_result,
        len(families),
    )
    log.info("README left alone (not filled by machine): %d", skipped)


def collect_leaves(manifest: dict) -> dict[str, Leaf]:
    """Leaf folder -> its moved files (new paths) and the manifest records they came from."""
    by_old = {f"data/{record['jmeno']}": record for record in manifest["soubor"]}
    by_old |= {f"data/{record['jmeno'].rstrip('/')}": record for record in manifest["slozka"]}
    old_of = {new: old for old, new in plan_rows()}
    leaves: dict[str, Leaf] = {}
    for new, (folder, in_git) in leaves_of_new_paths(manifest).items():
        leaf = leaves.setdefault(folder, Leaf(folder))
        leaf.files[new] = in_git and not (ROOT / new).is_symlink()
        old = old_of[new]
        record = by_old.get(old) or by_old["/".join(old.split("/")[:2])]
        if record not in leaf.records:
            leaf.records.append(record)

    return leaves


def leaf_header(leaf: Leaf, facts: dict[str, dict], writeups: list[Writeup]) -> dict:
    day, name = DAY.match(posixpath.basename(leaf.path)).groups()
    oldest = min(leaf.records, key=lambda record: record["datum"])
    scripts = sorted({record["skript"] for record in leaf.records if record["skript"]})
    script = most_common_script(leaf.records)
    docstring = read_docstring(script)
    codes = sorted({code for record in leaf.records for code in record["fakta"]}, key=code_order)
    sections = matching_writeups(leaf, writeups)
    result, verdict, source = describe_result(codes, facts, sections)
    family = posixpath.basename(posixpath.dirname(leaf.path)) if leaf.path.count("/") == 3 else ""

    return {
        "name": name,
        "date": datetime.date.fromisoformat(day),
        "date_source": describe_date_source(oldest),
        "family": DAY.match(family).group(2) if family else "",
        "what": sections[0].heading if sections else docstring.get("what", NOT_WRITTEN),
        "question": docstring.get("question", NOT_WRITTEN),
        "measure": docstring.get("measure", NOT_WRITTEN),
        "null": docstring.get("null", NOT_WRITTEN),
        "control": docstring.get("control", NOT_WRITTEN),
        "script": script or NOT_WRITTEN,
        "scripts": scripts,
        "commit": oldest["commit"] or NOT_WRITTEN,
        "verdict": verdict,
        "result": result,
        "result_source": source,
        "facts": codes,
        "files": sorted(path[len(leaf.path) + 1 :] for path in leaf.files)[:200],
        "data_in_git": all(record["git"] == "ano" for record in leaf.records),
        "filled": "auto" if result not in NOT_WRITTEN_FORMS else "auto, výsledek nezapsán",
    }


def most_common_script(records: list[dict]) -> str:
    """The producer named by the code over one guessed from the file name; then the most frequent."""
    counts = defaultdict(int)
    for record in records:
        if record["skript"]:
            counts[record["skript"]] += 2 if record.get("skript_zdroj", "").startswith("kod") else 1

    return max(sorted(counts), key=lambda script: counts[script]) if counts else ""


def describe_date_source(record: dict) -> str:
    if record["datum_zdroj"] == "git":
        return f"git: commit {record['commit']}, which added the oldest file"
    if record["datum_zdroj"] == "mtime":
        return "mtime of the oldest file (not versioned)"
    return f"mtime of the oldest file (in git only since the initial import {record['commit']})"


def read_docstring(script: str) -> dict[str, str]:
    """what, question, measure, null, control from the module docstring's paragraphs (labelled or the first one)."""
    path = ROOT / script
    if not script or not path.is_file():
        return {}

    try:
        text = ast.get_docstring(ast.parse(path.read_text(encoding="utf-8", errors="replace"))) or ""
    except SyntaxError:
        return {}

    blocks = re.split(r"\n\s*\n|\n(?=[A-Z][\w-]*(?: [\w-]+)?(?::\s+|\s{2,})\S)", text)
    paragraphs = [moved_paths_rewritten(" ".join(part.split())) for part in blocks if part.strip()]
    found = {}
    for paragraph in paragraphs:
        label = LABEL.match(paragraph)
        if not label:
            continue

        for key, pattern in LABELS.items():
            if re.fullmatch(pattern, label.group(1)) and key not in found:
                found[key] = shorten(paragraph[label.end() :])
    if paragraphs:
        found.setdefault("question", shorten(paragraphs[0]))
        found["what"] = shorten(re.split(r"(?<=[.?!])\s", paragraphs[0])[0], 200)

    return found


def shorten(text: str, limit: int = FIELD_LIMIT) -> str:
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def code_order(code: str) -> tuple:
    letters, number = re.match(r"([A-Z]+)(\d*)", code).groups()
    return letters, int(number or 0), code


def load_facts() -> dict[str, dict]:
    return {fact["code"]: fact for fact in register_keys.load_facts(ROOT / "docs/fakta/fakta.toml")}


@dataclass
class Writeup:
    document: str
    heading: str
    result: str
    files: set[str]


def load_writeups() -> list[Writeup]:
    """Sections with **Výsledek:** (or **Result:**) and the paths their **Files:** (or **Soubory:**) line names in code."""
    found = []
    for document in WRITEUPS:
        heading, result = "", ""
        for line in (ROOT / document).read_text(encoding="utf-8").splitlines():
            if line.startswith("#"):
                heading, result = line.lstrip("#").strip(), ""
            elif line.startswith(RESULT_LABELS):
                label = next(label for label in RESULT_LABELS if line.startswith(label))
                result = line[len(label) :].strip()
            elif line.startswith(RESULT_BOLD_LABELS):
                label = next(label for label in RESULT_BOLD_LABELS if line.startswith(label))
                result = "**" + line[len(label) :].strip()
            elif line.startswith(FILES_LABELS) and result:
                files = {span.strip().rstrip("/") for span in CODE_SPAN.findall(line)}
                found.append(Writeup(document, heading, result, files))

    return found


def matching_writeups(leaf: Leaf, writeups: list[Writeup]) -> list[Writeup]:
    """
    Sections naming a file of the leaf by its old or new path or by its bare name, or the moved folder by its old
    or new path (the documents carry the new paths once rewrite_paths.py ran).
    """
    olds = {old for old, new in plan_rows() if new in leaf.files}
    folders = {"/".join(old.split("/")[:2]) for old in olds if old.count("/") >= 2}
    paths = olds | folders | set(leaf.files) | ({leaf.path} if folders else set())
    names = {posixpath.basename(old) for old in olds if old.count("/") == 1}
    matching = []
    for writeup in writeups:
        named = {path for path in writeup.files if "/" not in path}
        if writeup.files & paths or named & names:
            matching.append(writeup)

    return matching


def moved_paths_rewritten(text: str) -> str:
    """Old data paths a docstring names, written as the documents have them after rewrite_paths.py."""
    return path_rewriter().rewrite_code("", 0, text, "code", [])


@functools.cache
def path_rewriter() -> PathRewriter:
    return PathRewriter(dict(plan_rows()))


@functools.cache
def plan_rows() -> tuple[tuple[str, str], ...]:
    return tuple(read_plan())


def describe_result(codes: list[str], facts: dict[str, dict], sections: list[Writeup]) -> tuple[str, str, str]:
    """Result text, verdict word and where they come from; NOT_WRITTEN when neither FAKTA nor a writeup has it."""
    texts, verdicts, sources = [], [], []
    for section in sections:
        texts.append(plain(section.result))
        verdicts.append(writeup_verdict(section.result))
        sources.append(f"{section.document}: {section.heading}")
    for code in codes:
        fact = facts.get(code)
        if fact is None:
            continue

        numbers = f" ({plain(fact['numbers'])})" if fact.get("numbers") else ""
        texts.append(f"{code}: {plain(fact['fact'])}{numbers}")
        verdicts.append("withdrawn" if fact.get("withdrawn") else FACT_VERDICT.get(fact.get("state", "")[:1], ""))
        sources.append(f"docs/fakta/fakta.toml {code}")
    if not texts:
        return NOT_WRITTEN, "", ""

    unique = [verdict for position, verdict in enumerate(verdicts) if verdict and verdict not in verdicts[:position]]
    return shorten(" · ".join(texts), 1500), " / ".join(unique), "; ".join(sources)


def writeup_verdict(result: str) -> str:
    bold = re.match(r"\*\*([^*]+)\*\*", result)
    if not bold:
        return ""

    phrase = bold.group(1).strip().rstrip(".:;,").lower()
    first = re.split(r"[\s,.;:(]", phrase)[0]
    if first in VERDICTS:
        return first
    if first in LEGACY_VERDICTS:
        return LEGACY_VERDICTS[first]
    return phrase if len(phrase) <= 40 else ""


def plain(text: str) -> str:
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text).strip()


def load_families() -> dict[str, dict]:
    with open(ROOT / "docs/distributed/rodiny/rodiny.toml", "rb") as handle:
        return {family["id"]: family for family in tomllib.load(handle)["family"]}


def family_header(
    path: str, leaves: dict[str, Leaf], families: dict[str, dict], facts: dict[str, dict], writeups: list[Writeup]
) -> dict:
    day, family = DAY.match(posixpath.basename(path)).groups()
    children = sorted(posixpath.basename(leaf) for leaf in leaves if posixpath.dirname(leaf) == path)
    own_files = sorted(posixpath.basename(file) for file in leaves[path].files) if path in leaves else []
    record = families.get(family)
    if record:
        title, description = record.get("title", family), record.get("description", NOT_WRITTEN)
        source = "docs/distributed/rodiny/rodiny.toml"
    else:
        inside = [leaf for leaf in leaves.values() if leaf.path.startswith(path + "/")]
        scripts = sorted({record["skript"] for leaf in inside for record in leaf.records if record["skript"]})
        script = next((s for s in scripts if Path(s).stem == family), scripts[0] if scripts else "")
        docstring = read_docstring(script)
        title = f"series of the script {script}" if script else f"series {family}"
        description, source = (
            docstring.get("what", NOT_WRITTEN),
            f"a series of runs of the same script ({script or NOT_WRITTEN})",
        )

    header = {
        "id": family,
        "date": datetime.date.fromisoformat(day),
        "title": title,
        "description": shorten(" ".join(description.split()), 1000),
        "source": source,
        "runs": children,
        "files": own_files,
    }
    if path in leaves:
        own = leaves[path]
        codes = sorted({code for record in own.records for code in record["fakta"]}, key=code_order)
        result, verdict, result_source = describe_result(codes, facts, matching_writeups(own, writeups))
        header |= {"verdict": verdict, "result": result, "result_source": result_source, "facts": codes}
    return {"family": header | {"filled": "auto"}}


def leaf_prose(leaf: Leaf, header: dict) -> str:
    lines = [
        f"{header['what']}" if header["what"] not in NOT_WRITTEN_FORMS else "What it is: not written.",
        "",
        "Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check "
        "from the docstring of the script, result and verdict from the FAKTA rows and the write-ups of experiments that name the files, date and commit from git. "
        + (
            "There is no result in FAKTA nor in a write-up of an experiment that would name the files."
            if header["result"] in NOT_WRITTEN_FORMS
            else ""
        ),
        "",
        files_line(leaf.path, leaf.files),
    ]
    return "\n".join(line.rstrip() for line in lines)


def files_line(folder: str, files: dict[str, bool]) -> str:
    """Files directly in the folder as links when they are in git (the link holds in a fresh clone), else as code."""
    shown = {}
    for path, in_git in sorted(files.items()):
        name = path[len(folder) + 1 :]
        if "/" in name:
            shown[name.split("/")[0] + "/"] = False
        else:
            shown[name] = in_git
    listed = [f"[{name}]({name})" if in_git else f"`{name}`" for name, in_git in list(shown.items())[:LISTED_FILES]]
    more = f" and {len(shown) - LISTED_FILES} more" if len(shown) > LISTED_FILES else ""
    return "Files: " + ", ".join(listed) + more + "."


def family_prose(path: str, leaves: dict[str, Leaf]) -> str:
    lines = ["Family envelope: runs of one family of jobs or a series of the same script, each in its own folder.", ""]
    lines += ["| date | run | verdict | FAKTA |", "|---|---|---|---|"]
    for leaf in sorted(leaf for leaf in leaves if posixpath.dirname(leaf) == path):
        header = read_header(ROOT / leaf / "README.md") or {}
        day, name = DAY.match(posixpath.basename(leaf)).groups()
        lines.append(
            f"| {day} | [{name}]({posixpath.basename(leaf)}/README.md) | {header.get('verdict') or '—'} "
            f"| {', '.join(header.get('facts', [])) or '—'} |"
        )
    if path in leaves:
        lines += ["", files_line(path, leaves[path].files)]
    return "\n".join(lines)


def write_readme(folder: str, header: dict, prose: str) -> bool:
    readme = ROOT / folder / "README.md"
    if readme.exists():
        existing = read_header(readme) or {}
        filled = existing.get("filled") or existing.get("family", {}).get("filled", "")
        if not filled.startswith("auto"):
            return False

    title = posixpath.basename(folder).replace("_", " ", 1)
    text = f"# {title}\n\n```toml\n{to_toml(header)}```\n\n{prose}\n"
    tomllib.loads(to_toml(header))
    readme.write_text(text, encoding="utf-8")
    return True


def read_header(readme: Path) -> dict | None:
    return parse_header(readme.read_text(encoding="utf-8"), str(readme))


def parse_header(text: str, source: str) -> dict | None:
    """
    The header of a README of a result: its first ```toml block, Czech keys read as English (header_keys); None when
    it has none.
    """
    match = re.search(r"```toml\n(.*?)```", text, re.DOTALL)
    return english_header(tomllib.loads(match.group(1)), source) if match else None


def to_toml(header: dict) -> str:
    lines = []
    for key, value in header.items():
        if isinstance(value, dict):
            lines.append(f"[{key}]")
            lines += [f"{inner} = {toml_value(item)}" for inner, item in value.items()]
        else:
            lines.append(f"{key} = {toml_value(value)}")
    return "\n".join(lines) + "\n"


def toml_value(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, datetime.date):
        return value.isoformat()
    if isinstance(value, list):
        return "[" + ", ".join(toml_value(item) for item in value) + "]"
    return json.dumps(value, ensure_ascii=False)


def write_catalog() -> None:
    rows, families = [], 0
    for readme in sorted(RESULTS.glob("*/README.md")) + sorted(RESULTS.glob("*/*/README.md")):
        header = read_header(readme)
        if header is None:
            raise ValueError(f"{readme.relative_to(ROOT)}: no ```toml header")
        if isinstance(header.get("family"), dict):
            families += 1
            continue

        rows.append((str(header["date"]), readme.parent.relative_to(RESULTS).as_posix(), header))

    by_day = defaultdict(list)
    for day, folder, header in rows:
        by_day[day].append((folder, header))
    written = sum(1 for _, _, header in rows if header.get("result", NOT_WRITTEN) not in NOT_WRITTEN_FORMS)
    lines = [
        "# Results",
        "",
        (
            "Catalog of the folders of `data/results/`, generated from the headers of their README (the first `toml` block) by "
            "`scripts/tools/refaktor/results_readme.py catalog`; not written by hand. A folder = one run: "
            "`YYYY-MM-DD_name/`, several runs of one family in an envelope `YYYY-MM-DD_family/YYYY-MM-DD_name/`."
        ),
        "",
        f'{len(rows)} runs, {families} family envelopes; result written for {written}, "not written" for {len(rows) - written}.',
    ]
    for day in sorted(by_day, reverse=True):
        lines += ["", f"## {day}", "", "| run | family | verdict | FAKTA | script |", "|---|---|---|---|---|"]
        for folder, header in sorted(by_day[day], key=lambda item: item[0]):
            name = header.get("name", folder)
            script = header.get("script", NOT_WRITTEN)
            lines.append(
                f"| [{name}]({folder}/README.md) | {header.get('family') or '—'} | {header.get('verdict') or '—'} "
                f"| {', '.join(header.get('facts', [])) or '—'} | {f'`{script}`' if script not in NOT_WRITTEN_FORMS else script} |"
            )
    (RESULTS / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    log.info("catalog: %d runs, %d families, with a result %d", len(rows), families, written)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        log.error("%s", error)
        sys.exit(1)
