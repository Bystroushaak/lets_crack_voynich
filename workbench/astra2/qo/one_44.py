"""
The printed one-home table distinguishes an extra ordinary ch on f45r.3.
Keep the geometry and all training paths available while varying command digits.
The training constraints refer to the uncontracted underlying writing.
"""

from common import folio
from common import write
from common import output
from one_home import LABELS
from one_bench import ORDERS
from one_bench import SAMPLE
from one_home import COMMANDS
from read_gate import SPECIAL
from gate_joint import physical
from one_bench import ALTERNATE
from one_bench_check import ALL
from bodies_next import read_tsv
from gate_joint import sequences
from one_bench_check import full
from gate_joint import write_back
from one_bench_check import FIXED
from one_bench_check import terms
from one_bench_check import from_ink
from one_bench_check import run_words

FIVE = "qo chcthy kchol daiin qoaiin"
OTHER = (
    ("aly",),
    ("qokedy", "shey", "kal", "okedy", "yfchedy", "tedy", "lolor"),
    ("shedy", "qokey", "qokedy", "chey", "dar", "okey", "okeshy", "olchy"),
)


def trace(m):
    return " ".join("".join(LABELS[s - 1] for s in w) for g in m for w in g)


def direct(seq, cmd):
    active = dict(zip(ALL, ALL, strict=True))
    for j, row in enumerate(seq):
        if j:
            active = {s: 1 + (v + 49) % 68 for s, v in active.items()}
        active = run_words(active, row, FIXED, cmd)
        if not active:
            break
    return active


def verified(seq, cmd, top):
    route = physical(FIXED, 50, cmd, seq, top)
    assert route and write_back(FIXED, 50, cmd, route, top) == seq
    return trace(route)


def f45(folder):
    for reading in ("zl", "it"):
        words = folio("f45r", reading)["f45r.3"][:5]
        assert " ".join(w.written for w in words) == FIVE
        assert all(not w.uncertain and len(w.variants) == 1 for w in words)
        assert all(w.before == " " for w in words[1:])
    records = []
    for mode in ORDERS:
        seq = from_ink(FIVE, mode)
        assert len(full(seq, FIXED, 50, COMMANDS)) == (0 if mode == "t" else 37)
        for cut in ("q", "qo"):
            top = COMMANDS.index(cut) + 1
            for j, w in enumerate(seq[0], 1):
                result = run_words({1: top}, (w,), FIXED, COMMANDS)
                n = 0 if w.startswith("q") else FIXED.row[terms(w)[0]]
                after = result.get(1, "")
                records.append(
                    {
                        "order": mode,
                        "first": cut,
                        "word": j,
                        "raw": w,
                        "top": top,
                        "ordinary": n,
                        "command": COMMANDS[top - 1],
                        "after": after,
                    }
                )
                if not after:
                    break
                top = after
    write(folder / "bench_45.tsv", records)
    assert next(t["top"] for t in records if t["order"] == "t" and t["word"] == 5) == 44


def variation(folder):
    groups = sequences(folder, False)
    assert len(groups) == 5234 and OTHER in groups
    assert {
        r["first"]
        for r in read_tsv(folder / "gate_break_sites.tsv")
        if r["strict"] == "1" and r["left"] == "aly" and r["right"] == " ".join(OTHER[1])
    } == {"f84v.31"}
    extras = [from_ink(text, mode) for text in (SAMPLE, ALTERNATE) for mode in ORDERS]
    expected = [verified(seq, COMMANDS, 1) for seq in extras]
    actual = []
    locations = []
    for pos in ALL:
        if pos == 44:
            continue
        for other in SPECIAL:
            if other == COMMANDS[pos - 1]:
                continue
            for val in ("q", "qo"):
                test = list(COMMANDS)
                test[43] = val
                test[pos - 1] = other
                if direct(OTHER, test):
                    locations.append((val, pos, other))
    assert len(locations) == 12
    for value, pos, y in [(s, 0, "") for s in SPECIAL] + locations:
        cmd = list(COMMANDS)
        cmd[43] = value
        if pos:
            cmd[pos - 1] = y
        fails = [s for s in groups if not direct(s, cmd)]
        count = [len(full(from_ink(FIVE, mode), FIXED, 50, cmd)) for mode in ORDERS]
        assert count[0] == count[1]
        assert all(verified(seq, cmd, 1) == wanted for seq, wanted in zip(extras, expected, strict=True))
        n66 = min(len(direct(s, cmd)) for s in extras)
        if not fails:
            for seq in groups:
                verified(seq, cmd, min(direct(seq, cmd)))
        if not pos:
            assert fails == ([] if value == "qok" else [OTHER])
        result = {
            "at44": value,
            "position": pos,
            "other": y,
            "miss": len(fails),
            "one": count[2],
            "two": count[0],
            "all66": n66,
            "first": " / ".join(" ".join(a) for a in fails[0]) if fails else "",
        }
        actual.append(result)
        print(result, flush=True)
    write(folder / "bench_44.tsv", actual)


