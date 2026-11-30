"""Optionally reconstruct the outcome-only dataset from the pinned public reports."""
import csv
import hashlib
import io
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COMMIT = "40f164d5b8f1d249bf95a6df8b74b577fd8e519d"
BASE = "https://raw.githubusercontent.com/SWE-bench/experiments/"


def convert(reports):
    population = None
    for _, report in reports:
        keys = set(report.get("generated", [])) | set(report.get("no_generation", []))
        if len(keys) == 500:
            if population is not None and keys != population:
                raise ValueError("Incompatible task universe")
            population = keys
    if population is None:
        raise ValueError("No complete task manifest")
    for label, report in reports:
        if not set(report["resolved"]) <= population:
            raise ValueError(f"Unrecognised task in {label}")
    rows = []
    resolved = [set(r["resolved"]) for _, r in reports]
    for task in sorted(population):
        repo = task.rsplit("-", 1)[0].replace("__", "/")
        instance = hashlib.sha256(task.encode()).hexdigest()[:16]
        rows.append((repo, instance, *[int(task in s) for s in resolved]))
    return rows


def main():
    with (ROOT / "sources.csv").open(encoding="utf-8", newline="") as f:
        manifest = list(csv.DictReader(f))
    reports = []
    for row in manifest:
        label = row["submission"]
        url = BASE + COMMIT + f"/evaluation/verified/{label}/results/results.json"
        with urllib.request.urlopen(url, timeout=45) as response:
            raw = response.read()
        if hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() != row["git_blob"]:
            raise ValueError(f"Upstream blob mismatch for {label}")
        reports.append((label, json.loads(raw)))
    output = io.StringIO(newline="")
    w = csv.writer(output, lineterminator="\n")
    w.writerow(["project", "task_key", *[label for label, _ in reports]])
    w.writerows(convert(reports))
    result = output.getvalue().encode()
    archived = ROOT / "outcomes.csv"
    if archived.exists() and archived.read_bytes().replace(b"\r\n", b"\n").rstrip(b"\n") != result.rstrip(b"\n"):
        raise ValueError("Reconstructed table differs from the supplied copy")
    if not archived.exists():
        archived.write_bytes(result)
    print(f"Verified source blobs and reconstructed {len(reports)} archived submissions.")


if __name__ == "__main__":
    main()
