"""Run 044 (29 Nov 2026): the five-year re-runs. Rev F (adopted 27 Nov), v2 coastlines, and now the 2025 season
(run 041 finished 29 Nov 05:43), so every study has a fifth year. Randolph approved the five-year re-runs on 26 Nov
(they were called "043" in the plan; 043a-d used that number for the four-year runs, so this is 044).
No decision changes: the plan and the open recommendations both run, so the five-year numbers can settle them.

Eastbound, years 2021-2025, launch 1-20 May unless noted, 1,250 voyages (250 a year, as the 4-year runs had):
  B (the plan as decided: 40-45 km south of Scilly, hold 30 km S of the Lizard); B90 (recommended, 90 km south);
  B90 21 May-15 Jun; and the Cornwall hold on the point (49.70N 5.20W), 625 holds. No April run: run 041 fetched the
  North Atlantic from May 2025, so April 2025 is not on the PC (043c has the April run for 2021-2024).
East-west, Mindelo, winters 2021-22 to 2025-26, 1,250 voyages:
  15 Nov-10 Dec and 11 Dec-10 Jan to the Norman offing's best holding point (30 km ESE, 18.07N 64.32W);
  11 Jan-5 Feb to the same point (the window that could not run before: the voyages are capped at 119 days so they
  end inside the weather data, which stops each June; compare with the other windows cut at 119 days);
  15 Nov-10 Dec to Anegada W's holding point (45 km N).
BVI holds, Feb-Apr 2022-2026, 625 each: Norman offing on the point and 30 km ESE; Anegada W on the point and 45 km N.
About 9 hours. One queue job: run_044.bat. Run from the repo root: python collab/runs_044/make_runs.py
"""
import copy, json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "collab", "east_west"))
import make_ew as EW
OUT = "collab/runs_044"
def jload(p): return json.load(open(os.path.join(ROOT, p)))
def jsave(o, p): json.dump(o, open(os.path.join(ROOT, p), "w"), indent=1); return p

pts = jload("collab/runs_043c/points.json")
ESE30, N45 = pts["norman_offing_ESE30"], pts["anegada_west_N45"]

def cross_to(base, tag, lat, lon, wps, cap=None):
    s = copy.deepcopy(jload(base)); s["target"] = {"lat": lat, "lon": lon}; s["waypoints"] = wps
    if cap: s["max_days"] = cap
    s["name"] = s.get("name", "Mindelo").split(" - ")[0] + f" -> holding point {tag} (Rev F, v2 coasts){', capped at %d days' % cap if cap else ''}, run 044"
    return jsave(s, f"{OUT}/ew_mindelo__{tag}{'_cap%d' % cap if cap else ''}.json")

X_NO = cross_to("collab/runs_043a/ew_mindelo__norman_offing.json", "norman_offing_ESE30", *ESE30, [[18.15, -63.9]])
X_NO_CAP = cross_to("collab/runs_043a/ew_mindelo__norman_offing.json", "norman_offing_ESE30", *ESE30, [[18.15, -63.9]], cap=119)
X_AW = cross_to("collab/runs_043a/ew_mindelo__anegada_west.json", "anegada_west_N45", *N45, [[19.25, -63.9]])

Y5, Y5W, TR = "2021,2022,2023,2024,2025", "2022,2023,2024,2025,2026", EW.TROPICS_CSV
P = "044_2021-2025_revF"
B, B90 = "collab/runs_043a/plan_B.json", "collab/runs_043b/plan_B90.json"
east = [("B (the plan)", B, 1250, "2023-05-01", "2023-05-20", Y5, f"plan{P}_B_v2", ""),
        ("B90 (recommended)", B90, 1250, "2023-05-01", "2023-05-20", Y5, f"plan{P}_B90_v2", ""),
        ("B90 launched 21 May-15 Jun", B90, 1250, "2023-05-21", "2023-06-15", Y5, f"plan{P}_B90_latemay_v2", ""),
        ("Cornwall hold on the point", "collab/runs_043a/hold_station_lizard_deep.json", 625, "2023-08-15", "2023-10-15", Y5,
         f"hold{P}_station_lizard_deep_v2", None)]
