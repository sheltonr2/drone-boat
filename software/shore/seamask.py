"""Shore-side coastline check for commands, from the simulator's detailed coastlines (docs/data/coast/detail_*_v2.json:
OpenStreetMap coast and reefs, NOAA chart hazards, EMODnet shallows). Standard library only.

The boat makes its own check; this one catches a mistake before it is signed and sent, and finds a meeting point at sea.
Coverage is only inside the files' boxes (the Virgin Islands, Cornwall and Scilly, Hatteras). Outside them
covered() is False and nothing can be said.
"""
import glob, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "docs", "data", "coast"))
CELL = 0.02  # degrees, for the segment index
KM_LAT = 111.32


class SeaMask:
    def __init__(self, coast_dir=DEFAULT_DIR, pattern="detail_*_v2.json"):
        self.boxes, self.polys, self.cells = [], [], {}
        for fn in sorted(glob.glob(os.path.join(coast_dir, pattern))):
            with open(fn) as f: d = json.load(f)
            self.boxes += [tuple(b) for b in d["boxes"]]  # (lat0, lat1, lon0, lon1)
            for ring in d["polygons"]:
                if len(ring) < 3: continue
                lo = [p[0] for p in ring]; la = [p[1] for p in ring]
                i = len(self.polys); self.polys.append((ring, min(la), max(la), min(lo), max(lo)))
                for a, b in zip(ring, ring[1:] + ring[:1]):
                    for key in self._cells_of(a, b): self.cells.setdefault(key, []).append((i, a, b))

    @staticmethod
    def _cells_of(a, b):
        x0, x1 = sorted((a[0], b[0])); y0, y1 = sorted((a[1], b[1]))
        for cx in range(math.floor(x0 / CELL), math.floor(x1 / CELL) + 1):
            for cy in range(math.floor(y0 / CELL), math.floor(y1 / CELL) + 1):
                yield cx, cy

    def covered(self, lat, lon):
        return any(a <= lat <= b and c <= lon <= d for a, b, c, d in self.boxes)

    def on_land(self, lat, lon):
        """True inside any coast, reef, charted hazard or shallow-water polygon."""
        for ring, la0, la1, lo0, lo1 in self.polys:
            if la0 <= lat <= la1 and lo0 <= lon <= lo1 and _inside(ring, lon, lat): return True
        return False

    def km_to_land(self, lat, lon, within_km=5.0):
        """Distance to the nearest polygon edge, up to within_km (returns within_km if none is nearer)."""
        kx = KM_LAT * math.cos(math.radians(lat)); best = within_km
        r = within_km / KM_LAT / max(math.cos(math.radians(lat)), 0.2)
        seen = set()
        for cx in range(math.floor((lon - r) / CELL), math.floor((lon + r) / CELL) + 1):
            for cy in range(math.floor((lat - within_km / KM_LAT) / CELL), math.floor((lat + within_km / KM_LAT) / CELL) + 1):
                for i, a, b in self.cells.get((cx, cy), ()):
                    if (a[0], a[1], b[0], b[1]) in seen: continue
                    seen.add((a[0], a[1], b[0], b[1]))
                    d = _seg_km((lon - a[0]) * kx, (lat - a[1]) * KM_LAT, (b[0] - a[0]) * kx, (b[1] - a[1]) * KM_LAT)
                    if d < best: best = d
        return best

    def meeting_point(self, lat, lon, clearance_km=1.5, max_km=20.0, step_km=0.25):
        """The nearest point to (lat, lon) that is at sea with at least clearance_km to any land, reef or hazard.
        Returns dict(lat, lon, from_you_km, clearance_km) or None if none within max_km or outside coverage."""
        if not self.covered(lat, lon): return None
        kx = KM_LAT * math.cos(math.radians(lat)); r = 0.0
        while r <= max_km:
            best = None
            for k in range(1 if r == 0 else 72):
                th = math.radians(5 * k)
                la, lo = lat + r * math.cos(th) / KM_LAT, lon + r * math.sin(th) / kx
                if self.on_land(la, lo): continue
                c = self.km_to_land(la, lo, clearance_km + 1)
                if c >= clearance_km and (best is None or c > best["clearance_km"]):
                    best = dict(lat=round(la, 5), lon=round(lo, 5), from_you_km=round(r, 2), clearance_km=round(c, 2))
            if best: return best
            r += step_km
        return None


def _inside(ring, x, y):
    c = False; n = len(ring)
    for i in range(n):
        x1, y1 = ring[i]; x2, y2 = ring[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c


def _seg_km(px, py, bx, by):
    """Distance from P to the segment from the origin to B (all in km)."""
    L = bx * bx + by * by
    t = 0 if L == 0 else max(0.0, min(1.0, (px * bx + py * by) / L))
    return math.hypot(px - t * bx, py - t * by)


def km_between(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2); dl = math.radians(lon2 - lon1)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(a))
