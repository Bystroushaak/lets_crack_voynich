"""
Test the TABLE.toml cell `hold-across-space` (and alternatives across a space) on clean anchors
f66r/f85r1, planted texts from the writer itself, and Currier B (ZL + IT) against line-shuffle
and ending-matched (seam-preserving) nulls.
"""

from __future__ import annotations

import random
import statistics
from collections import Counter, defaultdict
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(ROOT))

import harness
import table

SEED = 20261227
N_NULL = 200
POINTERS = 4
INPUTS = 17


class SpaceStepMachine:
    """
    Reversible 4x17 wheel table machine parameterized by pointer delta across a space
    (0 = hold-across-space, -1 = continue next-pointer, +1, +2) and optional fixed-input override.
    """

    def __init__(self, base: table.Frame, space_delta: int = 0, use_fixing: bool = True) -> None:
        self.base = base
        self.space_delta = space_delta
        self.use_fixing = use_fixing
        self._word_cache: dict[str, tuple[tuple[int, int, int], ...]] = {}

    def first_pointer(self, last: int, first_input: int) -> int:
        if self.use_fixing and first_input in self.base.fixing:
            return self.base.fixed
        return (last - 1 + self.space_delta) % POINTERS + 1

    def write(self, start: int, groups: list[tuple[int, ...]]) -> list[list[tuple[int, int, str]]]:
        cells = []
        last = start
        for index, group in enumerate(groups):
            pointer = self.first_pointer(last, group[0]) if index else start
            for number in group:
                cells.append([index, pointer, number, self.base.pieces[pointer - 1][number - 1]])
                last = pointer
                pointer = self.base.after(pointer)

        for i in range(len(cells) - 1):
            cell, following = cells[i], cells[i + 1]
            if (cell[1], cell[2]) == self.base.choosing:
                cell[3] = self.base.choice(following[3][0])

        trace: list[list[tuple[int, int, str]]] = [[] for _ in groups]
        for index, pointer, number, piece in cells:
            trace[index].append((pointer, number, piece))
        return trace

    def word_modes(self, word: str) -> tuple[tuple[int, int, int], ...]:
        """
        Return all (start_ptr, end_ptr, first_input) tuples that can write `word` alone
        (ignoring cross-word piece-by-next-sign on the very last piece of `word`).
        """
        cached = self._word_cache.get(word)
        if cached is not None:
            return cached

        res: set[tuple[int, int, int]] = set()
        n = len(word)

        def dfs(sign: int, last: int, start_p: int, first_n: int) -> None:
            if sign == n:
                res.add((start_p, last, first_n))
                return
            ptrs = [self.base.after(last)] if sign else range(1, POINTERS + 1)
            for p in ptrs:
                row = self.base.pieces[p - 1]
                for num in range(1, INPUTS + 1):
                    if (p, num) == self.base.choosing:
                        cands = set(dict(self.base.chosen).values()) | {self.base.otherwise}
                    else:
                        cands = (row[num - 1],)
                    for piece in cands:
                        if not word.startswith(piece, sign):
                            continue
                        nxt = sign + len(piece)
                        if (p, num) == self.base.choosing and nxt < n:
                            if piece != self.base.choice(word[nxt]):
                                continue
                        sp = p if sign == 0 else start_p
                        fn = num if sign == 0 else first_n
                        dfs(nxt, p, sp, fn)

        dfs(0, 0, 0, 0)
        out = tuple(sorted(res))
        self._word_cache[word] = out
        return out

    def read_line(self, words: list[str]) -> tuple[int, tuple[int, list[tuple[int, ...]]] | None]:
        """
        Exact reader for a sequence of words under this machine's space rule.
        """
        memo: dict[tuple[int, int, int], tuple[int, tuple]] = {}

        def visit(wi: int, sign: int, last: int) -> tuple[int, tuple]:
            key = (wi, sign, last)
            if key in memo:
                return memo[key]
            if wi == len(words):
                return 1, ()
            ways = 0
            path = None
            w = words[wi]
            for num in range(1, INPUTS + 1):
                if sign:
                    ptrs = [self.base.after(last)]
                elif wi:
                    ptrs = [self.first_pointer(last, num)]
                else:
                    ptrs = list(range(1, POINTERS + 1))
                for p in ptrs:
                    for _, onward in self.base.fitting(words, wi, sign, p, num):
                        found, tail = visit(onward[0], onward[1], p)
                        if found and path is None:
                            path = ((wi, p, num), *tail)
                        ways += found
            memo[key] = (ways, path)
            return ways, path

        ways, path = visit(0, 0, 0)
        if not ways:
            return 0, None
        groups: list[list[int]] = [[] for _ in words]
        for wi, _, num in path:
            groups[wi].append(num)
        return ways, (path[0][1], [tuple(g) for g in groups])

    def pair_ok(self, w1: str, w2: str) -> bool | None:
        m1 = self.word_modes(w1)
        m2 = self.word_modes(w2)
        if not m1 or not m2:
            return None
        for _, e1, _ in m1:
            for s2, _, fn2 in m2:
                if s2 == self.first_pointer(e1, fn2):
                    return True
        return False


