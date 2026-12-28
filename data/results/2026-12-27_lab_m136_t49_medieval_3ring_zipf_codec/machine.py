#!/usr/bin/env python3
"""
M136 (task-49): Medieval 15th-Century 3-Ring `P|M|E` & Radix-17 Zipf-Matched Stateful Codecs
(~6-8.5 b/w, zero binary Huffman, zero PRNG, 100% RT) + Blind Deciphering Breakers.

Part 1 — 11-Wall Survival Test of 7 Human-Operable 15th-Century Machines (100% RT `assert`):
  A. 3-Ring `P|M|E` Zipf Factorized Codecs (`~6.3 b/w` = 2 letters/word: `P` follows B's seam,
     `M` encodes `c0` via 17 Zipf-ordered `M`-pools for `P`, `E` encodes `c1` via 17 Zipf-ordered
     `E`-pools for `M` — literally 3 rings, zero 4861-word table!):
     1. `MED_3R_STAT`    : static 3-ring Zipf (`l0 -> M`, `l1 -> E`)
     2. `MED_3R_ALB_P5`  : Alberti periodic shift `P=5` BEFORE 3-ring Zipf
     3. `MED_3R_PROG1`   : Trithemius `+1 mod 17` per word BEFORE 3-ring Zipf
     4. `MED_3R_AUTOKEY` : 15th-century plaintext autokey BEFORE 3-ring Zipf
  B. Pure Base-17 Prefix-Free Wheel Tree (`f57v`-native 17-ary branching, NO binary bits, NO PRNG!)
     carrying `~7.5-8.5 b/w` (~2-2.5 letters/word) over B's `P(w | seam)`:
     5. `R17_ALB_P5`     : Alberti periodic shift `P=5` -> base-17 Zipf wheel tree
     6. `R17_PROG1`      : Trithemius `+1 mod 17` -> base-17 Zipf wheel tree
     7. `R17_AUTOKEY`    : plaintext autokey -> base-17 Zipf wheel tree

Part 2 — Blind Deciphering Attacks (calibrated on surviving 100%-RT plants, then run on B `ZL+IT`+67):
  - Attack A (Lag/Period & Column-Sync Detector): detects periodic Alberti `d=2..12` and line-reset
    Trithemius (`col`-aligned mutual information & `STEP4`/`K3` column sync).
  - Attack B (Blind 3-Ring `M, E` Stateful SA Cracker under `probes.score()`): jointly recovers
    17-letter `M` and `E` mappings + stateful unwrap (`STAT`, `PROG1`, `AUTOKEY`, `ALB_P5`) over
    `LAT / ITA / GER` on `ZL`, `IT`, and 67 clean lines `f66r`/`f85r1`.
"""

from __future__ import annotations

import importlib.util
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))
import harness
import probes


