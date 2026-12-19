"""
Does a narrow gap tell the reader to keep moving?

Count forced actions at ZL pairs under I592 and I594. Compare the uncertain
fraction on C-only and A-only sites with the expectation under exchange
within matched groups. Check that IT joins more ZL commas on lines with
identical concatenated spellings. Compare whole-line readings when the
comma is an instruction. See cue_plan.md for exclusions and scan checks.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_plain_gap/cues.py
"""

from __future__ import annotations

import math
import argparse

from motion import HERE
from motion import emit
from motion import read
from survey import Line
from survey import save
from pathlib import Path
from transfer import outside
from survey import paragraphs
from typing import NamedTuple
from collections import Counter
from functools import lru_cache
from itertools import accumulate
from collections import defaultdict


class Boundary(NamedTuple):
    loc: str
    i: int
    left: str
    right: str
    comma: bool
    joined: bool | None
    status: str


def sample(rows: dict[str, Line]) -> dict[str, Line]:
    return {
        loc: line
        for loc, line in rows.items()
        if outside(loc) and not loc.startswith(("f54r.", "f54v.")) and len(line.words) >= 2
    }


def joins(line: Line, other: Line | None) -> dict[int, bool]:
    """Only compare exact offsets on spelling-identical lines with no illustration break."""
    if other is None or "/" in line.breaks or "/" in other.breaks:
        return {}

    if "".join(line.words) != "".join(other.words):
        return {}

    breaks = set(accumulate(map(len, other.words)))
    return {i: offset not in breaks for i, offset in enumerate(accumulate(map(len, line.words[:-1])), 1)}


@lru_cache(maxsize=60000)
def pair(left: str, right: str, following: str, narrow: bool) -> tuple[str, str]:
    """Take a union of possible actions. Continuing is independent of the initial phase."""
    zero = {p.gaps for p in read((left, right), narrow=narrow, following=following)}
    possible = set(zero)
    for phase in range(1, 17):
        if "A" in possible:
            break

        possible.update(p.gaps for p in read((left, right), phase, narrow=narrow, following=following))

    assert ("C" in possible) == ("C" in zero)
    return "".join(sorted(zero)) or "-", "".join(sorted(possible)) or "-"


def boundaries(zl: dict[str, Line], it: dict[str, Line], narrow: bool, any_phase: bool) -> list[Boundary]:
    result = []
    for loc, line in zl.items():
        joined = joins(line, it.get(loc))
        for i in range(1, len(line.words)):
            if line.breaks[i] not in (" ", ","):
                continue

            left, right = line.words[i - 1 : i + 1]
            following = line.words[i + 1][0] if i + 1 < len(line.words) else ""
            status = pair(left, right, following, narrow)[any_phase]
            result.append(Boundary(loc, i, left, right, line.breaks[i] == ",", joined.get(i), status))

    return result


def compare(rows: list[Boundary]) -> list[dict]:
    outcome = []
    for action in ("A", "C", "AC", "-", "all"):
        sites = [b for b in rows if action == "all" or b.status == action]
        for kind in ("firm", "comma"):
            subset = [b for b in sites if b.comma == (kind == "comma")]
            outcome.append(
                {
                    "action": action,
                    "gap": kind,
                    "sites": len(subset),
                    "types": len({(b.left, b.right) for b in subset}),
                    "comparable": sum(b.joined is not None for b in subset),
                    "joined": sum(b.joined is True for b in subset),
                }
            )

    return outcome


def matched(rows: list[Boundary]) -> list[dict]:
    """Conditional mean under permutations, plus the size of the informative comparison."""
    reports = []
    for match, key in (
        ("all", lambda b: ()),
        ("line", lambda b: b.loc),
        ("left", lambda b: b.left),
        ("right", lambda b: b.right),
        ("edges", lambda b: (b.left[-1], b.right[0], len(b.left), len(b.right))),
    ):
        buckets = defaultdict(Counter)
        for b in rows:
            if b.status in ("A", "C"):
                buckets[key(b)][b.status, b.comma] += 1

        groups = observations = obs_c = obs_a = n_c = n_a = 0
        exp_c = variance = 0.0
        for counts in buckets.values():
            n = sum(counts.values())
            commas = counts["C", True] + counts["A", True]
            continuous = counts["C", False] + counts["C", True]
            if not (0 < commas < n and 0 < continuous < n):
                continue

            groups += 1
            observations += n
            n_c += continuous
            n_a += n - continuous
            obs_c += counts["C", True]
            obs_a += counts["A", True]
            exp_c += continuous * commas / n
            variance += continuous * (n - continuous) * commas * (n - commas) / (n * n * (n - 1))

        reports.append(
            {
                "match": match,
                "groups": groups,
                "observations": observations,
                "c_only": n_c,
                "a_only": n_a,
                "c_commas": obs_c,
                "a_commas": obs_a,
                "expected_c": round(exp_c, 3),
                "sd": round(math.sqrt(variance), 3),
            }
        )

    return reports


def lines(zl: dict[str, Line], narrow: bool) -> list[dict]:
    totals = defaultdict(Counter)
    for line in zl.values():
        actions = "".join("C" if sep == "," else "A" for sep in line.breaks[1:])
        valid = []
        for p in read(line.words, narrow=narrow):
            if any(a == "C" and b == "/" for a, b in zip(p.gaps, line.breaks[1:], strict=True)):
                continue

            assert emit(p.start, p.groups, p.gaps, narrow=narrow) == (line.words, p.end)
            valid.append(p)

        fixed = [p for p in valid if "C" not in p.gaps]
        for name, paths in (
            ("active", fixed),
            ("required", [p for p in valid if p.gaps == actions]),
            (
                "optional_commas",
                [p for p in valid if all(a != "C" or b == "C" for a, b in zip(p.gaps, actions, strict=True))],
            ),
            ("optional_all", valid),
        ):
            for scope in ("all", "with_comma" if "C" in actions else "without_comma"):
                totals[name, scope].update(
                    tested=1,
                    readable=int(bool(paths)),
                    unique_route=int(len(paths) == 1),
                    unique_input=int(len({p.letters for p in paths}) == 1),
                    lost=int(bool(fixed) and not paths),
                    gained=int(not fixed and bool(paths)),
                )

    return [dict(policy=name, scope=scope, **c) for (name, scope), c in sorted(totals.items())]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    zl = sample(paragraphs("zl"))
    it = paragraphs("it")
    tab, info, complete = [], [], []
    for narrow in (False, True):
        rule = "I594" if narrow else "I592"
        complete.extend(dict(rule=rule, **r) for r in lines(zl, narrow))
        for any_phase in (False, True):
            rows = boundaries(zl, it, narrow, any_phase)
            label = {"rule": rule, "phases": "all" if any_phase else "zero"}
            tab.extend(dict(**label, **r) for r in compare(rows))
            info.extend(dict(**label, **r) for r in matched(rows))
            print(label, Counter((r.status, r.comma) for r in rows))

    save(args.out / "cues.tsv", tab)
    save(args.out / "matched.tsv", info)
    save(args.out / "lines.tsv", complete)


if __name__ == "__main__":
    main()
