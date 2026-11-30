"""Independent checks for threshold counts, case-mix controls, and repeated runs."""
from collections import Counter
from itertools import combinations, permutations, product
from statistics import mean, median
import unittest

from compare import expected_loss, read, repeat_loss_pct
from conditional import assignment_counts, central_range


class ComparisonTests(unittest.TestCase):
    def test_conditional_range_from_all_binary_assignments(self):
        earlier = [(1, 1, 0, 0, 0), (0, 1, 0), (1,)]
        later_totals = [3, 2, 0]
        cells = [(len(flags), sum(flags), quota) for flags, quota in zip(earlier, later_totals)]
        reference = Counter()
        placements = [list(combinations(range(len(flags)), quota))
                      for flags, quota in zip(earlier, later_totals)]
        for selected in product(*placements):
            lost = sum(value for flags, successes in zip(earlier, selected)
                       for index, value in enumerate(flags) if index not in successes)
            reference[lost] += 1
        self.assertEqual(assignment_counts(cells), reference)
        expanded = sorted(reference.elements())
        self.assertEqual(central_range(reference), (expanded[0], expanded[-1]))

    def test_reference_ranges_and_audit_list(self):
        intervals = read("conditional_ranges.csv")
        self.assertEqual(Counter(r["position"] for r in intervals),
                         {"inside": 786, "below": 65, "above": 21})
        a = next(r for r in intervals if r["earlier"].startswith("20240509_amazon")
                 and r["later"].startswith("20240721_amazon"))
        self.assertEqual((a["reference_low"], a["reference_high"], a["observed_losses"]), ("27", "38", "23"))
        lost = {r["task_key"] for r in read("outcomes.csv")
                if r[a["earlier"]] == "1" and r[a["later"]] == "0"}
        self.assertEqual({r["task_key"] for r in read("amazon_audit.csv")}, lost)

    def test_conditional_shuffle_by_enumeration(self):
        groups = [((1, 0, 1), (0, 1, 1)), ((0, 1), (1, 0))]
        samples = [set(permutations(b)) for _, b in groups]
        costs = [sum(sum(x and not y for x,y in zip(a,p))
                     for (a,_),p in zip(groups, drawn)) for drawn in product(*samples)]
        self.assertAlmostEqual(mean(costs), expected_loss([(len(a),sum(a),sum(b)) for a,b in groups]))

    def test_pass_rates_reconstruct_ordered_repeat_transitions(self):
        # Compute published-style pass@1 and pass@2 from five flags per issue.
        # Then count all 20 ordered transitions directly, conditioning on first success.
        issues = [(1,0,1,1,1), (0,0,0,1,1), (0,0,0,0,0), (1,1,1,1,1)]
        p1 = 100*mean(mean(row) for row in issues)
        p2 = 100*mean(mean(a or b for a,b in combinations(row,2)) for row in issues)
        ordered = [(a,b) for row in issues for a,b in permutations(row,2) if a]
        self.assertAlmostEqual(repeat_loss_pct(p1,p2),100*mean(1-b for a,b in ordered))

    def test_case_mix_direct_from_verdicts_for_amazon(self):
        panel=read("outcomes.csv")
        pair=next(r for r in read("case_mix.csv") if r["earlier"].startswith("20240509_amazon")
                  and r["later"].startswith("20240721_amazon"))
        a,b=pair["earlier"],pair["later"]
        labels=read("sources.csv")
        other=[r["submission"] for r in labels if r["submission"] not in {a,b}]
        sizes, old, new = Counter(),Counter(),Counter()
        for row in panel:
            band=sum(int(row[s]) for s in other)//5
            sizes[band]+=1
            old[band]+=int(row[a]);new[band]+=int(row[b])
        expected=sum(old[g]*(1-new[g]/sizes[g]) for g in sizes)
        self.assertAlmostEqual(expected,float(pair["five_counts_expected_losses"]),places=8)
        self.assertEqual(sum(int(r[a])*(1-int(r[b])) for r in panel),23)
        self.assertEqual(len(other),49)

    def test_threshold_grid_and_boundary(self):
        pairs=read("results.csv"); grid=read("thresholds.csv")
        top=max(int(r["net_gain"]) for r in pairs)
        self.assertEqual(len(grid),101*top)
        index={(int(r["min_net_gain"]),int(r["allowance_pct"])):r for r in grid}
        self.assertEqual(len(index),len(grid))
        for gain in (1,25,50,100,top):
            group=[r for r in pairs if int(r["net_gain"])>=gain]
            for allowance in (0,5,10,15,20,40,50,100):
                row=index[gain,allowance]
                self.assertEqual(len(group),int(row["pairs"]))
                for field,var,le in [("actual_excess","old_only",False),
                                     ("project_proves_excess","project_lo",False),
                                     ("project_proves_retention","project_hi",True)]:
                    count=0
                    for q in group:
                        cap=int(q["old_resolved"])*allowance//100
                        count += (int(q[var])<=cap) if le else (int(q[var])>cap)
                    self.assertEqual(int(row[field]),count)

    def test_released_summaries(self):
        control=read("case_mix.csv"); bands=read("difficulty_bands.csv")
        self.assertEqual(len(control),872)
        self.assertEqual(sum(int(r["lost"]) for r in bands),17952)
        self.assertEqual(sum(int(r["earlier_successes"]) for r in bands),123552)
        self.assertEqual(sum(int(r["observed_losses"])>float(r["five_counts_expected_losses"]) for r in control),372)
        rates=[float(r["loss_given_first_success_pct"]) for r in read("repeats.csv")]
        self.assertEqual(len(rates),21)
        self.assertEqual(sum(x>10 for x in rates),3)
        self.assertAlmostEqual(median(rates),4.63,delta=.005)


if __name__ == "__main__":
    unittest.main(verbosity=2)
