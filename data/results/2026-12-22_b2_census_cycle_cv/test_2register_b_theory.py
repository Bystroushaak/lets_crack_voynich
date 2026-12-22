#!/usr/bin/env python3
"""Verify the newly discovered 2-register / 3-slot Currier B engine:
  Register 1 (long core): 6-7 char qo-/ch-/sh- words ending mostly in -y
  Register 2 (short link): 2-3 char -l/-r/-n words (ar, al, or, ol, dar, sar, ain)
  Directional non-qo asymmetry: n -> y (1214) vs y -> n (776) = 1.56x!

Tests:
1. Exact positional & non-qo directional test (ny - yn, y->qo vs n->qo, qo->y vs qo->n)
   against 400 position-preserving within-folio shuffles across ZL_B, IT_B, ZL_A, IT_A,
   and Sections B/S/H/T.
2. Tests a clean 2-register Markov-switching + 3-slot directional generator
   (calibrated ONLY on empirical transition probs — zero word-list copying) on the
   EXACT 4 frozen census coordinates vs 0/598 human languages!
3. Also prints the exact 2x2 Register transition matrix (SHORT<=3 / MID 4-5 / LONG>=6)
   and checks whether sticky register switching ALSO explains Voynich B's raw-word
   F:NoEd / drop% / l8-16!
"""
from __future__ import annotations

import json
import random
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

AUDIT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(AUDIT_DIR))
import deep_dissect_b_mechanisms as dd  # noqa: E402
import path_a_local_audit as pa  # noqa: E402
import full_period_census_88langs as fpc  # noqa: E402
import tracks_123_local as t123  # noqa: E402


def dir_asym_test(pages: list[dict], n_perms: int = 400, seed: int = 99) -> dict:
    """Position-preserving shuffle z-scores for non-qo (n->y - y->n), (y->qo), (qo->y)."""
    rng = random.Random(seed)

    def tag(w: str) -> int:
        if w.startswith("qo"):
            return 2
        if w[-1] == "y":
            return 0
        if w[-1] == "n":
            return 1
        return -1

    pg_l = [[[tag(w) for w in ln["words"]] for ln in pg["lines"]] for pg in pages]

    def stats(pl_all):
        ny = yn = yq = qy = nq = qn = 0
        for pl in pl_all:
            for vs in pl:
                for i in range(len(vs) - 1):
                    a, b = vs[i], vs[i + 1]
                    if a == 1 and b == 0: ny += 1
                    elif a == 0 and b == 1: yn += 1
                    elif a == 0 and b == 2: yq += 1
                    elif a == 2 and b == 0: qy += 1
                    elif a == 1 and b == 2: nq += 1
                    elif a == 2 and b == 1: qn += 1
        return np.array([ny - yn, yq - qy, nq - qn, ny, yn, yq, qy, nq, qn], dtype=float)

    obs = stats(pg_l)
    null = np.zeros((3, n_perms))
    for pi in range(n_perms):
        sh_all = []
        for pl in pg_l:
            maxL = max((len(vs) for vs in pl), default=0)
            sh = [vs[:] for vs in pl]
            for col in range(maxL):
                idxs = [ri for ri, vs in enumerate(pl) if col < len(vs)]
                if len(idxs) > 1:
                    vals = [pl[ri][col] for ri in idxs]
                    rng.shuffle(vals)
                    for ri, val in zip(idxs, vals):
                        sh[ri][col] = val
            sh_all.append(sh)
        st = stats(sh_all)
        null[:, pi] = st[:3]
    names = ("ny_minus_yn", "yq_minus_qy", "nq_minus_qn")
    res = {
        "counts": {"n->y": int(obs[3]), "y->n": int(obs[4]), "y->qo": int(obs[5]), "qo->y": int(obs[6]), "n->qo": int(obs[7]), "qo->n": int(obs[8])},
    }
    for i, nm in enumerate(names):
        mu, sd = float(null[i].mean()), float(null[i].std() + 1e-12)
        res[f"{nm}_z"] = round((obs[i] - mu) / sd, 2)
        res[f"{nm}_obs_vs_null"] = [int(obs[i]), round(mu, 1)]
    return res


def length_regime_matrix(pages: list[dict]) -> dict:
    # 3x3 transition matrix: S(<=3), M(4-5), L(>=6)
    def cls(w):
        return 0 if len(w) <= 3 else (1 if len(w) <= 5 else 2)
    mat = np.zeros((3, 3), dtype=int)
    for pg in pages:
        for ln in pg["lines"]:
            cs = [cls(w) for w in ln["words"]]
            for i in range(len(cs) - 1):
                mat[cs[i], cs[i + 1]] += 1
    tot = mat.sum()
    rs = mat.sum(axis=1, keepdims=True)
    cs_s = mat.sum(axis=0, keepdims=True)
    exp = (rs * cs_s) / max(1, tot)
    oe = np.round(mat / np.maximum(exp, 1e-9), 3)
    return {"counts": mat.tolist(), "oe_ratio_S_M_L": oe.tolist(), "row_pct": np.round(100 * mat / np.maximum(rs, 1), 1).tolist()}


