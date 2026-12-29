"""
Is R line heterogeneity? R on B's gallows cores against R after shuffling the words inside each line
(line vocabulary kept, order gone), 200 shuffles.
"""

import random

import machine as mc
import gallows_core as gc

ar = mc.ar
rng = random.Random(4)
for reading in ("zl", "it"):
    lines = [[gc.core(w) for w in ln] for ln in ar.b_lines(reading)]
    real, aa, aaa = mc.run_ratio(lines)
    nulls, aaas = [], []
    for _ in range(200):
        sh = []
        for ln in lines:
            ln = list(ln)
            rng.shuffle(ln)
            sh.append(ln)
        r, _, a3 = mc.run_ratio(sh)
        nulls.append(r)
        aaas.append(a3)
    nulls.sort()
    above = sum(x >= real for x in nulls)
    print(f"  B {reading} core: R {real:.2f} (AA {aa}, AAA {aaa}) | in-line shuffle R {sum(nulls) / 200:.2f} "
          f"[{nulls[10]:.2f}, {nulls[189]:.2f}], AAA {sum(aaas) / 200:.1f} | shuffles >= real: {above}/200", flush=True)
