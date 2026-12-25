"""Does the boat's mission manager decide like the simulator's own autopilot? Two checks, on made-up weather (no downloads):
1. 20,000 random situations off Cornwall, Hatteras and mid-ocean: the same heading and the same action?
2. whole voyages, paired: identical tracks with "match"; then "boat" (its own mask, table and escape rule) against the original.
  python collab/runs_047/match_test.py [voyages]"""
import copy, json, os, random, sys
from concurrent.futures import ProcessPoolExecutor
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")); sys.path.insert(0, os.path.join(R, "simulator"))
from drone_sim import design as D
from drone_sim.sim import Voyage, prepare_design
CACHE = os.environ.get("CACHE", "cache"); quiet = lambda *a: None
def des(how):
    d = D.load(os.path.join(R, "designs/revF_corrected_design.json"))
    if how: d["autopilot"]["mission_core"] = how
    return d
def scen(seed):
    s = json.load(open(os.path.join(R, "collab/runs_046/plan_B_wide.json"))); rnd = random.Random(seed)
    s.update(provider="synthetic", max_days=240, log_interval_min=360., seed=9000 + seed, start_time=f"2024-05-{1 + int(rnd.random()*19):02d}T{int(rnd.random()*24):02d}:00:00")
    s["detail_coast"] = [os.path.join(R, p) for p in s["detail_coast"]]; return s
def voyage(a):
    how, i = a; r = Voyage(des(how), scen(i), cache_dir=CACHE, log=quiet).run()
    return how, i, r["outcome"], r["days"], r["end"], r["stats"]
if __name__ == "__main__":
    os.chdir(os.path.join(R, "simulator")); prepare_design(des(""), CACHE, quiet); prepare_design(des("match"), CACHE, quiet); prepare_design(des("boat"), CACHE, quiet)
    a, b = (Voyage(des(h), scen(1), cache_dir=CACHE, log=quiet) for h in ("", "match")); a.t0 = b.t0 = 0; b.ap._vmg_cache = a.ap._vmg_cache   # the angle cache keeps the first wind it saw in each band
    rnd = random.Random(3); n = diff = 0; act = {}
    boxes = [(49.2, 50.5, -7.4, -3.9), (34.8, 36.0, -76.2, -74.5), (38, 47, -60, -15)]
    while n < 20000:
        z = boxes[n % 3]; la, lo = rnd.uniform(*z[:2]), rnd.uniform(*z[2:])
        if a.land.is_land(la, lo): continue
        s = dict(lat=la, lon=lo, heading=rnd.uniform(0, 360), cog=rnd.uniform(0, 360), sog=rnd.uniform(0, 1.4), stw=.5, soc=rnd.uniform(.3, 1), leak_alarm=False)
        e = dict(tws=rnd.uniform(1, 28), twd=rnd.uniform(0, 360), hs=rnd.uniform(0, 6), df=1.0); wp = rnd.randrange(5); out = []
        for v in (a, b): v.ap.tack = None
        # a fresh route for each case, so both start with no tack and the same waypoint
        a.ap.wp = 0; a.ap.route = [tuple(p) for p in scen(1)["waypoints"][wp:]] + [(49.7, -5.2)]; a.ap.mode = "sail"
        if hasattr(b.ap, "h"): b.ap.L.mc_free(b.ap.h)
        import ctypes as C
        pts = [x for p in a.ap.route for x in p]; b.ap.h = b.ap.L.mc_new((C.c_double*len(pts))(*pts), len(a.ap.route), b.ap.fn, None, 0, 20.0, 0, 0); b.ap.mode = "sail"; b.ap.wp = 0
        x, y = a.ap.decide(0, dict(s), e), b.ap.decide(0, dict(s), e); n += 1
        if b.ap.mode == "station": continue      # arrived: the simulator ends the voyage there, the boat starts holding
        d = abs((x["heading"] - y["heading"] + 180) % 360 - 180); same = d < 1e-3 and x["alpha_mode"] == y["alpha_mode"]
        diff += not same; act[b.ap.out.why] = act.get(b.ap.out.why, 0) + 1
        if not same and diff < 6: print("  differs", {k: round(v, 3) for k, v in s.items() if k != "leak_alarm"}, e, x, y, b.ap.out.why)
    print(f"1. {n} situations, {diff} decided differently; reasons seen {dict(sorted(act.items()))}")
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    if N == 0: print("OK" if not diff else "FAILED"); sys.exit(diff != 0)      # only the situations (run 048 checks the Windows build this way)
    with ProcessPoolExecutor(2) as ex: res = {(h, i): r for h, i, *r in ex.map(voyage, [(h, i) for i in range(N) for h in ("", "match", "boat")], chunksize=1)}
    near = lambda x, y: x[0] == y[0] and x[1] == y[1] and x[3] == y[3] and all(abs(x[2][k] - y[2][k]) < 1e-9 for k in ("lat", "lon"))
    same = sum(near(res["", i], res["match", i]) for i in range(N)); ok = lambda h: sum(res[h, i][0] in ("arrived_reporting", "arrived_tracked") for i in range(N))
    print(f"2. {N} voyages: 'match' identical to the simulator's autopilot in {same}; arrived: simulator {ok('')}, match {ok('match')}, boat {ok('boat')}")
    for i in range(N):
        if not near(res["", i], res["match", i]): print("  ", i, res["", i], res["match", i])
    import collections; [print("  ", h or "simulator", dict(collections.Counter(res[h, i][0] for i in range(N)))) for h in ("", "match", "boat")]
    print("   days", [(res["", i][1], res["boat", i][1]) for i in range(min(N, 8))])
