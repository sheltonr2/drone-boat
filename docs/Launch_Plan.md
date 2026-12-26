# Launch plan: off Hatteras, North Carolina, to Cornwall, 1–20 May window

*Rewritten 13 November 2026, when Randolph changed the plan from Ocean City → south-west Ireland to Hatteras → Cornwall ([Launch_Point_Study.md](Launch_Point_Study.md)). The earlier Ocean City plan is in the repo history. Contact details and rules change, so confirm each one when you act on it. Items marked **(confirm)** are ones I couldn't verify.*

> **Review of 21 Dec 2026.** A full check of the design and plan found four points that touch this page. None of the decisions below has changed.
>
> - **The hold at 49.70°N 5.20°W may lie in ship traffic.** It is close to the direct line between the traffic lanes south of Scilly and those off the Casquets. Check the current chart (Admiralty 1123 and 2649) and ship-density data before settling it.
> - **Icebergs.** 42°N 48°W is not always clear of them ([Route_MidAtlantic.md](Route_MidAtlantic.md)). Check the International Ice Patrol chart before launch.
> - **The autopilot had no land check in storms** (wind over 20 m/s). The simulator now has one as an option; the boat's software must have it too.
> - **The simulator left out some power use,** the wing's shadow on the panels and growth on the keel and rudders. Run 046 repeated plan B with these corrected: 81.9% arrive, no real change from 81.4%, but fewer are still reporting (52.6% against 56.6%). See [the section below](#plan-b-with-the-corrected-simulator-run-046-22-dec-2026).

## Why these choices

