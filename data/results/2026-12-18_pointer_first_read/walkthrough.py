"""
Render I601 contact traces as a standalone offline teaching aid.

No corpus search runs in the browser. The four orderings, the selected
excerpts and a counterfactual input are checked in both directions.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_first_read/walkthrough.py
"""

from __future__ import annotations

import json
import argparse

from first_read import HERE
from first_read import Hand
from first_read import Route
from first_read import THREE
from first_read import after
from first_read import write
from first_read import decode
from first_read import pieces
from first_read import ordinary
from first_read import proposal
from first_read import readings

from box import sources

from q_copy import arm
from pathlib import Path
from q_copy import TABLE
from sequence_score import paragraphs

CASES = (
    ("f54v.4", 1, 8, 2, 4, 0),
    ("f108r.8", 7, 9, 3, 1, 0),
    ("f51v.7", 3, 4, 3, 1, 0),
    ("f89r2.6", 1, 2, 3, 1, 0),
)


def trace(r: Route) -> list[dict]:
    hand = Hand(r.starts[0], 0, 0)
    steps = []
    for i, (w, p, xs) in enumerate(zip(r.words, r.starts, r.inputs, strict=True)):
        base = ordinary(hand) if i else p
        target = proposal(hand, xs) if i else p
        cells = pieces(p, xs, THREE)
        assert "".join(cells) == w
        old = hand
        for j, (x, t) in enumerate(zip(xs, cells, strict=True)):
            state = after(p, xs[: j + 1], old.phase)
            a = arm(p, j)
            assert state.p == a and state.slot == x
            assert state.phase == (hand.phase + (x - hand.slot if j else 0)) % 17
            steps.append(
                {
                    "word": i,
                    "piece": j,
                    "prior": hand,
                    "hand": state,
                    "base": base,
                    "proposal": target,
                    "text": t,
                    "ordinary": any(q == base for q, _ in readings(w)),
                }
            )
            hand = state

    assert r.end == hand
    return steps


def examples() -> list[dict]:
    docs = paragraphs("zl")
    other = paragraphs("it")
    result = []
    for loc, first, last, p, focus, phase in CASES:
        line = docs[loc]
        ws = line.words[first - 1 : last]
        assert phase == 0
        assert ws == other[loc].words[first - 1 : last]
        unit = tuple(sources.alphabet.units(w)[0] for w in ws)
        for mask in range(4 if loc == "f54v.4" else 1):
            words = list(ws)
            for bit, left, right in ((1, 1, 3), (2, 5, 6)):
                if mask & bit:
                    words[left], words[right] = words[right], words[left]
            assert unit == tuple(sources.alphabet.units(w)[0] for w in words)
            routes = [r for s in range(1, 5) if (r := decode(tuple(words), s, phase))]
            assert len(routes) == 1
            r = routes[0]
            assert r.starts[0] == p and write(r.inputs, p, phase) == r
            steps = trace(r)
            selected = [k for k, s in enumerate(steps) if s["word"] == focus]
            if loc == "f54v.4":
                assert steps[selected[-1]]["hand"] == Hand(4, 8, 0) and r.end == Hand(2, 16, 9)

            result.append(
                {
                    "loc": loc,
                    "first": first,
                    "last": last,
                    "words": words,
                    "steps": steps,
                    "start": p,
                    "focus": selected[-1] if loc == "f54v.4" else selected[0],
                    "mask": mask,
                }
            )

    original = result[4]
    assert original["loc"] == "f108r.8"
    source = decode(tuple(original["words"]), 3)
    assert source and source.inputs[1] == (12,)
    mutant = write((source.inputs[0], (13,), source.inputs[2]), 3)
    assert mutant.words == ("qokar", "ypch", "okeey")
    assert decode(mutant.words, 3) == mutant and mutant.end == source.end
    result.append({**original, "words": mutant.words, "steps": trace(mutant), "synthetic": True})

    return result


def alternate() -> str:
    logs = ["Constructed change on f108r.8.7-9, P3 phase 0."]
    for x in (12, 13):
        r = write(((1, 6, 11, 10), (x,), (2, 4, 16)), 3)
        logs.append(f"{x} -> {' '.join(r.words)} -> {r.end}")

    for src in ("zl", "it"):
        for line in sources.pages(reading=src).lines():
            words = tuple(w.written for w in line)
            if "ypch" not in words:
                continue
            i = words.index("ypch")
            logs.append(f"{src} {line[0].locus} word {i+1}, all line types. {' '.join(words)}")
            for w in words[max(0, i - 1) : i + 2]:
                logs.append(f"{w} {readings(w)}")
            for pair in (words[i - 1 : i + 1], words[i : i + 2]):
                if len(pair) == 2:
                    n = sum(decode(pair, p, v) is not None for p in range(1, 5) for v in range(17))
                    logs.append(f"{' '.join(pair)} {n} of 68 initial settings")

    return "\n".join(logs) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    data = {"table": TABLE, "traces": examples()}
    page = (HERE / "walkthrough.template").read_text()
    assert page.count("@TRACES@") == 1
    text = json.dumps(data, separators=(",", ":")).replace("<", "\\u003c")
    (args.out / "walkthrough.html").write_text(page.replace("@TRACES@", text))
    (args.out / "alternate.txt").write_text(alternate())
    print(len(data["traces"]), "verified traces")


if __name__ == "__main__":
    main()
