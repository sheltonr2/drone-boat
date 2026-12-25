#include "mission_link.h"
#include <math.h>
#include <string.h>
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Waddress-of-packed-member"
#pragma GCC diagnostic ignored "-Wunused-parameter"
#pragma GCC diagnostic ignored "-Wmissing-field-initializers"
#include "ardupilotmega/mavlink.h"
#pragma GCC diagnostic pop

namespace mission {
static constexpr uint8_t SYS = 1, COMP = 191 /* MAV_COMP_ID_ONBOARD_COMPUTER */, AP = 1;
static const struct { uint16_t id; uint32_t us; } STREAMS[] = {       // what we need, how often
  {MAVLINK_MSG_ID_GLOBAL_POSITION_INT, 1000000}, {MAVLINK_MSG_ID_GPS_RAW_INT, 2000000}, {MAVLINK_MSG_ID_ATTITUDE, 1000000},
  {MAVLINK_MSG_ID_WIND, 1000000}, {MAVLINK_MSG_ID_SYS_STATUS, 5000000}, {MAVLINK_MSG_ID_SYSTEM_TIME, 1000000},
  {MAVLINK_MSG_ID_POSITION_TARGET_GLOBAL_INT, 5000000}, {MAVLINK_MSG_ID_SERVO_OUTPUT_RAW, 5000000}};
static constexpr int N_STREAMS = sizeof STREAMS / sizeof *STREAMS;

void Link::send(const void* m) {
  uint8_t b[MAVLINK_MAX_PACKET_LEN]; uint16_t n = mavlink_msg_to_send_buffer(b, (const mavlink_message_t*)m); w_(b, n, ctx_);
}
void Link::command(uint16_t id, float p1, float p2) {
  mavlink_message_t m; mavlink_msg_command_long_pack(SYS, COMP, &m, SYS, AP, id, 0, p1, p2, 0, 0, 0, 0, 0); send(&m);
}
void Link::set_param(const char* name, float v) { strncpy(pname_, name, 16); pval_ = v; want_param_ = true; par_tx_ = 0; }

void Link::byte(uint8_t b, uint32_t ms) {
  mavlink_message_t m; mavlink_status_t st;
  if (!mavlink_parse_char(MAVLINK_COMM_1, b, &m, &st) || m.sysid != SYS || m.compid != AP) return;
  switch (m.msgid) {
    case MAVLINK_MSG_ID_HEARTBEAT: {
      t_.mode = mavlink_msg_heartbeat_get_custom_mode(&m); t_.armed = mavlink_msg_heartbeat_get_base_mode(&m) & MAV_MODE_FLAG_SAFETY_ARMED;
      if (!seen_ || ms - beat_rx_ > 5000) { n_req_ = 0; leg_ok_ = false; heel_ = -1; }        // new, or back from a power cycle: set it up again
      beat_rx_ = ms; seen_ = true; break; }
    case MAVLINK_MSG_ID_GLOBAL_POSITION_INT: {
      mavlink_global_position_int_t p; mavlink_msg_global_position_int_decode(&m, &p);
      t_.lat = p.lat * 1e-7; t_.lon = p.lon * 1e-7; t_.sog = hypot(p.vx, p.vy) / 100; t_.cog = wrap360(atan2(p.vy, p.vx) * 180 / M_PI);
      if (p.hdg != UINT16_MAX) t_.heading = p.hdg / 100.0;
      pos_rx_ = ms; break; }
    case MAVLINK_MSG_ID_GPS_RAW_INT: t_.fix = mavlink_msg_gps_raw_int_get_fix_type(&m); fix_rx_ = ms; break;
    case MAVLINK_MSG_ID_ATTITUDE: t_.roll = mavlink_msg_attitude_get_roll(&m) * 180 / M_PI; break;
    case MAVLINK_MSG_ID_WIND: {
      double d = mavlink_msg_wind_get_direction(&m) * M_PI / 180, s = mavlink_msg_wind_get_speed(&m);
      if (!isfinite(d) || !isfinite(s)) break;
      double k = wind_any_ ? fmin(1.0, (ms - wind_rx_) / 120000.0) : 1;                      // two-minute average, direction and speed
      wx_ += k * (cos(d) * s - wx_); wy_ += k * (sin(d) * s - wy_); ws_ += k * (s - ws_); wind_any_ = true; wind_rx_ = ms;
      t_.tws = ws_; t_.twd = wrap360(atan2(wy_, wx_) * 180 / M_PI); break; }
    case MAVLINK_MSG_ID_SYS_STATUS: {
      uint16_t v = mavlink_msg_sys_status_get_voltage_battery(&m); int16_t a = mavlink_msg_sys_status_get_current_battery(&m);
      t_.batt_v = v == UINT16_MAX ? 0 : v / 1000.0; t_.batt_a = a < 0 ? 0 : a / 100.0; t_.soc_pct = mavlink_msg_sys_status_get_battery_remaining(&m); break; }
    case MAVLINK_MSG_ID_SYSTEM_TIME: t_.unix_us = mavlink_msg_system_time_get_time_unix_usec(&m); t_.boot_ms = mavlink_msg_system_time_get_time_boot_ms(&m); break;
    case MAVLINK_MSG_ID_SERVO_OUTPUT_RAW: { mavlink_servo_output_raw_t s; mavlink_msg_servo_output_raw_decode(&m, &s); if (s.port == 0) {
      const uint16_t v[8] = {s.servo1_raw, s.servo2_raw, s.servo3_raw, s.servo4_raw, s.servo5_raw, s.servo6_raw, s.servo7_raw, s.servo8_raw}; for (int i = 0; i < 8; i++) t_.servo_us[i] = v[i]; } break; }
    case MAVLINK_MSG_ID_POSITION_TARGET_GLOBAL_INT: {                                         // what it is really steering for
      double la = mavlink_msg_position_target_global_int_get_lat_int(&m) * 1e-7, lo = mavlink_msg_position_target_global_int_get_lon_int(&m) * 1e-7;
      leg_ok_ = have_ && o_.action != A_HOLD && distance_km({la, lo}, o_.leg) < 0.02; break; }
    case MAVLINK_MSG_ID_STATUSTEXT: { char s[51] = {}; mavlink_msg_statustext_get_text(&m, s); if (strstr(s, "Sailboat: Tacking") && !strstr(s, "timed")) tacks_++; break; }
    case MAVLINK_MSG_ID_PARAM_VALUE: {
      char id[17] = {}; mavlink_msg_param_value_get_param_id(&m, id); float v = mavlink_msg_param_value_get_param_value(&m);
      if (want_param_ && !strcmp(id, pname_) && fabsf(v - pval_) < 1e-4f * (1 + fabsf(pval_))) { want_param_ = false; if (!strcmp(id, "SAIL_HEEL_MAX")) heel_ = v; }
      break; }
  }
}

void Link::order(const Order& o) {
  bool moved = !have_ || o.action != o_.action || (o.action != A_HOLD && distance_km(o.leg, o_.leg) > 0.02);
  o_ = o; have_ = true;
  if (moved) { leg_ok_ = false; leg_tx_ = 0; mode_tx_ = 0; }
}

void Link::send_leg() {
  mavlink_message_t m; uint16_t mask = 0x0DF8;                                               // position only
  mavlink_msg_set_position_target_global_int_pack(SYS, COMP, &m, 0, SYS, AP, MAV_FRAME_GLOBAL_INT, mask,
    (int32_t)lround(o_.leg.lat * 1e7), (int32_t)lround(o_.leg.lon * 1e7), 0, 0, 0, 0, 0, 0, 0, 0, 0);
  send(&m);
}

void Link::tick(uint32_t ms) {
  auto due = [&](uint32_t& t, uint32_t every) { if (t && ms - t < every) return false; t = ms ? ms : 1; return true; };
  if (due(hb_, 1000)) { mavlink_message_t m; mavlink_msg_heartbeat_pack(SYS, COMP, &m, MAV_TYPE_ONBOARD_CONTROLLER, MAV_AUTOPILOT_INVALID, 0, 0, MAV_STATE_ACTIVE); send(&m); }
  if (!seen_ || ms - beat_rx_ > 5000) return;                                                 // nobody there
  if (n_req_ < N_STREAMS * 2 && due(req_, 200)) { auto& s = STREAMS[n_req_++ % N_STREAMS]; command(MAV_CMD_SET_MESSAGE_INTERVAL, s.id, s.us); }   // asked twice
  if (want_param_ && due(par_tx_, 1000)) { mavlink_message_t m; mavlink_msg_param_set_pack(SYS, COMP, &m, SYS, AP, pname_, pval_, MAV_PARAM_TYPE_REAL32); send(&m); }
  if (!have_) return;
  float heel = o_.action == A_SAIL_FEATHERED ? STORM_HEEL : HEEL;
  if (o_.action != A_HOLD && heel_ != heel && !want_param_) set_param("SAIL_HEEL_MAX", heel);
  uint8_t want = o_.action == A_HOLD ? M_HOLD : M_GUIDED;
  if (t_.mode != want) { if (due(mode_tx_, 2000)) command(MAV_CMD_DO_SET_MODE, MAV_MODE_FLAG_CUSTOM_MODE_ENABLED, want); return; }
  if (!t_.armed) { if (due(arm_tx_, 5000)) command(MAV_CMD_COMPONENT_ARM_DISARM, 1); return; }
  if (o_.action != A_HOLD && !leg_ok_ && due(leg_tx_, 6000)) send_leg();                      // until it reports steering for this point
}

void Link::fill(Nav& n, uint32_t ms) const {
  auto fresh = [&](uint32_t t, uint32_t lim) { return t && ms - t < lim; };
  n.link_ok = seen_ && ms - beat_rx_ < 5000;
  n.gps_ok = n.link_ok && fresh(pos_rx_, 5000) && fresh(fix_rx_, 10000) && t_.fix >= 3;
  n.wind_ok = n.link_ok && fresh(wind_rx_, 10000);
  if (n.gps_ok) { n.pos = {t_.lat, t_.lon}; n.sog = t_.sog; n.cog = t_.cog; }
  n.heading = t_.heading; n.tws = t_.tws; n.twd = t_.twd;
}
}  // namespace mission
