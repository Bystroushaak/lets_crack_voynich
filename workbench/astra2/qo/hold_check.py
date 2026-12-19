"""
Prove the branch conditions at 202.3 degrees. Require one specific reading convention across an entire line.
"""

import random
from hold import ink
from hold import FINE
from hold import HELD
from hold import RING
from hold import spell
from hold import FREZZI
from hold import KEMPIS
from hold import decode
from common import write
from hold import convert
from pathlib import Path
from common import output
from common import latin17
from common import capacity
from aqua_check import FORMS
from itertools import product
from look_check import sample
from collections import Counter
from functools import lru_cache
from look_check import POSITIONS
from zero_words import consensus
from itertools import permutations

SEED = 202317
TARGETS = FORMS + (
    "qokain",
    "qokaiin",
    "daiin",
    "aiin",
    "raiin",
    "dy",
    "ykedy",
    "okedy",
    "okeedy",
    "qoky",
    "ar",
    "dal",
    "dar",
    "chedaiin",
    "shedy",
)
MODES = ("letter", "marker", "bare", "seam", "opposite")


def controls(folder: Path) -> None:
    assert all(tuple(sorted(t)) == tuple(latin17.LETTERS17) for t in (FREZZI, KEMPIS))
    for ring in (RING, FINE):
        local_checks(ring)
    entries = []
    for mode, names in ((False, FREZZI), (True, KEMPIS)):
        for word in TARGETS:
            path = decode(word, mode)
            if not path:
                continue
            actions = spell(path, mode)
            entries.append(
                {
                    "mode": "marker" if mode else "letter",
                    "word": word,
                    "input": "".join(names[x - 1] for x in path),
                    "slots": " ".join(map(str, path)),
                    "trace": " ".join(f"{a.arm}.{a.place}={a.copy}" for a in actions),
                    "pieces": " ".join(a.copy for a in actions),
                }
            )
    write(folder / "hold_examples.tsv", entries)
    print("All local branches, long runs and 30000 random words passed.", flush=True)


def local_checks(ring) -> None:
    assert all(not a.startswith(b) for row in ring for a, b in permutations(row, 2))
    assert not any(w.startswith("q") for w in ring[1])
    assert [t for t in ring[1] if t.startswith("d")] == ["dar", "dal"]
    assert ring[1][2] == "dar" and ring[0][2] == "d" and ring[1][9] == "dal"
    assert not any(w.startswith("l") for w in ring[2])
    assert [t for t in ring[1] if t.startswith("a")] == ["a"]
    assert [t for t in ring[1] if t.startswith("t")] == ["t"] and ring[1][14] == "t"
    assert not any("ot".startswith(w) or w.startswith("ot") for w in ring[1])
    for arm, x in HELD:
        first = ring[arm - 1][x - 1]
        assert [j for j, t in enumerate(ring[arm % 4], 1) if t.startswith(first)] in ([], [x])
    assert convert("uole uolle uile uille ale alle", ring=ring) == " ".join(FORMS)
    assert convert("sum suum tum tuum cum cuum sano sanno", marker=True, ring=ring) == " ".join(TARGETS[:8])
    assert convert("sum sum", seam=True, after="l", ring=ring) == "okedy qokedy"
    assert decode("okedy", True, ring=ring) is None and decode("qokedy", True, False, ring=ring) is None
    assert decode("dal", ring=ring) == (10,) and decode("dar", ring=ring) == (3, 13, 13)
    assert decode("q", True, ring=ring) is None and decode("q", ring=ring) == (1,)
    rng = random.Random(SEED)
    for marker, enable in ((False, True), (True, True), (True, False)):
        for length in (1, 2, 3):
            for x in product(POSITIONS, repeat=length):
                assert decode(ink(spell(x, marker, enable, ring)), marker, enable, ring) == x
        for lead in ((5, 4), (5, 4, 4), (5, 2, 11), (5, 2, 11, 11), (3, 13, 11), (3, 13, 11, 11), (2, 2, 2, 1)):
            for rest in product(POSITIONS, repeat=2):
                x = lead + rest
                assert decode(ink(spell(x, marker, enable, ring)), marker, enable, ring) == x
        for x in POSITIONS:
            assert decode(ink(spell((x,) * 300, marker, enable, ring)), marker, enable, ring) == (x,) * 300
    for marker, seam in ((False, False), (True, False), (True, True)):
        for _ in range(50):
            names = "".join(rng.sample(KEMPIS, 17))
            previous = rng.choice(("", "l", "y", "n"))
            plain = " ".join("".join(rng.choices(names, k=rng.randint(1, 21))) for _ in range(100))
            text = convert(plain, False, marker, names, False, seam, previous, ring)
            assert convert(text, True, marker, names, False, seam, previous, ring) == plain


@lru_cache(None)
def possible(word: str, last: str, mode: str, fine: bool = False) -> bool:
    active = not last or last == "y"
    enabled = {"letter": True, "marker": True, "bare": False, "seam": active, "opposite": not active}[mode]
    return decode(word, mode != "letter", enabled, FINE if fine else RING) is not None


def inspect(
    group: str,
    lines: list[tuple[str, tuple[str, ...]]],
    complete: bool,
    cases: list[dict],
    loss: list[dict],
    fine: bool = False,
) -> list[dict]:
    summaries = []
    for mode in MODES:
        result = Counter()
        missed = Counter()
        for loc, words in lines:
            valid = True
            for i, w in enumerate(words):
                if not complete and not i:
                    continue
                last = words[i - 1][-1] if i else ""
                ok = possible(w, last, mode, fine)
                result["n"] += 1
                result["ok"] += ok
                if w not in TARGETS[:8]:
                    result["outside"] += 1
                    result["other_ok"] += ok
                if w in ("okedy", "qokedy", "okeedy", "qokeedy"):
                    result["local"] += 1
                    result["local_ok"] += ok
                if not ok:
                    valid = False
                    missed[w] += 1
            if complete and valid and len(words) > 1:
                result["full"] += 1
                result["longest"] = max(result["longest"], len(words))
                cases.append({"sample": group, "mode": mode, "line": loc, "words": " ".join(words)})
        summary = {
            "sample": group,
            "mode": mode,
            "lines": len(lines) if complete else "-",
            "multi_lines": sum(len(w) > 1 for _, w in lines) if complete else "-",
            **{k: result[k] for k in ("n", "ok", "outside", "other_ok", "local", "local_ok", "full", "longest")},
        }
        summaries.append(summary)
        for word, n in missed.most_common(30):
            loss.append({"sample": group, "mode": mode, "word": word, "n": n})
    return summaries


def run(folder: Path) -> None:
    controls(folder)
    rows = []
    cases = []
    loss = []
    for src in ("zl", "it"):
        data = list(sample(src))
        for index, name in enumerate(("even", "odd")):
            lines = [(loc, words) for loc, j, words in data if j == index]
            rows.extend(inspect(src + "_" + name, lines, True, cases, loss))
            rows.extend(inspect(src + "_" + name + "_fine", lines, True, cases, loss, True))
    clean = [(g[0]["locus"], tuple(t["word"] for t in g)) for g in capacity.runs(consensus()) if len(g) > 1]
    rows.extend(inspect("agreement", clean, False, cases, loss))
    write(folder / "hold_scores.tsv", rows)
    if cases:
        write(folder / "hold_lines.tsv", cases)
    write(folder / "hold_missed.tsv", loss)
    for r in rows:
        if r["sample"] in ("zl_even", "agreement"):
            print(*r.values())


if __name__ == "__main__":
    run(output(__doc__))
