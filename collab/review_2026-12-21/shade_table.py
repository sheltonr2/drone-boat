"""Share of panel area the wing shades, by sun height, averaged over sun bearing and wing angle (-90..90 deg).
Same geometry as panel_shading.py. Feeds the simulator's power key "panel_shading"."""
import math, numpy as np
P = np.array([(x, y, .235) for x0 in (.86, 1.28) for x in np.linspace(x0-.19, x0+.19, 12) for y in np.linspace(-.125, .125, 8)])
m = np.array([.6, 0, 0]); out = []
for el in (3, 10, 20, 30, 40, 50, 60, 70, 80):
    al = math.radians(el); f = np.zeros(2); n = 0
    for az in range(0, 360, 10):
        r = math.radians(az); s = np.array([-math.cos(r)*math.cos(al), -math.sin(r)*math.cos(al), math.sin(al)])
        for w in range(-90, 91, 10):
            a = math.radians(w); c = np.array([math.cos(a), math.sin(a), 0]); nrm = np.array([-c[1], c[0], 0]); den = s @ nrm
            n += 1
            if abs(den) < 1e-6: continue
            t = ((m-P) @ nrm)/den; X = P+t[:, None]*s; u = (X-m) @ c; z = X[:, 2]
            hit = (t > 0) & (((u > -.082) & (u < .293) & (z > .3) & (z < 1.1)) | ((u > .576) & (u < .696) & (z > .3) & (z < .5)))
            f += (hit[:96].mean(), hit[96:].mean())
    f /= n; out.append([el, round(float(f.mean()), 3)]); print(el, f.round(3))
print(out)
