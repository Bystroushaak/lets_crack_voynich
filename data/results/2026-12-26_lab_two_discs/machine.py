"""
Two discs, prefix and core; per word the letter picks which disc the hand turns and how far (prefix_key's next).

Anchor: f85r1.33 `otar ytar` (core `ta` and end `r` stay, the prefix turns o -> y); f85r1.15 `okaiin okal`
(prefix and core stay); f66r.54 `qokeody qokeody` and f85r1.30 `chdy chdy` (nothing visible turns).
Machine: prefix disc of NP places (B's prefixes of core words dealt to them, B's frequencies within a place),
core disc of 17 places (free_homo's pools). Letters: one is step 0 (Latin `s`), NP - 1 turn the prefix disc by
1..NP-1, the rest turn the core disc by distinct steps. Writer: apply the move, write a prefix of the new prefix
place and a core of the new core place; the word keeps B's end. Reader: place of prefix and core, difference to the
previous word (line start = 0, 0) -> the move -> the letter.
Forced: two neighbours with the same prefix type had the core disc turn (or step 0), so their cores differ unless
the letter was `s`; a repeated core needs a prefix move (or `s`).
"""

from __future__ import annotations

import sys
import random
import importlib.util
from pathlib import Path
from collections import Counter

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, RESULTS / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


pk = load("prefix_key", "2026-12-26_lab_prefix_key/machine.py")
dg = load("prefix_key_diag", "2026-12-26_lab_prefix_key/diag.py")
sp, fh, ar = dg.sp, pk.fh, pk.ar
N, S = 17, 14


class TwoDiscs:
    def __init__(self, seed: int, np_: int) -> None:
        rng = random.Random(seed)
        self.np, self.homo = np_, fh.FreeHomo(seed)
        freq = Counter(w[0] for ls in pk.b_words("zl").values() for ln in ls for w in ln if pk.is_core(w[1]))
        load_, self.p_place = [0] * np_, {}
        self.p_pool = [[] for _ in range(np_)]
        for t in sorted(freq, key=lambda t: (-freq[t], rng.random())):
            j = min(range(np_), key=lambda i: (load_[i], rng.random()))
            load_[j] += freq[t]
            self.p_place[t] = j
            self.p_pool[j].append(t)
        self.p_w = [[freq[t] for t in pool] for pool in self.p_pool]
        core_steps = rng.sample(range(1, N), N - np_)
        moves = [("P", d) for d in range(1, np_)] + [("M", d) for d in core_steps]
        rng.shuffle(moves)
        letters = [l for l in range(N) if l != S]
        self.move = {S: ("0", 0), **dict(zip(letters, moves))}
        self.letter = {v: k for k, v in self.move.items()}
        self.rng = random.Random(seed + 3)

    def write_line(self, letters: list[int]) -> list[tuple[str, str]]:
        p = m = 0
        out = []
        for l in letters:
            disc, d = self.move[l]
            if disc == "P":
                p = (p + d) % self.np
            elif disc == "M":
                m = (m + d) % N
            pre = self.rng.choices(self.p_pool[p], self.p_w[p])[0]
            out.append((pre, self.homo.write([m])[0]))
        return out

    def read_line(self, words: list[tuple[str, str]]) -> list[int]:
        p = m = 0
        out = []
        for pre, core in words:
            np_, nm = self.p_place[pre], self.homo.read([core])[0]
            dp, dm = (np_ - p) % self.np, (nm - m) % N
            assert not (dp and dm)
            out.append(self.letter[("P", dp)] if dp else self.letter[("M", dm)] if dm else S)
            p, m = np_, nm
        return out


def plant(seed: int, np_: int) -> dict[str, list[list[tuple[str, str, str]]]]:
    stream = ar.units()["LAT letters"][0]
    wr, at, out = TwoDiscs(seed, np_), 0, {}
    for f, lines in pk.b_words("zl").items():
        rows = []
        for ln in lines:
            slots = [i for i, w in enumerate(ln) if pk.is_core(w[1])]
            letters = stream[at : at + len(slots)]
            at += len(slots)
            words = wr.write_line(letters)
            assert wr.read_line(words) == letters
            new = list(ln)
            for i, (pre, core) in zip(slots, words):
                new[i] = (pre, core, ln[i][2])
            rows.append(new)
        out[f] = rows
    return out


def repeats(name: str, by_folio: dict, rng: random.Random) -> str:
    lines = [l for ls in by_folio.values() for l in ls]
    cells = []
    for same in (True, False):
        h, t = dg.rep(lines, same)
        null = [dg.rep(sp.shuffled(lines, rng), same) for _ in range(20)]
        nh = sum(x[0] for x in null) / sum(x[1] for x in null) * t
        cells.append(f"{'same' if same else 'diff'} P x{h / nh:.2f} ({t})")
    return " | ".join(cells)


def main() -> None:
    rng = random.Random(1)
    print("== core repeat of adjacent core words (obs / in-line shuffle), by shared prefix type", flush=True)
    for r in ("zl", "it"):
        print(f"  B {r:16} " + repeats(r, pk.b_words(r), rng), flush=True)
    for np_ in (3, 5, 6):
        for seed in (1, 2):
            print(f"  TWO_DISCS NP={np_} s{seed} " + repeats("", plant(seed, np_), rng), flush=True)


if __name__ == "__main__":
    main()
