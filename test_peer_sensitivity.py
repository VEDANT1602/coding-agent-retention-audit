"""Check exclusions and independent margins of the published sensitivity tables."""
import unittest
from collections import Counter, defaultdict
from statistics import mean

from compare import read
from peer_sensitivity import peer_designs, ranks


class PeerSensitivityTests(unittest.TestCase):
    def test_excluded_relatives_and_dates(self):
        metadata = {r["submission"]: r for r in read("peer_metadata.csv")}
        for r in read("peer_results.csv"):
            a, b, design = r["earlier"], r["later"], r["design"]
            for k in (a, b):
                self.assertIn(k, metadata)
            pools = dict(peer_designs(a, b, metadata))
            peers = pools[design]
            self.assertEqual(len(peers), int(r["peers"]))
            self.assertFalse({a, b}.intersection(peers))
            if design == "strictly_earlier":
                self.assertTrue(all(k[:8] < a[:8] for k in peers))
            if design == "different_system_family":
                self.assertTrue({metadata[a]["system_family"], metadata[b]["system_family"]}.isdisjoint(
                    metadata[k]["system_family"] for k in peers))
            if design.startswith("different_") and design != "different_system_family":
                field = "model_providers" if design.endswith("provider") else "archive_agent_org"
                parents = set(metadata[a][field].split("|")) | set(metadata[b][field].split("|"))
                self.assertTrue(all(metadata[k][field] and parents.isdisjoint(metadata[k][field].split("|")) for k in peers))

    def test_preserved_denominators_and_expected_counts(self):
        metadata = {r["submission"]: r for r in read("peer_metadata.csv")}
        panel = read("outcomes.csv")
        comparisons = read("peer_results.csv")
        by_design = defaultdict(list)
        for r in comparisons:
            by_design[r["design"]].append(r)
            sampled = r["matched_size_random_expected"]
            if r["design"].startswith("known_"):
                self.assertEqual(sampled, "")
            else:
                self.assertGreaterEqual(float(sampled), 0)
                self.assertLessEqual(float(sampled), int(r["earlier_passes"]))
                if int(r["peers"]) == 49:
                    self.assertAlmostEqual(float(sampled), float(r["original_expected"]), places=8)
        for r in read("peer_summary.csv"):
            group = by_design[r["design"]]
            self.assertEqual(int(r["pairs"]), len(group))
            self.assertEqual(sum(int(r[k]) for k in ("below", "inside", "above")), len(group))
            self.assertEqual(sum(int(r["original_" + k]) for k in ("below", "inside", "above")), len(group))
            for q in (group[0], group[-1]):
                old, new = q["earlier"], q["later"]
                peers = dict(peer_designs(old, new, metadata))[q["design"]]
                cells = defaultdict(list)
                for issue in panel:
                    k = sum(int(issue[p]) for p in peers)
                    cells[(10*k)//(len(peers)+1)].append((int(issue[old]), int(issue[new])))
                expectation = sum(sum(a for a, _ in x) * mean(1-b for _, b in x) for x in cells.values())
                self.assertAlmostEqual(expectation, float(q["expected_losses"]), places=8)
        self.assertEqual(len(by_design["different_system_family"]), 872)
        for scope in ("agent_org", "model_provider"):
            known = {(r["earlier"], r["later"]) for r in by_design["known_" + scope]}
            different = {(r["earlier"], r["later"]) for r in by_design["different_" + scope]}
            self.assertEqual(known, different)

    def test_loss_shares_ranks_and_discrete_tails(self):
        bands = read("loss_shares.csv")
        self.assertEqual(sum(int(r["lost"]) for r in bands), 17952)
        self.assertAlmostEqual(sum(float(r["share_of_all_losses_pct"]) for r in bands), 100)
        self.assertEqual(sum(int(r["lost"]) for r in bands[:2]), 4227)
        self.assertEqual(ranks([4, 1, 4, 8]), [2.5, 1, 2.5, 4])
        tails = read("conditional_ranges.csv")
        self.assertTrue(all(0 <= float(r[k]) <= .025 for r in tails for k in ("mass_below", "mass_above")))


if __name__ == "__main__":
    unittest.main(verbosity=2)
