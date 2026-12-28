"""Nike Run Club 14-week half marathon plan as structured data. Writes plan.json."""
import json, sys
from datetime import date, timedelta
START = date(2026, 12, 28)
# Seconds per km used only to estimate distance (middle of each target range).
MID = dict(mile=298, k5=323, k10=336, tempo=351, half=354, rec=391, jog=442, best=285, hard=323, easy=391, warm=391, cool=391, prog=351,
           hill10=360, hill5=360, hillm=360, hillb=360, long=391)
def g(n, *s): return {"reps": n, "steps": [{"zone": z, **({"m": v[0]} if isinstance(v, tuple) else {"s": v})} for z, v in s]}
W = lambda s=300: g(1, ("warm", s))
rec = lambda name, mins: ("recovery", "Recovery", name, [g(1, ("rec", mins * 60))])
lng = lambda name, km: ("long", "Long run", name, [g(1, ("long", (km * 1000,)))])
sp = lambda kind, name, *gs: ("speed", kind, name, list(gs))
I, T, H, F = "Intervals", "Tempo", "Hills", "Fartlek"
P = [  # each week in the plan's own order: recovery, speed, recovery, speed, long
 [rec("14 Weeks to Go",15), sp(I,"First Speed Run",W(),g(8,("k5",60),("jog",60))), rec("Easy Run",25),
  sp(F,"One Hard Two Easy",W(),g(7,("hard",60),("easy",120))), lng("5K Run",5)],
 [rec("13 Weeks to Go",15), sp(I,"No Time Go Time",W(),g(1,("mile",60),("jog",60),("k5",120),("jog",60),("k10",180),("jog",60),("k5",120),("jog",60),("mile",60))),
  rec("Recovery Run with Headspace",35), sp(I,"Run Strong. Repeat.",W(),g(4,("k5",90),("jog",45)),g(1,("mile",90),("jog",60)),g(4,("k5",90),("jog",45)),g(1,("mile",90))), lng("Four Mile Run",6.4)],
 [rec("12 Weeks to Go",15), sp(H,"Runner Up",W(),g(5,("hill10",45),("jog",75),("hillb",15),("jog",45))), rec("Just A Run",30),
  sp(I,"Triple 7's",W(),g(3,("k5",420),("jog",150))), lng("Five Mile Run",8)],
 [rec("11 Weeks to Go",15), sp(I,"The Rundown",W(),*[x for n in (3,2,1) for x in (g(n,("mile",60),("jog",60)),g(n,("k5",120),("jog",90)))]),
  rec("Running Towards Your Goal",40), sp(T,"Tempo Run with Emily Infeld",W(420),g(1,("tempo",1500))), lng("10K Run",10)],
 [rec("10 Weeks to Go",15), sp(I,"Sneaky Speed",W(),*[x for _ in range(3) for x in (g(1,("k5",90),("jog",60)),g(3,("mile",45),("jog",60)))]),
  rec("30 Minute Head Starts",30), sp(T,"Out Strong Back Fast",W(),g(1,("prog",1380))), lng("Another 10K Run",10)],
 [rec("9 Weeks to Go",15), sp(I,"Run Fast. Repeat.",W(),*[x for _ in range(2) for x in (g(1,("k5",30),("jog",60)),g(9,("mile",30),("jog",60)))]),
  rec("Run with Shalane Flanagan",45), sp(H,"Hill Hillier Hilliest",W(),g(3,("hill10",60),("jog",120),("hill5",45),("jog",90),("hillm",30),("jog",60))), lng("Eight Mile Run",12.5)],
 [rec("8 Weeks to Go",15), sp(I,"The Shifter",W(),g(1,("rec",240),("mile",60),("jog",60)),g(1,("k10",180),("mile",60),("jog",90)),g(1,("k5",120),("mile",60),("jog",120)),g(1,("mile",60),("best",60))),
  rec("Breaking Through Barriers",31), sp(I,"Power Pyramid",W(),g(1,("mile",60),("jog",30),("k5",300),("jog",150),("k10",600),("jog",180),("k5",300),("jog",150),("mile",60))), lng("15K Run",15)],
 [rec("7 Weeks to Go",15), sp(I,"Deuces",W(),g(3,("k5",120),("jog",60)),g(1,("k5",120),("jog",120)),g(3,("k5",120),("jog",60)),g(1,("k5",120),("jog",120)),g(2,("k5",120),("jog",60))),
  rec("Just Another Run",35), sp(F,"One Hard. One Easy.",W(),g(7,("hard",60),("easy",60)),g(1,("hard",60))), lng("Ten Mile Run",16)],
 [rec("6 Weeks to Go",15), sp(I,"Rock n Roller",W(360),g(1,("k10",300),("jog",90),("k5",150),("jog",90),("mile",60),("jog",60)),g(2,("best",30),("jog",60)),g(1,("mile",60),("jog",60),("k5",150),("jog",90),("k10",300))),
  rec("Suckcess Run",35), sp(T,"8K Tempo Run",g(1,("warm",(2000,))),g(1,("tempo",(8000,))),g(1,("cool",(2000,)))), lng("Another Ten Mile Run",16)],
 [rec("5 Weeks to Go",15), sp(I,"90's",W(),g(3,("k5",90),("jog",90),("k10",90),("jog",90),("mile",90),("jog",90))), rec("Thank You Run",45),
  sp(I,"Speedurance",W(420),g(3,("k5",120),("jog",60)),g(1,("tempo",600),("jog",120)),g(3,("k5",120),("jog",60))), lng("13.1K Dress Rehearsal",13.1)],
 [rec("4 Weeks to Go",15), sp(I,"5 x 5 x 10K Pace",W(),g(5,("k10",300),("jog",120))), rec("Whole Run with Headspace",45),
  sp(F,"Two Hard. One Easy.",W(),g(7,("hard",120),("easy",60))), lng("20K Run",20)],
 [rec("3 Weeks to Go",15), sp(I,"Long and Strong and Fast",W(),g(3,("k10",480),("jog",180),("k5",240),("jog",120),("mile",120),("jog",120))), rec("Run with Eliud Kipchoge",60),
  sp(T,"Bring It Down",W(),g(1,("rec",300),("k10",240),("k5",180),("mile",120),("best",60))), ("long","Long run","One Hour Run",[g(1,("long",3600))])],
 [rec("2 Weeks to Go",15), sp(I,"Stronger Faster",W(),*[x for _ in range(3) for x in (g(1,("k5",180),("jog",120)),g(4,("mile",30),("jog",60)))]),
  ("recovery","Recovery","5K Head Starts",[g(1,("rec",(5000,)))]), sp(I,"In Control",W(360),g(1,("mile",60),("jog",30),("k5",180),("jog",90),("k10",300),("jog",150),("rec",420))), lng("Seven Mile Run",11)],
 [rec("1 Week to Go",15), sp(I,"The Speed Run Before...",W(),g(1,("k5",60),("jog",60),("k10",120),("jog",60),("half",300),("jog",60),("k10",120),("jog",60),("k5",60))),
  rec("Big Day Run",25), ("recovery","Recovery","Two Mile Run",[g(1,("rec",(3200,)))]), ("race","Race day","Half Marathon",[g(1,("half",(21100,)))])],
]
OFF = [0, 1, 3, 4, 5]          # Mon Tue Thu Fri Sat
ORDER = [0, 1, 3, 2, 4]        # second speed run on Thu, recovery on Fri, so speed and long are never back to back
out = []
for w, wk in enumerate(P):
    assert len(wk) == 5
    order = ORDER if wk[3][0] == "speed" else [0, 1, 2, 3, 4]
    for d, k in enumerate(order):
        typ, kind, name, groups = wk[k]
        flat = [s for gr in groups for _ in range(gr["reps"]) for s in gr["steps"]]
        while flat[-1]["zone"] == "jog": flat.pop()     # recovery is only between intervals
        sec = sum(s.get("s") or s["m"] / 1000 * MID[s["zone"]] for s in flat)
        km = sum((s["m"] / 1000) if "m" in s else s["s"] / MID[s["zone"]] for s in flat)
        out.append(dict(id=f"w{w+1}d{d+1}", week=w+1, date=(START + timedelta(days=7*w+OFF[d])).isoformat(), type=typ, kind=kind, name=name,
                        km=round(km, 1), min=round(sec/60), exact=all("m" in s for s in flat), groups=groups))
json.dump(out, open(sys.argv[1], "w"), indent=1)
for r in out: print(r["id"], r["date"], r["kind"], r["name"], r["km"], r["min"])
