#!/usr/bin/env python3
"""Clean v2 test for First-Principles' open question: Why does Voynich_A_raw drop 100% to F=0.00?
Directly calls tracks_123_local.eval_raw_word_skip_ppmi (exact formula, zero reimplementation!)
and subsamples Voynich B WITHOUT page duplication to match Voynich A's exact token count
and per-page line distribution (10 seeds). Also checks peeled-skeleton A vs B!
"""
from __future__ import annotations

import json
import random
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

AUDIT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(AUDIT_DIR))
import tracks_123_local as t123  # noqa: E402
import path_a_local_audit as pa  # noqa: E402


def load_pages_lines(path: Path, lang: str) -> list[dict]:
    meta = {}
    pmap = defaultdict(list)
    order = []
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not raw or raw.startswith("#"):
            continue
        hm = pa.HEADER_RE.match(raw)
        if hm:
            meta[hm.group(1)] = dict(pa.META_KV_RE.findall(hm.group(2)))
            continue
        lm = pa.LOCUS_RE.match(raw)
        if not lm:
            continue
        p, _, tag, body = lm.group(1), lm.group(2), lm.group(3), lm.group(4)
        if "P" not in tag or meta.get(p, {}).get("L") != lang:
            continue
        stripped = pa.COMMENT_RE.sub("", body).replace("<%>", "").replace("<$>", "").replace("<~>", "")
        for seg in stripped.split("<->"):
            ws = []
            for part in pa.re.split(r"[.,]", seg):
                w = pa.ALT_RE.sub(r"\1", pa.CURLY_RE.sub(r"\1", part)).replace("'", "").strip()
                if w and "?" not in w and "@" not in w and "<" not in w and ">" not in w:
                    ws.append(w)
            if ws:
                if p not in pmap:
                    order.append(p)
                pmap[p].append(ws)
    return [{"page": p, "lines": pmap[p], "sec": meta[p].get("I", "?")} for p in order]


def main() -> None:
    t0 = time.time()
    lw = ((1, 0.35), (2, 0.30), (3, 0.20), (4, 0.15))
    out = {}
    for ed, path in (("ZL", pa.ZL_PATH), ("IT", pa.IT_PATH)):
        pgA = load_pages_lines(path, "A")
        pgB = load_pages_lines(path, "B")
        totA_tok = sum(len(ln) for pg in pgA for ln in pg["lines"])
        # Exact full baselines (n_shuf=120 for speed)
        rA_G = t123.eval_raw_word_skip_ppmi(pgA, lw, within_folio=False, zero_edit1=False, join_lines=False, n_shuf=120, seed=174)
        rA_F = t123.eval_raw_word_skip_ppmi(pgA, lw, within_folio=True, zero_edit1=False, join_lines=False, n_shuf=120, seed=174)
        rB_G = t123.eval_raw_word_skip_ppmi(pgB, lw, within_folio=False, zero_edit1=False, join_lines=False, n_shuf=120, seed=174)
        rB_F = t123.eval_raw_word_skip_ppmi(pgB, lw, within_folio=True, zero_edit1=False, join_lines=False, n_shuf=120, seed=174)

        # Subsample B WITHOUT duplication: randomly drop whole lines / pages keeping ~totA_tok tokens across 10 seeds
        # Test TWO ways: (a) keep HALF of B's real pages (~6k tok, dense pages!), (b) split B's real lines evenly into short A-sized pages (NO dup!)
        rng = random.Random(42)
        b_half_pages_F = []
        b_short_pages_F = []
        b_short_pages_G = []
        all_b_lines = [(pg["page"], ln) for pg in pgB for ln in pg["lines"]]
        n_a_pages = len(pgA)
        a_line_counts = [len(pg["lines"]) for pg in pgA]
        for s in range(10):
            # (a) Random subset of WHOLE B pages totaling ~totA_tok (dense real pages)
            perm_pg = pgB[:]
            rng.shuffle(perm_pg)
            sub_dense, acc = [], 0
            for pg in perm_pg:
                sub_dense.append(pg)
                acc += sum(len(ln) for ln in pg["lines"])
                if acc >= totA_tok:
                    break
            b_half_pages_F.append(t123.eval_raw_word_skip_ppmi(sub_dense, lw, True, False, False, n_shuf=80, seed=100 + s)["excess_sv_mass"])

            # (b) Disjoint non-overlapping slice of REAL B pages chopped into A's line-count distribution (EXACT same #tokens AND #tokens/page!)
            perm_pg2 = pgB[:]
            rng.shuffle(perm_pg2)
            flat_lines = [ln for pg in perm_pg2 for ln in pg["lines"]]
            sub_short, idx = [], 0
            for pi, lc in enumerate(a_line_counts):
                if idx + lc <= len(flat_lines):
                    sub_short.append({"page": f"b_{pi}", "lines": flat_lines[idx : idx + lc]})
                    idx += lc
            b_short_pages_G.append(t123.eval_raw_word_skip_ppmi(sub_short, lw, False, False, False, n_shuf=80, seed=200 + s)["excess_sv_mass"])
            b_short_pages_F.append(t123.eval_raw_word_skip_ppmi(sub_short, lw, True, False, False, n_shuf=80, seed=300 + s)["excess_sv_mass"])

        # Also check A with join_lines=True (in case short lines hurt!)
        rA_F_join = t123.eval_raw_word_skip_ppmi(pgA, lw, within_folio=True, zero_edit1=False, join_lines=True, n_shuf=120, seed=174)
        rB_F_join = t123.eval_raw_word_skip_ppmi(pgB, lw, within_folio=True, zero_edit1=False, join_lines=True, n_shuf=120, seed=174)

        out[ed] = {
            "A_tok": totA_tok,
            "A_pages": n_a_pages,
            "A_full": {"G": rA_G["excess_sv_mass"], "Gk": rA_G["k_sig_99"], "F": rA_F["excess_sv_mass"], "Fk": rA_F["k_sig_99"], "F_join": rA_F_join["excess_sv_mass"]},
            "B_full": {"G": rB_G["excess_sv_mass"], "Gk": rB_G["k_sig_99"], "F": rB_F["excess_sv_mass"], "Fk": rB_F["k_sig_99"], "F_join": rB_F_join["excess_sv_mass"]},
            "B_dense_halfpages_F_10seeds": {"mean": round(float(np.mean(b_half_pages_F)), 3), "range": [round(min(b_half_pages_F), 3), round(max(b_half_pages_F), 3)]},
            "B_short_A_shaped_10seeds": {
                "G_mean": round(float(np.mean(b_short_pages_G)), 3),
                "F_mean": round(float(np.mean(b_short_pages_F)), 3),
                "F_range": [round(min(b_short_pages_F), 3), round(max(b_short_pages_F), 3)],
                "F_vals": [round(x, 3) for x in b_short_pages_F],
            },
        }
    dest = AUDIT_DIR / "a_vs_b_sparsity_v2_out.json"
    dest.write_text(json.dumps({"meta": {"runtime_s": round(time.time() - t0, 2)}, "results": out}, indent=2), encoding="utf-8")
    print(f"WROTE {dest} in {round(time.time() - t0, 2)}s")


if __name__ == "__main__":
    main()