def verify_round_trip(machine: SpaceStepMachine, rng: random.Random, n_msg: int = 200) -> tuple[int, int]:
    unique = 0
    for _ in range(n_msg):
        groups = [tuple(rng.randint(1, INPUTS) for _ in range(rng.randint(1, 3))) for _ in range(3)]
        start = rng.randint(1, POINTERS)
        words = table.text_of(machine.write(start, groups)).split()
        ways, found = machine.read_line(words)
        assert ways >= 1, f"Failed to read back written words: {words}"
        assert table.text_of(machine.write(*found)).split() == words
        if ways == 1:
            assert found == (start, groups)
            unique += 1
    return n_msg, unique


def pair_pass_rate(machine: SpaceStepMachine, lines: list[list[str]]) -> tuple[int, int]:
    ok = 0
    tot = 0
    for words in lines:
        for i in range(len(words) - 1):
            res = machine.pair_ok(words[i], words[i + 1])
            if res is not None:
                tot += 1
                if res:
                    ok += 1
    return ok, tot


def line_shuffle_null(
    machine: SpaceStepMachine, lines: list[list[str]], rng: random.Random, n_null: int
) -> list[float]:
    rates = []
    for _ in range(n_null):
        shuffled = []
        for words in lines:
            w = list(words)
            rng.shuffle(w)
            shuffled.append(w)
        ok, tot = pair_pass_rate(machine, shuffled)
        rates.append(ok / tot if tot else 0.0)
    return rates


def seam_matched_null(
    machine: SpaceStepMachine, folio_lines: dict[str, list[list[str]]], rng: random.Random, n_null: int
) -> list[float]:
    """
    Preserve the exact (folio, last_char(w_t)) -> w_{t+1} seam distribution by shuffling w_{t+1}
    only among pairs with the same folio and same last character of w_t.
    """
    buckets: dict[tuple[str, str], list[tuple[str, str]]] = defaultdict(list)
    for folio, lines in folio_lines.items():
        for words in lines:
            for i in range(len(words) - 1):
                w1, w2 = words[i], words[i + 1]
                if machine.word_modes(w1) and machine.word_modes(w2):
                    buckets[(folio, w1[-1])].append((w1, w2))

    # Pre-split into w1 lists and w2 lists
    w1_lists = {k: [p[0] for p in v] for k, v in buckets.items()}
    w2_lists = {k: [p[1] for p in v] for k, v in buckets.items()}
    tot = sum(len(v) for v in buckets.values())

    rates = []
    for _ in range(n_null):
        ok = 0
        for k, w1s in w1_lists.items():
            w2s = list(w2_lists[k])
            rng.shuffle(w2s)
            for a, b in zip(w1s, w2s):
                if machine.pair_ok(a, b):
                    ok += 1
        rates.append(ok / tot if tot else 0.0)
    return rates


def extract_prose_by_folio(edition: str) -> dict[str, list[list[str]]]:
    data = harness.load_b(edition)
    by_folio: dict[str, list[list[str]]] = defaultdict(list)
    for folio, paragraphs in data.items():
        for para in paragraphs:
            for line in para:
                words = [w for w in line.words if w and w.isalpha()]
                if len(words) >= 2:
                    by_folio[folio].append(words)
    return by_folio