ew = [("Mindelo 15 Nov-10 Dec -> Norman ESE30", X_NO, 1250, "2021-11-15", "2021-12-10", Y5, f"ew{P}_mindelo_nov__norman_offing_ESE30_v2", TR),
      ("Mindelo 11 Dec-10 Jan -> Norman ESE30", X_NO, 1250, "2021-12-11", "2022-01-10", Y5, f"ew{P}_mindelo_dec__norman_offing_ESE30_v2", TR),
      ("Mindelo 11 Jan-5 Feb -> Norman ESE30 (119-day cap)", X_NO_CAP, 1250, "2022-01-11", "2022-02-05", Y5W,
       f"ew044_2022-2026_revF_mindelo_jan__norman_offing_ESE30_cap119_v2", TR),
      ("Mindelo 15 Nov-10 Dec -> Anegada N45", X_AW, 1250, "2021-11-15", "2021-12-10", Y5, f"ew{P}_mindelo_nov__anegada_west_N45_v2", TR)]
holds = {"norman_offing": "collab/runs_043a/hold_station_norman_offing.json",
         "norman_offing_ESE30": "collab/runs_043c/hold_station_norman_offing_ESE30.json",
         "anegada_west": "collab/runs_043a/hold_station_anegada_west.json",
         "anegada_west_N45": "collab/runs_043c/hold_station_anegada_west_N45.json"}
ew += [(f"BVI hold {k}", sc, 625, "2022-02-01", "2022-04-30", Y5W, f"hold044_2022-2026_revF_station_{k}_v2", None) for k, sc in holds.items()]

# Labels go into echo lines, some inside ( ) blocks: a ")" ends the block early (a cmd syntax error
# that aborts the whole batch; this stopped the first try of 044 on 30 Nov) and ">" redirects.
def safe(label):
    label = label.replace("->", "to").replace(" (", ", ").replace("(", "").replace(")", "")
    assert not any(c in label for c in '<>()&|^!%"'), label
    return label
east = [(safe(r[0]),) + tuple(r[1:]) for r in east]
ew = [(safe(r[0]),) + tuple(r[1:]) for r in ew]

src = open(os.path.join(ROOT, "collab", "runs_043a", "make_runs.py")).read()
ns = {"os": os, "SIM": os.path.join(ROOT, "simulator"), "E3": "designs/revF_design.json", "chr": chr}
exec(src[src.index("PY = r"):src.index("Y4, Y4W, TR")], ns)
ns["part"]("044a_east", "Run 044 part 1: eastbound plans and the Cornwall hold, five years, Rev F", east, False)
ns["part"]("044b_ew", "Run 044 part 2: Mindelo windows and BVI holds, five winters, Rev F", ew, True)
W = ["@echo off", "REM Run 044: the five-year re-runs (2021-2025 weather), Rev F, v2 coastlines. Approved by Randolph 26 Nov 2026.",
     "REM About 9 hours: part 1 eastbound (4 runs, about 5 h), part 2 east-west (8 runs, about 4 h). Finished runs are skipped.",
     'cd /d "%~dp0"',
     "echo ============================================================",
     "echo  Run 044: five-year re-runs, Rev F - 12 runs, about 9 hours",
     "echo  Part 1 eastbound (about 5 h), then part 2 Mindelo and the BVI (about 4 h). Started %date% %time%",
     "echo  Logs: collab\\run_log_044a_east.txt and collab\\run_log_044b_ew.txt",
     "echo ============================================================",
     "call run_044a_east.bat", "call run_044b_ew.bat",
     "echo.", "echo ============================================================", "echo  ALL DONE %date% %time%",
     "echo ============================================================"]
open(os.path.join(ROOT, "simulator", "run_044.bat"), "w", newline="\r\n").write("\n".join(W) + "\n")
print(len(east), "east;", len(ew), "east-west")
