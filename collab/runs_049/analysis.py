"""Run 049 analysis (26 Dec 2026): the mission manager keeping 6 km off land, paired by seed with run 048 (3 km) and with the
simulator's own autopilot (run 046 "wide"). Usage: python collab/runs_049/analysis.py  -> collab/runs_049/analysis.json"""
import collections, contextlib, importlib.util, io, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); RD = os.path.join(HERE, "..", "..", "results")
sp = importlib.util.spec_from_file_location("a46", os.path.join(HERE, "..", "runs_046", "analysis.py")); A = importlib.util.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(A)
load = lambda f: {r["seed"]: r for r in json.load(open(os.path.join(RD, f)))["result"]["runs"]}
R = {"6 km": load("2026-12-26_plan049_2021-2025_mission6_wide_v2.json"), "3 km": load("2026-12-26_plan048_2021-2025_mission_wide_v2.json"), "simulator": A.S["wide"]}
ks = sorted(set.intersection(*(set(v) for v in R.values()))); arr = A.M["arrive"]
near = lambda k, km: lambda r: ((r.get("watch_min_km") or {}).get(k) is not None) and r["watch_min_km"][k] < km
def crippled(r):      # lost its steering, its wing or its main box
    t = " | ".join(r["failures"])
    return r["box_dead"] or any(s in t for s in ("no steering", "Rudder servo jammed", "Tail servo", "Wing damaged", "boat inverted", "Wing lost", "Wing broke"))
M = {**A.M, "still at sea at the limit": lambda r: r["outcome"] == "at_sea_timeout", "lost": lambda r: r["outcome"] == "lost",
     "aground, not crippled": lambda r: r["outcome"] == "aground" and not crippled(r), "within 5 km of Scilly": near("scilly", 5), "within 3 km of Scilly": near("scilly", 3),
     "within 3 km of Wolf Rock": near("wolf_rock", 3), "within 3 km of the Seven Stones": near("seven_stones", 3)}
out = {"cases": {k: dict(voyages=len(ks), **{m: [sum(bool(f(v[s])) for s in ks)] + A.boot([int(bool(f(v[s]))) for s in ks]) for m, f in M.items()},
        median_days=A.med([v[s]["days"] for s in ks if arr(v[s])]), aground_by_place=dict(collections.Counter(A.place(v[s]) for s in ks if v[s]["outcome"] == "aground"))) for k, v in R.items()}, "paired": {}}
for a, b in (("6 km", "3 km"), ("6 km", "simulator")):
    x, y = R[a], R[b]
    out["paired"][f"{a} minus {b}"] = dict(n=len(ks), **{m: A.boot([int(bool(f(x[s]))) - int(bool(f(y[s]))) for s in ks]) for m, f in M.items()},
        extra_days=round(A.med([x[s]["days"] - y[s]["days"] for s in ks if arr(x[s]) and arr(y[s])]), 2), same_track_end=sum(x[s]["end"] == y[s]["end"] for s in ks),
        **{m + " only in one": [sum(bool(f(x[s])) and not f(y[s]) for s in ks), sum(bool(f(y[s])) and not f(x[s]) for s in ks)] for m, f in M.items() if m.startswith(("arrive", "aground", "within 5"))})
out["aground at 6 km"] = [dict(seed=s, start=r["start_time"][:10], days=round(r["days"], 1), place=A.place(r), lat=round(r["end"]["lat"], 2), lon=round(r["end"]["lon"], 2), min_soc=r["stats"]["min_soc"], crippled=bool(crippled(r)),
    failures=[f[:60] for f in r["failures"]], at_3km=R["3 km"][s]["outcome"]) for s in ks for r in [R["6 km"][s]] if r["outcome"] == "aground"]
json.dump(out, open(os.path.join(HERE, "analysis.json"), "w"), indent=1)
if __name__ == "__main__":
    for k in ("cases", "paired"):
        for a, v in out[k].items(): print(a, json.dumps(v))
    for g in out["aground at 6 km"]: print(json.dumps(g))
    print("2195 at 6 km:", R["6 km"][2195]["outcome"])
