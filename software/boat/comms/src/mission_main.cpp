// The mission manager on the companion ESP32: connects lib/mission_core (decisions, tested on a PC and in the simulator) and
// lib/mission_link (MAVLink, tested against ArduPilot's own simulator) to the hardware.
//
// It runs in its own task on core 0, because a satellite session can hold the main loop for ten minutes; if this waited behind
// it, the limp-home controller would hear no heartbeat and take the helm. Everything the comms code calls here takes the lock.
//
// Console:  mission start   load the planned route below and sail (before launch only)
//           mission         print what it is doing
//
// Written 25 Dec 2026, not yet built or run on hardware. Pins are placeholders until the box is wired (D30).
#ifndef MISSION_STUB
#include <Arduino.h>
#include <Preferences.h>
#include <esp_task_wdt.h>
#include <sys/time.h>
#include "mission.h"
#include "mission_core.h"
#include "mission_link.h"
using namespace mission;

// ---- pins (placeholders). The S3 has three UARTs: 1 is the camera, 2 the modem, so the Pixhawk's TELEM1 is on UART0 (the console is USB).
static const int PIN_AP_RX = 44, PIN_AP_TX = 43, PIN_AP_POWER = 9;    // Pixhawk UART; its load switch (HIGH = on)
static const int PIN_LEAK = 10, PIN_PUMP = 11, PIN_BEAT = 12;         // SOS leak board (HIGH = wet); pump switch; to limp-home's optocoupler
static const uint32_t AP_BAUD = 57600;

// The plan (docs/Launch_Plan.md): off Hatteras, south of the Grand Banks, 60-70 km south of Scilly, hold 30 km south of the Lizard.
// 42N 48W is not always clear of ice: check the chart before launch and change the route from shore if need be.
static const LatLon PLAN[] = {{35.00, -74.90}, {42.00, -48.00}, {49.20, -7.20}, {49.30, -6.30}, {49.70, -5.20}};

extern const uint8_t mask_start[] asm("_binary____lib_mission_core_data_seamask_bin_start");   // name from embed_files: check at the first build
extern const uint8_t mask_end[] asm("_binary____lib_mission_core_data_seamask_bin_end");

static SeaMask mask; static Config cfg; static Mission* mgr; static Preferences store; static SemaphoreHandle_t lock_;
static void to_pixhawk(const uint8_t* p, uint16_t n, void*) { Serial0.write(p, n); }
static Link ap(to_pixhawk, nullptr);
static Nav nav; static Order order_; static double volts = 0, soc = 1; static bool clock_ok = false;
struct Lock { Lock() { xSemaphoreTake(lock_, portMAX_DELAY); } ~Lock() { xSemaphoreGive(lock_); } };

// ArduPilot counts charge down from "full" at every boot, so after a reboot it can read 100% on a tired battery. The resting voltage
// of a 4-cell LiFePO4 is flat but honest at the bottom: take the lower of the two. (To be replaced by the power manager's count.)
static double soc_from_volts(double v) {
  static const double V[] = {11.0, 12.0, 12.5, 12.8, 12.9, 13.0, 13.1, 13.2, 13.3}, S[] = {0, .05, .10, .17, .25, .40, .60, .80, 1};
  if (v <= V[0]) return 0;
  for (int i = 1; i < 9; i++) if (v < V[i]) return S[i - 1] + (S[i] - S[i - 1]) * (v - V[i - 1]) / (V[i] - V[i - 1]);
  return 1;
}

// One-way 9600 baud to limp-home: every second "H" and a checksum; every hour the route with it, so the backup knows where to go.
static void beat_byte(uint8_t b) {
  uint32_t t = micros(); uint16_t f = (uint16_t)((b << 1) | 0x200);
  for (int i = 0; i < 10; i++) { digitalWrite(PIN_BEAT, f >> i & 1); t += 104; while ((int32_t)(t - micros()) > 0) {} }
}
static void beat(char kind, const uint8_t* p, size_t n) {
  uint8_t sum = kind ^ (uint8_t)n; beat_byte('$'); beat_byte(kind); beat_byte(n);
  for (size_t i = 0; i < n; i++) { beat_byte(p[i]); sum ^= p[i]; }
  beat_byte(sum);
}

static void save_if_changed(bool now) {
  static uint32_t last = 0;
  if (!mgr->dirty() || (!now && millis() - last < 10000)) return;
  State s; mgr->save(s); store.putBytes("state", &s, sizeof s); last = millis();
}

