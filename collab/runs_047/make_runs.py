"""Run 047: the worst case. The autopilot at 2.25 W AND no untested credits, together (run 046 had them apart).
Same route, seeds and weather as run 046, so it pairs with it. Not an adopted design."""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
d = json.load(open(os.path.join(ROOT, "designs/revF_corrected_nocredit_design.json"), encoding="utf-8"))
d["name"] += " - autopilot 2.25 W"; d["power"]["autopilot_w"] = 2.25
json.dump(d, open(os.path.join(ROOT, "designs/revF_corrected_worst_design.json"), "w", encoding="utf-8"), indent=1)
s = open(os.path.join(ROOT, "simulator/run_046.bat"), newline="").read().replace("\r\n", "\n").split("\n")
i = next(k for k, l in enumerate(s) if l.startswith("echo RUN 3 of 5")); j = next(k for k in range(i, len(s)) if s[k] == ")")
job = "\n".join(s[i:j+1]).replace("RUN 3 of 5: corrected, no untested credits", "RUN 1 of 1: worst case, 2.25 W autopilot and no untested credits") \
    .replace("==== RUN: corrected, no untested credits ====", "==== RUN: worst case ====").replace("revF_corrected_nocredit_design", "revF_corrected_worst_design") \
    .replace("plan046_2021-2025_nocredit", "plan047_2021-2025_worst")
head = "\n".join(s[:next(k for k, l in enumerate(s) if l.startswith("echo RUN 1 of 5"))]).replace("Run 046: plan B with the corrected simulator - 5 Monte Carlo runs, about 12 to 18 hours", "Run 047: the worst case - 1 Monte Carlo run, about 3 hours") \
    .replace("Written by collab/runs_046/make_runs.py (22 Dec 2026)", "Written by collab/runs_047/make_runs.py (25 Dec 2026)").replace("Run 046: plan B with the corrected simulator", "Run 047: the worst case") \
    .replace("5 Monte Carlo runs of 1250 voyages, about 3 h each", "1 Monte Carlo run of 1250 voyages, about 3 h").replace("046", "047")
e = next(k for k, l in enumerate(s) if "ALL DONE" in l)      # skip run 046's other jobs
tail = "\n".join(s[e-2:]).replace("046", "047")
out = (head + "\n" + job + "\n" + tail).replace("run_log_046", "run_log_047")
assert "046" not in out.replace("runs_046", ""), out
assert out.count("drone_sim.cli mc") == 1, "one run only"
open(os.path.join(ROOT, "simulator/run_047.bat"), "w", newline="\r\n").write(out)
