# Solar-Sail Ocean Drone: Executive Summary

Nov 8, 2026 · rewritten Dec 22, 2026 for Rev F · @Randolph

## Bottom line

The plan is a 1.5 m, self-righting autonomous sailboat with a rigid wing sail (Rev F). It reports by Iridium satellite, sends a photo a day and takes commands from shore. It launches off Hatteras, North Carolina, in May 2028 and sails about 5,400 km to a holding point 30 km south of the Lizard, Cornwall, where a boat from Falmouth picks it up.

- **Parts:** about $5,040, including the $630 YB3 backup tracker and spares. Satellite airtime is about $42 a month, plus the tracker's own.
- **Build time:** 9–13 months through five test gates, then a launch in the 1–20 May 2028 window.
- **Odds:** for the first boat, plan on **10–20%** that it reaches Europe still sailing and reporting. The simulator gives about 82%, or 64% with no credit for untested parts. The higher figure relies on parts and tests that don't exist yet (see [Odds](#odds-of-success)).
- **Biggest risks:** water getting in, steering failure, weed or fishing line, and running short of power.

## Boat at a glance

| Item | Rev F |
| --- | --- |
| Length / beam / hull depth | 1,500 / 400 / 230 mm |
| Draft (waterline to bottom of bulb) | about 580 mm |
| Height above the waterline | about 1.0 m to the top of the wing |
| All-up mass | 28.7 kg |
| Ballast | 9.2 kg lead bulb, 320 × 72 mm |
| Keel fin | NACA 0012, 430 mm deep, hardwood core with glass and carbon faces |
| Rudders | Two spades, 100 mm either side of the centreline, each with its own sealed servo. Either one steers alone |
| Wing sail | NACA 0015, 800 × 375 mm (0.30 m²), turns freely on a 30 × 22 mm carbon spar; a tail flap sets its angle |
| Solar | 2 stock panels, 380 × 250 mm, 20 W in total |
| Battery | 12.8 V 15 Ah LiFePO4 (192 Wh) in its own sealed box |
| Power draw | Budget about 1.5 W; **not yet measured** (see [Open problems](#open-problems)) |
| Comms | RockBLOCK Plus 9704 (Iridium IMT), two-way; reports every 4 h, and a photo a day from a camera on the stern post that looks aft |
| Backups | YB3 tracker with its own battery; limp-home controller with its own GPS and compass |
| Hull subdivision | Two bulkheads; the ends are foam-filled, and 3 L or less of the middle can flood; a bilge pump |

**What it does when something fails**

- **A leak:** the pump starts and the boat keeps sailing. It goes to safe mode only if the water passes 1 kg with the pump running.
- **A flat battery:** below 25% it goes to safe mode (wing feathered, no steering, a report every 12 h) until it recharges.
- **The main box dies:** after 10 silent minutes the limp-home controller steers with the starboard rudder and tail.
- **A rudder or tail servo fails:** the other rudder steers, and a detent holds the tail near ±8° so the wing still drives.

## Cost

Every part, material and fastener, with prices and links, is in [`build-files/BOM.csv`](../build-files/BOM.csv). That list replaces the shorter one that used to be here.

| Group | Approx. USD |
| --- | --- |
| Electronics: autopilot, comms, sensors | 936 |
| Electronics: power | 546 |
| Electronics: actuators and pump | 571 |
| Electronics: enclosure, cable, penetrations | 456 |
| Backup tracker and safety | 640 |
| Rig, steering and mechanical | 457 |
| Fasteners (all 316 / A4 stainless) | 68 |
| Composites, wood and foam | 1,209 |
| 3D-printing filament | 105 |
| Recommended spares | 53 |
| **Total** | **5,041** |

Tools aren't included. The original target was $2,000. Each revision since has added parts to answer a failure the simulator or a review found.

**Running costs:** the IMT plan is about $42 a month for 4-hourly reports and a daily photo, with a 3-month minimum. The YB3's airtime is separate.

## Route and timing

- **Launch:** 1–20 May 2028, from a charter boat about 45 km out on the Gulf Stream's inshore edge, clear of Diamond Shoals.
- **Track:** the Gulf Stream, then south of the Grand Banks at 42°N 48°W, then in 60–70 km south of Scilly. The typical crossing in the simulator is 116 days.
- **Hold and pickup:** 49.70°N 5.20°W, about 50 km from Falmouth. The boat can't hold still there against the tide, so the pickup boat should meet it on arrival.
- **Ice:** 42°N 48°W isn't always clear of icebergs. The ice limit came south of it in April 2017. Check the daily chart before and after launch.

Details are in the [Launch Plan](Launch_Plan.md).

## Build and test timeline

There are five phases, and each ends at a gate. Don't move on until the boat passes.

1. **Bench rig (Dec 2026 – Mar 2027).** *Gate:* 7-day soak test, every command round-trips, and the measured power draw fits the solar budget.
2. **Lake prototype (Apr – Jun 2027).** *Gate:* a 20 km autonomous course and 48 h unattended.
3. **Ocean boat (Jun – Sep 2027).** *Gate:* self-rights from 180° every time, and stays dry after 24 h submerged.
4. **Coastal trials (Oct 2027, and Mar – Apr 2028 after fixes).** *Gate:* 3 weeks at sea unattended, with every fail-safe triggered and recovered.
5. **Ocean launch (May 2028).**

## Open problems

A full review on 21 Dec 2026 found the hull, stability and structure sound, and these problems still to settle:

| Problem | What to do |
| --- | --- |
| **Autopilot power.** The budget allows 1.1 W. Published figures for an older Pixhawk setup are 2–2.5 W. At 2.25 W, 28% of simulated voyages drop into safe mode at least once, against 4% at 1.1 W. Most recover: arrivals fall only from 82% to 80% | Measure it on the bench first. If it's well over 1.1 W, change the autopilot board, the panels or both |
| **Steering all the time.** The power plan turns the autopilot off between tasks, but the boat needs it on to hold a course | Settle it with the measurement above |
| **The holding point may lie in ship traffic,** between the Scilly and Casquets traffic lanes | Check the current chart and ship-density data; move the hold if it's busy |
| **Credits not yet earned.** The simulator's 82% assumes potting, sealed servos and a weed-shedding keel all work. Without them it is 64%, and only 34% are still reporting on arrival; with a thirsty autopilot as well, 61% and 32%. **This is the biggest gap** | Run the bench and coastal tests that earn each credit |
| **Software still to write:** the power manager and the limp-home code. The mission manager was written on 25 Dec 2026 and passes its tests on a PC and against ArduPilot's own simulator; it has not run on the boat's hardware | Before the lake trials |

## Things to watch out for

| Risk | What to do |
| --- | --- |
| **Water getting in** | Few penetrations, a bolted O-ringed hatch, a pressure test of each space and the submersion test |
| **Steering failure** | Sealed servos, wave-filtered steering, and the servo life test before the build |
| **Weed, line and barnacles** | Swept leading edges, antifouling paint, nothing sticking out below the waterline |
| **Hurricanes and gales** | Launch in May, watch the National Hurricane Center outlook, and send a new route if needed |
| **Ships and fishing boats** | Bright paint, radar reflector, white light at night, and clear labels with a contact number |
| **Lead casting** | Outdoors with a face shield and gloves, into a bone-dry mould: steam in a damp mould can make molten lead explode. Never pour lead into a 3D print |
| **Legal liability** | An uncrewed vessel is your responsibility. Check US Coast Guard rules for the launch and UK rules for the arrival, talk to a marine insurer, and publish the boat's live position. Anything recovered in the UK must be reported to the Receiver of Wreck within 28 days |

**Not yet verified by testing:** self-righting, the waterline, servo life, the pump, the tail detent, the limp-home switchover, wave-strike loads, the keel joint, the wing's balance, solar output with the wing's shadow, and speed at sea.

## Odds of success

| Scenario | Estimated odds |
| --- | --- |
| First boat reaches Europe, sailing and reporting | 10–20% |
| First boat reaches European waters at all, including as a tracked drifter | 20–30% |
| With a second hull and every gate passed | 30–40% |

These are judgements, not calculations. They rest on the record: more than 30 teams tried the Microtransat crossing over 16 years and [only two finished](https://www.sciencetimes.com/articles/62633/20260922/robotic-sailboat-crosses-atlantic-after-traveling-5400-kilometers-without-human-intervention.htm), a base rate of about 5–7%. This boat should beat that because the winds and currents push it east even when it drifts, it can be commanded from shore, and it has a second tracker.

The simulator gives 81.9% arrivals for this plan, with 52.6% still reporting (1,250 voyages on 2021–2025 weather, [run 046](Launch_Plan.md)). Use it to compare designs and routes, not as the real odds.

**What raises the odds most:** passing every gate, above all the 3-week coastal trial, and building a second hull that learns from the first.

## Decisions

- **Made:** sail-only; Hatteras to Cornwall; 1–20 May 2028; an approach 60–70 km south of Scilly; the holding point south of the Lizard; Rev F with the camera and IMT modem.
- **Open:** the autopilot board and panels, once the power is measured; a science sensor package; whether to move the holding point; who recovers the boat after the coastal trial.

## Related documents

- [Build Plan](Build_Plan.md) · [Launch Plan](Launch_Plan.md) · [Rev F design](Design_RevF.md) · [Failure rates](Failure_Rates.md) · [Field tests](Field_Tests.md)
- Drawings, templates, 3D-print files and the bill of materials are in [`build-files/`](../build-files/).
