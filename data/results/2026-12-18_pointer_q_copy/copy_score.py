"""
Cost of locally reversible q spellings on I594 active spans.

Keep the same starts, follower, clipping and data as the gap experiment.
Compare I586 to three constants, expansion alone, unguarded contraction
and the proposed rule. Shuffle word order on each side of an illustration.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_q_copy/copy_score.py
"""

from __future__ import annotations

import sys
import argparse

from q_copy import arm
from q_copy import HERE
from q_copy import read
from pathlib import Path
from q_copy import Words
from q_copy import entry
from q_copy import DELAYS
from q_copy import options
from collections import Counter
from functools import lru_cache
from q_copy import ALL as METHODS
from collections import defaultdict

sys.path.insert(0, str(HERE.parent / "2026-12-18_pointer_plain_gap"))

from survey import Line
from survey import save
from narrow import CASES
from narrow import minimal
from motion import contacts
from transfer import outside
from survey import paragraphs
from survey import shuffle_line
from turn_survey import transfer


@lru_cache(maxsize=32000)
def paths(ws: Words, method: str) -> int:
    """Merge states only after a word. Active entry does not use the last input."""
    if len(ws) == 1:
        return len(options(ws[0], method))

    states = {(0, 0): 1}
    for i, w in enumerate(ws):
        next_sign = ws[i + 1][0] if i + 1 < len(ws) else ""
        choices = options(w, method, next_sign)
        if not choices:
            return 0

        new = Counter()
        for (p, v), n in states.items():
            for a, xs in choices:
                if i and entry(p, v, xs) != a:
                    continue

                new[arm(a, len(xs) - 1), (v + xs[-1] - xs[0]) % 17] += n

        if not new:
            return 0

        states = new
    return sum(states.values())


def audit(src: str, docs: dict[str, Line]) -> tuple[list[dict], list[dict]]:
    summary = defaultdict(Counter)
    changes = defaultdict(Counter)
    seen = set()
    for loc, line in docs.items():
        for i, w in enumerate(line.words):
            after = line.words[i + 1][0] if i + 1 < len(line.words) else ""
            base = options(w, "I586", after)
            if (w, after) not in seen:
                assert set(base) == set(contacts(w, after))
                for method in ("shared", *DELAYS):
                    direct = {(p, xs) for p in range(1, 5) if (xs := read(p, w, method))}
                    assert direct == set(options(w, method, after))
                seen.add((w, after))

            if not outside(loc):
                continue

            for scope in ("outside", "transfer" if transfer(loc) else "seen"):
                for m in METHODS:
                    routes = options(w, m, after)
                    arms = {p for p, xs in routes}
                    summary[scope, m].update(
                        tokens=1,
                        admitted=int(bool(routes)),
                        unique=int(len(routes) == 1),
                        known_arm_clash=int(len(routes) > len(arms)),
                        gain=int(not base and bool(routes)),
                        loss=int(bool(base) and not routes),
                        gained_unique=int(len(base) != 1 and len(routes) == 1),
                        lost_unique=int(len(base) == 1 and len(routes) != 1),
                        gained_arm=int(bool(arms - {p for p, xs in base})),
                        lost_arm=int(bool({p for p, xs in base} - arms)),
                    )

            for method in ("shared", "three", "rest"):
                guarded = options(w, method, after)
                if set(base) != set(guarded):
                    key = (
                        method,
                        w,
                        after if w.endswith(("q", "qo", "qok")) else "",
                        len(base),
                        len(guarded),
                        "".join(str(a) for a, x in base),
                        "".join(str(a) for a, x in guarded),
                    )
                    changes[key]["n"] += 1
                    changes[key]["transfer"] += transfer(loc)

    words = [dict(src=src, scope=k, method=m, **v) for (k, m), v in sorted(summary.items())]
    diff = [
        dict(src=src, method=method, word=w, following=f, old=b, new=g, old_arms=p, new_arms=q, **v)
        for (method, w, f, b, g, p, q), v in sorted(changes.items(), key=lambda z: (-z[1]["n"], z[0]))
    ]
    return words, diff


def compare(src: str, docs: dict[str, Line], seed: int | None) -> list[dict]:
    selected = defaultdict(Counter)
    tested = Counter()
    for loc, line in docs.items():
        fresh = transfer(loc)
        if seed is not None:
            if not fresh:
                continue
            line = shuffle_line(line, loc, seed)

        scopes = []
        if seed is None:
            scopes.append("outside" if outside(loc) else "fitting")
        if fresh:
            scopes.append("transfer")

        for i in range(len(line.words) - 1):
            for j in range(i + 2, len(line.words) + 1):
                ws = line.words[i:j]
                subsets = ("all", "lines") if i == 0 and j == len(line.words) else ("all",)
                for k in scopes:
                    for part in subsets:
                        tested[k, part] += 1

                if any("q" not in w and not options(w, "q") for w in ws):
                    continue

                base = paths(ws, "I586")
                if seed is None:
                    assert base == minimal(ws)

                values = [paths(ws, m) for m in METHODS] if any("q" in w for w in ws) else [base] * len(METHODS)
                for m, n in zip(METHODS, values, strict=True):
                    if not n and not base:
                        continue

                    for k in scopes:
                        for part in subsets:
                            selected[k, part, m].update(
                                admitted=int(bool(n)),
                                unique=int(n == 1),
                                gain=int(not base and bool(n)),
                                loss=int(bool(base) and not n),
                                gained_unique=int(base != 1 and n == 1),
                                lost_unique=int(base == 1 and n != 1),
                            )

    return [
        dict(
            src=src,
            order="recorded" if seed is None else seed,
            scope=k,
            subset=part,
            method=m,
            tested=n,
            **selected[k, part, m],
        )
        for (k, part), n in sorted(tested.items())
        for m in METHODS
    ]


def examples(docs: dict[str, Line]) -> list[dict]:
    result = []
    for loc, a, b in CASES:
        for label, text in (("original", a), ("moved", b)):
            ws = tuple(text.split())
            result.append(dict(loc=loc, variant=label, text=text, **{m: paths(ws, m) for m in METHODS}))

    for loc, i, j in (("f54v.4", 1, 8), ("f108r.7", 3, 9), ("f108r.8", 7, 9), ("f58v.23", 7, 8), ("f112v.27", 6, 7)):
        ws = docs[loc].words[i - 1 : j]
        result.append(dict(loc=loc, variant=f"{i}-{j}", text=" ".join(ws), **{m: paths(ws, m) for m in METHODS}))
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--draws", type=int, default=9)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    words, changes, spans = [], [], []
    for s in ("zl", "it"):
        docs = paragraphs(s)
        if s == "zl":
            save(args.out / "examples.tsv", examples(docs))
        data, diff = audit(s, docs)
        words.extend(data)
        changes.extend(diff)
        print(s, [t for t in data if t["scope"] == "outside" and t["method"] == "shared"])
        top = Counter(
            w for loc, line in docs.items() if outside(loc) for w in line.words if "qooka" in w or "qooda" in w
        )
        print("Guard spellings", s, top.most_common(10), sum(top.values()))
        for seed in (None, *range(1, args.draws + 1)):
            rows = compare(s, docs, seed)
            spans.extend(rows)
            print(
                s,
                seed,
                [
                    (r["method"], r.get("admitted", 0), r.get("unique", 0))
                    for r in rows
                    if r["scope"] == "transfer" and r["subset"] == "all"
                ],
                flush=True,
            )

    save(args.out / "words.tsv", words)
    save(args.out / "changes.tsv", changes)
    save(args.out / "spans.tsv", spans)


if __name__ == "__main__":
    main()
