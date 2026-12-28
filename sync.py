"""Copy finished runs from Intervals.icu into completed.json.

Standard library only. Reads the API key from the INTERVALS_API_KEY environment variable
and never prints it. Runs already recorded are kept; new ones are matched to the plan.
"""
import base64
import json
import os
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = {"Run", "VirtualRun", "TrailRun"}


def clock(seconds):
    m, s = divmod(round(seconds), 60)
    return f"{m // 60}:{m % 60:02d}:{s:02d}" if m >= 60 else f"{m}:{s:02d}"


def fetch(oldest, newest):
    query = urllib.parse.urlencode({"oldest": oldest, "newest": newest})
    req = urllib.request.Request(f"https://intervals.icu/api/v1/athlete/0/activities?{query}")
    req.add_header("User-Agent", "half-marathon-dashboard/1.0")
    key = os.environ.get("INTERVALS_API_KEY")
    if key:
        token = base64.b64encode(f"API_KEY:{key.strip()}".encode()).decode()
        req.add_header("Authorization", f"Basic {token}")
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def match(plan, done, activities):
    """Return done plus newly matched runs.

    A run goes to the plan run on the same date. A run on another day fills a run missed
    earlier that week, or else the next one due that week. Anything under half the planned
    time is ignored, so a warm-up jog does not tick off a long run.
    """
    done = dict(done)
    used = {d.get("activity") for d in done.values()}
    runs = [a for a in activities
            if a.get("type") in RUNS and a.get("distance") and a.get("moving_time") and a["id"] not in used]
    runs.sort(key=lambda a: -a["moving_time"])

    def record(p, a):
        km = a["distance"] / 1000
        done[p["id"]] = {"km": round(km, 2), "time": clock(a["moving_time"]), "pace": clock(a["moving_time"] / km),
                         "activity": a["id"], **({"note": "treadmill"} if a["type"] == "VirtualRun" else {})}

    def enough(p, a):
        return a["moving_time"] >= p["min"] * 60 / 2

    left = []
    for a in runs:
        p = next((p for p in plan if p["date"] == a["start_date_local"][:10] and p["id"] not in done), None)
        if p and enough(p, a):
            record(p, a)
        else:
            left.append(a)
    start = date.fromisoformat(plan[0]["date"])
    for a in sorted(left, key=lambda a: a["start_date_local"]):
        day = a["start_date_local"][:10]
        week = (date.fromisoformat(day) - start).days // 7 + 1
        open_ = [p for p in plan if p["week"] == week and p["id"] not in done and p["date"] != day and enough(p, a)]
        missed = [p for p in open_ if p["date"] < day]
        if missed or open_:
            record(missed[-1] if missed else open_[0], a)
    return {p["id"]: done[p["id"]] for p in plan if p["id"] in done}


def main():
    plan = json.loads((HERE / "plan.json").read_text())
    path = HERE / "completed.json"
    done = json.loads(path.read_text())
    newest = date.fromisoformat(plan[-1]["date"]) + timedelta(days=1)
    new = match(plan, done, fetch(plan[0]["date"], newest.isoformat()))
    path.write_text(json.dumps(new, indent=1) + "\n")
    # Shown on the page; not committed.
    (HERE / "checked.json").write_text(json.dumps({"at": datetime.now(timezone.utc).isoformat(timespec="seconds")}))
    print(f"{len(new)} of {len(plan)} runs done, {len(new) - len(done)} new")


if __name__ == "__main__":
    main()
