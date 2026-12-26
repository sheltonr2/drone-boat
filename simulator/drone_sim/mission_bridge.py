"""Sails the simulated boat with the real mission manager (software/boat/lib/mission_core), compiled for the PC.
Autopilot key "mission_core" (off by default; added 25 Dec 2026):
  "match": same settings as this simulator's own autopilot and its coastline, to prove the two decide alike;
  "boat":  as it will run at sea: its own coastline mask and sailing-angle table, the escape rule, storm hysteresis.
Needs g++ or clang++ (the library is compiled once into the temp folder)."""
import ctypes as C, hashlib, os, shutil, subprocess, tempfile
from .autopilot import Autopilot

LIB = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "software", "boat", "lib"))
MODES = ["sail", "sail+thrust", "station", "drift", "safe"]
LANDFN = C.CFUNCTYPE(C.c_int, C.c_double, C.c_double)


class CNav(C.Structure):
    _fields_ = [(k, C.c_double) for k in "now lat lon sog cog heading tws twd soc up down".split()] + \
               [(k, C.c_int) for k in "gps_ok wind_ok link_ok leak_low leak_high flooding".split()]


class COut(C.Structure):
    _fields_ = [(k, C.c_double) for k in ("heading", "leg_lat", "leg_lon")] + \
               [(k, C.c_int) for k in "action why mode wp heartbeat pump".split()] + [("faults", C.c_uint)]


_lib = None
def lib():
    global _lib
    if _lib: return _lib
    src = [os.path.join(LIB, p) for p in ("mission_core/src/mission_core.cpp", "mission_core/test/mission_capi.cpp", "dronemsg/src/dronemsg.cpp")]
    dep = src + [os.path.join(LIB, "mission_core/src", h) for h in ("mission_core.h", "vmg_table.h")]
    tag = hashlib.sha1(b"".join(open(p, "rb").read() for p in dep)).hexdigest()[:12]
    # Windows without a compiler: a copy built elsewhere for exactly these sources (the name carries their hash; not in the repo).
    #   python -m ziglang c++ -target x86_64-windows-gnu -std=c++17 -O2 -shared -s -D_USE_MATH_DEFINES <sources, -I as below> -o ...
    dll = os.path.join(LIB, "mission_core", "bin", f"mission_core_{tag}.dll"); win = os.name == "nt" and os.path.exists(dll)
    so = dll if win else os.path.join(tempfile.gettempdir(), f"mission_core_{tag}.so")
    if not os.path.exists(so):
        cxx = shutil.which("g++") or shutil.which("clang++")
        if not cxx: raise RuntimeError(f"the mission manager needs g++ or clang++, or {dll}")
        tmp = f"{so}.{os.getpid()}"
        subprocess.run([cxx, "-std=c++17", "-O2", "-shared", "-fPIC", *src, "-I" + os.path.join(LIB, "mission_core/src"),
                        "-I" + os.path.join(LIB, "dronemsg/src"), "-o", tmp], check=True); os.replace(tmp, so)
    L = C.CDLL(so); L.mc_new.restype = C.c_void_p
    L.mc_new.argtypes = [C.POINTER(C.c_double), C.c_int, LANDFN, C.c_char_p, C.c_int, C.c_double, C.c_int, C.c_int]
    L.mc_step.argtypes = [C.c_void_p, C.POINTER(CNav), C.POINTER(COut), C.c_int]
    L.mc_mode.argtypes = [C.c_void_p, C.c_int, C.POINTER(CNav)]; L.mc_hold.argtypes = [C.c_void_p] + [C.c_double]*3
    L.mc_margin.argtypes = [C.c_void_p, C.c_double]; L.mc_free.argtypes = [C.c_void_p]; _lib = L
    return L


class MissionAutopilot(Autopilot):
    def __init__(self, design, scenario, polar, land, log_event):
        super().__init__(design, scenario, polar, land, log_event)
        self.how = design["autopilot"]["mission_core"]; self.L = lib(); boat = self.how == "boat"
        pts = [x for p in self.route for x in p]; self.fn = LANDFN(lambda a, b: int(land.is_land(a, b)))
        self.mask = open(os.path.join(LIB, "mission_core/data/seamask.bin"), "rb").read() if boat else None
        self.h = self.L.mc_new((C.c_double*len(pts))(*pts), len(self.route), self.fn, self.mask, len(self.mask or b""),
                               18.0 if boat else self.ap["storm_tws_ms"], int(boat), 0)
        if self.ap.get("mission_margin_km") is not None: self.L.mc_margin(self.h, self.ap["mission_margin_km"])   # off by default (26 Dec 2026)
        self.boat = boat; self.out = COut(); self.whys = {}
        if self.mode == "station": self.L.mc_hold(self.h, *self.station, self.station_r*1000)
        elif self.mode != "sail": self.L.mc_mode(self.h, MODES.index(self.mode), C.byref(CNav(gps_ok=1)))

    def __del__(self):
        if getattr(self, "h", None): self.L.mc_free(self.h); self.h = None

    def apply_command(self, *a):
        raise NotImplementedError("simulated shore commands are not wired to the mission manager; test_comms.cpp and test_mission.cpp cover them")

    def decide(self, t, s, env):
        up, dn = (0.0, 0.0) if self.boat else self.vmg_angles(env["tws"], env["hs"], env["df"])
        n = CNav(now=t - 1.5e9, lat=s["lat"], lon=s["lon"], sog=s.get("sog", 0.0), cog=s.get("cog") or 0.0, heading=s["heading"], tws=env["tws"], twd=env["twd"],
                 soc=s["soc"], up=up, down=dn, gps_ok=1, wind_ok=1, link_ok=1, flooding=int(bool(s.get("flooding"))))
        self.L.mc_step(self.h, C.byref(n), C.byref(self.out), 1); o = self.out
        if MODES[o.mode] != self.mode: self.event(t, "mode", f"Mission manager: {self.mode} -> {MODES[o.mode]}")
        if o.wp != self.wp: self.event(t, "nav", f"Reached or passed waypoint {o.wp}")
        self.mode, self.wp = MODES[o.mode], o.wp; self.whys[o.why] = self.whys.get(o.why, 0) + 1
        if o.action == 0:
            return dict(heading=s["heading"], alpha_mode="feather", thruster=False, steering=self.mode == "station")
        return dict(heading=o.heading, alpha_mode="feather" if o.action == 2 else "best", thruster=False, steering=True)
