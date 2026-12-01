"""Runs 045 and 045b analysis (1 Dec 2026): the Scilly groundings of August 2025 and the autopilot land checks.
1. Diagnostics: six run-044 voyages (four B90, two B) restarted 3-4 days before they grounded (one B voyage arrived),
   failures off, with the 044 autopilot, the track check (045), the fine check (0.5 km) and fine plus track (045b).
2. B and B90 on Rev F, 2021-2025, 1,250 voyages each, paired with 044 on the same seeds: arrival, groundings by place,
   2021-2024 against 2025.
Usage: python collab/runs_045b/analysis.py [results dir]  -> collab/runs_045b/analysis.json
"""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
RD = sys.argv[1] if len(sys.argv) > 1 else "results"
D = "2026-11-30_"
def val(x): return x if isinstance(x, dict) else dict(lat=x[0], lon=x[1])
def load(n): return json.load(open(os.path.join(RD, D + n)))["result"]
ok = lambda r: r["outcome"] in ("arrived_reporting", "arrived_tracked")

def place(r):
    e = val(r["end"]); la, lo = e["lat"], e["lon"]
    if 49.8 < la < 50.05 and -6.6 < lo < -6.1: return "Scilly"
    if 49.8 < la < 50.3 and -5.8 < lo < -4.9: return "Lizard and Cornwall"
    if 36 < la < 40.5 and -32 < lo < -24: return "Azores"
    if la > 45 and lo < -40: return "Newfoundland and Labrador"
    return "other"

def boot(x, n=4000):
    rnd = random.Random(1); m = len(x)
    v = sorted(sum(x[rnd.randrange(m)] for _ in range(m)) / m for _ in range(n))
    return [round(sum(x) / m, 1), round(v[int(.025 * n)], 1), round(v[int(.975 * n)], 1)]

res = dict(diagnostic={}, monte_carlo={})
CASES = ["B90_1174", "B90_1314", "B90_1694", "B90_2034", "B_1174", "B_1284"]
for c in CASES:
    row = {}
    for tag, fn in (("044 autopilot", f"diag045_{c}_off.json"), ("track check", f"diag045_{c}_on.json"),
                    ("fine check", f"diag045b_{c}_fine.json"), ("fine + track", f"diag045b_{c}_finetrack.json")):
        r = load(fn); row[tag] = f"{r['outcome']} day {r['days']}"
    res["diagnostic"][c] = row

RUNS = {"B": {"044": "plan044_2021-2025_revF_B_v2.json", "track": "plan045_2021-2025_revF_trackcheck_B_v2.json",
              "fine + track": "plan045b_2021-2025_revF_finetrack_B_v2.json"},
        "B90": {"044": "plan044_2021-2025_revF_B90_v2.json", "track": "plan045_2021-2025_revF_trackcheck_B90_v2.json",
                "fine + track": "plan045b_2021-2025_revF_finetrack_B90_v2.json"}}
S = {p: {k: {r["seed"]: r for r in load(f)["runs"]} for k, f in v.items()} for p, v in RUNS.items()}
for p, v in S.items():
    for k, R in v.items():
        rs = list(R.values()); ag = [r for r in rs if r["outcome"] == "aground"]
        y = lambda r: int(r["start_time"][:4])
        out = dict(arrive=boot([100 * ok(r) for r in rs]), aground=len(ag),
                   by_place={pl: sum(place(r) == pl for r in ag) for pl in sorted({place(r) for r in ag})},
                   scilly_2021_2024=sum(place(r) == "Scilly" and y(r) < 2025 for r in ag),
                   scilly_2025=sum(place(r) == "Scilly" and y(r) == 2025 for r in ag))
        if k != "044":
            base = S[p]["044"]; ks = sorted(R.keys() & base.keys())
            out["vs_044_paired"] = boot([100 * (ok(R[s]) - ok(base[s])) for s in ks])
        res["monte_carlo"][f"{p} {k}"] = out
for k in ("044", "fine + track"):
    A, B = S["B90"][k], S["B"][k]; ks = sorted(A.keys() & B.keys())
    res["monte_carlo"][f"B90 - B, {k}, paired"] = dict(
        all=boot([100 * (ok(A[s]) - ok(B[s])) for s in ks]),
        y2021_2024=boot([100 * (ok(A[s]) - ok(B[s])) for s in ks if int(A[s]["start_time"][:4]) < 2025]),
        y2025=boot([100 * (ok(A[s]) - ok(B[s])) for s in ks if int(A[s]["start_time"][:4]) == 2025]))
json.dump(res, open(os.path.join(HERE, "analysis.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
