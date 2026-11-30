"""Measure retained benchmark resolutions under different reporting and audit designs."""
import csv
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parent


def read_panel(directory=ROOT):
    with (directory / "outcomes.csv").open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        labels = reader.fieldnames[2:]
        solved = {s: set() for s in labels}
        projects = defaultdict(set)
        seen = set()
        for row in reader:
            i = row["task_key"]
            assert i not in seen
            seen.add(i)
            projects[row["project"]].add(i)
            for label in labels:
                assert row[label] in {"0", "1"}
                if row[label] == "1":
                    solved[label].add(i)
    assert len(seen) == 500
    return solved, projects


def bounds(n, a, b):
    """Sharp range of old-only successes for binary outcomes of known margins."""
    return max(0, a - b), min(a, n - b)


def category(lo, hi, cap):
    if hi <= cap:
        return "retained"
    if lo > cap:
        return "exceeded"
    return "open"


@lru_cache(maxsize=None)
def draws(n, lost, m):
    """Exact probability masses for a simple random sample without replacement."""
    denom = comb(n, m)
    return tuple(comb(lost, x) * comb(n - lost, m - x) / denom
                 if x <= lost and m-x <= n-lost else 0 for x in range(m+1))


@lru_cache(maxsize=None)
def critical_counts(n, cap, m):
    # Each one-sided test is calibrated against the least favourable null.
    bad_null = draws(n, cap+1, m)
    good_null = draws(n, cap, m)
    accept = max((x for x in range(m+1) if sum(bad_null[:x+1]) <= .05 + 1e-13), default=-1)
    reject = min((x for x in range(m+1) if sum(good_null[x:]) <= .05 + 1e-13), default=m+1)
    assert accept < reject
    return accept, reject


def sampling(n, lost, budget, cap):
    m = min(n, budget)
    accept, reject = critical_counts(n, cap, m)
    mass = draws(n, lost, m)
    return sum(mass[:accept+1]), sum(mass[reject:])


def write(name, rows, directory):
    with (directory / name).open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main(directory=ROOT):
    solutions, projects = read_panel(directory)
    rows, audits = [], []
    for old, new in combinations(sorted(solutions), 2):
        if old[:8] == new[:8]:
            continue
        a, b = solutions[old], solutions[new]
        gain = len(b) - len(a)
        if gain <= 0:
            continue
        lost, added = len(a-b), len(b-a)
        assert added - lost == gain
        lo, hi = bounds(500, len(a), len(b))
        per = [bounds(len(g), len(a & g), len(b & g)) for g in projects.values()]
        plo, phi = map(sum, zip(*per))
        cap = len(a)//10
        assert lo <= plo <= lost <= phi <= hi
        rows.append(dict(earlier=old, later=new, old_resolved=len(a), new_resolved=len(b),
                         net_gain=gain, old_only=lost, new_only=added, retained=len(a & b),
                         loss_percent=100*lost/len(a), global_lo=lo, global_hi=hi, project_lo=plo,
                         project_hi=phi, cap=cap, global_decision=category(lo, hi, cap),
                         project_decision=category(plo, phi, cap), truth=category(lost, lost, cap)))
        if gain >= 25:
            for budget in (16, 32, 64):
                ok, bad = sampling(len(a), lost, budget, cap)
                wrong = bad if lost <= cap else ok
                assert wrong <= .05 + 1e-10
                audits.append(dict(earlier=old,later=new,budget=budget,inspected=min(budget,len(a)),
                                   truth=category(lost,lost,cap), p_retain=ok,p_exceed=bad,
                                   p_inconclusive=max(0,1-ok-bad), p_wrong=wrong))
    write("results.csv", rows, directory)
    write("audit.csv", audits, directory)
    for gain in (1, 25, 50):
        selected = [r for r in rows if r["net_gain"] >= gain]
        left = [r["global_hi"]-r["global_lo"] for r in selected]
        right = [r["project_hi"]-r["project_lo"] for r in selected]
        print("Minimum net gain", gain, "pairs", len(selected), "any losses",sum(r["old_only"]>0 for r in selected),
              "median old-only",median(r["old_only"] for r in selected),
              "median global/project width",median(left),median(right),
              "true / project-certain exceedance",sum(r["truth"]=="exceeded" for r in selected),
              sum(r["project_decision"]=="exceeded" for r in selected))
    for budget in (16,32,64):
        sample = [r for r in audits if r["budget"] == budget]
        print("Budget", budget, "mean correct, wrong, undecided",
              *(round(mean(fn(r) for r in sample), 4) for fn in (
                  lambda r: 1-r["p_wrong"]-r["p_inconclusive"],
                  lambda r:r["p_wrong"], lambda r:r["p_inconclusive"])))


if __name__ == "__main__":
    main()
