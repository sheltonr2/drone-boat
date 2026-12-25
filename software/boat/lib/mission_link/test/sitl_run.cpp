// Runs the mission manager against ArduPilot's own simulator (Rover SITL, frame "sailboat"): the firmware's code with a TCP socket
// in place of the UART. Started by software/sitl_test.py, which builds and launches everything.
//   sitl_run <port> <seamask.bin> <scenario> ; scenarios: beat, battery, storm, silent, land
#include <arpa/inet.h>
#include <math.h>
#include <netinet/tcp.h>
#include <stdio.h>
#include <string.h>
#include <string>
#include <sys/socket.h>
#include <time.h>
#include <unistd.h>
#include <vector>
#include "mission_link.h"
using namespace mission;

static int sock; static void wr(const uint8_t* p, uint16_t n, void*) { if (write(sock, p, n) != n) { perror("write"); exit(3); } }
static uint32_t wall_ms() { timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1000u + t.tv_nsec / 1000000; }

int main(int argc, char** argv) {
  if (argc < 4) return 2;
  std::string sc = argv[3]; std::vector<uint8_t> b; { FILE* f = fopen(argv[2], "rb"); uint8_t t[4096]; size_t k; while (f && (k = fread(t, 1, sizeof t, f)) > 0) b.insert(b.end(), t, t + k); }
  SeaMask mask; if (!mask.begin(b.data(), b.size())) { puts("bad mask"); return 2; }
  for (int i = 0; i < 100; i++) { sock = socket(AF_INET, SOCK_STREAM, 0); sockaddr_in a{}; a.sin_family = AF_INET; a.sin_port = htons(atoi(argv[1])); a.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    if (!connect(sock, (sockaddr*)&a, sizeof a)) break; close(sock); usleep(200000); if (i == 99) { puts("no simulator"); return 2; } }
  int one = 1; setsockopt(sock, IPPROTO_TCP, TCP_NODELAY, &one, sizeof one);

  Link link(wr, nullptr); Config cf; bool land = sc == "land";
  if (!land) { cf.wp_radius_km = 0.2; cf.arrive_km = 0.1; cf.hold_radius_m = 100; cf.decide_s = 60; cf.clear_km = 2; cf.step_km = 0.1; }   // a pond-sized course; "land" runs with the real settings
  Mission m(cf, mask); LatLon start{49.30, -6.30};
  std::vector<LatLon> route; double wdir = 0, wspd = 7;
  if (land) { route = {{49.90, -6.75}, {49.90, -5.95}}; wdir = 0; wspd = 9; }    // straight through the Isles of Scilly
  else if (sc == "storm") route = {destination(start, 0, 60)};
  else if (sc == "silent") { route = {destination(start, 90, 40)}; }
  else route = {destination(start, 0, 1.5), destination(destination(start, 0, 1.5), 90, 1.5)};   // dead upwind, then across it
  LatLon from = land ? LatLon{49.90, -7.05} : start; m.start_new(route.data(), route.size(), &from);

  struct P { const char* n; float v; }; std::vector<P> params = {{"SIM_WIND_DIR", (float)wdir}, {"SIM_WIND_SPD", (float)wspd}, {"SIM_WIND_T", 1}, 
    {"WP_RADIUS", 20}};
  size_t pi = 0; double sim0 = -1, last = -1, limit = land ? 9 * 3600 : sc == "silent" ? 3 * 3600 : 5400; int phase = 0, bad = 0; double phase_t = 0, far_m = 0, soc = 0.9, lat0 = 0, lon0 = 0, maxrun = 0; uint32_t w0 = wall_ms(); Order o; double min_land = 99; bool guided = false;
  auto fail = [&](const char* s) { printf("  FAIL: %s\n", s); bad++; };
  while (true) {
    fd_set r; FD_ZERO(&r); FD_SET(sock, &r); timeval tv{0, 2000};
    if (select(sock + 1, &r, nullptr, nullptr, &tv) > 0) { uint8_t q[2048]; ssize_t n = read(sock, q, sizeof q); if (n <= 0) { puts("  simulator closed the link"); return 3; } uint32_t t = link.t().boot_ms ? link.t().boot_ms : wall_ms() - w0; for (int i = 0; i < n; i++) link.byte(q[i], t); }
    // time is the simulator's own, so everything runs at its speed-up
    static uint32_t base_wall = wall_ms(); uint32_t ms = link.t().boot_ms ? link.t().boot_ms : wall_ms() - base_wall;
    double now = ms / 1000.0; if (wall_ms() - w0 > 540000) { fail("out of time"); break; }
    bool dead = sc == "silent" && phase == 2;
    if (!dead) link.tick(ms);
    if (pi < params.size() && link.t().boot_ms && link.param_done()) link.set_param(params[pi].n, params[pi].v), pi++;
    if (pi < params.size() || !link.param_done() || (last >= 0 && now - last < 1)) continue;
    last = now; Nav n; link.fill(n, ms); n.now = (uint32_t)now; n.soc = soc;
    if (!n.gps_ok) continue;
    if (sim0 < 0) { sim0 = now; lat0 = n.pos.lat; lon0 = n.pos.lon; }
    double T = now - sim0; if (!dead) { o = m.step(n); link.order(o); }
    if (link.t().mode == Link::M_GUIDED && link.t().armed && link.leg_confirmed()) guided = true;
    if (mask.land(n.pos.lat, n.pos.lon)) { fail("the boat is on land"); break; }
    if (land && fmod(T, 60) < 1.5) for (int h = 0; h < 360; h += 15) for (double d = .2; d < 12; d += .2) { LatLon q = destination(n.pos, h, d); if (mask.land(q.lat, q.lon)) { if (d < min_land) min_land = d; break; } }
    if (T - phase_t > 0 && fmod(T, land ? 1800 : 300) < 1.0) printf("  %5.0f s  %.4f %.4f  heading %3.0f (ordered %3.0f)  %.1f m/s  wind %3.0f/%4.1f  mode %d  wp %d  %s\n", T, n.pos.lat, n.pos.lon, n.heading, o.heading, n.sog, n.twd, n.tws, link.t().mode, m.waypoint(), why_text(o.why));
    if (sc == "beat" || land) { if (m.mode() == dronemsg::STATION) { printf("  arrived after %.0f s, %u tacks by ArduPilot\n", T, link.tacks()); if (land) { printf("  closest to land %.1f km\n", min_land); if (min_land < 2) fail("too close"); } break; } }
    if (sc == "storm") {
      if (phase == 0 && T > 400) { link.set_param("SIM_WIND_SPD", 26); phase = 1; phase_t = T; }
      // judged on the orders and the course made good. The model boat does 7 m/s here (ours about 1) and never heels, so its
      // steering hunts at ArduPilot's stock gains: that is a tuning job for the real boat, not something this test can settle.
      static LatLon p0; static double h0 = -1; static int flips = 0;
      if (phase == 1 && o.why == W_STORM) { if (h0 >= 0 && fabs(wrap180(o.heading - h0)) > 60) flips++; h0 = o.heading; }
      if (phase == 1 && T - phase_t < 300) p0 = n.pos;
      if (phase == 1 && T - phase_t > 900) { double made = bearing_deg(p0, n.pos); printf("  storm: %s; ordered %.0f, made good %.0f over %.1f km; %d gybes; feathered order %d\n", why_text(o.why), o.heading, made, distance_km(p0, n.pos), flips, o.action == A_SAIL_FEATHERED);
        if (o.why != W_STORM || o.action != A_SAIL_FEATHERED || flips > 1 || fabs(wrap180(made - o.heading)) > 30 || !link.leg_confirmed()) fail("did not run off in the storm"); link.set_param("SIM_WIND_SPD", 7); phase = 2; phase_t = T; }
      if (phase == 2 && T - phase_t > 900) { if (o.action != A_SAIL || o.why == W_STORM) fail("did not go back to the course"); break; }
    }
    if (sc == "battery") {
      if (phase == 0 && T > 300) { soc = 0.2; phase = 1; phase_t = T; }
      if (phase == 1 && T - phase_t > 60) { printf("  low battery: mode %d, sail servo %d us\n", link.t().mode, link.t().servo_us[3]); if (link.t().mode != Link::M_HOLD) fail("not in HOLD"); soc = 0.6; phase = 2; phase_t = T; }
      if (phase == 2 && T - phase_t > 90) { if (link.t().mode != Link::M_GUIDED || !link.leg_confirmed()) fail("did not sail again"); break; }
    }
    if (sc == "silent") {
      if (phase == 0 && T > 300 && link.leg_confirmed()) { phase = 2; phase_t = T; lat0 = n.pos.lat; lon0 = n.pos.lon; maxrun = distance_km(n.pos, o.leg); printf("  companion stops; %.2f km of checked leg left\n", maxrun); }
      if (phase == 2) { double d = distance_km({lat0, lon0}, n.pos); if (d > far_m) far_m = d; if (T - phase_t > 2700) { printf("  45 minutes later: %.2f km from there, mode %d\n", d, link.t().mode); if (far_m > maxrun + 0.3) fail("sailed past the checked leg"); break; } }
    }
    if (T > limit) { fail("did not finish"); break; }
  }
  if (!guided) fail("never sailed a confirmed leg");
  puts(bad ? "  FAILED" : "  passed"); return bad != 0;
}
