"""
Inventory of data/ for the D0 reorganisation: one [[soubor]] per top-level file, one [[slozka]] per folder.

Reads the main repo (data/, scripts/, tests/, docs) and writes data_manifest.toml plus stats.json for the summary.
Does not open the contents of checkpoints/ or pool/ (only counts their entries).

Files of a pool wave that still runs (--hold, a regex on the name) and files changed after a moment (--hold-since)
stay where they are.

Usage: python3 data_manifest.py <repo> <out_dir> [--hold REGEX ...] [--hold-since 2026-10-29T15:40]
"""

from __future__ import annotations

import os
import re
import ast
import sys
import json
import fnmatch
import tomllib
import argparse
import datetime
import subprocess
from pathlib import Path
from collections import defaultdict

REPO = OUT = DATA = Path()

LANG_TEXTS = re.compile(r"^(arabic|basque|catalan|czech|finnish|german|hebrew|hungarian|italian|latin|occitan|spanish)(_[a-z]+)?(\.html)?\.txt$")
POOL_SNAPSHOT = re.compile(
    r"^(inflight(_msgs)?_\d{4}|dlq(_before_retry|_retry|_poison)?_\d{4}|obchuzka_\d{4}|commands_\d{4}|refetch(_merge\d+)?_\d{4}"
    r"|purge_.*|add_.*_\d{4}|collect_\d{4}_.*|peek_\d{4}|l2x_inflight|p2v2_new_\d{4}|surv_[a-z]_\d{4})\.(txt|lst|list)$"
)
DASHBOARD_PREVIEW = re.compile(r"^(lamac_dashboard_.*preview.*\.(html|png)|dashboard_schema_check\.png)$")
POOL_STATE = re.compile(r"^(lamac_dashboard.*|lamac_floors\.json|results_log\.jsonl|lamac_jobs_.*\.txt)$")
JOB_LIST = re.compile(r"(_jobs\.txt|_part_\d+|_parts\.txt|_tries\d*\.txt)$")
RUN_TAIL = re.compile(r"_run(_[a-z0-9_]+|\d+)?$")
TIME_TAIL = re.compile(r"_\d{4}$")
LANG_TAIL = re.compile(r"_(castilian|frm|latin|mhg|enhg|ofr|oldczech|me|occitan|italian|catalan|german|czech)_\d+[a-z]?$")

KNOWN_INPUTS = {
    "ZL3b-n.txt": "přepis ZL (box.sources.paths.ZL)",
    "ZL3b-n_normalized.txt": "normalizovaný přepis ZL",
    "f57v_prstence.tsv": "prstence kola (box.sources.paths.RINGS)",
    "f66r_sloupce.tsv": "sloupce f66r (box.sources.paths.F66R_COLUMNS)",
    "fRos_remotefox_readings.tsv": "RemoteFoxova čtení Rosetty",
    "f57v_hook_shapes_raters.tsv": "ruční hodnocení tvarů háčků",
    "JAZYKY.md": "popis dobových korpusů",
    "KORPUSY.md": "popis korpusů",
}

FOLDERS = {
    "checkpoints": ("pool", "zustava", "výsledky úloh poolu (collect-results), 5,9 GB"),
    "pool": ("pool", "zustava", "výstupy úloh poolu"),
    "try": ("pool", "zustava", "výsledky try (collect-results)"),
    "lamac_status": ("pool", "zustava", "stav strojů poolu"),
    "lamac_fronta": ("pool", "zustava", "provoz fronty"),
    "obchuzka": ("pool", "zustava", "provoz obchůzky"),
    "diag_lost_messages": ("pool", "zahodit", "jednorázová diagnostika ztracených zpráv (provoz)"),
    "lamac_ramstav_shift_parts": ("job_list", "zustava", "díly job listu ramstav shift"),
    "kostra_purge_20261018": ("pool", "zahodit", "záznam purge fronty 18. 10. (v .gitignore)"),
    "kolo_pomucka_2026-10-09": ("input", "zustava", "pracovní složka agentů 9. 10. (skripty, výpisy, oponentury); statický vstup, zůstává v gitu"),
    "kostra_p2v4_try": ("pool", "zustava", "try výsledky kostra p2v4"),
    ".ruff_cache": ("odpad", "zahodit", "cache ruff"),
    "cut_cache": ("cache", "zustava", "mezipaměť řezů (v .gitignore)"),
    "kostra_canon_sh_cache": ("cache", "zustava", "mezipaměť kostry"),
    "period": ("input", "zustava", "dobové korpusy (box.sources.paths.PERIOD, datový balík poolu)"),
    "corpus": ("input", "zustava", "tokens.tsv z ZL (box.sources.paths.TOKENS, datový balík poolu)"),
    "metrics": ("input", "zustava", "texty pro míry (datový balík poolu)"),
    "scans": ("input", "zustava", "skeny (box.sources.paths.F57V_SCAN, galerie webu)"),
    "plants": ("input", "zustava", "zasazené texty pro kontroly"),
    "line_boxes": ("input", "zustava", "rámečky řádků"),
    "line_boxes_by_hand": ("input", "zustava", "ručně opravené rámečky řádků"),
    "cteni_popisky": ("input", "zustava", "čtení popisků"),
    "cteni": ("input", "zustava", "čtení"),
    "substitution": ("input", "zustava", "substituční texty"),
    "labels": ("input", "zustava", "popisky"),
    "vyrezy": ("input", "zustava", "výřezy skenů"),
    "names": ("input", "zustava", "jména"),
    "sheet_period": ("input", "zustava", "dobové listy"),
    "readers_1450": ("input", "zustava", "dobové čtenářské texty"),
}

