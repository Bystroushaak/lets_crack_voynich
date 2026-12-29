"""
Krok k = 13 along the row between neighbouring words under a joint seam-and-line null (theory krok_rada_k13).

Question  Does the hidden-position k = 13 step along the row (theory krok_rada_k13: between words the wheel
          moves by 13 places, a hidden position taken in all hands) beat a null that holds BOTH the seam and
          the line, when tested on first units of neighbouring words with a planted-step control?

Measure   Weighted share of the step d = (place(first_next) - place(first_prev)) mod 17 among adjacent word
          pairs inside a piece of writing (line or part of a line, Word.part) whose both first units stand on
          the row. A first unit with several readings counts every reading with weight 1/n; the row map is the
          canonical one (o0 l1 d2 r3 v4 x5 k6 m7 f/p8 169=9 t10 170=12 171=13 y14 e15 172=16). Primary statistic
          share[13]. Effect size log2(share_obs[13] / mean_null[13]) bits; z = (obs - null mean)/null sd;
          one-sided p = (1 + #{null >= obs})/(D+1); all k = 0..16 are printed. Per hand and pooled.

Null      Primary joint null D (seam + line): last-unit sequence, piece boundaries, page/hand and position of
          every slot are held fixed; the first-unit category of every slot is redrawn independently from the
          empirical Q_h(cat | prev_last, own_last) of the same text (weighted counts, hierarchical smoothing
          alpha = 0.5 global, beta = 5 prev_last -> cell; 17 places + OFF). This holds the seam P(first_next |
          last_prev), the word-level first/own-last coupling and the line structure; it breaks only the residual
          relation between consecutive first units. 2000 draws. Comparison nulls as in I146: (a) line-only, words
          dealt inside a piece; (b) seam-only, words dealt inside (page, prev_last, own_last); (c) line-place,
          words dealt inside (page, position in piece). Shuffled-row control: 200 uniform permutations of the 17
          place labels applied to both sides' profiles.

Control   Planted step on the manuscript's own pieces and words (standing REVA, hands 1-3 pooled): hidden
          position follows the canonical on-row first place of unplanted words; with probability F a word's
          first unit is set to (pos + k + slip) mod 17 when the result is a written row place (slip 0 / -1 / +1
          with p 0.90 / 0.05 / 0.05) and pos advances; own last unit and piece structure are kept. Positive:
          k = 13 at F = 0.10 and 0.20. Negative: k = 5 at F = 0.20; shuffled-step plant at F = 0.15 with k drawn
          uniformly from {0..16} \\ {13}. 400 draws of null D per plant. The gate (frozen in the preregistration)
          must pass before the manuscript result is a verdict.

Run from data/: PYTHONPATH=../scripts ../.venv/bin/python3 results/2026-12-27_krok_rada_k13/krok_rada_k13.py
(equivalent: cd data && PYTHONPATH=../scripts uv run --no-sync --project .. python results/2026-12-27_krok_rada_k13/krok_rada_k13.py)
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from box import sources  # noqa: E402
from box.control import streams  # noqa: E402

SEED = 20261227
PLACES = 17
WRITTEN_PLACES = frozenset((0, 1, 2, 3, 6, 7, 8, 10, 14, 15))
PLACE_OF = {"o": 0, "l": 1, "d": 2, "r": 3, "v": 4, "x": 5, "k": 6, "m": 7, "f": 8, "p": 8,
            "t": 10, "y": 14, "e": 15}
PLACE_OF.update({chr(0xE000 + n): place for n, place in ((169, 9), (170, 12), (171, 13), (172, 16))})
LAYERS = ("noise", "letters", "standing")
START = "<START>"
CATS = PLACES + 1
OFF = PLACES
STEP_OF = ((np.arange(PLACES)[None, :] - np.arange(PLACES)[:, None]) % PLACES).ravel()
TARGET = 13
ALPHA = 0.5
BETA = 5.0
SLIP = (0.90, 0.95)
SHUFFLE_STEPS = tuple(x for x in range(PLACES) if x != TARGET)


def symbol_place(sign: str) -> int | None:
    return PLACE_OF.get(sign)


def group_ids(*cols: np.ndarray) -> np.ndarray:
    arr = np.stack(cols, axis=1)
    return np.unique(arr, axis=0, return_inverse=True)[1].ravel()


class Hand:
    """Slots, adjacent pairs, groups of the nulls and first-unit profiles of one hand."""

    def __init__(self, hand: str, prof: np.ndarray, own_last: np.ndarray, prev_last: np.ndarray,
                 page: np.ndarray, pos: np.ndarray, piece: np.ndarray, canon: np.ndarray,
                 pieces: list[list[int]]) -> None:
        self.hand = hand
        self.prof = prof
        self.own_last = own_last
        self.prev_last = prev_last
        self.page = page
        self.pos = pos
        self.piece = piece
        self.canon = canon
        self.pieces = pieces
        self.n = len(prof)
        self.left = np.array([s for pc in pieces for s in pc[:-1]], dtype=np.int64)
        self.right = np.array([s for pc in pieces for s in pc[1:]], dtype=np.int64)
        self.pairs = len(self.left)
        self.groups = {
            "a": piece.astype(np.int64),
            "b": group_ids(page, prev_last, own_last),
            "c": group_ids(page, pos),
        }
        ctx_raw = group_ids(prev_last, own_last)
        self.ctx_slot = ctx_raw
        self.n_ctx = int(ctx_raw.max()) + 1 if len(ctx_raw) else 0
        # prev_last id of each context
        first_of_ctx = np.zeros(self.n_ctx, dtype=np.int64)
        first_of_ctx[ctx_raw] = prev_last
        self.prev_of_ctx = first_of_ctx
        self.n_prev = int(prev_last.max()) + 1 if len(prev_last) else 0

    def with_prof(self, prof: np.ndarray) -> "Hand":
        return Hand(self.hand, prof, self.own_last, self.prev_last, self.page, self.pos,
                    self.piece, self.canon, self.pieces)

    def matrix(self, prof: np.ndarray | None = None) -> np.ndarray:
        p = self.prof if prof is None else prof
        return p[self.left].T @ p[self.right]

    def observed_hist(self, prof: np.ndarray | None = None) -> np.ndarray:
        return np.bincount(STEP_OF, weights=self.matrix(prof).ravel(), minlength=PLACES)


def build_hand(src: sources.Sources, hand: str) -> Hand:
    profs: list[np.ndarray] = []
    own_s: list[str] = []
    canon: list[int] = []
    page_s: list[str] = []
    pieces: list[list[int]] = []
    for pg in src.pages(hands=hand, layers=LAYERS):
        if pg.name == "f57v":
            continue
        for line in pg.lines():
            here = None
            cur: list[int] = []
            for w in line:
                key = (w.locus, w.part)
                if key != here:
                    here = key
                    cur = []
                    pieces.append(cur)
                units = w.units
                if units and w.sign:
                    r0 = units[0][0] if units[0] else ()
                    if len(r0) == 1 and r0[0] == w.sign:
                        units = units[1:]
                if not units or not units[0]:
                    continue
                first = units[0]
                prof = np.zeros(PLACES, dtype=np.float64)
                n = len(first)
                for r in first:
                    s = r[0] if r else ""
                    p = symbol_place(s)
                    if p is not None:
                        prof[p] += 1.0 / n
                lastu = units[-1]
                rl = lastu[0] if lastu else ()
                ol = rl[-1] if rl else ""
                s0 = first[0][0] if first[0] else ""
                cp = symbol_place(s0)
                slot = len(profs)
                profs.append(prof)
                own_s.append(ol)
                canon.append(-1 if cp is None else cp)
                page_s.append(pg.name)
                cur.append(slot)
    pieces = [pc for pc in pieces if pc]
    own_ids: dict[str, int] = {}
    page_ids: dict[str, int] = {}
    n = len(profs)
    own_last = np.zeros(n, dtype=np.int64)
    prev_last = np.zeros(n, dtype=np.int64)
    page = np.zeros(n, dtype=np.int64)
    pos = np.zeros(n, dtype=np.int64)
    piece = np.zeros(n, dtype=np.int64)
    start_id = own_ids.setdefault(START, 0)
    for i in range(n):
        own_last[i] = own_ids.setdefault(own_s[i], len(own_ids))
        page[i] = page_ids.setdefault(page_s[i], len(page_ids))
    for pid, pc in enumerate(pieces):
        for j, slot in enumerate(pc):
            piece[slot] = pid
            pos[slot] = j
            prev_last[slot] = start_id if j == 0 else own_last[pc[j - 1]]
    prof = np.array(profs, dtype=np.float64).reshape(n, PLACES)
    return Hand(hand, prof, own_last, prev_last, page, pos, piece,
                np.array(canon, dtype=np.int64), pieces)


class Dealer:
    """Deals word ids again at random among the slots of the same group (integer group ids)."""

    def __init__(self, groups: np.ndarray) -> None:
        self.groups = groups.astype(np.float64)
        self.base = np.argsort(groups, kind="stable")
        self.n = len(groups)

    def __call__(self, rng: np.random.Generator) -> np.ndarray:
        order = np.argsort(self.groups + rng.random(self.n) * 0.5)
        out = np.empty(self.n, dtype=np.int64)
        out[self.base] = order
        return out


def draws_deal(hand: Hand, groups: np.ndarray, n_draws: int, rng: np.random.Generator) -> np.ndarray:
    dealer = Dealer(groups)
    left, right = hand.left, hand.right
    out = np.zeros((n_draws, PLACES), dtype=np.float64)
    for d in range(n_draws):
        w = dealer(rng)
        p2 = hand.prof[w]
        m = p2[left].T @ p2[right]
        out[d] = np.bincount(STEP_OF, weights=m.ravel(), minlength=PLACES)
    return out


def build_cdf(hand: Hand, prof: np.ndarray) -> np.ndarray:
    x = np.column_stack([prof, 1.0 - prof.sum(axis=1)])
    counts = np.zeros((hand.n_ctx, CATS), dtype=np.float64)
    for c in range(CATS):
        counts[:, c] = np.bincount(hand.ctx_slot, weights=x[:, c], minlength=hand.n_ctx)
    total = counts.sum(axis=0)
    p0 = (total + ALPHA) / (total.sum() + ALPHA * CATS)
    prev_counts = np.zeros((hand.n_prev, CATS), dtype=np.float64)
    cell_n = counts.sum(axis=1)
    prev_n = np.bincount(hand.prev_of_ctx, weights=cell_n, minlength=hand.n_prev)
    for c in range(CATS):
        prev_counts[:, c] = np.bincount(hand.prev_of_ctx, weights=counts[:, c], minlength=hand.n_prev)
    p1 = (prev_counts + BETA * p0[None, :]) / (prev_n[:, None] + BETA)
    q = (counts + BETA * p1[hand.prev_of_ctx]) / (cell_n[:, None] + BETA)
    cdf = np.cumsum(q, axis=1)
    cdf[:, -1] = 1.0
    return cdf


def draws_D_hand(cdf: np.ndarray, hand: Hand, n_draws: int, rng: np.random.Generator) -> np.ndarray:
    left, right = hand.left, hand.right
    n_ctx = cdf.shape[0]
    out = np.zeros((n_draws, PLACES), dtype=np.float64)
    for d in range(n_draws):
        u = rng.random(n_ctx)
        cats = (u[:, None] > cdf).sum(axis=1)[hand.ctx_slot]
        cl, cr = cats[left], cats[right]
        m = (cl < PLACES) & (cr < PLACES)
        step = (cr[m] - cl[m]) % PLACES
        out[d] = np.bincount(step, minlength=PLACES)
    return out


def pooled_observed(hands: list[Hand], profs: list[np.ndarray]) -> np.ndarray:
    hist = np.zeros(PLACES, dtype=np.float64)
    for h, p in zip(hands, profs):
        hist += h.observed_hist(p)
    return hist


def summarize(obs_counts: np.ndarray, draws_counts: np.ndarray, n_pairs: int) -> dict:
    obs = obs_counts / obs_counts.sum()
    draws = draws_counts / np.maximum(1e-300, draws_counts.sum(axis=1, keepdims=True))
    mean = draws.mean(axis=0)
    sd = draws.std(axis=0, ddof=1)
    z = np.where(sd > 0, (obs - mean) / np.where(sd > 0, sd, 1.0), 0.0)
    n = len(draws)
    p = (1 + int((draws[:, TARGET] >= obs[TARGET] - 1e-15).sum())) / (n + 1)
    bits = float(math.log2(obs[TARGET] / mean[TARGET])) if obs[TARGET] > 0 and mean[TARGET] > 0 else float("nan")
    return {
        "obs": obs, "mean": mean, "sd": sd, "z": z, "n_draws": n,
        "obs13": float(obs[TARGET]), "mean13": float(mean[TARGET]), "sd13": float(sd[TARGET]),
        "z13": float(z[TARGET]), "p13": float(p), "bits13": bits,
        "delta13": float(obs[TARGET] - mean[TARGET]),
        "onrow_obs": float(obs_counts.sum() / n_pairs),
        "onrow_null": float((draws_counts.sum(axis=1) / n_pairs).mean()),
    }


def plant_hand(hand: Hand, f: float, step: int | None, rng: np.random.Generator) -> Hand:
    prof = hand.prof.copy()
    for pc in hand.pieces:
        pos = None
        for slot in pc:
            if pos is None:
                if hand.canon[slot] >= 0:
                    pos = int(hand.canon[slot])
                continue
            if rng.random() < f:
                k = step if step is not None else SHUFFLE_STEPS[int(rng.integers(0, len(SHUFFLE_STEPS)))]
                x = rng.random()
                slip = 0 if x < SLIP[0] else (-1 if x < SLIP[1] else 1)
                pos = (pos + k + slip) % PLACES
                if pos in WRITTEN_PLACES:
                    prof[slot] = 0.0
                    prof[slot, pos] = 1.0
            else:
                if hand.canon[slot] >= 0:
                    pos = int(hand.canon[slot])
    return hand.with_prof(prof)


def run_plants(hands: list[Hand], n_draws: int) -> dict:
    specs = [
        ("plant_k13_F0.10", 0.10, 13),
        ("plant_k13_F0.20", 0.20, 13),
        ("neg_k5_F0.20", 0.20, 5),
        ("neg_shuffled_step_F0.15", 0.15, None),
    ]
    out = {}
    for name, f, step in specs:
        planted = [plant_hand(h, f, step, streams.np_rng(SEED, "k13", "plant", name, h.hand)) for h in hands]
        hists = np.zeros((n_draws, PLACES), dtype=np.float64)
        for h, ph in zip(hands, planted):
            cdf = build_cdf(h, ph.prof)
            hists += draws_D_hand(cdf, ph, n_draws, streams.np_rng(SEED, "k13", "plant-null", name, h.hand))
        obs = pooled_observed(planted, [ph.prof for ph in planted])
        st = summarize(obs, hists, sum(h.pairs for h in hands))
        best_k = int(np.argmax(st["z"]))
        out[name] = {
            "f": f, "step": step,
            "z13": st["z13"], "obs13": st["obs13"], "mean13": st["mean13"], "bits13": st["bits13"],
            "z5": float(st["z"][5]), "obs5": float(st["obs"][5]), "mean5": float(st["mean"][5]),
            "best_k": best_k, "z_best": float(st["z"][best_k]), "onrow_obs": st["onrow_obs"],
            "onrow_null": st["onrow_null"],
        }
    gate = (
        out["plant_k13_F0.10"]["z13"] >= 3 and out["plant_k13_F0.10"]["obs13"] > out["plant_k13_F0.10"]["mean13"]
        and out["plant_k13_F0.20"]["z13"] >= 3 and out["plant_k13_F0.20"]["obs13"] > out["plant_k13_F0.20"]["mean13"]
        and out["plant_k13_F0.20"]["best_k"] == 13
        and out["neg_k5_F0.20"]["z13"] < 3
        and out["neg_k5_F0.20"]["z5"] >= 3
        and out["neg_shuffled_step_F0.15"]["z13"] < 3
    )
    return {"plants": out, "gate": bool(gate)}


def shuffled_row(hands: list[Hand], n_perms: int) -> dict:
    m = np.zeros((PLACES, PLACES), dtype=np.float64)
    for h in hands:
        m += h.matrix()
    hist = np.bincount(STEP_OF, weights=m.ravel(), minlength=PLACES)
    obs = hist / hist.sum()
    rng = streams.np_rng(SEED, "k13", "row-shuffle")
    shares = []
    for _ in range(n_perms):
        perm = rng.permutation(PLACES)
        dmat = (perm[None, :] - perm[:, None]) % PLACES
        h2 = np.bincount(dmat.ravel(), weights=m.ravel(), minlength=PLACES)
        shares.append(h2[TARGET] / h2.sum())
    shares = np.array(shares)
    z = float((obs[TARGET] - shares.mean()) / shares.std(ddof=1))
    p = float((1 + int((shares >= obs[TARGET]).sum())) / (n_perms + 1))
    return {"obs13": float(obs[TARGET]), "shuffle_mean13": float(shares.mean()), "shuffle_sd13": float(shares.std(ddof=1)),
            "z_row": z, "p_row": p, "n_perms": n_perms}


def main() -> None:
    global SEED
    ap = argparse.ArgumentParser()
    ap.add_argument("--draws", type=int, default=2000)
    ap.add_argument("--controls-draws", type=int, default=400)
    ap.add_argument("--shuffle-rows", type=int, default=200)
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--skip-plants", action="store_true")
    args = ap.parse_args()
    SEED = args.seed

    print("PREREGISTRATION (frozen before this run): krok_rada_k13_v1")
    print(f"  brick W2.K13.01; theory krok_rada_k13; seed={SEED}; manuscript draws={args.draws}; control draws={args.controls_draws}")
    print("  measure: weighted share of step d=13 among on-row adjacent first-unit pairs inside pieces; all k 0..16")
    print("  nulls: (D, primary) seam+line first-unit resampling given (prev_last, own_last); (a) piece deal;")
    print("         (b) (page, prev_last, own_last) deal; (c) (page, position) deal; shuffled-row 17-place permutations")
    print("  control: plants k=13 F=0.10/0.20 (must pass z_D(13)>=3, best k=13 at F=0.20); negatives k=5 F=0.20,")
    print("           shuffled step F=0.15 (must not flag 13); gate must pass before the manuscript verdict")
    print("  verdict rule: control failed | yes | partly | no (see prereg.json)")

    src = sources.using("remotefox", "canon")
    hands = [build_hand(src, h) for h in ("1", "2", "3")]
    banner = sources.banner(src.pages(hands="123", layers=LAYERS))
    print(banner)
    print(f"pieces/words/pairs: " + ", ".join(f"hand {h.hand} {len(h.pieces)}/{h.n}/{h.pairs}" for h in hands)
          + f"; pooled pairs {sum(h.pairs for h in hands)}")
    for h in hands:
        print(f"  hand {h.hand}: on-row weight mean {h.prof.sum(axis=1).mean():.3f}; contexts {h.n_ctx}")
    print()

    if not args.skip_plants:
        plants = run_plants(hands, args.controls_draws)
        print(f"== Controls (pooled, {args.controls_draws} draws of null D per plant; gate before manuscript) ==")
        print(f"{'plant':<26} {'F':>5} {'k':>4} {'obs13':>7} {'null13':>8} {'z13':>8} {'bits13':>7} {'z5':>7} {'best k':>6} {'z best':>8}")
        for name, r in plants["plants"].items():
            kk = "-" if r["step"] is None else str(r["step"])
            print(f"{name:<26} {r['f']:>5.2f} {kk:>4} {r['obs13']:>7.3%} {r['mean13']:>8.3%} {r['z13']:>8.2f} {r['bits13']:>7.3f} "
                  f"{r['z5']:>7.2f} {r['best_k']:>6} {r['z_best']:>8.2f}")
        print(f"CONTROL GATE: {'PASS' if plants['gate'] else 'FAIL'}")
        print()
    else:
        plants = {"plants": {}, "gate": None}
        print("== Controls skipped (smoke run) ==")
        print()

    rowc = shuffled_row(hands, args.shuffle_rows)
    print(f"== Shuffled-row control ({args.shuffle_rows} permutations of the 17 place labels; pooled) ==")
    print(f"observed share[13] {rowc['obs13']:.3%}; shuffled mean {rowc['shuffle_mean13']:.3%} +- {rowc['shuffle_sd13']:.3%}; "
          f"z_row {rowc['z_row']:.2f}; p_row {rowc['p_row']:.4f}")
    print()

    obs_h = {h.hand: h.observed_hist() for h in hands}
    hists = {name: {h.hand: np.zeros((args.draws, PLACES)) for h in hands} for name in ("a", "b", "c", "D")}
    for h in hands:
        for name in ("a", "b", "c"):
            hists[name][h.hand] = draws_deal(h, h.groups[name], args.draws, streams.np_rng(SEED, "k13", h.hand, name))
        cdf = build_cdf(h, h.prof)
        hists["D"][h.hand] = draws_D_hand(cdf, h, args.draws, streams.np_rng(SEED, "k13", h.hand, "D"))
    n_pairs = sum(h.pairs for h in hands)

    results = {}
    for h in hands:
        st = {name: summarize(obs_h[h.hand], hists[name][h.hand], h.pairs) for name in ("a", "b", "c", "D")}
        results[h.hand] = st
        print(f"== Manuscript hand {h.hand} ({h.n} words, {h.pairs} pairs; {args.draws} draws per null) ==")
        print(f"{'d':>3} {'obs':>7} {'D mean':>8} {'z_D':>7} {'a mean':>8} {'z_a':>7} {'b mean':>8} {'z_b':>7} {'c mean':>8} {'z_c':>7}")
        for k in range(PLACES):
            mark = " *" if k == TARGET else ""
            print(f"{k:>3}{mark:<2} {st['D']['obs'][k]:>6.2%} {st['D']['mean'][k]:>8.2%} {st['D']['z'][k]:>7.2f} "
                  f"{st['a']['mean'][k]:>8.2%} {st['a']['z'][k]:>7.2f} {st['b']['mean'][k]:>8.2%} {st['b']['z'][k]:>7.2f} "
                  f"{st['c']['mean'][k]:>8.2%} {st['c']['z'][k]:>7.2f}")
        r = st["D"]
        print(f"step 13: obs {r['obs13']:.3%}, null D {r['mean13']:.3%} +- {r['sd13']:.3%}, z_D {r['z13']:.2f}, "
              f"p {r['p13']:.4f}, {r['bits13']:.3f} bits; on-row obs {r['onrow_obs']:.3f} vs null {r['onrow_null']:.3f}; "
              f"z_a {st['a']['z13']:.2f} z_b {st['b']['z13']:.2f} z_c {st['c']['z13']:.2f}")
        print()

    pooled = {}
    for name in ("a", "b", "c", "D"):
        hists[name]["pooled"] = sum(hists[name][h.hand] for h in hands)
    obs_pooled = sum(obs_h[h.hand] for h in hands)
    for name in ("a", "b", "c", "D"):
        pooled[name] = summarize(obs_pooled, hists[name]["pooled"], n_pairs)
    print(f"== Manuscript POOLED (hands 1-3; {n_pairs} pairs; {args.draws} draws per null) ==")
    print(f"{'d':>3} {'obs':>7} {'D mean':>8} {'z_D':>7} {'a mean':>8} {'z_a':>7} {'b mean':>8} {'z_b':>7} {'c mean':>8} {'z_c':>7}")
    for k in range(PLACES):
        mark = " *" if k == TARGET else ""
        print(f"{k:>3}{mark:<2} {pooled['D']['obs'][k]:>6.2%} {pooled['D']['mean'][k]:>8.2%} {pooled['D']['z'][k]:>7.2f} "
              f"{pooled['a']['mean'][k]:>8.2%} {pooled['a']['z'][k]:>7.2f} {pooled['b']['mean'][k]:>8.2%} {pooled['b']['z'][k]:>7.2f} "
              f"{pooled['c']['mean'][k]:>8.2%} {pooled['c']['z'][k]:>7.2f}")
    r = pooled["D"]
    print(f"step 13: obs {r['obs13']:.3%}, null D {r['mean13']:.3%} +- {r['sd13']:.3%}, z_D {r['z13']:.2f}, "
          f"p {r['p13']:.4f}, {r['bits13']:.3f} bits, delta {r['delta13']*100:+.3f} pp; "
          f"on-row obs {r['onrow_obs']:.3f} vs null {r['onrow_null']:.3f}")
    print(f"  z_a(13) {pooled['a']['z13']:.2f}, z_b(13) {pooled['b']['z13']:.2f}, z_c(13) {pooled['c']['z13']:.2f}")
    hands_pos = [results[h.hand]["D"]["obs13"] > results[h.hand]["D"]["mean13"] for h in hands]
    hands_z2 = [results[h.hand]["D"]["z13"] >= 2.0 for h in hands]
    if plants["gate"] is not True:
        verdict = "control failed" if plants["gate"] is False else "undecided (controls skipped)"
    elif (pooled["D"]["z13"] >= 3 and pooled["D"]["obs13"] > pooled["D"]["mean13"] and all(hands_pos)
          and sum(hands_z2) >= 2 and pooled["a"]["z13"] >= 3 and pooled["b"]["z13"] >= 3 and pooled["c"]["z13"] >= 3
          and rowc["z_row"] >= 3):
        verdict = "yes"
    elif pooled["D"]["z13"] >= 3 and pooled["D"]["obs13"] > pooled["D"]["mean13"]:
        verdict = "partly"
    else:
        verdict = "no"
    print(f"VERDICT (krok_rada_k13): {verdict}")
    print(f"  checks: pooled z_D(13)>=3 {pooled['D']['z13'] >= 3}; all hands positive {all(hands_pos)} ({sum(hands_z2)} hands z>=2); "
          f"z_a/b/c>=3 {pooled['a']['z13'] >= 3}/{pooled['b']['z13'] >= 3}/{pooled['c']['z13'] >= 3}; row z>=3 {rowc['z_row'] >= 3}; "
          f"plant gate {plants['gate']}")
    if plants["plants"]:
        p = plants["plants"]
        print("plant summary: " + "; ".join(
            f"{k}: z13 {v['z13']:+.2f}, best {v['best_k']} (z {v['z_best']:.2f})" for k, v in p.items()))
    out = {
        "seed": SEED, "draws": args.draws, "controls_draws": args.controls_draws,
        "hands": {h.hand: {"n": h.n, "pairs": h.pairs, "step13": {k: v for k, v in results[h.hand]["D"].items() if k in ("obs13", "mean13", "sd13", "z13", "p13", "bits13", "onrow_obs", "onrow_null")},
                           "z13_a": results[h.hand]["a"]["z13"], "z13_b": results[h.hand]["b"]["z13"], "z13_c": results[h.hand]["c"]["z13"]} for h in hands},
        "pooled": {"step13": {k: v for k, v in pooled["D"].items() if k in ("obs13", "mean13", "sd13", "z13", "p13", "bits13", "delta13", "onrow_obs", "onrow_null")},
                   "z13_a": pooled["a"]["z13"], "z13_b": pooled["b"]["z13"], "z13_c": pooled["c"]["z13"],
                   "share_table": [{"d": k, "obs": float(pooled["D"]["obs"][k]), "D_mean": float(pooled["D"]["mean"][k]),
                                    "z_D": float(pooled["D"]["z"][k]), "a_mean": float(pooled["a"]["mean"][k]),
                                    "z_a": float(pooled["a"]["z"][k]), "b_mean": float(pooled["b"]["mean"][k]),
                                    "z_b": float(pooled["b"]["z"][k]), "c_mean": float(pooled["c"]["mean"][k]),
                                    "z_c": float(pooled["c"]["z"][k])} for k in range(PLACES)]},
        "plants": plants, "row_shuffle": rowc, "verdict": verdict,
    }
    print("JSON " + json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
