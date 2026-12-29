"""
The collector of the battery: the Results of one run into one folder of data/results/,

    YYYY-MM-DD_analysis_<transcription>_<alphabet>/
        analysis_results.toml   every Result whole, for the agents (box.result.load reads it back)
        analysis.md             one sentence per analysis for RemoteFox, the control with it; on top what moved
                                against the previous run (the old number -> the new one)
        README.md               the ```toml header of every result folder (results_readme catalog reads it)
        <analysis>_run.txt      the printout of every analysis (written by the battery while it runs)

The previous run is, in this order: the analysis_results.toml already in the folder (a rerun the same day), the
latest run of the same transcription and alphabet, the latest battery run of any (by run.started, not by name).
"""

from __future__ import annotations

import json
import math
import tomllib
import datetime
import dataclasses
from pathlib import Path

from box.result.result import Check
from box.result.margin import Bound
from box.result.margin import MARGIN
from box.result.result import czech
from box.result.result import Number
from box.result.result import Result
from box.result.result import BORDERLINE
from box.result.result import CHECK_FAILED
from box.result.result import CRASHED
from box.result.result import DESCRIPTION
from box.result.result import NO_DECIDING_NUMBER
from box.result.result import UNREPEATED
from box.result.result import WITH_MARGIN

TOML = "analysis_results.toml"
MARKDOWN = "analysis.md"
README = "README.md"
PREFIX = "_analysis_"
SHOWN_MOVES = 4
TIMED_RUN = {"started", "seconds", "previous"}
TIMED_RESULT = {"started", "seconds"}
TRANSCRIPTION_WORDS = {"remotefox": "his reading where he read the page (f49v, f66r), ZL elsewhere", "zl": "ZL everywhere"}


def folder_name(day: datetime.date, transcription: str, alphabet: str) -> str:
    """YYYY-MM-DD_analysis_<transcription>_<alphabet>, the profile name made safe for a path (+ = | to -)."""
    safe = alphabet.replace("+", "-").replace("=", "-").replace("|", "-")
    return f"{day.isoformat()}{PREFIX}{transcription}_{safe}"


def previous_run(results: Path, folder: Path) -> Path | None:
    """The analysis_results.toml to diff against (see the module), or None for the first run."""
    if (folder / TOML).exists():
        return folder / TOML

    setting = folder.name.split(PREFIX, 1)[1]
    earlier = sorted((path for path in results.glob(f"*{PREFIX}*/{TOML}") if path.parent != folder), key=started)
    same = [path for path in earlier if path.parent.name.split(PREFIX, 1)[1] == setting]
    if same:
        return same[-1]
    return earlier[-1] if earlier else None


def started(path: Path) -> str:
    """When the run of an analysis_results.toml started (its run.started, sortable as written)."""
    return tomllib.loads(path.read_text(encoding="utf-8"))["run"]["started"]


def load(path: Path) -> tuple[dict, list[Result]]:
    """The run header and the Results of an analysis_results.toml."""
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    return data["run"], [Result.from_dict(result) for result in data.get("result", [])]


def differences(first: Path, second: Path) -> list[str]:
    """
    What differs between two analysis_results.toml besides the time of the run (TIMED): one line per key, empty when
    the two runs said the same, number for number to the last bit. Two runs of one setting must give none.
    """
    run_a, results_a = load(first)
    run_b, results_b = load(second)
    keys = sorted((set(run_a) | set(run_b)) - TIMED_RUN)
    out = [f"run.{key}: {run_a.get(key)!r} -> {run_b.get(key)!r}" for key in keys if run_a.get(key) != run_b.get(key)]
    by_name = {found.name: found for found in results_b}
    for found in results_a:
        other = by_name.pop(found.name, None)
        if other is None:
            out.append(f"{found.name}: only in {first}")
            continue

        a, b = untimed(found), untimed(other)
        out += [f"{found.name}.{key}: {a[key]!r} -> {b[key]!r}" for key in a if repr(a[key]) != repr(b[key])]
    out += [f"{name}: only in {second}" for name in by_name]
    return out


def untimed(found: Result) -> dict:
    return {key: value for key, value in found.as_dict().items() if key not in TIMED_RESULT}


def write(folder: Path, run: dict, results: list[Result], previous: Path | None) -> None:
    """analysis_results.toml, analysis.md and README.md of one run; previous is read before anything is written."""
    old = load(previous) if previous else None
    folder.mkdir(parents=True, exist_ok=True)
    run = dict(run, previous=previous.parent.name if previous else "")
    toml = to_toml(run, results)
    tomllib.loads(toml)
    (folder / TOML).write_text(toml, encoding="utf-8")
    (folder / MARKDOWN).write_text(markdown(run, results, old), encoding="utf-8")
    (folder / README).write_text(readme(folder, run, results), encoding="utf-8")


