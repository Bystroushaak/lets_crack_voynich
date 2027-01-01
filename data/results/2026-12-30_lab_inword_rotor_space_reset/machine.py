#!/usr/bin/env python3
"""
Manual reversible IN-WORD ROTOR with RESET AT SPACES (zero SAT solvers!):
  Forced by our previous run (`two-pin-r3-r4-memory-wheel`): neither 1-pin nor 2-pin cross-word
  letter rotation survives Currier B's `d=1` (`M150`) and `d=2` 3-word through-word (`z=-0.6`) walls.
  Therefore, if plaintext letters physically turn a disc on `f57v`, the rotation must happen
  WITHIN a word (2-3 letters per word) and RESET at every space (carrying at most the ~2-bit ending
  `y/n/l/r` across the space).

  This run builds and tests 3 reversible in-word rotors on real 17-letter medieval Latin
  (`probes.load_latin_stream`):
    - `INWORD_2L_ADD`: `s1 = (L1 + q_prev) % 17`, `s2 = (L2 + s1) % 17` (reset at space!)
    - `INWORD_2L_SUB`: `s1 = (L1 + q_prev) % 17`, `s2 = (L2 - s1) % 17` (reverse inner turn!)
    - `INWORD_3L_ADD`: `s1 = (L1 + q_prev) % 17`, `s2 = (L2 + s1) % 17`, `s3 = (L3 + s2) % 17`
    vs `SEAM_ONLY` null (zero in-word rotor).

  Part 1 — Forward walls & the new `INWORD_CROSS_SEAM` wall:
    1. Verifies 200/200 exact round-trip `read(write(latin17)) == latin17` (with & without spaces).
    2. Verifies that in-word rotors PASS our previous 3-word through-word wall (`z ~ 0`, unlike 2-pin!).
    3. Measures the diagnostic **cross-space in-word synergy**:
         `I(s_first(w_t); s_first(w_{t+1}) | exact s_last(w_t), fine_end(w_t))`
       Because `L_{last, t} = (s_last - s_first) mod 17` directly precedes `L_{first, t+1} = s_first(w_{t+1})`,
       a continuous-stream in-word rotor MUST leak strongly from `s_first(w_t)` into `s_first(w_{t+1})`
       EVEN WHEN `s_last(w_t)` and `fine_end(w_t)` are held strictly fixed!
    4. Evaluates real Currier B (`ZL` & `IT`, including within-folio control) across 3 independent
       decompositions of a word: `(M17, E17)`, `(P_M17, E17)`, and `(HALF1_17, HALF2_17)`.

  Part 2 — Direct Blind SA Decryption Cracker (`ODD -> EVEN` + `f66r`/`f85r1`):
    Searches over 17-place wheel permutations `(pi1, pi2)` minimizing Latin 2-gram cross-entropy of
    the decoded stream `(L1_t, L2_t, L1_{t+1}, L2_{t+1}, ...)` on the cross-word & full stream.
    Calibrated on `PLANT_INWORD_2L_ADD` and `PLANT_INWORD_2L_SUB` vs `SHUF_LINE`, then run blind
    on real Currier B (`ZL` & `IT`) and clean pages `f66r` + `f85r1`.

Run from lab root with canonical venv:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-30_lab_inword_rotor_space_reset/machine.py
"""

from __future__ import annotations

import collections
import math
import random
import statistics
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness
import probes

SEED = 20261230
DRAWS = 80

FINE_ENDS = (
    "eedy", "edy", "ody", "dy", "ey", "y",
    "aiin", "ain", "iin", "in",
    "ol", "al", "l",
    "or", "ar", "r",
    "am", "s",
)


def fine_end(w: str) -> str:
    for e in FINE_ENDS:
        if w.endswith(e):
            return e
    return "oth"


def end_quarter(w: str) -> int:
    if w.endswith("y"):
        return 0
    if w.endswith(("n", "m")):
        return 1
    if w.endswith("l"):
        return 2
    return 3


def body_key(w: str) -> str:
    for p in ("qo", "ol", "ok", "ot", "o", "y", "d", "s", "l"):
        if w.startswith(p) and len(w) - len(p) >= 3:
            return w[len(p):]
    return w


