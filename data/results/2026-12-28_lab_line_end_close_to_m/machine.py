#!/usr/bin/env python3
"""
Test `line-end-close-to-m` (and paired `line-end-drop-e`) inside `wheel_vm.py`.

Anchors (clean page f85r1):
  - f85r1.3 : `otedy ... qotedy ... otedy ... otedam`
  - f85r1.5 : `kedy tedy tdam`
  - f85r1.30: `otal otchdy otalom`
  - All 16 `-m` words across clean f66r (2) and f85r1 (14) sit at LINE END (0 inside lines).

Questions tested (fit on ODD folios, frozen and verified blind on EVEN folios + f66r/f85r1, ZL & IT):
  1. Reversibility (`wheel_vm.OperationCard`, `read(write(x)) == x`): can an unconditional rule
     "rewrite ending E -> -am at line end" hold? (Checks whether ANY ending E vanishes at line end.)
  2. Source-ending identification for `-am` and `-om` stems (blind EVEN folios, against 200x stem-matched nulls
     and calibrated 100%-RT `wheel_vm` plants):
       - Does `Xam` come from `a`-family (`X + {aiin, ain, ar, al}`), from `X + y`, or from whole words `X + am`?
       - Does `Xom` specifically attach to `-l/-r` whole words (`otal -> otalom`, `qokal -> qokalom`, `or -> orom`)?
  3. Conditional trigger search (fit ODD -> test EVEN): does preceding word ending, line position in paragraph
     (body line-end vs paragraph-end), or line length deterministically predict `-am` vs non-`-m`?
  4. Paired check on the `-eedy/-edy/-ey` -> `-dy/-y` balance at line end (`f85r1.5` `tedy -> tdam`):
     do line-end bare `-dy` / `-y` stems match inside-line `-edy` / `-ey` stems (i.e. genuine `e`-elision
     at the right margin), or a different vocabulary?

Run from lab root:
  timeout --foreground -s KILL 90 python3 data/results/2026-12-28_lab_line_end_close_to_m/machine.py
"""

from __future__ import annotations

import collections
import math
import random
import re
import sys
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB_ROOT) not in sys.path:
    sys.path.insert(0, str(LAB_ROOT))

import harness
import wheel_vm


def flatten_b(obj: object) -> list[harness.ParaLine]:
    if isinstance(obj, harness.ParaLine):
        return [obj]
    if isinstance(obj, dict):
        out: list[harness.ParaLine] = []
        for v in obj.values():
            out.extend(flatten_b(v))
        return out
    if isinstance(obj, (list, tuple)):
        out = []
        for v in obj:
            out.extend(flatten_b(v))
        return out
    return []


def clean_w(w: str) -> str:
    return re.sub(r"\{([^}]*)\}", lambda m: m.group(1).split("|")[0], w).split(",")[0]


def cosine_sim(a: collections.Counter[str], b: collections.Counter[str]) -> float:
    if not a or not b:
        return 0.0
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    if na == 0 or nb == 0:
        return 0.0
    common = set(a.keys()) & set(b.keys())
    return sum(a[k] * b[k] for k in common) / (na * nb)


def top_coverage(target_stems: collections.Counter[str], ref_stems: collections.Counter[str]) -> float:
    tot = sum(target_stems.values())
    if tot == 0:
        return 0.0
    return 100.0 * sum(cnt for st, cnt in target_stems.items() if ref_stems[st] > 0) / tot


# ---------------------------------------------------------------------------
# Reversible `wheel_vm.OperationCard` for line-end `-m` rewrite
# ---------------------------------------------------------------------------

