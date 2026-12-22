import sys,json,time,collections,random,os,datetime as dt; sys.path.insert(0,'/home/claude/drone-boat/simulator')
from drone_sim import design as D
from drone_sim.sim import Voyage, prepare_design
from concurrent.futures import ProcessPoolExecutor
R='/home/claude/drone-boat/'
C={'revF':('revF','../runs_043a/plan_B'),'corrected':('revF_corrected','plan_B_corrected'),'ap225':('revF_corrected_ap225','plan_B_corrected'),
 'nocredit':('revF_corrected_nocredit','plan_B_historical'),'wide':('revF_corrected','plan_B_wide'),'hours12':('revF_corrected_hours12','plan_B_corrected')}
def one(a):
    n,i=a; d=D.load(R+f'designs/{C[n][0]}_design.json'); s=json.load(open(R+f'collab/runs_046/{C[n][1]}.json')); s['provider']='synthetic'; s['max_days']=240; s['log_interval_min']=360.
    s['detail_coast']=[R+p for p in s['detail_coast']]; rnd=random.Random(i); s['seed']=7000+i
    s['start_time']=(dt.datetime(2024,5,1)+dt.timedelta(days=rnd.random()*19)).strftime('%Y-%m-%dT%H:%M:%S')
    r=Voyage(d,s,cache_dir='/home/claude/rev/cache',log=lambda *a:None).run()
    return n,i,r['outcome'],r['days'],r['stats']['min_soc'],r['energy_in_wh'],r['energy_out_wh']
if __name__=='__main__':
    os.chdir(R+'simulator')
    for n in C: prepare_design(D.load(R+f'designs/{C[n][0]}_design.json'),'/home/claude/rev/cache',lambda *a:None)
    N=int(sys.argv[1]); t=time.time()
    with ProcessPoolExecutor(2) as ex: out=list(ex.map(one,[(n,i) for i in range(N) for n in C],chunksize=1))
    json.dump(out,open('/home/claude/rev/out46.json','w'))
    for n in C:
        Q=[o for o in out if o[0]==n]; k=len(Q); c=collections.Counter(o[2] for o in Q); D_=sum(o[3] for o in Q)
        print(n,k,'arrive %.0f%%'%(100*sum(o[2] in('arrived_reporting','arrived_tracked') for o in Q)/k),'SAFE %.0f%%'%(100*sum(o[4]<.25 for o in Q)/k),dict(c),'days %.0f'%(D_/k),'Wh/d in/out %.0f/%.0f'%(sum(o[5] for o in Q)/D_,sum(o[6] for o in Q)/D_))
    print('s',time.time()-t)
