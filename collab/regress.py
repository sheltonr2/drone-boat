"""Regression fingerprint: the same voyages before and after a simulator change must match bit for bit.
Usage: python collab/regress.py <path to a simulator folder> <out.json>   (synthetic weather, no downloads)"""
import sys, os, json, glob
SIM = os.path.abspath(sys.argv[1]); sys.path.insert(0, SIM)
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(os.path.join(ROOT, "simulator"))
from drone_sim import design as D
from drone_sim.sim import run_voyage
out = {}
plan = json.load(open(os.path.join(ROOT, "collab/runs_043a/plan_B.json"))); plan["provider"] = "synthetic"
diag = json.load(open(os.path.join(ROOT, "collab/runs_045/diag_B90_1174.json"))); diag["provider"] = "synthetic"
hold = dict(diag, waypoints=[], start={"lat": 49.7, "lon": -5.2}, station=[49.7, -5.2], initial_mode="station", max_days=14, failures_enabled=True)
for des in ("revB", "revC", "revE3", "revF", "revF_finetrackcheck"):
    p = os.path.join(ROOT, "designs", des + "_design.json")
    if not os.path.exists(p): continue
    for tag, sc, seeds in (("plan", plan, (1, 2)), ("diag", diag, (3,)), ("hold", hold, (4,))):
        if tag == "plan" and des == "revF_finetrackcheck": seeds = (1,)
        for s in seeds:
            r = run_voyage(D.load(p), dict(sc, seed=s), cache_dir="/tmp/regress_cache", log=lambda *a: None)
            out[f"{des}/{tag}/{s}"] = [r["outcome"], repr(r["days"]), repr(r["end"]), repr(r["energy_out_wh"]), repr(r["stats"]), len(r["events"])]
for p in sorted(glob.glob(os.path.join(ROOT, "designs", "*.json"))):
    try: out["hash/" + os.path.basename(p)] = json.dumps(D.load(p), sort_keys=True).__hash__() if False else __import__("hashlib").sha1(json.dumps(D.load(p), sort_keys=True).encode()).hexdigest()
    except Exception as e: out["hash/" + os.path.basename(p)] = "error " + type(e).__name__
json.dump(out, open(sys.argv[2], "w"), indent=1); print(len(out), "fingerprints")
