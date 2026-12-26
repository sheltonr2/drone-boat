"""Run 048 analysis (26 Dec 2026): the adopted plan sailed by the boat's own mission manager, paired by seed with run 046 "wide"
(same voyages, the simulator's autopilot). Usage: python collab/runs_048/analysis.py  -> collab/runs_048/analysis.json"""
import collections, contextlib, importlib.util, io, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("a46", os.path.join(HERE, "..", "runs_046", "analysis.py")); A = importlib.util.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(A)
N = {r["seed"]: r for r in json.load(open(os.path.join(HERE, "..", "..", "results", "2026-12-26_plan048_2021-2025_mission_wide_v2.json")))["result"]["runs"]}
O = A.S["wide"]; ks = sorted(N.keys() & O.keys()); arr = A.M["arrive"]
def case(R):
    rs = [R[s] for s in ks]
    return dict(voyages=len(rs), **{m: A.boot([f(r) for r in rs]) for m, f in A.M.items()}, median_days=A.med([r["days"] for r in rs if arr(r)]),
        outcomes=dict(collections.Counter(r["outcome"] for r in rs)), aground_by_place=dict(collections.Counter(A.place(r) for r in rs if r["outcome"] == "aground")))
out = {"mission manager": case(N), "simulator autopilot (046 wide)": case(O),
  "paired, mission manager minus simulator autopilot": dict(n=len(ks), **{m: A.boot([int(f(N[s])) - int(f(O[s])) for s in ks]) for m, f in A.M.items()},
    extra_days=round(A.med([N[s]["days"] - O[s]["days"] for s in ks if arr(N[s]) and arr(O[s])]), 2),
    arrived_only_with_manager=sum(arr(N[s]) and not arr(O[s]) for s in ks), arrived_only_with_simulator=sum(arr(O[s]) and not arr(N[s]) for s in ks),
    outcome_changes={f"{a} -> {b}": n for (a, b), n in collections.Counter((O[s]["outcome"], N[s]["outcome"]) for s in ks if O[s]["outcome"] != N[s]["outcome"]).most_common()}),
  "aground with the manager": [dict(seed=s, start=N[s]["start_time"][:10], days=round(N[s]["days"], 1), lat=round(N[s]["end"]["lat"], 2), lon=round(N[s]["end"]["lon"], 2), place=A.place(N[s]), simulator=O[s]["outcome"]) for s in ks if N[s]["outcome"] == "aground"]}
json.dump(out, open(os.path.join(HERE, "analysis.json"), "w"), indent=1)
if __name__ == "__main__": print(json.dumps(out))
