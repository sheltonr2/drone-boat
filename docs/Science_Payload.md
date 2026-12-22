# Science payload: what else the boat could measure

28 Nov 2026. Randolph asked which scientific instruments could go on the boat without reducing the odds of success much, and what would be interesting to record on the crossing. This note answers both. **Nothing here is adopted.** Rev F stays as drawn until Randolph picks something.

## The rule: the payload must not be able to sink the mission

The simulator shows what ends voyages. In run 043c (Rev F, the 90 km approach, 1,000 voyages) the commonest failures were:

| Failure | Events in 1,000 voyages |
|---|---|
| Weed or fishing line on the keel | 299 |
| Electronics failure (corrosion or humidity) | 192 |
| Rudder servo jams | 167 |
| Tail servo jams | 118 |
| Companion computer hangs | 109 |

Energy is not the limit: the lowest battery charge in the worst 5% of voyages was 72%.

So an instrument costs success through four routes, and the design rules follow from them.

1. **New holes.** Every hull or box penetration is a leak path. *Rule: no new holes in the dry bay or the electronics box.* Outside sensors use the cable that already runs up the stern post (W3, made 8-core instead of 6) or carry their own battery.
2. **Things that catch weed.** Weed and line on the keel are already the top failure. *Rule: nothing that sticks out below the waterline ahead of or on the keel and rudders.* Wet sensors go flush on the transom or the stern post.
3. **Electronics that can take the boat down.** *Rule: every payload sits behind its own fuse and load switch, like the camera, on a link the companion can cut.* Science code never runs in the steering path. A dead sensor costs its data, not the voyage.
4. **Energy and mass.** *Rule: under 5 Wh a day and 0.5 kg in all.* The boat uses about 30 Wh a day and has a 192 Wh battery. 0.5 kg is about 1.7% of 28.7 kg; on the speed model that is well under a day on a 120-day crossing.

Satellite data is not a constraint on Rev F. A 40-byte science block in each of six daily reports is about 7 KB a month, against the 500 KB plan.

## What to add, in order

### 1. A real barometer (strongly recommended)

**What it captures:** sea-level pressure every report, across the most data-sparse part of the North Atlantic. Every storm the boat meets shows as a pressure trace.

**Why it matters:** this is the one measurement from a small boat that weather centres use. NOAA's Global Drifter Program puts accurate barometers on about half its drifters for short- and medium-range forecasting, and a forecast-impact study found drifter pressure is the most valuable observation per measurement in the ocean observing system. ECMWF says pressure observations at sea matter because many ocean areas have few other in-situ observations and satellites give little information about surface pressure.

**Hardware:** a Bosch BMP390 (±0.5 hPa absolute, ±0.16 hPa per year drift, about 3 µA at 1 Hz) on a $10-15 breakout. It goes in a small vented cup on the stern post next to the camera pod, behind a membrane vent like the Rev E leak-check vents. The BME280 already in the dry bay can't do this job: the bay is sealed, so its pressure follows the bay's temperature, not the weather.

**Cost to the mission:** about 30 g, under 0.1 Wh a day, two more wires in W3, no new holes. Calibrate it against a reference barometer before launch and again at recovery.

**Getting it to forecasters:** Saildrone data has gone onto the WMO Global Telecommunication System through NOAA since 2017, and NOAA PMEL now runs data management for several USV companies, including small ones. WMO identifiers for drifting platforms are issued by OceanOPS. Whether NOAA would take data from a hobby boat is a question to ask NOAA PMEL or AOML, not something to assume. The shore server can already produce the time series they would want.

### 2. Waves from the motion sensors (free)

**What it captures:** significant wave height, peak period and a coarse wave spectrum, several times a day, for the whole crossing. Paired with the photos and pressure it is a record of every gale.

**Why it works:** Saildrone has shown that its uncrewed boats measure bulk wave height, period and non-directional spectra comparably to moored wave buoys, using GPS and inertial data. The open-source OpenMetBuoy does the same from a cheap IMU, sent over Iridium. Known limits: a moving sailboat Doppler-shifts the waves it meets, and below about 1 m significant wave height the boat's own motion contaminates the signal.

**Hardware:** none. The limp-home controller's BNO085 or the Pixhawk's IMU, sampled at 10-20 Hz in 20-minute bursts. The companion computes the spectrum and sends about 60 bytes.

**Cost:** a little CPU time, about 0.2 Wh a day. Code only.

### 3. Sea surface temperature (recommended)

**What it captures:** water temperature along the track: the Gulf Stream edge on the way out, then fronts and eddies. In the Caribbean it is a ground check on satellite sea-surface temperature.

**Hardware:** a Blue Robotics Celsius sensor. The current TMP119 version is ±0.03 °C typical at 0-45 °C and draws 10 µA at one sample a second; the TSYS01 version is ±0.1 °C and costs $76. Fit it flush in a faired boss on the transom, about 25 mm below the waterline, with its cable up the outside of the stern post into W3. (Corrected 22 Dec 2026: this said 150 mm, but the hull draws only 107 mm and only the bottom 47 mm or so of the transom is under water. At 25 mm the sensor will come out of the water at times in a sea, so sample for a few minutes and drop the readings that jump. A rudder or keel mount would stay wet but needs a cable through a moving or loaded part.) It sits behind the keel and rudders, so it catches no weed, and it needs no hole in the hull.

