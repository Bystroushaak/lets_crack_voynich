"""
Allow a fixed displacement on a space and a separate return after q simultaneously.
"""

from common import write
from common import output
from inner54 import inner
from zero_free import ORDER
from zero_words import split
from eight_motion import arms
from eight_motion import make
from itertools import product
from eight_motion import solve
from zero_words import options
from collections import Counter
from functools import lru_cache
from bodies_next import read_tsv
from eight_motion import compile_rows
from tempfile import TemporaryDirectory

MODES = ((0, 0), (0, 1)) + tuple((1, g) for g in range(17))


def representatives():
    def reduce(t, u):
        scale = pow(t or u or 1, -1, 17)
        return t * scale % 17, u * scale % 17

    counts = Counter(reduce(x, y) for x, y in product(range(17), repeat=2))
    assert set(counts) == set(MODES) and counts[0, 0] == 1
    assert {v for k, v in counts.items() if k != (0, 0)} == {16}
    return counts


@lru_cache(None)
def expand(text):
    first, *more = text.split()
    rest = tuple(x for w in more for x in (17, *(ORDER.index(c) for c in split(w))))
    assert len(list(options(first))) == len(list(options(text.replace(" ", ""))))
    return tuple(tuple(ORDER.index(w) for w in path) + rest for q, path in options(first))


def check(text, values, initial, gap):
    for path in expand(text):
        angle = initial
        for i in path:
            if i == 17:
                angle = (angle + gap) % 17
            elif i >= len(values):
                return True
            else:
                angle = (angle + values[i]) % 17
                if angle == 0:
                    break
        else:
            return True
    return False


def physical(values, first, gap):
    choices = []
    for h, scale in product(range(1, 18), range(1, 17)):
        positions = {c: 1 + (h - 1 + step * scale) % 17 for c, step in zip(ORDER, values, strict=False)}
        failures = [w for w, p in positions.items() if p not in inner(w)]
        choices.append(
            (len(failures), h, scale, 1 + (h - 1 - first * scale) % 17, (gap * scale) % 17, " ".join(failures))
        )
    return min(choices)


def test(f, labels, words, n, counts):
    matrix = compile_rows(words, n, expand)
    records = []
    trials = []
    for x, g in MODES:
        codes = []
        values, one = solve(f, matrix, x, g, 1 if x == g == 0 else -1, codes)
        if codes:
            assert one == codes[0] and len(codes) == values[-1]
        possible = 0
        for code in codes:
            assert all(check(w, code, x, g) for w in words)
            k, h, scale, after, turn, miss = physical(code, x, g)
            possible += int(k == 0)
            trials.append(
                {
                    "panel": labels,
                    "depth": n,
                    "start": x,
                    "space": g,
                    "values": " ".join(map(str, code)),
                    "mismatch": k,
                    "normal": h,
                    "scale": scale,
                    "after": after,
                    "turn": turn,
                    "miss": miss,
                }
            )
        records.append(
            {
                "panel": labels,
                "depth": n,
                "start": x,
                "space": g,
                "multiplicity": counts[x, g],
                "n": len(words),
                "passes": len(codes),
                "possible": possible,
                "levels": " ".join(map(str, values)),
            }
        )
    print(
        labels,
        n,
        len(words),
        sum(r["passes"] for r in records),
        "surviving, physical",
        sum(r["possible"] for r in records),
        flush=True,
    )
    return records, trials


def run(folder):
    counts = representatives()
    basic = sorted({r["words"] for r in read_tsv(folder / "eight_sites.tsv")})
    front = sorted({r["words"] for r in read_tsv(folder / "eight_front.tsv")})
    assert all(arms(u) == expand(u) for u in basic + front)
    data = {
        r["words"]
        for r in read_tsv(folder / "zero_extended.tsv")
        if r["sample"] == "agreement" and r["words"].startswith("qo")
    }
    cross = {w for w in data if len(list(options(w.split()[0]))) != len(list(options(w.replace(" ", ""))))}
    print("Omit crossing starts", sorted(cross), flush=True)
    long = sorted(data - set(cross) | set(front) | set(basic))
    records = []
    trials = []
    with TemporaryDirectory() as temp:
        f = make(temp)
        for tag, words, n in (("chosen", basic, 8), ("front", front, 8), ("expanded", long, 14)):
            stats, codes = test(f, tag, words, n, counts)
            records += stats
            trials += codes
        write(folder / "eight_joint.tsv", records)
        write(folder / "eight_joint_keys.tsv", trials)


if __name__ == "__main__":
    run(output(__doc__))
