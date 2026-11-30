"""Independent checks of the released evidence using only Python's standard library."""
import csv
import itertools
import unittest
from collections import Counter
from math import comb
from pathlib import Path
from statistics import mean, median

from run import bounds, sampling

ROOT = Path(__file__).resolve().parent


def rows(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class AuditTests(unittest.TestCase):
    def test_bounds_are_tight(self):
        for n in range(1, 8):
            seen = {}
            for assignment in itertools.product(range(4), repeat=n):
                cell = Counter(assignment)
                a, b = cell[1]+cell[3], cell[2]+cell[3]
                seen.setdefault((a, b), set()).add(cell[1])
            for (a, b), losses in seen.items():
                lo, hi = bounds(n,a,b)
                self.assertEqual(losses, set(range(lo,hi+1)))

    def test_sampling_against_enumeration(self):
        # Enumerate labelled samples, compare their tail probabilities via
        # direct combination counts, without calling the distribution helper.
        for n, cap, m in [(8,1,4),(9,2,6),(10,1,8)]:
            possible = list(itertools.combinations(range(n),m))
            hists = [Counter(sum(i<lost for i in s) for s in possible) for lost in range(n+1)]
            total = comb(n,m)
            for lost, hist in enumerate(hists):
                accept = reject = 0
                for x, cnt in hist.items():
                    if 20*sum(v for j,v in hists[cap+1].items() if j<=x) <= total:
                        accept += cnt
                    if 20*sum(v for j,v in hists[cap].items() if j>=x) <= total:
                        reject += cnt
                a,b = sampling(n,lost,m,cap)
                self.assertAlmostEqual(a, accept/total)
                self.assertAlmostEqual(b, reject/total)

    def test_released_pairs(self):
        panel = rows("outcomes.csv")
        sources = rows("sources.csv")
        self.assertEqual(len(panel),500)
        self.assertEqual(len({r["task_key"] for r in panel}),500)
        self.assertEqual(len({r["project"] for r in panel}),12)
        self.assertEqual(len(sources),51)
        for s in sources:
            self.assertEqual(sum(int(r[s["submission"]]) for r in panel),int(s["resolved"]))
        all_pairs = rows("results.csv")
        primary = [r for r in all_pairs if int(r["net_gain"])>=25]
        self.assertEqual((len(all_pairs),len(primary)), (1028,872))
        for r in primary:
            old,new=r["earlier"],r["later"]
            cells=Counter((p[old],p[new]) for p in panel)
            self.assertEqual((int(r["old_only"]),int(r["new_only"]),int(r["retained"])),
                             (cells["1","0"],cells["0","1"],cells["1","1"]))
            self.assertLessEqual(int(r["project_lo"]),cells["1","0"])
            self.assertLessEqual(cells["1","0"],int(r["project_hi"]))
        self.assertEqual(sum(r["truth"]=="exceeded" for r in primary),622)
        self.assertEqual(sum(r["project_decision"]=="open" for r in primary),872)
        self.assertEqual(median(int(r["old_only"]) for r in primary),21)

    def test_audit_table(self):
        data=rows("audit.csv")
        expected={16:(20.14,0.24,79.62),32:(34.94,0.48,64.58),64:(55.80,0.38,43.82)}
        for budget,target in expected.items():
            cases=[r for r in data if int(r["budget"])==budget]
            self.assertEqual(len(cases),872)
            correct=[]
            wrong=[]
            open_rates=[]
            for r in cases:
                accept,exceed,inconclusive=map(float,(r["p_retain"],r["p_exceed"],r["p_inconclusive"]))
                self.assertAlmostEqual(accept+exceed+inconclusive,1)
                correct.append(accept if r["truth"]=="retained" else exceed)
                wrong.append(exceed if r["truth"]=="retained" else accept)
                open_rates.append(inconclusive)
            self.assertLessEqual(max(wrong),.05+1e-10)
            for series,wanted in zip((correct,wrong,open_rates),target):
                self.assertAlmostEqual(100*mean(series),wanted,delta=.01)

    def test_sensitivity(self):
        panel = rows("outcomes.csv")
        source = {s["submission"]: int(s["no_generation"]) for s in rows("sources.csv")}
        primary = [r for r in rows("results.csv") if int(r["net_gain"]) >= 25]
        for percent, exceeded, certain in [(5,817,26),(10,622,0),(20,154,0)]:
            self.assertEqual(sum(100*int(r["old_only"]) > percent*int(r["old_resolved"]) for r in primary), exceeded)
            self.assertEqual(sum(100*int(r["project_lo"]) > percent*int(r["old_resolved"]) for r in primary), certain)
        full = [r for r in primary if source[r["earlier"]] == source[r["later"]] == 0]
        dated = [r for r in primary if r["earlier"][:8] >= "20240813"]
        for group, count, exceeded in [(full,42,22),(dated,466,323)]:
            self.assertEqual((len(group),sum(r["truth"]=="exceeded" for r in group)),(count,exceeded))
        non_django = [p for p in panel if p["project"] != "django/django"]
        failures = 0
        for r in primary:
            old, new = r["earlier"], r["later"]
            base = [p for p in non_django if p[old] == "1"]
            failures += sum(p[new] == "0" for p in base) > len(base)//10
        self.assertEqual(failures,645)


if __name__ == "__main__":
    unittest.main(verbosity=2)
