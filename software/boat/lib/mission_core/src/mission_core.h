// The boat's mission manager: where to go, when to hold, what to do when something fails. Portable C++ with no Arduino
// headers, so the same code runs on the companion ESP32, in the PC tests (test/test_mission.cpp), as the simulator's
// autopilot (simulator/drone_sim/mission_bridge.py) and against ArduPilot's own simulator.
//
// Who does what: ArduPilot steers, trims the wing and tacks. Every 10 minutes this code gives it one leg to sail, a point
// at most 15 km ahead whose whole line has been checked for land. If this code stops, the boat runs out that checked leg
// and loiters; the limp-home controller takes over 10 minutes after the heartbeat stops (docs/Limp_Home_Spec.md).
//
// No heap use. Angles in degrees, true; distances in km unless named _m; speeds in m/s. Time is seconds since the companion
// started (its own steady clock, not the GPS clock, which can jump).
#pragma once
#include <stddef.h>
#include <stdint.h>
#include "dronemsg.h"

namespace mission {

struct LatLon { double lat, lon; };
LatLon destination(LatLon p, double bearing, double km);
double distance_km(LatLon a, LatLon b);
double bearing_deg(LatLon a, LatLon b);
double wrap180(double a);
double wrap360(double a);
// True wind (from, deg; speed) from the masthead vane's apparent wind (positive to starboard) and the boat's own motion.
void true_wind(double awa, double aws, double heading, double stw, double* twd, double* tws);

// ---------------------------------------------------------------- where the land is
struct Land { virtual ~Land() {} virtual bool land(double lat, double lon) const = 0; };
class SeaMask : public Land {            // data/seamask.bin (make_seamask.py)
 public:
  bool begin(const uint8_t* data, size_t n);   // checks the header and sizes; until it succeeds everything is land
  bool land(double lat, double lon) const override;
  bool ok() const { return n_ > 0; }
 private:
  const uint8_t* d_ = nullptr; uint8_t n_ = 0;
};

// ---------------------------------------------------------------- settings (designs/revF_corrected_design.json "autopilot")
struct Config {
  double clear_km = 15, step_km = 0.5;         // land look-ahead and its sampling
  double margin_km = 3;                        // keep this far off to each side as well: a bare line grazes the coast
  double wp_radius_km = 25;                    // a waypoint counts within this, or once passed abeam
  double arrive_km = 3;                        // at the last point: start holding
  double hold_radius_m = 2000;                 // default, when the hold did not come with one
  double storm_on = 20, storm_off = 18;        // true wind, m/s
  double gybe_hysteresis = 40;                 // in a storm, stay on this gybe unless the other points this much nearer the course
  double min_up = 50, min_down = 165;          // closest and deepest angles to sail
  double tack_hysteresis = 20;
  double soc_safe = 0.25, soc_resume = 0.45;
  uint32_t decide_s = 600;                     // a new leg every 10 minutes
  uint32_t settle_s = 60;                      // after a boot: wait for this much good data before sailing
  uint32_t lost_s = 1800;                      // no GPS or no wind for this long: hand over to limp-home
  uint32_t link_s = 180, power_cycle_s = 300;  // autopilot silent this long: power-cycle it; this long between tries
  uint8_t power_cycles = 3;                    // then hand over
  // The pump empties the sump in about 3 minutes, so a probe still wet after 10 means the water is winning: SAFE. A second probe
  // at the sump's rim, if one is fitted, says so after 5. Dry for half an hour: clear.
  uint32_t flood_low_s = 600, flood_s = 300, dry_s = 1800;
  bool corners = true;                         // a waypoint is passed only when it is behind on the leg in AND the leg out
  bool escape = true;                          // every heading leads to land: sail the one with the longest clear run
};

// ---------------------------------------------------------------- inputs and outputs
struct Nav {
  uint32_t now = 0;                                                     // steady seconds, never going back
  bool gps_ok = false; LatLon pos{0, 0}; double sog = 0, cog = 0;       // cog is ignored below 0.05 m/s
  double heading = 0;
  bool wind_ok = false; double tws = 0, twd = 0;                        // true wind, averaged by the caller
  bool link_ok = false;                                                 // the autopilot answers
  double soc = 1;                                                       // 0 to 1
  bool leak_low = false, leak_high = false;                             // sump probe; probe at the sump's rim (not fitted on Rev F)
  double up = 0, down = 0;                                              // simulator only: overrides the sailing-angle table
  bool flooding = false;                                                // simulator only: it tracks the water itself
};

enum Action : uint8_t {
  A_HOLD = 0,          // feather the wing, centre the rudders, drift (ArduPilot HOLD)
  A_SAIL = 1,          // sail to `leg`
  A_SAIL_FEATHERED = 2 // steer to `leg` with the wing depowered (storm)
};
enum Why : uint8_t { W_ROUTE, W_UPWIND, W_DOWNWIND, W_LAND, W_ESCAPE, W_STORM, W_STATION, W_DRIFT, W_BATTERY, W_WATER,
                     W_COMMANDED, W_BOOT, W_NO_GPS, W_NO_WIND, W_NO_LINK, W_NO_ROUTE, W_NO_MASK };
const char* why_text(Why w);

struct Order {
  Action action = A_HOLD; Why why = W_BOOT;
  double heading = 0; LatLon leg{0, 0};        // valid when sailing
  bool fresh = false;                          // a new decision: send it to the autopilot
  bool heartbeat = false;                      // keep the limp-home controller standing by; false hands over to it
  bool power_cycle_autopilot = false;          // true for one step
  bool pump = false;
  uint32_t faults = 0;                         // dronemsg::Fault bits this code knows about
};

// ---------------------------------------------------------------- what survives a reboot
struct State {
  uint32_t magic, size;
  uint8_t mode, prev_mode, safe_why, n_route, wp, n_fence, has_hold, has_from;
  dronemsg::Point from;                        // where the boat was when the route was set: the start of its first leg
  float hold_radius_m; dronemsg::Point hold;
  dronemsg::Point route[50];
  struct { uint8_t n, pad[3]; dronemsg::Point p[20]; } fence[8];
  uint32_t crc;
};

class Mission {
 public:
  Mission(const Config& c, const Land& land);
  void start_new(const LatLon* route, uint8_t n, const LatLon* from = nullptr);   // before launch: this route, mode SAIL
  bool restore(const State& s);                            // after a boot; false (and unchanged) if damaged
  void save(State& s);                                     // clears dirty()
  bool dirty() const { return dirty_; }

