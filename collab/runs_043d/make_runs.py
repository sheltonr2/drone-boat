"""Run 043d (28 Nov 2026): what the science payload (docs/Science_Payload.md) costs in the simulator. Randolph:
"Don't commit to the additions but let's run them in the sim". So the payload lives only in these test designs;
designs/revF_design.json is unchanged.

Three payloads on Rev F, each on the decided eastbound plan with the 90 km approach (B90), same 1,000 launches and seeds
as 043c's Rev F B90, so every difference is paired:
  core   +0.12 kg, +1.2 Wh/day  barometer cup on the stern post, SST on the transom, science MCU and cable
  full   +0.30 kg, +1.6 Wh/day  core + HydroMoth on the hull side + duty-cycled dAISy with a whip on the stern post
  limit  +0.50 kg, +5.0 Wh/day  the payload rules' ceiling, half of it high on the stern post (worst case for stability)
and the core payload on the westbound backup, Mindelo 15 Nov-10 Dec to the Norman offing's holding point (paired with
043c). Not modelled: the drag of a flush transom boss (negligible) and any failure of the payload itself (by the rules
it can't stop the boat: own fuse, own switch, no new holes). Energy goes in as a constant extra load.
Run from the repo root: python collab/runs_043d/make_runs.py
"""
import copy, json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "collab", "east_west"))
import make_ew as EW
OUT = "collab/runs_043d"
base = json.load(open(os.path.join(ROOT, "designs", "revF_design.json")))
PAY = {
    "core": dict(w=1.2 / 24, items={"sci_barometer_cup": [0.03, 1.47, 0.0, 0.47], "sci_sst_transom_boss": [0.05, 1.52, 0.0, 0.03],
                                    "sci_mcu_switch_cable": [0.04, 1.10, 0.0, 0.16]}),
    "full": dict(w=1.6 / 24, items={"sci_barometer_cup": [0.03, 1.47, 0.0, 0.47], "sci_sst_transom_boss": [0.05, 1.52, 0.0, 0.03],
                                    "sci_mcu_switch_cable": [0.04, 1.10, 0.0, 0.16], "sci_hydromoth_hull_side": [0.10, 1.30, 0.0, 0.03],
                                    "sci_ais_receiver": [0.06, 1.10, 0.0, 0.16], "sci_ais_whip": [0.02, 1.47, 0.0, 0.90]}),
    "limit": dict(w=5.0 / 24, items={"sci_limit_stern_post": [0.25, 1.47, 0.0, 0.50], "sci_limit_box": [0.25, 1.10, 0.0, 0.16]}),
}
designs = {}
for k, p in PAY.items():
    d = copy.deepcopy(base)
    d["name"] = f"Rev F + science payload ({k}), simulator test only"
    d["revision_note"] = (f"TEST DESIGN for run 043d, not adopted: Rev F plus the '{k}' science payload of docs/Science_Payload.md, "
                          f"+{sum(v[0] for v in p['items'].values()):.2f} kg and +{p['w'] * 24:.1f} Wh/day as a constant load. " + d["revision_note"])
    d["equipment"].update(p["items"]); d["power"]["sleep_w"] = round(d["power"]["sleep_w"] + p["w"], 4)
    path = f"{OUT}/revF_science_{k}_design.json"
    json.dump(d, open(os.path.join(ROOT, path), "w"), indent=1); designs[k] = path

src = open(os.path.join(ROOT, "collab", "runs_043a", "make_runs.py")).read()
ns = {"os": os, "SIM": os.path.join(ROOT, "simulator"), "chr": chr}
exec(src[src.index("PY = r"):src.index("Y4, Y4W, TR")], ns)
Y4, TR = "2021,2022,2023,2024", EW.TROPICS_CSV
B90 = "collab/runs_043b/plan_B90.json"
MIN = "collab/runs_043c/ew_mindelo__norman_offing_ESE20.json"
names = []
for k in ("core", "full", "limit"):
    ns["E3"] = designs[k]
    ns["part"](f"043d_{k}_east", f"Run 043d: Rev F + {k} science payload, B90", [
        (f"Rev F + {k} payload: B90", B90, 1000, "2023-05-01", "2023-05-20", Y4, f"plan043d_2021-2024_revF_sci{k}_B90_v2", "")], False)
    names.append(f"043d_{k}_east")
ns["E3"] = designs["core"]
ns["part"]("043d_core_ew", "Run 043d: Rev F + core science payload, Mindelo to Norman ESE20", [
    ("Rev F + core payload: Mindelo 15 Nov-10 Dec -> norman_offing_ESE20", MIN, 1000, "2021-11-15", "2021-12-10", Y4,
     "ew043d_2021-2024_revF_scicore_mindelo_nov__norman_offing_ESE20_v2", TR)], True)
names.append("043d_core_ew")
W = ["@echo off", "REM Run 043d: what the science payload costs (docs/Science_Payload.md). Test designs only; Rev F unchanged.",
     "REM 4 runs, about 3 hours: three payloads on the eastbound B90 plan, then the core payload Mindelo to the BVI.", 'cd /d "%~dp0"',
     "echo ============================================================",
     "echo  Run 043d: science payload in the simulator - 4 runs, about 3 hours",
     "echo  core (+0.12 kg, +1.2 Wh/day), full (+0.30 kg, +1.6 Wh/day), limit (+0.5 kg, +5 Wh/day), core westbound",
     "echo  Started %date% %time%. Logs: collab\\run_log_043d_*.txt",
     "echo ============================================================"]
W += [f"call run_{n}.bat" for n in names]
W += ["echo.", "echo ============================================================", "echo  ALL DONE %date% %time%",
      "echo ============================================================"]
open(os.path.join(ROOT, "simulator", "run_043d.bat"), "w", newline="\r\n").write("\n".join(W) + "\n")
print("wrote", names, designs)
