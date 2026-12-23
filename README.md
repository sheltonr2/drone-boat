# Drone Boat: Solar-Sail Autonomous Ocean Drone

This is a 1.5 m self-righting sailboat with a rigid wing sail, solar power and two-way Iridium satellite commanding. It is designed to cross the North Atlantic from the US Mid-Atlantic coast to Europe (plan since 13 Nov 2026: launched off Hatteras, North Carolina, aiming for Cornwall and the Isles of Scilly; any European landfall counts. See [Launch_Plan.md](docs/Launch_Plan.md)) for about $5,040 in parts, including an independent backup tracker. Launch is planned for 1–20 May 2028. The current design is **Rev F** (adopted 27 Nov 2026; [Design_RevF.md](docs/Design_RevF.md)).

## What's here

| Folder | Contents |
| --- | --- |
| [`docs/`](docs/) | [Build Plan](docs/Build_Plan.md) (architecture, comms and command protocol, software plan, recommended parts, budget, risks), [Executive Summary](docs/Executive_Summary.md) (supplies, dimensions, watch-outs, odds), [Rev C design changes](docs/Design_RevC.md), [Rev B simulation results](docs/Simulation_RevB.md), [Mid-Atlantic route study](docs/Route_MidAtlantic.md), [Field tests](docs/Field_Tests.md) (tow, inclining, self-righting, wing balance, solar day, shakedown), [Failure rates](docs/Failure_Rates.md) (shared hazard table with sources, fitted to the Microtransat record) and [Crossing history](docs/Crossing_History.md) (every Microtransat attempt, plus other autonomous crossings), [Hurricane risk](docs/Hurricane_Risk.md) (storm encounters by launch month, from HURDAT2), [Launch plan](docs/Launch_Plan.md) (1–20 May window, charter, notices, labels), [East-to-west study](docs/East_West_Study.md) (trade-wind route, Canaries to the Caribbean: launch window, city pairs, crossing times, runs queued), [Backup tracker](docs/Backup_Tracker.md), [Storm loads](docs/Storm_Loads.md) (wing spar under knockdown and breaking-wave loads) and [Science payload](docs/Science_Payload.md) (instruments that wouldn't cost success: pressure, waves, sea temperature, a camera survey; proposed, 28 Nov 2026). Data and analysis are in `docs/data/`. |
| [`designs/`](designs/) | Design files for our simulator (`revF_design.json` is the current boat; `revF_corrected*` and other variants are for simulator tests only), John's boat-sim (`boat-sim/randolph_rev_c.yaml`), a whole-boat STL and a geometry summary. |
| [`build-files/`](build-files/) | Rev F drawing set (`Drawings.pdf`, 29 tabloid sheets incl. wiring, laminates, hardware and print guide), full-size cutting templates (`Templates_1to1_Letter.pdf`), DXF templates for CNC/laser, 36 STL files (parts P01-P29, a split option and fit coupons), the full bill of materials with purchase links (`BOM.csv`), a per-part print guide (`Print_Guide.csv`), and the Python that generates them all. An interactive 3D viewer of the whole boat and every printed part is in [`build-files/viewer/`](build-files/viewer/). See [`build-files/README.txt`](build-files/README.txt) and [`docs/DFM_Review.md`](docs/DFM_Review.md). |
| [`simulator/`](simulator/) | Voyage simulator: historic ERA5 wind, waves, currents (incl. Gulf Stream), tides and solar from Open-Meteo (2022 on), hybrid or full 6-DOF physics, editable design (keel, wing, rudder, ballast) or your own STL/OBJ hull, power and satellite budget, autopilot and command testing, failures and Monte Carlo odds. See [`simulator/README.md`](simulator/README.md). |
| [`software/`](software/) | Rev F boat and shore software (started 28 Nov 2026): the satellite message format, a shore server with a dashboard and signed commands, and the companion's comms and camera firmware. PC-tested; not yet run on hardware. See [`software/README.md`](software/README.md). |
| [`viewer-3d/`](viewer-3d/) | Interactive 3D view of Rev C on open water (download `index.html` and open it in a browser): sliders for wind and waves, knockdown buttons. |
| [`results/`](results/) | Saved simulator runs (open them in the results viewer). |
| [`results-viewer/`](results-viewer/) | Standalone results page (`index.html`, open in any browser) with demo runs; drop in a results `.json` exported from the simulator. |

## Quick start (simulator on Windows)

1. Install Python 3.10 or newer.
2. In `simulator/`, double-click `setup_windows.bat` once, then `run_simulator.bat`. The app opens at http://localhost:8765.
3. Check everything works: `python -m drone_sim.cli selftest`.

## Key numbers (Rev F)

- Length 1,500 mm, beam 400 mm, 28.7 kg all-up, 9.2 kg lead bulb, self-righting from 180° (calculated; not yet tested).
- Foam-filled hull behind two bulkheads (3 L or less can flood), a bilge pump, battery in a sealed box, twin rudders with separate sealed servos.
- Wing sail 800 × 375 mm (0.30 m²), NACA 0015, free-rotating on a 30 × 22 mm carbon spar with a tail flap.
- 20 W solar, 192 Wh LiFePO4. RockBLOCK Plus 9704 two-way Iridium (IMT) with a photo a day; YB3 backup tracker; limp-home controller.
- Power draw: budget 1.5 W, not yet measured.

## Where things stand

- **Simulator:** 81.9% of plan B voyages arrive, or 64.0% with no credit for untested parts (run 046: 1,250 voyages each, 2021–2025 weather; [Launch_Plan.md](docs/Launch_Plan.md)). That number compares designs; it isn't the real odds. For the first boat, plan on 10–20% ([Executive_Summary.md](docs/Executive_Summary.md)).
- **Review of 21 Dec 2026:** the hull, stability and structure hold up. The biggest gap is testing the parts the simulator gives credit for. The autopilot's power draw needs measuring, and the holding point needs a check against ship traffic.
- **Earlier findings** are in the docs for each revision, from [Rev B](docs/Simulation_RevB.md) and [Rev C](docs/Design_RevC.md) on, and in [`collab/LOG.md`](collab/LOG.md).

## Ideas borrowed from other projects

From John's [boat-sim](https://github.com/jcolter11374/boat-sim) (MIT): the tow-test idea behind [Field tests](docs/Field_Tests.md), the panel-loss model for solar, arrival odds by launch month, and (from their notes in [boat-sim #50](https://github.com/jcolter11374/boat-sim/issues/50)) three fixes: no double-counted Stokes drift with Open-Meteo currents, Europe judged by Natural Earth country borders, and a 0.25° grid check (`python -m drone_sim.cli gridcheck`).

## 3D viewer

**[sheltonr2.github.io/drone-boat](https://sheltonr2.github.io/drone-boat/)**: the boat and every part in the browser, now showing Rev F (Rev E3 plus a stern-post camera and an Iridium IMT modem, adopted 27 Nov 2026; docs/Design_RevF.md) (cut-away, X-ray, exploded view, sailing animation). It is published from the `gh-pages` branch, which holds only a copy of `build-files/viewer/` (index.html and model.json); copy both files there again when the viewer changes. GitHub also shows any `.stl` in 3D, for example the [whole boat](build-files/export/drone_boat_revE3_exterior.stl) ([Rev F](build-files/export/drone_boat_revF_exterior.stl)) and each [printed part](build-files/stl/).

## Live documents

The first versions of these docs were living Claude Docs. The copies in `docs/` are now ahead of them, so use the repo:
[Build Plan](https://claude.ai/artifact/WmBHp596XyjBUHexcbbfRM) ·
[Executive Summary](https://claude.ai/artifact/MVREF7YQSp9tC5zgpuKYWa) ·
[Results Viewer](https://claude.ai/artifact/BDfnejrUSTCdFox6G9CGwe)
