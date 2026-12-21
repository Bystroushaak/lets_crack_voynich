"""
Parameter-free minimal prefix-free (1-4 sign) reversible pink-pointer machine
across Rings 1, 3, and 4 on physical f57v (box.wheel.angle_rings) (I623).

Follows pre-registered plan.md (commit b184f9e7) with zero parameter deviations.
Calls box.wheel.angle_rings.load() directly.
"""

import csv
import multiprocessing as mp
import os
import random
import re
import sys
import time
import zlib
from collections import Counter, defaultdict

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from box import sources
from box.wheel import angle_rings as angle

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SEED = 20261221
A = angle.CELLS
CELLS = np.arange(A)
SPLIT = re.compile("ch|sh|.")
N_NULL = 50
N_ORD_SHUF = 20
N_WORKERS = 6

CONFIGS = [
    ("R1x4", (1, 1, 1, 1)),
    ("R3x4", (3, 3, 3, 3)),
    ("R1_R3_alt", (1, 3, 1, 3)),
    ("R1_R1_R3_R4", (1, 1, 3, 4)),
]
SCHEDULES = [(g, o) for g in ("fixed", "follow") for o in range(4)]
CORE_WORDS = ("qokee", "qokeedy", "shedy", "chedy", "qokaiin", "daiin")


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def build_ring_geom_from_items(items_signs, middles_items):
    signs = tuple(s for w in items_signs for s in w)
    mid = np.array([v for m in middles_items for v in m], dtype=np.int64)
    near = np.argmin(np.abs((CELLS[:, None] - mid + A // 2) % A - A // 2), axis=1).astype(np.int32)
    N = len(signs)
    p4 = [tuple(signs[(j + t) % N] for t in range(4)) for j in range(N)]
    return {"signs": signs, "mid": mid, "near": near, "N": N, "p4": p4}


def build_ring_geom(ring_obj):
    return build_ring_geom_from_items(ring_obj.signs, ring_obj.middles)


def deal_matched_ring_geom(ring_obj, rng):
    items_signs = list(ring_obj.signs)
    by_len = defaultdict(list)
    for idx, s in enumerate(items_signs):
        by_len[len(s)].append(idx)
    new_items = list(items_signs)
    for _, idxs in by_len.items():
        perm = list(idxs)
        rng.shuffle(perm)
        for dst, src in zip(idxs, perm):
            new_items[dst] = items_signs[src]
    return build_ring_geom_from_items(new_items, ring_obj.middles)


def precompute_ring_pf_tables(geom, M):
    # Precompute for each quarter k and offset off in 0..3599:
    # valid[k, off] = True iff all 17 p4 outputs are distinct
    # tid_arr[k, off] = integer ID into uniq_pf_sets (or -1 if invalid)
    rel = (CELLS[:, None, None] - M[None, :, :]) % A
    contacts = geom["near"][rel]  # (3600, 4, 17)
    N = geom["N"]
    p4 = geom["p4"]

    # Map p4 tuples to integer IDs for fast distinct check
    umap = {}
    ids4 = np.empty(N, dtype=np.int32)
    for j, tup in enumerate(p4):
        ids4[j] = umap.setdefault(tup, len(umap))

    valid = np.zeros((4, A), dtype=bool)
    tid_arr = np.full((4, A), -1, dtype=np.int32)
    uniq_sets = []
    set_to_tid = {}

    for k in range(4):
        c_k = contacts[:, k, :]  # (3600, 17)
        arr = np.sort(ids4[c_k], axis=1)
        is_v = (1 + np.count_nonzero(np.diff(arr, axis=1), axis=1)) == 17
        valid[k] = is_v
        v_rows = np.nonzero(is_v)[0]
        # Cache by sorted tuple of contacted p4 IDs -> minimal prefix-free frozenset
        row_cache = {}
        for off in v_rows:
            c_row = c_k[off]
            key_c = tuple(int(j) for j in c_row)
            tid = row_cache.get(key_c)
            if tid is None:
                tlist = [p4[j] for j in key_c]
                c1 = Counter(t[:1] for t in tlist)
                c2 = Counter(t[:2] for t in tlist)
                c3 = Counter(t[:3] for t in tlist)
                codes = []
                for t in tlist:
                    if c1[t[:1]] == 1:
                        codes.append(t[:1])
                    elif c2[t[:2]] == 1:
                        codes.append(t[:2])
                    elif c3[t[:3]] == 1:
                        codes.append(t[:3])
                    else:
                        codes.append(t)
                fs = frozenset(codes)
                tid = set_to_tid.get(fs)
                if tid is None:
                    tid = len(uniq_sets)
                    uniq_sets.append(fs)
                    set_to_tid[fs] = tid
                row_cache[key_c] = tid
            tid_arr[k, off] = tid
    return valid, tid_arr, uniq_sets


def find_pf_unique_4tables(pf_cache, arms, arm_rings):
    # Returns raw_count, uniq_4sets [(fs0,fs1,fs2,fs3), ...], uniq_meta [(g,o,h), ...]
    seen = {}
    uniq_4sets = []
    uniq_meta = []
    raw_count = 0
    for g, o in SCHEDULES:
        ks = [(o + (p if g == "follow" else 0)) % 4 for p in range(4)]
        ok = np.ones(A, dtype=bool)
        rolled_tids = []
        for p in range(4):
            r = arm_rings[p]
            val_r, tid_r, _ = pf_cache[r]
            ok &= np.roll(val_r[ks[p]], -arms[p])
            rolled_tids.append(np.roll(tid_r[ks[p]], -arms[p]))
        hs = np.nonzero(ok)[0]
        raw_count += len(hs)
        if len(hs) == 0:
            continue
        t0, t1, t2, t3 = rolled_tids
        us0 = pf_cache[arm_rings[0]][2]
        us1 = pf_cache[arm_rings[1]][2]
        us2 = pf_cache[arm_rings[2]][2]
        us3 = pf_cache[arm_rings[3]][2]
        for h_val in hs:
            h = int(h_val)
            key = (int(t0[h]), int(t1[h]), int(t2[h]), int(t3[h]))
            if key not in seen:
                seen[key] = len(uniq_4sets)
                uniq_4sets.append((us0[key[0]], us1[key[1]], us2[key[2]], us3[key[3]]))
                uniq_meta.append((g, o, h))
    return raw_count, uniq_4sets, uniq_meta


def build_pf_table_dict(ring_geoms, M, arms, arm_rings, g, o, h):
    # Returns list of 4 dicts: code_tuple -> input_x (len 17 each, prefix-free)
    tables = []
    for p in range(4):
        k = (o + (p if g == "follow" else 0)) % 4
        geom = ring_geoms[arm_rings[p]]
        near = geom["near"]
        p4 = geom["p4"]
        arm = arms[p]
        Mk = M[k]
        tlist = [p4[int(near[(h + arm - int(Mk[x])) % A])] for x in range(17)]
        c1 = Counter(t[:1] for t in tlist)
        c2 = Counter(t[:2] for t in tlist)
        c3 = Counter(t[:3] for t in tlist)
        d = {}
        for x, t in enumerate(tlist):
            if c1[t[:1]] == 1:
                code = t[:1]
            elif c2[t[:2]] == 1:
                code = t[:2]
            elif c3[t[:3]] == 1:
                code = t[:3]
            else:
                code = t
            d[code] = x
        assert len(d) == 17, "Non-reversible prefix-free table"
        tables.append(d)
    return tables


def decode_pf_deterministic_from_p0(fsets, d_step, p0, seq):
    # Deterministic O(len(seq)) prefix-free check from a single starting pointer p0
    L = len(seq)
    step = 1 if d_step == 1 else 3
    p = p0
    i = 0
    while i < L:
        fs = fsets[p]
        rem = L - i
        if seq[i:i + 1] in fs:
            i += 1
        elif rem >= 2 and seq[i:i + 2] in fs:
            i += 2
        elif rem >= 3 and seq[i:i + 3] in fs:
            i += 3
        elif rem >= 4 and seq[i:i + 4] in fs:
            i += 4
        else:
            return False
        p = (p + step) & 3
    return True


def decode_pf_any_p0_ref(fsets, d_step, seq):
    for p0 in (0, 1, 2, 3):
        if decode_pf_deterministic_from_p0(fsets, d_step, p0, seq):
            return True
    return False


def eval_pf_counts(fsets, d_step, seq_counts):
    hits = 0
    for seq, cnt in seq_counts.items():
        if decode_pf_any_p0_ref(fsets, d_step, seq):
            hits += cnt
    return hits


def compile_pf_seqs_multi(seq_counts_list):
    all_seqs = set()
    for sc in seq_counts_list:
        all_seqs.update(sc.keys())
    v = [{}, {None: 0}, {None: 0}, {None: 0}, {None: 0}]
    by_len = defaultdict(list)
    for seq in all_seqs:
        L = len(seq)
        by_len[L].append(seq)
        for k in (1, 2, 3, 4):
            vk = v[k]
            for i in range(L - k + 1):
                vk.setdefault(seq[i:i + k], len(vk))

    buckets = []
    n_ds = len(seq_counts_list)
    for L in sorted(by_len.keys()):
        seqs_L = by_len[L]
        n_L = len(seqs_L)
        w_L = np.zeros((n_L, n_ds), dtype=np.float32)
        for col, sc in enumerate(seq_counts_list):
            for r, s in enumerate(seqs_L):
                if s in sc:
                    w_L[r, col] = float(sc[s])
        id_arrs = {}
        for k in (1, 2, 3, 4):
            if L >= k:
                arr = np.empty((L - k + 1, n_L), dtype=np.int32)
                vk = v[k]
                for r, s in enumerate(seqs_L):
                    for i in range(L - k + 1):
                        arr[i, r] = vk[s[i:i + k]]
                id_arrs[k] = arr
        buckets.append((L, n_L, w_L, id_arrs))
    return {"buckets": buckets, "v1": v[1], "v2": v[2], "v3": v[3], "v4": v[4], "n_ds": n_ds}


def score_pf_tables_bitpacked(uniq_4sets, uniq_meta, compiled, odd_runs_list, odd_words_list):
    n_ds = compiled["n_ds"]
    if not uniq_4sets:
        return [(-1, -1, -1, None, None, None, None, None) for _ in range(n_ds)]
    v1, v2, v3, v4 = compiled["v1"], compiled["v2"], compiled["v3"], compiled["v4"]
    n1, n2, n3, n4 = len(v1), len(v2), len(v3), len(v4)
    buckets = compiled["buckets"]
    n_tot = len(uniq_4sets)
    best = [(-1, -1, -1, None, None, None, None, None) for _ in range(n_ds)]
    u64_one = np.uint64(1)

    for start in range(0, n_tot, 64):
        end = min(start + 64, n_tot)
        m = end - start
        all_mask = np.uint64((1 << m) - 1)
        h1 = [np.zeros(n1, dtype=np.uint64) for _ in range(4)]
        h2 = [np.zeros(n2, dtype=np.uint64) for _ in range(4)]
        h3 = [np.zeros(n3, dtype=np.uint64) for _ in range(4)]
        h4 = [np.zeros(n4, dtype=np.uint64) for _ in range(4)]
        for i_loc, fsets in enumerate(uniq_4sets[start:end]):
            bit = u64_one << np.uint64(i_loc)
            for p in range(4):
                h1p, h2p, h3p, h4p = h1[p], h2[p], h3[p], h4[p]
                for code in fsets[p]:
                    Lc = len(code)
                    if Lc == 1:
                        cid = v1.get(code)
                        if cid is not None:
                            h1p[cid] |= bit
                    elif Lc == 2:
                        cid = v2.get(code)
                        if cid is not None:
                            h2p[cid] |= bit
                    elif Lc == 3:
                        cid = v3.get(code)
                        if cid is not None:
                            h3p[cid] |= bit
                    else:
                        cid = v4.get(code)
                        if cid is not None:
                            h4p[cid] |= bit

        for d_step in (1, -1):
            # Map p -> p_nx: for d=+1 (1,2,3,0), for d=-1 (3,0,1,2)
            p_prev = (3, 0, 1, 2) if d_step == 1 else (1, 2, 3, 0)
            scores_mat = np.zeros((m, n_ds), dtype=np.float32)

            for L, n_L, w_L, id_arrs in buckets:
                id1 = id_arrs[1]
                id2 = id_arrs.get(2)
                id3 = id_arrs.get(3)
                id4 = id_arrs.get(4)
                # Rolling 4-step DP states: dp_t[p] has shape (n_L,) uint64
                # d0 = dp[i-1], d1 = dp[i-2], d2 = dp[i-3], d3 = dp[i-4]
                init_arr = np.full(n_L, all_mask, dtype=np.uint64)
                d0 = (init_arr, init_arr, init_arr, init_arr)
                d1 = d2 = d3 = None
                for i in range(1, L + 1):
                    i1 = id1[i - 1]
                    i2 = id2[i - 2] if i >= 2 else None
                    i3 = id3[i - 3] if i >= 3 else None
                    i4 = id4[i - 4] if i >= 4 else None
                    nx = [None, None, None, None]
                    for p_nx in (0, 1, 2, 3):
                        p = p_prev[p_nx]
                        acc = d0[p] & h1[p][i1]
                        if i >= 2:
                            acc |= d1[p] & h2[p][i2]
                        if i >= 3:
                            acc |= d2[p] & h3[p][i3]
                        if i >= 4:
                            acc |= d3[p] & h4[p][i4]
                        nx[p_nx] = acc
                    d3, d2, d1, d0 = d2, d1, d0, tuple(nx)
                ok_L = d0[0] | d0[1] | d0[2] | d0[3]
                if np.any(ok_L):
                    bits = np.unpackbits(ok_L.view(np.uint8), bitorder="little").reshape(n_L, 64)[:, :m]
                    scores_mat += bits.T.astype(np.float32) @ w_L

            sc_int = scores_mat.round().astype(np.int64)
            for ds_i in range(n_ds):
                sc_col = sc_int[:, ds_i]
                if int(sc_col.max()) >= best[ds_i][0]:
                    cands = np.nonzero(sc_col >= best[ds_i][0])[0]
                    for i_loc in cands:
                        sc_2w = int(sc_col[i_loc])
                        if sc_2w < best[ds_i][0]:
                            continue
                        g_idx = start + int(i_loc)
                        fs = uniq_4sets[g_idx]
                        sc_run = eval_pf_counts(fs, d_step, odd_runs_list[ds_i])
                        sc_w = eval_pf_counts(fs, d_step, odd_words_list[ds_i])
                        if (sc_2w, sc_run, sc_w) > best[ds_i][:3]:
                            g, o, h = uniq_meta[g_idx]
                            best[ds_i] = (sc_2w, sc_run, sc_w, g, o, d_step, h, fs)
    return best


def eval_pf_on_even(sel, ds, n_ord_shuf=0, rng=None):
    if sel[3] is None:
        return 0, 0, 0, 0, float("nan")
    _, _, _, g, o, d_step, h, fs = sel
    e2w = eval_pf_counts(fs, d_step, ds["even_2w"])
    erun = eval_pf_counts(fs, d_step, ds["even_run"])
    ew = eval_pf_counts(fs, d_step, ds["even_word"])
    if n_ord_shuf > 0 and ds.get("even_run_lists"):
        shufs = []
        for _ in range(n_ord_shuf):
            sh_c = Counter()
            for wl in ds["even_run_lists"]:
                c = list(wl)
                rng.shuffle(c)
                for a, b in zip(c, c[1:]):
                    sh_c[a + b] += 1
            shufs.append(eval_pf_counts(fs, d_step, sh_c))
        gt_ord = sum(1 for x in shufs if e2w > x)
        return e2w, erun, ew, gt_ord, float(np.mean(shufs))
    return e2w, erun, ew, -1, float("nan")


def load_currier_b_samples(reading):
    odd_words, even_words = Counter(), Counter()
    odd_runs, even_runs = Counter(), Counter()
    odd_2w, even_2w = Counter(), Counter()
    even_run_lists = []
    for p in sources.pages(reading, language="B"):
        if p.name in ("f57v", "f66r"):
            continue
        m = re.match(r"f(\d+)", p.name)
        if not m:
            continue
        is_odd = (int(m.group(1)) % 2 == 1)
        w_cnt = odd_words if is_odd else even_words
        r_cnt = odd_runs if is_odd else even_runs
        p2_cnt = odd_2w if is_odd else even_2w
        for ln in p.lines():
            cur_words = []
            for w in ln:
                if w.uncertain or not w.written:
                    if cur_words:
                        r_cnt[tuple(u for tok in cur_words for u in tok)] += 1
                        for a, b in zip(cur_words, cur_words[1:]):
                            p2_cnt[a + b] += 1
                        if not is_odd and len(cur_words) >= 2:
                            even_run_lists.append(list(cur_words))
                        cur_words = []
                    continue
                txt = re.sub(r"c([ktpf])h", r"\1ch", w.written)
                units = tuple(SPLIT.findall(txt))
                w_cnt[units] += 1
                cur_words.append(units)
            if cur_words:
                r_cnt[tuple(u for tok in cur_words for u in tok)] += 1
                for a, b in zip(cur_words, cur_words[1:]):
                    p2_cnt[a + b] += 1
                if not is_odd and len(cur_words) >= 2:
                    even_run_lists.append(list(cur_words))
    return {
        "odd_word": odd_words, "even_word": even_words,
        "odd_run": odd_runs, "even_run": even_runs,
        "odd_2w": odd_2w, "even_2w": even_2w,
        "even_run_lists": even_run_lists,
    }


def build_planted_pf_control(ring_geoms, pf_cache, M, pink, zlb):
    arm_rings = (1, 3, 1, 3)
    _, _, umeta = find_pf_unique_4tables(pf_cache, pink, arm_rings)
    assert umeta, "No L=4 reversible prefix-free table on R1_R3_alt"
    g, o, h = umeta[0]
    tables = build_pf_table_dict(ring_geoms, M, pink, arm_rings, g, o, h)
    inv_tables = [{x: code for code, x in tbl.items()} for tbl in tables]
    rng = random.Random(det_seed("PLANT_PF_REV"))

    # Verify 8 x 1,000 exact spaceless prefix-free round-trip decoding
    plain = [rng.randrange(17) for _ in range(1000)]
    rt_ok = 0
    for start in range(4):
        for d_step in (1, -1):
            written = []
            p = start
            for x in plain:
                written.extend(inv_tables[p][x])
                p = (p + d_step) % 4
            written_t = tuple(written)
            # Instantaneous spaceless decode
            dec = []
            p = start
            i = 0
            L = len(written_t)
            while i < L:
                tbl = tables[p]
                matched = False
                for k in (1, 2, 3, 4):
                    if i + k <= L and written_t[i:i + k] in tbl:
                        dec.append(tbl[written_t[i:i + k]])
                        i += k
                        matched = True
                        break
                assert matched, "Decode failed on PLANT_PF_REV"
                p = (p + d_step) % 4
            rt_ok += int(dec == plain)
    assert rt_ok == 8, f"PLANT_PF_REV round-trip failed: {rt_ok}/8"

    oov_lists = zlb["even_run_lists"]

    def gen_split(n_lines):
        w_cnt, r_cnt, p2_cnt = Counter(), Counter(), Counter()
        run_lists = []
        for _ in range(n_lines):
            if rng.random() < 0.70:
                p = rng.randrange(4)
                n_turns = rng.randint(7, 10)
                pieces = []
                for _ in range(n_turns):
                    pieces.append(inv_tables[p][rng.randrange(17)])
                    p = (p + 1) % 4
                # Segment into 3-5 words at turn boundaries (2-3 turns per word)
                wl = []
                idx = 0
                while idx < n_turns:
                    rem = n_turns - idx
                    if rem <= 3:
                        wl.append(tuple(u for pc in pieces[idx:] for u in pc))
                        idx = n_turns
                    else:
                        step_t = rng.randint(2, min(3, rem - 2))
                        wl.append(tuple(u for pc in pieces[idx:idx + step_t] for u in pc))
                        idx += step_t
                seq_t = tuple(u for tok in wl for u in tok)
                r_cnt[seq_t] += 1
                for tok in wl:
                    w_cnt[tok] += 1
                for a, b in zip(wl, wl[1:]):
                    p2_cnt[a + b] += 1
                if len(wl) >= 2:
                    run_lists.append(wl)
            else:
                wl = list(rng.choice(oov_lists))
                r_cnt[tuple(u for tok in wl for u in tok)] += 1
                for tok in wl:
                    w_cnt[tok] += 1
                for a, b in zip(wl, wl[1:]):
                    p2_cnt[a + b] += 1
                run_lists.append(wl)
        return w_cnt, r_cnt, p2_cnt, run_lists

    ow, orun, o2w, _ = gen_split(500)
    ew, erun, e2w, erlists = gen_split(500)
    return {
        "g": g, "o": o, "d": 1, "h": h, "rt": f"{rt_ok}x1000",
        "mean_k": sum(len(c) for tbl in tables for c in tbl) / 68.0,
        "ds": {
            "odd_word": ow, "even_word": ew,
            "odd_run": orun, "even_run": erun,
            "odd_2w": o2w, "even_2w": e2w,
            "even_run_lists": erlists,
        },
    }


def write_tsv(path, rows):
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


_G = {}


def _worker_null(args):
    kind, idx, arm_rings, is_plant = args
    if kind == "dealt":
        pfc = _G["dealt_pf_caches"][idx]
        arms = _G["pink"]
    else:
        pfc = _G["real_pf_cache"]
        arms = _G["pert_arms"][idx]
    _, u4, umeta = find_pf_unique_4tables(pfc, arms, arm_rings)
    if is_plant:
        pds = _G["plant_ds"]
        (sel,) = score_pf_tables_bitpacked(u4, umeta, _G["plant_comp"], [pds["odd_run"]], [pds["odd_word"]])
        e2w, erun, _, _, _ = eval_pf_on_even(sel, pds, 0)
        return e2w, erun
    else:
        sel_zl, sel_it = score_pf_tables_bitpacked(
            u4, umeta, _G["comp_pair"],
            [_G["zlb"]["odd_run"], _G["itb"]["odd_run"]],
            [_G["zlb"]["odd_word"], _G["itb"]["odd_word"]],
        )
        z_2w, z_run, _, z_gt_o, z_sh = eval_pf_on_even(
            sel_zl, _G["zlb"],
            N_ORD_SHUF if (kind == "pert" and idx < 5 and arm_rings in ((1, 1, 1, 1), (1, 3, 1, 3))) else 0,
            random.Random(det_seed("PERT_ORD_PF", idx, arm_rings)),
        )
        i_2w, i_run, _, _, _ = eval_pf_on_even(sel_it, _G["itb"], 0)
        return z_2w, z_run, i_2w, i_run, z_gt_o, z_sh


def main():
    t0 = time.time()
    rings = angle.load()
    M = np.array(rings[2].middles, dtype=np.int64).reshape(4, 17)
    pink = tuple(int(m[0]) for t, m in zip(rings[2].texts, rings[2].middles) if t == "v")
    assert pink == (3297, 651, 1550, 2355)

    real_geoms = {r: build_ring_geom(rings[r]) for r in (1, 3, 4)}
    real_pf_cache = {r: precompute_ring_pf_tables(real_geoms[r], M) for r in (1, 3, 4)}

    # Built-in I622 L=4 sanity check
    s_l4 = {}
    for cname, ar in CONFIGS:
        n_raw, _, _ = find_pf_unique_4tables(real_pf_cache, pink, ar)
        s_l4[cname] = n_raw
    print(f"[Sanity I622 L=4] {s_l4}", flush=True)
    assert s_l4 == {"R1x4": 19156, "R3x4": 177, "R1_R3_alt": 1259, "R1_R1_R3_R4": 97}

    zlb = load_currier_b_samples("zl")
    itb = load_currier_b_samples("it")
    comp_pair = compile_pf_seqs_multi([zlb["odd_2w"], itb["odd_2w"]])
    print(
        f"Loaded B (Xch, excl f57v/f66r): ZL odd_2w={zlb['odd_2w'].total()} even_2w={zlb['even_2w'].total()} even_run={zlb['even_run'].total()} "
        f"| IT even_2w={itb['even_2w'].total()} even_run={itb['even_run'].total()}",
        flush=True,
    )

    # Verify bitpacked prefix-free DP == deterministic scalar reference on 500 ZL pairs x 70 tables (2 chunks)
    test_s = dict(list(zlb["even_2w"].items())[:500])
    comp_t = compile_pf_seqs_multi([test_s])
    _, u_t, m_t = find_pf_unique_4tables(real_pf_cache, pink, (1, 3, 1, 3))
    (res_v,) = score_pf_tables_bitpacked(u_t[:70], m_t[:70], comp_t, [{}], [{}])
    best_ref = max(
        sum(c for sq, c in test_s.items() if decode_pf_any_p0_ref(fs, d_s, sq))
        for fs in u_t[:70] for d_s in (1, -1)
    )
    assert res_v[0] == best_ref, f"Bitpacked PF DP mismatch: {res_v[0]} != {best_ref}"
    print(f"[Sanity PF Bitpacked DP] 100% exact match with deterministic decoder on 500 pairs x 70 tables (best={best_ref}).", flush=True)

    # Precompute 50x DEALT_MATCHED and 50x PERTURBED_CROSS
    rng_null = random.Random(det_seed("NULL_WHEELS_I623"))
    dealt_pf_caches = []
    for _ in range(N_NULL):
        dg = {r: deal_matched_ring_geom(rings[r], rng_null) for r in (1, 3, 4)}
        dealt_pf_caches.append({r: precompute_ring_pf_tables(dg[r], M) for r in (1, 3, 4)})
    pert_arms_list = [tuple(sorted(rng_null.randrange(A) for _ in range(4))) for _ in range(N_NULL)]

    plant_pf = build_planted_pf_control(real_geoms, real_pf_cache, M, pink, zlb)
    plant_comp = compile_pf_seqs_multi([plant_pf["ds"]["odd_2w"]])
    print(
        f"[Control Setup] PLANT_PF_REV: R1_R3_alt {plant_pf['g']}/{plant_pf['o']}/d={plant_pf['d']}/h={plant_pf['h']/10:.1f} deg, "
        f"mean_k={plant_pf['mean_k']:.3f}, RT={plant_pf['rt']}",
        flush=True,
    )

    _G.update({
        "pink": pink,
        "real_pf_cache": real_pf_cache,
        "dealt_pf_caches": dealt_pf_caches,
        "pert_arms": pert_arms_list,
        "comp_pair": comp_pair,
        "zlb": zlb, "itb": itb,
        "plant_ds": plant_pf["ds"], "plant_comp": plant_comp,
    })

    ctx = mp.get_context("fork")
    rng_ord = random.Random(det_seed("ORD_SHUF_I623"))
    core_units = {w: tuple(SPLIT.findall(w)) for w in CORE_WORDS}
    rows = []

    print("\n=== MINIMAL PREFIX-FREE (1-4 SIGN) REVERSIBLE POINTER-TURN ON CURRIER B (50x NULLS) ===", flush=True)
    with ctx.Pool(N_WORKERS) as pool:
        for cname, ar in CONFIGS:
            t_c = time.time()
            n_raw, u4, umeta = find_pf_unique_4tables(real_pf_cache, pink, ar)
            sel_zl, sel_it = score_pf_tables_bitpacked(
                u4, umeta, comp_pair, [zlb["odd_run"], itb["odd_run"]], [zlb["odd_word"], itb["odd_word"]],
            )
            z_2w, z_run, z_w, z_gt_o, z_sh = eval_pf_on_even(sel_zl, zlb, N_ORD_SHUF, rng_ord)
            i_2w, i_run, i_w, i_gt_o, i_sh = eval_pf_on_even(sel_it, itb, N_ORD_SHUF, rng_ord)

            mean_k_zl = sum(len(c) for fs in sel_zl[7] for c in fs) / 68.0 if sel_zl[7] is not None else float("nan")
            core_hits = [w for w, u in core_units.items() if sel_zl[7] is not None and decode_pf_any_p0_ref(sel_zl[7], sel_zl[5], u)]

            d_res = pool.map(_worker_null, [("dealt", i, ar, False) for i in range(N_NULL)])
            p_res = pool.map(_worker_null, [("pert", i, ar, False) for i in range(N_NULL)])
            d_z2w = [x[0] for x in d_res]
            d_i2w = [x[2] for x in d_res]
            p_z2w = [x[0] for x in p_res]
            p_i2w = [x[2] for x in p_res]

            pert_ord_str = ""
            if ar in ((1, 1, 1, 1), (1, 3, 1, 3)):
                spot = [(p_res[i][0], p_res[i][5], p_res[i][4]) for i in range(5)]
                pert_ord_str = "; ".join(f"{ev}/{sh:.0f}({gt}/20)" for ev, sh, gt in spot)

            def fsel(s):
                return "none" if s[3] is None else f"{s[3]}/{s[4]}/d={s[5]}/h={s[6]/10:.1f}"

            row = {
                "config": cname, "arm_rings": ",".join(map(str, ar)),
                "n_rev4": n_raw, "n_pf_uniq": len(u4),
                "zl_sel": fsel(sel_zl), "zl_mean_k": f"{mean_k_zl:.3f}",
                "zl_even_2w": z_2w, "zl_even_2w_pct": f"{100 * z_2w / zlb['even_2w'].total():.2f}",
                "zl_ord_shuf_mean": f"{z_sh:.1f}" if not np.isnan(z_sh) else "",
                "zl_gt_ord": f"{z_gt_o}/{N_ORD_SHUF}",
                "zl_even_run": z_run, "zl_even_word": z_w,
                "dealt_zl_2w_mean": f"{np.mean(d_z2w):.1f}",
                "gt_dealt_zl_2w": f"{sum(1 for x in d_z2w if z_2w > x)}/{N_NULL}",
                "pert_zl_2w_mean": f"{np.mean(p_z2w):.1f}",
                "gt_pert_zl_2w": f"{sum(1 for x in p_z2w if z_2w > x)}/{N_NULL}",
                "it_sel": fsel(sel_it),
                "it_even_2w": i_2w, "it_ord_shuf_mean": f"{i_sh:.1f}" if not np.isnan(i_sh) else "",
                "it_gt_ord": f"{i_gt_o}/{N_ORD_SHUF}",
                "it_even_run": i_run, "it_even_word": i_w,
                "gt_dealt_it_2w": f"{sum(1 for x in d_i2w if i_2w > x)}/{N_NULL}",
                "gt_pert_it_2w": f"{sum(1 for x in p_i2w if i_2w > x)}/{N_NULL}",
                "core_admit_zl_sel": ",".join(core_hits),
                "pert_spot5_ord": pert_ord_str,
            }
            rows.append(row)
            print(
                f"  {cname:12s} ({time.time() - t_c:4.1f}s) | rev4={n_raw:5d} (u={len(u4):5d}) k={mean_k_zl:.2f} "
                f"| ZL 2w={z_2w:4d} ({row['zl_even_2w_pct']}%, ord {z_gt_o}/20 vs {row['zl_ord_shuf_mean']}, run={z_run}, w={z_w}) "
                f"dealt={row['gt_dealt_zl_2w']}({row['dealt_zl_2w_mean']}) pert={row['gt_pert_zl_2w']}({row['pert_zl_2w_mean']}) "
                f"| IT 2w={i_2w:4d} ord={i_gt_o}/20 dealt={row['gt_dealt_it_2w']} pert={row['gt_pert_it_2w']}",
                flush=True,
            )
            if pert_ord_str:
                print(f"    spot-5 PERT ord ({cname}): {pert_ord_str}", flush=True)

        # Positive control PLANT_PF_REV
        t_p = time.time()
        pds = plant_pf["ds"]
        _, u4_p, umeta_p = find_pf_unique_4tables(real_pf_cache, pink, (1, 3, 1, 3))
        (p_sel,) = score_pf_tables_bitpacked(u4_p, umeta_p, plant_comp, [pds["odd_run"]], [pds["odd_word"]])
        p_2w, p_run, p_w, p_gt_o, p_sh = eval_pf_on_even(p_sel, pds, N_ORD_SHUF, rng_ord)
        pd_res = pool.map(_worker_null, [("dealt", i, (1, 3, 1, 3), True) for i in range(N_NULL)])
        pp_res = pool.map(_worker_null, [("pert", i, (1, 3, 1, 3), True) for i in range(N_NULL)])
        pd_2w = [x[0] for x in pd_res]
        pd_run = [x[1] for x in pd_res]
        pp_2w = [x[0] for x in pp_res]
        pp_run = [x[1] for x in pp_res]
        rows.append({
            "config": f"PLANT_PF_REV(RT={plant_pf['rt']})", "arm_rings": "1,3,1,3",
            "n_rev4": len(u4_p), "n_pf_uniq": len(u4_p),
            "zl_sel": f"{p_sel[3]}/{p_sel[4]}/d={p_sel[5]}/h={p_sel[6]/10:.1f}",
            "zl_mean_k": f"{plant_pf['mean_k']:.3f}",
            "zl_even_2w": p_2w, "zl_even_2w_pct": f"{100 * p_2w / pds['even_2w'].total():.2f}",
            "zl_ord_shuf_mean": f"{p_sh:.1f}", "zl_gt_ord": f"{p_gt_o}/{N_ORD_SHUF}",
            "zl_even_run": p_run, "zl_even_word": p_w,
            "dealt_zl_2w_mean": f"{np.mean(pd_2w):.1f}",
            "gt_dealt_zl_2w": f"{sum(1 for x in pd_2w if p_2w > x)}/{N_NULL}",
            "pert_zl_2w_mean": f"{np.mean(pp_2w):.1f}",
            "gt_pert_zl_2w": f"{sum(1 for x in pp_2w if p_2w > x)}/{N_NULL}",
            "it_sel": f"dealt_run={sum(1 for x in pd_run if p_run > x)}/{N_NULL}(m={np.mean(pd_run):.1f})",
            "it_even_2w": p_2w,
            "it_ord_shuf_mean": f"pert_run={sum(1 for x in pp_run if p_run > x)}/{N_NULL}(m={np.mean(pp_run):.1f})",
            "it_gt_ord": f"{p_gt_o}/{N_ORD_SHUF}", "it_even_run": p_run, "it_even_word": p_w,
            "gt_dealt_it_2w": f"{sum(1 for x in pd_2w if p_2w > x)}/{N_NULL}",
            "gt_pert_it_2w": f"{sum(1 for x in pp_2w if p_2w > x)}/{N_NULL}",
            "core_admit_zl_sel": "", "pert_spot5_ord": "",
        })
        print(
            f"  PLANT_PF    ({time.time() - t_p:4.1f}s) | rec={p_sel[3]}/{p_sel[4]}/d={p_sel[5]}/h={p_sel[6]/10:.1f} "
            f"| 2w={p_2w}/{pds['even_2w'].total()} ({100*p_2w/pds['even_2w'].total():.1f}%, ord {p_gt_o}/20 vs {p_sh:.1f}) "
            f"dealt={sum(1 for x in pd_2w if p_2w > x)}/{N_NULL}({np.mean(pd_2w):.1f}) pert={sum(1 for x in pp_2w if p_2w > x)}/{N_NULL}({np.mean(pp_2w):.1f}) "
            f"| run={p_run}/500 dealt={sum(1 for x in pd_run if p_run > x)}/{N_NULL} pert={sum(1 for x in pp_run if p_run > x)}/{N_NULL}",
            flush=True,
        )

    write_tsv(os.path.join(OUT_DIR, "prefix_free_currier_b.tsv"), rows)
    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
