"""
Post-review density-matched power controls for I635 (thread_sign_at_line).

Matches the EXACT per-line informative token count (n_info_l), joker count,
and OOV count of real f66r and f49v (remotefox reading) across all 40
(page, config, mode) cells and both SIGN_GROUP_12_34 diagnostics, evaluating
two matched plants per cell against 200x SIGN_SHUF and 200x SIGN_ANGLE_SHUF:
  1. PLANT_MATCHED_100: exact real (n_info_l, n_joker_l, n_zero_l) per line,
     with 100% of the n_info_l strictly informative tokens generated at the
     true sign-driven turn (exact real wheel-informative density + real OOV/joker share).
  2. PLANT_MATCHED_50: exact real (n_info_l, n_joker_l, n_zero_l) per line,
     with only 50% of the n_info_l informative tokens at the true turn and 50%
     drawn as random strictly informative noise tokens (sparse-signal stress test).
"""

import csv
import multiprocessing as mp
import os
import sys
import time
from collections import Counter

import numpy as np

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, OUT_DIR)

import thread_sign_at_line as base


def generate_density_matched_mat(
    real_info_per_line,
    places,
    shifts_tbl,
    mode,
    grouping,
    pool_info_masks,
    pool_info_probs,
    signal_frac,
    rng_seed,
):
    """
    Generate L_mat with the EXACT real per-line informative token count
    real_info_per_line[i] (and exact real joker/OOV counts outside L_mat).
    A fraction `signal_frac` of each line's informative tokens (Bernoulli draw,
    matching exact n_info_l total) is drawn from words active at the true turn;
    the remaining informative tokens are drawn from the unconstrained informative pool.
    """
    rng = np.random.default_rng(rng_seed)
    L = len(real_info_per_line)
    if grouping == "12|34":
        P, K = 1, base.G1
    else:
        P, K = base.G2, base.G2

    true_d_page = int(rng.integers(0, P))
    true_d_line0 = int(rng.integers(0, K))
    true_dir = int(rng.integers(0, 2))
    true_q_fixed = int(rng.integers(0, 4))

    mat = np.zeros((L, P, K), dtype=np.int16)
    n_pool = len(pool_info_probs)
    n_info_total = 0
    for i in range(L):
        n_inf = real_info_per_line[i]
        if n_inf == 0:
            continue
        n_info_total += n_inf
        q_use = true_q_fixed if mode == "FIXED_Q" else int(rng.integers(0, 4))
        sh = int(shifts_tbl[true_dir, places[i], q_use])
        target_k = (true_d_line0 + sh) % K
        active_idx = np.flatnonzero(pool_info_masks[:, true_d_page, target_k])
        assert len(active_idx) > 0
        probs_act = pool_info_probs[active_idx]
        probs_act = probs_act / probs_act.sum()

        if signal_frac >= 1.0:
            n_sig = n_inf
            n_noi = 0
        else:
            n_sig = int((rng.random(n_inf) < signal_frac).sum())
            n_noi = n_inf - n_sig

        if n_sig > 0:
            picks_s = rng.choice(active_idx, size=n_sig, replace=True, p=probs_act)
            mat[i] += pool_info_masks[picks_s].sum(axis=0, dtype=np.int16)
        if n_noi > 0:
            picks_n = rng.choice(n_pool, size=n_noi, replace=True, p=pool_info_probs)
            mat[i] += pool_info_masks[picks_n].sum(axis=0, dtype=np.int16)
    return mat, n_info_total


