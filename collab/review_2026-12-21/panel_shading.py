import sys,math,numpy as np; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from solar_estimate import sun
# panels (x aft, y port, z): 380x250 centred in each bay, z .235
P=[(x,y,.235) for x0 in (.86,1.28) for x in np.linspace(x0-.19,x0+.19,12) for y in np.linspace(-.125,.125,8)]
P=np.array(P); pid=np.repeat([0,1],96)
def frac(lat,doy,hdg,wing_from_centre):
    a=math.radians(wing_from_centre); c=np.array([math.cos(a),math.sin(a),0])   # chord dir aft from mast
    m=np.array([.6,0,0]); nrm=np.array([-c[1],c[0],0]); tot=[0,0];sh=[0,0];any_=[0,0]
    for h in np.arange(3,22,.25):
        al,az=sun(lat,doy,h)
        if al<.05: continue
        rel=az-math.radians(hdg)   # clockwise from bow
        s=np.array([-math.cos(rel)*math.cos(al),-math.sin(rel)*math.cos(al),math.sin(al)])  # aft,port,up
        w=math.sin(al)
        den=s@nrm
        for k in (0,1):
            q=P[pid==k]
            if abs(den)<1e-6: hit=np.zeros(len(q),bool)
            else:
                t=((m-q)@nrm)/den; X=q+t[:,None]*s; u=(X-m)@c; z=X[:,2]
                hit=(t>0)&(u>-.082)&(u<.293)&(z>.3)&(z<1.1)
                # tail fin at r .576-.696 z .3-.5
                hit|=(t>0)&(u>.576)&(u<.696)&(z>.3)&(z<.5)
            f=hit.mean(); tot[k]+=w; sh[k]+=w*f; any_[k]+=w*(f>.03)
    return [sh[k]/tot[k] for k in (0,1)],[any_[k]/tot[k] for k in (0,1)]
for lab,lat,doy,h in (('June 42N hdg 70',42,166,70),('Aug 49N hdg 80',49,225,80),('Oct 49.7N hdg 80',49.7,288,80),('Oct hdg 260',49.7,288,260)):
    r=[frac(lat,doy,h,w) for w in range(-90,91,15)]
    A=np.array([x[0] for x in r]);B=np.array([x[1] for x in r])
    print(lab,'mean area shaded fwd/aft',A.mean(0).round(2),'max',A.max(0).round(2),'share of beam energy time with ANY shade',B.mean(0).round(2))