def markdown(run: dict, results: list[Result], old: tuple[dict, list[Result]] | None) -> str:
    lines = [
        f"# Battery of analyses: {run['transcription']}, alphabet {run['alphabet']}",
        "",
        header_sentence(run, results),
        "",
    ]
    if run.get("skipped"):
        lines += [f"Skipped under the alphabet {run['alphabet']} because they read written EVA or the atlas in a fixed reading and the alphabet profile does not concern them (their numbers are in the run under canon): {', '.join(run['skipped'])}.", ""]
    if old is None:
        lines += ["The first run of the battery: nothing to compare with.", ""]
    else:
        against = run["previous"]
        lines += [f"## What changed against the run {against}", ""]
        lines += changes(old[1], results, run.get("skipped", ()))
        lines.append("")
    lines += ["## Results", ""]
    lines += [said(result) for result in results]
    return "\n".join(lines) + "\n"


def header_sentence(run: dict, results: list[Result]) -> str:
    seconds = sum(r.seconds for r in results if not math.isnan(r.seconds))
    failed = sum(1 for r in results if control_failed(r))
    broken = sum(1 for r in results if r.verdict == CRASHED)
    sentence = (
        f"Run {run['started']} (commit `{run['commit']}`), {len(results)} analyses in {duration(seconds)}"
        f"{', light ones only (--fast)' if run.get('fast') else ''}. Text: {TRANSCRIPTION_WORDS.get(run['transcription'], run['transcription'])}; "
        f"alphabet {run['alphabet']} (sha256 {run['alphabet_sha'][:12]})."
    )
    if failed or broken:
        sentence += f" The check failed in {failed}, {broken} crashed: their numbers are not a fact."
    borderline = sum(1 for r in results if r.verdict in (BORDERLINE, UNREPEATED))
    if borderline:
        sentence += f" Borderline {borderline}: the check stands near its threshold, their result is not a fact."
    sentence += f" A check holds only when it passes with a margin (the deciding number at least {czech(MARGIN)} σ from the threshold), or on the line in most of 5 independent draws; the latter is \"borderline\", not a fact."
    return sentence + f" The whole printout of every analysis lies beside it as `<name>_run.txt`, the numbers for the agents in `{TOML}`."


def changes(old: list[Result], new: list[Result], skipped=()) -> list[str]:
    """One line per analysis whose number, verdict or control moved; the unmoved in one line at the end."""
    before = {result.name: result for result in old if result.name not in skipped}
    lines, still = [], []
    for result in new:
        was = before.pop(result.name, None)
        if was is None:
            lines.append(f"- **{result.title}:** new in the battery.")
            continue

        moved = moved_numbers(was, result)
        if len(moved) > SHOWN_MOVES:
            moved = moved[:SHOWN_MOVES] + [f"and {len(moved) - SHOWN_MOVES} more numbers (in {TOML})"]
        if was.verdict != result.verdict:
            moved.append(f"verdict {was.verdict} → {result.verdict}")
        if was.check.passed != result.check.passed:
            moved.append(f"check {control_word(was.check.passed)} → {control_word(result.check.passed)}")
        if moved:
            lines.append(f"- **{result.title}:** " + "; ".join(moved) + ".")
        else:
            still.append(result.title)
    lines += [f"- **{result.title}:** missing from this run." for result in before.values()]
    if still:
        lines.append(f"- Unchanged ({len(still)}): {', '.join(still)}.")
    return lines


def moved_numbers(old: Result, new: Result) -> list[str]:
    was = {number.name: number for number in (*old.numbers, *old.check.numbers)}
    out = []
    for number in (*new.numbers, *new.check.numbers):
        before = was.get(number.name)
        if before is None:
            out.append(f"{number.label or number.name} now {czech(number.value)}{unit(number)}")
        elif czech(before.value) != czech(number.value):
            out.append(f"{number.label or number.name} {czech(before.value)} → {czech(number.value)}{unit(number)}")
    return out


def said(result: Result) -> str:
    """The sentence of one analysis: title, FAKTA codes, verdict, the sentence, the control."""
    codes = f" ({', '.join(result.facts)})" if result.facts else ""
    if result.verdict == CRASHED:
        return f"- ✖ **{result.title}**{codes}: crashed, no result; the error is in `{result.log}`."
    check = result.check
    failed = control_failed(result)
    borderline = result.verdict in (BORDERLINE, UNREPEATED)
    mark = "⚠ " if failed else "◐ " if borderline else ""
    word = f"{result.verdict}, not a fact" if borderline else result.verdict
    control = f" Check: {check.what}" if check.what else ""
    flag = " The check failed, the numbers are not a fact." if failed else ""
    return f"- {mark}**{result.title}**{codes}, {word}: {result.sentence}{control}{margin_said(result)}{flag}"


def control_failed(result: Result) -> bool:
    """The control failed: by the borderline rule, or plainly (not near the threshold, or no margin measured)."""
    if result.verdict in (BORDERLINE, UNREPEATED):
        return False
    return result.verdict == CHECK_FAILED or result.check.passed is False