  bool at_sea(int32_t lat_e7, int32_t lon_e7) const;       // for the comms code's command check
  void apply(const dronemsg::Command& c, const Nav& n);    // SET_ROUTE, GOTO, MODE, HOLD, GEOFENCE
  Order step(const Nav& n);                                // call every second or so; decides every decide_s, or at once on a change

  dronemsg::Mode mode() const { return (dronemsg::Mode)s_.mode; }
  uint8_t waypoint() const { return s_.wp; }
  uint8_t pump_runs() const { return pump_runs_; }
  void clear_pump_runs() { pump_runs_ = 0; }
  const State& state() const { return s_; }
  void reset_decision() { last_decide_ = 0; decided_ = false; }

 private:
  bool closed(LatLon q) const;                             // land or a geofence at this point
  double clear_run(LatLon p, double hdg, double km, double margin) const;   // how far that way is open, with a margin each side
  bool bad(const Nav& n, double hdg, double margin) const;              // blocked along the heading, or along the track it would make
  bool in_fence(LatLon p, uint8_t k) const;
  void set_mode(uint8_t m); void enter_safe(Why w);
  LatLon target() const;
  Order decide(const Nav& n);
  Order hold(Why w) const { Order o; o.action = A_HOLD; o.why = w; return o; }

  Config c_; const Land& land_; State s_{}; bool dirty_ = false;
  int8_t tack_ = 0, gybe_ = 0; bool storm_ = false, flooding_ = false, pump_ = false; uint8_t pump_runs_ = 0, cycles_ = 0;
  uint32_t boot_ = 0, good_since_ = 0, gps_at_ = 0, wind_at_ = 0, link_at_ = 0, cycled_at_ = 0, high_at_ = 0, low_at_ = 0, wet_at_ = 0;
  uint32_t last_decide_ = 0; bool decided_ = false, settled_ = false, skip_fence_[8] = {}; Order last_;
};

void vmg_angles(double tws, double* up, double* down);     // best sailing angles for the wind speed (vmg_table.h)

}  // namespace mission
