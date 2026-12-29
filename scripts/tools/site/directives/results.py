"""
{results}, view `vety`: the runs of data/results/ as sentences from the headers of their READMEs (the first ```toml
block, read by the parser of tools.refaktor.results_readme), by day, newest first: what the run is, its verdict in a
word, its FAKTA codes and a link to the README. Runs whose result is not written go to a folded section at the bottom,
the runs of one family there as one line. Arguments: the filters `od` (the first day, "YYYY-MM-DD") and `rodina` (one
or a list of family ids).
"""

from __future__ import annotations

import datetime
import posixpath
from pathlib import Path
from dataclasses import dataclass
from collections import defaultdict

from tools.site import config
from tools.site.markdown import TOGGLE
from tools.site.directives.rows import as_list
from tools.refaktor.results_readme import NOT_WRITTEN
from tools.refaktor.results_readme import NOT_WRITTEN_FORMS
from tools.refaktor.results_readme import parse_header
from tools.site.directives.rows import check_arguments

ARGUMENTS = {"od", "rodina"}
RESULTS = Path("data/results")
BRIEF = 110


def depends(args: dict) -> list[Path]:
    check_arguments(args, ARGUMENTS)
    folder = config.ROOT / RESULTS
    readmes = sorted(folder.glob("*/README.md")) + sorted(folder.glob("*/*/README.md"))
    return [readme.relative_to(config.ROOT) for readme in readmes]


def render(args: dict, data: dict[Path, str]) -> str:
    runs = select_runs(read_runs(data), args)
    heading = "#" * min(args["_heading_level"] + 1, 6)
    written = defaultdict(list)
    unwritten = []
    for run in runs:
        if run.header.get("result", NOT_WRITTEN) in NOT_WRITTEN_FORMS:
            unwritten.append(run)
        else:
            written[run.day].append(run)

    lines = []
    for day in sorted(written, reverse=True):
        lines += ["", f"{heading} {day_label(day)}", ""]
        lines += [sentence(same) for same in same_sentences(written[day])]
    if unwritten:
        lines += ["", f"{heading} Without a written result", ""]
        lines += [f"{TOGGLE} {count_of_runs(len(unwritten))} whose README has neither a result nor a verdict", ""]
        lines += unwritten_lines(unwritten)

    return "\n".join(lines).lstrip("\n") + "\n"


@dataclass
class Run:
    folder: str
    day: str
    header: dict

    @property
    def readme(self) -> str:
        return f"{RESULTS.as_posix()}/{self.folder}/README.md"


def read_runs(data: dict[Path, str]) -> list[Run]:
    """Every run with its header; the READMEs of family wrappers are no runs."""
    runs = []
    for path, text in data.items():
        header = parse_header(text, path.as_posix())
        if header is None:
            raise ValueError(f"{path.as_posix()}: no ```toml header")
        if isinstance(header.get("family"), dict):
            continue

        folder = path.parent.relative_to(RESULTS).as_posix()
        runs.append(Run(folder=folder, day=str(header["date"]), header=header))

    return runs


def select_runs(runs: list[Run], args: dict) -> list[Run]:
    first_day = str(args.get("od", ""))
    families = as_list(args["rodina"]) if "rodina" in args else None
    chosen = [
        run for run in runs if run.day >= first_day and (families is None or run.header.get("family") in families)
    ]
    if not chosen:
        filters = {name: value for name, value in args.items() if not name.startswith("_")}
        raise ValueError(f"the filter {filters} chooses no run of {RESULTS.as_posix()}")

    return chosen


MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def day_label(day: str) -> str:
    date = datetime.date.fromisoformat(day)
    return f"{date.day} {MONTHS[date.month - 1]}"


def same_sentences(runs: list[Run]) -> list[list[Run]]:
    """Runs of one day that would read the same (what, verdict, FAKTA), together, in the order of their folders."""
    together = defaultdict(list)
    for run in sorted(runs, key=lambda run: run.folder):
        header = run.header
        together[what_of(run), header.get("verdict"), tuple(header.get("facts", []))].append(run)

    return list(together.values())


def sentence(runs: list[Run]) -> str:
    """One sentence for runs that read the same; the link of each is the name of its run when there are more."""
    header = runs[0].header
    verdict = f"**{header['verdict']}**" if header.get("verdict") else "no verdict"
    codes = header.get("facts", [])
    facts = f"; FAKTA {', '.join(codes)}" if codes else ""
    if len(runs) == 1:
        links = f"[README]({runs[0].readme})"
    else:
        links = "README " + ", ".join(f"[{name_of(run)}]({run.readme})" for run in runs)
    return f"- {what_of(runs[0])} — {verdict}{facts} · {links}"


def name_of(run: Run) -> str:
    return run.header.get("name", posixpath.basename(run.folder))


def what_of(run: Run) -> str:
    what = run.header.get("what", NOT_WRITTEN)
    if what in NOT_WRITTEN_FORMS:
        return f"`{name_of(run)}`"

    return brief(what)


def brief(text: str, limit: int = BRIEF) -> str:
    """The text cut at a word near the limit, never inside a code span."""
    text = " ".join(text.split())
    if len(text) <= limit:
        return text

    cut = text[:limit].rsplit(" ", 1)[0]
    if cut.count("`") % 2:
        cut = cut[: cut.rindex("`")]
    return cut.rstrip(" ,;:—-") + " …"


def unwritten_lines(runs: list[Run]) -> list[str]:
    """
    One line for a run on its own and one for all the runs of a family wrapper, newest first.
    """
    by_wrapper = defaultdict(list)
    for run in runs:
        by_wrapper[posixpath.dirname(run.folder)].append(run)

    dated = []
    for wrapper, members in by_wrapper.items():
        if wrapper and len(members) > 1:
            last = max(run.day for run in members)
            family = members[0].header.get("family") or posixpath.basename(wrapper)
            readme = f"{RESULTS.as_posix()}/{wrapper}/README.md"
            line = f"- **{day_label(last)}** · family `{family}`: {count_of_runs(len(members))} · [README]({readme})"
            dated.append((last, wrapper, line))
            continue

        for run in members:
            dated.append((run.day, run.folder, f"- **{day_label(run.day)}** · {what_of(run)} · [README]({run.readme})"))

    return [line for _, _, line in sorted(dated, key=lambda item: (item[0], item[1]), reverse=True)]


def count_of_runs(count: int) -> str:
    return "1 run" if count == 1 else f"{count} runs"
