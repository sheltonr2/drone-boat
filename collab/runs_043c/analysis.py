"""Run 043c analysis (28 Nov 2026): Rev F, v2 coasts, four years.
1. Rev F against Rev E3 on the same seeds: plan B (vs 043a B) and B90 (vs 043b B90).
2. B90 checks on Rev F: April launch, 21 May-15 Jun launch, 70 km drop (unpaired: other launch dates or start).
3. BVI holds fine-tuned, distances from the pickup point; Rev F ESE20 paired with 043b's Rev E3 ESE20.
   P(pickup) = P(arrive at the holding point from Mindelo, 15 Nov-10 Dec, Rev F) x P(afloat by day).
4. Mindelo 15 Nov-10 Dec to Norman ESE20 and Anegada N30, against 043b's runs to the pickup points themselves.
Usage: python collab/runs_043c/analysis.py [results dir]  -> collab/runs_043c/analysis.json
"""
import json, os, sys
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

E3B = "2026-11-27_plan043a_2021-2024_revE3_B_v2.json"; E3B90 = "2026-11-27_plan043b_2021-2024_revE3_B90_v2.json"
P = "2026-11-28_plan043c_2021-2024_revF_"
res = dict(east={}, holds={}, pickup={}, mindelo={})
res["east"]["F_B"] = crossing(P + "B_v2.json", E3B)
res["east"]["F_B90"] = crossing(P + "B90_v2.json", E3B90)
res["east"]["F_B90_vs_F_B"] = crossing(P + "B90_v2.json", P + "B_v2.json")
for t in ("april", "latemay", "drop70"):
    res["east"][f"F_B90_{t}"] = crossing(P + f"B90_{t}_v2.json", P + "B90_v2.json", paired=(t == "drop70"))

PICK = dict(norman_offing=(18.17, -64.58), anegada_west=(18.72, -64.49))
MIN = dict(norman_offing="2026-11-28_ew043c_2021-2024_revF_mindelo_nov__norman_offing_ESE20_v2.json",
           anegada_west="2026-11-28_ew043c_2021-2024_revF_mindelo_nov__anegada_west_N30_v2.json")
MIN_E3 = dict(norman_offing="2026-11-27_ew043b_2021-2024_revE3_mindelo_nov__norman_offing_v2.json",
              anegada_west="2026-11-27_ew043b_2021-2024_revE3_mindelo_nov__anegada_west_v2.json")
ARR = {}
for pt in PICK:
    if os.path.exists(F(MIN[pt])):
        res["mindelo"][f"F_nov__{pt}_upwind"] = crossing(MIN[pt])
        ARR[pt] = res["mindelo"][f"F_nov__{pt}_upwind"]["arrive"][0]
    res["mindelo"][f"E3_nov__{pt}_on_point"] = crossing(MIN_E3[pt])
    ARR.setdefault(pt, res["mindelo"][f"E3_nov__{pt}_on_point"]["arrive"][0])
res["arrival_used"] = ARR

H = {"norman_offing": [("E3 on point 043a", "2026-11-27_hold043a_2022-2025_revE3_station_norman_offing_v2.json"),
                       ("E3 ESE20 043b", "2026-11-27_hold043b_2022-2025_revE3_station_norman_offing_ESE20_v2.json"),
                       ("E3 E40 043b", "2026-11-27_hold043b_2022-2025_revE3_station_norman_offing_E40_v2.json")] +
                      [(f"F {t}", f"2026-11-28_hold043c_2022-2025_revF_station_norman_offing_{t}_v2.json") for t in ("ESE20", "E30", "ESE30", "ESE40", "SE20", "SE40")],
     "anegada_west": [("E3 on point 043a", "2026-11-27_hold043a_2022-2025_revE3_station_anegada_west_v2.json"),
                      ("E3 N30 043b", "2026-11-27_hold043b_2022-2025_revE3_station_anegada_west_N30_v2.json")] +
                     [(f"F {t}", f"2026-11-28_hold043c_2022-2025_revF_station_anegada_west_{t}_v2.json") for t in ("N45", "NE30")]}
for pt, cases in H.items():
    for tag, fn in cases:
        h = hold(fn, PICK[pt]); k = f"{pt} {tag}"; res["holds"][k] = h
        res["pickup"][k] = {d: round(ARR[pt] * h["afloat"][d] / 100, 1) for d in (1, 3, 7)}

# Rev F vs Rev E3 at the same hold, same seeds: aground difference
A = {r["seed"]: r["outcome"] == "aground" for r in runs("2026-11-28_hold043c_2022-2025_revF_station_norman_offing_ESE20_v2.json")}
B = {r["seed"]: r["outcome"] == "aground" for r in runs("2026-11-27_hold043b_2022-2025_revE3_station_norman_offing_ESE20_v2.json")}
res["holds"]["ESE20 F minus E3, aground (paired)"] = boot([100 * (A[s] - B[s]) for s in A if s in B])

json.dump(res, open(os.path.join(HERE, "analysis.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
