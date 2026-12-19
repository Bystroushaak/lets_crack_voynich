"""
For each minimum reader fitted without f88r.27, how far does a blind start get on the omitted line?
"""

from common import folio
from common import write
from common import output
from gate_four import RIM
from gate_four import TOP
from gate_four import use
from gate_copy import Lift
from gate_copy import arms
from zero_words import ABC
from gate_chain import Site
from gate_copy import paper
from gate_deal import FIXED
from gate_four import SIGNS
from gate_leave import OMIT
from gate_four import starts
from zero_words import split
from read_gate import SPECIAL
from gate_four import SELECTED
from collections import Counter
from functools import lru_cache
from gate_four import BOCCACCIO
from bodies_next import read_tsv

WORDS = SELECTED.split()
EXTRA = TOP[:27] + ("qo",) + TOP[28:]


def reconstruct(row):
    pos = tuple(int(row[t]) if t in ("k", "o", "t") else RIM[SIGNS.index(t)] for t in ABC)
    return Lift(pos, *[int(row[k]) for k in ("home", "after", "gap")])


def prefix(n):
    starts_here = [i for i, w in enumerate(WORDS[:n]) if w.startswith("q")]
    return tuple(
        Site("f88r", OMIT, i + 1, tuple(WORDS[i:j])) for i, j in zip(starts_here, starts_here[1:] + [n], strict=True)
    )


@lru_cache(None)
def one(key, pos, mark, word):
    path = []
    if word.startswith("q"):
        if not word.startswith(mark):
            return None
        path.append(pos % 17 + 1)
        pos = key.after - 1
        word = word[len(mark) :]
    for w in split(word):
        j = key.row[ABC.index(w)] - 1
        if not path and j % 17 == pos % 17:
            return None
        path.append(j % 17 + 1)
        pos = (pos + key.home - j - 1) % 68
    return (pos - key.gap) % 68, tuple(path)


def extend(key, cmd, current, w):
    next_list = []
    for start, p, slots in current:
        r = one(key, p, cmd[p], w)
        if r:
            end, seq = r
            next_list.append((start, end, (*slots, seq)))
    return next_list


def spell(slots):
    return " ".join("".join(BOCCACCIO[v - 1] for v in group) for group in slots)


def control():
    assert use("due due", 28, False, BOCCACCIO, commands=EXTRA) == ("qool chol", 57)
    for commands in (TOP, EXTRA):
        now = [(i, i, ()) for i in range(68)]
        for n, w in enumerate(WORDS, 1):
            now = extend(FIXED, commands, now, w)
            text = " ".join(WORDS[:n])
            assert [(s + 1, spell(v), p + 1) for s, p, v in now] == list(starts(text, BOCCACCIO, commands))
    assert use(" ".join(WORDS[:6]), 11, True, BOCCACCIO, commands=EXTRA) == ("doue due muoue doue due diis", 63)
    assert use(" ".join(WORDS[:6]), 11, True, BOCCACCIO) == ("doue due muoue due due diis", 34)
    assert SIGNS[(63 - 1) % 17] == "o" and EXTRA[62] == "q"


def step17(top, mark):
    place = SIGNS.index(mark) + 1
    return (top - 1 + 11 - place) % 17 + 1


def direct_check(folder):
    for reading in ("zl", "it"):
        row = folio("f88r", reading)[OMIT]
        assert [x.written for x in row] == WORDS
        assert all(not x.uncertain and len(x.variants) == 1 for x in row)
        assert all(x.before == " " for x in row[1:])
    for name in ("chol", "cheey", "cholcheey"):
        for initial in range(1, 18):
            r = initial
            for mark in split(name):
                r = step17(r, mark)
            assert (r - initial) % 17 == {"chol": 6, "cheey": 11, "cholcheey": 0}[name]
    rows = []
    for q in SPECIAL[:3]:
        r = 11
        for mark in split("qokol"[len(q) :]):
            r = step17(r, mark)
        trace = []
        issue = ""
        for w in WORDS[4:7]:
            trace.append(r)
            if r == SIGNS.index(split(w)[0]) + 1:
                issue = w
                break
            for mark in split(w):
                r = step17(r, mark)
        rows.append({"cut": q, "path": " ".join(map(str, trace)), "stop": issue})
    assert [(r["path"], r["stop"]) for r in rows] == [("11", "chol"), ("12 1 12", "or"), ("17 6 17", "")]
    write(folder / "gate_17_paths.tsv", rows)