static void mission_task(void*) {
  uint32_t second = 0, off_at = 0, route_at = 0; esp_task_wdt_add(nullptr);
  for (;;) {
    esp_task_wdt_reset();                                  // hung here: the watchdog reboots the companion, and the mission resumes
    while (Serial0.available()) ap.byte(Serial0.read(), millis());
    ap.tick(millis());
    if (off_at && millis() - off_at > 10000) { digitalWrite(PIN_AP_POWER, HIGH); off_at = 0; }
    if (millis() - second >= 1000) {
      second = millis(); Lock l; const Telemetry& t = ap.t();
      if (t.batt_v > 5) { volts += volts ? (t.batt_v - volts) / 600 : t.batt_v; soc = soc_from_volts(volts); if (t.soc_pct >= 0 && t.soc_pct / 100.0 < soc) soc = t.soc_pct / 100.0; }
      ap.fill(nav, millis()); nav.now = millis() / 1000 + 1; nav.soc = soc; nav.leak_low = digitalRead(PIN_LEAK);
      if (nav.gps_ok && t.unix_us > 1700000000000000ull) {
        time_t gps = t.unix_us / 1000000, us = time(nullptr);
        if (!clock_ok || llabs((long long)gps - us) > 2) { timeval tv = {gps, 0}; settimeofday(&tv, nullptr); clock_ok = true; }
      }
      Order o = mgr->step(nav); order_ = o; ap.order(o);
      digitalWrite(PIN_PUMP, o.pump);
      if (o.power_cycle_autopilot) { digitalWrite(PIN_AP_POWER, LOW); off_at = millis() | 1; }
      if (o.fresh) Serial.printf("[mission] %s; heading %.0f; waypoint %u; wind %.0f at %.1f m/s; battery %.0f%%\n", why_text(o.why), o.heading, mgr->waypoint(), nav.twd, nav.tws, 100 * soc);
      if (o.heartbeat) {
        beat('H', nullptr, 0);
        if (!route_at || millis() - route_at > 3600000) { const State& s = mgr->state(); uint8_t b[1 + 8 * 20]; int k = 0; b[0] = 0;   // the next 20 points
          for (int i = s.wp; i < s.n_route && k < 20; i++, k++) memcpy(b + 1 + 8 * k, &s.route[i], 8);
          b[0] = k; beat('R', b, 1 + 8 * k); route_at = millis() | 1; }
      }
      save_if_changed(false);
    }
    vTaskDelay(pdMS_TO_TICKS(10));
  }
}

void mission_begin() {
  pinMode(PIN_AP_POWER, OUTPUT); digitalWrite(PIN_AP_POWER, HIGH); pinMode(PIN_PUMP, OUTPUT); digitalWrite(PIN_PUMP, LOW);
  pinMode(PIN_BEAT, OUTPUT); digitalWrite(PIN_BEAT, HIGH); pinMode(PIN_LEAK, INPUT_PULLDOWN);
  Serial0.setRxBufferSize(2048); Serial0.begin(AP_BAUD, SERIAL_8N1, PIN_AP_RX, PIN_AP_TX);
  lock_ = xSemaphoreCreateMutex(); mgr = new Mission(cfg, mask);
  if (!mask.begin(mask_start, mask_end - mask_start)) Serial.println("[mission] NO COASTLINE MASK: everything counts as land. Do not launch.");
  store.begin("mission", false); State s;
  if (store.getBytes("state", &s, sizeof s) == sizeof s && mgr->restore(s)) Serial.printf("[mission] resumed: mode %u, waypoint %u of %u\n", s.mode, s.wp, s.n_route);
  else Serial.println("[mission] no saved mission: drifting. Type  mission start  before launch.");
  xTaskCreatePinnedToCore(mission_task, "mission", 16384, nullptr, 5, nullptr, 0);
}
void mission_loop() {}
bool mission_clock_ok() { return clock_ok; }
bool mission_point_at_sea(int32_t la, int32_t lo) { Lock l; return mgr->at_sea(la, lo); }
void mission_apply(const dronemsg::Command& c) {
  Lock l;
  if (c.op == dronemsg::REBOOT) { Order o; (void)o; digitalWrite(PIN_AP_POWER, LOW); delay(3000); digitalWrite(PIN_AP_POWER, HIGH); return; }   // target 1, the autopilot
  mgr->apply(c, nav); save_if_changed(true);
}
bool mission_fill_report(dronemsg::Report& r) {
  Lock l; const Telemetry& t = ap.t(); auto u16 = [](double v) { return (uint16_t)(v < 0 ? 0 : v > 65535 ? 65535 : v); };
  r.time = (uint32_t)time(nullptr); r.lat = (int32_t)(t.lat * 1e7); r.lon = (int32_t)(t.lon * 1e7);    // the last fix, even if it is old: the fault bit says so
  r.sog_cms = u16(t.sog * 100); r.cog_cdeg = u16(t.cog * 100); r.heading_cdeg = u16(t.heading * 100);
  double a = (t.twd - t.heading) * M_PI / 180, x = t.tws * cos(a) + t.sog, y = t.tws * sin(a);         // apparent wind, from the averaged true wind
  r.awa_ddeg = (int16_t)(atan2(y, x) * 1800 / M_PI); r.aws_cms = u16(hypot(x, y) * 100);
  r.batt_mv = u16(volts * 1000); r.soc = (uint8_t)(soc * 100); r.leak = nav.leak_low; r.mode = mgr->mode(); r.wp_index = mgr->waypoint();
  r.pump_runs = mgr->pump_runs(); mgr->clear_pump_runs(); r.faults |= order_.faults;
  return true;
}
bool mission_console(const char* line) {
  if (strncmp(line, "mission", 7)) return false;
  Lock l;
  if (!strcmp(line, "mission start")) { mgr->start_new(PLAN, sizeof PLAN / sizeof *PLAN, nav.gps_ok ? &nav.pos : nullptr); save_if_changed(true); }
  Serial.printf("[mission] mode %u; %s; waypoint %u of %u; GPS %d wind %d autopilot %d; battery %.1f V %.0f%%; heartbeat %d; mask %s\n", mgr->mode(), why_text(order_.why),
                mgr->waypoint() + 1, mgr->state().n_route, nav.gps_ok, nav.wind_ok, nav.link_ok, volts, 100 * soc, order_.heartbeat, mask.ok() ? "ok" : "MISSING");
  return true;
}
void mission_log(const char* line) { Serial.println(line); }
#endif
