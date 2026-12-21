import sys,copy; sys.path.insert(0,'.')
from drone_sim import design as D, geometry as G
import numpy as np
d=D.load('../designs/revF_design.json')
def rep(l,B):
    s=B.stability_summary(); g=s['gz_curve']
    print(l,'mass %.2f AVS %.0f GM %.3f pinv %.3f'%(B.mass,s['avs_deg'],s['gm_m'],s['p_stay_inverted']),[int(1000*x) for x in g['gz'][::3]])
rep('intact',G.Boat(d))
e=copy.deepcopy(d); e['wing']['buoyant']=False; rep('wing flooded/no buoyancy (dry mass kept)',G.Boat(e))
# wing lost: remove rig mass and buoyancy
B=G.Boat(e); keep=[(n,m,p) for n,m,p in B.mass_items if n not in {r[0] for r in B.rig_items}]
B.mass_items=keep; B.mass=sum(m for _,m,_ in keep); B.cg=sum(m*p for _,m,p in keep)/B.mass; rep('whole rig lost',B)
# wing waterlogged with 5 kg
B=G.Boat(d); B.mass_items=B.mass_items+[('water in wing',3.0,np.array([.66,0,.7]))]; B.mass=sum(m for _,m,_ in B.mass_items); B.cg=sum(m*p for _,m,p in B.mass_items)/B.mass; rep('3 kg water soaked in wing, buoyancy kept',B)