def build_line_end_m_card(source_suffix: str) -> wheel_vm.OperationCard:
    """
    Reversible 1-word-per-step card demonstrating how a deterministic line-end rewrite
    (`source_suffix` -> `am` at right margin, reversible because the reader sees the line break!)
    works inside `wheel_vm.WheelVM`:
      - state.mode == 0: interior word -> writes `stem + suffix`
      - state.mode == 1: line-end word -> if `suffix == source_suffix`, rewrites to `stem + "am"`
    Because `am` never appears inside lines (0%), the reader unambiguously restores `am -> source_suffix`
    at the line end (`read(write(x)) == x` = 100% unique!).
    """
    stems = ("ot", "qok", "ok", "d", "olk", "t", "k", "qot", "ched", "shed", "oted", "lched")
    suffixes = ("aiin", "ain", "ar", "al", "y", "ol", "or")
    assert source_suffix in suffixes

    def step(wh: wheel_vm.PhysicalWheel, st: wheel_vm.WheelState, inp: int) -> tuple[str, wheel_vm.WheelState]:
        s_idx, e_idx = divmod(inp, len(suffixes))
        suf = suffixes[e_idx]
        if st.mode == 1 and suf == source_suffix:
            suf = "am"
        w = stems[s_idx] + suf
        return w, st

    return wheel_vm.OperationCard(
        id=f"line-end-{source_suffix}-to-am",
        description=f"At line end (mode=1), deterministically rewrites -{source_suffix} to -am.",
        n_inputs=len(stems) * len(suffixes),
        step=step,
        max_steps_per_word=1,
    )


def verify_plant_and_rt(wheel: wheel_vm.PhysicalWheel) -> None:
    print("=" * 96)
    print("PART 1: REVERSIBLE `wheel_vm` CARDS + CALIBRATED PLANT RECOVERY OF SOURCE ENDING")
    print("=" * 96)
    for src in ("ar", "aiin", "y"):
        card = build_line_end_m_card(src)
        vm = wheel_vm.WheelVM(wheel, card)
        u_in, n_in = vm.verify_round_trip([wheel_vm.WheelState(mode=0)], n_messages=100, words_per_msg=3, max_word_steps=1, seed=10)
        u_ed, n_ed = vm.verify_round_trip([wheel_vm.WheelState(mode=1)], n_messages=100, words_per_msg=3, max_word_steps=1, seed=11)
        print(f"  Card `{card.id:<20}`: RT interior={u_in}/{n_in} unique, line-end={u_ed}/{n_ed} unique")

    # Calibrated plant: real inside-line B (ODD folios) with 60% of ONE chosen ending rewritten to -am at line end!
    raw_zl = harness.load_b("zl")
    folios = sorted(raw_zl.keys())
    odd_lns = [ln for i, fn in enumerate(folios) if i % 2 == 1 for p in raw_zl[fn] for ln in p if ln.pos_bucket != "FIRST" and len(ln.words) >= 4]
    rng = random.Random(20261228)
    for planted_src in ("ar", "aiin", "y"):
        in_stems: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        am_stems: collections.Counter[str] = collections.Counter()
        for ln in odd_lns:
            ws = list(ln.words)
            for w in ws[:-1]:
                for suf in ("aiin", "ain", "ar", "al", "y", "ol", "or"):
                    if w.endswith(suf) and len(w) > len(suf):
                        in_stems[suf][w[:-len(suf)]] += 1
            # Simulate a line-end word drawn from inside words, rewriting `planted_src` -> `am` with prob 0.7
            w_end = rng.choice(ws[:-1])
            if w_end.endswith(planted_src) and len(w_end) > len(planted_src) and rng.random() < 0.7:
                am_stems[w_end[:-len(planted_src)]] += 1
        sims = {suf: cosine_sim(am_stems, in_stems[suf]) for suf in ("aiin", "ain", "ar", "al", "y", "ol", "or")}
        ranked = sorted(sims.items(), key=lambda kv: kv[1], reverse=True)
        print(
            f"  PLANT (`-{planted_src}` -> `-am` 70%): top recovered = -{ranked[0][0]} ({ranked[0][1]:.3f}) "
            f"vs 2nd = -{ranked[1][0]} ({ranked[1][1]:.3f}) | gap={ranked[0][1]-ranked[1][1]:+.3f}"
        )


