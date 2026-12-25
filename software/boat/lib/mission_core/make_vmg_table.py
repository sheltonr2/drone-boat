"""Writes src/vmg_table.h: the best upwind and downwind sailing angles for each wind speed, from the simulator's speed model of
the current boat with light fouling and the sea a wind of that strength usually brings. Run from the simulator folder:
  python ../software/boat/lib/mission_core/make_vmg_table.py"""
import math, os, sys
sys.path.insert(0, os.getcwd())
from drone_sim import design as D
from drone_sim.sim import prepare_design
DES = "../designs/revF_corrected_design.json"
d = D.load(DES); polar = prepare_design(d, os.environ.get("CACHE", "cache"), lambda *a: None)["polar"]
tws = list(range(2, 23, 2)); up, dn = [], []
for w in tws:
    a, b = polar.best_vmg_angles(w, min(8.0, 0.021*w*w + 0.3), 1.3); up.append(math.degrees(a)); dn.append(math.degrees(b))
f = lambda v: ", ".join(f"{x:.0f}" for x in v)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "vmg_table.h"), "w").write(
    f"// Written by make_vmg_table.py from {os.path.basename(DES)}. Angles to the true wind, deg.\n#pragma once\n"
    f"static const int VMG_N = {len(tws)}; static const double VMG_TWS0 = {tws[0]}, VMG_STEP = 2;\n"
    f"static const float VMG_UP[] = {{{f(up)}}};\nstatic const float VMG_DOWN[] = {{{f(dn)}}};\n")
print(f(up)); print(f(dn))
