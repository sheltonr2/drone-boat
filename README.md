# Drone Boat: Solar-Sail Autonomous Ocean Drone

This is a 1.5 m self-righting sailboat with a rigid wing sail, solar power and two-way Iridium satellite commanding. It is designed to cross the North Atlantic from the US Mid-Atlantic coast to Europe (plan since 13 Nov 2026: launched off Hatteras, North Carolina, aiming for Cornwall and the Isles of Scilly; any European landfall counts. See [Launch_Plan.md](docs/Launch_Plan.md)) and then keep roaming, for about $2,300 in hardware plus about $630 for an independent backup tracker. The current design is **Rev C** (10 Nov 2026; [Design_RevC.md](docs/Design_RevC.md)).

## What's here

| Folder | Contents |
| --- | --- |
| [`docs/`](docs/) | [Build Plan](docs/Build_Plan.md) (architecture, comms and command protocol, software plan, recommended parts, budget, risks), [Executive Summary](docs/Executive_Summary.md) (supplies, dimensions, watch-outs, odds), [Rev C design changes](docs/Design_RevC.md), [Rev B simulation results](docs/Simulation_RevB.md), [Mid-Atlantic route study](docs/Route_MidAtlantic.md), [Field tests](docs/Field_Tests.md) (tow, inclining, self-righting, wing balance, solar day, shakedown), [Failure rates](docs/Failure_Rates.md) (shared hazard table with sources, fitted to the Microtransat record) and [Crossing history](docs/Crossing_History.md) (every Microtransat attempt, plus other autonomous crossings), [Hurricane risk](docs/Hurricane_Risk.md) (storm encounters by launch month, from HURDAT2), [Launch plan](docs/Launch_Plan.md) (1–20 May window, charter, notices, labels), [East-to-west study](docs/East_West_Study.md) (trade-wind route, Canaries to the Caribbean: launch window, city pairs, crossing times, runs queued), [Backup tracker](docs/Backup_Tracker.md), [Storm loads](docs/Storm_Loads.md) (wing spar under knockdown and breaking-wave loads) and [Science payload](docs/Science_Payload.md) (instruments that wouldn't cost success: pressure, waves, sea temperature, a camera survey; proposed, 28 Nov 2026). Data and analysis are in `docs/data/`. |
| [`designs/`](designs/) | Rev C (and Rev B) design files for our simulator, John's boat-sim (`boat-sim/randolph_rev_c.yaml`), a whole-boat STL and a geometry summary. |
| [`build-files/`](build-files/) | Rev E2 drawing set (`Drawings.pdf`, 28 tabloid sheets incl. wiring, laminates, hardware and print guide), full-size cutting templates (`Templates_1to1_Letter.pdf`), DXF templates for CNC/laser, 34 STL files (parts P01-P27, a split option and fit coupons), the full bill of materials with purchase links (`BOM.csv`), a per-part print guide (`Print_Guide.csv`), and the Python that generates them all. An interactive 3D viewer of the whole boat and every printed part is in [`build-files/viewer/`](build-files/viewer/). See [`build-files/README.txt`](build-files/README.txt) and [`docs/DFM_Review.md`](docs/DFM_Review.md). |
| [`simulator/`](simulator/) | Voyage simulator: historic ERA5 wind, waves, currents (incl. Gulf Stream), tides and solar from Open-Meteo (2022 on), hybrid or full 6-DOF physics, editable design (keel, wing, rudder, ballast) or your own STL/OBJ hull, power and satellite budget, autopilot and command testing, failures and Monte Carlo odds. See [`simulator/README.md`](simulator/README.md). |
| [`software/`](software/) | Rev F boat and shore software (started 28 Nov 2026): the satellite message format, a shore server with a dashboard and signed commands, and the companion's comms and camera firmware. PC-tested; not yet run on hardware. See [`software/README.md`](software/README.md). |
| [`viewer-3d/`](viewer-3d/) | Interactive 3D view of Rev C on open water (download `index.html` and open it in a browser): sliders for wind and waves, knockdown buttons. |
| [`results/`](results/) | Saved simulator runs (open them in the results viewer). |
| [`results-viewer/`](results-viewer/) | Standalone results page (`index.html`, open in any browser) with demo runs; drop in a results `.json` exported from the simulator. |

## Quick start (simulator on Windows)

1. Install Python 3.10 or newer.
2. In `simulator/`, double-click `setup_windows.bat` once, then `run_simulator.bat`. The app opens at http://localhost:8765.
3. Check everything works: `python -m drone_sim.cli selftest`.

## Key numbers (Rev C)

- Length 1,500 mm, beam 400 mm, about 25 kg all-up, 9.2 kg lead bulb, self-righting from 180°.
- Foam-filled hull behind two bulkheads (3 L or less can flood), battery in a sealed box, twin rudders with separate servos.
- Wing sail 1,000 × 300 mm (0.30 m²), NACA 0015, free-rotating on a 30 mm carbon spar with a tail flap, balanced by about 0.8 kg of lead in a pod 300 mm forward of the spar.
- YB3 backup tracker and an all-round white light on the stern post. No thruster.
- 40 W solar, 192 Wh LiFePO4, under 1.5 W average draw, RockBLOCK 9603 two-way Iridium.

## Open findings

- **Wing counterweight (fixed in Rev B):** the lead moved from the wing's nose pocket (which needed about 7.6 kg) to a printed pod on a 300 mm forward arm (about 0.8 kg). See [Simulation_RevB.md](docs/Simulation_RevB.md): the boat stays at 20.8 kg, GM goes from 0.11 to 0.20 m, and crossings run about 4 days faster.
- **Rev C (10 Nov 2026):** the first real-weather Monte Carlo (250 voyages, 2023, ERA5 + Copernicus data) gave 34% verified arrivals for Rev B from 100 km, with leaks, wing damage and single-servo steering as the main losses. Rev C answers those: see [Design_RevC.md](docs/Design_RevC.md). The launch is now near the coast, about 10 km off Ocean City Inlet ([Launch_Plan.md](docs/Launch_Plan.md)).
- **Simulated odds on invented weather (Mid-Atlantic route, earlier):** 100 Monte Carlo runs on synthetic (invented) weather, April–July launches, median crossing 102 days. With failure rates refitted to the Microtransat record (Nov 8, 2026), **37%** reach Europe still reporting under the `planning` set (95% range 28–47%; this assumes the 3-week coastal trial is passed), and **22%** under the record's own `historical` rates. The earlier 51% used the old guesses. Real-weather drift tests moved the drop point to about 100 km off Ocean City, because dead boats dropped 25 km out drifted ashore. A real-weather Monte Carlo is set up in `simulator/run_real_mc.bat` (2–3 days, because of Open-Meteo's free limits). Hurricanes are not modelled. See [Failure_Rates.md](docs/Failure_Rates.md) and [Route_MidAtlantic.md](docs/Route_MidAtlantic.md). Historic-weather runs have not been done yet.
- **Historic data works.** The self-test downloaded real Open-Meteo data on Windows (Nov 8, 2026). A grid check showed the 1° weather grid makes crossings look about 15 days faster than a 0.25° grid, so the Gulf Stream region now uses 0.25° (see [Route_MidAtlantic.md](docs/Route_MidAtlantic.md)).

