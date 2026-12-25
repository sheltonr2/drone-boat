"""Tests the mission manager against ArduPilot's own Rover simulator (not run by run_tests.py: it needs ArduPilot built).
  git clone --recursive https://github.com/ArduPilot/ardupilot && cd ardupilot && ./waf configure --board sitl && ./waf rover
  git clone https://github.com/mavlink/c_library_v2
  python software/sitl_test.py <ardupilot folder> <c_library_v2 folder> [scenario ...]"""
import os, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(HERE, "boat", "lib"); AP, MAV = map(os.path.abspath, sys.argv[1:3])
exe = os.path.join(tempfile.mkdtemp(), "sitl_run")
subprocess.run(["g++", "-std=c++17", "-O2", *(os.path.join(LIB, p) for p in ("mission_core/src/mission_core.cpp", "mission_link/src/mission_link.cpp", "dronemsg/src/dronemsg.cpp", "mission_link/test/sitl_run.cpp")),
                *("-I" + os.path.join(LIB, p) for p in ("mission_core/src", "mission_link/src", "dronemsg/src")), "-isystem", MAV, "-o", exe], check=True)
SC = sys.argv[3:] or ["beat", "battery", "storm", "silent", "land"]; ok = True
D = os.path.join(AP, "Tools/autotest/default_params")
for s in SC:
    home = "49.90,-7.05,0,90" if s == "land" else "49.30,-6.30,0,0"; w = tempfile.mkdtemp()
    p = subprocess.Popen([os.path.join(AP, "build/sitl/bin/ardurover"), "--model", "sailboat", "--speedup", "60" if s in ("land", "silent") else "20", "-w", "--home", home, "--defaults", f"{D}/rover.parm,{D}/sailboat.parm,{HERE}/boat/autopilot/rover_sailboat.param"],
                         cwd=w, stdout=open(os.path.join(w, "log"), "w"), stderr=subprocess.STDOUT)
    try:
        print(s, flush=True); time.sleep(1); ok &= subprocess.run([exe, "5760", os.path.join(LIB, "mission_core/data/seamask.bin"), s]).returncode == 0
    finally: p.kill(); p.wait(); time.sleep(1)
print("ALL PASSED" if ok else "SOME FAILED"); sys.exit(not ok)