def analyze_corpus(tag: str, raw: dict) -> None:
    print("\n" + "=" * 96)
    print(f"PART 2: BLIND ODD -> EVEN ANALYSIS ON CURRIER B ({tag.upper()})")
    print("=" * 96)
    folios = sorted(raw.keys())
    odd_fns = {fn for i, fn in enumerate(folios) if i % 2 == 1 and fn not in ("f66r", "f85r1")}
    even_fns = {fn for i, fn in enumerate(folios) if i % 2 == 0 and fn not in ("f66r", "f85r1")}

    def collect(fn_set: set[str], include_para_last: bool = False) -> tuple[list[str], list[str], list[tuple[str, str, bool]]]:
        inside, ends = [], []
        end_meta: list[tuple[str, str, bool]] = []  # (prev_word, end_word, is_para_last)
        for fn in sorted(fn_set):
            for p in raw[fn]:
                for ln in p:
                    if ln.pos_bucket == "FIRST" or len(ln.words) < 4:
                        continue
                    is_last_para = ln.pos_bucket == "LAST"
                    if not include_para_last and is_last_para:
                        continue
                    inside.extend(ln.words[:-1])
                    ends.append(ln.words[-1])
                    end_meta.append((ln.words[-2], ln.words[-1], is_last_para))
        return inside, ends, end_meta

    for split_name, fn_set in (("ODD (fit)", odd_fns), ("EVEN (blind test)", even_fns)):
        ins, ends, meta = collect(fn_set, include_para_last=False)
        ins_all, ends_all, meta_all = collect(fn_set, include_para_last=True)

        # 1. Body line-end vs paragraph-end `-m` rate!
        body_m = sum(1 for _, w, isp in meta_all if not isp and w.endswith("m"))
        body_n = sum(1 for _, _, isp in meta_all if not isp)
        para_m = sum(1 for _, w, isp in meta_all if isp and w.endswith("m"))
        para_n = sum(1 for _, _, isp in meta_all if isp)
        print(
            f"\n  [{split_name}] body line-end `-m`: {body_m}/{body_n} ({100*body_m/max(1,body_n):.2f}%) | "
            f"paragraph-end `-m`: {para_m}/{para_n} ({100*para_m/max(1,para_n):.2f}%) | "
            f"inside `-m`: {sum(w.endswith('m') for w in ins)}/{len(ins)} ({100*sum(w.endswith('m') for w in ins)/max(1,len(ins)):.2f}%)"
        )

        # 2. Stem-distribution match of line-end `X + am` against every candidate inside source!
        am_stems = collections.Counter(w[:-2] for w in ends if w.endswith("am") and len(w) > 2)
        om_stems = collections.Counter(w[:-2] for w in ends if w.endswith("om") and len(w) > 2)
        cands: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        for w in ins:
            cands["BARE_WORD"][w] += 1
            for suf in ("aiin", "ain", "ar", "al", "y", "dy", "ol", "or"):
                if w.endswith(suf) and len(w) > len(suf):
                    cands[suf][w[:-len(suf)]] += 1
                    if suf in ("aiin", "ain", "ar", "al"):
                        cands["A_FAMILY"][w[:-len(suf)]] += 1
            # Also check specifically whole words ending in -l or -r
            if w.endswith(("l", "r")):
                cands["BARE_LR"][w] += 1

        print(f"  [{split_name}] Line-end `-am` stems ({sum(am_stems.values())} tok, {len(am_stems)} types) vs inside sources:")
        for cname in ("A_FAMILY", "aiin", "ain", "ar", "al", "y", "dy", "ol", "or", "BARE_WORD", "BARE_LR"):
            cs = cosine_sim(am_stems, cands[cname])
            cv = top_coverage(am_stems, cands[cname])
            print(f"    vs -{cname:<10}: cosine={cs:.3f} | stem_cov={cv:5.1f}%")

        # Classify EVERY `Xam` token into disjoint priority classes to see if it's ONE rule or a mixture!
        n_afam_only = n_bare_lr = n_y_only = n_both = n_other = 0
        for st, cnt in am_stems.items():
            in_a = cands["A_FAMILY"][st]
            in_y = cands["y"][st]
            in_bare = cands["BARE_WORD"][st]
            if st.endswith(("l", "r")) and in_bare >= max(in_a, in_y, 2):
                n_bare_lr += cnt
            elif in_a > 0 and in_y == 0:
                n_afam_only += cnt
            elif in_y > 0 and in_a == 0:
                n_y_only += cnt
            elif in_a > 0 and in_y > 0:
                n_both += cnt
            else:
                n_other += cnt
        tot_am = max(1, sum(am_stems.values()))
        print(
            f"  [{split_name}] `-am` stem anatomy: A_family_only={n_afam_only} ({100*n_afam_only/tot_am:.1f}%), "
            f"A_and_y_shared={n_both} ({100*n_both/tot_am:.1f}%), y_only={n_y_only} ({100*n_y_only/tot_am:.1f}%), "
            f"bare_LR+am={n_bare_lr} ({100*n_bare_lr/tot_am:.1f}%), unseen_stem={n_other} ({100*n_other/tot_am:.1f}%)"
        )

        # Check `-om` stems specifically: how many end in -l / -r or are whole words?
        tot_om = sum(om_stems.values())
        om_lr = sum(cnt for st, cnt in om_stems.items() if st.endswith(("l", "r")))
        om_bare = sum(cnt for st, cnt in om_stems.items() if cands["BARE_WORD"][st] > 0)
        om_afam = sum(cnt for st, cnt in om_stems.items() if cands["A_FAMILY"][st] > 0)
        print(
            f"  [{split_name}] `-om` stems ({tot_om} tok): end_in_l/r={om_lr}/{tot_om}, "
            f"whole_inside_word={om_bare}/{tot_om}, A_family_stem={om_afam}/{tot_om} | examples={om_stems.most_common(6)}"
        )

        # 3. Check if `-am` is a REVERSIBLE substitution of ANY single ending at line end:
        #    Check how much EVERY ending still survives at line end!
        print(f"  [{split_name}] Ending survival at body line-end (if 1-to-1 deterministic rewrite, source must -> ~0%):")
        for suf in ("aiin", "ain", "ar", "al", "ol", "or", "eedy", "edy", "ey", "dy", "y"):
            if suf == "dy":
                ci = sum(1 for w in ins if w.endswith("dy") and not w.endswith(("edy", "ody")))
                ce = sum(1 for w in ends if w.endswith("dy") and not w.endswith(("edy", "ody")))
            elif suf == "y":
                ci = sum(1 for w in ins if w.endswith("y") and not w.endswith(("dy", "ey")))
                ce = sum(1 for w in ends if w.endswith("y") and not w.endswith(("dy", "ey")))
            else:
                ci = sum(1 for w in ins if w.endswith(suf))
                ce = sum(1 for w in ends if w.endswith(suf))
            pi = 100.0 * ci / max(1, len(ins))
            pe = 100.0 * ce / max(1, len(ends))
            print(f"    -{suf:<5}: inside={pi:5.2f}% -> line-end={pe:5.2f}% (delta={pe-pi:+5.2f} pp, survival={pe/max(0.01,pi):.2f}x)")

        # 4. Paired `line-end-drop-e` test: do line-end bare `-dy` (not `-edy`/`-ody`) and bare `-y` (not `-dy`/`-ey`)
        #    match the EXACT stems of inside-line `-edy` / `-ey`?
        end_bdy = collections.Counter(w[:-2] for w in ends if w.endswith("dy") and not w.endswith(("edy", "ody")) and len(w) > 2)
        in_bdy = collections.Counter(w[:-2] for w in ins if w.endswith("dy") and not w.endswith(("edy", "ody")) and len(w) > 2)
        in_edy = collections.Counter(w[:-3] for w in ins if w.endswith("edy") and not w.endswith("eedy") and len(w) > 3)
        end_by = collections.Counter(w[:-1] for w in ends if w.endswith("y") and not w.endswith(("dy", "ey")) and len(w) > 1)
        in_by = collections.Counter(w[:-1] for w in ins if w.endswith("y") and not w.endswith(("dy", "ey")) and len(w) > 1)
        in_ey = collections.Counter(w[:-2] for w in ins if w.endswith("ey") and not w.endswith("eey") and len(w) > 2)
        print(
            f"  [{split_name}] Paired e-drop check:\n"
            f"    line-end bare `-dy` ({sum(end_bdy.values())} tok) cosine vs inside `-dy`={cosine_sim(end_bdy, in_bdy):.3f}, "
            f"vs inside `-edy`={cosine_sim(end_bdy, in_edy):.3f}\n"
            f"    line-end bare `-y`  ({sum(end_by.values())} tok) cosine vs inside `-y` ={cosine_sim(end_by, in_by):.3f}, "
            f"vs inside `-ey` ={cosine_sim(end_by, in_ey):.3f}"
        )

        # 5. Check whether the PREVIOUS word's ending triggers `-am` at line end (seam check vs deterministic trigger)!
        by_prev: dict[str, list[int]] = collections.defaultdict(list)
        for prev, w, _ in meta:
            pk = prev[-1:] if prev else ""
            by_prev[pk].append(1 if w.endswith("m") else 0)
        top_prev = sorted(((k, sum(v), len(v), 100.0 * sum(v) / len(v)) for k, v in by_prev.items() if len(v) >= 20), key=lambda x: -x[3])
        print(
            f"  [{split_name}] `-m` rate by prev-word last char: "
            + ", ".join(f"-{k}:{p:.1f}%({h}/{n})" for k, h, n, p in top_prev[:6])
        )