## Ideas borrowed from other projects

From John's [boat-sim](https://github.com/jcolter11374/boat-sim) (MIT): the tow-test idea behind [Field tests](docs/Field_Tests.md), the panel-loss model for solar, arrival odds by launch month, and (from their notes in [boat-sim #50](https://github.com/jcolter11374/boat-sim/issues/50)) three fixes: no double-counted Stokes drift with Open-Meteo currents, Europe judged by Natural Earth country borders, and a 0.25° grid check (`python -m drone_sim.cli gridcheck`).

## 3D viewer

**[sheltonr2.github.io/drone-boat](https://sheltonr2.github.io/drone-boat/)**: the boat and every part in the browser, now showing Rev F (Rev E3 plus a stern-post camera and an Iridium IMT modem, adopted 27 Nov 2026; docs/Design_RevF.md) (cut-away, X-ray, exploded view, sailing animation). It is published from the `gh-pages` branch, which holds only a copy of `build-files/viewer/` (index.html and model.json); copy both files there again when the viewer changes. GitHub also shows any `.stl` in 3D, for example the [whole boat](build-files/export/drone_boat_revE3_exterior.stl) ([Rev F](build-files/export/drone_boat_revF_exterior.stl)) and each [printed part](build-files/stl/).

## Live documents

The docs in `docs/` are snapshots of living Claude Docs:
[Build Plan](https://claude.ai/artifact/WmBHp596XyjBUHexcbbfRM) ·
[Executive Summary](https://claude.ai/artifact/MVREF7YQSp9tC5zgpuKYWa) ·
[Results Viewer](https://claude.ai/artifact/BDfnejrUSTCdFox6G9CGwe)
