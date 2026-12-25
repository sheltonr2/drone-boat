# Solar-Sail Ocean Drone: Build Plan

Nov 1, 2026 · brought up to Rev F on Dec 22, 2026 · @Randolph

## Mission and design targets

The plan is a 1.5 m sealed, self-righting sailboat. It sails west to east across the North Atlantic, then keeps roaming for as long as it survives. It reports by Iridium satellite and accepts commands from shore. The first budget was under $2,000; the Rev F parts list comes to about $5,040.

| Target | Value |
| --- | --- |
| Length overall | \~1.5 m (under the 2.4 m Microtransat small class) |
| Displacement | 28.7 kg (Rev F), 32% of it in a 9.2 kg ballast bulb |
| Primary propulsion | Rigid wing sail (no cloth to tear) |
| Backup propulsion | None (Rev C, 10 Nov 2026: sail-only, no thruster provision) |
| Solar | 20 W: two stock 380 × 250 mm panels on deck (Rev E3; the first plan was 40–60 W) |
| Battery | \~200 Wh LiFePO4 (12.8 V, 15–20 Ah) |
| Average power draw | Under 1.5 W while sailing: **a target, not yet measured.** The autopilot alone may draw 2–2.5 W (see Power manager, below) |
| Comms | Iridium IMT (Rev F), two-way, a report every 1–6 h and a photo a day (docs/Design_RevF.md; was Iridium SBD) |
| Endurance goal | 6+ months, no maintenance |
| Route | Off Hatteras, North Carolina, to Europe, aiming for Cornwall and the Isles of Scilly; launch in May (changed 13 Nov 2026; docs/Launch_Plan.md) |