SKIP_WALK = {".git", "site", ".venv", "__pycache__", ".pytest_cache", ".ruff_cache", "checkpoints", "pool", "try", "node_modules"}
MD_LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
CODE_SPAN = re.compile(r"`([^`\s]+)`")
TOKEN = re.compile(r"[\w./-]+")
WRITE_LINE = re.compile(
    r"(>{1,2}\s*\S*%s|['\"]\s*,\s*['\"][wa]b?\+?['\"]|\bmode\s*=\s*['\"][wa]|write_text|write_bytes|savefig|to_csv|json\.dump\b|\.dump\(|"
    r"--out|\bout\w*\s*=|\bOUT\w*\s*=|output\w*\s*=|OUTPUT\w*\s*=|\.write\(|print\(.*file=)"
)
GENERIC_WRITER = re.compile(
    r"write_text|write_bytes|savefig|to_csv|json\.dump|\.dump\(|['\"][wa]b?\+?['\"]|mode\s*=\s*['\"][wa]|\b(out|OUT)\w*\s*=|--out"
)
READ_LINE = re.compile(r"(open\(|read_text|read_bytes|loadtxt|read_csv|json\.load|tomllib\.load|\.load\(|readlines|csv\.reader|exists\(|\bfor\b.*\bin\b|iterdir|glob|Path\()")


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True, check=True).stdout


def history() -> tuple[dict, dict]:
    """Oldest add (commit, date) and newest change date of every path under data/."""
    added, changed = {}, {}
    out = git("log", "--diff-filter=A", "--no-renames", "--format=@%h %ad", "--date=short", "--name-only", "--", "data")
    commit = date = None
    for line in out.splitlines():
        if line.startswith("@"):
            commit, date = line[1:].split()
        elif line:
            added[line] = (commit, date)
    out = git("log", "--no-renames", "--format=@%ad", "--date=short", "--name-only", "--", "data")
    for line in out.splitlines():
        if line.startswith("@"):
            date = line[1:]
        elif line and line not in changed:
            changed[line] = date
    return added, changed


def gitignored(paths: list[str]) -> set[str]:
    proc = subprocess.run(["git", "-C", str(REPO), "check-ignore", "--no-index", "--stdin"], input="\n".join(paths), capture_output=True, text=True)
    return set(proc.stdout.split())


