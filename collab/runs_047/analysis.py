"""Run 047 analysis (25 Dec 2026): the worst case, paired by seed with run 046. Uses run 046's analysis.py for the measures.
Usage: python collab/runs_047/analysis.py  -> collab/runs_047/analysis.json"""
import collections, contextlib, importlib.util, io, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("a46", os.path.join(HERE, "..", "runs_046", "analysis.py")); A = importlib.util.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(A)
W = {r["seed"]: r for r in json.load(open(os.path.join(HERE, "..", "..", "results", "2026-12-25_plan047_2021-2025_worst_B_v2.json")))["result"]["runs"]}
rs = list(W.values()); out = {"worst": dict(voyages=len(rs), **{m: A.boot([f(r) for r in rs]) for m, f in A.M.items()}, median_days=A.med([r["days"] for r in rs if A.M["arrive"](r)]),
    outcomes=dict(collections.Counter(r["outcome"] for r in rs))), "paired": {}}
for b in ("nocredit", "ap225", "corrected"):
    ks = sorted(W.keys() & A.S[b].keys())
    out["paired"][f"worst minus {b}"] = dict(n=len(ks), **{m: A.boot([int(f(W[s])) - int(f(A.S[b][s])) for s in ks]) for m, f in A.M.items()})
json.dump(out, open(os.path.join(HERE, "analysis.json"), "w"), indent=1); print(json.dumps(out, indent=1))
