"""Look for short written windows that distinguish the two inner settings."""

from common import write
from common import output
from half_memory import X
from common import samples
from common import capacity
from half_memory import after
from half_memory import cycle
from half_memory import STATES
from half_memory import decode
from half_memory import encode
from half_memory import symbol
from collections import Counter
from functools import lru_cache
from half_memory import inverse

ACTIVE = 14
OMIT = {"f57v", "f66r", "f108v"}


def small(state, limit):
    """Produce complete strings and all prefixes of at most the given raw length."""
    full = {}
    pieces = set()

    def visit(s, text, word):
        assert text not in full
        full[text] = word
        if len(text) >= limit:
            return
        for u, p, r, c in inverse(*s):
            joined = text + u
            for i in range(len(text) + 1, min(len(joined), limit) + 1):
                pieces.add(joined[:i])
            if len(joined) <= limit:
                visit(after(*s, p, r, u, True), joined, word + c)

    visit(state, "", "")
    return full, pieces


def short(directory):
    a, b = small((53, 2), 4)
    c, d = small((53, 36), 4)
    rows = []
    for mode, s, t in (("full", set(a), set(c)), ("prefix", b, d)):
        for home, left, right in ((2, s, t), (36, t, s)):
            choices = left - right
            size = min(map(len, choices))
            for w in sorted(v for v in choices if len(v) == size):
                rows.append(
                    {"mode": mode, "home": home, "n": size, "word": w, "letters": (a if home == 2 else c).get(w, "")}
                )
    write(directory / "half_short.tsv", rows)
    for h, v in ((2, a), (36, c)):
        for text, letter in v.items():
            assert decode((53, h), text)[0] == letter
    print(rows[:8], flush=True)


def move(state, p, u, trigger):
    s, h = state
    return cycle(s + p - h), 36 if u[0] == "q" and (p - 1) % 17 + 1 == trigger else 2


@lru_cache(120000)
def finish(state, text, trigger):
    at = 0
    while at < len(text):
        for u, p, r, c in inverse(*state):
            if text.startswith(u, at):
                state = move(state, p, u, trigger)
                at += len(u)
                break
        else:
            return None
    return state


@lru_cache(None)
def ends(trigger):
    counts = Counter(finish((s, 2), X, trigger) for s in range(1, 69))
    assert counts == {(46, 2): 66, (24 if trigger == 9 else 58, 2): 2}
    return tuple(sorted(counts.items()))


def validate():
    assert all(finish((53, h), "keedy", ACTIVE) == (46, 2) for h in (2, 36))
    for state, text in (((53, 2), "cu"), ((53, 36), "ab")):
        assert encode(state, text) == ("keedy", (46, 2))
    assert {(p - 1) % 17 + 1 for p in range(1, 69) if symbol(p) == "@171;"} == {ACTIVE}
    for state in STATES:
        for t in (0, ACTIVE):
            for text in (X, X * 3 + "qotey", "qokeey", "qokeee", "qoked", "qokeedychey"):
                answer = decode(state, text, bool(t))
                assert (answer and answer[-1]) == finish(state, text, t)
    for t in range(18):
        ends(t)
    print("Physical endings after X", ends(ACTIVE), "unshifted", ends(0), flush=True)


def observations(book):
    for line in capacity.runs(book):
        if line[0]["page"] in OMIT:
            continue
        words = tuple(t["word"] for t in line)
        for i, v in enumerate(line):
            if words[i].startswith("qo"):
                yield "qo", v, words[i:]
            if words[i] == X and words[i + 1 :]:
                yield "X", v, words[i + 1 :]


def sites(v, seq):
    return {"locus": v["locus"], "slot": v["position"], "text": " ".join(seq)}


def directed(seq):
    assert seq[0].startswith("qo")
    text = seq[0][2:]
    return tuple(finish((53, h), text, ACTIVE) is not None for h in (2, 36))


def window(v, seq):
    live = [dict(ends(t)) for t in range(18)]
    row = sites(v, seq)
    for i, word in enumerate(seq):
        for t, d in enumerate(live):
            nxt = Counter()
            for state, n in d.items():
                target = finish(state, word, t)
                if target:
                    nxt[target] += n
            live[t] = nxt
        totals = [sum(d.values()) for d in live]
        yield dict(**row, stop=i + 1, last=word, before=int(seq[0].startswith("q")), xx=int(seq[0] == X)), totals
        if not any(totals):
            break


def summarize(rows, scope):
    for t in range(18):
        yield {
            "scope": scope,
            "trigger": t,
            "places": len(rows),
            "read": sum(int(tally[t] > 0) for row, tally in rows),
            "initial": sum(tally[t] for row, tally in rows),
            "lose": sum(int(tally[t] == 0 < tally[0]) for row, tally in rows),
            "win": sum(int(tally[0] == 0 < tally[t]) for row, tally in rows),
        }


def inspect(directory):
    book = next(b for n, b in samples() if n == "agreement")
    by_q = []
    by_x = []
    early = []
    by_line = []
    for mode, v, seq in observations(book):
        if mode == "qo":
            a, b = directed(seq)
            by_q.append(dict(**sites(v, seq[:1]), ordinary=int(a), opposite=int(b)))
            continue
        results = list(window(v, seq))
        by_x.append(results[0])
        last = results[-1]
        assert len(results) == len(seq) or not any(last[1])
        by_line.append(last)
        first = next((x for x in results if bool(x[1][0]) != bool(x[1][ACTIVE])), None)
        if first:
            r, s = first
            early.append(dict(**r, ordinary=s[0], opposite=s[ACTIVE]))
    rows = []
    for group, data in (("next", by_x), ("line", by_line)):
        for part, condition in (("all", None), ("q", "before"), ("pair", "xx")):
            sub = [(r, t) for r, t in data if not condition or r[condition]]
            rows.extend(summarize(sub, group + "_" + part))
    write(directory / "half_hold.tsv", rows)
    write(directory / "half_fixed.tsv", by_q)
    write(directory / "half_windows.tsv", (dict(**r, ordinary=s[0], opposite=s[ACTIVE]) for r, s in by_x))
    if early:
        write(directory / "half_first.tsv", early)
    print("Fixed start", Counter((v["ordinary"], v["opposite"]) for v in by_q))
    print("First disagreement at distinct X sites", len(early))
    for r in rows:
        if r["trigger"] in (0, ACTIVE):
            print(r)
    for v in sorted(early, key=lambda r: r["stop"])[:4]:
        print(v)


def run(directory):
    validate()
    short(directory)
    inspect(directory)


if __name__ == "__main__":
    run(output(__doc__))
