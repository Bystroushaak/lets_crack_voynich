"""
Supplementary diagnostic inspection for I639 on drawn f57v (review items b, d, e):
- Type overlap between ok_prose_rest, ok_lbl_rest, and k_prose
- Top 10 most frequent holding types at Delta = 0 deg for k- and y- strings
  with their exact f57v item pairs and pair-coverage counts
- Width-adjusted excess profile ex_ty(Delta) for Delta in -10..+10 deg (1-deg step)
- Group D peak_ex_ty @ arg_ty and wins_peak_ex_ty across all 16 buckets
"""

import csv
import os
import sys
from collections import Counter

import numpy as np

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(OUT_DIR, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, OUT_DIR)

from box.wheel import envelope, thread
import thread_drawn_zero_vs_dealt as mod


def holding_compositions_at_zero(word):
    """
    Return unique 12|34 compositions of word that hold at Delta = 0 deg on drawn f57v.
    """
    vs = envelope.decompose_spellings((word,), rings=thread.RINGS)
    descs = []
    seen = set()
    item_sigs = set()
    for v in vs:
        for comp in thread.compositions(
            v,
            thread.PROTOTYPE_CUTS,
            rings=thread.RINGS,
            groupings=("12|34",),
            same=thread.CLEAN,
        ):
            reg = comp.region("12|34")
            if reg is not None and reg.holds((0.0,)):
                parts = []
                sig_parts = []
                for sp in comp.spots:
                    item_txt = sp.item
                    piece_txt = "".join(sp.letters)
                    parts.append(f"R{sp.ring}@{sp.place}:{item_txt}[{sp.cut}={piece_txt}]")
                    sig_parts.append(f"R{sp.ring}@{sp.place}:{item_txt}")
                desc = " + ".join(parts)
                if desc not in seen:
                    seen.add(desc)
                    descs.append(desc)
                item_sigs.add(tuple(sorted(sig_parts)))
    return descs, item_sigs