def refit(folder):
    """Find a closest valid table with a short command at 44. Count edits, not mismatched excerpts."""
    import tempfile
    from gate_pin import Context
    from gate_joint import binary
    from itertools import combinations
    from gate_joint import certificate

    original = tuple(SPECIAL.index(s) for s in COMMANDS)
    offered = {
        int(r["top"]): tuple(SPECIAL.index(t) for t in r["commands"].split()) for r in read_tsv(folder / "gate_pin.tsv")
    }
    changes = []
    reports = []
    with tempfile.TemporaryDirectory() as tmp:
        ctx = Context(binary(tmp), folder)
        assert ctx.key == FIXED
        assert ctx.solve(tuple(enumerate(original, 1)))[1] == original
        for val in (0, 1):
            root = ((44, val),)
            must = {}
            for p, options in offered.items():
                if len(options) == 1:
                    continue
                available = tuple(x for x in options if ctx.solve(root + ((p, x),))[0] >= 0)
                assert available
                forced = original[p - 1] not in available
                if forced:
                    must[p] = available
                changes.append(
                    {
                        "at44": SPECIAL[val],
                        "top": p,
                        "original": COMMANDS[p - 1],
                        "allowed": " ".join(SPECIAL[q] for q in available),
                        "must": int(forced),
                    }
                )
            print("Required edits", val, must, flush=True)
            remaining = tuple(p for p in ALL if p not in must and len(offered[p]) > 1)
            free = set(must)
            extras = [from_ink(text, mode) for text in (SAMPLE, ALTERNATE) for mode in ORDERS]
            expected = [verified(seq, COMMANDS, 1) for seq in extras]
            for count in range(len(remaining) + 1):
                attempts = 0
                found = 0
                for additional in combinations(remaining, count):
                    attempts += 1
                    keep = tuple((j, original[j - 1]) for j in remaining if j not in additional)
                    idx, v = ctx.solve(keep + root)
                    if idx < 0:
                        continue
                    found += 1
                    cmd = tuple(SPECIAL[r] for r in v)
                    changed = {j for j in ALL if v[j - 1] != original[j - 1]}
                    assert changed == free.union(additional)
                    assert certificate(FIXED, 50, v, ctx.samples) == 5234
                    a = full(from_ink(FIVE, "t"), FIXED, 50, cmd)
                    assert a
                    minimum = min(len(full(seq, FIXED, 50, cmd)) for seq in extras)
                    same = all(
                        1 in direct(seq, cmd) and verified(seq, cmd, 1) == wanted
                        for seq, wanted in zip(extras, expected, strict=True)
                    )
                    reports.append(
                        {
                            "at44": SPECIAL[val],
                            "edits": len(changed),
                            "values": " ".join(f"{p}={cmd[p-1]}" for p in sorted(changed)),
                            "starts": len(a),
                            "f66": minimum,
                            "same": int(same),
                            "splits": sum(len(set(cmd[k::17])) > 1 for k in range(17)),
                            "commands": " ".join(cmd),
                        }
                    )
                print("Extra", count, "tested", attempts, "possible sets", found, flush=True)
                if found:
                    break
    write(folder / "bench_pins.tsv", changes)
    write(folder / "bench_new.tsv", reports)


if __name__ == "__main__":
    target = output(__doc__)
    f45(target)
    variation(target)
    refit(target)
