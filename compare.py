"""Case-mix controls, threshold sensitivity and external repeat-run reconstruction."""
import csv
from collections import Counter, defaultdict
from statistics import median

from run import ROOT, read_panel, write


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def expected_loss(cells):
    """Expected earlier-only count when later flags are shuffled within each cell."""
    return sum(old * (n - new) / n for n, old, new in cells)


def analyze_case_mix(pairs, solutions, projects):
    issue_sets = {issue: repo for repo, issues in projects.items() for issue in issues}
    all_wins = Counter(issue for wins in solutions.values() for issue in wins)
    designs = ("unmatched", "project", "five_counts", "exact_count", "project_five_counts")
    stats = []
    empirical = defaultdict(Counter)
    for r in pairs:
        old, new = solutions[r["earlier"]], solutions[r["later"]]
        strata = {name: defaultdict(lambda: [0, 0, 0]) for name in designs}
        for issue, project in issue_sets.items():
            a, b = int(issue in old), int(issue in new)
            others = all_wins[issue] - a - b
            group = others // 5
            empirical[group]["earlier_successes"] += a
            empirical[group]["lost"] += a * (1 - b)
            keys = (0, project, group, others, (project, group))
            for design, key in zip(designs, keys):
                cell = strata[design][key]
                cell[0] += 1
                cell[1] += a
                cell[2] += b
        row = dict(earlier=r["earlier"], later=r["later"], old_resolved=len(old),
                   observed_losses=len(old-new))
        for design in designs:
            row[design + "_expected_losses"] = round(expected_loss(strata[design].values()), 9)
        stats.append(row)
    bands = []
    for index, record in sorted(empirical.items()):
        total, lost = record["earlier_successes"], record["lost"]
        bands.append(dict(other_wins_min=5*index,other_wins_max=5*index+4,
                          earlier_successes=total,lost=lost,
                          observed_loss_pct=round(100*lost/total, 8) if total else ""))
    return stats, bands


def threshold_surface(pairs):
    """Evaluate every nonempty gain cutoff against every whole-percent allowance."""
    gain_max = max(int(r["net_gain"]) for r in pairs)
    grouped = defaultdict(list)
    for r in pairs:
        grouped[int(r["net_gain"])].append(r)
    n = 0
    actual, proved, retained = [0]*101, [0]*101, [0]*101
    rows = []
    for gain in range(gain_max, 0, -1):
        for r in grouped[gain]:
            n += 1
            a = int(r["old_resolved"])
            loss, lo, hi = (int(r[k]) for k in ("old_only", "project_lo", "project_hi"))
            for allowance in range(101):
                actual[allowance] += 100*loss > allowance*a
                proved[allowance] += 100*lo > allowance*a
                retained[allowance] += 100*hi <= allowance*a
        for allowance in range(101):
            rows.append(dict(min_net_gain=gain,allowance_pct=allowance,pairs=n,
                             actual_excess=actual[allowance],project_proves_excess=proved[allowance],
                             project_proves_retention=retained[allowance]))
    return sorted(rows, key=lambda row:(row["min_net_gain"],row["allowance_pct"]))


def repeat_loss_pct(pass1, pass2):
    """Old-success-weighted switch rate across ordered pairs of distinct repeats."""
    if not 0 < pass1 <= pass2 <= min(100, 2*pass1):
        raise ValueError("Incompatible pass@1 and pass@2 percentages")
    return 100*(pass2-pass1)/pass1


def main():
    pairs = read("results.csv")
    main_pairs = [r for r in pairs if int(r["net_gain"]) >= 25]
    solutions, projects = read_panel()
    standard, bands = analyze_case_mix(main_pairs, solutions, projects)
    write("case_mix.csv", standard, ROOT)
    write("difficulty_bands.csv", bands, ROOT)
    write("thresholds.csv", threshold_surface(pairs), ROOT)
    repeats = []
    for r in read("repeat_inputs.csv"):
        a,b = float(r["pass1_pct"]),float(r["pass2_pct"])
        repeats.append(dict(**r,loss_given_first_success_pct=round(repeat_loss_pct(a,b), 8)))
    write("repeats.csv", repeats, ROOT)
    print("Case-mix loss rates (median percent across pairs)")
    for key in standard[0]:
        if key.endswith("losses"):
            rates = [100*r[key]/r["old_resolved"] for r in standard]
            excess = sum(r["observed_losses"] > r[key]+1e-8 for r in standard)
            print(key, round(median(rates),3), "pairs above reference:",excess)
    rates = [r["loss_given_first_success_pct"] for r in repeats]
    print("Repeat-model rates (min, median, max):",*[round(x,3) for x in (min(rates), median(rates), max(rates))])
    print("Pooled primary rate:",100*sum(r["observed_losses"] for r in standard)/sum(r["old_resolved"] for r in standard))
    print("External repeat models above 10%:",sum(x>10 for x in rates))


if __name__ == "__main__":
    main()
