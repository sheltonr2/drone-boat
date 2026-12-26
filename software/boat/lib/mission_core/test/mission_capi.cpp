// A plain C interface to the mission manager, for the simulator (simulator/drone_sim/mission_bridge.py). Not used on the boat.
#include <string.h>
#include "mission_core.h"
using namespace mission;
typedef int (*LandFn)(double, double);
struct FnLand : Land { LandFn f = nullptr; bool land(double a, double b) const override { return f(a, b) != 0; } };
struct Box { Config cfg; FnLand fn; SeaMask mask; Mission* m = nullptr; };
extern "C" {
struct CNav { double now, lat, lon, sog, cog, heading, tws, twd, soc, up, down; int gps_ok, wind_ok, link_ok, leak_low, leak_high, flooding; };
struct COut { double heading, leg_lat, leg_lon; int action, why, mode, wp, heartbeat, pump; unsigned faults; };
void* mc_new(const double* route, int n, LandFn f, const unsigned char* mask, int mask_len, double storm_off, int escape, int settle) {
  Box* b = new Box; b->cfg.storm_off = storm_off; b->cfg.escape = b->cfg.corners = escape; b->cfg.settle_s = settle; if (!escape) b->cfg.gybe_hysteresis = b->cfg.margin_km = 0; b->fn.f = f;
  if (mask && !b->mask.begin(mask, mask_len)) { delete b; return nullptr; }
  b->m = new Mission(b->cfg, mask ? (const Land&)b->mask : (const Land&)b->fn);
  LatLon r[50]; for (int i = 0; i < n && i < 50; i++) r[i] = {route[2 * i], route[2 * i + 1]};
  b->m->start_new(r, n); return b;
}
void mc_margin(void* p, double km) {   // simulator trials of another distance to keep off land; call it straight after mc_new
  Box* b = (Box*)p; State s; b->m->save(s); delete b->m; b->cfg.margin_km = km;
  b->m = new Mission(b->cfg, b->mask.ok() ? (const Land&)b->mask : (const Land&)b->fn); b->m->restore(s);
}
void mc_free(void* p) { Box* b = (Box*)p; delete b->m; delete b; }
void mc_mode(void* p, int mode, const CNav* c) { dronemsg::Command k; memset(&k, 0, sizeof k); k.op = dronemsg::MODE; k.a.mode = mode; Nav n; n.gps_ok = c->gps_ok; n.pos = {c->lat, c->lon}; ((Box*)p)->m->apply(k, n); }
void mc_hold(void* p, double la, double lo, double r) { dronemsg::Command k; memset(&k, 0, sizeof k); k.op = dronemsg::HOLD; k.a.hold.p = {(int)(la * 1e7), (int)(lo * 1e7)}; k.a.hold.radius_m = r; ((Box*)p)->m->apply(k, Nav()); }
void mc_step(void* p, const CNav* c, COut* o, int decide_now) {
  Mission& m = *((Box*)p)->m; Nav n; n.now = (uint32_t)c->now; n.pos = {c->lat, c->lon}; n.sog = c->sog; n.cog = c->cog; n.heading = c->heading; n.tws = c->tws; n.twd = c->twd;
  n.soc = c->soc; n.up = c->up; n.down = c->down; n.gps_ok = c->gps_ok; n.wind_ok = c->wind_ok; n.link_ok = c->link_ok; n.leak_low = c->leak_low; n.leak_high = c->leak_high; n.flooding = c->flooding;
  if (decide_now) m.reset_decision();
  Order r = m.step(n);
  *o = {r.heading, r.leg.lat, r.leg.lon, r.action, r.why, m.mode(), m.waypoint(), r.heartbeat, r.pump, r.faults};
}
}