**Cost:** about 50 g and $76; negligible energy. Biofouling slows the response a little but barely changes the reading.

### 4. The camera as a survey instrument (free)

**What it captures:** the camera already saves full-size photos to its SD card, so let it take one every 10 minutes and send only the daily still. That is about 17,000 photos over 120 days at about 300 KB each, which fits on the 32 GB card. After recovery they give a continuous, timed and positioned record of:

- **Sargassum.** The Great Atlantic Sargassum Belt reached a record of 37.5 million tonnes in May 2025. June 2026 was the second-highest year in the satellite record, with record highs in the Caribbean. The Mindelo to BVI leg crosses it. Ground truth for the satellite maps is scarce, and weed is the boat's top failure, so the photos are useful science and an engineering record.
- **Floating litter.** Studies have trained object-detection models to find and count floating plastic in footage from ordinary cameras on vessels. A transect across the Atlantic is the kind of data that work needs.
- **Sea state and sky**, to go with the wave and pressure records.

**Cost:** about 0.4 Wh a day of camera time, plus code. The camera looks aft and down, so it sees the sea behind the boat. That is good for weed and litter; it won't see birds.

### 5. A hydrophone (optional, interesting, a small weed risk)

**What it captures:** the sound of the open Atlantic: whales and dolphins, ship noise, rain on the sea, and the boat's own noise. Listen during the hold days at the BVI and Cornwall, when the boat is quiet.

**Hardware:** an Open Acoustic Devices HydroMoth, $135-145 with its underwater case. It records up to 384 kHz to its own microSD, and lasted two months at 30 m on three AA cells. It needs no wiring to the boat. On a duty cycle of 1 minute an hour it should outlast the voyage; check that on the bench. Its recordings are noisier than a commercial hydrophone's.

**Cost:** about 100 g. The risk is where it goes: a puck on the keel would catch weed. Mount it flush in a pocket on the hull side aft of the keel, or inside the transom fairing with the SST sensor. Data comes back only at recovery.

### 6. AIS receiver (optional, more for safety than science)

**What it captures:** every ship within VHF range, with name, course and speed. That gives a log of shipping density across the crossing and the nearest approaches. In 1,000 simulated voyages, 37 boats were lost to vessel strikes. The boat can't dodge, but it could report a close pass, and the record would be striking.

**Hardware:** a Wegmatt dAISy receiver, $75, under 100 mW, NMEA output. A dAISy FeatherWing version plugs onto the companion's Feather. It needs a VHF whip on the stern post.

**Cost:** 2.4 Wh a day if always on; about 0.4 Wh if on 10 minutes an hour. One more antenna up the post. Worth it only if the stern post can take the extra whip without fouling the vane.

## What not to add

- **Salinity.** An Atlas Scientific EZO-EC kit is $230 and gives ±2% conductivity. In seawater that is about ±0.7 PSU: far too coarse for research, and it drifts as it fouls. It would show the Amazon plume in the Caribbean, but not much more.
- **Chlorophyll, oxygen, pH, CO2.** A Turner Cyclops-7F fluorometer draws about 240 mW at 12 V and is priced on request. Optical and chemical sensors foul within weeks in warm water unless wiped or pumped, which is how Saildrone and the race yachts manage it. Four months unattended would leave mostly drift.
- **Microplastic sampling.** The Ocean Race and Vendée Globe boats pump seawater through stacked sieves (300, 100 and 30 µm) every day, with crew changing the filters. That is too much power, plumbing and handling for this boat. The camera litter survey is the version that fits.
- **Air temperature and humidity.** Cheap, but on a 1.5 m boat in spray and sun the readings mean little without a proper aspirated shield.

## A suggested package

| Item | Mass | Energy a day | Cost | Hull holes | Weed risk |
|---|---|---|---|---|---|
| BMP390 barometer in a vented cup on the stern post | 30 g | <0.1 Wh | ~$25 | 0 | none |
| Waves from the IMU (code) | 0 | ~0.2 Wh | $0 | 0 | none |
| Celsius SST on the transom | 50 g | ~0 | $76 | 0 | none |
| Camera survey, one photo every 10 min to SD (code) | 0 | ~0.4 Wh | $0 | 0 | none |
| W3 cable 6-core to 8-core, a small science MCU, fuse and load switch | 40 g | ~0.5 Wh | ~$30 | 0 | none |
| **Total** | **~120 g** | **~1.2 Wh** | **~$130** | **0** | **none** |
| *Optional:* HydroMoth (own battery) | 100 g | 0 | $145 | 0 | small, if flush |
| *Optional:* dAISy AIS, duty-cycled | 60 g + whip | ~0.4 Wh | $75 | 0 | none |

The core package adds 0.4% to the mass and 4% to the daily energy. It opens no hole and catches no weed. Most of it is code that runs on hardware the boat already carries.

## Simulator check (run 043d, 28 Nov 2026)

