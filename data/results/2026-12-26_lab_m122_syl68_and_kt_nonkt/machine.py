#!/usr/bin/env python3
"""
M122: 68-Cell Medieval Syllabic/Bigram Wheel Codec (`SYL68`: 17x4 = 68 cells)
and Non-k/t Cross-Word Transfer of the Live `BALNEO` `k/t` Wave (following `neon2/M116`).

  Part 1 — `SYL68` Medieval Syllabic/Bigram Codec (17 letters + 51 top 2-letter syllables = 68):
    Maps the exact 68 cells of `f57v` (`17 x 4`) not to 4 homophonic copies of 17 letters,
    but to a 100%-RT medieval syllabary/nomenclator (17 single letters + 51 most frequent
    bigrams/syllables -> ~38–42% fewer wheel steps than 1-letter/word, zero modern theory!).
    - (1A) Model-free `68x68` transition fingerprint (`compression%`, `H1`, `H2`, `MI68`,
           `Hapax%`, `TTR1k`, `K4d`) comparing 100%-RT `SYL68` (`LAT`, `ITA`, `GER`) directly
           against 3 natural 68-cell projections of Currier B (`CELL68_HT` = `HEAD17 x end4`,
           `CELL68_BODY` = top-67 prefixless bodies + OTH, `CELL68_ME` = top-67 `M+E` pairs + OTH).
    - (1B) 100%-RT calibrated blind `68x68` QAP solver (incremental O(68) delta SA + full 2-opt,
           charging full `log2(68!) = 321.3` key bits in `probes.score()`), verified first on
           B-shaped 100%-RT Latin `SYL68` plants (`EVEN` + 67 clean lines), then run on real
           Currier B (`ZL` + `IT` + 67 clean lines) across `LAT`, `ITA`, `GER` and all 3 projections.

  Part 2 — Non-k/t Cross-Word Transfer of the Live `k/t` Wave (Building on `M115` & `neon2/M116`):
    Tests in `ALL_B` and `BALNEO` (`ZL` + `IT`, `300x dealt_places_noself`, strictly zero shared
    words) whether `k/t` ratio on `k/t`-bearing words in line `r` predicts features (`sh/(sh+ch)`,
    `q-`, `o-`, `-y`, `a_fam`, `ee`) on strictly **non-k/t words** in line `r+1` (and vice versa),
    isolating whether the 1–2 line `BALNEO` wave is a whole-vocabulary state or strictly confined
    to `k/t` (and `qo->o`).
"""

from __future__ import annotations

import math
import os
import random
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "2026-12-24_astrolab_lab"))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

FOLD17_LETTERS = "abcdefgilmnoprstu"

