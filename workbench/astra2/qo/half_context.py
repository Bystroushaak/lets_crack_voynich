"""Check left context for the observability of the temporary half turn."""

from common import write
from common import output
from common import samples
from common import capacity
from half_visible import OMIT
from half_memory import STATES
from half_memory import decode
from half_memory import encode
from collections import Counter
from functools import lru_cache
from half_visible import ACTIVE
from half_visible import finish


@lru_cache(120000)
def apply(active, word, t):
    return tuple(sorted({z for s in active if (z := finish(s, word, t)) is not None}))


def end(seq, t):
    live = STATES
    for word in seq:
        live = apply(live, word, t)
    return live


def direct(seq, t):
    outputs = {}
    for s in STATES:
        current = s
        message = []
        for w in seq:
            got = decode(current, w, bool(t))
            if got is None:
                break
            msg, current = got
            message.append(msg)
        else:
            assert encode(s, "".join(message), bool(t)) == ("".join(seq), current)
            outputs[s] = (" ".join(message), current)
    assert set(end(tuple(seq), t)) == {z for _, z in outputs.values()}
    return outputs


def checks():
    for seq, t in ((("f", "qokees"), ACTIVE), (("qy", "qokeeey"), 0)):
        for j in (0, ACTIVE):
            assert all(direct((w,), j) for w in seq)
            assert bool(direct(seq, j)) == (j == t)
    assert direct(("qokeedy",) * 3, 0)
    assert direct(("qokeedy",) * 3, ACTIVE)
    print("Both directions and repeat checked", flush=True)


def intervals(line):
    words = tuple(t["word"] for t in line)
    for i in range(len(words)):
        a = b = STATES
        for j in range(i, len(words)):
            a = apply(a, words[j], 0)
            b = apply(b, words[j], ACTIVE)
            if not (a or b):
                break
            if bool(a) != bool(b):
                yield i, j, ACTIVE if b else 0
                # Both languages are closed under removal of complete
                # words from either end. Later differences contain this one.
                break


def minimal(line):
    words = tuple(t["word"] for t in line)
    candidates = list(intervals(line))
    for i, j, t in candidates:
        if any(start > i and stop <= j for start, stop, _ in candidates):
            continue
        seq = words[i : j + 1]
        assert "q" in "".join(seq)
        assert not direct(seq, ACTIVE - t)
        live = direct(seq, t)
        assert live
        start = min(live)
        text, stop = live[start]
        assert all(end(ss, u) for ss in (seq[1:], seq[:-1]) for u in (0, ACTIVE))
        yield {
            "locus": line[0]["locus"],
            "start": line[i]["position"],
            "end": line[j]["position"],
            "words": len(seq),
            "trigger": t,
            "inputs": len(live),
            "text": " ".join(seq),
            "source": text,
            "s": start[0],
            "h": start[1],
            "after": stop[0],
            "inner": stop[1],
        }


def run(directory):
    checks()
    book = next(b for n, b in samples() if n == "agreement")
    total = Counter()
    rows = []
    for run in capacity.runs(book):
        if run[0]["page"] in OMIT or not any("q" in t["word"] for t in run):
            continue
        total["runs"] += 1
        total["words"] += len(run)
        total["contain_q"] += sum("q" in t["word"] for t in run)
        rows.extend(minimal(run))
    by_length = sorted(rows, key=lambda x: x["words"])
    if rows:
        write(directory / "half_context.tsv", by_length)
    print(total)
    print(Counter((r["words"], r["trigger"]) for r in rows))
    for t in (0, ACTIVE):
        side = [v for v in rows if v["trigger"] == t]
        print(t, len(side), len({v["locus"] for v in side}), Counter(v["text"] for v in side).most_common(4))
        for r in sorted(side, key=lambda row: row["words"])[:4]:
            print(r)
    write(
        directory / "half_context_summary.tsv",
        [
            dict(
                **total,
                trigger=t,
                sites=sum(v["trigger"] == t for v in rows),
                lines=len({v["locus"] for v in rows if v["trigger"] == t}),
            )
            for t in (0, ACTIVE)
        ],
    )


if __name__ == "__main__":
    run(output(__doc__))
