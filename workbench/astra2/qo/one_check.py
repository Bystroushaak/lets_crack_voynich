"""
Verify the portable one-home writer, line differences, and the two alternative failed starts.
"""

import random
from common import folio
from common import write
from one_home import RIM
from one_home import use
from common import output
from one_home import MISS
from one_home import turn
from gate_copy import SEED
from one_home import SIGNS
from zero_words import ABC
from gate_joint import Lift
from one_home import LABELS
from one_home import starts
from gate_transfer import IT
from gate_transfer import RF
from zero_words import split
from one_home import COMMANDS
from one_home import SELECTED
from gate_transfer import LINE
from gate_joint import physical
from bodies_next import read_tsv
from gate_joint import write_back

KEY = Lift(tuple(RIM[SIGNS.index(t)] for t in ABC), 11, 11, 0)
EXTRA = "qoeeey ral ches al ytar shsy lchey ykaiin"


def blocks(text):
    return tuple(tuple(b.split()) for b in text.split(" / "))


def check(folder):
    assert set(LABELS) == set("abcdefghilmnorstu")
    assert blocks(SELECTED) == (LINE, RF)
    (r,) = read_tsv(folder / "gate_one_keys.tsv")
    assert KEY.row == tuple(map(int, r["rim"].split())) and r["step"] == "50" and r["home"] == "11"
    assert COMMANDS == tuple(r["actions"].split())
    rng = random.Random(SEED + 843)
    for n in range(1, 69):
        for j in range(1, 18):
            for first in (False, True):
                move = turn(n, j, first, LABELS)
                wheel = list(range(n, 69)) + list(range(1, n))
                where = wheel.index(n if first and (j - n) % 17 == 0 else RIM[j - 1])
                while wheel[where] != 11:
                    wheel = wheel[1:] + wheel[:1]
                assert wheel[0] == move.after and move.finger == where
        for _ in range(12):
            text = " / ".join(
                " ".join("".join(rng.choices(LABELS, k=rng.randint(1, 8))) for _ in range(3)) for _ in range(2)
            )
            ink, end = use(text, n, names=LABELS)
            assert use(ink, n, True, LABELS) == (text, end)
            plain = physical(KEY, 50, COMMANDS, blocks(ink), n)
            assert write_back(KEY, 50, COMMANDS, plain, n) == blocks(ink)
            assert tuple(tuple("".join(LABELS[s - 1] for s in slots) for slots in b) for b in plain) == blocks(text)
    for n in range(1, 69):
        change = turn(n, (n - 1) % 17 + 1, True, LABELS)
        assert change.after == 11 and change.mark == COMMANDS[n - 1]
    print("Physical test", 68 * 17 * 2, "moves and", 68 * 12, "two-line messages.")


def hearing(folder):
    trace = []
    steps = []
    for label, seq, wanted, last in (("rf", RF, "ella", 27), ("it", IT, "stella", 2)):
        text = " ".join(LINE) + " / " + " ".join(seq)
        possible = list(starts(text, LABELS))
        assert len(possible) == 68 and len({s for _, s, _ in possible}) == 37
        assert all(end == last and letters.split(" / ")[1].split()[4] == wanted for _, letters, end in possible)
        tops = list(range(1, 69))
        for line, words in ((54, LINE), (55, seq)):
            if line == 55:
                assert set(tops) == {34}
                tops = [(n - 19) % 68 + 1 for n in tops]
            for j, w in enumerate(words, 1):
                results = [use(w, n, True, LABELS) for n in tops]
                ends = [end for _, end in results]
                trace.append(
                    {
                        "reading": label,
                        "line": line,
                        "index": j,
                        "word": w,
                        "start": tops[0],
                        "source": results[0][0],
                        "end": ends[0],
                        "starts": len(set(tops)),
                        "sources": len({a for a, _ in results}),
                        "ends": len(set(ends)),
                    }
                )
                if line == 55 and j == 5:
                    for m, c in enumerate(wanted, 1):
                        z = turn(tops[0], LABELS.index(c) + 1, m == 1, LABELS)
                        steps.append({"word": wanted, "n": m, **z._asdict()})
                        tops[0] = z.after
                    assert tops[0] == ends[0]
                tops = ends
        assert all(t == last for t in tops)
    write(folder / "one_lines.tsv", trace)
    write(folder / "one_strokes.tsv", steps)


def failures(folder):
    out = []
    for page, name, text, index, expected in (
        ("f111r", "f111r.13", MISS, 0, (6, 3)),
        ("f106v", "f106v.13", EXTRA, -10, (8, 4)),
    ):
        for reading in ("zl", "it"):
            words = folio(page, reading)[name][index:][: len(text.split())]
            assert len(words) == len(text.split()) and all(not t.uncertain and len(t.variants) == 1 for t in words)
            assert all(t.before == " " for t in words[1:])
            assert [t.written for t in words] == text.split()
        assert not list(starts(text))
        for n, q in zip(expected, ("q", "qo"), strict=True):
            i = COMMANDS.index(q) + 1
            for j, w in enumerate(text.split(), 1):
                a = SIGNS.index(split(w)[0]) + 1 if j > 1 else (i - 1) % 17 + 1
                blocked = j > 1 and (a - i) % 17 == 0
                out.append(
                    {"line": name, "cut": q, "word": j, "written": w, "before": i, "slot": a, "blocked": int(blocked)}
                )
                if blocked:
                    assert j == n
                    break
                _, i = use(w, i, True)
            else:
                raise AssertionError
    write(folder / "one_miss.tsv", out)


def outside(folder):
    out = []
    for group in range(3):
        data = [r for r in read_tsv(folder / "gate_clean_runs.tsv") if int(r["add"]) == group]
        for r in data:
            text = r["words"]
            ok = any(starts(text))
            if not ok:
                out.append({"group": group, "line": r["line"], "words": text})
        print("Panel", group, len(data), sum(r["group"] == group for r in out))
    assert {r["group"] for r in out} == {1}
    write(folder / "one_extra.tsv", out)


def run(folder):
    check(folder)
    hearing(folder)
    failures(folder)
    outside(folder)


if __name__ == "__main__":
    run(output(__doc__))
