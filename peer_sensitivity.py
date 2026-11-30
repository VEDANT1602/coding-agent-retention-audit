"""Peer exclusions, pooled loss contributions and a descriptive repeat-study correlation."""
from collections import Counter, defaultdict
from functools import lru_cache
from random import Random
from statistics import correlation, mean, median

from compare import read, expected_loss
from conditional import assignment_counts, central_range
from run import ROOT, read_panel, write


def ranks(values):
    positions = defaultdict(list)
    for rank, value in enumerate(sorted(values), 1):
        positions[value].append(rank)
    return [mean(positions[v]) for v in values]


def repeat_summary():
    rows = read("repeats.csv")
    x = [float(r["pass1_pct"]) for r in rows]
    y = [float(r["loss_given_first_success_pct"]) for r in rows]
    result = dict(configurations=len(rows), spearman=correlation(ranks(x), ranks(y)),
                  pearson=correlation(x, y), median_loss_pct=median(y))
    write("repeat_association.csv", [result], ROOT)


def loss_shares():
    bands = read("difficulty_bands.csv")
    total = sum(int(r["lost"]) for r in bands)
    earlier = sum(int(r["earlier_successes"]) for r in bands)
    data = [dict(**r, share_of_all_losses_pct=100 * int(r["lost"]) / total,
                 share_of_all_earlier_passes_pct=100 * int(r["earlier_successes"]) / earlier)
            for r in bands]
    write("loss_shares.csv", data, ROOT)


def peer_designs(earlier, later, metadata):
    others = [k for k in metadata if k not in {earlier, later}]
    families = {metadata[k]["system_family"] for k in (earlier, later)}
    yield "different_system_family", tuple(k for k in others if metadata[k]["system_family"] not in families)
    for field, name in [("archive_agent_org", "agent_org"), ("model_providers", "model_provider")]:
        if not all(metadata[k][field] for k in (earlier, later)):
            continue
        related = set.union(*(set(metadata[k][field].split("|")) for k in (earlier, later)))
        known = tuple(k for k in others if metadata[k][field])
        different = tuple(k for k in known if related.isdisjoint(metadata[k][field].split("|")))
        # A ten-band reference needs at least ten peers after the exclusion.
        if len(different) >= 10:
            yield "known_" + name, known
            yield "different_" + name, different
    prior = tuple(k for k in others if k[:8] < earlier[:8])
    if len(prior) >= 20:
        yield "strictly_earlier", prior


def main():
    metadata = {r["submission"]: r for r in read("peer_metadata.csv")}
    solutions, projects = read_panel()
    issues = sorted(set.union(*projects.values()))
    assert list(solutions) == list(metadata) and len(issues) == 500
    original = {(r["earlier"], r["later"]): r for r in read("conditional_ranges.csv")}
    # Give every issue one bit per submission. A pool mask then gives its peer count.
    index = {k: i for i, k in enumerate(solutions)}
    flags = [sum(1 << index[k] for k, wins in solutions.items() if task in wins) for task in issues]
    def make_bands(pool):
        pool_mask = sum(1 << index[k] for k in pool)
        return [10 * (row & pool_mask).bit_count() // (len(pool) + 1) for row in flags]

    bands = lru_cache(maxsize=512)(make_bands)

    def cells_for(groups, pair_flags):
        cells = [[0, 0, 0] for _ in range(10)]
        for group, (a, b) in zip(groups, pair_flags):
            c = cells[group]
            c[0] += 1
            c[1] += a
            c[2] += b
        return [c for c in cells if c[0]]

    rows = []
    for (earlier, later), base in original.items():
        old, new = solutions[earlier], solutions[later]
        observed = len(old - new)
        flags_pair = [(int(i in old), int(i in new)) for i in issues]
        designs = dict(peer_designs(earlier, later, metadata))
        for design, pool in designs.items():
            cells = cells_for(bands(pool), flags_pair)
            expected = expected_loss(cells)
            lo, hi = central_range(assignment_counts(cells))
            random_pool_mean = ""
            if design.startswith("different_") or design == "strictly_earlier":
                parent = designs.get(design.replace("different_", "known_"))
                if parent is None or design == "strictly_earlier":
                    parent = tuple(k for k in metadata if k not in {earlier, later})
                rng = Random(f"2026/peer-size/{earlier}/{later}/{design}")
                sample_means = []
                for _ in range(32):
                    sample = rng.sample(parent, len(pool))
                    sample_means.append(expected_loss(cells_for(make_bands(sample), flags_pair)))
                random_pool_mean = round(mean(sample_means), 9)
            rows.append(dict(earlier=earlier, later=later, design=design, peers=len(pool),
                             earlier_passes=len(old), observed_losses=observed,
                             original_expected=base["expected_losses"], original_position=base["position"],
                             expected_losses=round(expected, 9), reference_low=lo, reference_high=hi,
                             matched_size_random_expected=random_pool_mean,
                             position="below" if observed < lo else "above" if observed > hi else "inside"))
    write("peer_results.csv", rows, ROOT)
    summary = []
    for design in dict.fromkeys(r["design"] for r in rows):
        group = [r for r in rows if r["design"] == design]
        counts = Counter(r["position"] for r in group)
        original_counts = Counter(r["original_position"] for r in group)
        result = dict(design=design, pairs=len(group), min_peers=min(r["peers"] for r in group),
                      max_peers=max(r["peers"] for r in group))
        for field in ("observed_losses", "original_expected", "expected_losses"):
            result[field + "_median_pct"] = round(median(100 * float(r[field]) / r["earlier_passes"] for r in group), 6)
        randomized = [100 * r["matched_size_random_expected"] / r["earlier_passes"]
                      for r in group if r["matched_size_random_expected"] != ""]
        result["matched_size_random_median_pct"] = round(median(randomized), 6) if randomized else ""
        for place in ("below", "inside", "above"):
            result["original_" + place] = original_counts[place]
            result[place] = counts[place]
        summary.append(result)
    write("peer_summary.csv", summary, ROOT)
    loss_shares()
    repeat_summary()
    for row in summary:
        print(row["design"], row["pairs"], row["expected_losses_median_pct"], row["below"], row["inside"], row["above"])


if __name__ == "__main__":
    main()
