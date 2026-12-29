"""
Universal physical simulator of the f57v wheel for astrolab-lab.

Loads the real drawn wheel (`data/f57v_wheel.json`: rings 1..4, 68 row-2 places, 4 quarters,
unwritten signs and marks) and plugs candidate operation cards (`OperationCard`) into a single
bidirectional writer/reader (`WheelVM`) with mandatory `read(write(x)) == x` verification.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import Callable, Iterable, Sequence

import harness

PLACES = 68
SLOTS = 17
QUARTERS = 4
UNWRITTEN_SLOTS = frozenset({4, 9, 12, 13, 16})  # v, @169;v, @170;, @171;, @172;
V_BEAKS = (4, 21, 38, 55)


def ang_dist(a: float, b: float) -> float:
    d = abs(a - b) % 360.0
    return 360.0 - d if d > 180.0 else d


@dataclass(frozen=True)
class RingItem:
    ring: int
    place: int
    text: str
    units: tuple[str, ...]
    kind: str
    red: bool
    mid: float
    unwritten: bool


class PhysicalWheel:
    """
    Physical geometry of drawn f57v from `data/f57v_wheel.json`.
    """

    def __init__(self, raw: dict | None = None) -> None:
        data = raw if raw is not None else harness.load_wheel()
        self.row68: tuple[str, ...] = tuple(data["ring2_row_68"])
        self.rings: dict[int, tuple[RingItem, ...]] = {}
        for r in (1, 2, 3, 4):
            self.rings[r] = tuple(
                RingItem(
                    ring=r,
                    place=int(it["place"]),
                    text=str(it["text"]),
                    units=tuple(it["units"]),
                    kind=str(it["kind"]),
                    red=bool(it["red"]),
                    mid=float(it["mid"]),
                    unwritten=bool(it["unwritten_in_b"]),
                )
                for it in data["rings"][str(r)]
            )
        self.place_angles: tuple[float, ...] = tuple(it.mid for it in self.rings[2])
        self._nearest_cache: dict[tuple[int, int, int], RingItem] = {}

    def angle_of(self, place: int) -> float:
        return self.place_angles[place % PLACES]

    def item_at(self, ring: int, place: int, ring_turn: int = 0) -> RingItem:
        """
        Nearest physical item on `ring` under R2 `place` when `ring` is turned by `ring_turn`
        row-2 places (no grid quantization; exact circular angle distance).
        """
        key = (ring, place % PLACES, ring_turn % PLACES)
        hit = self._nearest_cache.get(key)
        if hit is not None:
            return hit
        target_ang = self.place_angles[(place - ring_turn) % PLACES]
        best = min(self.rings[ring], key=lambda it: ang_dist(it.mid, target_ang))
        self._nearest_cache[key] = best
        return best

    def items_near(self, ring: int, place: int, ring_turn: int = 0, reach: int = 0) -> tuple[RingItem, ...]:
        center = self.item_at(ring, place, ring_turn)
        if reach <= 0:
            return (center,)
        arr = self.rings[ring]
        n = len(arr)
        idx = center.place
        out: list[RingItem] = []
        seen: set[int] = set()
        for off in range(-reach, reach + 1):
            p = (idx + off) % n
            if p not in seen:
                seen.add(p)
                out.append(arr[p])
        return tuple(out)

    def is_unwritten_place(self, place: int) -> bool:
        return (place % SLOTS) in UNWRITTEN_SLOTS

    def next_copy_of(self, start_place: int, slot: int, direction: int = 1) -> int:
        """
        Moves along R2 in `direction` (+1 or -1) from `start_place` to the next copy of `slot`
        (strictly advancing if already on a different slot; advances by 1 quarter if already on `slot`).
        """
        cur = start_place % PLACES
        step = 1 if direction >= 0 else -1
        for k in range(1, PLACES + 1):
            cand = (cur + step * k) % PLACES
            if cand % SLOTS == slot % SLOTS:
                return cand
        return cur


@dataclass(frozen=True)
class WheelState:
    """
    Minimal physical state of the operator's hands on the f57v wheel.
    """

    place: int = 0
    inner_turn: int = 0
    direction: int = 1
    active_ring: int = 1
    finger_offset: int = 0
    mode: int = 0


StepFn = Callable[[PhysicalWheel, WheelState, int], tuple[str, WheelState]]
SpaceFn = Callable[[PhysicalWheel, WheelState], WheelState]


@dataclass(frozen=True)
class OperationCard:
    """
    A single testable candidate procedure plugged into `WheelVM`.
    `step(wheel, state, inp)` takes an integer input in `0 .. n_inputs-1` and returns
    `(emitted_piece, next_state)`. `on_space(wheel, state)` updates state across a word space.
    """

    id: str
    description: str
    n_inputs: int
    step: StepFn
    on_space: SpaceFn = lambda w, st: st
    max_steps_per_word: int = 4


class WheelVM:
    """
    Bidirectional simulator for any `OperationCard` over `PhysicalWheel`.
    """

    def __init__(self, wheel: PhysicalWheel, card: OperationCard) -> None:
        self.wheel = wheel
        self.card = card
        self._word_cache: dict[tuple[WheelState, str], list[tuple[tuple[int, ...], WheelState]]] = {}

    def write_word(self, state: WheelState, inputs: Sequence[int]) -> tuple[str, WheelState]:
        pieces: list[str] = []
        st = state
        for inp in inputs:
            piece, st = self.card.step(self.wheel, st, inp)
            pieces.append(piece)
        return "".join(pieces), st

    def write(self, init_state: WheelState, groups: Sequence[Sequence[int]]) -> tuple[list[str], WheelState]:
        words: list[str] = []
        st = init_state
        for idx, grp in enumerate(groups):
            if idx > 0:
                st = self.card.on_space(self.wheel, st)
            w, st = self.write_word(st, grp)
            words.append(w)
        return words, st

    def read_word(self, state: WheelState, target: str) -> list[tuple[tuple[int, ...], WheelState]]:
        """
        Finds all input tuples (length 1..max_steps_per_word) from `state` that write `target`.
        """
        key = (state, target)
        cached = self._word_cache.get(key)
        if cached is not None:
            return cached

        results: list[tuple[tuple[int, ...], WheelState]] = []

        def dfs(cur_st: WheelState, pos: int, seq: list[int]) -> None:
            if pos == len(target) and seq:
                results.append((tuple(seq), cur_st))
                return
            if len(seq) >= self.card.max_steps_per_word:
                return
            for inp in range(self.card.n_inputs):
                piece, nxt_st = self.card.step(self.wheel, cur_st, inp)
                if not piece:
                    continue
                if target.startswith(piece, pos):
                    seq.append(inp)
                    dfs(nxt_st, pos + len(piece), seq)
                    seq.pop()

        dfs(state, 0, [])
        self._word_cache[key] = results
        return results

    def read(
        self,
        words: Sequence[str],
        init_states: Sequence[WheelState],
        max_ways: int = 200,
    ) -> tuple[int, tuple[WheelState, tuple[tuple[int, ...], ...]] | None]:
        """
        Exact backward reader over a sequence of words starting from any state in `init_states`.
        Returns `(n_ways_capped, first_solution)` where `first_solution = (init_state, input_groups)`.
        """
        total_ways = 0
        first_sol: tuple[WheelState, tuple[tuple[int, ...], ...]] | None = None

        for init_st in init_states:
            # DP/BFS by word index: state -> (count, example_groups)
            frontier: dict[WheelState, tuple[int, tuple[tuple[int, ...], ...]]] = {init_st: (1, ())}
            for w_idx, w in enumerate(words):
                nxt_frontier: dict[WheelState, tuple[int, tuple[tuple[int, ...], ...]]] = {}
                for st, (cnt, hist) in frontier.items():
                    st_in = self.card.on_space(self.wheel, st) if w_idx > 0 else st
                    for grp, st_out in self.read_word(st_in, w):
                        prev = nxt_frontier.get(st_out)
                        if prev is None:
                            nxt_frontier[st_out] = (min(max_ways, cnt), hist + (grp,))
                        else:
                            nxt_frontier[st_out] = (min(max_ways, prev[0] + cnt), prev[1])
                frontier = nxt_frontier
                if not frontier:
                    break
            for cnt, hist in frontier.values():
                if first_sol is None:
                    first_sol = (init_st, hist)
                total_ways = min(max_ways, total_ways + cnt)
        return total_ways, first_sol

    def verify_round_trip(
        self,
        init_states: Sequence[WheelState],
        n_messages: int = 200,
        words_per_msg: int = 3,
        max_word_steps: int | None = None,
        seed: int = 20261228,
    ) -> tuple[int, int]:
        """
        Hard round-trip gate: every message written by `write()` MUST be recovered by `read()`.
        Returns `(unique_count, n_messages)` where `unique_count` counts messages with 1 reading only.
        """
        rng = random.Random(seed)
        max_k = max_word_steps or min(3, self.card.max_steps_per_word)
        unique = 0
        for _ in range(n_messages):
            st0 = rng.choice(init_states)
            groups = tuple(
                tuple(rng.randrange(self.card.n_inputs) for _ in range(rng.randint(1, max_k)))
                for _ in range(words_per_msg)
            )
            words, _ = self.write(st0, groups)
            # Filter degenerate empty writes
            if any(not w for w in words):
                raise AssertionError(f"OperationCard {self.card.id} emitted an empty word for {groups}")
            ways, sol = self.read(words, [st0], max_ways=10)
            assert ways >= 1 and sol is not None, f"Round-trip failed on {self.card.id}: {words}"
            w_check, _ = self.write(sol[0], sol[1])
            assert w_check == words, f"Re-write mismatch on {self.card.id}: {w_check} != {words}"
            if ways == 1:
                assert sol[1] == groups, f"Unique reading wrong on {self.card.id}: {sol[1]} != {groups}"
                unique += 1
        return unique, n_messages


def item_head(text: str, keep_vowel: bool = False) -> str:
    """
    Physical head of a wheel item (up to and including its first tall/core sign, or first 2 chars).
    """
    if len(text) <= 2:
        return text
    for i, ch in enumerate(text):
        if i >= 1 and ch in ("k", "t", "p", "f"):
            return text[: i + 1]
    return text[:3] if keep_vowel and len(text) >= 3 else text[:2]


def item_tail(text: str, drop_front: int = 0) -> str:
    """
    Physical tail of an inner wheel item after dropping `drop_front` leading chars (clamped).
    """
    if drop_front <= 0:
        return text
    if drop_front >= len(text):
        return text[-1:]
    return text[drop_front:]


if __name__ == "__main__":
    w = PhysicalWheel()
    print(f"Loaded PhysicalWheel: R1={len(w.rings[1])}, R2={len(w.rings[2])}, R3={len(w.rings[3])}, R4={len(w.rings[4])}")
    for p in (39, 40, 41):
        it = w.rings[1][p]
        print(f"  R1[{p}]={it.text}@{it.mid:.1f} -> R3:{w.item_at(3, 47).text}, R4:{w.item_at(4, 47).text}")