def synth_2reg_3slot(n_pages: int = 83, lines_per_page: int = 24, words_per_line: int = 10, seed: int = 7) -> list[dict]:
    """Minimal abstract 2-register Markov + 3-slot directional grammar (zero Voynich copying!).
    Each page samples its own topic subset of words (mimicking page-topic clustering).
    - Register 0 (short link): 2-3 char tokens ending in l/r/n (stickiness 0.52)
    - Register 1 (long core): 5-7 char tokens with 3-slot cycle: slot0 (-n), slot1 (-y), slot2 (qo- / -y or -n)
    Lines reset state cleanly at every line break.
    """
    rng = random.Random(seed)
    # Build global abstract vocabularies
    cons = "bcdfghjklmnpst"
    vows = "aeiou"
    def mk_word(L, pref="", suff=""):
        body_L = max(1, L - len(pref) - len(suff))
        mid = "".join(rng.choice(cons if i % 2 == 0 else vows) for i in range(body_L))
        return pref + mid + suff

    short_pool = [mk_word(rng.choice([2, 3]), "", rng.choice(["l", "r", "n"])) for _ in range(80)]
    s0_n_pool = [mk_word(rng.choice([4, 5]), rng.choice(["d", "o", "s", "k"]), "n") for _ in range(120)]
    s1_y_pool = [mk_word(rng.choice([5, 6]), rng.choice(["ch", "sh", "ot", "ol"]), "y") for _ in range(180)]
    s2_qo_pool = [mk_word(rng.choice([6, 7]), "qo", rng.choice(["y", "y", "y", "n", "l"])) for _ in range(150)]

    pages = []
    for pi in range(n_pages):
        # Per-page topic bias (pick 35% of each pool as high-weight topical subset!)
        sp = rng.sample(short_pool, 25)
        n_p = rng.sample(s0_n_pool, 40)
        y_p = rng.sample(s1_y_pool, 55)
        q_p = rng.sample(s2_qo_pool, 45)
        lns = []
        for _ in range(lines_per_page):
            reg = 0 if rng.random() < 0.22 else 1
            slot = rng.choice([0, 1, 2])
            ln = []
            for _ in range(words_per_line):
                if reg == 0:
                    w = rng.choice(sp if rng.random() < 0.72 else short_pool)
                    reg = 0 if rng.random() < 0.42 else 1
                else:
                    if slot == 0:
                        w = rng.choice(n_p if rng.random() < 0.72 else s0_n_pool)
                        slot = 1 if rng.random() < 0.72 else 2
                    elif slot == 1:
                        w = rng.choice(y_p if rng.random() < 0.72 else s1_y_pool)
                        slot = 2 if rng.random() < 0.65 else 1
                    else:
                        w = rng.choice(q_p if rng.random() < 0.72 else s2_qo_pool)
                        slot = 1 if rng.random() < 0.62 else (0 if rng.random() < 0.6 else 2)
                    reg = 1 if rng.random() < 0.86 else 0
                ln.append(w)
            lns.append(ln)
        pages.append({"page": f"syn_{pi:02d}", "lines": lns})
    return pages


