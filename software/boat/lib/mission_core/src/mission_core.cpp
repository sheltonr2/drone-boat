#include "mission_core.h"
#include <math.h>
#include <string.h>
#include <initializer_list>
#include "vmg_table.h"

namespace mission {
using dronemsg::Point;

static constexpr double RAD = M_PI / 180.0, R_KM = 6371.0;
static constexpr uint32_t STATE_MAGIC = 0x4D495331;  // "MIS1"
static LatLon ll(const Point& p) { return {p.lat * 1e-7, p.lon * 1e-7}; }
static Point pt(LatLon p) { return {(int32_t)lround(p.lat * 1e7), (int32_t)lround(p.lon * 1e7)}; }

double wrap180(double a) { a = fmod(a + 180.0, 360.0); return (a < 0 ? a + 360.0 : a) - 180.0; }
double wrap360(double a) { a = fmod(a, 360.0); return a < 0 ? a + 360.0 : a; }

LatLon destination(LatLon p, double bearing, double km) {
  double p1 = p.lat * RAD, b = bearing * RAD, d = km / R_KM;
  double p2 = asin(sin(p1) * cos(d) + cos(p1) * sin(d) * cos(b));
  double l2 = p.lon * RAD + atan2(sin(b) * sin(d) * cos(p1), cos(d) - sin(p1) * sin(p2));
  return {p2 / RAD, wrap180(l2 / RAD)};
}
double distance_km(LatLon a, LatLon b) {
  double p1 = a.lat * RAD, p2 = b.lat * RAD, sp = sin((p2 - p1) / 2), sl = sin((b.lon - a.lon) * RAD / 2);
  double h = sp * sp + cos(p1) * cos(p2) * sl * sl;
  return 2 * R_KM * asin(sqrt(h > 1 ? 1 : h));
}
double bearing_deg(LatLon a, LatLon b) {
  double p1 = a.lat * RAD, p2 = b.lat * RAD, dl = (b.lon - a.lon) * RAD;
  return wrap360(atan2(sin(dl) * cos(p2), cos(p1) * sin(p2) - sin(p1) * cos(p2) * cos(dl)) / RAD);
}
void true_wind(double awa, double aws, double heading, double stw, double* twd, double* tws) {
  // boat frame, x forward, y to starboard: the wind blows towards -(aws at awa); take the boat's own motion out of it
  double x = aws * cos(awa * RAD) - stw, y = aws * sin(awa * RAD);
  *tws = sqrt(x * x + y * y);
  *twd = wrap360(heading + atan2(y, x) / RAD);
}

// ---------------------------------------------------------------- the coastline mask
static int32_t i32(const uint8_t* p) { return (int32_t)((uint32_t)p[0] | (uint32_t)p[1] << 8 | (uint32_t)p[2] << 16 | (uint32_t)p[3] << 24); }
static uint32_t u16(const uint8_t* p) { return p[0] | (uint32_t)p[1] << 8; }

bool SeaMask::begin(const uint8_t* d, size_t n) {
  n_ = 0; d_ = d;
  if (!d || n < 8 || memcmp(d, "SMK1", 4) || d[4] == 0 || n < 8 + 24u * d[4]) return false;
  for (int k = 0; k < d[4]; k++) {
    const uint8_t* r = d + 8 + 24 * k;
    if (i32(r + 8) <= 0 || i32(r + 12) <= 0) return false;
    if ((uint64_t)(uint32_t)i32(r + 20) + ((uint64_t)u16(r + 16) * u16(r + 18) + 7) / 8 > n) return false;
  }
  n_ = d[4];
  return true;
}
bool SeaMask::land(double lat, double lon) const {
  if (!isfinite(lat) || !isfinite(lon)) return true;
  int64_t la = llround(lat * 1e7), lo = llround(lon * 1e7);
  for (int k = 0; k < n_; k++) {
    const uint8_t* r = d_ + 8 + 24 * k;
    int64_t y = la - i32(r), x = lo - i32(r + 4);
    if (y < 0 || x < 0) continue;
    uint32_t row = (uint32_t)(y / i32(r + 8)), col = (uint32_t)(x / i32(r + 12)), rows = u16(r + 16), cols = u16(r + 18);
    if (row >= rows || col >= cols) continue;
    uint32_t b = row * cols + col;
    return d_[(uint32_t)i32(r + 20) + b / 8] >> (b % 8) & 1;
  }
  return true;  // off the chart
}

void vmg_angles(double tws, double* up, double* down) {
  double f = (tws - VMG_TWS0) / VMG_STEP;
  if (f < 0) f = 0;
  if (f > VMG_N - 1) f = VMG_N - 1;
  int i = (int)f; if (i > VMG_N - 2) i = VMG_N - 2;
  f -= i;
  *up = VMG_UP[i] + f * (VMG_UP[i + 1] - VMG_UP[i]); *down = VMG_DOWN[i] + f * (VMG_DOWN[i + 1] - VMG_DOWN[i]);
}

const char* why_text(Why w) {
  static const char* T[] = {"on course", "beating", "running", "steering round land", "escaping land", "storm", "holding", "drifting",
    "battery low", "water rising", "safe by command", "starting up", "no GPS", "no wind data", "autopilot silent", "no route", "no coastline mask"};
  return w < sizeof T / sizeof *T ? T[w] : "?";
}

// ---------------------------------------------------------------- state
Mission::Mission(const Config& c, const Land& land) : c_(c), land_(land) { s_.mode = dronemsg::DRIFT; s_.prev_mode = dronemsg::SAIL; }

void Mission::start_new(const LatLon* r, uint8_t n, const LatLon* from) {
  memset(&s_, 0, sizeof s_);
  s_.n_route = n > 50 ? 50 : n;
  for (int i = 0; i < s_.n_route; i++) s_.route[i] = pt(r[i]);
  if (from) { s_.from = pt(*from); s_.has_from = 1; }
  s_.mode = s_.prev_mode = dronemsg::SAIL; tack_ = 0; dirty_ = true; reset_decision();
}
void Mission::save(State& out) {
  s_.magic = STATE_MAGIC; s_.size = sizeof(State);
  s_.crc = dronemsg::crc32((const uint8_t*)&s_, offsetof(State, crc));
  out = s_; dirty_ = false;
}
bool Mission::restore(const State& in) {
  if (in.magic != STATE_MAGIC || in.size != sizeof(State) || in.crc != dronemsg::crc32((const uint8_t*)&in, offsetof(State, crc))) return false;
  if (in.n_route > 50 || in.n_fence > 8 || in.mode > dronemsg::SAFE || in.prev_mode > dronemsg::SAFE || (in.n_route && in.wp >= in.n_route)) return false;
  for (int k = 0; k < in.n_fence; k++) if (in.fence[k].n < 3 || in.fence[k].n > 20) return false;
  s_ = in; reset_decision();
  return true;
}
void Mission::set_mode(uint8_t m) { if (s_.mode != m) { s_.mode = m; dirty_ = true; } decided_ = false; }
void Mission::enter_safe(Why w) {
  if (s_.mode != dronemsg::SAFE) s_.prev_mode = s_.mode;
  s_.safe_why = w; dirty_ = true; set_mode(dronemsg::SAFE);
}
bool Mission::at_sea(int32_t la, int32_t lo) const { return !land_.land(la * 1e-7, lo * 1e-7); }

void Mission::apply(const dronemsg::Command& c, const Nav& n) {
  uint8_t want = s_.mode;
  switch (c.op) {
    case dronemsg::SET_ROUTE:
      if (!c.a.route.n || c.a.route.n > 50) return;
      s_.n_route = c.a.route.n; s_.wp = 0; s_.has_hold = 0; s_.has_from = n.gps_ok; if (n.gps_ok) s_.from = pt(n.pos);
      memcpy(s_.route, c.a.route.pts, sizeof(Point) * s_.n_route);
      want = dronemsg::SAIL; break;
    case dronemsg::GOTO:
      s_.n_route = 1; s_.wp = 0; s_.route[0] = c.a.go; s_.has_hold = 0; want = dronemsg::SAIL; break;
    case dronemsg::HOLD:
      s_.hold = c.a.hold.p; s_.hold_radius_m = c.a.hold.radius_m; s_.has_hold = 1; want = dronemsg::STATION; break;
    case dronemsg::MODE:
      want = c.a.mode;
      if (want == dronemsg::SAIL_THRUST) want = dronemsg::SAIL;                 // no thruster since Rev C
      if (want > dronemsg::SAFE) return;
      if (want == dronemsg::STATION && !s_.has_hold) {
        if (!n.gps_ok) return;
        s_.hold = pt(n.pos); s_.hold_radius_m = (float)c_.hold_radius_m; s_.has_hold = 1;
      }
      break;
    case dronemsg::GEOFENCE:
      if (c.a.fence.action == 0) s_.n_fence = 0;
      else if (s_.n_fence < 8 && c.a.fence.n >= 3 && c.a.fence.n <= 20) {
        auto& f = s_.fence[s_.n_fence++]; f.n = c.a.fence.n; memcpy(f.p, c.a.fence.pts, sizeof(Point) * f.n);
      }
      break;
    default: return;
  }
  dirty_ = true; tack_ = 0; decided_ = false;
  if (want == dronemsg::SAFE) { enter_safe(W_COMMANDED); return; }
  // SAFE for a low battery or rising water outranks a command: the command waits until the boat has recovered
  if (s_.mode == dronemsg::SAFE && (s_.safe_why == W_BATTERY || s_.safe_why == W_WATER)) s_.prev_mode = want;
  else set_mode(want);
}

// ---------------------------------------------------------------- land and fences
bool Mission::in_fence(LatLon p, uint8_t k) const {
  const auto& f = s_.fence[k]; bool in = false;
  for (int i = 0, j = f.n - 1; i < f.n; j = i++) {
    LatLon a = ll(f.p[i]), b = ll(f.p[j]);
    if ((a.lat > p.lat) != (b.lat > p.lat) && p.lon < (b.lon - a.lon) * (p.lat - a.lat) / (b.lat - a.lat) + a.lon) in = !in;
  }
  return in;
}
bool Mission::closed(LatLon q) const {
  if (land_.land(q.lat, q.lon)) return true;
  for (int k = 0; k < s_.n_fence; k++) if (!skip_fence_[k] && in_fence(q, k)) return true;
  return false;
}
double Mission::clear_run(LatLon p, double hdg, double km, double margin) const {
  int steps = (int)ceil(km / c_.step_km); if (steps < 4) steps = 4;
  for (int i = 1; i <= steps; i++) {
    double d = km * i / steps; LatLon q = destination(p, hdg, d); bool shut = closed(q);
    // the margin opens out at 45 deg from the boat, so a coast close abeam does not rule out sailing away from it
    double w = d < margin ? d : margin;
    for (double off = 1; !shut && margin > 0 && off < w + 0.5; off += 1) {
      double x = off < w ? off : w; shut = closed(destination(q, hdg + 90, x)) || closed(destination(q, hdg - 90, x));
    }
    if (shut) return km * (i - 1) / steps;
  }
  return km;
}
bool Mission::bad(const Nav& n, double h, double margin) const {
  if (clear_run(n.pos, h, c_.clear_km, margin) < c_.clear_km) return true;
  if (n.sog <= 0.05) return false;
  double set = wrap180(n.cog - n.heading);     // how far wind and current push the track off the heading now
  return set != 0 && clear_run(n.pos, wrap360(h + set), c_.clear_km, margin) < c_.clear_km;
}

LatLon Mission::target() const { return s_.mode == dronemsg::STATION && s_.has_hold ? ll(s_.hold) : ll(s_.route[s_.wp]); }

// ---------------------------------------------------------------- one sailing decision
Order Mission::decide(const Nav& n) {
  for (int k = 0; k < s_.n_fence; k++) skip_fence_[k] = in_fence(n.pos, k);   // already inside a fence: let it sail out
  if (s_.mode == dronemsg::SAIL) {
    if (!s_.n_route) return hold(W_NO_ROUTE);
    while (s_.wp + 1 < s_.n_route) {           // past a waypoint: within the radius, or abeam of it on the leg to the next
      LatLon w = ll(s_.route[s_.wp]), x = ll(s_.route[s_.wp + 1]); double c = cos(w.lat * RAD);
      auto past = [&](double dlat, double dlon) { return (n.pos.lon - w.lon) * c * dlon * c + (n.pos.lat - w.lat) * dlat > 0; };
      bool passed = past(x.lat - w.lat, x.lon - w.lon);
      if (c_.corners && passed && (s_.wp > 0 || s_.has_from)) {   // on a sharp turn the leg out alone would skip the corner
        LatLon p = s_.wp > 0 ? ll(s_.route[s_.wp - 1]) : ll(s_.from);
        passed = past(w.lat - p.lat, w.lon - p.lon);
      }
      if (distance_km(n.pos, w) >= c_.wp_radius_km && !passed) break;
      s_.wp++; dirty_ = true;
    }
    if (s_.wp + 1 == s_.n_route && distance_km(n.pos, ll(s_.route[s_.wp])) < c_.arrive_km) {   // arrived: hold here for pickup
      s_.hold = s_.route[s_.wp]; s_.hold_radius_m = (float)c_.hold_radius_m; s_.has_hold = 1; set_mode(dronemsg::STATION);
    }
  }
  LatLon tgt = target(); double dist = distance_km(n.pos, tgt), b = bearing_deg(n.pos, tgt);
  if (s_.mode == dronemsg::STATION && dist * 1000 < s_.hold_radius_m) return hold(W_STATION);

  Order o; o.action = A_SAIL; o.why = W_ROUTE; double hdg = b;
  storm_ = n.tws > (storm_ ? c_.storm_off : c_.storm_on); if (!storm_) gybe_ = 0;
  if (storm_) {                                // run off at 140 deg to the wind, feathered, on the gybe nearer the course
    double p = wrap360(n.twd + 140), q = wrap360(n.twd + 220);
    double dp = fabs(wrap180(p - b)), dq = fabs(wrap180(q - b));
    if (!gybe_ || (gybe_ > 0 ? dp - dq : dq - dp) > c_.gybe_hysteresis) gybe_ = dp < dq ? 1 : -1;
    hdg = gybe_ > 0 ? p : q;
    double other = hdg == p ? q : p, down = n.twd + 180;
    const double T[] = {hdg, other, down, down + 20, down - 20, down + 60, down - 60, down + 80, down - 80};
    bool found = false;
    for (double m : {c_.margin_km, 0.0}) { for (double h : T) if (!found && !bad(n, wrap360(h), m)) { hdg = wrap360(h); found = true; } }
    if (!found && c_.escape) {
      double best = -1;
      for (double h : T) { double r = clear_run(n.pos, wrap360(h), c_.clear_km, 0); if (r > best) { best = r; hdg = wrap360(h); } }
    }
    o.action = A_SAIL_FEATHERED; o.why = W_STORM;
  } else {
    double up, dn;
    if (n.up > 0) { up = n.up; dn = n.down; } else vmg_angles(n.tws, &up, &dn);
    if (up < c_.min_up) up = c_.min_up;
    if (dn > c_.min_down) dn = c_.min_down;
    double twa = wrap180(n.twd - b);
    bool beat = fabs(twa) < up, run = fabs(twa) > dn;
    if (beat || run) {                         // can't point there: take the better tack, and change only when it pays
      double a = beat ? up : dn, hp = wrap360(n.twd - a), hs = wrap360(n.twd + a);
      double gp = cos(wrap180(hp - b) * RAD), gs = cos(wrap180(hs - b) * RAD);
      int8_t best = gp >= gs ? 1 : -1;
      if (!tack_ || (best != tack_ && fabs(gp - gs) > sin(c_.tack_hysteresis * RAD))) tack_ = best;
      hdg = wrap360(n.twd - tack_ * a); o.why = beat ? W_UPWIND : W_DOWNWIND;
    } else tack_ = twa > 0 ? 1 : -1;
    if (bad(n, hdg, c_.margin_km)) {           // land ahead: the nearest clear heading the boat can sail, with the margin if it can
      double h0 = hdg; bool found = false;
      for (double m : {c_.margin_km, 0.0}) for (int off = m > 0 ? 15 : 0; off <= 180 && !found; off += 15) for (int sg = 1; sg >= -1 && !found; sg -= 2) {
        double h = wrap360(h0 + sg * off);
        if (fabs(wrap180(n.twd - h)) < up * 0.9 || bad(n, h, m)) continue;
        hdg = h; found = true;
      }
      o.why = W_LAND;
      if (!found) {
        if (!c_.escape) { o.action = A_SAIL_FEATHERED; o.why = W_ESCAPE; }
        else {                                 // boxed in: the sailable heading with the longest clear run
          double best = -1;
          for (int k = 0; k < 24; k++) {
            double h = 15.0 * k; if (fabs(wrap180(n.twd - h)) < up * 0.9) continue;
            double r = clear_run(n.pos, h, c_.clear_km, 0); if (r > best) { best = r; hdg = h; }
          }
          o.why = W_ESCAPE;
        }
      }
    }
  }
  o.heading = hdg;
  // the leg: never beyond what was checked, and the target itself when it is that close and dead ahead
  double run = clear_run(n.pos, hdg, c_.clear_km, 0);
  o.leg = (o.why == W_ROUTE && dist <= run) ? tgt : destination(n.pos, hdg, run < 0.5 ? 0.5 : run);
  return o;
}

// ---------------------------------------------------------------- called every second or so
Order Mission::step(const Nav& n) {
  using namespace dronemsg;
  auto since = [&](uint32_t t0) { return n.now > t0 ? n.now - t0 : 0u; };   // a clock that slips back must not trip every timeout
  if (!boot_) boot_ = gps_at_ = wind_at_ = link_at_ = n.now ? n.now : 1;
  if (n.gps_ok) gps_at_ = n.now;
  if (n.wind_ok) wind_at_ = n.now;
  if (n.link_ok) { link_at_ = n.now; cycles_ = 0; }
  uint32_t faults = 0; bool cycle = false;

  // bilge: the pump runs while the low probe is wet and a minute more; the a probe that stays wet means it is losing
  if (n.leak_low || n.leak_high) { if (!pump_) { pump_ = true; if (pump_runs_ < 255) pump_runs_++; } wet_at_ = n.now; }
  else if (pump_ && since(wet_at_) > 60) pump_ = false;
  if (!n.leak_high) high_at_ = 0; else if (!high_at_) high_at_ = n.now;
  if (!n.leak_low) low_at_ = 0; else if (!low_at_) low_at_ = n.now;
  if ((high_at_ && since(high_at_) >= c_.flood_s) || (low_at_ && since(low_at_) >= c_.flood_low_s)) flooding_ = true;
  if (flooding_ && !n.leak_low && !n.leak_high && since(wet_at_) >= c_.dry_s) flooding_ = false;
  if (flooding_) faults |= F_PUMP;
  bool flood = flooding_ || n.flooding;

  // battery and water
  if (n.soc < c_.soc_safe) { faults |= F_LOW_BATTERY; if (s_.mode != SAFE) enter_safe(W_BATTERY); }
  if (flood && s_.mode != SAFE) enter_safe(W_WATER);
  if (s_.mode == SAFE && s_.safe_why != W_COMMANDED && n.soc > c_.soc_resume && !flood) set_mode(s_.prev_mode == SAFE ? (uint8_t)SAIL : s_.prev_mode);

  // is there enough to sail with? If not for long, stop the heartbeat: limp-home has its own GPS and compass and needs no vane
  uint32_t no_gps = since(gps_at_), no_wind = since(wind_at_), no_link = since(link_at_); bool handover = false;
  if (no_gps > 60) faults |= F_MAIN_GPS;
  if (no_wind > 60) faults |= F_WIND_VANE;
  if (no_link > 60) faults |= F_AUTOPILOT_LINK;
  if (no_link >= c_.link_s) {
    if (cycles_ < c_.power_cycles) { if (!cycles_ || since(cycled_at_) >= c_.power_cycle_s) { cycle = true; cycles_++; cycled_at_ = n.now; } }
    else if (since(cycled_at_) >= c_.power_cycle_s) handover = true;
  }
  if (no_gps >= c_.lost_s || no_wind >= c_.lost_s) handover = true;
  bool good = n.gps_ok && n.wind_ok && n.link_ok;
  if (!good) good_since_ = 0; else if (!good_since_) good_since_ = n.now ? n.now : 1;
  if (good_since_ && since(good_since_) >= c_.settle_s) settled_ = true;

  Order o; bool fresh = false;
  if (s_.mode == SAFE) o = hold((Why)s_.safe_why);
  else if (s_.mode == DRIFT) o = hold(W_DRIFT);
  else if (handover || no_gps > 600) o = hold(no_link >= c_.link_s ? W_NO_LINK : no_gps > 600 ? W_NO_GPS : W_NO_WIND);
  else if (!settled_) o = hold(W_BOOT);
  else if (decided_ && since(last_decide_) < c_.decide_s) { o = last_; }
  else if (!n.gps_ok || !n.wind_ok) o = decided_ ? last_ : hold(n.gps_ok ? W_NO_WIND : W_NO_GPS);   // a short gap: sail out the last leg
  else { o = decide(n); last_decide_ = n.now; decided_ = true; fresh = true; }
  if (o.action != last_.action || o.why != last_.why) fresh = true;
  // A boat that is SAFE or drifting on purpose keeps the heartbeat, or limp-home would start sailing it.
  o.heartbeat = !handover || s_.mode == SAFE || s_.mode == DRIFT;
  o.fresh = fresh; o.pump = pump_; o.faults = faults; o.power_cycle_autopilot = cycle;
  last_ = o; last_.fresh = false; last_.power_cycle_autopilot = false;
  return o;
}
}  // namespace mission
