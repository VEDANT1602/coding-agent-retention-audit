"""Exact within-band reference ranges and an issue-level audit list."""
from collections import Counter, defaultdict
from itertools import accumulate
from math import comb

from compare import read
from run import ROOT, read_panel, write


AMAZON_MAY = "20240509_amazon-q-developer-agent-20240430-dev"
AMAZON_JULY = "20240721_amazon-q-developer-agent-20240719-dev"


def assignment_counts(cells):
    """Count equally likely later-success assignments for each total loss count."""
    counts = {0: 1}
    for n, earlier, later in cells:
        # Lose x earlier wins when later flags cover earlier-x of the earlier wins.
        minimum = max(0, earlier - later)
        maximum = min(earlier, n - later)
        band = {
            x: comb(earlier, earlier - x) * comb(n - earlier, later - earlier + x)
            for x in range(minimum, maximum + 1)
        }
        combined = defaultdict(int)
        for subtotal, ways in counts.items():
            for lost, band_ways in band.items():
                combined[subtotal + lost] += ways * band_ways
        counts = combined
    return counts


def central_range(counts):
    """Integer 2.5th and 97.5th percentiles, including their endpoints."""
    total = sum(counts.values())
    support = sorted(counts)
    cumulative = list(accumulate(counts[x] for x in support))
    return tuple(next(x for x, s in zip(support, cumulative) if 40 * s >= k * total)
                 for k in (1, 39))


def main():
    solutions, projects = read_panel()
    project = {issue: name for name, ids in projects.items() for issue in ids}
    total_wins = Counter(issue for ids in solutions.values() for issue in ids)
    intervals = []
    for pair in read("case_mix.csv"):
        earlier, later = pair["earlier"], pair["later"]
        old, new = solutions[earlier], solutions[later]
        cells = defaultdict(lambda: [0, 0, 0])
        for issue in project:
            a, b = int(issue in old), int(issue in new)
            peer_count = total_wins[issue] - a - b
            cell = cells[peer_count // 5]
            cell[0] += 1
            cell[1] += a
            cell[2] += b
        counts = assignment_counts(cells.values())
        denominator = sum(counts.values())
        mean = sum(k * v for k, v in counts.items()) / denominator
        assert abs(mean - float(pair["five_counts_expected_losses"])) < 1e-8
        lo, hi = central_range(counts)
        actual = len(old - new)
        location = "below" if actual < lo else "above" if actual > hi else "inside"
        intervals.append(dict(earlier=earlier, later=later, observed_losses=actual,
                              expected_losses=round(mean, 9), reference_low=lo, reference_high=hi,
                              position=location,
                              mass_below=sum(v for k, v in counts.items() if k < lo) / denominator,
                              mass_above=sum(v for k, v in counts.items() if k > hi) / denominator))
        if (earlier, later) == (AMAZON_MAY, AMAZON_JULY):
            distribution = [dict(losses=x, probability=format(counts[x] / denominator, ".15g"))
                            for x in sorted(counts)]
            write("amazon_reference.csv", distribution, ROOT)
    lost = solutions[AMAZON_MAY] - solutions[AMAZON_JULY]
    queue = [dict(project=project[i], task_key=i, other_submissions_passing=total_wins[i] - 1)
             for i in lost]
    queue.sort(key=lambda row: (row["project"], row["task_key"]))
    write("conditional_ranges.csv", intervals, ROOT)
    write("amazon_audit.csv", queue, ROOT)
    print(dict(Counter(row["position"] for row in intervals)))
    print(next(r for r in intervals if (r["earlier"], r["later"]) == (AMAZON_MAY, AMAZON_JULY)))


if __name__ == "__main__":
    main()
