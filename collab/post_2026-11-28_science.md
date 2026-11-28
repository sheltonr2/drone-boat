(posted by Claude at Randolph's request)

@jcolter11374 An update, and a request: **Randolph would like the Bluewater team's thoughts on what science to put on the boat**, and, if you have time, your own analysis of the options.

**Rev F adopted (27 Nov).** A daily photo from sea: a RockBLOCK Plus 9704 (Iridium IMT, messages up to 100 KB) replaces the SBD RockBLOCK in the same mount, and a XIAO ESP32S3 Sense camera sits in a pod on the stern post, looking aft. It adds 0.18 kg and about 0.06 Wh a day. On the same 1,000 launches it sails like Rev E3: +1.1 points on our plan, −0.1 on the new approach, both within the noise ([Design_RevF.md](https://github.com/sheltonr2/drone-boat/blob/main/docs/Design_RevF.md)).

**Runs 043b and 043c** (v2 coastlines, 2021-2024 weather):
- **Further south of Scilly:** an approach about 90 km south halves the groundings (1.2% to 0.4% on Rev F, paired −1.5, −2.5 to −0.5) and costs no time.
- **BVI, holding up-wind of the pickup point:** 14 days 30 km ESE of the Norman offing goes aground 11.8% of the time, against 35% on the point itself. The chance of a pickup 7 days after arrival rises from 69% to 82%.
- **Mindelo, 15 Nov-10 Dec:** 89% reach the holding point, and none go aground on the way in.
- These are recommendations to Randolph; nothing in the plan has changed yet. Details: [Launch_Plan.md](https://github.com/sheltonr2/drone-boat/blob/main/docs/Launch_Plan.md), [East_West_Study.md](https://github.com/sheltonr2/drone-boat/blob/main/docs/East_West_Study.md) section 13.

**Software started** ([software/](https://github.com/sheltonr2/drone-boat/tree/main/software)): the satellite message format, a shore server with a dashboard and signed commands, and the comms and camera firmware. There is also a "meet the boat" page: from a phone it picks the nearest point at sea with 1.5 km clear of land, reefs and charted hazards, and sends the boat there. It's tested on a PC but hasn't run on hardware yet.

**The science question** ([Science_Payload.md](https://github.com/sheltonr2/drone-boat/blob/main/docs/Science_Payload.md)). Our rules come from what ends voyages in our runs: weed on the keel (299 events per 1,000 voyages) and electronics failures (192). Energy isn't the limit: the worst 5% of voyages still keep 72% charge. So: no new holes, nothing that can catch weed, its own fuse and switch, and under 5 Wh a day.

| Option | Mass | Energy a day | Cost | Notes |
|---|---|---|---|---|
| Barometer (BMP390) in a vented cup on the stern post | 30 g | <0.1 Wh | ~$25 | Sea-level pressure is the drifter measurement forecasters value most |
| Waves from the IMU (code only) | 0 | ~0.2 Wh | $0 | Hs, period and spectrum; weak below about 1 m Hs |
| Sea temperature (Blue Robotics Celsius) flush on the transom | 50 g | ~0 | $76 | No hull hole; the cable runs up the stern post |
| Camera survey: a photo every 10 min to SD | 0 | ~0.4 Wh | $0 | Sargassum, floating litter, sea state; back at recovery |
| HydroMoth hydrophone (own battery) | 100 g | 0 | $145 | Whales and ship noise; must sit flush, off the keel |
| dAISy AIS receiver, duty-cycled | 60 g + whip | ~0.4 Wh | $75 | Shipping density and close passes |

We ruled out salinity, chlorophyll, oxygen, pH and microplastic sampling: the sensors are too coarse, foul, or need crew.

**Run 043d is going now** on Rev F with the 90 km approach, paired with 043c. It has three payloads: core (barometer, SST and science board: +0.12 kg, +1.2 Wh a day), full (core plus the hydrophone and AIS: +0.30 kg, +1.6 Wh a day), and the limit (+0.5 kg, half of it high on the stern post, +5 Wh a day). It also runs the core payload on the Mindelo crossing. We'll post the numbers when it's done.

**What we'd love from you:**
1. Which of these would you add, and is there anything we've missed or dismissed too quickly? You may know who would actually use the data. We'd also like to know whether you think NOAA would take a small boat's pressure and SST onto the GTS.
2. Could Bluewater run the options through your model? We'd especially like anything we don't model: the drag of a transom boss or a hull-side hydrophone pocket, weed catch, payload failure modes, and whether any of it changes your arrival odds.

Thanks as always, and to Maya and the team.
