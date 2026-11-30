"""Read the fields used from this pinned archive's metadata.yaml files."""
import argparse
import csv
import hashlib
import re
from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen

from fetch_data import BASE, COMMIT, ROOT


FAMILY_ALIASES = {
    "AppMap Navie v2": "AppMap Navie", "AutoCodeRover-v2.0": "AutoCodeRover",
    "Composio SWE-Kit": "Composio SWEkit",
}


def fields(submission, raw):
    # These are scalars and a flat list under the top-level tags key in this snapshot.
    # Preserve the literal upstream labels separately from our two grouping decisions.
    lines = raw.decode("utf-8").splitlines()
    start = lines.index("tags:") + 1
    stop = next((i for i in range(start, len(lines)) if lines[i] and not lines[i][0].isspace()), len(lines))
    tags = "\n".join(lines[start:stop])
    def scalar(key):
        m = re.search(rf"^  {key}:[ \t]*(.*)$", tags, re.M)
        return m.group(1).strip().strip("'\042") if m else ""
    m = re.search(r"^  model:\n((?:  - [^\n]+(?:\n|$))+)", tags, re.M)
    models = [line[4:].strip().strip("'\042") for line in m.group(1).splitlines()] if m else []
    org, agent, display = scalar("agent_org"), scalar("agent"), scalar("model_display")
    assert agent, submission
    family = org or FAMILY_ALIASES.get(agent, agent)
    # Never infer the provider from a submission directory, agent maker or number of parameters.
    # For multi-model systems the archive model_org tag alone can omit a provider.
    providers = set()
    for model in models:
        name = model.lower()
        if name.startswith("claude"):
            providers.add("Anthropic")
        elif name.startswith(("gpt-4", "o1-")):
            providers.add("OpenAI")
        elif name.startswith("qwen"):
            providers.add("Qwen")
        elif name.startswith("llama"):
            providers.add("Meta")
        else:
            raise ValueError(f"Unreviewed model label {model!r} in {submission}")
    if not models and display.startswith("Gemini") and scalar("model_org") == "Google DeepMind":
        providers.add("Google DeepMind")
    if not models and "claude-3-5-sonnet" in display.lower() and scalar("model_org") == "Anthropic":
        providers.add("Anthropic")
    blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    return dict(submission=submission, metadata_blob=blob, archive_agent=agent,
                archive_agent_org=org, archive_model_org=scalar("model_org"),
                archive_model_display=display, archive_models="|".join(models), system_family=family,
                model_providers="|".join(sorted(providers)))


def check_online(row):
    url = f"{BASE}{COMMIT}/evaluation/verified/{row['submission']}/metadata.yaml"
    with urlopen(url, timeout=45) as response:
        observed = fields(row["submission"], response.read())
    if observed != row:
        raise ValueError(f"Metadata changed for {row['submission']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true", help="refetch each metadata file and verify every field and Git blob")
    args = parser.parse_args()
    with (ROOT / "peer_metadata.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    with (ROOT / "sources.csv").open(encoding="utf-8", newline="") as f:
        submissions = [r["submission"] for r in csv.DictReader(f)]
    assert [r["submission"] for r in rows] == submissions
    assert all(re.fullmatch(r"[a-f0-9]{40}", r["metadata_blob"]) for r in rows)
    if args.online:
        with ThreadPoolExecutor(4) as pool:
            list(pool.map(check_online, rows))
    print(f"{len(rows)} metadata records; {sum(bool(r['archive_agent_org']) for r in rows)} agent organizations and "
          f"{sum(bool(r['model_providers']) for r in rows)} disclosed model-provider sets.")


if __name__ == "__main__":
    main()