def opened_gap(learned):
    totals = []
    alternatives = {
        "normal": WORDS,
        "before_o_only": [*WORDS[:6], "o"],
        "joined": [*WORDS[:5], "cheeyor", *WORDS[7:]],
        "after_or": [*WORDS[:6], "oraiin", WORDS[8]],
    }
    for mode, sentence in alternatives.items():
        count = n = 0
        for r in learned:
            key = reconstruct(r)
            actions = tuple(r["actions"].split())
            now = [(i, i, ()) for i in range(68)]
            for w in sentence:
                now = extend(key, actions, now, w)
            count += bool(now)
            n += len(now)
            if key == FIXED and actions in (TOP, EXTRA):
                assert [(s + 1, spell(seq), p + 1) for s, p, seq in now] == list(
                    starts(" ".join(sentence), BOCCACCIO, actions)
                )
        totals.append({"mode": mode, "cards": count, "starts": n, "text": " ".join(sentence)})
        print(mode, count, n)
    return totals


def run(folder):
    control()
    direct_check(folder)
    solved = [row["actions"] for row in read_tsv(folder / "gate_cards.tsv")]
    learned = list(read_tsv(folder / "gate_leave_cards.tsv"))
    assert sorted(row["actions"] for row in learned if row["accept"]) == sorted(solved)
    assert " ".join(EXTRA) in [row["actions"] for row in learned]
    write(folder / "gate_joins.tsv", opened_gap(learned))
    progress = []
    binding = []
    for idx, row in enumerate(learned, 1):
        key = reconstruct(row)
        current = [(k, k, ()) for k in range(68)]
        commands = tuple(row["actions"].split())
        digits = tuple(SPECIAL.index(x) for x in commands)
        for n, w in enumerate(WORDS, 1):
            current = extend(key, commands, current, w)
            assert bool(current) == bool(arms(paper(key, prefix(n)), digits))
            count = Counter()
            for s, p, slots in current:
                if n >= 5:
                    assert slots[1] == slots[4] == (11, 12, 4)
                    assert slots[3][-2:] == (12, 4)
                    count["same" if slots[1] == slots[3] else "different"] += 1
                if n >= 7:
                    assert len(slots[3]) == 3
            if commands in (TOP, EXTRA) and key == FIXED:
                found = [(p, seq) for s, p, seq in current if s == 10]
                if found:
                    p, seq = found[0]
                    binding.append(
                        {
                            "cut": commands[27],
                            "word": n,
                            "text": w,
                            "input": spell(seq[-1:]),
                            "next": p + 1,
                            "all_starts": len(current),
                        }
                    )
            progress.append(
                {
                    "id": idx,
                    "length": n,
                    "last": w,
                    "starts": len(current),
                    "same": count["same"],
                    "different": count["different"],
                }
            )
        assert bool(current) == bool(row["accept"])
    summaries = []
    for i, w in enumerate(WORDS, 1):
        here = [x for x in progress if x["length"] == i]
        summaries.append(
            {
                "words": i,
                "last": w,
                "cards": sum(r["starts"] > 0 for r in here),
                "starts": sum(r["starts"] for r in here),
                "same": sum(r["same"] > 0 for r in here),
                "different": sum(r["different"] > 0 for r in here),
            }
        )
        print(*summaries[-1].values())
    assert len(binding) == 15
    write(folder / "gate_seven.tsv", summaries)
    write(folder / "gate_28.tsv", sorted(binding, key=lambda r: (r["cut"], r["word"])))
    write(folder / "gate_lengths.tsv", progress)


if __name__ == "__main__":
    run(output(__doc__))