The plan is built around testing gates, not deadlines. The first ocean launch is planned for **1–20 May 2028** (Randolph, 23 Nov 2026), after a full year of bench, lake and coastal trials; the phase dates are in the [Launch Plan](Launch_Plan.md#timeline).

## System architecture

The boat is designed so nothing needs to open at sea: every penetration is either a sealed shaft or a cable gland. Robustness matters more than performance. Every past failure has come from leaks, broken steering, or fouling.

**Hull and keel.** Build a narrow monohull in fiberglass over a foam core. A deep fin keel with a lead bulb makes it self-righting from 180°. Rev C: two glassed-in bulkheads split the hull into three spaces; the bow and stern are foam-filled solid, and fitted, removable foam blocks fill the dry bay around the boxes so 3 L or less can flood. The battery sits in its own sealed box. One leak can no longer swamp it. Use a weed-shedding swept-back keel and rudder leading edges, because Sargassum and fishing line are common killers.

**Wing sail.** Use a free-rotating rigid wing with a small tail flap (the Saildrone approach). The wing weathervanes on its own, and a tiny servo on the tail sets the angle of attack. That takes a fraction of the power of winching a sail. Because the wing can always swing to point into the wind, the boat sheds load in a storm.

**Rudders.** Rev C fits two spade rudders, 100 mm either side of the centreline, each on a stainless shaft in its own trunk with its own servo, so either one can steer alone (one rudder servo was a single point of failure in a quarter of simulated voyages). Drive each with a sealed servo (a worm-gear servo that holds position with no power is a later upgrade). Rudder friction nearly ended the Oshen crossing, so oversize the bearings.

**Thruster.** Removed in Rev C. It was never in the sail-only budget, the simulator never used it, and it was one more fitting to leak.

**Power.** Fit two flexible 12 V panels in the deck bays (none on the wing). Route them through an MPPT charge controller (Victron 75/10 or a Genasun GV-5) into a LiFePO4 pack with a cold-charge cutoff. (Rev C drops the separate backup lithium cell: the independent YB3 backup tracker now covers a main-power failure.)

**Electronics.** Mount everything in a sealed IP68 box potted to the hull, with desiccant packs and a humidity sensor. The parts are a Pixhawk-class autopilot, a GPS with a compass, a wind vane with an angle encoder, an ESP32 companion computer. Rev D: every board is conformal-coated and the sensors, power boards and wire joints are potted (docs/Potting_Spec.md); the modem is a factory-encapsulated RockBLOCK Plus in the hatch lid, outside the box; the main GPS sits on the stern post, clear of the solar panels; and a separate potted limp-home controller with its own GPS, compass and power feed takes over the starboard rudder and the tail if the main box dies (docs/Limp_Home_Spec.md).

## Satellite comms and commanding

One RockBLOCK (Rev D: a RockBLOCK Plus) handles both directions, so commanding adds no hardware. Each time the boat wakes to send a report, the same Iridium session downloads any commands you've queued for it. Your commands reach the boat at its next report: within 1–6 hours, depending on the interval you set.

**How a command gets to the boat**

1. You type a command into your shore dashboard.
2. The dashboard encodes it, signs it, and posts it to Ground Control's RockBLOCK web API. The API queues it at the Iridium gateway (up to 270 bytes per message).
3. At its next scheduled report, the boat sends its status (up to 340 bytes) and receives the queued message in the same session.
4. The boat checks the signature and sequence number, applies the command, and confirms it in the next report.
5. Ground Control forwards every report to your server by webhook (an HTTP POST). The dashboard decodes it and plots the position.

**Status report (\~45 bytes, packed binary, 1 credit)**

Time, latitude/longitude, speed and heading, apparent wind angle and speed, battery voltage and state of charge, solar watts, wing and rudder angles, and internal humidity. It also carries leak sensor flags, mode, current waypoint index, last command sequence received, and fault bits.

**Command set (version 1)**

| Command | What it does |
| --- | --- |
| `SET_ROUTE` | Replace the waypoint list (up to \~20 points per message) |
| `GOTO` | Go to one point, then hold station |
| `MODE` | Switch between sail, station-keep, drift/heave-to, and safe |
| `SET_REPORT` | Change the reporting interval (30 min to 24 h) |
| `GEOFENCE` | Add or clear keep-out zones (shipping lanes, coastlines) |
| `DIAG` | Request one detailed diagnostics packet |
| `REBOOT` | Restart the companion computer or the autopilot |

**Security and fail-safes**

- Each command carries an increasing sequence number and a truncated HMAC-SHA256 signature (length and layout in [`software/`](../software/README.md)) made with a secret stored on the boat. If someone gets into your Ground Control account, they still can't steer the boat.
- The boat range-checks every value. A waypoint on land, or a report interval under 30 minutes, is rejected and flagged in the next report.
- The boat never depends on you. With no commands it keeps flying its last route. It goes to safe mode (heave-to, reports every 12 h) when the battery falls below 25%. A leak alone no longer stops it: since Rev E the pump starts and the boat sails on, and it goes to safe mode only if the water passes 1 kg with the pump running.

**Rev F (adopted 27 Nov 2026): a photo a day.** A RockBLOCK Plus 9704 (Iridium IMT) replaces the RockBLOCK Plus in the same bowl, and a camera on the stern post sends one ~10 KB still a day with a report. Commands work as above, but the shore server takes Ground Control's IMT webhook instead of the SBD one, and a message can be up to 100 KB instead of 270 or 340 bytes. A new `PHOTO` command asks for more. Details in docs/Design_RevF.md.

**Airtime cost**

RockBLOCK line rental is [$17/month](https://groundcontrol.com/?p=1671). Credits cost $0.12–$0.20 each, and [one credit covers 50 bytes](https://core-electronics.com.au/rockblock-9603-with-usb-cable-iridium-satellite-modem-bundle.html). Checking for commands when none are waiting [also uses a credit](https://adafruit.com/product/4521). Piggyback every check on a report so you never pay for an empty mailbox check.

| Report interval | Credits/month | Approx. total/month |
| --- | --- | --- |
| Every 1 h | \~720 | \~$105 |
| Every 2 h | \~360 | \~$60 |
| Every 4 h | \~180 | \~$40 |
| Every 12 h (safe mode) | \~60 | \~$25 |

The totals assume 1,000-credit bundles and include line rental. Use 4-hour reports while crossing open ocean, then switch to hourly near coasts or in bad weather.

Rev F is billed by the kilobyte instead: IMT plans are $25 (50 KB), $34 (250 KB), $42 (500 KB) or $50 (1 MB) a month with a 3-month minimum and $0.30–$0.50 per KB over. Reports every 4 hours plus a photo a day come to about 310 KB a month, so about $42 a month on the 500 KB plan (SBD at 4-hour reports: about $39).

## Software plan

Use ArduPilot Rover's built-in sailboat mode for steering and sail trim. Your custom code, written with Claude Code, covers only the mission logic, power management and satellite link. That keeps the custom code small and testable.

| Layer | Runs on | Source | What it does |
| --- | --- | --- | --- |
| Autopilot | Pixhawk | ArduPilot Rover (stock, sailboat mode) | Steering, tacking, wing trim, waypoint following |
| Mission manager | ESP32 (MAVLink to the Pixhawk) | Custom, built with Claude Code | Route, land checks, storm rule, safe mode, leak pump, watchdog. Written 25 Dec 2026 ([`software/`](../software/README.md)), tested on a PC and against ArduPilot's simulator, not yet on hardware. Weather avoidance is a new route sent from shore |
| Comms | ESP32 + RockBLOCK | Custom | Packing reports, unpacking and verifying commands, scheduling |
| Power manager | ESP32 | Custom | Switches the sensors, camera and modem off between tasks. **Open problem:** this line used to switch the Pixhawk off too, but the boat has to steer the whole time ([Fatigue_Review.md](Fatigue_Review.md)), so the Pixhawk must stay on. The simulator allows it 1.1 W; published figures for an older Pixhawk setup are 2–2.5 W, which 20 W of panels can't always carry (28% of simulated voyages dropped below 25% battery at 2.25 W, run 046). Measure it on the bench before buying anything that depends on it. **Not written yet** |
| Limp-home (Rev D) | Second ESP32, potted, in P21 | Custom, about 600 lines | Listens for the main box's heartbeat; after 10 silent minutes steers for the next waypoint with the starboard rudder and tail; hands back after 30 minutes of heartbeat |
| Shore server | Small cloud service | Custom | Webhook receiver, decoder, command signer, database |
| Dashboard | Web page | Custom | Map track, charts, command form, alerts by email or text |

**Rev F, started 28 Nov 2026:** the comms, camera and shore parts are in [`software/`](../software/README.md): the message format (it replaces the SBD layout above), the shore server and dashboard, and the companion's comms and camera firmware, tested on a PC. The mission manager followed on 25 Dec 2026. The power manager and limp-home code are still to write.

**Build order with Claude Code**

1. Define the report and command packet formats in one shared file, used by both the boat code and the shore server.
2. Write the shore server and dashboard first, and test them with a RockBLOCK on your desk.
3. Write the ESP32 comms and power manager. Measure real current draw at each step.
4. Run ArduPilot SITL (its software simulator) in sailboat mode. Drive it from the mission manager and replay real North Atlantic wind data.
5. Add the watchdogs: a hardware watchdog timer, a brown-out reset, and an automatic safe mode after any reboot.

## Recommended parts

Every part below runs on 12.8 V or 5 V and works with stock ArduPilot. The picks favour well-documented hobby and marine-robotics parts over the cheapest option. Prices are US street prices checked in November 2026 where linked. The rest are estimates and are marked with \~.

| Subsystem | Recommended part | Why this one | Price (USD) |
| --- | --- | --- | --- |
| Satellite modem | [RockBLOCK Plus](https://www.groundcontrol.com/wp-content/uploads/2026/08/RockBLOCK-Plus-Data-Sheet.pdf) (Rev D; was the RockBLOCK 9603) | Same Iridium SBD service and code, in a factory-encapsulated case with its own antenna, 9–30 V supply, RS-232 link. Mounted in bowl P23 in the hatch lid. **Rev F: [RockBLOCK Plus 9704](https://store.groundcontrol.com/products/rockblock-plus-9704) (Iridium IMT), same puck and bowl** | \~450 (price not confirmed); Rev F 479 |
| RS-232 level shifter | MAX3232-class breakout | Links the RockBLOCK Plus to the companion ESP32 | \~5 |
| Limp-home controller (Rev D) | ESP32-S3 Feather, Micro M10 GPS, BNO085, 6 V regulator, 4-channel servo mux, ideal diodes, fuse, cases P21/P22 | docs/Limp_Home_Spec.md | \~190 |
| ~~Satellite antenna~~ (deleted in Rev D: the RockBLOCK Plus has its own) | [Ground Control External Iridium Patch Antenna](https://store.groundcontrol.com/products/external-iridium-patch-antenna) (2J7426MPz) | Passive, outdoor-rated, comes with a 1.8 m SMA cable; mount on the mast stub above the deck | 30 |
| ~~Modem cable~~ (deleted in Rev D) | [RockBLOCK 9603 Tails Cable](https://store.groundcontrol.com/collections/accessories) | Pre-stripped leads to wire straight to the ESP32 | 17 |
| Autopilot | [Holybro Pixhawk 6C Mini (Model A)](https://pyrodrone.com/collections/everything-excluding-dji/products/holybro-pixhawk-6c-mini-model-a-flight-controller-only) | H7 processor, IMU redundancy, supported by ArduPilot, rated −40 to 85 °C | 177 |
| GPS + compass | [Holybro Micro M10 GPS](https://rcdrone.top/products/holybro-micro-m10-gps-module) | u-blox M10, 4 constellations, IST8310 compass, small enough to fit in the enclosure lid | 37 |
| Companion computer | Adafruit Feather ESP32-S3 | Low deep-sleep current, two spare UARTs (Pixhawk + RockBLOCK), and good Arduino/PlatformIO support for Claude Code | \~18 |
| Wind vane sensor | AS5600 magnetic angle encoder + 3D-printed vane on a ceramic bearing | Contactless, so nothing wears out; reads the vane through a sealed cap | \~20 |
| Humidity/temperature sensor | Bosch BME280 breakout | Detects slow leaks and condensation before water pools | \~10 |
| Leak sensor | [Blue Robotics SOS Leak Sensor](https://www.robotshop.com/products/sos-leak-sensor) | Four probes for the bilge and enclosure; outputs a 3.3/5 V logic signal | 35 |
| Charge controller | [Genasun GV-5-Li-14.2V](https://reach.dog/shop/build-the-power/products/genasun-gv-5-lithium-14-2-volt-mppt) | 4S LiFePO4 profile, up to 65 W panels, 0.125 mA at night, rated −40 to 85 °C, 10-year warranty | 104 |
| Battery | [Bioenno BLF-1215A, 12 V 15 Ah LiFePO4](https://www.bioennopower.com/collections/all/ebike-batteries?page=1) | 192 Wh, which matches the 200 Wh target; compact and well known in ham-radio field use | 150 |
| Backup tracker | YB3 (Yellowbrick), own battery, GPS and Iridium modem, on platform P19 on the stern post | Keeps reporting if the main box dies (docs/Backup_Tracker.md). Replaces the backup D-cell in Rev C | \~630 (check current) |
| Solar | Two \~20 W ETFE semi-flexible panels, about 42 × 28 cm each, wired in parallel | Must fit the deck: a [Renogy 50 W flexible](https://offgridstores.com/products/renogy-50-watt-12-volt-flexible-monocrystalline-solar-panel) is 67 × 51 cm, wider than the hull. ETFE resists salt and UV better than PET | \~80 |
| Thruster | Removed in Rev C | Sail-only | 0 |
| Rudder actuators | Rev E: 2 × [Blue Trail SER-2000](https://www.bluetrailengineering.com/product-page/underwater-servo-ser-200x) sealed servo kit ($215, 200 m, titanium 6 mm D-shaft, takes a standard-size servo with a 25T spline) with a DFRobot 25 kg magnetic-encoder servo inside (about $22) and a WetLink penetrator. Was 2 × Savöx SW-1210SG | Sealed, no potentiometer; cradles P12, arms P26, spring links in the pushrods | \~474 |
| Wing-tail actuator | Rev E: DFRobot 25 kg magnetic-encoder servo, potted in P09, with detent P25 (two 6 × 3 N52 magnets, a 6 × 1 steel disc). Was a Savöx SW-1210SG | Fails at ±8° rather than free | \~32 |
| Bilge pump (Rev E) | 12 V self-priming diaphragm pump, D28 motor, about 0.5 L/min; strainer, 6 mm hose, inline check valve, 1/4 in. through-deck fitting | Spacer P24 on the mast tube; docs/Design_RevE.md | \~50 |
| Leak checks (Rev E) | 2 × immersion-rated membrane vents (Gore PolyVent class, M12), BME280 humidity and pressure board, Schrader valve with cap | Hatch lid, box lid, bulkhead x 300 | \~40 |
| Rudder bearings | 4 × [igus iglide](https://www.igus.com/info/industries-marine) J or T500 flanged bushings on two 316 stainless stocks, plus a lip seal and boot on each trunk top | Self-lubricating, saltwater-proof, no grease to wash out; the trunk tops go under in a knockdown | \~55 |
| Cable penetrations | [Blue Robotics WetLink Penetrator LC (M10)](https://www.robotshop.com/products/bluerobotics-wetlink-penetrator-lc-1-pack-m10-65-mm) × 6 | Rated to 95 m; no glue or potting; solar, antenna/sensors, slip ring, light, and two in the aft bulkhead for the rudder servos | 78 |
| Electronics box | Hammond 1554-series IP68 polycarbonate enclosure | NEMA 6P rated; UV-stabilized; screw-down gasket lid | \~40 |
| Radar reflector | [Davis Emergency Radar Reflector 151](https://davisinstruments.com/products/emergency-radar-reflector) | 11.5 in across and about 1 lb, which suits a 1.5 m boat | 38 |
| Hull | Divinycell H80 foam core (10 mm), 6 oz E-glass, West System 105/205 epoxy | Standard cored-composite layup; forgiving for a first-time builder | \~350 |
| Ballast | \~9.2 kg lead, cast into the keel bulb (Rev C: D72) | Gives self-righting stability; scrap lead works | \~67 |
| Wing sail | XPS foam ribs + glass skin on a 30 × 26 mm carbon tube spar (Rev C), two 6806-2RS 316 stainless bearings | Light, rigid, weathervanes freely; about 1.8× the bending strength of the 25 mm spar (docs/Storm_Loads.md) | \~155 |
| Wiring and safety | Marine tinned wire, inline fuses, hi-vis paint, labels, ID plate, all-round white LED light (Rev C) | Bare copper corrodes within weeks at sea | \~85 |
| Hull fill and battery box (Rev C) | About 60 L of XPS board, bulkhead foam and glass, battery-box materials | A leak can't swamp the boat | \~55 |
| Testing | Lake-prototype hull (foam and fiberglass, rough finish) | Breaks first so the ocean boat doesn't | \~100 |

**Three changes to the architecture above, prompted by the parts**

- **Rudder seal:** run the rudder tube up above the waterline inside the hull. Then you don't need a lip seal at all, which removes one leak path.
- **Rudder actuator:** the Savöx is a hobby servo, so it holds position only while powered. Use a balanced rudder, with about 15% of its area ahead of the stock, so it needs little holding force. Cut its power between course corrections. A worm-gear drive is a version-2 upgrade.
- **Cold charging:** I couldn't confirm that the Bioenno pack has a low-temperature charge cutoff. North Atlantic surface water stays above freezing in summer, but have the ESP32 switch off solar input below 2 °C as a backstop.

**Added by the drawing set (Rev A)**

- **Slip ring:** the wing turns freely through 360°, so the tail servo's wires pass through a 6-wire, 12.5 mm capsule slip ring in the bottom of the spar (about $15).
- **Hull:** 400 mm beam, 230 mm deep, built from foam strips over 9 frames. The waterline sits at about 21 kg all-up.
- **Stern stub:** the antenna, wind vane and radar reflector go on a 20 mm tube on the transom. That keeps them clear of the tail as it sweeps round.

**Changed in Rev B (Nov 8, 2026)**

- **Wing counterweight:** the lead now sits in a printed pod (P18) on a 12 mm carbon arm, 300 mm forward of the spar axis, instead of in the wing's nose pocket. It needs about 0.8 kg of lead shot; the nose pocket would have needed about 7.6 kg, taking the boat to 27.5 kg.
- **Effect in the simulator:** the boat stays at about 21 kg with a stronger righting curve (GM 0.20 m vs 0.11 m). Crossings run about 4 days faster in identical weather (about 80 vs 84 days).
- **Parts:** spar clamp P08 gains a forward socket; new pod P18. Supplies add about 1 kg of lead shot and 246 mm more 12 mm carbon tube (about $10 extra).

**Changed in Rev C (Nov 10, 2026)**

The first Monte Carlo on real weather (250 voyages, 2023) showed what actually ends voyages: a leak swamped the boat in a third of them, the wing broke in a knockdown, and a single rudder servo failure left the boat drifting in a quarter of them. Rev C answers those three:

- **Foam-filled hull, two bulkheads, sealed battery box:** a leak can add at most about 3 kg of water, so it can't swamp the boat (D03, D09; templates T17, T18).
- **Twin rudders,** each with its own trunk, servo and tiller, 100 mm either side of the centreline: either one steers alone (D05; P11, P12, P13 × 2).
- **30 × 26 mm spar on 6806-2RS bearings** (was 25 mm / 6805): about 1.8× the bending strength for the knockdown and breaking-crest loads in Storm_Loads.md (D06, D07; P07, P08).
- **Bulb D72 (was D68), about 9.2 kg:** holds the stability at the higher mass (D04, P14).
- **YB3 platform P19 and all-round light P20** on the stern post; label areas on the hull and wing (D07, D09).
- **Removed:** thruster provision and the backup D-cell.
- **Effect (simulator):** about 25.2 kg all-up (was 20.8), waterline z 98 (was 88), GM 0.187 m (was 0.201), maximum righting arm 0.38 m at 105° (was 0.43), still self-righting from 180°. About 7% slower in the speed model: 5% from the weight, 2% from the second rudder. The real-weather comparison against Rev B is `simulator/run_revC_compare_2023.bat`.
- **Rev C2 (11 Nov 2026), keel fin:** hardwood core, 6 × 6 oz glass and a carbon strip each side, a 60 mm tenon into a keel-box socket, and two plywood floors across the hull (D04; T12, T13, T19, T20). The foam-cored fin was about 3 times the static knockdown load and would not have survived breaking seas (Keel_Structure_Loads.md). +1.1 kg: 26.4 kg, waterline z 101, GM 0.190 m. Proof-load it (Field Test K) before paint.
- **Rev C3 (11 Nov 2026), structural review:** YB3 moved from the stern post to a flush well in the foredeck; stern post in fibreglass tube; counterweight arm in solid fibreglass rod; a servo-saver and stop blocks on each rudder; 30 × 22 mm spar with the bearings 130 mm apart (longer P07); a second inner ply over the sump. 26.9 kg, waterline z 102, GM 0.182 m. Reasons and numbers in Structural_Review.md.
- **Files for both simulators:** `designs/revC_design.json` (ours; also the default), `designs/boat-sim/randolph_rev_c.yaml` (boat-sim's format), `designs/revC_boat_wing_feathered.stl` and `designs/revC_geometry.json`.

**Changed: launch from the Mid-Atlantic (Nov 8, 2026)**

**Plan changed 13 Nov 2026:** the boat launches off Hatteras, North Carolina, and aims for Cornwall and the Isles of Scilly (docs/Launch_Point_Study.md, docs/Launch_Plan.md). The rest of this section describes the earlier Ocean City route and its invented-weather timings, kept for the record. Earlier text: the boat launches about 25 km off the Mid-Atlantic coast (Ocean City, Maryland by default) and aims for south-west Ireland; any landfall in Europe counts. The route rides the Gulf Stream and the North Atlantic Current and passes south of the Grand Banks at 42°N, 48°W. It is about 5,400 km instead of 3,000, and a May launch keeps most of it ahead of peak hurricane season.

| From Ocean City, MD to | Crossing time, no failures (May and June starts) |
| --- | --- |
| South-west Ireland | 99–100 days |
| Brittany or Cornwall | 98–99 days |
| Galicia, Spain | 125–126 days |
| Portugal | 139–144 days |

These come from the simulator on invented weather, without hurricanes. Virginia Beach and Cape May took 113–119 days to Ireland, but that gap comes from where the invented weather puts the Gulf Stream, so don't choose a launch site on it. With failures switched on, 51% of 100 voyages (April–July starts) first reached Europe still reporting, against 47.5% from Newfoundland. After the failure rates were refitted to the Microtransat record (Nov 8, 2026; see docs/Failure_Rates.md), the figure is 37% if the 3-week coastal trial is passed and the safeguards work, and 22% at the record's own rates.

## Budget

**Full bill of materials (Rev E3, 23 Nov 2026):** `build-files/BOM.csv` lists every part, material, fastener and consumable with quantities, prices and purchase links: about $4,910 including the YB3 (docs/DFM_Review.md). Rev F (camera and IMT modem, adopted 27 Nov) adds about $127, to about $5,040; BOM.csv is now the Rev F list (docs/Design_RevF.md). The figures below are the earlier itemised estimates, which left out most consumables, fasteners, paint and spares.

Rev C (10 Nov 2026) parts total about $2,270, plus about $630 for the YB3 backup tracker. Rev B sail-only was about $2,010; Rev C adds about $260 (second servo, rudder bushings and seals, bigger spar and bearings, two more WetLinks, hull foam, battery box, light, lead) and drops the $35 backup D-cell. The thruster was already outside the sail-only figure, so removing it saves nothing here. Airtime is a separate running cost of $40–$60 a month, plus the tracker's airtime.

| Configuration | Hardware total (USD) |
| --- | --- |
| Rev E as listed (pump, sealed servos, detent, leak checks: about +$360 on Rev D) | \~2,995 |
| Rev D as listed (limp-home, RockBLOCK Plus, potting: about +$365) | \~2,635 |
| Rev C as listed | \~2,270 |
| Rev C + YB3 backup tracker | \~2,900 |
| Rev C + YB3, with a Pixhawk 6C clone | \~2,800 |
| *Rev B sail-only, for reference* | *\~2,010* |

Other ways to save:

- Build the lake prototype from scrap foam instead of glass (save about $60).
- Rev D: the RockBLOCK Plus has its own antenna, so there is no external antenna to buy. For desk and lake tests a RockBLOCK 9603 with its built-in patch works with the same code if you already have one.
- Watch for sales: the Pixhawk and Genasun prices above swing by $20–$80 between sellers.

## Phased build and test plan

The work runs in five phases, and you should take about 9–13 months of build time before an ocean launch. Each phase ends at a gate, and you shouldn't move on until the boat passes it. If it fails, fix it and repeat the phase rather than launching early.

&#91;embedded content: build and test roadmap · 5 phases, 4 gates\]

The lake prototype is cheap on purpose. Its job is to break first, so the ocean boat doesn't. Ocean launches only make sense in May, ahead of hurricane season, so a missed gate costs a year. Plan the build to finish by early spring.

## Risks, failure modes, legal and safety

The boat is most likely to be lost to water getting in, steering failure, or fouling. Weather and navigation are less likely causes. Most of the build effort should go toward the first three rows below.

| Risk | Likelihood | Mitigation |
| --- | --- | --- |
| Water ingress through seals or the enclosure | High | Rev C: foam-filled hull behind two bulkheads (3 L or less can flood), sealed battery box; one bolted, O-ringed hatch; WetLink cable glands; Rev E: leak sensors start a bilge pump and the boat sails on; pressure and submersion tests |
| Rudder or wing-tail actuator failure | High | Rev C: twin rudders with separate servos; oversized bushings. Rev E: sealed magnetic-encoder rudder servos, wave-filtered steering, and a tail detent so a failed tail holds ±8° instead of feathering |
| Fouling by weed, fishing line or barnacles | High | Swept-back leading edges; antifouling paint; no propeller |
| Knockdown or rollover in a gale | Medium | Self-righting from 180°; rigid wing with no sheets; everything strapped down |
| Hurricane, or a gale against the Gulf Stream | Medium | Launch in May; follow the National Hurricane Center outlook and send a new route away from forecast tracks; self-righting with no sheets |
| Power starvation in a long overcast spell | **High until the autopilot's draw is measured** | Budget under 1.5 W; safe mode below 25%; the navigation light runs only at night (about 0.3 W) |
| Collision with a ship | Low–medium | Hi-vis paint and radar reflector; avoid shipping lanes with geofences; consider an AIS transponder later |
| Software hang | Medium | Hardware watchdog; boots into safe mode; autopilot keeps sailing if the ESP32 dies; Rev D limp-home controller steers if the whole main box stops |
| Theft or capture by fishers | Low | ID plate with contact details and a "research vessel" notice |

**Legal and responsibility**

- A roaming uncrewed vessel is your responsibility, including any harm it causes. Talk to a marine insurer before launch.
- Check the rules with the US Coast Guard for the launch, and with Irish, UK or French authorities for the arrival. Rules for small autonomous surface vessels are still evolving.
- Iridium modems are type-approved, so you don't need a radio licence for the RockBLOCK.
- Post the boat's live position publicly, as Microtransat teams do, so other mariners and authorities can see it.

**Project rules**

- Union labor is prohibited on this build (decided Nov 9, 2026). This covers anyone hired or contracted for the project, such as fabricators, the launch charter and service providers. Before applying it to anyone the project employs, check it with a lawyer: US federal labor law (the NLRA) generally bars refusing to hire or employ people because of union membership.
