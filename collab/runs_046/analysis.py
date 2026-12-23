"""Run 046 analysis (22 Dec 2026): plan B with the simulator corrected after the review, 1,250 voyages a case on 2021-2025
weather. Every comparison is paired by seed (same launch time, same weather, same failure stream), with a bootstrap 95% range.
Usage: python collab/runs_046/analysis.py  -> collab/runs_046/analysis.json"""
import collections, json, os, random
HERE = os.path.dirname(os.path.abspath(__file__)); RD = os.path.join(HERE, "..", "..", "results")
F = {"044 Rev F": "2026-11-30_plan044_2021-2025_revF_B_v2", "045b fine + track": "2026-11-30_plan045b_2021-2025_revF_finetrack_B_v2",
     **{t: f"2026-12-22_plan046_2021-2025_{t}_B_v2" for t in ("corrected", "ap225", "nocredit", "wide", "hours12")}}
S = {k: {r["seed"]: r for r in json.load(open(os.path.join(RD, f + ".json")))["result"]["runs"]} for k, f in F.items()}
def place(r):
    la, lo = r["end"]["lat"], r["end"]["lon"]
    if 49.8 < la < 50.05 and -6.6 < lo < -6.1: return "Scilly"
    if 49.8 < la < 50.3 and -5.8 < lo < -4.9: return "Lizard and Cornwall"
    if 36 < la < 40.5 and -32 < lo < -24: return "Azores"
    if la > 45 and lo < -40: return "Newfoundland and Labrador"
    return f"other"
M = {"arrive": lambda r: r["outcome"] in ("arrived_reporting", "arrived_tracked"), "reporting": lambda r: r["outcome"] == "arrived_reporting",
     "battery under 25% (SAFE)": lambda r: r["stats"]["min_soc"] < .25, "aground": lambda r: r["outcome"] == "aground",
     "aground on Scilly": lambda r: r["outcome"] == "aground" and place(r) == "Scilly"}
def boot(x, n=4000):
    rnd = random.Random(1); m = len(x); v = sorted(sum(rnd.choices(x, k=m))/m for _ in range(n))
    return [round(100*sum(x)/m, 1), round(100*v[int(.025*n)], 1), round(100*v[int(.975*n)], 1)]
med = lambda v: sorted(v)[len(v)//2]
out = {"cases": {}, "paired": {}}
for k, R in S.items():
    rs = list(R.values()); ok = [r for r in rs if M["arrive"](r)]
    soc = sorted(r["stats"]["min_soc"] for r in rs)
    out["cases"][k] = dict(voyages=len(rs), **{m: boot([f(r) for r in rs]) for m, f in M.items()}, median_days=med([r["days"] for r in ok]),
        lowest_charge={"median": soc[len(soc)//2], "worst 5%": soc[len(soc)//20], "worst 1%": soc[len(soc)//100]},
        outcomes=dict(collections.Counter(r["outcome"] for r in rs)), aground_by_place=dict(collections.Counter(place(r) for r in rs if r["outcome"] == "aground")),
        arrive_by_year={y: round(100*sum(M["arrive"](r) for r in g)/len(g), 1) for y in range(2021, 2026) for g in [[r for r in rs if r["start_time"][:4] == str(y)]]},
        safe_and_arrived=round(100*sum(M["arrive"](r) for r in rs if r["stats"]["min_soc"] < .25)/max(1, sum(r["stats"]["min_soc"] < .25 for r in rs)), 1))
for a, b in [("corrected", "044 Rev F"), ("corrected", "045b fine + track"), ("ap225", "corrected"), ("nocredit", "corrected"), ("wide", "corrected"), ("hours12", "corrected")]:
    ks = sorted(S[a].keys() & S[b].keys())
    out["paired"][f"{a} minus {b}"] = dict(n=len(ks), **{m: boot([int(f(S[a][s])) - int(f(S[b][s])) for s in ks]) for m, f in M.items()},
        extra_days=round(med([S[a][s]["days"] - S[b][s]["days"] for s in ks if M["arrive"](S[a][s]) and M["arrive"](S[b][s])]), 2),
        voyages_changed=sum(S[a][s]["outcome"] != S[b][s]["outcome"] for s in ks))
json.dump(out, open(os.path.join(HERE, "analysis.json"), "w"), indent=1)
for k, v in out["cases"].items(): print(k, json.dumps(v))
for k, v in out["paired"].items(): print(k, json.dumps(v))
