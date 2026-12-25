"""Builds the boat's coastline mask, data/seamask.bin: a bit per cell, 1 = land (or reef, charted hazard or shallow).
  python make_seamask.py <folder with ne_10m_land.geojson and ne_10m_minor_islands.geojson>
Fine regions (about 170 m cells) come from the simulator's detailed coastlines (docs/data/coast/detail_*_v2.json), the
rest of the North Atlantic (0.05 deg cells) from Natural Earth 1:10m (public domain). A cell counts as land if ANY part of
it touches land, so the mask errs on the safe side: up to one cell too much land, never too little.

Format, little-endian: "SMK1", uint8 regions, 3 pad; then per region int32 lat0, lon0, dlat, dlon (1e-7 deg), uint16 rows,
cols, uint32 offset; then the bitmaps, row by row from the south, bit 0 first. The first region that holds a point answers.
Outside every region the answer is "land", so a bad position can never look like open sea."""
import json, math, os, struct, sys
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); COAST = os.path.join(HERE, *[".."]*4, "docs", "data", "coast")
# Rocks the detailed coastlines miss: no free chart they were built from has them (found by test_mission.cpp, 25 Dec 2026).
# (name, points along the hazard as (lat, lon), radius km). Positions from collab/runs_043a/plan_B.json "watch_lines".
EXTRA = [("Wolf Rock", [(49.945, -5.812), (49.945, -5.804)], 0.5), ("Seven Stones", [(50.055, -6.13), (50.06, -6.072)], 0.8),
         ("Runnelstone", [(50.025, -5.665), (50.02, -5.672)], 0.4), ("Low Lee", [(50.09, -5.52)], 0.3), ("Mountamopus", [(50.085, -5.47)], 0.3)]
def capsules():
    for _, pts, r in EXTRA:
        for (a, b), (c, d) in zip(pts, pts[1:] or pts):
            n = max(1, int(math.hypot((c - a)*111.2, (d - b)*71)/(r/2)))
            for k in range(n + 1):
                la, lo = a + (c - a)*k/n, b + (d - b)*k/n
                yield [(lo + r/71.4*math.sin(t*math.pi/8), la + r/111.2*math.cos(t*math.pi/8)) for t in range(16)]
S = 3  # drawn at 3x, then any touched sub-cell makes the cell land

def raster(polys, lat0, lon0, dlat, dlon, rows, cols):
    """polys: list of (outer ring, holes), rings as (lon, lat)."""
    img = Image.new("1", (cols*S, rows*S)); d = ImageDraw.Draw(img)
    px = lambda ring: [((x - lon0)/dlon*S, (y - lat0)/dlat*S) for x, y, *_ in ring]
    for outer, holes in polys:
        p = px(outer)
        if len(p) < 2: continue
        d.polygon(p, fill=1)
        for h in holes: d.polygon(px(h), fill=0)
        for ring in [outer] + holes: d.line(px(ring) + px(ring)[:1], fill=1, width=4)
        for x, y in p: d.point((x, y), fill=1)
    a = np.asarray(img, dtype=bool)
    return a.reshape(rows, S, cols, S).any(axis=(1, 3))

regions = []
for name in ("cornwall", "hatteras", "carib"):
    j = json.load(open(os.path.join(COAST, f"detail_{name}_v2.json")))
    for a, b, c, e in j["boxes"]:
        st = 0.0015; rows, cols = math.floor((b - a)/st), math.floor((e - c)/st)
        regions.append((name, a, c, st, st, raster([(r, []) for r in j["polygons"] + (list(capsules()) if name == "cornwall" else [])], a, c, st, st, rows, cols)))
polys = []
for f in ("ne_10m_land", "ne_10m_minor_islands"):
    for ft in json.load(open(os.path.join(sys.argv[1], f + ".geojson")))["features"]:
        g = ft["geometry"]; mp = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for rings in mp:
            xs = [p[0] for p in rings[0]]; ys = [p[1] for p in rings[0]]
            if max(xs) < -99 or min(xs) > 13 or max(ys) < -1 or min(ys) > 67: continue
            polys.append((rings[0], rings[1:]))
regions.append(("north_atlantic", 0.0, -98.0, 0.05, 0.05, raster(polys, 0.0, -98.0, 0.05, 0.05, 1320, 2200)))
head = b"SMK1" + bytes([len(regions), 0, 0, 0]); off = len(head) + 24*len(regions); table = body = b""
for name, a, c, dla, dlo, m in regions:
    bits = np.packbits(m.ravel(), bitorder="little").tobytes()
    table += struct.pack("<iiiiHHI", round(a*1e7), round(c*1e7), round(dla*1e7), round(dlo*1e7), *m.shape, off + len(body))
    body += bits; print(f"{name:15s} {m.shape[0]} x {m.shape[1]} cells, {len(bits)/1024:.0f} KB, {100*m.mean():.1f}% land")
os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
open(os.path.join(HERE, "data", "seamask.bin"), "wb").write(head + table + body); print("total", len(head + table + body)//1024, "KB")