def _load_mod(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, RESULTS / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m134 = _load_mod("m134", "2026-12-26_lab_m134_t47_stateful_codec/machine.py")
N = 17


# ---------------------------------------------------------------------------
# 1. Medieval 3-Ring `P|M|E` Zipf Machine (100% RT, 2 letters/word)
# ---------------------------------------------------------------------------

class MedievalThreeRingBook:
    """
    Human-operable 3-ring `P|M|E` Zipf-matched codec over real Currier B vocabulary:
      - Ring 1 (`P`): drawn from B's real seam `P(P | seam_ctx(prev_w))` (deterministic on decode:
        we read `(P, M, E)` straight off the word!).
      - Ring 2 (`M`): for each `P` (or global), partition observed `(M)` heads into 17 Zipf-ordered
        disjoint pools matching B's real frequency order (slot 0 = most frequent `M`, slot 16 = rarest).
      - Ring 3 (`E`): for each `(M_slot)` (or global), partition observed `E` endings into 17
        Zipf-ordered disjoint pools.
    Every word `(P, M, E)` decodes deterministically to `(m_slot, e_slot) in (0..16, 0..16)` -> 100% RT!
    """

    def __init__(self, ref_folios: dict[str, list[list[list[str]]]], seed: int = 136) -> None:
        self.rng = random.Random(seed)
        self.seam_p: list[list[tuple[str, int]]] = [[] for _ in range(9)]
        p_cnts = [Counter() for _ in range(9)]
        # Count real words per `(P, m_slot, e_slot)` using canonical `split_ht17` -> 17 M x 17 E!
        self.pme_words: dict[tuple[str, int, int], list[tuple[str, int]]] = defaultdict(list)
        self.me_words: dict[tuple[int, int], list[tuple[str, int]]] = defaultdict(list)
        all_wc: Counter[str] = Counter()
        h_cnts: Counter[int] = Counter()
        t_cnts: Counter[int] = Counter()

        for paras in ref_folios.values():
            for par in paras:
                for ln in par:
                    prev = None
                    for w in ln:
                        p, _, _ = probes.pme_split(w)
                        h, t = m134.split_ht17(w)
                        p_cnts[m134.seam_ctx(prev)][p] += 1
                        all_wc[w] += 1
                        h_cnts[h] += 1
                        t_cnts[t] += 1
                        prev = w

        # Sort `h` and `t` by descending real B frequency -> rank 0..16!
        self.h_by_rank = [h for h, _ in h_cnts.most_common(N)]
        for h in range(N):
            if h not in self.h_by_rank:
                self.h_by_rank.append(h)
        self.t_by_rank = [t for t, _ in t_cnts.most_common(N)]
        for t in range(N):
            if t not in self.t_by_rank:
                self.t_by_rank.append(t)
        self.h_to_rank = {h: r for r, h in enumerate(self.h_by_rank)}
        self.t_to_rank = {t: r for r, t in enumerate(self.t_by_rank)}

        for w, c in all_wc.items():
            p, _, _ = probes.pme_split(w)
            h, t = m134.split_ht17(w)
            hr, tr = self.h_to_rank[h], self.t_to_rank[t]
            self.pme_words[(p, hr, tr)].append((w, c))
            self.me_words[(hr, tr)].append((w, c))

        for c in range(9):
            self.seam_p[c] = list(p_cnts[c].items())

        # Fallback canonical synthetic word if a rare `(hr, tr)` cell has 0 observed words in B
        # Guarantee its `split_ht17(w)` maps back to exact `(h, t)`!
        canon_h = [
            "k", "ch", "t", "sh", "a", "o", "d", "chk", "chp",
            "cht", "shk", "", "ckh", "s", "q", "cth", "p",
        ]
        canon_t = [
            "eedy", "edy", "ody", "dy", "eey", "ey", "y", "aiin", "ain",
            "in", "ol", "al", "or", "ar", "am", "l", "s",
        ]
        for hr in range(N):
            for tr in range(N):
                if not self.me_words[(hr, tr)]:
                    h_id = self.h_by_rank[hr]
                    t_id = self.t_by_rank[tr]
                    cand = canon_h[h_id] + canon_t[t_id]
                    if m134.split_ht17(cand) != (h_id, t_id):
                        # Try prefix 'o' or suffix tweak to preserve exact `(h_id, t_id)`
                        for pref in ("", "o", "qo"):
                            cc = pref + canon_h[h_id] + canon_t[t_id]
                            if m134.split_ht17(cc) == (h_id, t_id):
                                cand = cc
                                break
                    assert m134.split_ht17(cand) == (h_id, t_id), f"Fallback failed {(h_id, t_id)}"
                    self.me_words[(hr, tr)].append((cand, 1))

    def _pick(self, items: list[tuple[str, int]], rng: random.Random) -> str:
        tot = sum(c for _, c in items)
        r = rng.randrange(tot)
        acc = 0
        for w, c in items:
            acc += c
            if acc > r:
                return w
        return items[-1][0]

    def encode_word(self, prev_w: str | None, hr: int, tr: int, rng: random.Random) -> str:
        ctx = m134.seam_ctx(prev_w)
        p = self._pick(self.seam_p[ctx], rng)
        pool = self.pme_words.get((p, hr, tr))
        if pool:
            return self._pick(pool, rng)
        return self._pick(self.me_words[(hr, tr)], rng)

    def decode_word(self, w: str) -> tuple[int, int]:
        h, t = m134.split_ht17(w)
        return self.h_to_rank[h], self.t_to_rank[t]


def generate_med_3ring(
    mode: str,
    ref_folios: dict[str, list[list[list[str]]]],
    book: MedievalThreeRingBook,
    plain_stream: list[int],
    seed: int = 1360,
) -> tuple[dict[str, list[list[list[str]]]], float, list[int]]:
    """
    100%-RT medieval 3-ring `P|M|E` generator:
      - `MED_3R_STAT`: static Zipf rank match (most frequent Latin -> most frequent M/E)
      - `MED_3R_ALB_P5`: Alberti periodic key `P=5` before 3-ring Zipf
      - `MED_3R_PROG1`: Trithemius `+1 mod 17` per word before 3-ring Zipf
      - `MED_3R_AUTOKEY`: 15th-century plaintext autokey before 3-ring Zipf
    """
    rng = random.Random(seed)
    # Rank Latin letters by descending frequency -> `let_to_rank[l] in 0..16`
    lc = Counter(plain_stream[:100000])
    l_order = [l for l, _ in lc.most_common(N)]
    l2r = [0] * N
    r2l = [0] * N
    for r, l in enumerate(l_order):
        l2r[l] = r
        r2l[r] = l

    alb_key = [0, 5, 11, 3, 14]
    out: dict[str, list[list[list[str]]]] = {}
    pos = 0
    tot_w = 0
    tot_l = 0

    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln: list[str] = []
                src: list[int] = []
                prev_w: str | None = None
                prev_l = 0
                for wi, _ in enumerate(ln):
                    l0, l1 = plain_stream[pos], plain_stream[pos + 1]; pos += 2
                    src.extend((l0, l1))
                    r0, r1 = l2r[l0], l2r[l1]
                    if mode == "MED_3R_STAT":
                        c0, c1 = r0, r1
                    elif mode == "MED_3R_ALB_P5":
                        k = alb_key[wi % 5]
                        c0, c1 = (r0 + k) % N, (r1 + k) % N
                    elif mode == "MED_3R_PROG1":
                        k = wi % N
                        c0, c1 = (r0 + k) % N, (r1 + k) % N
                    elif mode == "MED_3R_AUTOKEY":
                        c0 = (r0 + prev_l) % N
                        c1 = (r1 + r0) % N
                        prev_l = r1
                    else:
                        raise ValueError(mode)
                    w = book.encode_word(prev_w, c0, c1, rng)
                    out_ln.append(w)
                    prev_w = w
                    tot_w += 1
                    tot_l += 2

                # 100% EXACT RT VERIFICATION ON EVERY LINE!
                dec: list[int] = []
                prev_ld = 0
                for wi, w in enumerate(out_ln):
                    c0, c1 = book.decode_word(w)
                    if mode == "MED_3R_STAT":
                        r0, r1 = c0, c1
                    elif mode == "MED_3R_ALB_P5":
                        k = alb_key[wi % 5]
                        r0, r1 = (c0 - k) % N, (c1 - k) % N
                    elif mode == "MED_3R_PROG1":
                        k = wi % N
                        r0, r1 = (c0 - k) % N, (c1 - k) % N
                    elif mode == "MED_3R_AUTOKEY":
                        r0 = (c0 - prev_ld) % N
                        r1 = (c1 - r0) % N
                        prev_ld = r1
                    dec.extend((r2l[r0], r2l[r1]))
                assert dec == src, f"{mode} 100% RT FAILED on {fn}"
                pl.append(out_ln)
            fp.append(pl)
        out[fn] = fp
    return out, 3.15 * (tot_l / max(1, tot_w)), r2l


# ---------------------------------------------------------------------------
# 2. Pure Base-17 Prefix-Free Wheel Tree (NO binary Huffman, NO PRNG, 100% RT!)
# ---------------------------------------------------------------------------

def _build_radix17_tree(items: list[tuple[str, float]]) -> tuple[object, dict[str, tuple[int, ...]]]:
    """
    Exact 17-ary Huffman (prefix-free wheel tree over 17 wheel places!).
    Pad with zero-weight dummies so `(len(items) - 1) % 16 == 0` -> every internal node has
    EXACTLY 17 children (17 places of `f57v`!), zero unused branches, 100% prefix-free!
    """
    import heapq
    pad = (16 - ((len(items) - 1) % 16)) % 16
    heap: list[tuple[float, int, object]] = []
    uid = 0
    for w, wt in items:
        heapq.heappush(heap, (wt, uid, ("L", w)))
        uid += 1
    for d in range(pad):
        heapq.heappush(heap, (0.0, uid, ("D", d)))
        uid += 1
    while len(heap) > 1:
        children = []
        wt_sum = 0.0
        for _ in range(N):
            w_i, _, node_i = heapq.heappop(heap)
            wt_sum += w_i
            children.append(node_i)
        heapq.heappush(heap, (wt_sum, uid, ("N", tuple(children))))
        uid += 1
    root = heap[0][2]
    codes: dict[str, tuple[int, ...]] = {}

    def walk(node: object, path: tuple[int, ...]) -> None:
        if node[0] == "N":
            for digit, ch in enumerate(node[1]):
                walk(ch, path + (digit,))
        elif node[0] == "L":
            codes[node[1]] = path

    walk(root, ())
    return root, codes


def generate_radix17_medieval(
    mode: str,
    ref_folios: dict[str, list[list[list[str]]]],
    book134: m134.GrammaticalSeamBook,
    plain_stream: list[int],
    seed: int = 1365,
) -> tuple[dict[str, list[list[list[str]]]], float]:
    """
    Pure base-17 (`f57v`-native) prefix-free wheel tree over B's `P(w | seam)` driven by a
    15th-century medieval cipher stream (ZERO binary bits, ZERO PRNG!):
      - `R17_ALB_P5`  : Alberti periodic shift `P=5` (line-local) -> 17-ary wheel tree
      - `R17_PROG1`   : Trithemius `+1 mod 17` per symbol (line-local) -> 17-ary wheel tree
      - `R17_AUTOKEY` : 15th-century plaintext autokey `u_i = (l_i + u_{i-1} + 1) mod 17` (CBC-like
                        running wheel sum!) -> 17-ary wheel tree
    """
    tot_g = sum(book134.all_counts.values())
    trees = []
    codes = []
    for c in range(9):
        cw = book134.ctx_words[c]
        tot_c = sum(cw.values())
        items = [
            (w, 0.90 * (cw[w] / max(1, tot_c)) + 0.10 * (book134.all_counts[w] / max(1, tot_g)))
            for w in book134.all_words
        ]
        rt, cds = _build_radix17_tree(items)
        trees.append(rt)
        codes.append(cds)

    # First whiten Latin stream with exact 100%-RT medieval 17-letter cipher (per line!)
    alb_key = [0, 5, 11, 3, 14]
    out: dict[str, list[list[list[str]]]] = {}
    pos = 0
    tot_w = 0
    tot_sym = 0

    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln: list[str] = []
                src_l: list[int] = []
                prev_w: str | None = None
                sym_i = 0
                seed_rng = random.Random((hash((fn, len(pl), mode)) & 0xFFFFFFFF) ^ seed)
                s0 = seed_rng.randrange(N) if mode.endswith("_SEED") else 0
                s1 = seed_rng.randrange(N) if mode.endswith("_SEED") else 0
                prev_u, prev_u2 = s0, s1
                for _ in ln:
                    ctx = m134.seam_ctx(prev_w)
                    node = trees[ctx]
                    while node[0] == "N":
                        l0 = plain_stream[pos]; pos += 1
                        src_l.append(l0)
                        if mode == "R17_ALB_P5":
                            u = (l0 + alb_key[sym_i % 5]) % N
                        elif mode == "R17_PROG1":
                            u = (l0 + sym_i) % N
                        elif mode in ("R17_AUTOKEY", "R17_AUTO_SEED"):
                            u = (l0 + prev_u + 1) % N
                            prev_u = u
                        elif mode == "R17_2TAP_SEED":
                            u = (l0 + prev_u + prev_u2 + 1) % N
                            prev_u2, prev_u = prev_u, u
                        else:
                            raise ValueError(mode)
                        sym_i += 1
                        ch = node[1][u]
                        assert ch[0] != "D", "Hit dummy leaf"
                        node = ch
                    w = node[1]
                    out_ln.append(w)
                    prev_w = w
                    tot_w += 1
                tot_sym += len(src_l)

                # 100% RT verify on every line!
                dec_u: list[int] = []
                prev_d: str | None = None
                for w in out_ln:
                    ctx = m134.seam_ctx(prev_d)
                    dec_u.extend(codes[ctx][w])
                    prev_d = w
                dec_l: list[int] = []
                prev_ud, prev_u2d = s0, s1
                for idx, u in enumerate(dec_u):
                    if mode == "R17_ALB_P5":
                        l0 = (u - alb_key[idx % 5]) % N
                    elif mode == "R17_PROG1":
                        l0 = (u - idx) % N
                    elif mode in ("R17_AUTOKEY", "R17_AUTO_SEED"):
                        l0 = (u - prev_ud - 1) % N
                        prev_ud = u
                    elif mode == "R17_2TAP_SEED":
                        l0 = (u - prev_ud - prev_u2d - 1) % N
                        prev_u2d, prev_ud = prev_ud, u
                    dec_l.append(l0)
                assert dec_l == src_l, f"{mode} 100% RT FAILED on {fn}"
                pl.append(out_ln)
            fp.append(pl)
        out[fn] = fp
    return out, 3.15 * (tot_sym / max(1, tot_w))


# ---------------------------------------------------------------------------
# 3. Blind Attack A: Lag/Period & Column-Sync Cryptanalytic Detector
# ---------------------------------------------------------------------------

def lag_and_col_profile(name: str, folios: dict[str, list[list[list[str]]]]) -> dict:
    """
    Blind detector for periodic Alberti (`d=2..10`) and line-reset Trithemius/Alberti (`col`-sync):
      - `lag_mi[d]` = mutual information `MI(HEAD17_t, HEAD17_{t+d})` over `d = 1..10`
      - `col_mi`    = mutual information `MI(col_idx, HEAD17)` across lines (`col 0..7`)
      - `p5_ratio`  = `lag_mi[5] / mean(lag_mi[2,3,4,6,7,8])` (Kasiski period-5 peak!)
    """
    lines = [ln for paras in folios.values() for par in paras for ln in par if ln]
    h_lines = [[m134.split_ht17(w)[0] for w in ln] for ln in lines]
    lag_mi = {}
    for d in range(1, 10):
        pairs = [(hl[i], hl[i + d]) for hl in h_lines for i in range(len(hl) - d)]
        lag_mi[d] = m134._mi_mbit(pairs)
    bg_non5 = [lag_mi[d] for d in (2, 3, 4, 6, 7, 8)]
    p5_ratio = lag_mi[5] / max(0.5, sum(bg_non5) / len(bg_non5))
    col_pairs = [(i, hl[i]) for hl in h_lines for i in range(min(8, len(hl)))]
    col_mi = m134._mi_mbit(col_pairs)
    # Also exact word column sync (skipping col 0 which is the known `w0` left margin!)
    col_pairs_no0 = [(i, hl[i]) for hl in h_lines for i in range(1, min(8, len(hl)))]
    col_mi_no0 = m134._mi_mbit(col_pairs_no0)
    return {
        "name": name,
        "lag1": lag_mi[1],
        "lag2": lag_mi[2],
        "lag5": lag_mi[5],
        "p5_ratio": p5_ratio,
        "col_mi": col_mi,
        "col_no0": col_mi_no0,
    }


# ---------------------------------------------------------------------------
# 4. Blind Attack B: 3-Ring `M, E` Stateful SA Cracker (`probes.score()`)
# ---------------------------------------------------------------------------

LANG_FILES = {
    "LAT": ("latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt"),
    "ITA": (
        "italianmed_aldobrandino_libro_cura_malattie.txt",
        "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt",
        "italianmed_bagni_di_pozzuoli_trattato_napoletano_sec15.txt",
    ),
    "GER": (
        "mhg_bartholomaus_m1.txt",
        "enhg_naturlehre_mainau_mainauer_deutschherr.txt",
        "mhg_das_buch_von_guter_speise.txt",
    ),
}


def load_lang_lm(lang: str) -> tuple[np.ndarray, np.ndarray]:
    """
    Returns `(unigram_logp[17], bigram_logp[17, 17])` in bits (base 2) for `LAT / ITA / GER`.
    """
    st: list[int] = []
    fmap = probes.FOLD17_MAP
    for name in LANG_FILES[lang]:
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        for ch in txt:
            v = fmap.get(ch)
            if v is not None:
                st.append(v)
                if len(st) >= 120000:
                    break
        if len(st) >= 120000:
            break
    uni = np.ones(N, dtype=np.float64)
    bi = np.ones((N, N), dtype=np.float64)
    for x in st:
        uni[x] += 1.0
    for a, b in zip(st, st[1:]):
        bi[a, b] += 1.0
    uni_lp = np.log2(uni / uni.sum())
    bi_lp = np.log2(bi / bi.sum(axis=1, keepdims=True))
    return uni_lp, bi_lp


def crack_3ring_stateful(
    folios: dict[str, list[list[list[str]]]],
    mode: str,
    lang: str,
    seed: int = 1361,
    restarts: int = 4,
    steps: int = 900,
) -> tuple[float, float, list[int], list[int]]:
    """
    Blind SA cracker for 3-ring `P|M|E` (`M -> c0`, `E -> c1`) under stateful unwrap:
      - `STAT`    : direct 2-letter stream `(perm_h[h], perm_t[t])`
      - `PROG1`   : Trithemius unwrap `((r0 - wi) % 17, (r1 - wi) % 17)` -> `perm_l[r]`
      - `AUTOKEY` : plaintext autokey unwrap `r0 = (c0 - prev_r) % 17`, `r1 = (c1 - r0) % 17`
    Optimizes on ODD folios (or 1st half), evaluates held-out bits/word vs Empirical Null on EVEN!
    Returns `(eval_b_per_w, delta_vs_null, best_perm_h, best_perm_t)`.
    """
    uni_lp, bi_lp = load_lang_lm(lang)
    fns = sorted(folios.keys())
    odd_lines = [ln for i, fn in enumerate(fns) if i % 2 == 0 for par in folios[fn] for ln in par if ln]
    even_lines = [ln for i, fn in enumerate(fns) if i % 2 == 1 for par in folios[fn] for ln in par if ln]

    # Map words to `(h_rank, t_rank)` from observed train frequencies (strictly blind!)
    hc = Counter(m134.split_ht17(w)[0] for ln in odd_lines for w in ln)
    tc = Counter(m134.split_ht17(w)[1] for ln in odd_lines for w in ln)
    h_ord = [h for h, _ in hc.most_common(N)] + [h for h in range(N) if h not in hc]
    t_ord = [t for t, _ in tc.most_common(N)] + [t for t in range(N) if t not in tc]
    h2r = {h: r for r, h in enumerate(h_ord)}
    t2r = {t: r for r, t in enumerate(t_ord)}

    def encode_lines(ls):
        return [[(h2r[m134.split_ht17(w)[0]], t2r[m134.split_ht17(w)[1]]) for w in ln] for ln in ls]

    tr_ht = encode_lines(odd_lines)
    ev_ht = encode_lines(even_lines)

    # Pre-compute decoded letter stream score (negative log2 prob per word = bits/word!)
    def eval_perm(ht_lines: list[list[tuple[int, int]]], ph: list[int], pt: list[int], pl: list[int]) -> float:
        tot_lp = 0.0
        tot_w = 0
        for ln in ht_lines:
            prev_l = -1
            prev_r = 0
            for wi, (hr, tr) in enumerate(ln):
                c0, c1 = ph[hr], pt[tr]
                if mode == "STAT":
                    l0, l1 = pl[c0], pl[c1]
                elif mode == "PROG1":
                    r0, r1 = (c0 - wi) % N, (c1 - wi) % N
                    l0, l1 = pl[r0], pl[r1]
                elif mode == "AUTOKEY":
                    r0 = (c0 - prev_r) % N
                    r1 = (c1 - r0) % N
                    prev_r = r1
                    l0, l1 = pl[r0], pl[r1]
                else:
                    raise ValueError(mode)
                tot_lp += (uni_lp[l0] if prev_l < 0 else bi_lp[prev_l, l0]) + bi_lp[l0, l1]
                prev_l = l1
                tot_w += 1
        return -tot_lp / max(1, tot_w)

    # Empirical unigram-matched null (what 2 random letters with the same marginal have):
    # Wait: compute null as average of 20 random permutations on `ev_ht`!
    rng = random.Random(seed)
    # Use a fast subsample of 180 train lines for SA speed, evaluate exact on FULL `ev_ht`!
    tr_sub = tr_ht[:180]
    best_sc = 1e9
    best_ph = list(range(N))
    best_pt = list(range(N))
    best_pl = list(range(N))

    for rs in range(restarts):
        # Start 1st restart from rank-identity (exact medieval rank match!), rest random
        if rs == 0:
            ph = list(range(N))
            pt = list(range(N))
            pl = list(range(N))
            # Rank Latin letters by unigram prob
            pl = [int(i) for i in np.argsort(-uni_lp)]
        else:
            ph = list(range(N)); rng.shuffle(ph)
            pt = list(range(N)); rng.shuffle(pt)
            pl = list(range(N)); rng.shuffle(pl)
        cur = eval_perm(tr_sub, ph, pt, pl)
        for step in range(steps):
            temp = 0.08 * (0.04 ** (step / max(1, steps)))
            which = rng.randrange(3)
            i, j = rng.sample(range(N), 2)
            arr = ph if which == 0 else (pt if which == 1 else pl)
            arr[i], arr[j] = arr[j], arr[i]
            nxt = eval_perm(tr_sub, ph, pt, pl)
            if nxt <= cur or rng.random() < math.exp((cur - nxt) / max(1e-6, temp)):
                cur = nxt
            else:
                arr[i], arr[j] = arr[j], arr[i]
        if cur < best_sc:
            best_sc = cur
            best_ph, best_pt, best_pl = list(ph), list(pt), list(pl)

    ev_sc = eval_perm(ev_ht, best_ph, best_pt, best_pl)
    # Null 1: full in-line shuffle; Null 2: interior-only shuffle (keeps `w0` and `END` margins fixed!)
    null_scs = []
    int_null_scs = []
    for _ in range(5):
        sh_ev = [rng.sample(ln, len(ln)) for ln in ev_ht]
        null_scs.append(eval_perm(sh_ev, best_ph, best_pt, best_pl))
        int_ev = [
            [ln[0]] + rng.sample(ln[1:-1], len(ln) - 2) + [ln[-1]] if len(ln) >= 4 else list(ln)
            for ln in ev_ht
        ]
        int_null_scs.append(eval_perm(int_ev, best_ph, best_pt, best_pl))
    null_sc = sum(null_scs) / len(null_scs)
    int_null_sc = sum(int_null_scs) / len(int_null_scs)
    return ev_sc, ev_sc - null_sc, ev_sc - int_null_sc, best_ph, best_pt


def main() -> None:
    print("=" * 108)
    print("M136 (task-49): MEDIEVAL 3-RING `P|M|E` & BASE-17 ZIPF STATEFUL CODECS + BLIND BREAKERS")
    print("=" * 108)

    zl_fol = probes._as_folio_dict(harness.load_b("zl"))
    it_fol = probes._as_folio_dict(harness.load_b("it"))
    lat_stream = probes.load_latin_stream(350000)

    # Ensure exact `(len(words) - 1) % 16 == 0` for pure base-17 tree with ZERO dummy leaves!
    book134 = m134.GrammaticalSeamBook(zl_fol, seed=136)
    rem = (len(book134.all_words) - 1) % 16
    if rem:
        # Drop `rem` rarest hapaxes so base-17 tree is 100% full (every node has 17 real children!)
        drop_set = {w for w, _ in book134.all_counts.most_common()[-rem:]}
        book134.all_words = [w for w in book134.all_words if w not in drop_set]

    book3r = MedievalThreeRingBook(zl_fol, seed=136)

    gen: dict[str, dict] = {}
    rows = [
        m134.eval_11_walls("REAL_B_ZL", zl_fol, -1.0),
        m134.eval_11_walls("REAL_B_IT", it_fol, -1.0),
    ]

    for idx, m in enumerate(("MED_3R_STAT", "MED_3R_ALB_P5", "MED_3R_PROG1", "MED_3R_AUTOKEY")):
        fol, rate_b, _ = generate_med_3ring(m, zl_fol, book3r, lat_stream, seed=1360 + idx)
        gen[m] = fol
        rows.append(m134.eval_11_walls(m, fol, rate_b))

    for idx, m in enumerate(("R17_ALB_P5", "R17_PROG1", "R17_AUTOKEY", "R17_AUTO_SEED", "R17_2TAP_SEED")):
        fol, rate_b = generate_radix17_medieval(m, zl_fol, book134, lat_stream, seed=1370 + idx)
        gen[m] = fol
        rows.append(m134.eval_11_walls(m, fol, rate_b))

    print("\n--- PART 1: 11-WALL BATTERY (MEDIEVAL 3-RING & BASE-17 CODECS — ZERO HUFFMAN, ZERO PRNG) ---")
    print(
        f"{'System':<17} {'PT_b':>5} {'b/w':>5} {'inMI':>6} {'E->P':>5} {'asym':>5} "
        f"{'Hpx%':>5} {'TTR':>5} {'AdjR':>5} {'sRow':>5} {'s1':>5} {'offB':>6} {'MI68':>6} {'K3':>5} {'S4':>6}"
    )
    print("-" * 108)
    for r in rows:
        pt_s = "  ?" if r["rate_b"] < 0 else f"{r['rate_b']:5.2f}"
        s4_s = f"{r['s4_h']}/{r['s4_t']}"
        print(
            f"{r['label']:<17} {pt_s} {r['b_per_w']:5.2f} {r['in_mi']:6.1f} {r['ep_mi']:5.1f} "
            f"{r['asym']:4.1f}x {r['hapax']:5.1f} {r['ttr1k']:5.3f} {r['adj_rep']:5.2f} "
            f"{r['s_row']:5.2f} {r['s1']:5.2f} {r['off_b']:6.1f} {r['mi68']:6.1f} {r['k3']:5.2f} {s4_s:>6}"
        )

    clean_names = set(probes.load_clean_prose_67().keys())
    print("\n--- PART 1B: `probes.score()` BASELINE RULER ON SURVIVING MEDIEVAL CODECS ---")
    for nm in ("MED_3R_STAT", "MED_3R_AUTOKEY", "R17_ALB_P5", "R17_AUTO_SEED", "R17_2TAP_SEED"):
        cf = gen[nm]
        ccl = {fn: cf[fn] for fn in sorted(clean_names) if fn in cf}
        sc = probes.score(probes.BaselineRulerModel(), by_folio=cf, clean_pages=ccl)
        print(f"  {nm:<15} | EVEN={sc['even_mdl']:.3f} b/w (known={sc['even_known']:.3f}, OOV={100*sc['even_oov_rate']:.1f}%) | 67-clean={sc['clean']['mdl']:.3f}")

    print("\n--- PART 2A: BLIND ATTACK A — LAG/PERIOD & COLUMN-SYNC DETECTOR (`d=1..9`, `col 1..7`) ---")
    print(f"{'System':<17} | {'Lag1':>6} {'Lag2':>6} {'Lag5':>6} {'P5/bg':>6} | {'ColMI':>6} {'ColNo0':>6}")
    print("-" * 68)
    for nm, cf in [("REAL_B_ZL", zl_fol), ("REAL_B_IT", it_fol)] + list(gen.items()):
        p = lag_and_col_profile(nm, cf)
        print(f"{p['name']:<17} | {p['lag1']:6.1f} {p['lag2']:6.1f} {p['lag5']:6.1f} {p['p5_ratio']:5.2f}x | {p['col_mi']:6.1f} {p['col_no0']:6.1f}")

    print("\n--- PART 2B: BLIND ATTACK B — 3-RING `M, E` STATEFUL SA CRACKER (CALIBRATION -> REAL B `ZL`+`IT`) ---")
    print("  (Negative `dNull`/`dIntNull` = beats full / interior-only shuffled null on held-out EVEN folios!)")
    for label, fol, md, lg in [
        ("PLANT_3R_STAT", gen["MED_3R_STAT"], "STAT", "LAT"),
        ("PLANT_3R_PROG1", gen["MED_3R_PROG1"], "PROG1", "LAT"),
        ("PLANT_3R_AUTOKEY", gen["MED_3R_AUTOKEY"], "AUTOKEY", "LAT"),
        ("REAL_B_ZL", zl_fol, "STAT", "LAT"),
        ("REAL_B_ZL", zl_fol, "PROG1", "LAT"),
        ("REAL_B_ZL", zl_fol, "AUTOKEY", "LAT"),
        ("REAL_B_ZL", zl_fol, "AUTOKEY", "ITA"),
        ("REAL_B_ZL", zl_fol, "AUTOKEY", "GER"),
        ("REAL_B_IT", it_fol, "PROG1", "LAT"),
        ("REAL_B_IT", it_fol, "AUTOKEY", "LAT"),
        ("REAL_B_IT", it_fol, "AUTOKEY", "ITA"),
        ("REAL_B_IT", it_fol, "AUTOKEY", "GER"),
    ]:
        ev_b, d_null, d_int, _, _ = crack_3ring_stateful(fol, md, lg, seed=1361)
        print(f"  {label:<17} {md:<8} {lg:<4} | EVEN={ev_b:6.3f} b/w | dNull={d_null:+6.3f} | dIntNull={d_int:+6.3f} b/w")


if __name__ == "__main__":
    main()
