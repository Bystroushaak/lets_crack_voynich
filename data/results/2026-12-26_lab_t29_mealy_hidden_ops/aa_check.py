"""
Do doubled words (AA) and returns (ABA) obey the visible two-state seam the blind fit finds in B?
"""

import machine as m
import harness


def main() -> None:
    for rd in ("zl", "it"):
        pages = m.b_pages(rd)
        words = [[list(l.words) for p in f for l in p] for f in harness.load_b(rd).values()]
        fit = m.Fit(pages)
        k, (t,), s = m.fit_one(fit, 1)
        st = lambda w: s[fit.pi.get(m.pe(w)[0], fit.np_ - 1)]
        go = lambda w: t[fit.ei.get(m.pe(w)[1], fit.ne - 1)]
        rows = {"all bigrams": [0, 0], "AA": [0, 0], "ABA, a->b": [0, 0], "ABA, b->a": [0, 0]}
        for page in words:
            for ln in page:
                for i in range(len(ln) - 1):
                    a, b = ln[i], ln[i + 1]
                    hit = int(go(a) == st(b))
                    rows["all bigrams"][0] += hit
                    rows["all bigrams"][1] += 1
                    if a == b:
                        rows["AA"][0] += hit
                        rows["AA"][1] += 1
                    if i + 2 < len(ln) and ln[i + 2] == a and b != a:
                        rows["ABA, a->b"][0] += hit
                        rows["ABA, a->b"][1] += 1
                        hit2 = int(go(b) == st(a))
                        rows["ABA, b->a"][0] += hit2
                        rows["ABA, b->a"][1] += 1
        print(f"{rd}: kappa {k:.3f}")
        for name, (h, n) in rows.items():
            print(f"  {name:12} {h:5}/{n:5} = {h / n:.3f} obey the seam")


if __name__ == "__main__":
    main()