def margin_said(result: Result) -> str:
    """What the battery's borderline rule found; empty for a control with a margin or none."""
    check = result.check
    if check.standing == NO_DECIDING_NUMBER:
        return " The margin of the check is not measured (the analysis gives no deciding number)."
    if check.standing in ("", WITH_MARGIN):
        return ""

    nearest = check.nearest()
    where = f" The check is on the boundary: {nearest.label or nearest.name} {czech(nearest.value)} against the threshold {nearest.op} {czech(nearest.threshold)}, margin {czech(check.margin())} σ (with a margin only from {czech(MARGIN)} σ)"
    own = f"; in the registered draw the analysis said \"{result.analysis_verdict}\""
    if check.standing == UNREPEATED:
        return f"{where}; an expensive analysis, the draws were not repeated: borderline, not a fact{own}."
    times = sum(check.repeats)
    if check.standing == BORDERLINE:
        return f"{where}; in {len(check.repeats)} independent draws it passed {times}×: borderline, not a fact{own}."
    return f"{where}; in {len(check.repeats)} independent draws it passed only {times}×{own}."


def readme(folder: Path, run: dict, results: list[Result]) -> str:
    facts = list(dict.fromkeys(code for result in results for code in result.facts))
    header = {
        "name": folder.name.split("_", 1)[1],
        "date": run["date"],
        "datum_zdroj": "battery run",
        "family": "",
        "what": f"Battery of analyses ({len(results)}), text {run['transcription']}, alphabet {run['alphabet']}",
        "question": "The current view of the manuscript through the analyses: every analysis in one sentence with its check, the changes against the last run.",
        "measure": "each analysis its own (analysis_results.toml)",
        "null": "each analysis its own",
        "control": f"per analysis; failed in {sum(1 for r in results if control_failed(r))} of {len(results)}, borderline in {sum(1 for r in results if r.verdict in (BORDERLINE, UNREPEATED))}",
        "script": "scripts/analysis/run_all.py",
        "scripts": ["scripts/analysis/run_all.py", *sorted({result.script for result in results if result.script})],
        "commit": run["commit"],
        "verdict": DESCRIPTION,
        "result": f"{len(results)} analyses, overview in {MARKDOWN}",
        "zdroj_vysledku": MARKDOWN,
        "facts": facts,
        "files": [TOML, MARKDOWN, *(result.log for result in results if result.log)],
        "data_in_git": True,
        "filled": "battery",
    }
    body = "\n".join(f"{key} = {toml_value(value)}" for key, value in header.items())
    title = folder.name.replace("_", " ", 1)
    return f"# {title}\n\n```toml\n{body}\n```\n\nOverview for RemoteFox: [{MARKDOWN}]({MARKDOWN}). Numbers for the agents: [{TOML}]({TOML}).\n"


def to_toml(run: dict, results: list[Result]) -> str:
    lines = ["[run]", *(f"{key} = {toml_value(value)}" for key, value in run.items())]
    for result in results:
        lines += ["", "[[result]]"]
        for key, value in dataclasses.asdict(result).items():
            if key in ("numbers", "check"):
                continue
            lines.append(f"{key} = {toml_value(value)}")
        lines.append(f"check = {inline_check(result.check)}")
        lines.append("numbers = [")
        lines += [f"  {inline_table(number)}," for number in result.numbers]
        lines.append("]")
    return "\n".join(lines) + "\n"


def inline_check(check: Check) -> str:
    passed = "" if check.passed is None else f"passed = {toml_value(check.passed)}, "
    numbers = ", ".join(inline_table(number) for number in check.numbers)
    bounds = ", ".join(inline_table(found) for found in check.bounds)
    rest = f"standing = {toml_value(check.standing)}, margin = {toml_value(check.margin())}, bounds = [{bounds}], repeats = {toml_value(check.repeats)}, repeat_margins = {toml_value(check.repeat_margins)}"
    return f"{{ {passed}what = {toml_value(check.what)}, numbers = [{numbers}], {rest} }}"


def inline_table(record: Number | Bound) -> str:
    return "{ " + ", ".join(f"{key} = {toml_value(value)}" for key, value in dataclasses.asdict(record).items()) + " }"


def toml_value(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        return "nan" if math.isnan(value) else ("inf" if value > 0 else "-inf") if math.isinf(value) else repr(float(value))
    if isinstance(value, datetime.date):
        return value.isoformat()
    if isinstance(value, (list, tuple)):
        return "[" + ", ".join(toml_value(item) for item in value) + "]"
    return json.dumps(value, ensure_ascii=False)


def control_word(passed: bool | None) -> str:
    return "none" if passed is None else "passed" if passed else "failed"


def unit(number: Number) -> str:
    return f" {number.unit}" if number.unit else ""


def duration(seconds: float) -> str:
    minutes = round(seconds / 60)
    return f"{seconds:.0f} s" if seconds < 90 else f"{minutes} min"
