"""
Two lines opening in daiin reach the same place before unequal required q cuts.
Check with the printable reader and a counterfactual spacing.
"""

import argparse
from pathlib import Path
from gate_four import RIM
from gate_four import TOP
from gate_four import use
from gate_four import turn
from gate_four import NAMES
from gate_four import SIGNS
from gate_four import starts

FIRST = "daiin cheol teey lshety okeey qeedy"
OTHER = "daiin sheor qoteey daiin okchedy sheos aiin"
CHANGED = "daiin sheor qoteeydaiin okchedy sheos aiin"
EXAMPLES = {
    "f76v.36": FIRST,
    "f113r.38": OTHER,
    "f19v.5": "qotchy qoteey daiin doty qot",
    "f77v.36": "qotchy qokal shedy qokedy lchedy qokedy qol raiin chey",
    "f84v.10": "qoteed otedy sheedy qokeedy qoeedy okeedy dam",
    "f84v.38": "qokchey qokeedy okedy dolor ol chedy oteol olol",
}


def move(w):
    at = 0
    positions = []
    while at < len(w):
        mark = max((a for a in SIGNS if w.startswith(a, at)), key=len)
        positions.append(SIGNS.index(mark) + 1)
        at += len(mark)
    return sum(45 - RIM[i - 1] for i in positions) - 34, tuple(positions)


def direct(top, text, cmd=TOP):
    seq = []
    for w in text.split():
        result, after = use(w, top, True, commands=cmd)
        assert use(result, top, commands=cmd) == (w, after)
        seq.append((top, w, cmd[top - 1] if w.startswith("q") else "", result, after))
        top = after
    return seq


def check(trace):
    for line, sentence in (("f76v.36", FIRST), ("f113r.38", OTHER)):
        moves = []
        for w in sentence.split():
            if w.startswith("q"):
                break
            n, p = move(w)
            assert all((use(w, i, True)[1] - i - n) % 68 == 0 for i in range(1, 69) if (i - 1) % 17 + 1 != p[0])
            moves.append(n)
            print(line, w, " ".join(map(str, p)), f"{n:+d}")
        assert sum(moves) == -35
        print(line, "net", sum(moves))
    a = {t for t, _, _ in starts(FIRST)}
    b = {t for t, _, _ in starts(OTHER)}
    c = {t for t, _, _ in starts(CHANGED)}
    assert len(a) == 20 and len(b) == 29 and len(c) == 55 and not a & b and a & c
    for cmd in ("q", "qo"):
        top = TOP.index(cmd) + 1
        end = use("qoteey", top, True)[1]
        place = SIGNS.index("d") + 1
        d = turn(end, place, True)
        print(cmd, "on qoteey ->", end, "then d slot ->", d.output)
        assert (end, d.output == "d") == ((51, False) if cmd == "q" else (52, True))
    print("Both lines with supplied start", sorted(a & b))
    print("Both after joining qoteeydaiin", sorted(a & c))
    if trace:
        for text, top in ((FIRST, min(a)), (OTHER, min(b)), (CHANGED, min(a & c))):
            for entry in direct(top, text):
                print(*entry)
            print()


def analysis(folder):
    from common import write
    from gate_rows import rows
    from gate_four_check import kept
    from bodies_next import read_tsv
    from collections import defaultdict
    from itertools import combinations

    cards = [tuple(r["actions"].split()) for r in read_tsv(folder / "gate_cards.tsv")]
    assert cards[0] == TOP and len(set(cards)) == 8
    lines = {r.name: r.words for r in rows() if r.covered()}
    assert all(" ".join(lines[l]) == w for l, w in EXAMPLES.items())
    records = []
    for i, card in enumerate(cards, 1):
        active = {l: {n for n, _, _ in starts(w, commands=card)} for l, w in EXAMPLES.items()}
        for a, b in (("f76v.36", "f113r.38"), ("f19v.5", "f77v.36"), ("f84v.10", "f84v.38")):
            assert active[a] and active[b] and not active[a] & active[b]
        assert {card[t - 1] for t in active["f19v.5"]} == {"q"}
        assert {card[t - 1] for t in active["f77v.36"]} == {"qo"}
        for l, w in EXAMPLES.items():
            directions = set()
            for top in active[l]:
                seq = direct(top, w, card)
                idx = next(j for j, t in enumerate(seq) if t[2])
                directions.add(seq[idx][2])
                if l in ("f76v.36", "f113r.38"):
                    assert (seq[idx][0] - top) % 68 == 33
                    assert seq[0][3] == NAMES[16] + NAMES[0]
                    assert seq[idx][2] == ("q" if l == "f76v.36" else "qo")
            records.append(
                {
                    "card": i,
                    "line": l,
                    "possible": len(active[l]),
                    "commands": " ".join(sorted(directions)),
                    "starts": " ".join(map(str, sorted(active[l]))),
                    "words": w,
                }
            )
    conflict = []
    by_word = defaultdict(list)
    for l, w in lines.items():
        if not w[0].startswith("q"):
            by_word[w[0]].append(l)
    for w, selected in by_word.items():
        if len(selected) < 2:
            continue
        ways = [{l: set(dict(kept(lines[l], cmd))) for l in selected} for cmd in cards]
        for x, y in combinations(selected, 2):
            if all(not m[x] & m[y] for m in ways):
                conflict.append({"word": w, "first": x, "second": y, "n": len(selected)})
    print("Ordinary shared opening, incompatible pairs", len(conflict), conflict[:3])
    write(folder / "gate_start.tsv", records)
    write(folder / "gate_start_pairs.tsv", conflict)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Also run the full project check in this directory of tables.")
    parser.add_argument("--trace", action="store_true")
    args = parser.parse_args()
    check(args.trace)
    if args.out:
        analysis(args.out)