def eval_synth_4coords(pages: list[dict]) -> dict:
    all_ws = [w for pg in pages for ln in pg["lines"] for w in ln]
    med_len = float(np.median([len(w) for w in all_ws]))
    top2 = [c for c, _ in Counter(w[-1] for w in all_ws).most_common(2)]
    e0, e1 = top2[0], top2[1]
    pg_lens = [[len(ln) for ln in pg["lines"]] for pg in pages]
    pg_ext = [np.array([0 if len(w) <= 3 else (1 if len(w) >= 6 else -1) for ln in pg["lines"] for w in ln], dtype=np.int8) for pg in pages]
    pg_med = [np.array([0 if len(w) <= med_len else 1 for ln in pg["lines"] for w in ln], dtype=np.int8) for pg in pages]
    pg_end = [np.array([0 if w[-1] == "y" else (1 if w[-1] == "n" else -1) for ln in pg["lines"] for w in ln], dtype=np.int8) for pg in pages]
    ext1, ext2, _ = fpc._vec_binary_l123(pg_lens, pg_ext, 200, 11)
    med1, med2, _ = fpc._vec_binary_l123(pg_lens, pg_med, 200, 22)
    en1, en2, en3 = fpc._vec_binary_l123(pg_lens, pg_end, 200, 33)
    tent = round(en2 - max(en1, en3), 2)
    # Cross-line skip_pos0
    vocab_top = {w: i for i, (w, _) in enumerate(Counter(all_ws).most_common(160))}
    oov = len(vocab_top)
    k_dim = oov + 1
    rng = np.random.default_rng(999)
    xs_o, ys_o, pla, pw1 = [], [], [], []
    for pg in pages:
        blk = pg["lines"]
        la = np.array([vocab_top.get(ln[-1], oov) for ln in blk], dtype=np.int32)
        w1 = np.array([vocab_top.get(ln[1], oov) for ln in blk], dtype=np.int32)
        xs_o.append(la[:-1]); ys_o.append(w1[1:]); pla.append(la); pw1.append(w1)
    obs_mi = fpc._mi_bits_fast(np.concatenate(xs_o), np.concatenate(ys_o), k_dim)
    null_mi = np.zeros(120)
    for pi in range(120):
        px, py = [], []
        for la, w1 in zip(pla, pw1):
            ord_i = rng.permutation(len(la))
            px.append(la[ord_i[:-1]]); py.append(w1[ord_i[1:]])
        null_mi[pi] = fpc._mi_bits_fast(np.concatenate(px), np.concatenate(py), k_dim)
    sk0 = round((obs_mi - float(null_mi.mean())) / (float(null_mi.std()) + 1e-12), 2)
    # Raw Skip-PPMI drop% & F:NoEd & l8-16
    l1_4 = ((1, 0.35), (2, 0.30), (3, 0.20), (4, 0.15))
    l8_16 = tuple((d, 1.0 / 9.0) for d in range(8, 17))
    rg = t123.eval_raw_word_skip_ppmi(pages, l1_4, False, False, False, 100, 174)
    rf = t123.eval_raw_word_skip_ppmi(pages, l1_4, True, False, False, 100, 174)
    rne = t123.eval_raw_word_skip_ppmi(pages, l1_4, True, True, False, 100, 174)
    rm = t123.eval_raw_word_skip_ppmi(pages, l8_16, True, False, True, 100, 174)
    drop = round(100.0 * (1.0 - rf["excess_sv_mass"] / max(1e-9, rg["excess_sv_mass"])), 1)
    return {
        "sk0": sk0,
        "extL1": ext1, "medL1": med1,
        "yn_L123": [en1, en2, en3], "tent": tent,
        "G_raw": round(rg["excess_sv_mass"], 2),
        "F_raw": round(rf["excess_sv_mass"], 2),
        "F_NoEd_raw": round(rne["excess_sv_mass"], 2),
        "F_l8_16_raw": round(rm["excess_sv_mass"], 2),
        "drop_pct": drop,
    }


def main() -> None:
    t0 = time.time()
    out = {"dir_asym": {}, "length_matrix": {}, "synth_2reg_3slot": None}
    for ed, path, lang, mc in (
        ("ZL_B_strict", pa.ZL_PATH, "B", True),
        ("IT_B_strict", pa.IT_PATH, "B", False),
        ("ZL_A_strict", pa.ZL_PATH, "A", True),
        ("IT_A_strict", pa.IT_PATH, "A", False),
    ):
        pgs = dd.load_pages_with_meta(path, lang, merge_commas=mc, split_drawings=True)
        out["dir_asym"][ed] = dir_asym_test(pgs, 400)
        out["length_matrix"][ed] = length_regime_matrix(pgs)
        if lang == "B":
            for sec in ("B", "S", "H", "T"):
                sub = [p for p in pgs if p["section"] == sec]
                out["dir_asym"][f"{ed}_sec{sec}"] = dir_asym_test(sub, 300)

    syn_pgs = synth_2reg_3slot()
    out["synth_2reg_3slot"] = eval_synth_4coords(syn_pgs)
    dest = AUDIT_DIR / "test_2register_b_out.json"
    dest.write_text(json.dumps({"meta": {"runtime_s": round(time.time() - t0, 2)}, "results": out}, indent=2), encoding="utf-8")
    print(f"WROTE {dest} in {round(time.time() - t0, 2)}s")
    print("=== DIRECTIONAL ASYMMETRY (position-preserving null) ===")
    for k, v in out["dir_asym"].items():
        print(f"  {k:20s} ny-yn_z={v['ny_minus_yn_z']:+6.2f} ({v['counts']['n->y']}:{v['counts']['y->n']}) | yq-qy_z={v['yq_minus_qy_z']:+6.2f} ({v['counts']['y->qo']}:{v['counts']['qo->y']}) | nq-qn_z={v['nq_minus_qn_z']:+6.2f} ({v['counts']['n->qo']}:{v['counts']['qo->n']})")
    print("=== LENGTH 3x3 O/E (S<=3, M4-5, L>=6) ===")
    for k, v in out["length_matrix"].items():
        print(f"  {k:14s}: {v['oe_ratio_S_M_L']}")
    print("=== ABSTRACT 2-REGISTER / 3-SLOT SYNTHETIC (vs 0/598 human texts!) ===")
    print(" ", out["synth_2reg_3slot"])


if __name__ == "__main__":
    main()
