"""Run 044 analysis (30 Nov 2026): the five-year re-runs on Rev F and the v2 coasts.
1. Eastbound, 2021-2025 launches: plan B, B90 (paired with B on the same seeds), B90 launched 21 May-15 Jun;
   arrival by launch year, so 2025 can be seen next to the four years 043 used.
2. Cornwall hold on the point (lizard_deep), 2021-2025.
3. Mindelo windows to the Norman ESE30 holding point: 15 Nov-10 Dec and 11 Dec-10 Jan (2021-2025 winters) and
   11 Jan-5 Feb (2022-2026 winters, voyages capped at 119 days because the weather stops each June). For a fair
   comparison the Nov and Dec windows are also scored with arrivals after day 119 counted as not arrived.
   Mindelo 15 Nov-10 Dec to Anegada N45.
4. BVI holds 2022-2026 (Norman on the point and ESE30, Anegada W on the point and N45), every distance from the
   pickup point. P(pickup by day d) = P(arrive at the holding point, Mindelo 15 Nov-10 Dec) x P(afloat at day d).
   The on-the-point holds use the same arrival as their upwind twin (044 did not run crossings to the points).
Usage: python collab/runs_044/analysis.py [results dir]  -> collab/runs_044/analysis.json
"""
import json, os, sys
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "runs_043b"))
_argv = sys.argv; sys.argv = sys.argv[:1] + ["/nonexistent"]  # import 043b's helpers without running its analysis
src = open(os.path.join(HERE, "..", "runs_043b", "analysis.py")).read()
ns = {"__file__": os.path.join(HERE, "..", "runs_043b", "analysis.py"), "__name__": "a43b"}
exec(src[:src.index("P43a, P = ")], ns)
sys.argv = _argv
RD = sys.argv[1] if len(sys.argv) > 1 else "results"
ns["RD"] = RD
crossing, hold, boot, runs, ok = ns["crossing"], ns["hold"], ns["boot"], ns["runs"], ns["ok"]
F = lambda n: os.path.join(RD, n)
D = "2026-11-30_"


def by_year(n, cap=None, winter=False):
    """Arrival % by launch year (winter=True labels a Nov-Feb launch by the winter it starts, e.g. 2021-22)."""
    t = defaultdict(list)
    for r in runs(n):
        y, m = int(r["start_time"][:4]), int(r["start_time"][5:7])
        if winter and m < 7: y -= 1
        t[f"{y}-{(y + 1) % 100:02d}" if winter else str(y)].append(ok(r) and (cap is None or float(r["days"]) <= cap))
    return {k: dict(n=len(v), arrive=round(100 * sum(v) / len(v), 1)) for k, v in sorted(t.items())}


def capped(n, cap):
    R = runs(n); x = [100 * (ok(r) and float(r["days"]) <= cap) for r in R]
    return dict(arrive=boot(x), late=round(100 * sum(ok(r) and float(r["days"]) > cap for r in R) / len(R), 1))


res = dict(east={}, cornwall={}, mindelo={}, holds={}, pickup={})
P = D + "plan044_2021-2025_revF_"
res["east"]["B"] = crossing(P + "B_v2.json")
res["east"]["B90"] = crossing(P + "B90_v2.json", P + "B_v2.json")
res["east"]["B90_latemay"] = crossing(P + "B90_latemay_v2.json", P + "B90_v2.json", paired=False)
for k in ("B", "B90", "B90_latemay"):
    res["east"][k]["by_year"] = by_year(P + k + "_v2.json")
res["cornwall"]["lizard_deep_on_point"] = hold(D + "hold044_2021-2025_revF_station_lizard_deep_v2.json", (49.70, -5.20))
res["cornwall"]["pickup_B90"] = {d: round(res["east"]["B90"]["arrive"][0] * res["cornwall"]["lizard_deep_on_point"]["afloat"][d] / 100, 1)
                                 for d in (1, 3, 7)}

W = D + "ew044_2021-2025_revF_mindelo_"
JAN = D + "ew044_2022-2026_revF_mindelo_jan__norman_offing_ESE30_cap119_v2.json"
for w in ("nov", "dec"):
    n = W + f"{w}__norman_offing_ESE30_v2.json"
    res["mindelo"][f"{w}__ESE30"] = crossing(n)
    res["mindelo"][f"{w}__ESE30"]["by_winter"] = by_year(n, winter=True)
    res["mindelo"][f"{w}__ESE30_by_day119"] = capped(n, 119)
    res["mindelo"][f"{w}__ESE30_by_day119"]["by_winter"] = by_year(n, cap=119, winter=True)
res["mindelo"]["jan__ESE30_cap119"] = crossing(JAN)
res["mindelo"]["jan__ESE30_cap119"]["by_winter"] = by_year(JAN, winter=True)
n = W + "nov__anegada_west_N45_v2.json"
res["mindelo"]["nov__anegada_N45"] = crossing(n)
res["mindelo"]["nov__anegada_N45"]["by_winter"] = by_year(n, winter=True)

PICK = dict(norman_offing=(18.17, -64.58), anegada_west=(18.72, -64.49))
ARR = dict(norman_offing=res["mindelo"]["nov__ESE30"]["arrive"][0], anegada_west=res["mindelo"]["nov__anegada_N45"]["arrive"][0])
res["arrival_used"] = ARR
for pt, tags in dict(norman_offing=("", "_ESE30"), anegada_west=("", "_N45")).items():
    for t in tags:
        fn = D + f"hold044_2022-2026_revF_station_{pt}{t}_v2.json"
        if not os.path.exists(F(fn)): res["holds"][pt + t] = "missing"; continue
        h = hold(fn, PICK[pt]); res["holds"][pt + (t or "_on_point")] = h
        res["pickup"][pt + (t or "_on_point")] = {d: round(ARR[pt] * h["afloat"][d] / 100, 1) for d in (1, 3, 7)}

json.dump(res, open(os.path.join(HERE, "analysis.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