class Script:
    def __init__(self, path: Path) -> None:
        self.rel = path.relative_to(REPO).as_posix()
        self.text = path.read_text(encoding="utf-8", errors="replace")
        self.lines = self.text.splitlines()
        self.doc_lines = self.docstring_lines()
        self.tokens = set(TOKEN.findall(self.text))
        self.globs = self.literal_globs()
        self.fstring_reads = self.reading_fstrings()
        self.module_constants = self.string_constants_of_module()

    def docstring_lines(self) -> set[int]:
        try:
            tree = ast.parse(self.text)
        except SyntaxError:
            return set()
        found = set()
        for node in ast.walk(tree):
            if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.body:
                first = node.body[0]
                if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
                    found.update(range(first.lineno, first.end_lineno + 1))
        return found

    def literal_globs(self) -> list[str]:
        if self.rel.startswith("tests/"):
            return []
        patterns = re.findall(r"glob\(\s*['\"]([^'\"{}]+)['\"]", self.text)
        return [p for p in patterns if "/" not in p and len(re.sub(r"[*?\[\].]", "", p.split("*")[0])) >= 4]

    def reading_fstrings(self) -> list[re.Pattern]:
        """
        F-strings of live code on a line that reads (READ_LINE, no writer), as a regex with every {…} a name part:
        f"{files}_controls_jobs.txt" read by a test is a reader the token scan does not see.
        """
        if self.rel.startswith(("scripts/archive/", "tests/archive/", "scripts/tools/refaktor/")):
            return []
        try:
            tree = ast.parse(self.text)
        except SyntaxError:
            return []
        found = []
        for node in ast.walk(tree):
            if not isinstance(node, ast.JoinedStr):
                continue
            literal = "".join(v.value for v in node.values if isinstance(v, ast.Constant))
            line = self.lines[node.lineno - 1]
            if len(re.sub(r"\W", "", literal)) < 6 or not READ_LINE.search(line) or GENERIC_WRITER.search(line):
                continue
            parts = [re.escape(v.value) if isinstance(v, ast.Constant) else "[^/]*" for v in node.values]
            found.append(re.compile(r"(?:.*/)?" + "".join(parts) + "$"))
        return found

    def string_constants_of_module(self) -> dict[str, set[str]]:
        """UPPER_CASE module-level names -> the strings in their value (INPUT4_JOBS = {"power": "x_jobs.txt"})."""
        try:
            tree = ast.parse(self.text)
        except SyntaxError:
            return {}
        found = {}
        for node in tree.body:
            if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
                name = node.targets[0].id
                strings = {n.value for n in ast.walk(node.value) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
                if name.isupper() and strings:
                    found[name] = strings
        return found

    def uses_constant(self, module: str, constant: str) -> bool:
        """`alias.CONSTANT` after importing `module` (as anything), or `from module import CONSTANT`."""
        alias = re.search(r"^\s*import\s+(?:[\w.]+\.)?%s(?:\s+as\s+(\w+))?\s*$" % re.escape(module), self.text, re.M)
        if alias and re.search(r"\b%s\.%s\b" % (re.escape(alias.group(1) or module), constant), self.text):
            return True
        return bool(re.search(r"^\s*from\s+(?:[\w.]+\.)?%s\s+import\s+[^\n]*\b%s\b" % (re.escape(module), constant), self.text, re.M))

    def mentions(self, name: str) -> bool:
        return name in self.tokens or f"data/{name}" in self.tokens or any(t.endswith(f"/data/{name}") for t in self.tokens if t.endswith(name))

    def roles(self, name: str) -> set[str]:
        """write / read / doc for one data file named literally in this script."""
        roles = set()
        constants = []
        boundary = re.compile(r"(?<![\w.-])(?:\.\./)?(?:data/)?%s(?![\w.-])" % re.escape(name))
        for number, line in enumerate(self.lines, 1):
            if not boundary.search(line):
                continue
            in_doc = number in self.doc_lines
            writer = re.compile(WRITE_LINE.pattern % re.escape(name))
            if in_doc:
                if re.search(r">{1,2}\s*\S*%s" % re.escape(name), line):
                    roles.add("write")
                elif re.search(r"--[\w-]+[ =](?:\S*/)?%s" % re.escape(name), line) and not re.search(r"--out[\w-]*[ =]", line):
                    roles.add("read")
                else:
                    roles.add("doc")
                continue
            if line.lstrip().startswith("#") or (self.rel.startswith("tests/") and not re.search(r"""DATA|data/|['"]data['"]|\bdata\s*/|box\.sources|paths\.""", line)):
                roles.add("doc")
                continue
            assign = re.match(r"\s*([A-Za-z_]\w*)\s*(?::[^=]*)?=", line)
            if assign and not writer.search(line) and not READ_LINE.search(line.split("=", 1)[1]):
                constants.append(assign.group(1))
                continue
            roles.add("write" if writer.search(line) else "read")
        for constant in constants:
            if re.match(r"(OUT|OUTPUT|DEST|TARGET|REPORT)", constant, re.I):
                roles.add("write")
                continue
            used = [ln for ln in self.lines if re.search(r"\b%s\b" % re.escape(constant), ln) and not re.match(r"\s*%s\s*(?::[^=]*)?=" % re.escape(constant), ln)]
            for ln in used:
                generic_writer = re.search(r"write_text|write_bytes|savefig|to_csv|json\.dump|\.dump\(|['\"][wa]b?\+?['\"]|mode\s*=\s*['\"][wa]", ln)
                roles.add("write" if generic_writer else "read")
            if not used:
                roles.add("read")
        return roles

    def glob_reads(self, name: str) -> list[str]:
        return [p for p in self.globs if fnmatch.fnmatch(name, p)]


def load_scripts() -> list[Script]:
    paths = sorted(p for p in (REPO / "scripts").rglob("*.py") if "__pycache__" not in p.parts)
    paths += sorted(p for p in (REPO / "tests").rglob("*.py") if "__pycache__" not in p.parts)
    return [Script(p) for p in paths]


def documents() -> list[Path]:
    found = []
    for directory, subdirs, files in os.walk(REPO):
        rel = Path(directory).relative_to(REPO).as_posix()
        subdirs[:] = [d for d in subdirs if d not in SKIP_WALK and not (rel == "docs" and d == "archiv")]
        if rel.startswith("data/") and rel.count("/") >= 1 and rel.split("/")[1] in ("checkpoints", "pool", "try"):
            subdirs[:] = []
            continue
        found += [Path(directory) / f for f in files if f.endswith((".md", ".toml")) and ".sync-conflict-" not in f]
    return found


def link_index(paths_by_name: dict[str, list[str]], all_paths: set[str]) -> tuple[dict, dict]:
    """
    Markdown links (and `code` paths, which build_site turns into links) per target path under data/.
    A link "breaks" on a move when it names a folder (resolved from the root or the document), it survives
    when build_site finds it by its unique bare name.
    """
    links = defaultdict(lambda: {"links": 0, "breaks": 0, "code": 0, "files": defaultdict(int), "code_files": defaultdict(int)})
    for doc in documents():
        rel = doc.relative_to(REPO).as_posix()
        text = doc.read_text(encoding="utf-8", errors="replace")
        for kind, pattern in (("links", MD_LINK), ("code", CODE_SPAN)):
            for match in pattern.finditer(text):
                ref = match.group(1).split("#")[0]
                if not ref or re.match(r"^[a-z]+://", ref):
                    continue
                target, by_name = resolve(rel, ref, paths_by_name, all_paths)
                if target is None or not target.startswith("data/"):
                    continue
                entry = links[target]
                if kind == "links":
                    entry["links"] += 1
                    entry["breaks"] += 0 if by_name else 1
                    entry["files"][rel] += 1
                elif not by_name:
                    entry["code"] += 1
                    entry["code_files"][rel] += 1
    return links


def resolve(doc: str, ref: str, paths_by_name: dict, all_paths: set) -> tuple[str | None, bool]:
    from posixpath import normpath, join, dirname, basename
    cleaned = ref.rstrip("/")
    if not cleaned:
        return None, False
    for candidate in (normpath(cleaned), normpath(join(dirname(doc), cleaned))):
        if candidate in all_paths:
            return candidate, "/" not in cleaned
    suffix = re.sub(r"^(\.\./)+", "", cleaned)
    matching = [p for p in paths_by_name.get(basename(cleaned), []) if p == suffix or p.endswith("/" + suffix)]
    if len(matching) == 1:
        return matching[0], "/" not in cleaned
    return None, False


def fakta_codes() -> list[tuple[str, str]]:
    """(code, text) for every FAKTA row and every fakta.toml entry."""
    rows = []
    for line in (REPO / "docs" / "FACTS.md").read_text(encoding="utf-8").splitlines():
        cells = line.split("|")
        if len(cells) > 3 and re.match(r"^\s*[A-Z]{1,2}\d+[a-z]?\b", cells[1]):
            rows.append((re.match(r"\s*([A-Z]{1,2}\d+[a-z]?)", cells[1]).group(1), line))
    with open(REPO / "docs" / "fakta" / "fakta.toml", "rb") as handle:
        for fact in tomllib.load(handle).get("fakt", []):
            rows.append((fact["kod"], " ".join(str(v) for v in fact.values())))
    return rows


def families() -> list[tuple[str, re.Pattern]]:
    with open(REPO / "docs" / "distributed" / "rodiny" / "rodiny.toml", "rb") as handle:
        return [(f["id"], re.compile(f["pattern"])) for f in tomllib.load(handle)["family"]]


def group_of(name: str) -> str:
    stem = name
    for suffix in (".txt", ".tsv", ".err", ".png", ".json", ".jsonl", ".md", ".html", ".xml", ".lst", ".list", ".gz", ".tar"):
        if stem.endswith(suffix):
            stem = stem[: -len(suffix)]
    stem = re.sub(r"_jobs$", "", stem)
    stem = re.sub(r"_part_\d+$", "", stem)
    stem = RUN_TAIL.sub("", stem)
    stem = TIME_TAIL.sub("", stem)
    stem = LANG_TAIL.sub("", stem)
    if stem.endswith("_key") and (DATA / stem[:-4]).is_dir():
        stem = stem[:-4]
    return stem


def script_by_name(name: str, script_stems: dict[str, str]) -> str:
    """The longest scripts/<stem>.py whose stem prefixes the file name at a word boundary."""
    best = ""
    for stem, rel in script_stems.items():
        if (name.startswith(stem + "_") or name.startswith(stem + ".")) and len(stem) > len(best):
            best = stem
    return script_stems.get(best, "")


def main() -> None:
    global REPO, OUT, DATA
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("repo", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--hold", action="append", default=[], help="regex on a top-level name that stays in place")
    parser.add_argument("--hold-since", type=datetime.datetime.fromisoformat, help="files changed after it stay")
    arguments = parser.parse_args()
    REPO, OUT = arguments.repo.resolve(), arguments.out.resolve()
    DATA = REPO / "data"
    OUT.mkdir(parents=True, exist_ok=True)
    global ROOT_COMMIT
    ROOT_COMMIT = git("rev-list", "--max-parents=0", "--abbrev-commit", "HEAD").split()[-1]
    added, changed = history()
    tracked = set(git("ls-files", "data").splitlines())
    scripts = load_scripts()
    live = [s for s in scripts if not s.rel.startswith(("scripts/archive/", "tests/archive/", "scripts/tools/refaktor/"))]
    archived = [s for s in scripts if s.rel.startswith("scripts/archive/")]
    script_stems = {Path(s.rel).stem: s.rel for s in archived}
    script_stems |= {Path(s.rel).stem: s.rel for s in scripts if s.rel.startswith("scripts/") and "/" not in s.rel[len("scripts/"):]}
    top_files = sorted(p.name for p in DATA.iterdir() if p.is_file() and not p.is_symlink())
    top_dirs = sorted(p.name for p in DATA.iterdir() if p.is_dir())
    ignored = gitignored([f"data/{n}" for n in top_files] + [f"data/{d}/" for d in top_dirs])

    all_paths = set()
    paths_by_name = defaultdict(list)
    for directory, subdirs, files in os.walk(REPO):
        rel = Path(directory).relative_to(REPO).as_posix()
        subdirs[:] = [d for d in subdirs if d not in {".git", "site", ".venv", "__pycache__"} and not (rel == "data" and d in ("checkpoints", "pool"))]
        for f in files:
            p = f if rel == "." else f"{rel}/{f}"
            all_paths.add(p)
            paths_by_name[f].append(p)
        if rel != ".":
            all_paths.add(rel)
    links = link_index(paths_by_name, all_paths)
    facts = fakta_codes()
    fams = families()

    job_args = {}
    for job_file in top_files:
        if JOB_LIST.search(job_file) and (DATA / job_file).stat().st_size < 50_000_000:
            text = (DATA / job_file).read_text(errors="replace")
            job_args[job_file] = set(re.findall(r"--[\w-]+[ =]([\w./-]+)", text))
    records = []
    for name in top_files:
        path = DATA / name
        rel = f"data/{name}"
        size = path.stat().st_size
        rec = {"jmeno": name, "velikost": size, "v_gitu": rel in tracked, "ignorovano": rel in ignored}
        if rel in added:
            rec["commit"], rec["datum"] = added[rel]
            rec["datum_zdroj"] = "git"
            rec["zmeneno"] = changed.get(rel, rec["datum"])
            if rec["commit"] == ROOT_COMMIT:
                mtime = __import__("datetime").date.fromtimestamp(path.stat().st_mtime).isoformat()
                if mtime < rec["datum"]:
                    rec["datum"], rec["datum_zdroj"] = mtime, "mtime (git: import 3. 10.)"
        else:
            rec["commit"] = ""
            rec["datum"] = __import__("datetime").date.fromtimestamp(path.stat().st_mtime).isoformat()
            rec["datum_zdroj"] = "mtime"
        writers, readers, docs, glob_readers, fstring_readers, constant_readers = [], [], [], [], [], []
        for s in scripts:
            if s.mentions(name):
                roles = s.roles(name)
                if "write" in roles:
                    writers.append(s.rel)
                if "read" in roles:
                    readers.append(s.rel)
                if roles == {"doc"}:
                    docs.append(s.rel)
            for pattern in s.glob_reads(name):
                glob_readers.append(f"{s.rel} (glob {pattern})")
            if any(pattern.match(name) for pattern in s.fstring_reads):
                fstring_readers.append(s.rel)
            for constant, strings in s.module_constants.items():
                if name in strings:
                    module = Path(s.rel).stem
                    constant_readers += [f"{u.rel} ({module}.{constant})" for u in live if u is not s and u.uses_constant(module, constant)]
        by_name = script_by_name(name, script_stems)
        if writers:
            producer, source = writers[0], "kod" if len(writers) == 1 else "kod (více: " + ", ".join(writers[1:]) + ")"
        elif by_name:
            producer, source = by_name, "jmeno"
        else:
            producer, source = "", ""
        rec["skript"] = producer
        rec["skript_zdroj"] = source
        for job_file, job_tokens in job_args.items():
            if name in job_tokens and job_file != name:
                glob_readers.append(f"data/{job_file} (argument úlohy)")
        own = set(writers) | {producer}
        rec["ctenari"] = sorted(set(r for r in readers if r not in own)) + sorted(glob_readers)
        rec["ctenari"] += sorted(f"{r} (f-string)" for r in set(fstring_readers) - own - set(readers))
        rec["ctenari"] += sorted(set(constant_readers))
        rec["cte_sam_zapisovatel"] = any(r in own for r in readers)
        rec["zminky_docstring"] = len(docs)
        rec["fakta"] = sorted({code for code, text in facts if re.search(r"(?<![\w.-])(?:data/)?%s(?![\w.-])" % re.escape(name), text)}, key=lambda c: (c[0], int(re.sub(r"\D", "", c) or 0), c))
        link = links.get(rel)
        rec["odkazy"] = link["links"] if link else 0
        rec["odkazy_rozbije"] = link["breaks"] if link else 0
        rec["odkazy_kod"] = link["code"] if link else 0
        rec["odkazy_soubory"] = dict(link["files"]) if link else {}
        rec["kod_soubory"] = dict(link["code_files"]) if link else {}
        rec["skupina"] = group_of(name)
        records.append(rec)

    hold_since = arguments.hold_since.timestamp() if arguments.hold_since else float("inf")
    for rec in records:
        classify(rec)
        if any(re.search(pattern, rec["jmeno"]) for pattern in arguments.hold) or (DATA / rec["jmeno"]).stat().st_mtime > hold_since:
            rec["hold"] = True
            rec["poznamka"] = "; ".join(x for x in (rec["poznamka"], "běžící vlna nebo nový od snímku: nepřesouvá se") if x)
    assign_families(records, fams)
    assign_targets(records)
    folders = folder_records(top_dirs, tracked, added, changed, scripts, links, facts, ignored)
    leaf_of_group = {r["skupina"]: r["cil"] for r in records if r["cil"].startswith("results/")}
    for rec in folders:
        base = re.sub(r"_\d{4}-\d{2}-\d{2}$", "", rec["jmeno"].rstrip("/"))
        if rec["cil"].startswith("results/") and base in leaf_of_group:
            rec["cil"] = leaf_of_group[base]
            rec["poznamka"] += "; obsah jde do listu souborů téže skupiny"
    write_manifest(records, folders)
    (OUT / "data_stats.json").write_text(json.dumps({"files": records, "folders": folders}, ensure_ascii=False, indent=1, default=str))


def classify(rec: dict) -> None:
    name = rec["jmeno"]
    note = []
    if POOL_SNAPSHOT.match(name):
        druh = "pool"
        note.append("provozní snímek poolu (jména strojů / front), do veřejného repa nepatří")
    elif POOL_STATE.match(name):
        druh = "pool"
        note.append("stav provozu poolu, píše ho provozní kód")
    elif DASHBOARD_PREVIEW.match(name):
        druh = "pool"
        note.append("náhled dashboardu poolu (provoz)")
    elif name.startswith("pytest_") and not name.startswith("pytest_durations"):
        druh = "odpad"
        note.append("výpis běhu testů")
    elif name.endswith(".err"):
        druh = "err"
    elif JOB_LIST.search(name) or name.endswith((".lst", ".list")):
        druh = "job_list"
    elif name in KNOWN_INPUTS or LANG_TEXTS.match(name) or name.endswith(".tar.gz"):
        druh = "input"
        note.append(KNOWN_INPUTS.get(name, "dobový text / zdroj"))
    elif name.endswith(".jsonl") and rec["cte_sam_zapisovatel"]:
        druh = "cache"
        note.append("skript ji čte i píše (mezipaměť)")
    elif rec["ignorovano"] and name.endswith((".jsonl", ".pkl")):
        druh = "cache"
    elif not rec["skript"] and rec["ctenari"]:
        druh = "input"
        note.append("výrobce nenalezen, čtou ho skripty")
    else:
        druh = "vysledek"
    if druh == "vysledek" and rec["ctenari"]:
        druh = "input"
        note.append("mezivýstup: výsledek, který čte další skript")
    rec["druh"] = druh
    rec["poznamka"] = "; ".join(note)


def assign_families(records: list[dict], fams: list) -> None:
    movable = [r for r in records if r["druh"] in ("vysledek", "err", "job_list") and not r["ctenari"] and not r.get("hold")]
    for rec in movable:
        group = rec["skupina"]
        rec["rodina"] = next((fid for fid, pattern in fams if pattern.match(group + "_")), "")
        rec["rodina_zdroj"] = "rodiny.toml" if rec["rodina"] else ""
    pooled = {r["rodina"] for r in movable if r["rodina"] and (r["druh"] in ("job_list", "err") or r["jmeno"].startswith("lamac_"))}
    for rec in movable:
        if rec["rodina"] not in pooled:
            rec["rodina"], rec["rodina_zdroj"] = "", ""
    by_script = defaultdict(set)
    for rec in movable:
        if not rec["rodina"] and rec["skript"]:
            by_script[Path(rec["skript"]).stem].add(rec["skupina"])
    for rec in movable:
        stem = Path(rec["skript"]).stem if rec["skript"] else ""
        if not rec["rodina"] and stem and len(by_script[stem]) >= 2:
            rec["rodina"], rec["rodina_zdroj"] = stem, "série skriptu"
    groups_per_family = defaultdict(set)
    for rec in movable:
        if rec["rodina"]:
            groups_per_family[rec["rodina"]].add(rec["skupina"])
    for rec in movable:
        if rec["rodina"] and len(groups_per_family[rec["rodina"]] - {rec["rodina"]}) < 2:
            rec["rodina"], rec["rodina_zdroj"] = "", ""


def assign_targets(records: list[dict]) -> None:
    leaf_date, family_date = {}, {}
    for rec in records:
        if "rodina" in rec:
            key = (rec["rodina"], rec["skupina"])
            leaf_date[key] = min(leaf_date.get(key, "9999"), rec["datum"])
    for (family, group), date in leaf_date.items():
        if family:
            family_date[family] = min(family_date.get(family, "9999"), date)
    for rec in records:
        druh = rec["druh"]
        if rec.get("hold"):
            rec["cil"] = "zustava"
        elif "rodina" in rec:
            leaf = f"{leaf_date[(rec['rodina'], rec['skupina'])]}_{rec['skupina']}/"
            wrapper = f"results/{family_date[rec['rodina']]}_{rec['rodina']}/" if rec["rodina"] else ""
            rec["cil"] = (wrapper if rec["skupina"] == rec["rodina"] else wrapper + leaf) if wrapper else f"results/{leaf}"
        elif druh == "pool":
            rec["cil"] = "zahodit" if POOL_SNAPSHOT.match(rec["jmeno"]) or DASHBOARD_PREVIEW.match(rec["jmeno"]) else "zustava"
        elif druh == "odpad":
            rec["cil"] = "zahodit"
        else:
            rec["cil"] = "zustava"
        rec.setdefault("rodina", "")


def folder_records(top_dirs, tracked, added, changed, scripts, links, facts, ignored) -> list[dict]:
    out = []
    for name in top_dirs:
        path = DATA / name
        rec = {"jmeno": name + "/"}
        if name in ("checkpoints", "pool"):
            count = sum(1 for _ in os.scandir(path))
        else:
            count = sum(len(files) for _, _, files in os.walk(path))
        rec["souboru"] = count
        rec["velikost"] = int(subprocess.run(["du", "-sb", str(path)], capture_output=True, text=True).stdout.split()[0])
        inside = [p for p in tracked if p.startswith(f"data/{name}/")]
        rec["v_gitu"] = len(inside)
        rec["ignorovano"] = f"data/{name}/" in ignored
        commits = sorted((added[p][1], added[p][0]) for p in inside if p in added)
        if commits:
            rec["datum"], rec["commit"], rec["datum_zdroj"] = commits[0][0], commits[0][1], "git"
        else:
            import datetime
            rec["datum"], rec["commit"], rec["datum_zdroj"] = datetime.date.fromtimestamp(path.stat().st_mtime).isoformat(), "", "mtime"
        pattern = re.compile(r"""(?<![\w-])(?:data/)?%s/[\w{*]|(?:DATA|\bdata|Path\(|ROOT)\s*/?\s*\(?\s*["']%s["']""" % (re.escape(name), re.escape(name)))
        stem_script = next((s.rel for s in scripts if Path(s.rel).stem == name and s.rel.count("/") == 1), "")
        naming = [s for s in scripts if pattern.search(s.text) and s.rel != stem_script]
        roles = {s.rel: s.roles(name) for s in naming}
        writers = sorted(rel for rel, r in roles.items() if "write" in r)
        readers = sorted(rel for rel, r in roles.items() if "read" in r and "write" not in r)
        rec["ctenari"] = readers
        if not stem_script and writers:
            stem_script = writers[0]
        rec["skript"] = stem_script
        rec["odkazy"] = sum(v["links"] for k, v in links.items() if k == f"data/{name}" or k.startswith(f"data/{name}/"))
        rec["odkazy_rozbije"] = sum(v["breaks"] for k, v in links.items() if k == f"data/{name}" or k.startswith(f"data/{name}/"))
        files = defaultdict(int)
        for k, v in links.items():
            if k == f"data/{name}" or k.startswith(f"data/{name}/"):
                for f, c in v["files"].items():
                    files[f] += c
        rec["odkazy_soubory"] = dict(files)
        rec["fakta"] = sorted({code for code, text in facts if re.search(r"(?<![\w-])(?:data/)?%s/" % re.escape(name), text)})
        if name in FOLDERS:
            rec["druh"], rec["cil"], rec["poznamka"] = FOLDERS[name]
        else:
            m = re.match(r"^(.*)_(\d{4}-\d{2}-\d{2})$", name)
            if m:
                rec["druh"], rec["cil"], rec["poznamka"] = "vysledek", f"results/{m.group(2)}_{m.group(1)}/", "už datovaná složka"
            else:
                rec["druh"], rec["cil"], rec["poznamka"] = "vysledek", f"results/{rec['datum']}_{name}/", "složka výstupů jednoho pokusu (odhad)"
            if readers and rec["druh"] == "vysledek":
                rec["druh"], rec["cil"] = "input", "zustava"
                rec["poznamka"] += f"; mezivýstup: čte ji {len(readers)} skriptů"
        out.append(rec)
    return out


def toml_value(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, dict):
        return "{ " + ", ".join(f"{json.dumps(k, ensure_ascii=False)} = {toml_value(v)}" for k, v in value.items()) + " }"
    return json.dumps(value, ensure_ascii=False)


def write_manifest(records: list[dict], folders: list[dict]) -> None:
    file_fields = ["jmeno", "druh", "cil", "git", "rodina", "skupina", "datum", "datum_zdroj", "commit", "skript", "skript_zdroj", "fakta", "odkazy", "odkazy_rozbije", "ctenari", "velikost", "v_gitu", "poznamka"]
    folder_fields = ["jmeno", "druh", "cil", "git", "datum", "datum_zdroj", "commit", "skript", "fakta", "odkazy", "odkazy_rozbije", "ctenari", "souboru", "velikost", "v_gitu", "poznamka"]
    decide_git(records, folders)
    head = git("rev-parse", "--short=8", "HEAD").strip()
    taken = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [HEADER.strip(), f"# Stav: data/ hlavního stromu na HEAD {head}, {taken}.", ""]
    for rec in records:
        lines.append("[[soubor]]")
        lines += [f"{f} = {toml_value(rec.get(f, ''))}" for f in file_fields]
        lines.append("")
    for rec in folders:
        lines.append("[[slozka]]")
        lines += [f"{f} = {toml_value(rec.get(f, ''))}" for f in folder_fields]
        lines.append("")
    text = "\n".join(lines)
    tomllib.loads(text)
    (OUT / "data_manifest.toml").write_text(text, encoding="utf-8")


SMALL = 1_000_000
INFRA = re.compile(r"rpi5|rfoxstaging|shoggden|bherzet|rfoxplayground|api\.rfox|storage\.rfox|/root/|/home/\w+|\bt14\b|2a03:")


def decide_git(records: list[dict], folders: list[dict]) -> None:
    """
    Out of git goes only what grows or is generated again: results whose leaf is over 1 MB, caches, the pool's
    state; tracked inputs, job lists and folders staying in place stay tracked, untracked ones stay untracked.
    A file not yet tracked that names machines does not go in.
    """
    leaf_size = defaultdict(int)
    for rec in records + folders:
        if rec["cil"].startswith("results/"):
            leaf_size[rec["cil"]] += rec["velikost"]
    for rec in records:
        if rec["cil"].startswith("results/"):
            rec["git"] = "ano" if leaf_size[rec["cil"]] <= SMALL else "ne"
        elif rec["druh"] in ("cache", "pool", "odpad") or rec["cil"] == "zahodit":
            rec["git"] = "ne"
        else:
            rec["git"] = "ano" if rec["v_gitu"] else "ne"
        if rec["git"] == "ano" and not rec["v_gitu"] and INFRA.search((DATA / rec["jmeno"]).read_text(errors="replace")):
            rec["git"] = "ne"
            rec["poznamka"] = "; ".join(x for x in (rec["poznamka"], "obsahuje cesty nebo jména strojů, do veřejného repa ne") if x)
    for rec in folders:
        if rec["cil"].startswith("results/"):
            rec["git"] = "ano" if leaf_size[rec["cil"]] <= SMALL else "ne"
        elif rec["druh"] in ("cache", "pool", "odpad") or rec["cil"] == "zahodit":
            rec["git"] = "ne"
        else:
            rec["git"] = "ano" if rec["v_gitu"] else "ne"


ROOT_COMMIT = ""

HEADER = '''
# data_manifest.toml: inventura data/ pro reorganizaci (fáze D1: podle ní se přesouvá).
# Vygenerováno scripts/tools/refaktor/data_manifest.py (kontrola data_manifest_check.py vypisuje samé nuly); ručně se nic neopravuje.
# [[soubor]] = soubor na toplevelu data/, [[slozka]] = podsložka data/.
# Pole:
#   jmeno           jméno souboru (u složky s lomítkem)
#   druh            input / vysledek / cache / pool / job_list / err / odpad
#   cil             místo (u složky: kam jde její obsah): results/YYYY-MM-DD_<skupina>/ nebo results/YYYY-MM-DD_<rodina>/YYYY-MM-DD_<skupina>/,
#                   zustava (beze změny: vstupy, cache, job listy a cokoli se čtenářem, provoz poolu), zahodit (provozní snímek, odpad)
#   git             ano / ne: stav v gitu po reorganizaci; ven jen co roste nebo se přegenerovává (list results/ nad 1 MB,
#                   cache, provoz poolu); co zůstává na místě, drží dnešní stav; neverzovaný soubor se jmény strojů dovnitř ne
#   rodina          obal více běhů: id z docs/distributed/rodiny/rodiny.toml (první vzor, který sedí na skupina + "_"),
#                   jinak série téhož skriptu; prázdné = samostatná složka (rodina s jedinou skupinou se neobaluje)
#   skupina         výpisy jednoho pokusu (run + err + png + tsv + job list) = jedna listová složka results/
#   datum           git: datum commitu, který soubor přidal; neverzované: mtime (datum_zdroj); datum listu = nejstarší soubor
#   commit          commit, který soubor přidal (prázdné = neverzovaný)
#   skript          výrobce: zápis v kódu / docstring "> jmeno" (skript_zdroj = kod) nebo nejdelší scripts/<prefix>.py (jmeno)
#   fakta           kódy z docs/FACTS.md a docs/fakta/fakta.toml, jejichž řádek soubor jmenuje
#   odkazy          markdown odkazy na soubor v .md/.toml mimo site/ a docs/archiv/;
#                   odkazy_rozbije = kolik z nich jde přes cestu se složkou (holé jméno build_site najde i po přesunu)
#   ctenari         skripty a testy, které soubor ČTOU (jméno v kódu mimo docstring bez zápisu, literální glob, hodnota volby
#                   v docstringovém příkazu, argument řádku v job listu, f-string živého kódu na čtecím řádku, modulová
#                   konstanta, kterou jiný soubor používá jako modul.KONSTANTA); bez výrobce.
#   velikost        bajty; v_gitu = verzovaný dnes
'''


if __name__ == "__main__":
    main()
