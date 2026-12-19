"""
Try the two f108v.40 keys against the marked openings of f66r.
"""

import numpy as np
from line40 import KEYS
from common import WHEEL
from common import folio
from common import write
from line40 import cycle
from common import output
from column66 import column
from column66 import starts
from column66 import usable
from line40 import ALPHABET
from itertools import product
from functools import lru_cache

SEED = 1084066
MODES = tuple(product(("arrow", "q"), (0, 1), (0, 1)))
PANELS = ("remotefox", "paper", "zl", "it")


def data(reading):
    page = folio("f66r", reading)
    for locus, word, sign, i in column():
        line = page[locus]
        labels = tuple(usable(line))
        yield locus, sign, word, labels, len(line)


def generated(key, marker):
    rng = np.random.default_rng(SEED)
    for i, pos in enumerate(rng.permutation(np.arange(1, 69)), 1):
        p = int(pos)
        sign = WHEEL.row[p - 1]
        state = (p if marker == "arrow" else cycle(53 + key.home - p), key.home)
        words = []
        for _ in range(4):
            text = "".join(rng.choice(list(ALPHABET), 4))
            w, state = key.encode(text, state)
            words.append(w)
        yield str(i), sign, "", tuple(words), 4


@lru_cache(None)
def prefix(key, words, state):
    n = 0
    for w in words:
        hit = key.decode(w, state)
        if hit is None:
            break
        assert key.encode(hit[0], state) == (w, hit[1])
        state = hit[1]
        n += 1
    return n


def states(key, sign, word, mode):
    indicator, quarters, first = mode
    homes = key.homes if quarters else (key.home,)
    places = range(1, 69) if indicator == "free" else starts(sign, True)
    result = set()
    for p, h in product(places, homes):
        s = p if indicator != "q" else cycle(53 + h - p)
        if indicator == "q":
            assert cycle(53 + h - s) == p
        if first:
            trial = key.decode(word, (s, h))
            if trial is None:
                continue
            result.add(trial[1])
        else:
            result.add((s, h))
    return sorted(result)


def analyze(key, panel, rows):
    for locus, sign, word, labels, length in rows:
        for mode in (("free", 0, 0), ("free", 1, 0), *MODES):
            starts_ = states(key, sign, word, mode)
            scores = [(prefix(key, labels, pos), pos) for pos in starts_]
            high = max((n for n, _ in scores), default=0)
            choices = [(s, h) for n, (s, h) in scores if n == high and n]
            text = " ".join(labels[:high])
            answer = ""
            if choices:
                first = choices[0]
                answer = key.decode(text, first)[0]
                assert key.encode(answer, first)[0] == text.replace(" ", "")
            yield {
                "key": key.name,
                "panel": panel,
                "line": locus,
                "sign": sign,
                "left": word,
                "words": length,
                "usable": len(labels),
                "indicator": mode[0],
                "quarters": mode[1],
                "use_word": mode[2],
                "eligible": int(bool(labels) and (mode[0] == "free" or bool(starts(sign, True)))),
                "starts": len(starts_),
                "n": high,
                "at": " ".join(f"{s}/{h}" for s, h in choices),
                "reading": text,
                "decoded": answer,
                "next": labels[high] if len(labels) > high else "",
            }


def shuffled(key, rows, panel, mode):
    keep = [(sign, word, labels) for line, sign, word, labels, _ in rows if labels and starts(sign, True)]
    count = len(keep)
    scores = np.zeros((count, count), dtype=int)
    for i, (_, word, labels) in enumerate(keep):
        for j, (sign, _, _) in enumerate(keep):
            allowed = states(key, sign, word, mode)
            scores[i, j] = max((prefix(key, labels, st) for st in allowed), default=0)
    rng = np.random.default_rng(SEED + 1)
    ids = np.arange(count)
    fitted = int(scores[ids, ids].sum())
    deals = [int(scores[ids, rng.permutation(ids)].sum()) for _ in range(999)]
    return {
        "key": key.name,
        "panel": panel,
        "indicator": mode[0],
        "quarters": mode[1],
        "use_word": mode[2],
        "eligible": count,
        "actual": fitted,
        "median": int(np.median(deals)),
        "minimum": min(deals),
        "maximum": max(deals),
        "at_least": sum(v >= fitted for v in deals),
        "total": len(deals),
    }


def run(folder):
    lines = []
    deals = []
    for key in KEYS.values():
        for marker in ("arrow", "q"):
            fake = list(generated(key, marker))
            v = shuffled(key, fake, "plant", (marker, 0, 0))
            assert v["actual"] == 272 and v["at_least"] == 0
            deals.append(v)
        for panel in PANELS:
            rows = list(data(panel))
            assert len(rows) == 32
            lines.extend(analyze(key, panel, rows))
            if panel == "remotefox":
                deals.extend(shuffled(key, rows, panel, mode) for mode in MODES)
    groups = []
    for name, panel in product(KEYS, PANELS):
        subset = [r for r in lines if r["key"] == name and r["panel"] == panel]
        for mode in (("free", 0, 0), ("free", 1, 0), *MODES):
            sample = [t for t in subset if t["eligible"] and (t["indicator"], t["quarters"], t["use_word"]) == mode]
            successes = sum(t["n"] for t in sample)
            groups.append(
                {
                    "key": name,
                    "panel": panel,
                    "indicator": mode[0],
                    "quarters": mode[1],
                    "use_word": mode[2],
                    "lines": len(sample),
                    "words": successes,
                    "one": sum(t["n"] > 0 for t in sample),
                    "full": sum(t["n"] == t["words"] for t in sample),
                    "max": max(t["n"] for t in sample),
                }
            )
            if panel == "remotefox" and mode[0] != "free":
                targets = [
                    t["actual"]
                    for t in deals
                    if t["key"] == name
                    and t["panel"] == panel
                    and (t["indicator"], t["quarters"], t["use_word"]) == mode
                ]
                assert targets == [successes]
    write(folder / "line66.tsv", lines)
    write(folder / "line66_summary.tsv", groups)
    write(folder / "line66_deals.tsv", deals)
    print("Both plants detected for each key. All four panels and all indicator deals checked.")


if __name__ == "__main__":
    run(output(__doc__))
