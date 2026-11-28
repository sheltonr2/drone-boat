"""'Meet me here': bring the boat to a point at sea near where you are standing.

Open /meet on a phone. "Use my location" fills in your position (the browser asks first; it works only over HTTPS or
on localhost). The server finds the nearest point at sea with a set clearance from any land, reef or charted hazard
(seamask.py), shows how far that is from you and from the boat with a rough arrival time, and on "Send" signs one
command message: SET_REPORT (hourly, so you see it coming and later commands get there quicker) and HOLD at that point.
The boat applies it at its next call. Then go out to it in a small boat: it can't come to a dock or a beach.
"""
import html, math, time
from seamask import km_between

SPEED_KMH = (1.5, 2.5, 3.5)  # slow, typical, fast: the simulator's crossing averages about 2 km/h; downwind in the trades is quicker


def latest_report(store):
    r = store.q("select time, lat, lon, mode from report order by id desc limit 1")
    return dict(zip(("time", "lat", "lon", "mode"), r[0])) if r else None


def plan(mask, store, lat, lon, clearance_km=1.5):
    """Everything the page shows: the meeting point (or why there is none), and distances and arrival times."""
    out = dict(you=(lat, lon), clearance_km=clearance_km)
    if not mask.covered(lat, lon):
        out["error"] = ("No detailed coastline here (the shore server has the Virgin Islands, Cornwall and Scilly, and Hatteras). "
                        "Pick a point at sea on a chart and send HOLD from the dashboard instead.")
        return out
    p = mask.meeting_point(lat, lon, clearance_km)
    if not p:
        out["error"] = f"No point at sea with {clearance_km} km clearance within 20 km of you."
        return out
    out["point"] = p
    b = latest_report(store)
    if b:
        d = km_between(b["lat"], b["lon"], p["lat"], p["lon"])
        n = max(2, int(d / 0.5))
        blocked = any(mask.on_land(b["lat"] + (p["lat"] - b["lat"]) * i / n, b["lon"] + (p["lon"] - b["lon"]) * i / n) for i in range(1, n))
        out["boat"] = dict(b, km=round(d, 1), hours=[round(d / v, 1) for v in SPEED_KMH[::-1]], blocked=blocked,
                           age_h=round((time.time() - b["time"]) / 3600, 1), bearing=round(_bearing(b["lat"], b["lon"], p["lat"], p["lon"])))
    return out


def _bearing(la1, lo1, la2, lo2):
    p1, p2, dl = math.radians(la1), math.radians(la2), math.radians(lo2 - lo1)
    return (math.degrees(math.atan2(math.sin(dl) * math.cos(p2), math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl))) + 360) % 360


def osm(lat, lon, z=12):
    return f"https://www.openstreetmap.org/?mlat={lat:.5f}&mlon={lon:.5f}#map={z}/{lat:.4f}/{lon:.4f}"


def page(pl=None, sent=None, css=""):
    e = html.escape
    o = [f"<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Meet the boat</title>"
         f"<style>{css} button{{font-size:17px;padding:10px 16px}} .big{{font-size:18px}}</style><h1>Meet the boat</h1>"]
    if sent:
        o.append(f"<p class=ok>Sent as command message {sent[0]} ({e(sent[1])}). The boat applies it at its next call, then reports hourly. "
                 "Watch the dashboard for &ldquo;applied&rdquo; and the track turning towards the point.</p><p><a href='/'>Dashboard</a></p>")
        return "".join(o)
    o.append("""<form method=get action='/meet' id=f>
<p><button type=button onclick="loc()">Use my location</button> <span id=msg></span></p>
<p>Latitude <input name=lat id=lat size=10 inputmode=decimal value='LATV'> Longitude (W negative) <input name=lon id=lon size=11 inputmode=decimal value='LONV'></p>
<p>Clearance from land, reefs and hazards <select name=clear><option>1.0</option><option selected>1.5</option><option>2.0</option><option>3.0</option></select> km
<button>Find a meeting point</button></p></form>
<script>function loc(){var m=document.getElementById('msg');if(!navigator.geolocation){m.textContent='no location on this browser';return}
m.textContent='finding you...';navigator.geolocation.getCurrentPosition(function(p){document.getElementById('lat').value=p.coords.latitude.toFixed(5);
document.getElementById('lon').value=p.coords.longitude.toFixed(5);m.textContent='±'+Math.round(p.coords.accuracy)+' m';document.getElementById('f').submit()},
function(er){m.textContent='location refused or unavailable (needs https): type it in'},{enableHighAccuracy:true,timeout:20000})}</script>""")
    you = (pl or {}).get("you")
    o[-1] = o[-1].replace("LATV", f"{you[0]:.5f}" if you else "").replace("LONV", f"{you[1]:.5f}" if you else "")
    if pl:
        if "error" in pl:
            o.append(f"<p class=bad>{e(pl['error'])}</p>")
        else:
            p = pl["point"]
            o.append(f"<h2>Meeting point</h2><p class=big><a href='{osm(p['lat'], p['lon'])}'>{p['lat']:.5f}, {p['lon']:.5f}</a></p>"
                     f"<p>{p['from_you_km']} km from you, at least {p['clearance_km']} km from land, reefs and charted hazards.</p>")
            b = pl.get("boat")
            if b:
                lo, mid, hi = b["hours"]
                o.append(f"<p>The boat was {b['km']} km away (bearing {b['bearing']}° to the point) at its last report, {b['age_h']} h ago. "
                         f"Straight-line arrival about <b>{mid:.0f} h</b> (between {lo:.0f} and {hi:.0f} h). Upwind against the trades it can take much longer.</p>")
                if b["blocked"]:
                    o.append("<p class=bad>The straight line from the boat crosses land, reefs or charted hazards: the boat has to go round, "
                             "so it will take longer. Check the way on a chart, or pick a meeting point on the boat's side of the islands.</p>")
            else:
                o.append("<p>No report from the boat yet, so no arrival time.</p>")
            o.append(f"""<form method=post action='/meet'><input type=hidden name=lat value={p['lat']}><input type=hidden name=lon value={p['lon']}>
<p>Hold within <select name=radius><option>500</option><option selected>1000</option><option>2000</option></select> m,
reports every <select name=minutes><option selected>60</option><option>30</option><option>120</option><option>240</option></select> min.
<label><input type=checkbox name=photo value=1 checked> and send a photo now</label></p>
<p><button>Send to the boat</button></p></form>
<p><small>The boat makes its own coastline check too and rejects a point it thinks is on land. Go out to it by boat; don't bring it in to the shore.</small></p>""")
    o.append("<p><a href='/'>Dashboard</a></p>")
    return "".join(o)


def commands(f):
    lat, lon = float(f["lat"]), float(f["lon"])
    c = [("SET_REPORT", dict(minutes=int(f.get("minutes", 60)))), ("HOLD", dict(lat=lat, lon=lon, radius_m=int(f.get("radius", 1000))))]
    if f.get("photo"): c.append(("PHOTO", dict(kind=0, stored=0, max_bytes=10000)))
    return c
