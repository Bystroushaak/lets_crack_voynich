"""Check saved keys from the paper-budget controls by turning a pair of numbered arrays."""

import csv
from common import WHEEL
from compact import TEXT
from herbal import NAMES
from common import output
from collections import Counter


def play(row):
    home = int(row["home"])
    key = row["alphabet"]
    big = list(range(1, 69))
    small = list(range(home, 69)) + list(range(1, home))

    def cell(parts):
        r, p = map(int, parts)
        h = WHEEL.on_spoke(p - 1)[r]
        return r, p, h.signs[h.under]

    defaults = {k + 1: cell(v.split(".")) for k, v in enumerate(row["default"].split())}
    assert sorted(key) == sorted(NAMES) and len({w for r, p, w in defaults.values()}) == 17
    assert all(r in (3, 4) and (p - i) % 17 == 0 for i, (r, p, w) in defaults.items())
    edits = {}
    for v in row["edits"].split():
        s, i, r, p = map(int, v.split("."))
        assert (s, i) not in edits
        edits[s, i] = cell((r, p))
        assert edits[s, i] != defaults[i]
    assert len(edits) == int(row["repairs"]) <= 22

    actions = {}
    seen = set()
    for s in big:
        j = s - 1
        rotated = big[j:] + big[:j]
        address = rotated.index(53)
        qpos = (small[address] - 1) % 17 + 1
        forward = {}
        idx = j % 17 + 1
        for i in range(1, 18):
            if i == qpos:
                out = "qo" if small[address] <= 34 else "q"
                dest = 53
            else:
                r, p, out = edits.get((idx, i), defaults[i])
                assert out not in ("a", "q", "v") and out.isalpha()
                if (idx, i) in edits:
                    seen.add((idx, i))
                cursor = (rotated if r == 1 else small).index(p)
                assert (small[cursor] - i) % 17 == 0
                dest = rotated[cursor]
            forward[key[i - 1]] = (dest, out)
        assert len({word for _, word in forward.values()}) == 17
        actions[s] = forward
    assert seen == set(edits)

    state = 53
    written = ""
    for c in row["text"]:
        state, unit = actions[state][c]
        written += unit
    assert written == TEXT[2:]
    state = 53
    inverse = ""
    while written:
        choices = [(len(u), c, next_s) for c, (next_s, u) in actions[state].items() if written.startswith(u)]
        n, c, state = max(choices)
        written = written[n:]
        inverse += c
    assert inverse == row["text"]


def run(directory):
    with (directory / "card_controls.tsv").open() as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    count = Counter()
    for row in rows:
        if int(row["home"]):
            play(row)
            count[row["mode"]] += 1
    assert count == {"selected": 1, "permuted": 110, "excerpt": 189}
    print(count, "verified in both directions. All", sum(count.values()) * 1156, "moves legal.")


if __name__ == "__main__":
    run(output(__doc__))
