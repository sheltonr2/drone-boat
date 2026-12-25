// Mission manager <-> ArduPilot Rover over MAVLink 2 (TELEM2, 57600 baud). Portable: the firmware feeds it bytes from a UART,
// test/sitl_run.cpp feeds it bytes from ArduPilot's own simulator. Needs the ardupilotmega MAVLink headers (c_library_v2).
//
// Sailing: GUIDED mode with one position target per leg. ArduPilot steers to it and tacks by itself.
// Holding: HOLD mode, which puts the wing's tail at zero (feathered) and centres the rudders.
// Storm:   ArduPilot has no "steer with the wing feathered". It does ease the wing when heel passes SAIL_HEEL_MAX, so in a storm
//          that limit is set to STORM_HEEL. To be proved on the water: the simulator's sailboat does not heel.
#pragma once
#include <stdint.h>
#include "mission_core.h"

namespace mission {

struct Telemetry {
  uint32_t boot_ms = 0; uint64_t unix_us = 0;          // the autopilot's clocks; unix_us is 0 until GPS sets it
  double lat = 0, lon = 0, sog = 0, cog = 0, heading = 0, roll = 0;
  double tws = 0, twd = 0;                             // averaged over about two minutes
  double batt_v = 0, batt_a = 0; int soc_pct = -1;     // -1: the autopilot does not know
  uint8_t fix = 0, mode = 255; bool armed = false;
  int servo_us[8] = {};
};

class Link {
 public:
  typedef void (*Write)(const uint8_t* p, uint16_t n, void* ctx);
  Link(Write w, void* ctx) : w_(w), ctx_(ctx) {}
  void byte(uint8_t b, uint32_t ms);
  void tick(uint32_t ms);                              // often: sends the heartbeat, and repeats whatever is not confirmed yet
  void order(const Order& o);                          // the latest order from Mission::step()
  void fill(Nav& n, uint32_t ms) const;                // position, wind, link; not soc or the leak probes
  void set_param(const char* name, float v);           // one at a time, repeated until the autopilot confirms
  bool param_done() const { return !want_param_; }
  bool leg_confirmed() const { return leg_ok_; }
  const Telemetry& t() const { return t_; }
  uint32_t tacks() const { return tacks_; }

  static constexpr float HEEL = 25, STORM_HEEL = 3;    // deg: normal (designs: heel_limit_deg) and storm
  static constexpr uint8_t M_HOLD = 4, M_GUIDED = 15;

 private:
  void send(const void* msg); void command(uint16_t id, float p1, float p2 = 0);
  void send_leg();
  Write w_; void* ctx_; Telemetry t_; Order o_; bool have_ = false, leg_ok_ = false, want_param_ = false, seen_ = false;
  char pname_[17] = {}; float pval_ = 0, heel_ = -1;
  uint32_t hb_ = 0, beat_rx_ = 0, pos_rx_ = 0, fix_rx_ = 0, wind_rx_ = 0, req_ = 0, mode_tx_ = 0, arm_tx_ = 0, leg_tx_ = 0, par_tx_ = 0;
  double wx_ = 0, wy_ = 0, ws_ = 0; bool wind_any_ = false; uint32_t tacks_ = 0; uint8_t n_req_ = 0;
};
}  // namespace mission