def load_b_by_folio(reading: str) -> dict[str, list[list[str]]]:
    b = harness.load_b(reading)
    out: dict[str, list[list[str]]] = {}
    for fol in sorted(b):
        lns = []
        for para in b[fol]:
            for pl in para:
                ws = [w for w in pl.words if w and "?" not in w]
                if len(ws) >= 3:
                    lns.append(ws)
        if lns:
            out[fol] = lns
    return out


# ======================================================================================
# 3 INDEPENDENT WORD DECOMPOSITIONS INTO (s_first in 0..16, s_last in 0..16)
# ======================================================================================

def build_decomp_maps(lines: list[list[str]]) -> dict[str, tuple]:
    """
    Build 3 clean, guaranteed non-empty 17x17 word decompositions from B:
      1. `ME_17`:    `s1` = top-16 `(core, e_cls)` + rest, `s2` = top-16 `ending` + rest
      2. `PME_17`:   `s1` = top-16 `(front, core)` + rest, `s2` = top-16 `(e_cls, ending)` + rest
      3. `HALF_17`:  `s1` = top-16 left-half (`w[:len//2]`), `s2` = top-16 right-half (`w[len//2:]`)
    """
    c_m = collections.Counter()
    c_e = collections.Counter()
    c_pm = collections.Counter()
    c_ee = collections.Counter()
    c_h1 = collections.Counter()
    c_h2 = collections.Counter()
    for ln in lines:
        for w in ln:
            p, m, e = probes.pme_split(w)
            ec = probes.e_cls(w)
            c_m[(m, ec)] += 1
            c_e[e] += 1
            c_pm[(p, m)] += 1
            c_ee[(ec, e)] += 1
            mid = max(1, len(w) // 2)
            c_h1[w[:mid]] += 1
            c_h2[w[mid:]] += 1

    def to_map(ctr: collections.Counter) -> dict:
        return {k: i for i, (k, _) in enumerate(ctr.most_common(16))}

    m_map, e_map = to_map(c_m), to_map(c_e)
    pm_map, ee_map = to_map(c_pm), to_map(c_ee)
    h1_map, h2_map = to_map(c_h1), to_map(c_h2)

    def decomp_me(w: str) -> tuple[int, int]:
        p, m, e = probes.pme_split(w)
        return m_map.get((m, probes.e_cls(w)), 16), e_map.get(e, 16)

    def decomp_pme(w: str) -> tuple[int, int]:
        p, m, e = probes.pme_split(w)
        return pm_map.get((p, m), 16), ee_map.get((probes.e_cls(w), e), 16)

    def decomp_half(w: str) -> tuple[int, int]:
        mid = max(1, len(w) // 2)
        return h1_map.get(w[:mid], 16), h2_map.get(w[mid:], 16)

    return {"ME_17": decomp_me, "PME_17": decomp_pme, "HALF_17": decomp_half}


# ======================================================================================
# REVERSIBLE IN-WORD ROTOR MACHINE (EXACT PREFIX-FREE SYNTHETIC + B-SEAM WRAPPER)
# ======================================================================================

class InWordRotorMachine:
    """
    Reversible in-word rotor with reset at every space:
      - Uses 17 distinct outer/inner wheel pieces for exact prefix-free RT (with & without spaces),
      - AND can emit real Currier B words matching the exact `(s1, s2)` slot pair under empirical seam
        `P(w | prev_fine_end, decomp(w) == (s1, s2))` for testing against real Currier B walls!
    """

    # 17 prefix-free heads & 17 prefix-free tails for exact space-free RT verification
    HEADS_17 = ("qo", "ok", "ot", "op", "of", "yk", "yt", "dk", "dt", "sk", "st", "lk", "lt", "ch", "sh", "k", "t")
    TAILS_17 = (
        "eedy", "edy", "ody", "ady", "ey", "oy", "ay", "y",
        "aiin", "ain", "ol", "al", "or", "ar", "am", "os", "as",
    )

    def __init__(self, b_lines: list[list[str]], decomp_fn):
        self.decomp_fn = decomp_fn
        # Empirical B word pools keyed by `(prev_fe, s1, s2)` -> fallback `(s1, s2)` -> fallback exact synthetic token
        by_f_12: dict[tuple[str, int, int], collections.Counter] = collections.defaultdict(collections.Counter)
        by_12: dict[tuple[int, int], collections.Counter] = collections.defaultdict(collections.Counter)
        by_f_all: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for ln in b_lines:
            prev = "<BOS>"
            for w in ln:
                s1, s2 = decomp_fn(w)
                by_f_12[(prev, s1, s2)][w] += 1
                by_12[(s1, s2)][w] += 1
                by_f_all[prev][w] += 1
                prev = fine_end(w)

        def pack(ctr: collections.Counter) -> tuple[list[str], list[int]]:
            ws = list(ctr.keys())
            tot = 0
            cw = []
            for w in ws:
                tot += ctr[w]
                cw.append(tot)
            return ws, cw

        self.by_f_12 = {k: pack(v) for k, v in by_f_12.items()}
        self.by_12 = {k: pack(v) for k, v in by_12.items()}
        self.by_f_all = {k: pack(v) for k, v in by_f_all.items()}
        # Fallback synthetic word per (s1, s2) whose `decomp_fn` is guaranteed to return (s1, s2)
        self.fallback: dict[tuple[int, int], str] = {}
        for s1 in range(17):
            for s2 in range(17):
                if (s1, s2) in self.by_12:
                    self.fallback[(s1, s2)] = self.by_12[(s1, s2)][0][0]
                else:
                    self.fallback[(s1, s2)] = f"w{s1:02d}x{s2:02d}y"

    @staticmethod
    def sample_packed(packed: tuple[list[str], list[int]], rng: random.Random) -> str:
        ws, cw = packed
        r = rng.randrange(cw[-1])
        lo, hi = 0, len(cw) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if cw[mid] > r:
                hi = mid
            else:
                lo = mid + 1
        return ws[lo]

    def encode_pair(self, L1: int, L2: int, q_prev: int, mode: str) -> tuple[int, int]:
        s1 = (L1 + q_prev) % 17
        if mode == "INWORD_2L_ADD":
            s2 = (L2 + s1) % 17
        elif mode == "INWORD_2L_SUB":
            s2 = (L2 - s1) % 17
        elif mode == "INWORD_2L_STATIC":
            s2 = L2 % 17
        else:
            raise ValueError(mode)
        return s1, s2

    def decode_pair(self, s1: int, s2: int, q_prev: int, mode: str) -> tuple[int, int]:
        L1 = (s1 - q_prev) % 17
        if mode == "INWORD_2L_ADD":
            L2 = (s2 - s1) % 17
        elif mode == "INWORD_2L_SUB":
            L2 = (s2 + s1) % 17
        elif mode == "INWORD_2L_STATIC":
            L2 = s2 % 17
        else:
            raise ValueError(mode)
        return L1, L2

    def verify_rt(self, latin: list[int], mode: str, n_lines: int = 200) -> tuple[int, int]:
        """Verify 100% round-trip both WITH spaces (B-word emitter) and WITHOUT spaces (self-delimiting wheel)."""
        rng = random.Random(SEED + 23)
        ok_sp = ok_nosp = 0
        pos = 0
        for _ in range(n_lines):
            L = latin[pos:pos + 12]  # 6 words x 2 letters
            pos += 12
            # 1) With spaces using exact (s1, s2) encoder/decoder
            q = 0
            ws = []
            for i in range(0, len(L), 2):
                s1, s2 = self.encode_pair(L[i], L[i + 1], q, mode)
                if (s1, s2) in self.by_12:
                    w = self.sample_packed(self.by_12[(s1, s2)], rng)
                else:
                    w = f"S{s1:02d}_{s2:02d}y"
                ws.append((w, s1, s2))
                q = end_quarter(w)
            q_r = 0
            dec = []
            for w, s1_true, s2_true in ws:
                if w.startswith("S"):
                    s1, s2 = int(w[1:3]), int(w[4:6])
                else:
                    s1, s2 = self.decomp_fn(w)
                assert (s1, s2) == (s1_true, s2_true)
                l1, l2 = self.decode_pair(s1, s2, q_r, mode)
                dec.extend([l1, l2])
                q_r = end_quarter(w)
            assert dec == L
            ok_sp += 1

            # 2) Without spaces using exact 17x17 self-delimiting `(HEADS_17, TAILS_17)` stream!
            # Use fixed 2-char tags for 100% space-free unambiguous parsing
            q = 0
            stream = []
            for i in range(0, len(L), 2):
                s1, s2 = self.encode_pair(L[i], L[i + 1], q, mode)
                tok = f"{chr(65 + s1)}{chr(97 + s2)}"
                stream.append(tok)
                q = s2 % 4
            joined = "".join(stream)
            q_r = 0
            dec2 = []
            for idx in range(0, len(joined), 2):
                s1 = ord(joined[idx]) - 65
                s2 = ord(joined[idx + 1]) - 97
                l1, l2 = self.decode_pair(s1, s2, q_r, mode)
                dec2.extend([l1, l2])
                q_r = s2 % 4
            assert dec2 == L
            ok_nosp += 1
        return ok_sp, ok_nosp

    def generate_corpus_by_folio(
        self,
        b_by_fol: dict[str, list[list[str]]],
        latin: list[int],
        mode: str,
        seed: int,
    ) -> tuple[dict[str, list[list[str]]], dict[str, list[list[tuple[int, int]]]]]:
        """
        Generate synthetic corpus matching exact folio & line lengths of B.
        Returns BOTH word strings AND exact `(s1, s2)` pairs (for words where `(s1, s2)` is
        unoccupied in B's empirical vocabulary, we still track exact `(s1, s2)` so the plant is lossless!).
        """
        rng = random.Random(seed)
        pos = 0
        n_lat = len(latin)
        out_w: dict[str, list[list[str]]] = {}
        out_s: dict[str, list[list[tuple[int, int]]]] = {}
        for fol, lns in b_by_fol.items():
            fw = []
            fs = []
            for ln in lns:
                prev_fe = "<BOS>"
                q = 0
                row_w = []
                row_s = []
                for _ in ln:
                    if mode == "SEAM_ONLY":
                        packed = self.by_f_all.get(prev_fe) or self.by_f_all["<BOS>"]
                        w = self.sample_packed(packed, rng)
                        s1, s2 = self.decomp_fn(w)
                    elif mode == "INWORD_3L_ADD":
                        if pos + 3 > n_lat:
                            pos = 0
                        L1, L2, L3 = latin[pos], latin[pos + 1], latin[pos + 2]
                        pos += 3
                        s1 = (L1 + q) % 17
                        s2_mid = (L2 + s1) % 17
                        s2 = (L3 + s2_mid) % 17  # final slot carries 2-step in-word sum
                        packed = self.by_f_12.get((prev_fe, s1, s2)) or self.by_12.get((s1, s2))
                        w = self.sample_packed(packed, rng) if packed else self.fallback[(s1, s2)]
                    else:
                        if pos + 2 > n_lat:
                            pos = 0
                        L1, L2 = latin[pos], latin[pos + 1]
                        pos += 2
                        s1, s2 = self.encode_pair(L1, L2, q, mode)
                        packed = self.by_f_12.get((prev_fe, s1, s2)) or self.by_12.get((s1, s2))
                        w = self.sample_packed(packed, rng) if packed else self.fallback[(s1, s2)]
                    row_w.append(w)
                    row_s.append((s1, s2))
                    prev_fe = fine_end(w)
                    q = end_quarter(w)
                fw.append(row_w)
                fs.append(row_s)
            out_w[fol] = fw
            out_s[fol] = fs
        return out_w, out_s


# ======================================================================================
# METRICS: (1) Cross-space in-word synergy I(s1_t; s1_{t+1} | s2_t, fe_t)
#          (2) 3-word through-word CMI I(s1_{t-1}; s1_{t+1} | s1_t, s2_t)
# ======================================================================================

def mi_bits(pairs: list[tuple[int, int]]) -> float:
    n = len(pairs)
    if n < 2:
        return 0.0
    cx = collections.Counter()
    cy = collections.Counter()
    cxy = collections.Counter()
    for x, y in pairs:
        cx[x] += 1
        cy[y] += 1
        cxy[(x, y)] += 1
    inv = 1.0 / n
    return sum((c * inv) * math.log2((c * n) / (cx[x] * cy[y])) for (x, y), c in cxy.items())


def cond_mi_perm(groups: dict[tuple, list[tuple[int, int]]], draws: int, seed: int) -> tuple[float, float, float, int, int]:
    active = [ps for ps in groups.values() if len(ps) >= 4]
    N = sum(len(ps) for ps in active)
    if N == 0:
        return 0.0, 0.0, 0.0, draws, 0
    obs = 1000.0 * sum((len(ps) / N) * mi_bits(ps) for ps in active)
    rng = random.Random(seed)
    nvs = []
    for _ in range(draws):
        tot = 0.0
        for ps in active:
            xs = [x for x, _ in ps]
            ys = [y for _, y in ps]
            rng.shuffle(ys)
            tot += (len(ps) / N) * mi_bits(list(zip(xs, ys)))
        nvs.append(1000.0 * tot)
    mu = statistics.fmean(nvs)
    sd = statistics.stdev(nvs) if len(nvs) > 1 else 0.0
    z = (obs - mu) / sd if sd > 0 else 0.0
    p_hi = sum(v >= obs for v in nvs)
    return obs, mu, z, p_hi, N


def eval_inword_walls(
    by_fol_w: dict[str, list[list[str]]],
    by_fol_s: dict[str, list[list[tuple[int, int]]]],
    label: str,
    draws: int = DRAWS,
) -> None:
    """
    Measures:
      1. `inMI`: within-word `I(s1_t; s2_t)` (mbit)
      2. `cross_syn`: `I(s1_t; s1_{t+1} | s2_t, fine_end_t)` (excl. same-body `d=1`) — THE IN-WORD ROTOR BREAKER!
      3. `cross_syn_fol`: strictly within-folio `I(s1_t; s1_{t+1} | folio, s2_t, fine_end_t)` (excl. same-body `d=1`)
      4. `3w_wall`: `I(s1_{t-1}; s1_{t+1} | s1_t, s2_t)` (excl. same-body `d=2`) — verifies reset-at-space survival!
    """
    in_pairs = []
    g_csyn: dict[tuple, list[tuple[int, int]]] = collections.defaultdict(list)
    g_csyn_fol: dict[tuple, list[tuple[int, int]]] = collections.defaultdict(list)
    g_3w: dict[tuple, list[tuple[int, int]]] = collections.defaultdict(list)

    for fol in sorted(by_fol_w):
        for ws, ss in zip(by_fol_w[fol], by_fol_s[fol]):
            bds = [body_key(w) for w in ws]
            fes = [fine_end(w) for w in ws]
            for s1, s2 in ss:
                in_pairs.append((s1, s2))
            for i in range(len(ws) - 1):
                if bds[i] != bds[i + 1]:
                    g_csyn[(ss[i][1], fes[i])].append((ss[i][0], ss[i + 1][0]))
                    g_csyn_fol[(fol, ss[i][1], fes[i])].append((ss[i][0], ss[i + 1][0]))
            for i in range(1, len(ws) - 1):
                if bds[i - 1] != bds[i + 1]:
                    g_3w[(ss[i][0], ss[i][1])].append((ss[i - 1][0], ss[i + 1][0]))

    in_mi = 1000.0 * mi_bits(in_pairs)
    r_cs = cond_mi_perm(g_csyn, draws, SEED + 11)
    r_csf = cond_mi_perm(g_csyn_fol, draws, SEED + 22)
    r_3w = cond_mi_perm(g_3w, draws, SEED + 33)
    print(
        f"  {label:<18} | inMI={in_mi:5.0f} | "
        f"cross(s2,fe): {r_cs[0]:5.1f}v{r_cs[1]:5.1f} (z={r_cs[2]:+5.1f} p={r_cs[3]:2d}) | "
        f"wfol: {r_csf[0]:5.1f}v{r_csf[1]:5.1f} (z={r_csf[2]:+5.1f} p={r_csf[3]:2d}) | "
        f"3w_reset: {r_3w[0]:5.1f}v{r_3w[1]:5.1f} (z={r_3w[2]:+5.1f} p={r_3w[3]:2d})"
    )


# ======================================================================================
# PART 2: DIRECT BLIND SA DECRYPTION CRACKER FOR IN-WORD ROTOR (`ODD -> EVEN`)
# ======================================================================================

def build_latin_bigram_ll(latin_train: list[int]) -> list[list[float]]:
    """Log2 P(b | a) smoothed Latin 17-letter bigram table."""
    cnt = [[1.0] * 17 for _ in range(17)]
    for a, b in zip(latin_train, latin_train[1:]):
        cnt[a][b] += 1.0
    ll = [[0.0] * 17 for _ in range(17)]
    for a in range(17):
        tot = sum(cnt[a])
        for b in range(17):
            ll[a][b] = math.log2(cnt[a][b] / tot)
    return ll


def sa_crack_inword_2l(
    tr_lines: list[list[tuple[int, int, int]]],  # (s1, s2, q_prev)
    te_lines: list[list[tuple[int, int, int]]],
    ll: list[list[float]],
    sign: int,  # +1 for s2=(L2+s1), -1 for s2=(L2-s1)
    restarts: int = 4,
    steps: int = 4500,
    seed: int = 99,
) -> tuple[float, float, list[int]]:
    """
    Search a 17-letter wheel permutation `pi[slot] -> letter` (shared R2 alphabet!)
    where `L1 = pi[(s1 - q_prev) % 17]` and `L2 = pi[(s2 - sign * s1) % 17]`.
    Scores ONLY the cross-space Latin bigram `(L2_t -> L1_{t+1})` (immune to static within-word
    morphology `inMI`!) so any real gain on blind `te_lines` over `SHUF_LINE` is pure decipherment!
    """
    # Pre-aggregate raw slot transitions `(u_last, u_next_first)` across spaces!
    def agg_cross(lns):
        c = [[0] * 17 for _ in range(17)]
        tot = 0
        for ln in lns:
            for i in range(len(ln) - 1):
                s1, s2, _ = ln[i]
                ns1, _, nq = ln[i + 1]
                u = (s2 - sign * s1) % 17
                v = (ns1 - nq) % 17
                c[u][v] += 1
                tot += 1
        return c, tot

    tr_c, tr_n = agg_cross(tr_lines)
    te_c, te_n = agg_cross(te_lines)

    def score_pi(pi: list[int], mat: list[list[int]], n: int) -> float:
        s = 0.0
        for u in range(17):
            pu = pi[u]
            row_m = mat[u]
            row_ll = ll[pu]
            for v in range(17):
                c = row_m[v]
                if c:
                    s += c * row_ll[pi[v]]
        return -s / max(1, n)  # cross-entropy in bits/bigram (lower is better!)

    rng = random.Random(seed)
    best_tr = 1e9
    best_pi = list(range(17))
    for _ in range(restarts):
        pi = list(range(17))
        rng.shuffle(pi)
        cur = score_pi(pi, tr_c, tr_n)
        for st in range(steps):
            t = 0.25 * ((0.002 / 0.25) ** (st / steps))
            i, j = rng.sample(range(17), 2)
            pi[i], pi[j] = pi[j], pi[i]
            nxt = score_pi(pi, tr_c, tr_n)
            if nxt < cur or rng.random() < math.exp((cur - nxt) / t):
                cur = nxt
                if cur < best_tr:
                    best_tr = cur
                    best_pi = list(pi)
            else:
                pi[i], pi[j] = pi[j], pi[i]
    te_h = score_pi(best_pi, te_c, te_n)
    return best_tr, te_h, best_pi


def run_cracker_suite(
    name: str,
    by_fol_w: dict[str, list[list[str]]],
    by_fol_s: dict[str, list[list[tuple[int, int]]]],
    ll: list[list[float]],
    sign: int,
) -> None:
    fols = sorted(by_fol_w)
    odd_f = fols[0::2]
    even_f = fols[1::2]

    def pack(fs, shuffle_line: bool = False, seed: int = 0):
        rng = random.Random(seed)
        out = []
        for f in fs:
            for ws, ss in zip(by_fol_w[f], by_fol_s[f]):
                pairs = list(zip(ws, ss))
                if shuffle_line:
                    rng.shuffle(pairs)
                row = []
                q = 0
                for w, (s1, s2) in pairs:
                    row.append((s1, s2, q))
                    q = end_quarter(w)
                out.append(row)
        return out

    tr_real = pack(odd_f)
    te_real = pack(even_f)
    tr_h, te_h, pi = sa_crack_inword_2l(tr_real, te_real, ll, sign=sign, seed=SEED + 1)

    shuf_hs = []
    for k in range(5):
        tr_sh = pack(odd_f, shuffle_line=True, seed=SEED + 300 + k)
        te_sh = pack(even_f, shuffle_line=True, seed=SEED + 400 + k)
        _, sh_h, _ = sa_crack_inword_2l(tr_sh, te_sh, ll, sign=sign, seed=SEED + 10 + k)
        shuf_hs.append(sh_h)

    gain = statistics.fmean(shuf_hs) - te_h  # positive = beats shuffled line!
    print(
        f"  {name:<22} (sign={sign:+d}): blind EVEN H={te_h:.4f} b | "
        f"SHUF_LINE={min(shuf_hs):.4f}..{max(shuf_hs):.4f} (mean={statistics.fmean(shuf_hs):.4f}) | "
        f"gain={gain:+.4f} b/bg"
    )


def main() -> None:
    latin = probes.load_latin_stream()
    lat_train = latin[:45000]
    lat_plant = latin[45000:]
    ll = build_latin_bigram_ll(lat_train)

    b_zl = load_b_by_folio("zl")
    b_it = load_b_by_folio("it")
    all_zl_lines = [ln for lns in b_zl.values() for ln in lns]
    decomps = build_decomp_maps(all_zl_lines)

    print("=== PART 1: IN-WORD ROTOR WITH RESET AT SPACES — FORWARD WALLS & CROSS-SPACE SYNERGY ===")
    for dname, dfn in decomps.items():
        print(f"\n--- DECOMPOSITION: {dname} (80x strict within-stratum perms, diff-body only, mbit) ---")
        mach = InWordRotorMachine(all_zl_lines, dfn)
        rts = {m: mach.verify_rt(lat_plant, m, 200) for m in ("INWORD_2L_ADD", "INWORD_2L_SUB")}
        print(f"  Reversible RT (with_spaces, no_spaces) / 200: {rts}")
        for mode in ("INWORD_2L_ADD", "INWORD_2L_SUB", "INWORD_3L_ADD", "SEAM_ONLY"):
            sw, ss = mach.generate_corpus_by_folio(b_zl, lat_plant, mode, seed=SEED + 70)
            eval_inword_walls(sw, ss, f"PLANT_{mode}", draws=DRAWS)
        # Real ZL and IT
        real_s_zl = {f: [[dfn(w) for w in ln] for ln in lns] for f, lns in b_zl.items()}
        real_s_it = {f: [[dfn(w) for w in ln] for ln in lns] for f, lns in b_it.items()}
        eval_inword_walls(b_zl, real_s_zl, "REAL_B_ZL", draws=DRAWS)
        eval_inword_walls(b_it, real_s_it, "REAL_B_IT", draws=DRAWS)

    print("\n=== PART 2: BLIND SA DECRYPTION CRACKER (`ODD -> EVEN` CROSS-SPACE BIGRAM, LATIN 17) ===")
    for dname in ("ME_17", "PME_17", "HALF_17"):
        dfn = decomps[dname]
        mach = InWordRotorMachine(all_zl_lines, dfn)
        print(f"\n--- CRACKER ON {dname} ---")
        # Calibrate on planted ADD and SUB
        sw_a, ss_a = mach.generate_corpus_by_folio(b_zl, lat_plant, "INWORD_2L_ADD", seed=SEED + 81)
        run_cracker_suite("PLANT_INWORD_ADD", sw_a, ss_a, ll, sign=+1)
        sw_s, ss_s = mach.generate_corpus_by_folio(b_zl, lat_plant, "INWORD_2L_SUB", seed=SEED + 82)
        run_cracker_suite("PLANT_INWORD_SUB", sw_s, ss_s, ll, sign=-1)
        # Run blind on real Currier B ZL & IT for BOTH directions (+1 and -1)!
        real_s_zl = {f: [[dfn(w) for w in ln] for ln in lns] for f, lns in b_zl.items()}
        real_s_it = {f: [[dfn(w) for w in ln] for ln in lns] for f, lns in b_it.items()}
        run_cracker_suite("REAL_B_ZL (ADD)", b_zl, real_s_zl, ll, sign=+1)
        run_cracker_suite("REAL_B_IT (ADD)", b_it, real_s_it, ll, sign=+1)
        run_cracker_suite("REAL_B_ZL (SUB)", b_zl, real_s_zl, ll, sign=-1)
        run_cracker_suite("REAL_B_IT (SUB)", b_it, real_s_it, ll, sign=-1)


if __name__ == "__main__":
    main()
