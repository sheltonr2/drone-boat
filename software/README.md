# Rev F software: satellite link, shore server and camera

Started 28 Nov 2026 while the simulator ran on the PC. This is the comms half of the "Software plan" in docs/Build_Plan.md, written for Rev F (docs/Design_RevF.md): the RockBLOCK Plus 9704 on Iridium IMT, and the stern-post camera. The mission manager (25 Dec 2026) is below; `boat/comms/src/mission.h` joins the two.

**Status:** everything that can run on a PC has been run and its tests pass. The firmware has been checked for syntax against stand-in Arduino headers only. None of it has run on a real ESP32, camera or modem. The bench test below is the next step.

## What's here

| Folder | What it is | Runs on | Tested |
|---|---|---|---|
| [`protocol/`](protocol) | The message format ([PROTOCOL.md](protocol/PROTOCOL.md)) and its reference codec, `dronemsg.py` | Anywhere | `test_dronemsg.py` |
| [`shore/`](shore) | Shore server: Cloudloop webhook, SQLite store, photos, dashboard, signed commands, "meet the boat" with a coastline check. Python standard library only | A small always-on computer or cloud host, behind HTTPS | `test_shore.py`, with `fake_boat.py` |
| [`boat/lib/dronemsg`](boat/lib/dronemsg) | The boat's codec in portable C++, with its own SHA-256/HMAC and CRC | Companion ESP32 | Byte-for-byte against the Python codec's vectors |
| [`boat/lib/camlink`](boat/lib/camlink) | Framing for the UART between the companion and the camera | Both ESP32s | `test_camlink.cpp` |
| [`boat/lib/comms_core`](boat/lib/comms_core) | The session logic: report, daily photo, photo parts, sending, receiving and checking commands | Companion ESP32 | `test_comms.cpp`, with a fake boat, camera and modem |
| [`boat/lib/mission_core`](boat/lib/mission_core) | **The mission manager's decisions:** route, tacking, land checks, storms, safe mode, leak pump, failures, and a 600 KB coastline mask | Companion ESP32 | `test_mission.cpp`; also sails the simulator |
| [`boat/lib/mission_link`](boat/lib/mission_link) | MAVLink between the mission manager and ArduPilot | Companion ESP32 | Against ArduPilot's own simulator, `sitl_test.py` |
| [`boat/comms`](boat/comms) | Companion firmware (Feather ESP32-S3 with PSRAM): the modem, the camera power and UART, flash settings, bench console | Companion ESP32 | Syntax only |
| [`boat/camera`](boat/camera) | Camera firmware (XIAO ESP32S3 Sense): full-size photo to SD, a 10 KB still or a clip on request | Camera | Syntax only |

Run every test: `python software/run_tests.py` (the C++ tests need g++ or clang++; on the Windows PC they are skipped unless one is installed).

## How a day works

1. At each report time (every 4 hours by default) and at the photo time (16:00 UTC by default), the companion wakes the modem.
2. If a photo is due, it switches the camera on. The camera saves a full-size photo and an XGA copy to its SD card, and returns a 640 × 480 still of 10 KB or less. Then the camera is switched off again.
3. The companion sends one message: the 43-byte report, the acknowledgement of the last commands, and the photo. Without a photo it is 51 bytes.
4. It listens for a minute for commands that the shore has queued. It checks each command message's signature and sequence number and every value. If any check fails it applies none of them. Route, mode and hold go to the mission manager. Photo, report-interval and camera commands are handled in the comms code.
5. If a command asks for a photo, a clip or diagnostics, a second session follows at once, so the answer doesn't wait 4 hours.
6. The shore server stores the report and saves the photo. The dashboard shows them with the track and each command's status.

## Meet the boat (`/meet`)

On a phone, open the dashboard's **Meet the boat** page and tap **Use my location**. The browser asks first, and this only works over HTTPS. The server then:

- finds the nearest point at sea with 1.5 km (or a clearance you choose) between it and any land, reef, charted hazard or shallow, using the same detailed coastlines as the simulator (`seamask.py`);
- shows how far that point is from you, and how far from the boat at its last report;
- gives a rough straight-line arrival time (2.5 km/h typical, 1.5-3.5 km/h range), and warns if the direct line crosses land or reefs;
- on **Send to the boat**, signs one message with three commands: hourly reports, HOLD at the point within 1 km, and a photo now.

Go out to the boat by small boat; don't bring it in to the shore. The coastlines cover the Virgin Islands, Cornwall and Scilly, and Hatteras. Anywhere else, the page says so, and a HOLD has to be picked on a chart. Every HOLD, GOTO and route point sent from the dashboard is now checked the same way, and a point on land is refused before it is signed.

## The mission manager

ArduPilot steers, trims the wing and tacks. Every 10 minutes the mission manager gives it one leg to sail: a point at most 15 km ahead, on a line it has checked for land.

