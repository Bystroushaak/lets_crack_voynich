"""Check conditional agreement intervals for all changes of the inner reset trigger."""

from common import write
from common import output
from common import samples
from common import capacity
from half_context import end
from half_visible import OMIT
from half_memory import STATES
from collections import Counter
from functools import lru_cache
from half_memory import actions
from half_visible import ACTIVE
from half_visible import finish
from bodies_next import read_tsv

DOMAINS = tuple((s, 2) for s in range(1, 69))
ALL = (1 << 18) - 1
SHIFT = ALL - 1


@lru_cache(140000)
def advance(domain, word, trigger):
    return tuple(sorted({r for state in domain if (r := finish(state, word, trigger)) is not None}))


def windows(terms):
    for i in range(len(terms)):
        live = {t: DOMAINS for t in range(18)}
        seen = False
        for j in range(i, len(terms)):
            word = terms[j]
            here = "q" in word
            seen = seen or here
            live = {t: v for t, states in live.items() if (v := advance(states, word, t if here else 0))}
            if not live:
                break
            if seen:
                yield i, j, sum(1 << t for t in live)


def decode_from(start, seq, trigger):
    state = start
    parts = []
    last = []
    for word in seq:
        at = 0
        msg = ""
        while at < len(word):
            s, h = state
            branches = ((c, p, u) for c, (p, r, u) in actions(s, h).items() if word.startswith(u, at))
            part = max(branches, key=lambda m: len(m[2]), default=None)
            if not part:
                return None
            c, p, u = part
            msg += c
            last.append(p)
            h1 = 36 if u[0] == "q" and (p - 1) % 17 + 1 == trigger else 2
            state = (s + p - h - 1) % 68 + 1, h1
            at += len(u)
        parts.append(msg)
    return " ".join(parts), state, tuple(last)


def check_word(seq, mask):
    for t in range(18):
        possible = set()
        for state in STATES:
            w = decode_from(state, seq, t)
            if w:
                possible.add(w[1])
        assert set(end(tuple(seq), t)) == possible
        assert bool(possible) == bool((mask >> t) & 1)


def planted():
    for s, h in STATES:
        h2 = 38 - h
        other = (s + 33) % 68 + 1, h2
        assert actions(s, h) == actions(*other)
        for word in ("qokeey", "qokees", "qokeeey", "chey", "daiin"):
            assert finish((s, h), word, ACTIVE) == finish(other, word, ACTIVE)
    # Force the trigger of the second q at 171 by preceding it with qy.
    seq = ("qy", "qokeeey")
    mask = next(m for l, r, m in windows(seq) if (l, r) == (0, 1))
    assert mask == (ALL ^ (1 << ACTIVE))
    check_word(seq, mask)


def run(directory):
    planted()
    book = next(b for n, b in samples() if n == "agreement")
    total = Counter()
    changed = []
    for line in capacity.runs(book):
        if line[0]["page"] in OMIT or not any("q" in x["word"] for x in line):
            continue
        terms = tuple(v["word"] for v in line)
        for i, j, mask in windows(terms):
            total[mask] += 1
            if mask != ALL:
                changed.append(
                    {
                        "locus": line[0]["locus"],
                        "start": line[i]["position"],
                        "end": line[j]["position"],
                        "text": " ".join(terms[i : j + 1]),
                        "mask": mask,
                        "off": mask & 1,
                        "active": mask >> ACTIVE & 1,
                        "available": " ".join(str(t) for t in range(1, 18) if mask >> t & 1),
                    }
                )
    print("Nonempty intervals with q", sum(total.values()), "support counts", total, flush=True)
    stats = []
    for t in range(18):
        values = [r for r in changed if r["mask"] >> t & 1]
        stats.append(
            {
                "trigger": t,
                "extra": sum(not r["off"] for r in values),
                "lost": sum(r["off"] and not r["mask"] >> t & 1 for r in changed),
                "read": len(values) + total[ALL],
            }
        )
    write(directory / "half_trigger.tsv", stats)
    write(directory / "half_divergence.tsv", changed)
    unique = {(tuple(v["text"].split()), v["mask"]) for v in changed}
    for words, mask in unique:
        check_word(words, mask)
    found = read_tsv(directory / "half_context.tsv")
    for v in found:
        assert any(
            a["mask"] == SHIFT and all(str(a[s]) == v[s] for s in ("locus", "start", "end", "text")) for a in changed
        )
    print("Checked", len(unique), "distinct text windows with literal replay", flush=True)
    print("Trigger sensitivity", sum(r["mask"] & SHIFT not in (0, SHIFT) for r in changed))
    for r in sorted(changed, key=lambda v: len(v["text"]))[:6]:
        print(r)


if __name__ == "__main__":
    run(output(__doc__))