def main():
    zl = mod.build_corpus_counters("zl")
    it = mod.build_corpus_counters("it")

    need_cls = (
        "o_lbl_rest_ALL",
        "o_lbl_rest_H12",
        "o_prose_rest_H12",
        "ok_prose_rest",
        "ok_lbl_rest",
        "k_prose",
        "y_prose",
    )
    need_types = sorted(
        set().union(*(zl[k].keys() for k in need_cls), *(it[k].keys() for k in need_cls))
    )
    masks = mod.compute_all_masks_current_wheel(need_types)

    print("=== (b) TYPE OVERLAP: ok_prose_rest / ok_lbl_rest vs k_prose ===")
    for name, c in (("ZL", zl), ("IT", it)):
        ok_p = set(c["ok_prose_rest"])
        ok_l = set(c["ok_lbl_rest"])
        k_p = set(c["k_prose"])
        ok_p_inf = {w for w in ok_p if 0 < masks[w].sum() < 360}
        ok_l_inf = {w for w in ok_l if 0 < masks[w].sum() < 360}
        k_p_inf = {w for w in k_p if 0 < masks[w].sum() < 360}
        print(
            f"  {name} ALL : ok_prose={len(ok_p)}, k_prose={len(k_p)}, shared={len(ok_p & k_p)} "
            f"({100*len(ok_p & k_p)/len(k_p):.1f}% of k_prose, {100*len(ok_p & k_p)/len(ok_p):.1f}% of ok_prose); "
            f"ok_lbl={len(ok_l)}, ok_lbl&ok_prose={len(ok_l & ok_p)}, ok_lbl&k_prose={len(ok_l & k_p)}, "
            f"union(ok_p,ok_l)&k_p={len((ok_p | ok_l) & k_p)}"
        )
        print(
            f"  {name} INFO: ok_prose={len(ok_p_inf)}, k_prose={len(k_p_inf)}, shared={len(ok_p_inf & k_p_inf)} "
            f"({100*len(ok_p_inf & k_p_inf)/len(k_p_inf):.1f}% of k_prose, {100*len(ok_p_inf & k_p_inf)/len(ok_p_inf):.1f}% of ok_prose); "
            f"ok_lbl={len(ok_l_inf)}, ok_lbl&ok_prose={len(ok_l_inf & ok_p_inf)}, ok_lbl&k_prose={len(ok_l_inf & k_p_inf)}, "
            f"union(ok_p,ok_l)&k_p={len((ok_p_inf | ok_l_inf) & k_p_inf)}"
        )

    ex_path = os.path.join(OUT_DIR, "drawn_zero_examples.tsv")
    with open(ex_path, "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh, delimiter="\t")
        wr.writerow(["class", "rank", "string", "zl_tokens", "mask_width_deg", "compositions_at_0deg"])

        for cls in ("ok_prose_rest", "k_prose", "y_prose"):
            cnt = zl[cls]
            info_all = [w for w in cnt if 0 < masks[w].sum() < 360]
            info_hold0 = [(w, cnt[w]) for w in info_all if masks[w][0] == 1]
            info_hold0.sort(key=lambda x: (-x[1], x[0]))
            print(
                f"\n=== (d) TOP 10 HOLDING AT 0 DEG: {cls} "
                f"(ZL: {len(info_hold0)}/{len(info_all)} info types hold, "
                f"{sum(c for _, c in info_hold0)}/{sum(cnt[w] for w in info_all)} info tokens) ==="
            )
            spot_cov = Counter()
            all_sigs_per_word = {}
            for w, _ in info_hold0:
                descs, sigs = holding_compositions_at_zero(w)
                all_sigs_per_word[w] = (descs, sigs)
                for sig in sigs:
                    spot_cov[sig] += 1
            for rk, (w, fq) in enumerate(info_hold0[:10], 1):
                descs, _ = all_sigs_per_word[w]
                wdeg = int(masks[w].sum())
                joined = " | ".join(descs[:3])
                print(f"  {rk:2d}. {w:12s} (n={fq:4d}, w={wdeg:3d}d): {joined}")
                wr.writerow([cls, rk, w, fq, wdeg, " | ".join(descs)])

            print(f"  Item-pair coverage across ALL {len(info_hold0)} holding info types:")
            for sig, c_n in spot_cov.most_common(10):
                print(f"    {c_n:3d}/{len(info_hold0)} ({100*c_n/len(info_hold0):4.1f}%): {' + '.join(sig)}")

    degs = list(range(-10, 11))
    pw_path = os.path.join(OUT_DIR, "drawn_zero_peak_width.tsv")
    with open(pw_path, "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh, delimiter="\t")
        wr.writerow(["class", "corpus", "n_info_ty"] + [f"d{d:+d}" for d in degs])
        print("\n=== (e) PEAK WIDTH CURVE ex_ty(Delta) for Delta = -10..+10 deg ===")
        print("class_corpus".ljust(20) + " " + " ".join(f"{d:+5d}" for d in degs))
        for cls in need_cls:
            for name, c in (("ZL", zl), ("IT", it)):
                info = [w for w in c[cls] if 0 < masks[w].sum() < 360]
                m = np.stack([masks[w] for w in info], axis=0).astype(np.float64)
                raw = m.mean(axis=0) * 100.0
                ex = raw - raw.mean()
                vals = [ex[d % 360] for d in degs]
                label = f"{cls[:16]}_{name}"
                print(label.ljust(20) + " " + " ".join(f"{v:+5.1f}" for v in vals))
                wr.writerow([cls, name, len(info)] + [f"{v:.2f}" for v in vals])

    print("\n=== GROUP D ALL 16 BUCKETS: peak_ex_ty @ arg_ty & wins_peak_ex_ty (DM / DP / RR) ===")
    with open(os.path.join(OUT_DIR, "drawn_zero_prefixes.tsv"), encoding="utf-8") as fh:
        pref = list(csv.DictReader(fh, delimiter="\t"))
    for cls in dict.fromkeys(r["class"] for r in pref):
        parts = []
        for ds in ("ZL", "IT"):
            rows = {r["null"]: r for r in pref if r["class"] == cls and r["dataset"] == ds}
            dm, dp, rr = rows["DEALT_MATCHED"], rows["DEALT_POOLED_MATCHED"], rows["RING_ROT"]
            pk, ag = dm["peak_ex_ty"], dm["arg_ty"]
            wdm, wdp, wrr = dm["wins_peak_ex_ty"], dp["wins_peak_ex_ty"], rr["wins_peak_ex_ty"]
            parts.append(f"{ds}:{pk}@{ag}(DM:{wdm},DP:{wdp},RR:{wrr})")
        print(f"  {cls:20s} | " + " | ".join(parts))


if __name__ == "__main__":
    main()