| When | It does |
|---|---|
| Sailing | Heads for the next waypoint, or beats or runs at the best angle for the wind. A waypoint counts within 25 km, or once it's behind the boat on both legs |
| Land or a geofence ahead, on the heading or on the track the current gives | Takes the nearest clear heading, keeping 3 km off each side. If every way is shut, it sails the longest clear run |
| Wind over 20 m/s | Runs off at 140° to the wind with the wing eased, keeps one gybe, still checks for land, and goes back to the course below 18 m/s |
| Within 3 km of the last waypoint | Holds: drifts within 2 km, and sails back when it leaves |
| Battery under 25% | Safe: wing feathered, no steering, until it passes 45% |
| Leak | Pumps and sails on. If the probe is still wet after 10 minutes of pumping: safe, until it has been dry for 30 |
| Autopilot silent for 3 minutes | Power-cycles it up to three times, then stops the heartbeat, so the limp-home controller takes over |
| No GPS or no wind data for 30 minutes | Stops the heartbeat, so limp-home takes over: it has its own GPS and needs no vane |
| Reboot | Resumes the saved mission after a minute of good data |
| Its own failure | The boat finishes the checked leg and stays near its end; limp-home takes over after 10 minutes |

**What the tests showed (25 Dec 2026)**

- **Same decisions as the simulator's autopilot** with matching settings: identical in 20,000 random situations and in 59 of 60 whole voyages; the other had the same outcome and ended about 200 m away after 182 days, most likely rounding. So the simulator's results apply to that core (`collab/runs_047/match_test.py`).
- **With the boat's own settings** (3 km margin, its own mask, one gybe in storms) 39 of 60 arrived against 42 on made-up weather: too few to tell apart. **On real weather (run 048, 26 Dec 2026, 1,250 voyages) 81.8% arrived against 82.8%**, and 53.0% were still reporting in both: no measurable difference. One sound boat was still carried on to Scilly. A 6 km margin does better than 3 at no cost to arrivals (run 049), but is not adopted yet ([Launch_Plan.md](../docs/Launch_Plan.md)).
- **Against ArduPilot 4.8-dev's sailboat simulator:** it beat upwind to a mark, dropped to HOLD on a low battery and recovered, ran off in a storm, stopped at the end of its leg when the companion died, and went round the Isles of Scilly when the route led straight through them.
- **Three faults found and fixed:** the boat passed Scilly at 200 m, because a bare line of sight grazes the coast (now about 3 km); in a storm with the target dead upwind it kept gybing; and a sharp corner in a route was cut. The simulator's own autopilot still has all three.

**Not proven yet:** everything on real hardware; easing the wing in a storm (Test R); steering gains (Test S); a vane that sticks instead of failing; the state of charge after a Pixhawk reboot, which is only estimated from voltage.

To run the ArduPilot tests, see the top of `sitl_test.py`. Simulator runs can use this code with the autopilot key `"mission_core": "boat"` (needs a C++ compiler).

## Setting up (when the hardware is here)

1. **Key.** On your own computer, run `python software/shore/make_key.py`. It prints 64 hex digits. Put them in the shore server's `config.json` (or the `DRONE_BOAT_KEY_HEX` environment variable). Type `key <the digits>` on the companion's USB console. Never commit the key: anyone with it can steer the boat.
2. **Shore server.** Copy `shore/config.example.json` to `config.json` and run `python server.py --config config.json`. Put it behind HTTPS with a reverse proxy or a tunnel, and set a dashboard password and a webhook secret. In Cloudloop, point the boat's HTTP webhook at `https://<your host>/cloudloop/<webhook secret>`. Keep `"send": false` until the bench test has shown the send endpoint working, then set the Cloudloop token and thing id and turn it on.
3. **Companion.** `cd software/boat/comms && pio run -t upload`. Set the pins in `src/main.cpp` from the wiring sheet (D30). The RockBLOCK library holds 5,000-byte messages by default on Arduino; the build sets `IMT_PAYLOAD_SIZE=12000` for a 10 KB photo. If the library ignores the flag, edit its `imt_queue.h`.
4. **Camera.** `cd software/boat/camera && pio run -t upload`, with a FAT32 microSD card in.

## Bench test (adds to docs/Design_RevF.md "Tests to add")

1. Camera alone, on USB: check it says HELLO at 921600 baud, then that a PHOTO request returns a still under 10 KB and writes `_full` and `_large` files to the card.
2. Companion and camera: type `time <unix seconds>`, then `now`. Check the console log, and that the camera's 5 V switches off afterwards.
3. Add the modem, outdoors with a clear sky. Check that `now` delivers the message to the shore server's webhook and the dashboard shows the report and photo. **Check the webhook's JSON field names against `extract_payload()` in `shore/server.py` now.** Keep the raw body: the server stores it in `raw`, and `server.py --replay` decodes failed ones again after a fix.
4. Send a HOLD and a PHOTO from the dashboard with `send` on. Check that the boat applies them, the photo comes back in a second session, and the command shows "applied".
5. Measure the energy of a report session and a photo session (Design_RevF.md estimates 25 J and 90 J) and update `designs/revF_design.json`.

## Open points

- `rbBegin()`'s port name on Arduino: check the library's `ArduinoBasicSendandReceive.ino` example.
- Cloudloop's send endpoint (`Data/DoSendImtMessage`, Base64 payload) and the webhook body come from Ground Control's documentation. Both are unverified until the bench test.
- The pins in `boat/comms/src/main.cpp` are placeholders until the box is wired.
- Bigger messages: a stored large photo (60-100 KB) goes in about 12 KB parts, one per session, unless the library's payload size is raised (about 230 KB of RAM at 100 KB, per its README).
- The power manager's sleep schedule and the limp-home controller's code are still to write.
- The pins, and which UART goes to the camera, modem and Pixhawk, differ between D30 and the code. Settle them when the box is wired.
- The name of the embedded coastline mask in `mission_main.cpp` needs checking at the first PlatformIO build.