LANG_FILES = {
    "LAT": (
        "latin_herbarium_egerton747.txt",
        "latin_trotula.txt",
        "latin_viterbo_de_balneis.txt",
    ),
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


def load_lang_stream(lang: str, n_chars: int = 220000) -> list[int]:
    """
    Load 17-letter folded character stream (`0..16`) for a 15th-century period language.
    """
    chars: list[int] = []
    fmap = probes.FOLD17_MAP
    for name in LANG_FILES[lang]:
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        for ch in txt:
            v = fmap.get(ch)
            if v is not None:
                chars.append(v)
                if len(chars) >= n_chars:
                    return chars
    return chars


# ---------------------------------------------------------------------------
# 1. 100%-RT 68-Cell Medieval Syllabary/Bigram Codec (`SYL68`: 17 + 51)
# ---------------------------------------------------------------------------

class Syl68Codec:
    """
    Exact 100%-RT 68-symbol syllabic/bigram codec:
      - IDs `0..16`: single folded letters (`0..16`) so every plaintext is 100% encodable.
      - IDs `17..67`: top-51 most frequent 2-letter bigrams/syllables of the period language.
      - Greedy left-to-right encoding, exact decoding via table lookup (`assert decode(encode(x)) == x`).
    """

    def __init__(self, train_stream: list[int]) -> None:
        bg_cnt = Counter(zip(train_stream, train_stream[1:]))
        top51 = [pair for pair, _ in bg_cnt.most_common(51)]
        self.id_to_seq: list[tuple[int, ...]] = [(i,) for i in range(17)] + list(top51)
        self.bg_to_id: dict[tuple[int, int], int] = {pair: 17 + idx for idx, pair in enumerate(top51)}
        self.id_to_str: list[str] = ["".join(FOLD17_LETTERS[c] for c in seq) for seq in self.id_to_seq]

        # Encode train stream and verify 100% RT
        tr_syms = self.encode(train_stream)
        assert self.decode(tr_syms) == train_stream, "Syl68Codec train 100% RT failed!"
        self.comp_pct = 100.0 * (1.0 - len(tr_syms) / max(1, len(train_stream)))

        # Fit smoothed 68x68 bigram LM
        k = 68
        c1 = [0] * k
        c2 = [[0] * k for _ in range(k)]
        t2 = [0] * k
        tot = len(tr_syms)
        for i, s in enumerate(tr_syms):
            c1[s] += 1
            if i >= 1:
                p = tr_syms[i - 1]
                c2[p][s] += 1
                t2[p] += 1
        self.p1 = [(c1[a] + 0.5) / (tot + 0.5 * k) for a in range(k)]
        self.lp1 = [math.log2(p) for p in self.p1]
        self.p2 = [[(c2[a][b] + 2.0 * self.p1[b]) / (t2[a] + 2.0) for b in range(k)] for a in range(k)]
        self.lp2 = [[math.log2(p) for p in row] for row in self.p2]
        self.rank_order = sorted(range(k), key=lambda a: -self.p1[a])

    def encode(self, stream: list[int]) -> list[int]:
        out: list[int] = []
        n = len(stream)
        i = 0
        bmap = self.bg_to_id
        while i < n:
            if i + 1 < n:
                hit = bmap.get((stream[i], stream[i + 1]))
                if hit is not None:
                    out.append(hit)
                    i += 2
                    continue
            out.append(stream[i])
            i += 1
        return out

    def decode(self, syms: list[int]) -> list[int]:
        out: list[int] = []
        tbl = self.id_to_seq
        for s in syms:
            out.extend(tbl[s])
        return out


# ---------------------------------------------------------------------------
# 2. Three Natural 68-Cell Projections of Currier B (`HT`, `BODY`, `ME`)
# ---------------------------------------------------------------------------

SUFS = (
    "eedy", "edy", "ody", "ady", "dy", "eey", "ey", "y",
    "aiin", "ain", "iin", "in", "ol", "al", "or", "ar",
    "am", "om", "l", "r", "s", "m", "n", "o",
)
S3_TMAP = {
    "eedy": 0, "edy": 1, "ody": 2, "ady": 2, "o": 2, "dy": 3, "eey": 4, "ey": 5, "y": 6,
    "aiin": 7, "ain": 8, "iin": 9, "in": 9, "ol": 10, "al": 11, "or": 12, "ar": 13,
    "am": 14, "om": 14, "m": 14, "l": 15, "r": 15, "s": 16, "n": 16, "": 16,
}
HEAD17_NAMES = (
    "k", "ch", "t", "sh", "a", "o", "d", "ch_k", "ch_pf",
    "ch_t", "sh_G", "empty", "ckh", "s", "q", "cXh_oth", "pf_oth",
)
HEAD17_IDX = {k: i for i, k in enumerate(HEAD17_NAMES)}
_HT_CACHE: dict[str, tuple[int, int]] = {}


def split_ht17(w: str) -> tuple[int, int]:
    hit = _HT_CACHE.get(w)
    if hit is not None:
        return hit
    if "w" in w:
        body, t_str = w.split("w", 1)
    else:
        w0 = re.sub(r"^(qo|ol|or|al|ar|q|o|d|y|s|l|r)(?=[ktpfcs])", "", w)
        t_str = ""
        body = w0
        for sf in SUFS:
            if w0.endswith(sf):
                t_str = sf
                body = w0[:-len(sf)]
                break
    t_idx = S3_TMAP.get(t_str, 16)
    if "ckh" in body:
        h_cls = "ckh"
    elif "cth" in body or "cph" in body or "cfh" in body:
        h_cls = "cXh_oth"
    else:
        has_ch = "ch" in body
        has_sh = "sh" in body
        g_hit = next((g for g in ("k", "t", "p", "f") if g in body), None)
        if g_hit is not None:
            if has_ch:
                h_cls = "ch_k" if g_hit == "k" else ("ch_t" if g_hit == "t" else "ch_pf")
            elif has_sh:
                h_cls = "sh_G"
            else:
                h_cls = g_hit if g_hit in ("k", "t") else "pf_oth"
        elif has_ch:
            h_cls = "ch"
        elif has_sh:
            h_cls = "sh"
        elif not body:
            h_cls = "empty"
        elif body[0] in ("a", "o", "d", "s", "q"):
            h_cls = body[0]
        else:
            h_cls = "pf_oth"
    res = (HEAD17_IDX[h_cls], t_idx)
    _HT_CACHE[w] = res
    return res


def end4(w: str) -> int:
    c = w[-1]
    if c == "y":
        return 0
    if c in ("n", "m"):
        return 1
    if c in ("l", "r"):
        return 2
    return 3


def body_nop(w: str) -> str:
    return re.sub(r"^(qo|ol|or|al|ar|q|o|d|y|s|l|r)(?=[ktpfcs])", "", w)


def make_cell68_projector(kind: str, train_words: list[str]):
    """
    Build a deterministic word -> `0..67` projector fitted ONLY on training words (no leakage!).
    """
    if kind == "CELL68_HT":
        return lambda w: split_ht17(w)[0] * 4 + end4(w)
    if kind == "CELL68_BODY":
        cnt = Counter(body_nop(w) for w in train_words)
        top67 = {b: i for i, (b, _) in enumerate(cnt.most_common(67))}
        return lambda w: top67.get(body_nop(w), 67)
    if kind == "CELL68_ME":
        cnt = Counter(split_ht17(w) for w in train_words)
        top67 = {ht: i for i, (ht, _) in enumerate(cnt.most_common(67))}
        return lambda w: top67.get(split_ht17(w), 67)
    raise ValueError(kind)


# ---------------------------------------------------------------------------
# 3. Exact O(68) Incremental QAP Solver (SA + Exhaustive 2-Opt) for 68x68 Bigrams
# ---------------------------------------------------------------------------

def solve_qap68(
    lines: list[list[int]],
    codec: Syl68Codec,
    restarts: int = 8,
    steps: int = 24000,
    seed: int = 122,
) -> tuple[list[int], float]:
    """
    Blind 68x68 bigram QAP solver with exact O(68) incremental swap delta.
    Recovers a 68-permutation `perm[cell] = syl_id` maximizing log-likelihood under `codec`.
    """
    k = 68
    c1 = [0] * k
    c2 = [[0] * k for _ in range(k)]
    tot_all = [0] * k
    tot_tok = 0
    for seq in lines:
        if not seq:
            continue
        c1[seq[0]] += 1
        tot_all[seq[0]] += 1
        tot_tok += 1
        for i in range(1, len(seq)):
            a, b = seq[i - 1], seq[i]
            c2[a][b] += 1
            tot_all[b] += 1
            tot_tok += 1

    # Build sparse neighbor lists excluding self-loops for fast O(deg) incremental delta
    out_nbrs = [[(j, c2[i][j]) for j in range(k) if j != i and c2[i][j] > 0] for i in range(k)]
    in_nbrs = [[(j, c2[j][i]) for j in range(k) if j != i and c2[j][i] > 0] for i in range(k)]
    lp1 = codec.lp1
    lp2 = codec.lp2

    def full_score(p: list[int]) -> float:
        sc = 0.0
        for i in range(k):
            if c1[i]:
                sc += c1[i] * lp1[p[i]]
            pi = p[i]
            row_lp = lp2[pi]
            row_c = c2[i]
            for j in range(k):
                cnt = row_c[j]
                if cnt:
                    sc += cnt * row_lp[p[j]]
        return sc

    def swap_delta(p: list[int], i: int, j: int) -> float:
        a = p[i]
        b = p[j]
        lpa = lp2[a]
        lpb = lp2[b]
        d = (c1[i] - c1[j]) * (lp1[b] - lp1[a])
        # Outgoing from i (excluding j)
        for u, cnt in out_nbrs[i]:
            if u != j:
                pu = p[u]
                d += cnt * (lpb[pu] - lpa[pu])
        # Incoming to i (excluding j)
        for u, cnt in in_nbrs[i]:
            if u != j:
                lpu = lp2[p[u]]
                d += cnt * (lpu[b] - lpu[a])
        # Outgoing from j (excluding i)
        for u, cnt in out_nbrs[j]:
            if u != i:
                pu = p[u]
                d += cnt * (lpa[pu] - lpb[pu])
        # Incoming to j (excluding i)
        for u, cnt in in_nbrs[j]:
            if u != i:
                lpu = lp2[p[u]]
                d += cnt * (lpu[a] - lpu[b])
        # Four corner entries: (i,i), (j,j), (i,j), (j,i)
        if c2[i][i]:
            d += c2[i][i] * (lpb[b] - lpa[a])
        if c2[j][j]:
            d += c2[j][j] * (lpa[a] - lpb[b])
        if c2[i][j]:
            d += c2[i][j] * (lpb[a] - lpa[b])
        if c2[j][i]:
            d += c2[j][i] * (lpa[b] - lpb[a])
        return d

    # Frequency-rank warm-start permutation
    cell_rank = sorted(range(k), key=lambda i: -tot_all[i])
    freq_p = [0] * k
    for r_idx, cid in enumerate(cell_rank):
        freq_p[cid] = codec.rank_order[r_idx]

    # Exact delta sanity check once
    p_chk = list(freq_p)
    s0 = full_score(p_chk)
    dl = swap_delta(p_chk, 2, 19)
    p_chk[2], p_chk[19] = p_chk[19], p_chk[2]
    assert abs((full_score(p_chk) - s0) - dl) < 1e-6, "QAP68 incremental delta mismatch!"

    rng = random.Random(seed)
    best_p = list(freq_p)
    best_sc = full_score(best_p)

    for r in range(restarts):
        p = list(freq_p)
        if r > 0:
            # Perturb warm-start more strongly on higher restarts (half restarts pure random)
            if r % 2 == 1:
                for _ in range(20 * r):
                    u, v = rng.sample(range(k), 2)
                    p[u], p[v] = p[v], p[u]
            else:
                rng.shuffle(p)
        cur = full_score(p)
        t0, t1 = 45.0, 0.12
        log_ratio = math.log(t1 / t0)
        for st in range(steps):
            temp = t0 * math.exp(log_ratio * (st / steps))
            i = rng.randrange(k)
            j = rng.randrange(k - 1)
            if j >= i:
                j += 1
            dl = swap_delta(p, i, j)
            if dl >= 0.0 or rng.random() < math.exp(dl / temp):
                p[i], p[j] = p[j], p[i]
                cur += dl
        # Exhaustive 2-opt polish
        improved = True
        while improved:
            improved = False
            for i in range(k):
                for j in range(i + 1, k):
                    dl = swap_delta(p, i, j)
                    if dl > 1e-5:
                        p[i], p[j] = p[j], p[i]
                        cur += dl
                        improved = True
        cur = full_score(p)
        if cur > best_sc:
            best_sc = cur
            best_p = list(p)

    return best_p, -best_sc / max(1, tot_tok)


# ---------------------------------------------------------------------------
# 4. Strictly Normalized `probes.score()` Model for `SYL68` & Matched `Null68`
# ---------------------------------------------------------------------------

class Syl68ScoreModel:
    """
    Strictly normalized `probes.score()` model for 68-cell syllabic/bigram codec
    and its matched empirical 68x68 bigram baseline (`use_null=True`).
    """

    def __init__(
        self,
        proj_fn,
        codec: Syl68Codec | None,
        perm: list[int] | None = None,
        param_bits: float = 0.0,
        use_null: bool = False,
    ) -> None:
        self.proj_fn = proj_fn
        self.codec = codec
        self.perm = perm
        self.param_bits = param_bits
        self.use_null = use_null

    def fit(self, train_folios: dict[str, list[list[list[str]]]]) -> None:
        self.char_w = probes.CharTrigramModel()
        all_w = [w for paras in train_folios.values() for par in paras for ln in par for w in ln]
        self.char_w.fit_strings(all_w)

        k = 68
        self.c_w: list[Counter[str]] = [Counter() for _ in range(k)]
        self.c_tot = [0] * k
        c1 = [0] * k
        c2 = [[0] * k for _ in range(k)]
        t2 = [0] * k
        tot = 0
        for paras in train_folios.values():
            for par in paras:
                for ln in par:
                    prev = -1
                    for w in ln:
                        cid = self.proj_fn(w)
                        self.c_w[cid][w] += 1
                        self.c_tot[cid] += 1
                        c1[cid] += 1
                        tot += 1
                        if prev >= 0:
                            c2[prev][cid] += 1
                            t2[prev] += 1
                        prev = cid
        self.ep1 = [(c1[a] + 0.5) / (tot + 0.5 * k) for a in range(k)]
        self.ep2 = [[(c2[a][b] + 2.0 * self.ep1[b]) / (t2[a] + 2.0) for b in range(k)] for a in range(k)]

    def _p_emit(self, w: str, cid: int) -> float:
        return (self.c_w[cid][w] + 1.5 * self.char_w.prob(w)) / (self.c_tot[cid] + 1.5)

    def line_probs(self, line: list[str], **_kwargs) -> list[float]:
        out: list[float] = []
        prev = -1
        for w in line:
            cid = self.proj_fn(w)
            p_em = self._p_emit(w, cid)
            if self.use_null:
                p_c = self.ep1[cid] if prev < 0 else self.ep2[prev][cid]
                prev = cid
            else:
                assert self.codec is not None and self.perm is not None
                sid = self.perm[cid]
                p_c = self.codec.p1[sid] if prev < 0 else self.codec.p2[prev][sid]
                prev = sid
            out.append(max(min(p_c * p_em, 1.0), 1e-300))
        return out


# ---------------------------------------------------------------------------
# 5. 100%-RT B-Shaped Plant Builder for `SYL68` (`CELL68_HT` = 17 x 4!)
# ---------------------------------------------------------------------------

def build_plant_syl68(
    ref_folios: dict[str, list[list[list[str]]]],
    codec: Syl68Codec,
    plain_stream: list[int],
    seed: int = 1221,
) -> tuple[dict[str, list[list[list[str]]]], list[int]]:
    """
    Build a 100%-RT Voynich-shaped planted ciphertext for `SYL68` over `CELL68_HT` (`17 x 4 = 68`).
    Asserts exact round-trip `decode(read(write(x))) == x` on 100% of encoded plaintext characters!
    """
    rng = random.Random(seed)
    pool: list[list[str]] = [[] for _ in range(68)]
    for paras in ref_folios.values():
        for par in paras:
            for ln in par:
                for w in ln:
                    cid = split_ht17(w)[0] * 4 + end4(w)
                    pool[cid].append(w)

    h_f = ["k", "ch", "t", "sh", "a", "o", "d", "chk", "chp", "cht", "shk", "", "ckh", "s", "q", "cth", "p"]
    e_f = ["y", "ain", "ol", "o"]
    for cid in range(68):
        if not pool[cid]:
            h, e = cid // 4, cid % 4
            cand = f"{h_f[h]}w{e_f[e]}"
            assert split_ht17(cand)[0] == h and end4(cand) == e
            pool[cid].append(cand)

    # Secret bijection cell -> syl_id
    perm = list(range(68))
    rng.shuffle(perm)
    inv_p = [0] * 68
    for cid, sid in enumerate(perm):
        inv_p[sid] = cid

    syms = codec.encode(plain_stream)
    assert codec.decode(syms) == plain_stream, "Plant SYL68 pre-RT fail"

    out: dict[str, list[list[list[str]]]] = {}
    pos = 0
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln = []
                src_syms = []
                for _ in ln:
                    sid = syms[pos]; pos += 1
                    src_syms.append(sid)
                    cid = inv_p[sid]
                    out_ln.append(rng.choice(pool[cid]))
                # 100% RT verification down to plaintext characters!
                dec_syms = [perm[split_ht17(w)[0] * 4 + end4(w)] for w in out_ln]
                assert dec_syms == src_syms and codec.decode(dec_syms) == codec.decode(src_syms)
                pl.append(out_ln)
            fp.append(pl)
        out[fn] = fp
    return out, perm


# ---------------------------------------------------------------------------
# 6. Model-Free 68x68 Transition Fingerprint Helper
# ---------------------------------------------------------------------------

def fp68(label: str, folios: dict[str, list[list[list[str]]]], proj_fn) -> dict:
    lines = [ln for paras in folios.values() for par in paras for ln in par if ln]
    seq_lines = [[proj_fn(w) for w in ln] for ln in lines]
    flat = [c for s in seq_lines for c in s]
    n = len(flat)
    c1 = Counter(flat)
    h1 = -sum((v / n) * math.log2(v / n) for v in c1.values())
    bgs = [(s[i], s[i + 1]) for s in seq_lines for i in range(len(s) - 1)]
    nb = len(bgs)
    ca = Counter(a for a, _ in bgs)
    cb = Counter(b for _, b in bgs)
    cab = Counter(bgs)
    mi68 = 1000.0 * sum((v / nb) * math.log2((v / nb) / ((ca[a] / nb) * (cb[b] / nb))) for (a, b), v in cab.items())
    h2 = -sum((v / nb) * math.log2(v / nb) for v in cab.values()) - (-sum((v / nb) * math.log2(v / nb) for v in ca.values()))
    cov_non_oth = 100.0 * sum(1 for c in flat if c != 67) / max(1, n)
    # K4 on 68-cell stream
    cell_fols = [{"folio": fn, "paras": [[[str(proj_fn(w)) for w in ln] for ln in par] for par in ps]} for fn, ps in folios.items()]
    _, _, k4d = probes.probe_k4_same_vs_diff(cell_fols)
    return {
        "label": label, "active": len(c1), "cov67": cov_non_oth,
        "h1": h1, "h2": h2, "mi68": mi68, "k4d": k4d,
    }


# ---------------------------------------------------------------------------
# 7. Part 2: Non-k/t Cross-Word Transfer of the Live `BALNEO` `k/t` Wave
# ---------------------------------------------------------------------------

def _fast_r(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    if n < 20:
        return 0.0
    sx = sum(xs); sy = sum(ys)
    sxx = sum(x * x for x in xs); syy = sum(y * y for y in ys)
    sxy = sum(x * y for x, y in zip(xs, ys))
    vx = n * sxx - sx * sx; vy = n * syy - sy * sy
    if vx <= 1e-18 or vy <= 1e-18:
        return 0.0
    return (n * sxy - sx * sy) / math.sqrt(vx * vy)


def part2_nonkt_transfer() -> None:
    print("\n" + "=" * 92)
    print("PART 2: DOES THE LIVE `k/t` WAVE (`BALNEO`, `ALL_B`) AFFECT STRICTLY NON-k/t WORDS?")
    print("        (Zero shared words, 300x `dealt_places_noself`, `ZL` + `IT`)")
    print("=" * 92)

    FEATS = ("sh_ch", "q_rate", "o_rate", "y_end", "a_fam", "ee_rate")
    DEALS = 300

    def word_has_kt(w: str) -> bool:
        return bool(re.search(r"(?<!c)[kt]", w))

    def pack_line(words: list[str]):
        wset = frozenset(words)
        kt_items = []
        nonkt_items = []
        for w in words:
            gs = re.findall(r"(?<!c)[kt]", w)
            if gs:
                kt_items.append((w, sum(1.0 for g in gs if g == "t"), len(gs)))
            else:
                has_sh = "sh" in w
                has_ch = "ch" in w
                sh_ch = (1.0, 1) if has_sh else ((0.0, 1) if has_ch else (0.0, 0))
                q_r = 1.0 if w.startswith("q") else 0.0
                o_r = 1.0 if (w.startswith("o") and not w.startswith("qo")) else 0.0
                y_e = 1.0 if w.endswith("y") else 0.0
                a_f = 1.0 if w.endswith(("aiin", "ain", "ar", "al", "am", "air")) else 0.0
                ee_r = 1.0 if "ee" in w else 0.0
                nonkt_items.append((w, sh_ch, q_r, o_r, y_e, a_f, ee_r))
        return (wset, kt_items, nonkt_items)

    def line_kt_val(kt_items, excl: frozenset[str]) -> float | None:
        nt = ng = 0.0
        for w, t_c, g_c in kt_items:
            if w not in excl:
                nt += t_c; ng += g_c
        return (nt / ng) if ng > 0 else None

    def line_nonkt_vals(nonkt_items, excl: frozenset[str]) -> list[float | None]:
        sh_n = sh_d = 0.0
        sums = [0.0] * 5
        cnt = 0
        for w, (sv, sd), qr, or_, ye, af, eer in nonkt_items:
            if w in excl:
                continue
            sh_n += sv; sh_d += sd
            sums[0] += qr; sums[1] += or_; sums[2] += ye; sums[3] += af; sums[4] += eer
            cnt += 1
        if cnt == 0:
            return [None] * 6
        return [
            (sh_n / sh_d) if sh_d > 0 else None,
            sums[0] / cnt, sums[1] / cnt, sums[2] / cnt, sums[3] / cnt, sums[4] / cnt,
        ]

    for rd in ("zl", "it"):
        by_fol = harness.load_b(rd)
        for sl_name, sec_f in (("ALL_B", None), ("BALNEO", "BALNEO"), ("STARS", "STARS")):
            grouped = []
            for fn, fparas in by_fol.items():
                if sec_f is not None and harness.folio_section(fn) != sec_f:
                    continue
                for par in fparas:
                    if len(par) < 4:
                        continue
                    pp = [pack_line(list(ln.words)) for ln in par[1:]]
                    grouped.append([((i, pp[i]), (i + 1, pp[i + 1])) for i in range(len(pp) - 1)])

            def eval_stats(gp):
                # 1. Self k/t -> k/t (reference)
                kx, ky = [], []
                # 2. Same-line k/t vs non-k/t features
                # 3. Cross-line kt(r) -> non-k/t feat(r+1) AND non-k/t feat(r) -> kt(r+1)
                fwd_x = [[] for _ in range(6)]; fwd_y = [[] for _ in range(6)]
                bwd_x = [[] for _ in range(6)]; bwd_y = [[] for _ in range(6)]
                self_nx = [[] for _ in range(6)]; self_ny = [[] for _ in range(6)]
                for pairs in gp:
                    for (_, (wa, ka, na)), (_, (wb, kb, nb)) in pairs:
                        sh = wa & wb
                        vka = line_kt_val(ka, sh)
                        vkb = line_kt_val(kb, sh)
                        vna = line_nonkt_vals(na, sh)
                        vnb = line_nonkt_vals(nb, sh)
                        if vka is not None and vkb is not None:
                            kx.append(vka); ky.append(vkb)
                        for fi in range(6):
                            if vka is not None and vnb[fi] is not None:
                                fwd_x[fi].append(vka); fwd_y[fi].append(vnb[fi])
                            if vna[fi] is not None and vkb is not None:
                                bwd_x[fi].append(vna[fi]); bwd_y[fi].append(vkb)
                            if vna[fi] is not None and vnb[fi] is not None:
                                self_nx[fi].append(vna[fi]); self_ny[fi].append(vnb[fi])
                return (
                    _fast_r(kx, ky),
                    [_fast_r(fwd_x[i], fwd_y[i]) for i in range(6)],
                    [_fast_r(bwd_x[i], bwd_y[i]) for i in range(6)],
                    [_fast_r(self_nx[i], self_ny[i]) for i in range(6)],
                )

            obs_kt, obs_fwd, obs_bwd, obs_sn = eval_stats(grouped)
            p_kt = 0
            p_fwd = [0] * 6
            p_bwd = [0] * 6
            p_sn = [0] * 6
            for rep in range(DEALS):
                dp = probes.dealt_places_noself(grouped, seed=12200 + len(sl_name) * 500 + rep)
                rkt, rfwd, rbwd, rsn = eval_stats(dp)
                if rkt >= obs_kt:
                    p_kt += 1
                for i in range(6):
                    if abs(rfwd[i]) >= abs(obs_fwd[i]):
                        p_fwd[i] += 1
                    if abs(rbwd[i]) >= abs(obs_bwd[i]):
                        p_bwd[i] += 1
                    if rsn[i] >= obs_sn[i]:
                        p_sn[i] += 1

            print(f"\n[{rd.upper()} {sl_name}] Ref k/t(r)->k/t(r+1) DIFF_W: r={obs_kt:+.4f} (p={p_kt}/300)")
            print(
                f"  {'Non-k/t feat':<12} | {'kt(r)->feat(r+1)':>17} {'2s-p':>6} | "
                f"{'feat(r)->kt(r+1)':>17} {'2s-p':>6} | {'feat(r)->feat(r+1)':>18} {'1s-p':>6}"
            )
            for i, fnm in enumerate(FEATS):
                print(
                    f"  {fnm:<12} | {obs_fwd[i]:+17.4f} {p_fwd[i]:3d}/300 | "
                    f"{obs_bwd[i]:+17.4f} {p_bwd[i]:3d}/300 | {obs_sn[i]:+18.4f} {p_sn[i]:3d}/300"
                )


# ---------------------------------------------------------------------------
# 8. Main Experiment Runner
# ---------------------------------------------------------------------------

def _folio_lines(folios: dict, names: list[str]) -> list[list[str]]:
    return [ln for fn in names for par in folios[fn] for ln in par if ln]


def main() -> None:
    print("=" * 92)
    print("M122: 68-CELL SYLLABIC/BIGRAM WHEEL CODEC (`SYL68`) & NON-k/t TRANSFER OF `BALNEO` WAVE")
    print("=" * 92)

    # Load disjoint train/plant Latin + Italian + German streams
    lat_all = load_lang_stream("LAT", 260000)
    codecs = {
        "LAT": Syl68Codec(lat_all[:110000]),
        "ITA": Syl68Codec(load_lang_stream("ITA", 110000)),
        "GER": Syl68Codec(load_lang_stream("GER", 110000)),
    }
    lat_plant_stream = lat_all[115000:]

    print("\n100%-RT `SYL68` (17 letters + 51 top bigrams) compression ratios vs 1-letter/word:")
    for lang, cd in codecs.items():
        top10 = ", ".join(cd.id_to_str[17:27])
        print(f"  {lang}: compression = -{cd.comp_pct:.1f}% fewer steps | top-10 syllables: {top10}")

    zl_fol = probes._as_folio_dict(harness.load_b("zl"))
    it_fol = probes._as_folio_dict(harness.load_b("it"))
    clean67 = probes.load_clean_prose_67()
    clean_names = set(clean67.keys())

    # -----------------------------------------------------------------------
    # PART 1A: Model-Free 68x68 Transition Fingerprint (Currier B vs SYL68)
    # -----------------------------------------------------------------------
    print("\n--- PART 1A: MODEL-FREE 68x68 TRANSITION PROFILE (CURRIER B vs 100%-RT `SYL68`) ---")
    odd_zl, _ = harness.odd_even_split(zl_fol)
    tr_zl_w = [w for fn in odd_zl for par in zl_fol[fn] for ln in par for w in ln]
    projs_zl = {k: make_cell68_projector(k, tr_zl_w) for k in ("CELL68_HT", "CELL68_BODY", "CELL68_ME")}

    fps = [
        fp68("REAL_B_ZL (CELL68_HT)", zl_fol, projs_zl["CELL68_HT"]),
        fp68("REAL_B_ZL (CELL68_BODY)", zl_fol, projs_zl["CELL68_BODY"]),
        fp68("REAL_B_ZL (CELL68_ME)", zl_fol, projs_zl["CELL68_ME"]),
    ]
    for lang in ("LAT", "ITA", "GER"):
        st_src = lat_plant_stream if lang == "LAT" else load_lang_stream(lang, 110000)
        pl_f, _ = build_plant_syl68(zl_fol, codecs[lang], st_src, seed=1220 + len(lang))
        fps.append(fp68(f"SYL68_100RT ({lang})", pl_f, projs_zl["CELL68_HT"]))

    print(f"{'System':<26} {'Act':>4} {'Cov67%':>7} {'H1':>6} {'H2':>6} {'MI68':>8} {'K4d':>7}")
    print("-" * 92)
    for r in fps:
        print(
            f"{r['label']:<26} {r['active']:4d} {r['cov67']:6.1f}% {r['h1']:6.3f} "
            f"{r['h2']:6.3f} {r['mi68']:7.1f}m {r['k4d']:+7.2f}"
        )

    # -----------------------------------------------------------------------
    # PART 1B: 100%-RT Calibration Gate for Blind 68x68 QAP Solver (`SYL68`)
    # -----------------------------------------------------------------------
    print("\n--- PART 1B: 100%-RT CALIBRATION GATE (BLIND 68x68 QAP SOLVER UNDER probes.score) ---")
    pbits_68 = math.lgamma(69) / math.log(2.0)  # 321.25 bits!
    pl_fol, true_perm = build_plant_syl68(zl_fol, codecs["LAT"], lat_plant_stream, seed=1225)
    pl_cl = {fn: pl_fol[fn] for fn in sorted(clean_names) if fn in pl_fol}
    on_p, en_p = harness.odd_even_split(pl_fol)
    tr_lines_p = [[split_ht17(w)[0] * 4 + end4(w) for w in ln] for ln in _folio_lines(pl_fol, [f for f in on_p if f not in clean_names])]
    ev_lines_p = [[split_ht17(w)[0] * 4 + end4(w) for w in ln] for ln in _folio_lines(pl_fol, en_p)]

    found_p, tr_h = solve_qap68(tr_lines_p, codecs["LAT"], restarts=8, steps=24000, seed=1226)
    cell_acc = sum(1 for a, b in zip(found_p, true_perm) if a == b)
    ev_tot = sum(len(s) for s in ev_lines_p)
    tok_acc = 100.0 * sum(1 for s in ev_lines_p for c in s if found_p[c] == true_perm[c]) / max(1, ev_tot)

    proj_ht = lambda w: split_ht17(w)[0] * 4 + end4(w)
    sb_p = probes.score(probes.BaselineRulerModel(), by_folio=pl_fol, clean_pages=pl_cl)
    sn_p = probes.score(Syl68ScoreModel(proj_ht, None, use_null=True), by_folio=pl_fol, clean_pages=pl_cl)
    sm_p = probes.score(Syl68ScoreModel(proj_ht, codecs["LAT"], perm=found_p, param_bits=pbits_68), by_folio=pl_fol, clean_pages=pl_cl)

    sample_dec = "".join(codecs["LAT"].id_to_str[found_p[proj_ht(w)]] for w in pl_cl["f66r"][0][0][:10])
    sample_tru = "".join(codecs["LAT"].id_to_str[true_perm[proj_ht(w)]] for w in pl_cl["f66r"][0][0][:10])
    print(
        f"  PLANT SYL68_LAT (param={pbits_68:.1f}b) | cell_acc={cell_acc}/68 tok_acc={tok_acc:.1f}% | "
        f"EV_Base={sb_p['even_mdl']:.3f} EV_Null={sn_p['even_mdl']:.3f} EV_MDL={sm_p['even_mdl']:.3f} "
        f"(dBase={sm_p['even_mdl'] - sb_p['even_mdl']:+.3f}, dNull={sm_p['even_mdl'] - sn_p['even_mdl']:+.3f}) | "
        f"67_Base={sb_p['clean']['mdl']:.3f} 67_MDL={sm_p['clean']['mdl']:.3f}"
    )
    print(f"    Decoded f66r.1: {sample_dec} (truth: {sample_tru})")

    # -----------------------------------------------------------------------
    # PART 1C: Real Currier B (`ZL` + `IT` + 67 Clean Lines) Across LAT / ITA / GER
    # -----------------------------------------------------------------------
    print("\n--- PART 1C: REAL CURRIER B (`ZL` + `IT` + 67 CLEAN LINES) — BLIND `SYL68` DECIPHERING ---")
    print(f"{'Rd':<3} {'Proj':<12} {'Lang':<4} {'EV_Base':>7} {'EV_Null':>7} {'EV_MDL':>7} {'dNull':>7} {'67_MDL':>7} {'67_dN':>7} {'f66r.1 sample'}")
    print("-" * 92)

    for rd, fol in (("ZL", zl_fol), ("IT", it_fol)):
        on, _ = harness.odd_even_split(fol)
        tr_names = [f for f in on if f not in clean_names]
        tr_lines_raw = _folio_lines(fol, tr_names)
        tr_words = [w for ln in tr_lines_raw for w in ln]
        sb = probes.score(probes.BaselineRulerModel(), reading=rd.lower())

        for p_kind in ("CELL68_HT", "CELL68_BODY", "CELL68_ME"):
            pfn = make_cell68_projector(p_kind, tr_words)
            tr_ids = [[pfn(w) for w in ln] for ln in tr_lines_raw]
            sn = probes.score(Syl68ScoreModel(pfn, None, use_null=True), reading=rd.lower())

            for lang in ("LAT", "ITA", "GER"):
                cd = codecs[lang]
                fp, _ = solve_qap68(tr_ids, cd, restarts=6, steps=20000, seed=1227 + len(p_kind) + len(lang))
                sm = probes.score(Syl68ScoreModel(pfn, cd, perm=fp, param_bits=pbits_68), reading=rd.lower())
                samp = "".join(cd.id_to_str[fp[pfn(w)]] for w in clean67["f66r"][0][0][:8])
                print(
                    f"{rd:<3} {p_kind:<12} {lang:<4} {sb['even_mdl']:7.3f} {sn['even_mdl']:7.3f} "
                    f"{sm['even_mdl']:7.3f} {sm['even_mdl'] - sn['even_mdl']:+7.3f} "
                    f"{sm['clean']['mdl']:7.3f} {sm['clean']['mdl'] - sn['clean']['mdl']:+7.3f} {samp}"
                )

    # -----------------------------------------------------------------------
    # PART 2: Non-k/t Cross-Word Transfer of the Live `k/t` Wave
    # -----------------------------------------------------------------------
    part2_nonkt_transfer()


if __name__ == "__main__":
    main()
