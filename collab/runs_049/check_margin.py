"""Does the 6 km setting reach the compiled mission manager? Sails it past points south of Scilly and counts where 3 and 6 km differ:
6 km must change some decisions, and a setting of 3 km none. Exit code 1 if not (run 049 stops there)."""
import json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")); sys.path.insert(0, os.path.join(R, "simulator")); os.chdir(os.path.join(R, "simulator"))
from drone_sim import design as D
from drone_sim.mission_bridge import MissionAutopilot
class Sea:
    def is_land(self, *a): return False
class Polar:
    def best_vmg_angles(self, *a): return 0.9, 2.7
def go(km):
    d = D.load(os.path.join(R, "designs/revF_corrected_mission6_design.json")); assert d["autopilot"]["mission_margin_km"] == 6.0
    d["autopilot"].pop("mission_margin_km") if km is None else d["autopilot"].update(mission_margin_km=km)
    sc = json.load(open(os.path.join(R, "collab/runs_046/plan_B_wide.json"))); sc["waypoints"] = []; out = []
    for i in range(200):
        ap = MissionAutopilot(d, sc, Polar(), Sea(), lambda *a: None)
        s = dict(lat=49.70 + (i % 20)*0.007, lon=-6.65 + (i//20)*0.05, heading=70.0, cog=60.0, sog=0.6, soc=.8)
        out.append(round(ap.decide(1.8e9, s, dict(tws=7.0, twd=250.0, hs=1.0, df=1.0))["heading"], 3))
    return out
a, b, c = go(None), go(3.0), go(6.0); x, y = sum(p != q for p, q in zip(a, b)), sum(p != q for p, q in zip(a, c))
print(f"margin check: 3 km changes {x} of 200 decisions (want 0), 6 km changes {y} (want some)"); sys.exit(not (x == 0 and y > 0))
