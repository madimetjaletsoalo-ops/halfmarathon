"""Turn a planned run into the flat list of steps the watch shows, with target paces."""
import json
from pathlib import Path

PACES = json.loads((Path(__file__).resolve().parent / "paces.json").read_text())


def seconds(pace):
    m, s = pace.split(":")
    return int(m) * 60 + int(s)


def split(step):
    """One planned step as (zone, name, amount, pace) tuples. Long and progression runs become parts."""
    zone = PACES[step["zone"]]
    key = "m" if "m" in step else "s"
    if "parts" not in zone:
        return [(step["zone"], zone["name"], {key: step[key]}, zone.get("pace"))]
    unit, parts = (100 if key == "m" else 60), zone["parts"]
    each = round(step[key] / len(parts) / unit) * unit
    sizes = [each] * (len(parts) - 1) + [step[key] - each * (len(parts) - 1)]
    return [(step["zone"], name, {key: n}, pace) for (name, pace), n in zip(parts, sizes)]


def flatten(run):
    return [x for g in run["groups"] for _ in range(g["reps"]) for s in g["steps"] for x in split(s)]