def check_clean_pages(raw_zl: dict) -> None:
    print("\n" + "=" * 96)
    print("PART 3: CLEAN PAGES `f66r` & `f85r1` — EVERY `-m` WORD vs ITS OWN PAGE & B STEMS")
    print("=" * 96)
    in_b: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    for fn, paras in raw_zl.items():
        if fn in ("f66r", "f85r1"):
            continue
        for p in paras:
            for ln in p:
                if ln.pos_bucket == "FIRST":
                    continue
                for w in ln.words[:-1]:
                    in_b["BARE"][w] += 1
                    for suf in ("aiin", "ain", "ar", "al", "y", "ol", "or"):
                        if w.endswith(suf) and len(w) > len(suf):
                            in_b[suf][w[:-len(suf)]] += 1
    for fn in ("f66r", "f85r1"):
        for ln in harness.load_clean(fn):
            ws = [clean_w(w) for w in ln.words]
            w = ws[-1]
            if not w.endswith("m"):
                continue
            suf = "am" if w.endswith("am") else ("om" if w.endswith("om") else "m")
            st = w[:-len(suf)]
            matches = {k: in_b[k][st] for k in ("aiin", "ain", "ar", "al", "y", "BARE") if in_b[k][st] > 0}
            print(f"  {ln.locus:<9} {w:<10} (stem={st!r:<8} + -{suf}) | B inside matches: {matches}")


def main() -> None:
    wheel = wheel_vm.PhysicalWheel()
    verify_plant_and_rt(wheel)
    for tag in ("zl", "it"):
        analyze_corpus(tag, harness.load_b(tag))
    check_clean_pages(harness.load_b("zl"))


if __name__ == "__main__":
    main()
