"""Count unavoidable consecutive inputs under all forward inner cuts on odd spokes."""

import re
import random
from common import WHEEL
from common import write
from common import output
from common import samples
from common import capacity
from collections import Counter
from collections import defaultdict

CASES = {"inner_odd": ((3, 4), (0,)), "with_outer": ((1, 3, 4), (0,)), "all_inner": ((3, 4), (0, 1))}
PATTERNS = ("E", "EE", "EEE", "EEEE", "CE", "CEE", "CEEE", "CEEEE", "CECE", "CECEE", "CEECE")
FIXED = {"E": 8, "C": 10}


def inventory(rings, parities):
    for p in range(68):
        if p % 2 not in parities:
            continue
        for r in rings:
            hit = WHEEL.on_spoke(p)[r]
            if not hit:
                continue
            for j in range(hit.under + 1, len(hit.signs) + 1):
                w = "".join(hit.signs[hit.under : j])
                if not w.isalpha():
                    break
                yield {"spoke": p + 1, "ring": r, "text": w, "residue": (p % 17 if r != 1 else -1)}


def possibilities(items):
    result = defaultdict(set)
    for entry in items:
        for unit in ("e", "ch"):
            word = entry["text"]
            for hit in re.finditer(unit, word):
                result[unit].add((word[: hit.start()], word[hit.end() :], entry["residue"]))
    return result


def forced(raw, index, unit, choices):
    observed = set()
    for before, after, residue in choices[unit]:
        size = min(index, len(before))
        if raw[index - size : index] != before[len(before) - size :]:
            continue
        pos = index + len(unit)
        rest = min(len(raw) - pos, len(after))
        if raw[pos : pos + rest] != after[:rest]:
            continue
        observed.add((len(before), residue))
    return observed


def markers(raw, choices):
    cells = []
    for unit, name in (("ch", "C"), ("e", "E")):
        for hit in re.finditer(unit, raw):
            if forced(raw, hit.start(), unit, choices) == {(0, FIXED[name])}:
                cells.append((hit.start(), hit.end(), name))

    parts = list(raw)
    for start, end, mark in cells:
        parts[start] = mark
        if end > start + 1:
            parts[start + 1] = ""
    return "".join(parts)


def plant(inside):
    choices = possibilities(inside)
    assert markers("qokeedy", choices) == "qokEEdy"
    assert markers("qokcheedy", choices) == "qokCEEdy"
    assert markers("qodeeody", choices) == "qodeeody"
    assert markers("qosheedy", choices) == "qosheEdy"
    rng = random.Random(9045)
    checked = 0
    for _ in range(200):
        path = rng.choices(inside, k=50)
        raw = "".join(p["text"] for p in path)
        expected = {}
        pos = 0
        for item in path:
            expected[pos] = item["residue"]
            pos += len(item["text"])

        for unit, name in (("ch", "C"), ("e", "E")):
            for hit in re.finditer(unit, raw):
                if forced(raw, hit.start(), unit, choices) == {(0, FIXED[name])}:
                    assert expected[hit.start()] == FIXED[name]
                    checked += 1
    assert checked > 50
    print("spoke plant checked", checked, "forced inputs in 200 paths", flush=True)


def record(book, name, choices):
    counts = Counter()
    for g in capacity.runs(book):
        text = "".join(t["word"] for t in g)
        shape = markers(text, choices)
        for pattern in PATTERNS:
            counts[pattern] += shape.count(pattern)
        for p in ("EE", "EEE", "EEEE"):
            counts[p + "_overlap"] += len(re.findall("(?=" + p + ")", shape))
        counts["visible_ee"] += text.count("ee")

        if "EE" in shape or "CE" in shape:
            yield {
                "sample": name,
                "line": g[0]["locus"],
                "slot": g[0]["position"],
                "ee": shape.count("EE"),
                "cee": shape.count("CEE"),
                "raw": text,
                "marked": shape,
            }
    yield counts


def run(directory):
    inside = list(inventory(*CASES["inner_odd"]))
    plant(inside)
    write(directory / "inner_pieces.tsv", inside)
    summaries, locations = [], []
    for name, b in samples():
        for variant, parameters in CASES.items():
            items = list(inventory(*parameters))
            rules = possibilities(items)
            records = list(record(b, name, rules))
            counts = records.pop()
            if variant == "inner_odd":
                locations.extend(records)
            summaries.append(dict(sample=name, inventory=variant, **counts))

    write(directory / "pins.tsv", summaries)
    write(directory / "pins_by_run.tsv", locations)


if __name__ == "__main__":
    run(output(__doc__))
