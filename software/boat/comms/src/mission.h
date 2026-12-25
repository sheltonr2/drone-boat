// The mission manager's side of the companion, as the comms code sees it. mission_main.cpp is the real one (lib/mission_core for
// the decisions, lib/mission_link for MAVLink). Build with -DMISSION_STUB to bench-test the comms without a Pixhawk (mission_stub.cpp).
#pragma once
#include <stdint.h>
#include "dronemsg.h"

void mission_begin();
void mission_loop();                                        // called every 50 ms between sessions (the real one runs in its own task)
bool mission_console(const char* line);                     // a console line for it; false if it is not one
bool mission_clock_ok();                                    // true once the clock is set from GPS
bool mission_fill_report(dronemsg::Report& r);             // position, wind, power, mode, faults: everything but the comms fields
bool mission_point_at_sea(int32_t lat_e7, int32_t lon_e7);  // the coastline mask; false rejects the whole command message
void mission_apply(const dronemsg::Command& c);             // SET_ROUTE, GOTO, MODE, HOLD, GEOFENCE, REBOOT (autopilot)
void mission_log(const char* line);                         // to the SD log
