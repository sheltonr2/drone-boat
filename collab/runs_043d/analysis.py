"""Run 043d analysis (28 Nov 2026): what the science payload costs, paired with Rev F's own runs (043c).
Test designs only (collab/runs_043d/revF_science_*_design.json); nothing adopted.
Usage: python collab/runs_043d/analysis.py [results dir]  -> collab/runs_043d/analysis.json
"""
import json, os, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "runs_043b"))
src = open(os.path.join(HERE, "..", "runs_043b", "analysis.py")).read()
_argv = sys.argv; sys.argv = sys.argv[:1] + ["/nonexistent"]
ns = {"__file__": os.path.join(HERE, "..", "runs_043b", "analysis.py"), "__name__": "a43b"}
exec(src[:src.index("P43a, P = ")], ns)
sys.argv = _argv
RD = sys.argv[1] if len(sys.argv) > 1 else "results"; ns["RD"] = RD
crossing, boot, runs, ok = ns["crossing"], ns["boot"], ns["runs"], ns["ok"]
F = lambda n: os.path.join(RD, n)

BASE = "2026-11-28_plan043c_2021-2024_revF_B90_v2.json"
BASE_EW = "2026-11-28_ew043c_2021-2024_revF_mindelo_nov__norman_offing_ESE20_v2.json"


def extra(n, base):
    R = runs(n); B = {r["seed"]: r for r in runs(base)}
    soc = sorted(r["stats"]["min_soc"] for r in R if r["stats"].get("min_soc") is not None)
    bsoc = sorted(r["stats"]["min_soc"] for r in B.values() if r["stats"].get("min_soc") is not None)
    pct = lambda v, q: round(v[int(q * (len(v) - 1))], 3)
    kind = lambda f: (f.get("kind", "?") if isinstance(f, dict) else f.split(" (")[0].split(":")[0])
    fails = Counter(kind(f) for r in R for f in r["failures"])
    bfails = Counter(kind(f) for r in B.values() for f in r["failures"])
    aground = [100 * ((r["outcome"] == "aground") - (B[r["seed"]]["outcome"] == "aground")) for r in R if r["seed"] in B]
    days = [float(r["days"]) - float(B[r["seed"]]["days"]) for r in R if r["seed"] in B and ok(r) and ok(B[r["seed"]])]
    return dict(min_soc_p5=pct(soc, .05), min_soc_p50=pct(soc, .5), base_min_soc_p5=pct(bsoc, .05), base_min_soc_p50=pct(bsoc, .5),
                aground_vs_base=boot(aground), days_vs_base_median=round(sorted(days)[len(days) // 2], 2) if days else None,
                days_vs_base_mean=round(sum(days) / len(days), 2) if days else None,
                failures_changed={k: (fails[k], bfails[k]) for k in set(fails) | set(bfails) if fails[k] != bfails[k]})


res = dict(base=crossing(BASE))
for k in ("core", "full", "limit"):
    n = f"2026-11-28_plan043d_2021-2024_revF_sci{k}_B90_v2.json"
    res[k] = crossing(n, BASE); res[k].update(extra(n, BASE))
ew = "2026-11-28_ew043d_2021-2024_revF_scicore_mindelo_nov__norman_offing_ESE20_v2.json"
if os.path.exists(F(ew)):
    res["base_ew"] = crossing(BASE_EW)
    res["core_ew"] = crossing(ew, BASE_EW); res["core_ew"].update(extra(ew, BASE_EW))
json.dump(res, open(os.path.join(HERE, "analysis.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
