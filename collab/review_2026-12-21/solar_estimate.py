import math,numpy as np
# deck bays guess read from design.py below; shading by wing plate + boom, sun position by date
def sun(lat,doy,h):
    d=math.radians(23.45*math.sin(math.radians(360*(284+doy)/365))); H=math.radians(15*(h-12)); p=math.radians(lat)
    s=math.sin(p)*math.sin(d)+math.cos(p)*math.cos(d)*math.cos(H); alt=math.asin(s)
    az=math.atan2(-math.sin(H)*math.cos(d),(math.sin(d)-s*math.sin(p))/math.cos(p)); return alt,az%(2*math.pi)
def clearday(lat,doy,kt):
    t=0
    for h in np.arange(0,24,.25):
        a,_=sun(lat,doy,h)
        if a>0:t+=1361*math.sin(a)*.25
    return t*kt
if __name__=='__main__':
    A=.1175*.17; der=.93*.95*.98*0.97
    for lab,lat,doy,kt in (('Jul 45N',45,196,.48),('mid-Aug 49.5N',49.5,227,.45),('mid-Sep',49.5,258,.42),('mid-Oct',49.5,288,.38),('mid-Nov',49.5,319,.33)):
        G=clearday(lat,doy,kt); e=G*A*der
        print(lab,'GHI %.1f kWh/m2'%(G/1000),'harvest %.0f Wh'%e,'with 15%% shade %.0f'%(e*.85))
    print('load modelled Wh/day',24*(1.35+.04*(180+150*2)/3600))
