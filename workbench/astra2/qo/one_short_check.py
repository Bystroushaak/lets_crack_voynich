"""
Verify all reported passes with the physical 17-position reader.
Re-test the nine bases of the 245 linked settings even if the new
opening screen already excludes them.
"""

from common import write
from common import output
from one_short import hand
from zero_words import ABC
from one_spell import sample
from one_short import aligned
from one_short import extract
from one_short import eligible
from zero_test import mappings
from collections import Counter
from gate_extend import Setting
from bodies_next import read_tsv
from collections import defaultdict


def placement(r):
    return Setting(*(int(r[x]) for x in Setting._fields))


def residue(n):
    return (int(n) - 1) % 17 + 1


def run(folder):
    base = mappings(ABC)
    active = Counter()
    for r in read_tsv(folder / "gate_joint.tsv"):
        if int(r["passes"]):
            s = Setting(int(r["row"]), residue(r["home"]), residue(r["after"]), int(r["gap"]) % 17)
            assert all(residue(x) == int(v) for x, v in zip(r["rim"].split(), base[s.row], strict=True))
            active[s] += 1
    assert len(active) == 9 and sum(active.values()) == 245
    good = defaultdict(set)
    for r in read_tsv(folder / "dain_keys.tsv"):
        if r["miss"] == "0":
            tag = (int(r["panel"]), int(r["isolated"]))
            good[tag].add((placement(r), int(r["extra"])))
    fragments = list(sample())
    checks = []
    linked = []
    for panel in (0, 1):
        for keep in (False, True):
            source = (
                fragments if not panel else fragments + list(aligned(lambda w, keep=keep: eligible(w, False, keep)))
            )
            group = extract(source, keep)
            relevant = sorted(group, key=lambda g: -len(g.words))
            passes = good[panel, int(keep)]
            for s, d in sorted(passes):
                assert all(hand(c, s, base, d) for c in relevant)
            count = 0
            for key, number in sorted(active.items()):
                states = []
                for d in range(17):
                    reason = next((c for c in relevant if not hand(c, key, base, d)), None)
                    assert (reason is None) == ((key, d) in passes)
                    if reason is None:
                        states.append(d)
                    if key == Setting(66, 11, 11, 0) or not keep and not panel and d == 0:
                        checks.append(
                            dict(
                                panel=panel,
                                isolated=int(keep),
                                **key._asdict(),
                                extra=d,
                                why=reason.where if reason else "",
                                text=" ".join(reason.words) if reason else ""
                            )
                        )
                linked.append(
                    dict(
                        panel=panel,
                        isolated=int(keep),
                        **key._asdict(),
                        physical=number,
                        restored=int(bool(states)),
                        extra=" ".join(map(str, states))
                    )
                )
                count += number * bool(states)
            print(panel, keep, len(group), len(passes), count, flush=True)
            assert count == (0 if panel else 137)
    write(folder / "dain_carried.tsv", linked)
    write(folder / "dain_hand.tsv", checks)


if __name__ == "__main__":
    run(output(__doc__))
