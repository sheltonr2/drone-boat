import sys,json,copy,time,collections; sys.path.insert(0,'/home/claude/drone-boat/simulator')
from drone_sim import design as D
from drone_sim.sim import Voyage, prepare_design
from concurrent.futures import ProcessPoolExecutor
import random,datetime as dt
base=D.load('/home/claude/drone-boat/designs/revF_design.json')
B=json.load(open('/home/claude/drone-boat/collab/runs_043a/plan_B.json')); B.pop('detail_coast'); B.pop('watch_lines',None); B['provider']='synthetic'; B['max_days']=240; B['log_interval_min']=360.
def case(n):
    d=copy.deepcopy(base); s=copy.deepcopy(B)
    if n in('load','av25','av25s'): d['power']['sleep_w']+=.15+.042
    if n in('av25','av25s'): d['power']['autopilot_w']=2.25
    if n=='av25s': d['power']['panel_eff']*=.85; d['power']['solar_peak_w']*=.85
    if n=='nodcell': s['failures']={'comms_silent':{'per_day':.0022}}
    if n=='historical': s['failure_rate_set']='historical'
    if n=='nocredit':
        s['failure_rate_set']='historical'; d['electronics_protection']={}; d['rudder']['servo_rate_factor']=1.; d['wing']['tail_servo_rate_factor']=1.; d['wing']['tail_fail_free_share']=.5; d['structure']['wing_shape_factor']=1.; d['keel']['weed_catch_factor']=1.; d['keel']['weed_clear_per_day']=.15
    return d,s
def one(a):
    n,i=a; d,s=case(n); rnd=random.Random(i); s['seed']=5000+i
    s['start_time']=(dt.datetime(2024,5,1)+dt.timedelta(days=rnd.random()*19)).strftime('%Y-%m-%dT%H:%M:%S')
    r=Voyage(d,s,cache_dir='/home/claude/rev/cache',log=lambda *a:None).run()
    return n,i,r['outcome'],r['days'],r['stats']['min_soc'],sum('SAFE' in e['msg'] for e in r['events']),r['energy_in_wh'],r['energy_out_wh']
if __name__=='__main__':
    N=int(sys.argv[1]); names=sys.argv[2].split(',')
    prepare_design(base,'/home/claude/rev/cache',lambda *a:None); t=time.time(); out=[]
    with ProcessPoolExecutor(2) as ex: out=list(ex.map(one,[(n,i) for i in range(N) for n in names],chunksize=2))
    json.dump(out,open('/home/claude/rev/out_%s.json'%names[0],'w'))
    for n in names:
        R=[o for o in out if o[0]==n]; k=len(R); c=collections.Counter(o[2] for o in R)
        print(n,k,'arrive %.1f%%'%(100*sum(o[2] in('arrived_reporting','arrived_tracked') for o in R)/k),'reporting %.1f%%'%(100*c['arrived_reporting']/k),'SAFE %.1f%%'%(100*sum(o[4]<.25 for o in R)/k),dict(c),'in/out Wh/d %.0f/%.0f'%(sum(o[6] for o in R)/sum(o[3] for o in R),sum(o[7] for o in R)/sum(o[3] for o in R)))
    print('s',time.time()-t)
