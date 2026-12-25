// PC tests of the mission manager. Run from software/boat/lib: test_mission mission_core/data/seamask.bin
#include <math.h>
#include <stdio.h>
#include <string.h>
#include <vector>
#include "mission_core.h"
using namespace mission; using namespace dronemsg;
static int fails = 0, n_checks = 0;
#define CHECK(x) do { n_checks++; if (!(x)) { fails++; printf("FAIL line %d: %s\n", __LINE__, #x); } } while (0)

struct Open : Land { bool land(double, double) const override { return false; } };
struct Box : Land { double a, b, c, d; Box(double a, double b, double c, double d) : a(a), b(b), c(c), d(d) {}
  bool land(double la, double lo) const override { return la >= a && la <= b && lo >= c && lo <= d; } };
struct Ring : Land { LatLon c; double r; Ring(LatLon c, double r) : c(c), r(r) {}   // open water of radius r, land all round
  bool land(double la, double lo) const override { return distance_km({la, lo}, c) > r; } };

static Nav at(uint32_t t, double la, double lo, double twd, double tws = 8) {
  Nav n; n.now = t; n.gps_ok = n.wind_ok = n.link_ok = true; n.pos = {la, lo}; n.twd = twd; n.tws = tws; n.soc = 0.9; return n; }
static Order settle(Mission& m, Nav& n, uint32_t secs = 61) { Order o = m.step(n); n.now += secs; o = m.step(n); return o; }
static Order settle_at(Mission& m, Nav n) { return settle(m, n); }
static Command cmd(Op op) { Command c; memset(&c, 0, sizeof c); c.op = op; return c; }
static double off(double a, double b) { return fabs(wrap180(a - b)); }