| Decision | Choice | Evidence |
|---|---|---|
| Launch area | **Off Hatteras, North Carolina** | Rev D, 500 voyages per pair, 2023 and 2024 weather: Hatteras → Cornwall 68.4% against 59.2% for Ocean City → SW Ireland, +9.2 points (+3.8 to +14.8), the same in both years. The Gulf Stream is close, so the boat is 200 km out in under 3 days instead of 7 and losses roughly halve |
| Drop point | **About 45 km out, 34.95°N 75.35°W, on the Gulf Stream's inshore edge, by offshore charter** (decided by Randolph 14 Nov; the fallback is 70 km out, 35.00°N 75.05°W). Not the 10 km point off the inlet | **Diamond Shoals** run 13–22 km south-east from Cape Hatteras with as little as 1 m over them, and the simulator's coastline doesn't hold them. Rev E, 500 voyages each, 2023 and 2024 ([Naval_Review.md](Naval_Review.md)): from the inlet, 22% of voyages passed within 2 km of the shoals and 49% within 5 km; from 45 km and 70 km, none within 10 km. A dog-leg from the inlet didn't clear them (7% within 2 km). Success: 45 km 87.6%, 70 km 86.8%, inlet 83.4% (before any shoal losses), so 45 km is +4.2 (+0.0 to +8.4) over the inlet and tied with 70 km. A dead boat dropped at 45 km grounded in 2–8 of 32 drifts within 30 days, against 0–3 at 70 km and 14–17 at the inlet; the early ones were driven back onto Hatteras Island, which needs an onshore wind; the weather rule below targets them. 70 km is the safer choice for a boat that dies on day one, at the cost of a 40 nm run out instead of 25 |
| Destination | **Cornwall and the Isles of Scilly** (aim point 49.95°N 6.3°W); any European landfall counts | Tied with SW Ireland in the destination study and stage B, +3.8 (−0.2 to +7.8) in stage C |
| Launch window | **1–20 May 2028 target; 1 April–15 June usable** (window decided by Randolph on 18 Nov 2026; year moved from 2027 to 2028 by Randolph on 23 Nov 2026), on the earliest suitable weather day | Checked on four years of weather on 15 Nov 2026 (below): April, 1–20 May and 21 May–15 June all score 86–89%. Storm exposure rises through June ([Hurricane_Risk.md](Hurricane_Risk.md)) |
| Arrival and holding | **Holding area 30 km south of the Lizard (49.70°N 5.20°W)**, reached by an approach 60–70 km south of Scilly via **49.20°N 7.20°W and 49.30°N 6.30°W** (hold **decided by Randolph 26 Nov 2026**, option B of run 042; approach moved out from 40–45 km **by Randolph 25 Dec 2026**, [run 046](#plan-b-with-the-corrected-simulator-run-046-22-dec-2026)). Scenario file for new runs: [`collab/plan_current.json`](../collab/plan_current.json). Fallback if the recovery boat can't go that far out: the same approach to the Lizard offing (49.85°N 5.20°W, option A). Replaces the 18 Nov plan (the Lizard offing via 49.60°N 7.20°W, 49.70°N 6.40°W and 49.83°N 5.80°W) | On the accurate coastline (runs 037, 039, 042, below): 80.8% of boats arrive, against 75.8% for the old plan (+5.0, +2.4 to +7.6). Groundings on the way in fall from 6.4% to 2.6% (Scilly 44 → 18, the Lizard 11 → 2), and only 0.4% of boats go aground in 14 days at the hold, against 12.8% at the Lizard offing. Pickup by boat from Falmouth, about 50 km (35 km for the Lizard offing). Plan the recovery for the arrival itself |
| Before launch | **3-week coastal trial passed** (Field Test F) and **second tracker fitted** | These two items are worth the most odds per dollar ([Failure_Rates.md](Failure_Rates.md) §5) |

## Timeline

Launch year 2028 (Randolph, 23 Nov 2026). This follows the Build Plan's five phases: a full year of bench, lake and coastal trials before the ocean boat sails. The order dates are in the procurement schedule, a private Sheet kept by Randolph.

| When | What |
|---|---|
| **Dec 2026 – Mar 2027** | Phase 1, bench: wire the electronics, Bench Tests N and I, servo life Test P (5 weeks). Build the lake prototype and proof-load the spar (Gate 1) |
| **Apr – Jun 2027** | Phase 2, lake season on the prototype: steering, one-rudder and wave-filter runs (Test I), tail detent (Q), wing slap (M), the autonomous gate course (Gate 2) |
| **Jun – Sep 2027** | Phase 3: build the ocean boat (Rev F, adopted 27 Nov 2026: Rev E3 plus a daily-photo camera and an IMT modem; or F1 with the lake lessons). Field tests A–E; self-righting is Gate 3. Fit and bench-test the backup tracker ([Backup_Tracker.md](Backup_Tracker.md)). Order the labels |
| **Oct 2027** | Phase 4: first 3-week coastal trial (Field Test F): 14 days in a row with no unexplained reboot, leak or reporting gap |
| **Nov 2027** | Westbound backup slot, only if chosen ([East_West_Study.md](East_West_Study.md): launch about November for a March arrival). Not part of this plan |
| **Winter 2027–28** | Fix what the trial found |
| **Mar – mid-Apr 2028** | Second coastal trial after the fixes; freeze the firmware afterwards (Gate 4) |
| **By 1 Apr 2028** | Book the Hatteras charter (below). Send the Coast Guard, fishery and UK notices (drafts below) |
| **20–30 Apr 2028** | Final prep: charge, desiccant change, pressure-decay test, both trackers reporting, photos and serial numbers on file, last software check |
| **1–20 May 2028** | Drive to Hatteras and launch on the first day that meets the weather criteria. Allow several days there: the weather picks the day |
| **During** | Daily check of both trackers. Weekly summary to the Microtransat list, if entered, and to the collaboration thread |
| **Arrival** | Notify HM Coastguard (Falmouth) when within ~50 nm. Arrange recovery or a finder's contact |

## Boat and launch

- **Getting there:** Hatteras village is about 5–6 hours' drive south of Ocean City **(confirm from home)**.
- **Boat:** a Gulf Stream fishing charter out of Hatteras village. Those boats run 20–30 nm to the Stream as a matter of routine, and their skippers cross Hatteras Inlet daily. The boat must lift 29 kg over the side. A half-day booking should cover a 25 nm run out, the launch and an hour's escort **(confirm prices and whether a skipper will take it)**.
- **The inlet:** Hatteras Inlet shoals badly and changes fast. The Coast Guard has repeatedly warned of depths of 2–4 ft in its channels and of unreliable buoys. Don't take a borrowed or rented boat through it; go with someone who runs it every day, and ask about the inlet's state when booking. Oregon Inlet (about 90 minutes north) is the fallback port **(confirm)**.
- **Diamond Shoals:** keep the drop point and the boat's first two days well south and east of the shoals. The autopilot's first waypoint must not let the Stream carry it across them.
- **Weather to go:** winds under 15 kt and seas under 1.5 m at the drop point, no gale forecast on the Stream for 72 hours, **no strong northerly** (a north or north-east wind against the Gulf Stream raises steep breaking seas, the worst conditions the boat can meet on day one), and **no wind from the east or south-east for 72 hours**. In the drift tests from 45 km (13 Nov), four dead boats were back on Hatteras Island within two days; a dead boat drifts downwind, so those were onshore-wind days.
- **Escort:** stay with the boat for the first hour, until it is clearly holding course and both trackers have reported twice.
- **Early-failure recovery:** from 45 km out in the Stream, a boat that fails is carried north-east at 2–3 kn, away from the coast. That makes a recovery in the first week unlikely, unlike the Ocean City plan. This is the main thing given up, and it makes the coastal trial (Test F) matter more.
- **Drop procedure:**
  1. Power on and confirm a report from both trackers before leaving the dock.
  2. At the drop point, lower the boat by its lifting strop on the lee side with the charter boat stopped.
  3. Release it and escort it as above. Confirm the autopilot holds course and the next reports arrive.
  4. Log the time, position and photos.
- **Abort criteria:** no satellite report within 30 minutes, the boat won't hold course, or a leak alarm. Recover the boat and try again another day.

## Notices

None of these are permits for a vessel this size, as far as I can tell. They are notifications that avoid surprises and earn goodwill.

1. **US Coast Guard.** In 2026 the Coast Guard issued a safety alert after unmanned operations near port approaches began without notice. It asks operators to notify the cognizant Captain of the Port and the nearest Command Center before starting. Hatteras is in the **Sector North Carolina** Captain of the Port zone (Wilmington). Its Command Center has been listed as (910) 343-3880 **(confirm)**. Ask about a Local Notice to Mariners entry.
2. **Fisheries.** Cape Hatteras is the boundary between the Mid-Atlantic and South Atlantic fishery councils, so send a courtesy note to both and to the North Carolina Division of Marine Fisheries **(confirm the right contacts)**. The Hatteras charter fleet and marina notice boards reach the boats most likely to meet it on day one.
3. **United Kingdom.**
   - Send a courtesy email to HM Coastguard (Falmouth) and the Isles of Scilly harbour authority (St Mary's) before launch, and again when the boat is within ~50 nm, with live tracker links **(confirm addresses)**.
   - **Receiver of Wreck:** anyone who recovers the boat in UK waters, or brings it into the UK, must report it to the Receiver of Wreck within 28 days (Merchant Shipping Act 1995). The report is what gets it back to its owner. Tell the Receiver in advance that the boat is coming, and say so on the labels: row@mcga.gov.uk.
   - **Shipping:** traffic separation schemes lie off Land's End and round the Isles of Scilly. The boat can't follow the rule for crossing them, and the simulator has no model of ship traffic there. Aim for the west side of the Scillies and recover it before it reaches the lanes.
4. **France and Ireland.** A boat that misses Cornwall lands in Brittany or southern Ireland. Send the same courtesy note to CROSS Corsen (Brittany) and the Irish Coast Guard once the track shows which way it is going **(confirm)**.
5. **Microtransat (optional).** Entry is free. It requires a public tracker and an onboard position log at least every 6 hours. Our route isn't one of their standard start lines, so check whether they'd accept it **(confirm)**.

### Draft: Coast Guard notice (email)

> **Subject:** Notification: small unmanned research sailboat, departure ~25 nm SE of Hatteras Inlet NC, 1–20 May 2028
>
> We plan to release a 1.5 m unmanned autonomous sailboat (solar-powered, wing sail, about 29 kg) at approximately 34°57'N 075°21'W, about 25 nm south-east of Hatteras Inlet and south of Diamond Shoals, on one day between 1 and 20 May 2028. It will be escorted for the first hour, then sail and drift north-east with the Gulf Stream at 1–3 kn, bound for south-west England. It carries a radar reflector, high-visibility orange panels, labels and an all-round white light, and it reports its position by Iridium every 3 hours. Live track: [link]. Contact: [name, phone, email], 24/7 during the first week. Please advise whether you would like a Local Notice to Mariners entry or any other information.

### Draft: fishery note

> A small unmanned research sailboat (1.5 m, orange, wing sail, radar reflector) will be released on the Gulf Stream's edge south-east of Hatteras Inlet between 1 and 20 May 2028, heading north-east and then across to England. If you see it, please leave it be. It isn't adrift. If it is caught in your gear, please photograph it and contact [phone/email]; we'll arrange recovery and a reward. Live track: [link].

## Labels and marking

- **Both sides of the hull and the wing,** in large letters: "RESEARCH VESSEL – UNMANNED – PLEASE DO NOT REMOVE – IT IS NOT ADRIFT". Add a contact phone/email and "REWARD FOR REPORT". Repeat in French and Spanish for the European end. For a UK landfall add: "FOUND IN UK WATERS? REPORT TO THE RECEIVER OF WRECK (row@mcga.gov.uk) AND THE OWNER".
- **Colour:** fluorescent orange deck and wing panels (Microtransat suggests bright panels and warning labels).
- **Light:** the collision rules expect a sailing vessel under 7 m to show sidelights and a sternlight where practicable, or a white light. An all-round white LED at a few hundred milliwatts, switched on at night by the controller, is cheap power-wise. Add it to the power budget.
- **AIS:** a class B transponder needs a ship station licence and MMSI, and an AIS-SART is for distress only, so it can't be used as a tracking beacon. Skip AIS unless the power budget and licensing work out **(confirm with the FCC if wanted)**.

## Arrival and holding: first results (16 Nov 2026, run 021b)

Rev E1, 45 km off Hatteras, 500 voyages per holding point, 2023+2024 weather, the same seeds as run 017. Run 017 stopped each voyage 40 km off Scilly; these runs carry on to the holding point. Analysis: [`arrival_analysis.py`](data/arrival_analysis.py).

| | Falmouth Bay hold | Mount's Bay hold |
|---|---|---|
| Reached the holding point | **64.8%** (60.6–69.0) | 51.2% (47.0–55.6) |
| Success as scored (any European landfall counts) | 82.2% | 83.0% |
| vs stopping 40 km off Scilly (paired) | −6.2 (−9.2 to −3.2) | −5.4 (−8.4 to −2.4) |
| Of run 017's 442 arrivals: reached the hold / landed on the way / lost | 313 / 82 / 26 | 244 / 155 / 20 |
| Extra days for the last leg (median) | 3.3 | 3.4 |
| Passed within 1 km of | the Manacles 18%, the Lizard 14%, Scilly 13% | Scilly 14%, Wolf Rock 9%, the Runnelstone 8% |

**What this says:**
- The final 40–80 km inshore is the riskiest part of the voyage. About 6% of boats that would have arrived offshore are lost or end up on the coast on the way in. In Falmouth Bay most of those land on the Lizard; in Mount's Bay they end on the shore inside the bay.
- Both approaches bring a lot of boats close to rocks. A boat that reaches the coast counts as an "arrival" in the simulator, but on the Lizard or in Mount's Bay that is a wreck.
- **Recommendation (pending run 023b; Randolph's call):** hold in open water 10–15 km off, not inshore. A pickup boat can make that run out in under an hour. Run 023b tests two such points:
  - the Lizard offing, 12 km south of the Lizard and 30 km from Falmouth;
  - the mouth of Mount's Bay, 13 km south of Cudden Point and 17 km from Newlyn.
- **Limits of the model:** the simulator's coastline (Natural Earth 1:50m) is coarse around the Lizard, and holding station after arrival isn't modelled.

## Arrival and holding: offshore holding points (18 Nov 2026, run 023b)

These are the same runs as 021b, with the holding point in open water instead of inshore. Rev E1, 500 voyages each, the same seeds. Analysis: [`arrival_analysis.py`](data/arrival_analysis.py).

| Holding point | Reached it | vs the inshore point (paired) | Success as scored | Passed within 1 km of |
|---|---|---|---|---|
| **Lizard offing**, 12 km S of the Lizard (49.85N 5.20W) | **73.6%** (69.6–77.4) | +8.8 vs Falmouth Bay (+5.4 to +12.4) | 82.2% | Scilly 12%, Wolf Rock 3%, the Lizard 3%, the Manacles 0% |
| **Mouth of Mount's Bay**, 13 km S of Cudden Point (49.97N 5.45W) | 71.0% (67.0–74.8) | +19.8 vs Mount's Bay (+15.6 to +23.8) | 84.0% | Scilly 15%, Wolf Rock 6%, the Runnelstone 5% |

- Holding offshore gets far more boats to the pickup point, and almost none pass close to the Manacles or the Lizard. The last leg takes about 2.5 days instead of 3.3.
- Both offshore points still cost 4–6 points of success against stopping 40 km off Scilly. That's the cost of approaching the coast at all in the model: the simulator raises collision and capture rates within 100 km of land, and some boats still end ashore on the way in.
- About 12–15% of boats pass within 1 km of the Isles of Scilly on the way in. The first approach waypoint (7 km SW of Bishop Rock) is too tight.

**Decided by Randolph on 18 Nov 2026:**
- The **Lizard offing is the holding point.** It has the fewest close passes to rocks, and it's a 30 km run out from Falmouth.
- Keep the mouth of Mount's Bay as the alternative when the forecast favours it (17 km from Newlyn).
- **Scilly approach fix (approved and queued as run 025, `run_arrival_v2.bat`):** in 023b, a boat coming in north of the first waypoint counted it as passed once abeam, then headed straight past the islands. Two waypoints now bring every boat in from the south-west: 30 km SW of Bishop Rock (49.60N 7.20W), then 19 km due south of it (49.70N 6.40W).
- **Run 025 result (19 Nov 2026), 500 voyages per holding point, same seeds:**

| | Lizard offing, new approach | Mouth of Mount's Bay, new approach |
|---|---|---|
| Reached the holding point | **76.4%** (72.6–80.0) | 71.8% (67.8–75.6) |
| vs the old approach (paired) | +2.8 (−1.0 to +6.8) | +0.8 (−3.4 to +4.8) |
| Within 1 km of Scilly | **3.0%** (was 12.0%) | 3.0% (was 15.4%) |
| Within 1 km of the Seven Stones / Wolf Rock / the Lizard / the Manacles | 1.2 / 1.4 / 1.2 / 0.2% | 1.6 / 5.6 / 2.4 / 0.2% |
| Success as scored | 83.0% | 82.6% |

  **The fix works.** Close passes to Scilly fell by three quarters, and the other rocks are down too. Getting to the holding point is about as likely as before (a small gain within the noise), and the last leg takes about 2.9 days. **This two-waypoint approach is now the plan's approach.** The Lizard offing stays first choice: it has fewer close passes than Mount's Bay, where Wolf Rock is still 5.6%.

## The final plan on four years of weather (21 Nov 2026, run 026)

The decided plan run as one piece: Rev E1, 45 km off Hatteras, launches 1–20 May on 2021–2024 weather, the two-waypoint Scilly approach and the holding point in the Lizard offing (run 025's scenario). 1,000 voyages, 250 per year. Analysis: [`collab/runs_026/analyze.py`](../collab/runs_026/analyze.py).

| | Result (95% range) |
|---|---|
| **Reached the Lizard holding point** | **76.6%** (74.1–79.1) |
| Success as scored (any European landfall counts) | 81.0% (78.6–83.4) |
| By year, success / reached the hold | 2021 78 / 74; 2022 84 / 80; 2023 79 / 74; 2024 83 / 78 |
| Days at sea for arrivals | median 121, p90 145 |
| Passed within 1 km of | Scilly 5.4%, the Manacles 2.2%, the Lizard 1.6%, Wolf Rock 1.5% |
| A tropical storm of that year within 100 km | 1.0% (a hurricane 0.2%) |
| After the grade-D storm loss model (30% / 70%) | 80.8% |

**What it shows:**
- **About three boats in four reach the holding point, and four in five reach Europe.** That's the plan's figure. It's a little below run 019a's 86% because that run stopped 40 km off Scilly; the last leg in to the Lizard costs about 5 points.
- **Every year is close:** 78–84% success and 74–80% at the hold. No year is an outlier.
- **Storms barely matter in May:** only 1% of voyages met a tropical storm of their own year within 100 km.
- **Scilly:** 5.4% passed within 1 km, against 3.0% in run 025 (2023+2024, May–June launches). The extra years add a few close passes; the approach still works, but this is the rock to keep an eye on.
- The commonest problems along the way are weed or fishing line (0.29 per voyage), leaks (0.24, which the pump handles) and electronics faults (0.18).

## Holding at the Lizard offing (run 028, 24 Nov 2026)

Rev E1 on 2021–2024 weather, 500 voyages per case, starting at the hold between mid-August and mid-October (when May launches arrive). Station-keeping ran for 14 days with failures on (planning rates). The dead boat drifted for 30 days with no further failures. Analysis: [`collab/runs_026/hold_analysis.py`](../collab/runs_026/hold_analysis.py); results in `results/2026-11-24_hold028_*`.

**How the model holds station.** The simulator's station mode is cruder than the firmware plan above. Inside 5 km of the point it feathers the wing and drifts; beyond 5 km it sails back. It does not sail the slow box that would keep the boat within about 1 km. Tidal streams off the Lizard run faster than the boat's mean speed of under 1 kn, so treat the distances below as an upper bound until the firmware is modelled.

| 14 days holding | Lizard offing | Mount's Bay mouth |
|---|---|---|
| Aground within 14 days | **3.4%** (Land's End–Penzance 11, inside Mount's Bay 4, the Lizard 2) | **38.2%** (inside the bay 66, the Lizard 60, Land's End–Penzance 51, Manacles–Falmouth 14) |
| Lost to other causes (pick-up, weed, collision, electronics) | 12.6% | 9.8% |
| Still holding at day 14 | 84.0% | 52.0% |
| Furthest from the point (median / 90th percentile) | 30 / 61 km | 24 / 75 km |
| Share of the time beyond 5 km / 10 km (median) | 82% / 48% | 79% / 36% |
| Passed within 1 km of | the Lizard 9.8%, the Manacles 5.0%, Wolf Rock 3.4% | the Lizard 25%, the Runnelstone 16%, the Manacles 9.2% |
| Days to grounding (10th percentile / median) | 4.9 / 7.6 | 4.3 / 8.6 |

| Dead boat, 30 days | From the Lizard offing | From the Mount's Bay mouth |
|---|---|---|
| Aground within 30 days | 83% | 87% |
| Days to grounding (10th percentile / median) | **1.4** / 7.8 | **0.5** / 3.6 |
| Where | Devon and Dorset 183, Falmouth–Plymouth 58, inside Mount's Bay 47, France or further east 38, the Lizard 37, Land's End–Penzance 27, Manacles–Falmouth 25 | Inside Mount's Bay 159, Devon and Dorset 89, Falmouth–Plymouth 60, the Lizard 49, Land's End–Penzance 36, Manacles–Falmouth 26, France or further east 14 |

What it shows (no decision changed):

- **The Lizard offing is the right holding point.** In the model a boat holding there for two weeks grounds 3% of the time. At the Mount's Bay mouth it grounds 38% of the time, because the bay's shores lie downwind of the prevailing south-westerlies.
- **Holding is a waiting area, not a parking spot.** Even at the Lizard, the model's boat spends half its time more than 10 km from the point, and 1 in 10 passes within 1 km of the Lizard itself. The recovery boat should go out within the first few days. The earliest groundings come after about 5 days.
- **A boat that dies at the hold needs collecting within a day.** One in ten dead boats from the Lizard offing is ashore within 1.4 days, and from the Mount's Bay mouth within half a day. Most of the rest come ashore along the south coast as far as Dorset within a month.
- **Next for the model:** a tidal-stream check against Admiralty data before reading the distances as more than an upper bound.

**A tighter deadband barely helps (run 035, 26 Nov).** Run 035 repeated the 14-day station runs with the same seeds but made the boat sail back whenever it was more than 1 km from the point, instead of 5 km.

| 14 days holding, 5 km → 1 km deadband | Lizard offing | Mount's Bay mouth |
|---|---|---|
| Aground | 3.4% → 3.0% | 38.2% → 34.0% |
| Furthest from the point (median) | 30 → 29 km | 24 → 23 km |
| Share of the time beyond 5 km / 10 km (median) | 82 / 48% → 62 / 42% | 79 / 36% → 48 / 22% |
| Passed within 1 km of the Lizard | 9.8% → 10.6% | 25% → 18% |

The boat simply can't hold against the stream. Under 1 kn on average, it is carried 20–30 km away whatever its deadband, and it spends a little less time far out but strays just as far. So the holding point is a place to meet the boat, not to park it: **plan the recovery for the arrival itself** (the boat's ETA is known days ahead from its reports) rather than for a stay of a week or two. The Lizard offing stays far safer than Mount's Bay. A spot further offshore, where the streams are weaker, is worth a run if holding for longer matters.


## Rev E3 on the final plan (run 034, 26 Nov 2026)

Rev E3 (two stock 10 W panels, 20 W, in place of Rev E1's 40 W) ran the final plan with the same 1,000 launches and seeds as run 026. It arrived **81.6%** of the time (95% range 79.1–83.9), against Rev E1's **81.0%** (78.5–83.3). The median crossing was 121 days for both, and the storm exposure was the same. 987 of the 1,000 paired voyages ended the same way. Of the 13 that differed, 7 arrived with Rev E3 but not Rev E1, 1 the other way round, and 5 only changed between kinds of failure or of arrival. A net gain of 6 arrivals in 1,000 is noise. Rev E3 does as well as Rev E1 on this plan.

## The accurate coastline: Cornwall holding and the approach past Scilly (runs 037, 039, 042; 26 Nov 2026)

Natural Earth 1:50m, the simulator's default coastline, has no Isles of Scilly and a smoothed Lizard. Runs 037-042 use OpenStreetMap's shoreline instead ([docs/data/coast](data/coast/README.md), v1; Rev E3). The results change the Cornwall end of the plan.

**Holding (run 037).** The same 14-day station runs as run 035 (1 km deadband, failures on), 500 per point, mid-August to mid-October 2021-2024:

| 14 days holding | Lizard offing (49.85N 5.20W, plan) | 30 km south of the Lizard (49.70N 5.20W) | Scilly-Lizard gap (49.85N 5.75W) | Mount's Bay mouth |
|---|---|---|---|---|
| Aground | **12.8%** (Lizard 47, Land's End-Penzance 14) | **0.4%** | 20.0% | 55.0% |
| Afloat and with us after 3 / 7 / 14 days | 96 / 88 / 75% | 96 / 93 / **86%** | 95 / 87 / 66% | 86 / 66 / 36% |
| Radius it stays inside half / 90% of the time | 8 / 40 km | 6 / 29 km | 5 / 23 km | 4 / 19 km |

On Natural Earth the Lizard offing grounded 3.0% of holds (run 035). With the real tip of the Lizard it is 12.8%. The point 30 km south loses almost none in two weeks.

**The crossing (runs 039 and 042).** The final plan on the accurate coastline, same 1,000 launches and seeds as runs 026 and 034:

| Crossing, 1,000 voyages, 2021-2024 | Arrive (95% range) | Aground | Scilly / Lizard groundings | Paired with 039 |
|---|---|---|---|---|
| 039: plan as written (via 49.60N 7.20W, 49.70N 6.40W, 49.83N 5.80W) to the Lizard offing | **75.8%** (73.0-78.4) | 6.4% | 44 / 11 | |
| 042A: approach 40-45 km south of Scilly (49.35N 7.20W, 49.50N 6.40W, 49.70N 5.70W), Lizard offing | **79.4%** (76.9-81.8) | 2.7% | 16 / 1 | +3.6 (+0.9 to +6.3) |
| 042B: same approach, hold 30 km south of the Lizard | **80.8%** (78.4-83.2) | 2.6% | 18 / 2 | +5.0 (+2.4 to +7.6) |

On Natural Earth the plan scored 81.6% (run 034). The plan's approach passes about 20 km south of Scilly, and boats set north on that leg hit the Western Rocks: 44 of 1,000. Another 11 go ashore on the Lizard during the run in. Moving the approach south removes most of both. 5 of the remaining groundings in every variant are on one charted *non-dangerous* wreck off Hatteras that the v1 hazard filter counted by mistake (fixed in v2), so all three figures are about half a point low.

**Arrival and pickup together:** the chance the boat arrives and is still afloat and with us three days later is about 73% for the plan as written, 76% for 042A and 78% for 042B.

**Decided (Randolph, 26 Nov 2026): option B.** The approach moves 40-45 km south of Scilly (49.35N 7.20W, 49.50N 6.40W) and the holding area moves 30 km south of the Lizard (49.70N 5.20W). Option A (the same approach to the Lizard offing) is the fallback if the recovery boat can't go about 50 km out from Falmouth. B's edge over A (+1.4, -0.7 to +3.5) is within the noise; the bigger difference is the hold (0.4% against 12.8% aground in two weeks). Run 043 (five years, v2 coastlines with EMODnet depth and UKHO hazards) re-checks B against A and the old plan.

**Check with depth data (run 043a, 27 Nov 2026).** The same runs on the v2 coastlines (EMODnet shallows under 2 m, UKHO wrecks and obstructions where the seabed is under 5 m, the wreck filter fixed), paired voyage for voyage with their v1 twins:

| Run 043a, v2 coasts, 2021-2024 | Arrive (95% range) | vs v1 twin | Aground (Scilly) | Arrive and afloat 3 days later |
|---|---|---|---|---|
| **B (the plan):** south of Scilly, hold 30 km S of the Lizard | **81.1%** (78.7-83.5) | +0.3 (-0.9 to +1.5) | 2.4% (18) | **78%** |
| A (fallback): south of Scilly, Lizard offing | 79.5% (76.9-82.0) | +0.1 | 3.3% (21) | 76% |
| The 18 Nov plan | 74.3% (71.5-76.9) | -1.5 | 7.4% (53) | |
| B launched in April | 79.6% | | 1.7% | storms 1.8% |
| B launched 21 May-15 June | 82.8% | | 2.3% (14 on the Lizard) | **storms 12.7%** |
| B from the 70 km drop (35.00N 75.05W) | 81.9% | +0.8 (-2.2 to +3.9) | 1.2% | |

- **The depth data changes nothing that matters.** Every arrival figure moves by less than 1.5 points. The holds are almost identical too: 0.4% aground 30 km south of the Lizard, and 14.2% (was 12.8%) at the Lizard offing.
- B beats the 18 Nov plan by +6.8 (+3.8 to +9.7) and A by +1.6 (-0.4 to +3.6). **The decision for B stands.**
- **Launch window:** 1-20 May stays. A later launch arrives slightly more often (82.8%), but the chance of meeting a tropical storm triples (12.7% against 4.4%). April is a little lower (79.6%), with the fewest storms (1.8%).
- The 70 km drop is no worse than 45 km (+0.8, within the noise). It stays the fallback if the Gulf Stream edge is rough on launch day.

**Further south, and holding upwind (run 043b, 27 Nov 2026).** Same 1,000 launches and seeds as 043a B, v2 coasts. Analysis: [`collab/runs_043b/analysis.py`](../collab/runs_043b/analysis.py).

| Run 043b | Arrive (95% range) | Paired vs B | Aground (Scilly) | Aground, paired vs B | Median days |
|---|---|---|---|---|---|
| B (the plan): about 40-45 km south of Scilly | 81.1% (78.7-83.5) | | 2.4% (14) | | 120.5 |
| B60: about 60 km south (49.15N 7.20W, 49.35N 6.30W) | **82.1%** (79.7-84.4) | +1.0 (-1.5 to +3.4) | **1.1%** (9) | **-1.3** (-2.4 to -0.2) | 120.8 |
| B90: about 90 km south (48.90N 7.20W, 49.10N 6.20W) | 81.8% (79.4-84.1) | +0.7 (-1.8 to +3.1) | **0.9%** (2) | **-1.5** (-2.5 to -0.5) | 120.8 |

- Going wider halves the groundings, and that difference is real (its range stays below zero). It costs no time. The gain in arrivals (+0.7 to +1.0) is within the noise, because some of the boats saved from the rocks fail in other ways.
- **Holding upwind of the Lizard hold doesn't help.** 20 km SW or W of 49.70N 5.20W, 0.2% and 1.2% go aground in 14 days, against 0.4% holding on the point. The Cornwall hold stays where it is.
- **Recommendation, for Randolph to decide:** move B's approach out to the B90 waypoints (48.90N 7.20W, 49.10N 6.20W). It keeps the hold and the pickup the same, and it clears Scilly by the widest margin (2 Scilly groundings in 1,000 against 14; corrected 28 Nov, when one grounding in each run turned out to be in Newfoundland, not Scilly). B60 does as well on arrivals, so either is reasonable.

**Rev F, and the 90 km approach checked (run 043c, 28 Nov 2026).** Same seeds, Rev F (adopted 27 Nov). Analysis: [`collab/runs_043c/analysis.py`](../collab/runs_043c/analysis.py).

| Run 043c, Rev F | Arrive (95% range) | Compared with | Aground | Median days | Storm within 200 km |
|---|---|---|---|---|---|
| Plan B | 82.2% (79.8-84.5) | Rev E3 B: +1.1 (-1.6 to +3.7), paired | 1.2% | 122.0 | 4.3% |
| B90 | 81.7% (79.4-84.0) | Rev E3 B90: -0.1 (-2.7 to +2.7), paired | **0.4%** | 122.0 | 4.3% |
| B90, April launch | 79.7% (77.1-82.2) | B90 in May: 81.7% | 1.1% | 120.9 | 1.8% |
| B90, launched 21 May-15 Jun | 81.6% (79.1-84.0) | B90 in May: 81.7% | 0.8% | 117.0 | **12.7%** |
| B90 from the 70 km drop | 79.6% (77.1-82.0) | B90 from 45 km: -2.1 (-5.3 to +0.9), paired | 0.8% | 120.6 | 5.1% |

- **Rev F sails the same as Rev E3**, as the 60-day check said: the differences are within the noise both ways.
- **The 90 km approach holds up.** On Rev F it cuts the groundings from 1.2% to 0.4% (3 at Scilly against 6). Its launch windows come out as B's did in 043a: April a little lower, and late May as good but with three times the storm exposure. The 70 km drop is a little worse (-2.1, within the noise), so it stays only a fallback for a rough Gulf Stream edge on launch day.
- The recommendation stands: B90, launched 1-20 May from the 45 km drop.

**Five years of weather (run 044, 30 Nov 2026).** The same plans on Rev F with 2025 added (launches 2021-2025, 1,250 voyages each; B90 paired with B on the same seeds). Analysis: [`collab/runs_044/analysis.py`](../collab/runs_044/analysis.py).

| Run 044, Rev F, 2021-2025 | Arrive (95% range) | Compared with | Aground | By year 2021 / 22 / 23 / 24 / 25 | Median days | Storm within 200 km |
|---|---|---|---|---|---|---|
| Plan B | 81.4% (79.2-83.5) | | 1.8% (Scilly 15) | 78 / 82 / 82 / 85 / 80 | 116.4 | 4.1% |
| B90 | 80.0% (77.8-82.2) | B: -1.4 (-3.7 to +0.7), paired | 1.6% (Scilly 17) | 78 / 80 / 82 / 84 / **76** | 117.5 | 4.1% |
| B90, launched 21 May-15 Jun | 82.3% (80.2-84.4) | B90 in May: 80.0% | 0.6% | 82 / 80 / 82 / 82 / 86 | 114.1 | **12.3%** |
| Cornwall hold on the point, 14 days | | 043a (Rev E3, 4 years): 0.4% aground | 0.3% | afloat after 1 / 3 / 7 days: 99 / 97 / 92% | | |

- **2021-2024 look as they did in 043.** On those four years B90 has 5 groundings in 1,000 against B's 15 (Scilly 3 against 9) and arrives within the noise of B (-0.8, -3.2 to +1.6, paired).
- **2025 adds one bad spell at Scilly.** Boats launched 2-11 May 2025 reach the approach in mid-August, and on 17-19 August 2025 fourteen B90 boats sailed north onto the Isles of Scilly from the approach to its south (five B boats did the same). Ten of the fourteen had no failure at all and the rest only minor ones. Winds were moderate (14-16 m/s at most) and batteries above 80%. That is why B90 comes out level with B over five years: in 2025 alone B90 had 15 groundings against B's 7 (-3.6 points, -9.2 to +2.0).
- **Why (runs 045 and 045b, 30 Nov-1 Dec):** a steady easterly of about 10 m/s blew for days. Beating into it, the boat makes 0.3-0.45 m/s through the water while tidal streams of 0.3-0.6 m/s and leeway carry it north onto the Western Rocks and St Agnes over 2-3 days. The autopilot looks 15 km ahead but tests only 4 points on that line, 3.75 km apart, which step over the rocks (from 49.81N 6.40W the line due north is clear at 4 points and blocked at 60), and it looks along its heading rather than its track. See *Autopilot land checks* below.
- **Cornwall hold on the point** is unchanged with 2025 added: 0.3% aground, and 74% of boats picked up a week after arrival (B90).
- **Late May** again matches May on arrivals with three times the storm exposure, so 1-20 May stays.
- **Recommendation, for Randolph to decide:** superseded by *Autopilot land checks* below.

**Autopilot land checks (runs 045 and 045b, 30 Nov-1 Dec 2026).** Two new simulator options, both off by default: check for land along the track the boat is making good, not only its heading (*track check*), and test the look-ahead line every 0.5 km instead of at 4 points (*fine check*). Six of the August 2025 voyages were restarted 3-4 days before they grounded, then B and B90 were re-run on 2021-2025 with the checks, paired with 044 on the same seeds. Analysis: [`collab/runs_045b/analysis.py`](../collab/runs_045b/analysis.py).

| Restarted August 2025 voyages (5 grounded in 044, 1 arrived) | Still aground |
|---|---|
| 044 autopilot | 5 of 5 |
| Track check only | 5 of 5 |
| Fine check only | 4 of 5 |
| **Fine and track checks** | **2 of 5** |

| Rev F, 2021-2025, 1,250 voyages | Arrive (95% range) | Compared with 044 (paired) | Aground | Scilly, 2021-2024 / 2025 |
|---|---|---|---|---|
| B, 044 autopilot | 81.4% (79.2-83.5) | | 22 | 9 / 6 |
| B, track check | 81.4% | +0.1 (-0.3 to +0.5) | 22 | 8 / 6 |
| **B, fine and track checks** | **81.8%** (79.7-83.9) | **+0.5 (+0.1 to +1.0)** | **15** | **6 / 2** |
| B90, 044 autopilot | 80.0% (77.8-82.2) | | 20 | 3 / 14 |
| B90, track check | 80.1% | +0.1 (-0.2 to +0.4) | 18 | 3 / 12 |
| **B90, fine and track checks** | **80.6%** (78.3-82.6) | **+0.6 (0.0 to +1.1)** | **12** | **4 / 5** |

- **The two checks work together.** Neither alone does much; together they cut Scilly groundings roughly in half on both routes and add about half a point of arrivals. The two restarted boats that still ground do turn away, but only about 6 km off St Agnes, too late to claw off against 0.5 m/s of tide. A wider stand-off round Scilly would be the next thing to test.
- **B90 no longer has a Scilly margin.** With the checks, B has 8 Scilly groundings and B90 9, and B arrives slightly more often (B90 - B -1.3, -3.5 to +0.8, paired; -1.0 on 2021-2024 alone). B90's lower total groundings (12 against 15) come from the Azores, not the approach.
- **Recommendation, for Randolph to decide:** stay with plan B (the approach already adopted) and drop the B90 proposal. Put the fine and track land checks in the boat's mission software, and plan its route to keep well clear of Scilly in an easterly.

## Plan B with the corrected simulator (run 046, 22 Dec 2026)

Five cases of 1,250 voyages each on 2021–2025 weather, with the corrections from the 21 December review switched on: navigation light and limp-home standby power, wing shadow on the panels (power lost assumed to be twice the area shaded), growth on the keel and rudders, near-land hazards out to 100 km, the historical radio failure rate, and the fine, track and storm land checks. Each comparison is paired by seed. Analysis: [`collab/runs_046`](../collab/runs_046/).

| Case | Arrive (95% range) | Still reporting | Battery fell below 25% | Aground (on Scilly) | Arrivals against corrected |
|---|---|---|---|---|---|
| Rev F before the corrections (run 044) | 81.4% (79.2–83.5) | 56.6% | 3.4% | 22 (15) | |
| **Corrected** | **81.9%** (79.7–84.1) | **52.6%** | **4.3%** | **23 (15)** | |
| Autopilot at 2.25 W instead of 1.1 W | 80.3% (78.2–82.6) | 51.6% | **28.0%** | 27 (17) | −1.6 (−3.0 to −0.2) |
| **No credit for untested parts** | **64.0%** (61.4–66.6) | **33.6%** | 17.0% | 25 (9) | **−17.9 (−20.6 to −15.2)** |
| **Both: 2.25 W and no credit** (run 047) | **61.0%** (58.3–63.7) | **31.9%** | 37.0% | 33 (12) | **−20.9 (−23.8 to −18.2)** |
| Approach 60–70 km south of Scilly | 82.8% (80.6–84.8) | 53.0% | 5.4% | **13 (6)** | +0.9 (−1.2 to +2.9) |
| 12-hour land look-ahead | 82.2% (80.0–84.3) | 53.1% | 4.1% | 20 (14) | +0.2 (−0.3 to +0.8) |

- **The corrections don't change the arrival figure.** They do cut the share still reporting by 4.0 points (−7.0 to −1.0), mostly because the radio failure rate went back up: modem failures among boats that arrived on the backup tracker alone rose from 76 to 155.
- **The credits matter most.** Potted electronics, sealed servos, the weed-shedding keel and the measured wing shape are worth 18 points of arrivals and 19 of reporting between them, and none has been tested.
- **A thirsty autopilot is a smaller problem than the review said.** At 2.25 W the battery falls below 25% at least once in 28% of voyages, but most recover and arrive. The review's figure of about 7 in 10 came from made-up weather, not the real record. It still leaves little margin, so measure it. With no credits as well (run 047, 25 Dec 2026), the thirsty autopilot costs another 3.0 points (−4.8 to −1.2): 61.0% arrive and 31.9% are still reporting. The two add up; they don't multiply.
- **Passing wider of Scilly cuts groundings** from 23 to 13 (−0.8 points, −1.6 to 0.0) for about 4 hours more at sea. Arrivals don't change measurably. Waypoints tested: 49.20°N 7.20°W and 49.30°N 6.30°W.
- **The 12-hour look-ahead adds nothing worth having.** It changed the outcome of 31 voyages in 1,250.
- **The 045b land-check gain didn't repeat here.** Scilly groundings were 15 with the checks on, against 8 in run 045b. The corrected boat meets different weather, and the difference is within chance (+0.6 points, −0.2 to +1.3).
- **Decided (Randolph, 25 Dec 2026):** the two approach waypoints move to the wider pair, 49.20°N 7.20°W and 49.30°N 6.30°W.

### The adopted plan sailed by the boat's own mission manager (run 048, 26 Dec 2026)

The same 1,250 voyages as the wide approach above, with the boat's code deciding instead of the simulator's autopilot. Analysis: [`collab/runs_048`](../collab/runs_048/).

| | Simulator's autopilot | Mission manager | Difference (95% range) |
|---|---|---|---|
| Arrive | 82.8% | **81.8%** (79.6–83.9) | −1.0 (−3.5 to +1.6) |
| Still reporting | 53.0% | **53.0%** | 0.0 (−3.2 to +3.3) |
| Battery fell below 25% | 5.4% | 6.3% | +0.9 (−0.6 to +2.6) |
| Aground (on Scilly) | 13 (6) | 14 (8) | +0.1 (−0.7 to +0.9) |

- **No measurable difference**, so the plan's figures hold for the code that will be on the boat.
- **Eleven of the 14 groundings had lost their steering, wing or main box.** Of the other three, one had a rudder out, one was fouled and had been low on battery, and one (seed 2195) had no failures at all: it was carried on to Scilly.
- **More boats passed within 5 km of Scilly** (32 against 15). We don't know why.
- **Keeping 6 km off land instead of 3 looks better near Scilly.** In a harsh test (sound boats released 12–35 km south of Scilly, real September 2021 wind, made-up tide) groundings fell from 27 to 11 in 1,000. The first 500 boats chose the figure (18 to 7); 500 fresh ones gave 9 to 4, which alone is within chance. About 3% fewer reached the hold within the test's six days. The full run on real currents is below.

### Keeping 6 km off land instead of 3 (run 049, 26 Dec 2026)

Run 048's 1,250 voyages again, changing only the distance the mission manager keeps off land. Analysis: [`collab/runs_049`](../collab/runs_049/).

| | 3 km | 6 km | Difference (95% range) |
|---|---|---|---|
| Arrive | 81.8% | **81.8%** | 0.0 (−0.3 to +0.3) |
| Still reporting | 53.0% | **53.0%** | 0.0 (−0.3 to +0.3) |
| Aground | 14 | **12** | 2 saved, none new |
| Within 5 km of Scilly | 32 | **19** | −1.0 (−1.7 to −0.5) |
| Within 3 km of Wolf Rock | 8 | **1** | −0.6 (−1.0 to −0.2) |

- **It costs nothing we can measure**: the same number arrive, in the same time.
- **Both boats it saved could still steer**, including the sound one (seed 2195). Of the 12 left, 11 had lost steering, wing or main box. The other (seed 1878) was fouled and had been low on battery; its last days were identical at both distances, so it was most likely drifting in low-battery mode, where the code stops steering even near rocks.
- **Recommended, not adopted**: the boat's code still keeps 3 km.

## Launch window on four years of weather (15 Nov 2026, runs 019a–c)

Rev E1, 45 km off Hatteras → Cornwall, 500 voyages per window on 2021–2024 weather. The same seeds were used in each window, so the differences are paired. Analysis: [`window_analysis.py`](data/window_analysis.py).

| Window | Success (95% range) | Paired vs 1–20 May | By year 2021 / 22 / 23 / 24 | Median days (p90) | Tropical storm within 200 km | After the storm loss model |
|---|---|---|---|---|---|---|
| April | 86.0% (82.8–89.0) | −0.2 (−4.2 to +3.8) | 85 / 82 / 88 / 89 | 113 (142) | 1.6% | 85.9% |
| **1–20 May (plan)** | **86.2% (83.2–89.0)** | — | 82 / 87 / 87 / 88 | 113 (142) | 4.8% | 85.7% |
| 21 May–15 June | 89.0% (86.2–91.6) | +2.8 (−0.8 to +6.4) | 89 / 90 / 89 / 89 | 112 (132) | 12.5% | 87.0% |

**Decided by Randolph on 18 Nov 2026:**
- Keep 1–20 May as the target.
- Treat the whole span from 1 April to 15 June as usable. There's no measurable difference between windows, and every weather year scores 82–90%, so the launch date can wait for good weather at Hatteras instead of being forced.
- If the boat isn't ready by 20 May, launching up to 15 June costs nothing in these runs. The model scores late May–June slightly better (fewer boats still at sea when the weather data ends), but storm exposure is 2.6 times higher. The storm loss model is grade D, so that gain shouldn't be counted on.
- April is just as good at sea. It's colder for the launch crew, and the April weather at the launch site itself wasn't modelled.

## Open questions
- **Arrival behaviour: decided by Randolph on 15 Nov 2026.** On arrival the boat goes into a holding pattern somewhere safe, but as close to the coast as possible, for an easy pickup. Two candidate holding points are being simulated (run 021b, `collab/arrival/make_arrival.py`; 500 voyages each, same seeds as run 017):
  - **Falmouth Bay:** about 5 km SE of Pendennis Point, 20–30 m deep, sheltered from the prevailing W–SW. The approach keeps 7 km off Bishop Rock, 13 km south of Wolf Rock, 12 km south of the Lizard and 10 km east of the Manacles. Pickup from Falmouth.
  - **Mount's Bay:** about 6 km SE of Penzance, 30–40 m deep, downwind of Scilly in westerlies. The approach keeps 9 km south of Wolf Rock and the Runnelstone. Pickup from Newlyn or Penzance; it is open to S–SW gales.
  - The runs report how many boats reach each point, how many land on the way, and how close they come to the Seven Stones, Scilly, Wolf Rock, the Runnelstone, the Lizard and the Manacles.
  - Once there, the autopilot's station mode keeps the boat within about 1 km by sailing a slow box. The shore team chooses Falmouth or Mount's Bay from the forecast during the last week (superseded 18 Nov: the holding points are now offshore, see the table at the top). Shore team: send a Securité notice on VHF and notify Falmouth Coastguard of the holding position.

- **The drop point:** decided, 45 km (14 Nov). Ask a Hatteras skipper what the run costs and whether 70 km is a small extra.
- North Carolina: the boat has had no motor since Rev C, so state numbering should not apply **(confirm)**.
- Liability or third-party insurance for a drifting hull: worth one call to a marine insurer.
- Recovery in Cornwall or the Scillies: a local contact (a sailing club, the harbour office at St Mary's, a fisherman, or a Microtransat alumnus) willing to collect the boat.
- Customs: bringing the boat ashore in the UK is an import. Ask the Receiver of Wreck or HMRC what a recovered research instrument needs **(confirm)**.

## Sources

- Microtransat rules (collision precautions; position log every 6 hours; lights recommended): <https://sourceforge.net/p/microtransat/wiki/2021%20rules>, <https://sourceforge.net/p/microtransat/wiki/2016%20Rules>
- USCG safety alert on notice for unmanned operations (2026): <https://professionalmariner.com/safety-alert-lack-of-notice-for-unmanned-vessel-operations/>
- Sector North Carolina, Command Center number as published in 2015 and 2023: <https://ocracokeobserver.com/2015/05/18/coast-guard-to-temporarily-discontinue-navigation-aids-at-hatteras-inlet/>, <https://atlanticintracoastal.org/s/AIWA-Presentation_CAPT-List-Nov-23.pdf>
- Hatteras Inlet shoaling: <https://darenc.gov/departments/planning/grants-waterways/hatteras-inlet/hatteras-inlet-current-issues-impacts>, <https://waterwayguide-data.com/nav-alert/4-16594/nc-hatteras-inlet-channel-shoaling>, <https://dredgewire.com/dredging-needs-of-hatteras-inlet-discussed-at-waterways-commission-meeting/>
- Diamond Shoals: <https://en.wikipedia.org/wiki/Diamond_Shoals>, <https://www.dncr.nc.gov/blog/2023/12/05/diamond-shoals-b-41>, <https://www.lighthousefriends.com/light.asp?ID=1690>
- UK Receiver of Wreck (report within 28 days): <https://gov.uk/wreck-and-salvage-law>, <https://www.gov.uk/report-wreck-material>
- Land's End and Scilly traffic separation schemes: <https://www.pbo.co.uk/news/new-traffic-separation-scheme-for-lands-end-12040>
- NMFS / Saildrone notice to fixed-gear fishermen: <https://www.workboat.com/coastal-inland-waterways/noaa-says-keep-lookout-for-saildrones-cruising-gulf-of-maine>
