"""Sound boats (failures off) released 12-35 km south of Scilly on real September 2021 wind, sun and waves (ERA5, WAVERYS), with a
MADE-UP tide: the PC's current files are too big to copy. Written 26 Dec 2026 after run 048 put a sound boat on Scilly.
Needs the 202109 era5 and wav folders of the bulk cache in $BULK. Cases: sim (the simulator's autopilot) or boat:<margin km>.
Usage: python collab/runs_048/tide_test.py 500 sim,boat:3,boat:6 0.7 out.json"""
import sys, os, json, math, random, datetime as dt, multiprocessing as mp
OUT=os.path.abspath(sys.argv[4]) if len(sys.argv)>4 else None
SIM=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","simulator"); sys.path.insert(0,SIM); os.chdir(SIM)
from drone_sim import design as D, bulk
from drone_sim.sim import Voyage, prepare_design
B=os.environ["BULK"]
class P(bulk.BulkProvider):
    amp=0.7
    def values(self,lat,lon,t):
        got={}
        for s in ("era5","wav"):
            r=self._corners(s,lat,lon,t)
            if r: got.update(self._combine(*r))
        return got
    def sample(self,lat,lon,t):
        o=super().sample(lat,lon,t); d=t/86400
        a=self.amp*(1+0.35*math.cos(2*math.pi*d/14.77)); w=2*math.pi*t/(12.4206*3600)
        # ellipse, main axis NE-SW, fades offshore; plus a weak northward drift
        f=1.0 if lat>49.6 else max(0.5,1-(49.6-lat))
        m=a*f*math.cos(w); n=0.5*a*f*math.sin(w)
        o["cur_u"]=m*math.sin(math.radians(45))+n*math.cos(math.radians(45)); o["cur_v"]=m*math.cos(math.radians(45))-n*math.sin(math.radians(45))+0.05
        return o
CD=os.environ.get("CACHE","cache")
def one(a):
    mode,seed,amp=a; rnd=random.Random(seed)
    d=D.load("../designs/revF_corrected_mission_design.json")
    if mode=="sim": d["autopilot"].pop("mission_core")
    else: d["autopilot"]["mission_margin_km"]=float(mode.split(":")[1])
    r=rnd.uniform(12,35); b=math.radians(rnd.uniform(100,260)); la=49.92+r*math.cos(b)/111.2; lo=-6.34+r*math.sin(b)/(111.2*math.cos(math.radians(49.9)))
    t0=dt.datetime(2021,9,1)+dt.timedelta(hours=rnd.uniform(0,24*22))
    sc=json.load(open("../collab/plan_current.json")); sc.update(start=dict(lat=la,lon=lo),waypoints=[],start_time=t0.isoformat(timespec="seconds"),max_days=6,failures_enabled=False,seed=seed)
    p=P(B,log=lambda *x:None); p.amp=amp
    v=Voyage(d,sc,cache_dir=CD,log=lambda *x:None,provider=p,prepared=PREP.setdefault(mode,prepare_design(d,CD,lambda *x:None)))
    o=v.run(); return dict(seed=seed,mode=mode,amp=amp,out=o["outcome"],days=o["days"],soc=o["stats"]["min_soc"],end=o["end"],w=o["watch_min_km"]["scilly"],lp=o["watch_min_km"]["lizard_point"],start=(la,lo))
PREP={}
if __name__=="__main__":
    N=int(sys.argv[1]); S0=int(os.environ.get("SEED0","0")); modes=sys.argv[2].split(","); amps=[float(x) for x in sys.argv[3].split(",")]
    J=[(m,s,a) for a in amps for m in modes for s in range(S0,S0+N)]
    with mp.Pool(mp.cpu_count()) as pool: R=pool.map(one,J,chunksize=4)
    for a in amps:
        for m in modes:
            q=[r for r in R if r["amp"]==a and r["mode"]==m]
            print(f"tide {a} {m:8s} n={len(q)} aground={sum(r['out']=='aground' for r in q)} arrived={sum(r['out'].startswith('arr') for r in q)} <1km={sum(r['w'] is not None and r['w']<1 for r in q)} <3km={sum(r['w'] is not None and r['w']<3 for r in q)} days={sorted(r['days'] for r in q if r['out'].startswith('arr'))[len(q)//3:len(q)//3+1]}",flush=True)
    if OUT: json.dump(R,open(OUT,"w"))
