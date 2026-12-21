import sys,math,json; sys.path.insert(0,'.')
from drone_sim import design as D, geometry as G, vpp as V
import numpy as np
d=D.load('../designs/revF_design.json'); B=G.Boat(d); st=B.stability_summary()
base_foil=V._foil; base_fr=V.VPP.forces
def run(label,cdw=0.009,foul_foils=False,rough=1.0):
    vp=V.VPP(B,st)
    def foil(wx,wy,area,ar,rho,cd0=0.009):
        c=cdw*(foil.df if foul_foils else 1.0)
        return base_foil(wx,wy,area,ar,rho,c)
    V._foil=foil
    out=[]
    for df in (1.0,1.44,2.5,4.0):
        foil.df=df
        for tws,hs in ((5,.75),(8,1.5),(10,2.0),(14,3.0)):
            tw=np.radians(np.arange(30,181,5.)); al=V.ALPHAS
            T,A=np.meshgrid(tw,al,indexing='ij')
            r=vp.solve(np.full(T.shape,float(tws)),T,np.full(T.shape,hs),V.tp_for(hs),A,np.full(T.shape,df))
            ok=r['ok']&r['rudder_ok']&(r['phi']<=vp.heel_limit)&~r['knock']
            u=np.where(ok,r['u'],-9); b=u.argmax(1); ub=u.max(1)
            leeway=np.degrees(np.arctan2(np.abs(np.take_along_axis(r['v'],b[:,None],1)[:,0]),np.abs(ub)))
            cm=np.cos(tw+np.radians(leeway))*np.hypot(ub,np.take_along_axis(r['v'],b[:,None],1)[:,0])
            i=np.where(tw>=np.radians(50))[0]; vm=cm.copy(); k=i[np.argmax(vm[i])]
            j=np.argmin(abs(tw-np.radians(90))); q=np.argmin(abs(tw-np.radians(150)))
            out.append((df,tws,round(math.degrees(tw[k])),round(float(ub[k]),2),round(float(leeway[k]),1),round(float(vm[k]),2),round(float(ub[j]),2),round(float(ub[q]),2),round(math.degrees(r['phi'][j,b[j]]),1)))
    print(label); print(' df tws bestTWA u_up leeway VMGup u90 u150 heel90')
    for o in out: print('  ',o)
run('as modelled'); run('foil cd0 0.018 (low Re)',0.018); run('foil cd0 .018 and fouling on foils too',0.018,True)
for u in (0.3,0.6,1.0): print('Re keel',u,u*.16/V.NU,'wing Re at 6 m/s',6*.375/1.5e-5)
print('cf hull @.6',V.friction_cf(.6,1.45))