Randolph: "Don't commit to the additions but let's run them in the sim." The payloads exist only as test designs (`collab/runs_043d/revF_science_*_design.json`); Rev F is unchanged. Each one sailed the same 1,000 launches as Rev F's own run on the 90 km approach (043c), with energy added as a constant load. Analysis: [`collab/runs_043d/analysis.py`](../collab/runs_043d/analysis.py).

| Rev F with | Arrive (95% range) | Paired vs Rev F | Aground | Median days | Battery below 25% at some point (SAFE) |
|---|---|---|---|---|---|
| nothing (043c) | 81.7% (79.4-84.0) | | 0.4% | 122.0 | 32 boats |
| core: +0.12 kg, +1.2 Wh/day | 83.2% (80.9-85.5) | +1.5 (-1.2 to +4.1) | 1.0% | 120.7 | 36 (+0.4, -1.0 to +1.8) |
| full: +0.30 kg, +1.6 Wh/day | 80.7% (78.4-83.1) | -1.0 (-3.9 to +2.0) | 1.7% | 121.5 | 51 (+1.9, +0.3 to +3.6) |
| limit: +0.5 kg, +5 Wh/day | 81.2% (78.8-83.6) | -0.5 (-3.4 to +2.4) | 1.0% | 122.2 | 50 (+1.8, +0.3 to +3.5) |
| core, Mindelo 15 Nov-10 Dec to the Norman offing's hold | 88.2% (86.1-90.2) | -0.8 (-2.5 to +0.9), against 89.0% | 0% | 82.8 | battery unchanged (lowest 5%: 81% against 81%) |

- **No payload changes the arrival odds or the speed measurably.** All the differences are within the noise. Paired median crossing times change by less than 0.1 day.
- **The core package costs nothing we can see.** Its battery dips match Rev F's. Its extra groundings (10 against 4, half of them on the Lizard) each followed a steering or electronics failure with the battery above 50%, so they are chance, not the payload. The simulator's failure draws aren't matched voyage by voyage, so a paired run is noisier than it looks.
- **The bigger loads show one real effect.** With +1.6 or +5 Wh a day, about 2 boats in 100 more run the battery down to the 25% SAFE level (no steering). All of them are long voyages (150-210 days) still out, or holding off Cornwall, in October and November, when the sun at 50°N is weak. 4 or 5 of their groundings came after such a dip.
- **Fix, if anything beyond the core is fitted:** the payload sheds first. Science switches off below 50% charge and back on above 70%, so it never draws the battery towards SAFE. That rule would cost the data only on those late-season voyages.
- **Westbound, the core package changes nothing.** The battery is the same in the trades.
- Nothing is adopted. The recommendation stands: the core package (barometer, waves, SST, camera survey) if Randolph wants science, with load-shedding as a rule for anything more.

## Sources

- NOAA Global Ocean Monitoring and Observing, sea-level pressure from drifters: https://globalocean.noaa.gov/?p=941
- Centurioni et al., BAMS 2017, drifter pressure impact on NWP: https://repository.library.noaa.gov/view/noaa/17661
- ECMWF, drifting buoys off Greenland: https://www.ecmwf.int/node/20208
- ECMWF workshop, Saildrone data on the GTS: https://events.ecmwf.int/event/118/contributions/530
- NOAA PMEL, USV data management: https://cdn.ioos.noaa.gov/attachments/2026/
- WMO rules for allocating WMO numbers: https://community.wmo.int/node/36284
- Bosch BMP390: https://bosch-sensortec.com/products/environmental-sensors/pressure-sensors/bmp390
- Saildrone wave measurements (APS DFD 2023, 2024): https://archive.aps.org/dfd/2024/s01/159
- OpenMetBuoy-v2021: https://arxiv.org/abs/2201.08384
- Blue Robotics Celsius sensor: https://bluerobotics.com/?p=5015
- NASA Earth Observatory, sargassum belt 2026: https://science.nasa.gov/earth/earth-observatory/sizing-up-the-sargassum-belt/
- Armitage et al. 2022, floating plastic from vessel cameras: https://plymsea.ac.uk/id/eprint/9779/
- HydroMoth: https://groupgets.com/hydro ; CNX Software review: https://www.cnx-software.com/2022/07/06/silabs-efm32-based-hydromoth-enables-underwater-acoustic-data-recordings/
- dAISy receivers: https://store.starpath.com/products/daisy-portable-ais-receiver ; https://www.tindie.com/products/astuder/daisy-featherwing-ais-receiver/
- Atlas Scientific EZO-EC: https://atlas-scientific.com/embedded-solutions/ezo-conductivity-circuit/
- Turner Cyclops-7F: https://www.bodc.ac.uk/data/documents/nodb/pdf/Turner_Cyclops7F_fluorometer.pdf
- Ocean Race microplastics (NOC): https://noc.ac.uk/news/ocean-microplastics-found-be-rife-teams-sailing-around-world ; Vendée Globe sampler (OOS2025): https://meetingorganizer.copernicus.org/OOS2025/OOS2025-345.html
- Simulator failure counts and battery: results of run 043c (collab/runs_043c), Rev F B90.