def make_plant(machine: SpaceStepMachine, folio_lines: dict[str, list[list[str]]], rng: random.Random) -> dict[str, list[list[str]]]:
    """
    Generate a planted corpus matching the folio and line-length structure of `folio_lines`,
    using `machine.write` with random 1..3-input words.
    """
    out: dict[str, list[list[str]]] = defaultdict(list)
    for folio, lines in folio_lines.items():
        for words in lines:
            groups = [tuple(rng.randint(1, INPUTS) for _ in range(rng.randint(1, 3))) for _ in words]
            start = rng.randint(1, POINTERS)
            written = table.text_of(machine.write(start, groups)).split()
            out[folio].append(written)
    return out


def summarize_against_null(obs_rate: float, null_rates: list[float]) -> str:
    mu = statistics.mean(null_rates)
    sd = statistics.stdev(null_rates) if len(null_rates) > 1 else 0.0
    z = (obs_rate - mu) / sd if sd > 0 else float("inf")
    ge = sum(r >= obs_rate for r in null_rates)
    return f"obs={100*obs_rate:.2f}% null={100*mu:.2f}%±{100*sd:.2f}% z={z:+.2f} p={ge}/{len(null_rates)}"


def main() -> None:
    rng = random.Random(SEED)
    tbl = table.loaded_table()
    base = table.Frame.from_table(tbl)

    print("=== 1. ROUND-TRIP VERIFICATION ===")
    machines = {}
    for delta, use_fix, label in [
        (0, True, "hold+fix (TABLE.toml)"),
        (0, False, "hold-only (delta=0)"),
        (-1, True, "step-1+fix"),
        (-1, False, "step-1-only (continue)"),
        (1, False, "step+1-only"),
        (2, False, "step+2-only"),
    ]:
        m = SpaceStepMachine(base, space_delta=delta, use_fixing=use_fix)
        n_msg, uniq = verify_round_trip(m, rng, 200)
        machines[label] = m
        print(f"  {label:<24}: {n_msg}/{n_msg} round-trip OK ({uniq} unique)")

    m_hold = machines["hold+fix (TABLE.toml)"]

    print("\n=== 2. CLEAN PAGES (f66r + f85r1) ANCHOR COLLISIONS ===")
    clean_lines: list[tuple[str, list[str]]] = []
    for page in ("f66r", "f85r1"):
        for line in harness.load_clean(page):
            if len(line.words) < 3:
                continue
            ws = table.readings_of(line.raw_text)[0]
            clean_lines.append((line.locus, ws))

    for label, m in machines.items():
        ok, tot = pair_pass_rate(m, [ws for _, ws in clean_lines])
        print(f"  {label:<24}: {ok}/{tot} ({100*ok/tot:.1f}%) adjacent writable pairs")

    # Show exact unambiguous collisions on clean pages
    obs_trans: dict[tuple[int, int], list[tuple[int, str, str, str]]] = defaultdict(list)
    for locus, ws in clean_lines:
        for i in range(len(ws) - 1):
            m1, m2 = m_hold.word_modes(ws[i]), m_hold.word_modes(ws[i + 1])
            if not m1 or not m2:
                continue
            e1s = {x[1] for x in m1}
            s2s = {(x[0], x[2]) for x in m2}
            if len(e1s) == 1 and len(s2s) == 1:
                e1 = next(iter(e1s))
                s2, fn2 = next(iter(s2s))
                obs_trans[(e1, fn2)].append((s2, locus, ws[i], ws[i + 1]))

    n_coll = sum(1 for vals in obs_trans.values() if len({v[0] for v in vals}) > 1)
    print(f"  Unambiguous (end_ptr, next_first_input) -> multiple forced start_ptr collisions: {n_coll}/{len(obs_trans)} keys")
    for key in [(2, 1), (2, 14), (2, 10), (4, 1)]:
        if key in obs_trans:
            by_s = defaultdict(list)
            for s2, loc, w1, w2 in obs_trans[key]:
                by_s[s2].append(f"{loc} {w1}->{w2}")
            print(f"    (end P{key[0]}, input {key[1]}): " + " | ".join(f"P{s}: {', '.join(v[:3])}" for s, v in sorted(by_s.items())))

    print("\n=== 3. PLANT CALIBRATION (small sample of 120 lines from ZL structure) ===")
    zl_by_folio = extract_prose_by_folio("zl")
    sample_folios = dict(list(zl_by_folio.items())[:8])
    plant_hold = make_plant(m_hold, sample_folios, rng)
    plant_lines = [line for lines in plant_hold.values() for line in lines]
    p_ok, p_tot = pair_pass_rate(m_hold, plant_lines)
    p_line_null = line_shuffle_null(m_hold, plant_lines, rng, N_NULL)
    p_seam_null = seam_matched_null(m_hold, plant_hold, rng, N_NULL)
    print(f"  PLANT_HOLD vs line_shuffle : {summarize_against_null(p_ok/p_tot, p_line_null)} (pairs={p_tot})")
    print(f"  PLANT_HOLD vs seam_matched : {summarize_against_null(p_ok/p_tot, p_seam_null)} (pairs={p_tot})")

    m_step = machines["step-1-only (continue)"]
    plant_step = make_plant(m_step, sample_folios, rng)
    ps_lines = [line for lines in plant_step.values() for line in lines]
    ps_ok, ps_tot = pair_pass_rate(m_step, ps_lines)
    ps_seam_null = seam_matched_null(m_step, plant_step, rng, N_NULL)
    print(f"  PLANT_STEP-1 vs seam_match : {summarize_against_null(ps_ok/ps_tot, ps_seam_null)} (pairs={ps_tot})")

    print("\n=== 4. CURRIER B (ZL & IT, PROSE P*) AGAINST LINE-SHUFFLE & SEAM-MATCHED NULLS ===")
    for edition in ("zl", "it"):
        by_folio = extract_prose_by_folio(edition)
        all_lines = [line for lines in by_folio.values() for line in lines]
        print(f"  --- Currier B ({edition.upper()}), {len(by_folio)} folios, {len(all_lines)} prose lines ---")
        for label in ["hold+fix (TABLE.toml)", "hold-only (delta=0)", "step-1+fix", "step-1-only (continue)", "step+1-only", "step+2-only"]:
            m = machines[label]
            ok, tot = pair_pass_rate(m, all_lines)
            ln = line_shuffle_null(m, all_lines, rng, N_NULL)
            sn = seam_matched_null(m, by_folio, rng, N_NULL)
            print(f"    {label:<24} (n={tot}):")
            print(f"      line_shuffle : {summarize_against_null(ok/tot, ln)}")
            print(f"      seam_matched : {summarize_against_null(ok/tot, sn)}")

    print("\n=== 5. FIXED-ENDING PURE POINTER CHECK (ZL & IT) ===")
    # For endings that occur on multiple distinct end_ptrs (like -r, -l, -d, -y), check if end_ptr predicts start_ptr
    for edition in ("zl", "it"):
        by_folio = extract_prose_by_folio(edition)
        all_lines = [line for lines in by_folio.values() for line in lines]
        by_end_char: dict[str, Counter] = defaultdict(Counter)
        for words in all_lines:
            for i in range(len(words) - 1):
                m1 = m_hold.word_modes(words[i])
                m2 = m_hold.word_modes(words[i + 1])
                if not m1 or not m2:
                    continue
                e1s = {x[1] for x in m1}
                s2s = {x[0] for x in m2}
                if len(e1s) == 1 and len(s2s) == 1:
                    by_end_char[words[i][-1]][(next(iter(e1s)), next(iter(s2s)))] += 1
        print(f"  --- Fixed last_char unique (end_ptr -> start_ptr) on B ({edition.upper()}) ---")
        for ch in ("y", "r", "l", "d", "n"):
            c = by_end_char[ch]
            if not c:
                continue
            print(f"    last_char='{ch}' (n={sum(c.values())}):")
            for e in range(1, 5):
                row = [c[(e, s)] for s in range(1, 5)]
                if sum(row) >= 10:
                    tot_r = sum(row)
                    pct = [f"{100*x/tot_r:4.1f}%" for x in row]
                    print(f"      end P{e} (n={tot_r:4d}) -> P1..P4: {pct}")


if __name__ == "__main__":
    main()