int main(int argc, char** argv) {
  Open sea; Config cf; const LatLon R[] = {{42, -48}, {49.2, -7.2}, {49.3, -6.3}, {49.7, -5.2}};
  { // wind triangle: sailing north at 1 m/s in a 5 m/s westerly, and dead downwind
    double d, s; double awx = -(-1.0), awy = -5; (void)awx;
    true_wind(atan2(awy, 1.0) * 180 / M_PI, sqrt(26), 0, 1, &d, &s); CHECK(off(d, 270) < 0.1 && fabs(s - 5) < 1e-6);
    true_wind(180, 4, 90, 1, &d, &s); CHECK(off(d, 270) < 0.1 && fabs(s - 5) < 1e-6);
  }
  { // boot: hold until a minute of good data, then sail the course; leg no longer than what was checked
    Mission m(cf, sea); m.start_new(R, 4); Nav n = at(1000, 40, -60, 200);
    Order o = m.step(n); CHECK(o.action == A_HOLD && o.why == W_BOOT && o.heartbeat);
    n.now += 61; o = m.step(n); CHECK(o.action == A_SAIL && o.fresh && off(o.heading, bearing_deg(n.pos, R[0])) < 0.01);
    CHECK(fabs(distance_km(n.pos, o.leg) - 15) < 0.1);
    n.now += 60; o = m.step(n); CHECK(!o.fresh && o.action == A_SAIL);      // same leg until 10 minutes are up
    n.now += 600; CHECK(m.step(n).fresh);
  }
  { // beating and running, with no needless tacks
    Mission m(cf, sea); LatLon w[] = {{45, -40}}; m.start_new(w, 1); Nav n = at(1000, 40, -40, 0);
    Order o = settle(m, n); CHECK(o.why == W_UPWIND && fabs(off(o.heading, 0) - 53) < 1.5); double h = o.heading;
    n.now += 700; n.twd = wrap360(h < 180 ? 5 : -5); o = m.step(n); CHECK((o.heading < 180) == (h < 180));
    Mission g(cf, sea); g.start_new(w, 1); n = at(1000, 40, -40, 180); o = settle(g, n); CHECK(o.why == W_DOWNWIND && fabs(off(o.heading, 0) - 22) < 1.5);
  }
  { // waypoints: within 25 km, and swept past abeam; then arrival turns into a hold
    Mission m(cf, sea); m.start_new(R, 4); settle_at(m, at(1000, 42.1, -48.1, 200)); CHECK(m.waypoint() == 1);
    Nav n = at(2000, 41.0, -46.0, 200); Mission p(cf, sea); p.start_new(R, 4); settle(p, n); CHECK(p.waypoint() == 1);
    Mission q(cf, sea); q.start_new(R + 3, 1); Order o = settle_at(q, at(1000, 49.71, -5.21, 200)); CHECK(q.mode() == STATION && o.action == A_HOLD && o.why == W_STATION);
    n = at(2000, 49.60, -5.20, 240); o = q.step(n); CHECK(q.mode() == STATION && o.action == A_SAIL && off(o.heading, 0) < 1);   // drifted out: sail back
  }
  { // a right-angle corner is not cut: east of it but still south of it is not "passed"
    LatLon c[] = {{41, -40}, {41, -35}}, from{40, -40}; Mission m(cf, sea); m.start_new(c, 2, &from); settle_at(m, at(1000, 40.3, -39.5, 270)); CHECK(m.waypoint() == 0);
    Mission k(cf, sea); k.start_new(c, 2, &from); settle_at(k, at(1000, 41.2, -39.4, 270)); CHECK(k.waypoint() == 1);
  }
  { // land ahead on the heading, land under the drift only, and a storm that points at land
    Box wall(39.0, 41.0, -39.95, -39.8); Mission m(cf, wall); LatLon w[] = {{40, -30}}; m.start_new(w, 1);
    Order o = settle_at(m, at(1000, 40, -40, 0)); CHECK(o.why == W_LAND && !wall.land(o.leg.lat, o.leg.lon));
    Mission d(cf, wall); LatLon nw[] = {{45, -40}}; d.start_new(nw, 1); Nav n = at(1000, 40, -40, 270); n.heading = 0; n.sog = 0.8; n.cog = 80;
    o = settle(d, n); CHECK(o.why == W_LAND && off(o.heading, 0) > 14);
    Mission s(cf, wall); s.start_new(w, 1); n = at(1000, 40, -40, 270, 24); o = settle(s, n); CHECK(o.action == A_SAIL_FEATHERED && o.why == W_STORM && !wall.land(o.leg.lat, o.leg.lon));
    n.now += 700; n.tws = 19; CHECK(s.step(n).why == W_STORM); n.now += 700; n.tws = 17; CHECK(s.step(n).action == A_SAIL);  // does not flicker
  }
  { // sailing round a headland keeps 3 km off, not a hair's breadth
    Box cape(39.0, 40.02, -39.9, -39.7); LatLon w[] = {{40, -30}};
    for (int wind = 0; wind < 360; wind += 90) {      // from the north it can't point high enough to clear the near end, and takes the long way
      Mission m(cf, cape); m.start_new(w, 1); Nav n = at(1000, 40, -39.98, wind); double least = 99; int i = 0; settle(m, n);
      for (; i < 260 && n.pos.lon < -39.6; i++) { n.now += 600; Order o = m.step(n); n.pos = destination(n.pos, o.heading, 0.6);
        for (int h = 0; h < 360; h += 10) for (double d = .1; d < 5; d += .1) { LatLon q = destination(n.pos, h, d); if (cape.land(q.lat, q.lon)) { if (d < least) least = d; break; } } }
      CHECK(least > 2.1 && i < 260); if (least <= 2.1 || i == 260) printf("  wind %d: %.1f km off, %d legs\n", wind, least, i);
    }
  }
  { // running from a storm with the target dead upwind: keep one gybe instead of flipping with every small shift
    Mission m(cf, sea); LatLon w[] = {{45, -40}}; m.start_new(w, 1); Nav n = at(1000, 40, -40, 2, 25); double h = settle(m, n).heading;
    for (int i = 0; i < 6; i++) { n.now += 700; n.twd = i % 2 ? 3 : 357; Order o = m.step(n); CHECK(o.why == W_STORM && off(o.heading, h) < 12); }
    n.now += 700; n.twd = h < 180 ? 320 : 40; double g = m.step(n).heading; CHECK(off(g, 0) < 105);   // but change when it clearly pays
  }
  { // boxed in on every side: sail the longest clear run, and never aim the leg past it
    Ring bay({40, -40}, 9); Mission m(cf, bay); LatLon w[] = {{45, -40}}; m.start_new(w, 1); Nav n = at(1000, 40.05, -40, 270);
    Order o = settle(m, n); CHECK(o.why == W_ESCAPE && o.action == A_SAIL && off(o.heading, 180) < 31 && !bay.land(o.leg.lat, o.leg.lon));
  }
  { // battery: SAFE below 25%, back above 45%, and a command waits for it
    Mission m(cf, sea); m.start_new(R, 4); Nav n = at(1000, 40, -60, 200); settle(m, n); n.now += 100; n.soc = 0.24;
    Order o = m.step(n); CHECK(m.mode() == SAFE && o.action == A_HOLD && o.why == W_BATTERY && o.heartbeat && (o.faults & F_LOW_BATTERY));
    Command h = cmd(HOLD); h.a.hold.p = {410000000, -600000000}; h.a.hold.radius_m = 1000; m.apply(h, n); CHECK(m.mode() == SAFE);
    n.soc = 0.40; n.now += 10; CHECK(m.step(n).action == A_HOLD); n.soc = 0.46; n.now += 10; o = m.step(n); CHECK(m.mode() == STATION && o.action == A_SAIL);
  }
  { // SAFE by command stays SAFE however full the battery, until another command
    Mission m(cf, sea); m.start_new(R, 4); Nav n = at(1000, 40, -60, 200); settle(m, n); Command c = cmd(MODE); c.a.mode = SAFE; m.apply(c, n);
    n.now += 9000; CHECK(m.step(n).why == W_COMMANDED); c.a.mode = SAIL; m.apply(c, n); n.now += 1; CHECK(m.step(n).action == A_SAIL);
  }
  { // leak: pump and sail; high probe for 5 minutes: SAFE; dry for half an hour: sail again
    Mission m(cf, sea); m.start_new(R, 4); Nav n = at(1000, 40, -60, 200); settle(m, n); n.now += 100; n.leak_low = true;
    Order o = m.step(n); CHECK(o.pump && o.action == A_SAIL && m.pump_runs() == 1); n.leak_low = false; n.now += 30; CHECK(m.step(n).pump); n.now += 40; CHECK(!m.step(n).pump);
    n.leak_low = n.leak_high = true; m.step(n); n.now += 299; CHECK(m.step(n).action == A_SAIL); n.now += 2; o = m.step(n); CHECK(o.why == W_WATER && (o.faults & F_PUMP) && o.pump);
    n.leak_low = n.leak_high = false; n.now += 1700; CHECK(m.step(n).action == A_HOLD); n.now += 200; CHECK(m.step(n).action == A_SAIL);
  }
  { // one probe only, as Rev F: wet for 10 minutes on end with the pump running is SAFE; wet on and off is not
    Mission m(cf, sea); m.start_new(R, 4); Nav n = at(1000, 40, -60, 200); settle(m, n);
    for (int i = 0; i < 4000; i++) { n.now++; n.leak_low = i % 400 < 300; CHECK(m.step(n).action == A_SAIL); }
    n.leak_low = true; for (int i = 0; i < 610; i++) { n.now++; m.step(n); } CHECK(m.step(n).why == W_WATER);
  }
  { // autopilot silent: three power cycles, then hand over; and back when it answers
    Mission m(cf, sea); m.start_new(R, 4); Nav n = at(1000, 40, -60, 200); settle(m, n); n.link_ok = false; int cycles = 0; uint32_t t0 = n.now, over = 0;
    for (int i = 0; i < 3000; i++) { n.now++; Order o = m.step(n); cycles += o.power_cycle_autopilot; if (!o.heartbeat && !over) over = n.now - t0; }
    CHECK(cycles == 3); CHECK(over >= 1079 && over <= 1140);
    n.link_ok = true; n.now++; Order o = m.step(n); CHECK(o.heartbeat && o.action == A_SAIL);
  }
  { // wind vane or GPS lost: a short gap changes nothing, half an hour hands over; a SAFE boat never hands over
    for (int k = 0; k < 2; k++) {
      Mission m(cf, sea); m.start_new(R, 4); Nav n = at(1000, 40, -60, 200); settle(m, n); (k ? n.gps_ok : n.wind_ok) = false;
      n.now += 500; Order o = m.step(n); CHECK(o.action == A_SAIL && o.heartbeat); n.now += 200; o = m.step(n); CHECK(o.action == (k ? A_HOLD : A_SAIL)); n.now += 1200; o = m.step(n);
      CHECK(!o.heartbeat && o.action == A_HOLD); n.soc = 0.1; n.now++; CHECK(m.step(n).heartbeat);
    }
  }
  { // the clock slips back an hour: nothing trips
    Mission m(cf, sea); m.start_new(R, 4); Nav n = at(9000, 40, -60, 200); settle(m, n); n.now -= 3600; Order o = m.step(n); CHECK(o.action == A_SAIL && o.heartbeat && !o.power_cycle_autopilot);
  }
  { // reboot: the mission comes back, a damaged copy is refused
    Mission m(cf, sea); m.start_new(R, 4); settle_at(m, at(1000, 42.1, -48.1, 200)); Command f = cmd(GEOFENCE); f.a.fence.action = 1; f.a.fence.n = 3;
    f.a.fence.pts[0] = {420000000, -480000000}; f.a.fence.pts[1] = {425000000, -480000000}; f.a.fence.pts[2] = {420000000, -470000000}; m.apply(f, at(1, 0, 0, 0));
    State s; m.save(s); CHECK(!m.dirty()); Mission b(cf, sea); CHECK(b.restore(s) && b.waypoint() == 1 && b.mode() == SAIL && b.state().n_fence == 1);
    ((uint8_t*)&s)[30] ^= 1; Mission x(cf, sea); CHECK(!x.restore(s) && x.mode() == DRIFT);
  }
  { // a geofence is steered round; a boat already inside one may leave
    Mission m(cf, sea); LatLon w[] = {{40, -30}}; m.start_new(w, 1); Command f = cmd(GEOFENCE); f.a.fence.action = 1; f.a.fence.n = 4;
    f.a.fence.pts[0] = {399000000, -399000000}; f.a.fence.pts[1] = {401000000, -399000000}; f.a.fence.pts[2] = {401000000, -397000000}; f.a.fence.pts[3] = {399000000, -397000000};
    m.apply(f, at(1, 0, 0, 0)); Order o = settle_at(m, at(1000, 40, -40, 0)); CHECK(o.why == W_LAND);
    Mission in(cf, sea); in.start_new(w, 1); in.apply(f, at(1, 0, 0, 0)); o = settle_at(in, at(1000, 40, -39.8, 0)); CHECK(o.why == W_ROUTE);
  }
  { // the real coastline mask
    std::vector<uint8_t> b; if (FILE* f = argc > 1 ? fopen(argv[1], "rb") : nullptr) { uint8_t t[4096]; size_t k; while ((k = fread(t, 1, sizeof t, f)) > 0) b.insert(b.end(), t, t + k); fclose(f); }
    SeaMask k; CHECK(k.land(40, -40)); CHECK(k.begin(b.data(), b.size()));   // land everywhere until it is loaded
    const LatLon wet[] = {{34.95, -75.35}, {35, -74.9}, {42, -48}, {49.2, -7.2}, {49.3, -6.3}, {49.7, -5.2}, {18.17, -64.58}, {18.07, -64.32}, {18.72, -64.49}};
    for (auto p : wet) CHECK(!k.land(p.lat, p.lon));
    struct { double la, lo; } dry[] = {{49.92, -6.30}, {49.873, -6.446}, {49.9450, -5.8080}, {50.0600, -6.1000}, {49.96, -5.20}, {35.25, -75.53}, {39.70, -31.10}, {48.46, -5.09}, {32.3, -64.77}, {18.43, -64.62}, {43.93, -59.9}};
    for (auto p : dry) { CHECK(k.land(p.la, p.lo)); if (!k.land(p.la, p.lo)) printf("  sea at %.3f %.3f\n", p.la, p.lo); }   // Scilly, Western Rocks, Wolf Rock, Seven Stones, Lizard, Hatteras, Corvo, Ushant, Bermuda...
    CHECK(k.land(70, 0) && k.land(0.0 / 0.0, 0)); CHECK(!SeaMask().begin(b.data(), b.size() - 9)); b[0] ^= 1; CHECK(!k.begin(b.data(), b.size()) && k.land(40, -40));
  }
  if (fails) printf("mission_core: %d of %d checks FAILED\n", fails, n_checks); else printf("mission_core: all %d checks passed\n", n_checks);
  return fails != 0;
}