def main():
    t0 = time.time()
    theta_r2, sign_to_place = base.load_ring2_geometry()

    page_rf = {
        "f66r": base.load_f66r_page("remotefox", sign_to_place),
        "f49v": base.load_f49v_page("remotefox", sign_to_place),
    }
    pool_counts = {
        "B": base.build_language_word_counts("B"),
        "A": base.build_language_word_counts("A"),
    }

    unique_words = set()
    for rows in page_rf.values():
        for _, _, _, ws in rows:
            unique_words.update(ws)
    unique_words.update(pool_counts["B"].keys())
    unique_words.update(pool_counts["A"].keys())
    unique_words = sorted(unique_words)

    print(f"Building masks for {len(unique_words)} words across {base.N_WORKERS} workers...")
    chunk = max(1, (len(unique_words) + base.N_WORKERS * 4 - 1) // (base.N_WORKERS * 4))
    batches = [unique_words[i : i + chunk] for i in range(0, len(unique_words), chunk)]
    word_masks = {}
    ctx = mp.get_context("fork")
    with ctx.Pool(base.N_WORKERS) as pool:
        for res in pool.imap_unordered(base._worker_word_batch, batches):
            for w, mdict in res:
                word_masks[w] = mdict
    print(f"Masks built in {time.time() - t0:.1f}s.")

    shifts_1d = base.compute_shift_table(theta_r2, 1.0, base.G1)
    shifts_2d = base.compute_shift_table(theta_r2, base.STEP_2D, base.G2)

    out_rows = []
    print("\n=== DENSITY-MATCHED CONTROLS (EXACT REAL n_info / joker / OOV PER LINE) ===")
    for pname, lang in (("f66r", "B"), ("f49v", "A")):
        rf_mapped = [r for r in page_rf[pname] if r[2] is not None]
        skel_places = [r[2] for r in rf_mapped]

        for grouping, line_disc, assign_lbl in base.ALL_CONFIGS:
            sh_tbl = shifts_1d if grouping == "12|34" else shifts_2d
            full_cells = base.G1 if grouping == "12|34" else base.G2 * base.G2

            # Exact real per-line informative count (and verify exact real total)
            real_info_per_line = []
            real_zero = real_joker = real_tot = 0
            for r in rf_mapped:
                inf_l = 0
                for w_s in r[3]:
                    real_tot += 1
                    s_val = int(word_masks[w_s][grouping].sum())
                    if s_val == 0:
                        real_zero += 1
                    elif s_val == full_cells:
                        real_joker += 1
                    else:
                        inf_l += 1
                real_info_per_line.append(inf_l)
            real_n_info = sum(real_info_per_line)

            pool_ws = []
            pool_wts = []
            for w_s, cnt_val in pool_counts[lang].items():
                s_val = int(word_masks[w_s][grouping].sum())
                if 0 < s_val < full_cells:
                    pool_ws.append(w_s)
                    pool_wts.append(cnt_val)
            pool_masks = np.stack(
                [base.transform_mask_for_config(word_masks[w_s][grouping], grouping, line_disc) for w_s in pool_ws],
                axis=0,
            )
            pool_probs = np.array(pool_wts, dtype=np.float64)
            pool_probs /= pool_probs.sum()

            for mode in ("FIXED_Q", "ANY_Q"):
                for ctl_name, sig_frac in (("PLANT_MATCHED_100", 1.0), ("PLANT_MATCHED_50", 0.5)):
                    p_mat, p_n_info = generate_density_matched_mat(
                        real_info_per_line,
                        skel_places,
                        sh_tbl,
                        mode,
                        grouping,
                        pool_masks,
                        pool_probs,
                        sig_frac,
                        base.det_seed("dm_gen", ctl_name, pname, grouping, line_disc, mode),
                    )
                    assert p_n_info == real_n_info
                    obs, shuf_m, gt_shuf, ang_m, gt_ang = base.run_eval_with_nulls(
                        p_mat, skel_places, sh_tbl, mode, base.det_seed("dm_eval", ctl_name, pname, grouping, line_disc, mode)
                    )
                    passed = (gt_shuf >= 196) and (gt_ang >= 196)
                    out_rows.append(
                        {
                            "page": pname,
                            "grouping": grouping,
                            "line_disc": line_disc,
                            "assignment": assign_lbl,
                            "mode": mode,
                            "control": ctl_name,
                            "n_lines": len(skel_places),
                            "n_tot_real": real_tot,
                            "n_zero_real": real_zero,
                            "n_joker_real": real_joker,
                            "n_info_exact": p_n_info,
                            "obs_hits": obs,
                            "hit_pct": f"{100.0 * obs / p_n_info:.2f}",
                            "shuf_mean_pct": f"{100.0 * shuf_m / p_n_info:.2f}",
                            "gt_sign_shuf": f"{gt_shuf}/{base.N_NULL}",
                            "ang_mean_pct": f"{100.0 * ang_m / p_n_info:.2f}",
                            "gt_ang_shuf": f"{gt_ang}/{base.N_NULL}",
                            "passes_196": "yes" if passed else "no",
                        }
                    )
                    tag = "PASS" if passed else "FAIL"
                    print(
                        f"  {pname} {grouping:<6} {line_disc} {mode:<7} {ctl_name:<17} [{tag}] "
                        f"n_info={p_n_info:3d} hit={100.0*obs/p_n_info:5.2f}% "
                        f"SHUF:{gt_shuf:3d}/200 [{100.0*shuf_m/p_n_info:5.2f}%] "
                        f"ANG:{gt_ang:3d}/200 [{100.0*ang_m/p_n_info:5.2f}%]"
                    )

    with open(os.path.join(OUT_DIR, "sign_at_line_density_controls.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(out_rows)

    # Also density-matched SIGN_GROUP_12_34 controls on f66r & f49v
    print("\n=== DENSITY-MATCHED SIGN_GROUP_12_34 CONTROLS ===")
    for pname, lang in (("f66r", "B"), ("f49v", "A")):
        pool_ws = [w_s for w_s in pool_counts[lang] if 0 < int(word_masks[w_s]["12|34"].sum()) < base.G1]
        pool_masks = np.stack([word_masks[w_s]["12|34"][None, :] for w_s in pool_ws], axis=0)
        pool_probs = np.array([pool_counts[lang][w_s] for w_s in pool_ws], dtype=np.float64)
        pool_probs /= pool_probs.sum()

        rf_all = page_rf[pname]
        raw_signs = ["e" if r[1] == "c" else r[1] for r in rf_all]
        gc = Counter(raw_signs)
        real_inf_all = [
            sum(1 for w_s in r[3] if 0 < int(word_masks[w_s]["12|34"].sum()) < base.G1)
            for r in rf_all
        ]
        n_info_grp = sum(real_inf_all[i] for i in range(len(rf_all)) if gc[raw_signs[i]] >= 2)

        for ctl_name, sig_frac in (("PLANT_GROUP_MATCHED_100", 1.0), ("PLANT_GROUP_MATCHED_50", 0.5)):
            rng_p = np.random.default_rng(base.det_seed("dm_sg", ctl_name, pname))
            sign_delta = {s: int(rng_p.integers(0, base.G1)) for s in sorted(set(raw_signs))}
            p_mat = np.zeros((len(rf_all), 1, base.G1), dtype=np.int16)
            for i in range(len(rf_all)):
                n_inf = real_inf_all[i]
                if n_inf == 0:
                    continue
                d_t = sign_delta[raw_signs[i]]
                active = np.flatnonzero(pool_masks[:, 0, d_t])
                pr = pool_probs[active]
                pr = pr / pr.sum()
                n_sig = n_inf if sig_frac >= 1.0 else int((rng_p.random(n_inf) < sig_frac).sum())
                n_noi = n_inf - n_sig
                if n_sig > 0:
                    picks_s = rng_p.choice(active, size=n_sig, replace=True, p=pr)
                    p_mat[i] += pool_masks[picks_s].sum(axis=0, dtype=np.int16)
                if n_noi > 0:
                    picks_n = rng_p.choice(len(pool_probs), size=n_noi, replace=True, p=pool_probs)
                    p_mat[i] += pool_masks[picks_n].sum(axis=0, dtype=np.int16)
            obs_p, pm, gtp, obs_l, lm, gtl, ngl = base.run_sign_group_diag(
                p_mat, raw_signs, base.det_seed("dm_sg_eval", ctl_name, pname)
            )
            print(
                f"  {pname} {ctl_name:<23} (grp_lines={ngl}, n_info_exact={n_info_grp}): "
                f"pooled={100.0*obs_p/n_info_grp:.2f}% ({gtp}/200 vs {100.0*pm/n_info_grp:.2f}%) "
                f"lolo={100.0*obs_l/n_info_grp:.2f}% ({gtl}/200 vs {100.0*lm/n_info_grp:.2f}%)"
            )

    # Summary counts
    for pname in ("f66r", "f49v"):
        for ctl_name in ("PLANT_MATCHED_100", "PLANT_MATCHED_50"):
            sub = [r for r in out_rows if r["page"] == pname and r["control"] == ctl_name]
            n_pass = sum(r["passes_196"] == "yes" for r in sub)
            print(f"SUMMARY {pname} {ctl_name}: {n_pass}/{len(sub)} cells pass >= 196/200 on BOTH nulls")

    print(f"\nDONE in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
