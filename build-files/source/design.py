"""Master geometry for the solar-sail ocean drone. All units mm.
Coordinates: x aft from bow (0..1500), y to port, z up from hull bottom at midships."""
import numpy as np

L = 1500.0
BMAX = 200.0          # max half-beam (400 mm beam)
X_BMAX = 0.55         # fraction of L where beam is max
B_TRANSOM = 150.0     # transom half-beam
DECK_Z = 230.0
DWL = 106.0           # Rev E design waterline at about 28.5 kg all-up (Rev D: 104 at 27.8; C3-C5: 102 at 26.9; C2: 101 at 26.4; C/C1: 98 at 25.3; Rev B: 90 at about 21 kg)
MASS_KG = 28.7        # Rev F (27 Nov 2026): about +0.18 kg for the camera pod, window, camera and cable (DWL about +0.5 mm, not redrawn). Rev E/E1 all-up mass, from the simulator mass model (E1 adds about 36 g: boom 12, lead 24; Rev D: 27.8; C3-C5: 26.9)
SECTION_N = 2.2       # superellipse exponent of the sections (round bilge)

def half_beam(x):
    s = np.clip(np.asarray(x, float) / L, 0, 1)
    fwd = BMAX * np.clip(1 - (1 - s / X_BMAX) ** 2, 0, 1) ** 0.6
    aft = BMAX - (BMAX - B_TRANSOM) * ((s - X_BMAX) / (1 - X_BMAX)) ** 2
    return np.where(s <= X_BMAX, fwd, aft)

def keel_z(x):
    s = np.clip(np.asarray(x, float) / L, 0, 1)
    fwd = 120 * np.clip(1 - s / 0.5, 0, 1) ** 2.2
    aft = 60 * (np.clip(s - 0.5, 0, None) / 0.5) ** 2
    return np.where(s < 0.5, fwd, aft)

def deck_z(x):
    s = np.clip(np.asarray(x, float) / L, 0, 1)
    return DECK_Z + 30 * np.clip(1 - s / 0.4, 0, 1) ** 2

def section(x, n=60):
    """Half-section outline (y, z) at station x, keel to deck edge."""
    zk, zd, b = float(keel_z(x)), float(deck_z(x)), float(half_beam(x))
    t = np.linspace(0, 1, n) ** 2
    y = b * (1 - (1 - t) ** SECTION_N) ** (1 / SECTION_N)
    z = zk + t * (zd - zk)
    return y, z

def half_beam_at(x, z):
    zk, zd, b = float(keel_z(x)), float(deck_z(x)), float(half_beam(x))
    if z <= zk:
        return 0.0
    t = min((z - zk) / (zd - zk), 1.0)
    return b * (1 - (1 - t) ** SECTION_N) ** (1 / SECTION_N)

def naca(t, c=1.0, n=80):
    """Closed symmetric NACA 00xx outline, LE at 0, TE at c. Returns (x, y) CCW."""
    beta = np.linspace(0, np.pi, n)
    xc = (1 - np.cos(beta)) / 2
    yt = 5 * t * (0.2969 * np.sqrt(xc) - 0.1260 * xc - 0.3516 * xc**2 + 0.2843 * xc**3 - 0.1036 * xc**4)
    xs = np.concatenate([xc[::-1], xc[1:]]) * c
    ys = np.concatenate([yt[::-1], -yt[1:]]) * c
    return xs, ys

# ---- appendages -------------------------------------------------------
FIN = dict(root_chord=170, tip_chord=150, root_le_x=657, tip_le_x=670, root_z=0, tip_z=-430, t=0.12)
# Rev C2 (11 Nov 2026): solid hardwood core, 6 x 6 oz glass and a carbon strip each side, and a tenon into the keel box.
# The XPS-cored fin with 3 x 6 oz was about 3 times the static knockdown load: docs/Keel_Structure_Loads.md
FIN_BUILD = dict(core="hardwood", plies=6, carbon_w=60, carbon_t=1.5, carbon_x0=25, rods_x=(50, 105), tenon_h=60, tenon_x1=772)
KEELBOX = dict(x0=650, x1=772, w=60, h=60, plate_t=10)     # socket for the fin tenon; G10 plate 122 x 60 x 10 on top takes the rod nuts
FLOORS = ((650.0, 80.0), (800.0, 32.0))                    # (x, top z): 9 mm marine-ply floors glassed across the hull at the keel box
BULB = dict(length=320, dia=72, nose_x=579, axis_z=-430 - 6, max_at=0.40)   # Rev C: D72 (was D68), lead ~9.2 kg
RUDDER = dict(stock_x=1400, chord=120, stock_from_le=22, top_z=72, bot_z=-158, t=0.12, stock_d=12, trunk_top_z=175)   # Rev C: top at the hull surface 100 mm off centre
RUDDER_Y = (-100.0, 100.0)   # Rev C: twin rudders, each on its own stock, trunk and servo, 100 mm either side of the centreline
LEAD_DENSITY = 11.34e-6  # kg/mm^3

# ---- rig ----------------------------------------------------------------
MAST_X = 600.0
SPAR_OD = 30.0          # Rev C: 30 x 26 carbon (was 25 x 22)
SPAR_ID = 22.0          # Rev C3: 30 x 22 (was 30 x 26): 1.6 times the bending strength, same bearings and printed bores
SPAR_BOT_Z = 105.0      # Rev C3: spar reaches down to z 105 (was 150) for the wider bearing spacing
BEARING_SPACING = 130.0  # Rev C3: bearing centres 130 apart in a longer housing P07 (was 78)
WING = dict(chord=375, span=800, pivot_from_le=82, root_z=300, t=0.15)   # Rev C5: was 300 x 1000, pivot 66. Same area; about half the wing-slap load (docs/Wing_Shape_Study.md)
WING_TOP_Z = WING['root_z'] + WING['span']
MAST_TUBE = dict(od=60.3, id=52.5, top_z=250)          # 2 in. sch 40 PVC, bonded hull-to-deck
BEARING = dict(id=30, od=42, w=7, name="6806 acetal (Delrin-type) ball bearing, glass balls")   # Rev C4: was 6806-2RS stainless; corrosion-proof, floats on an O-ring, with catcher lands in P07 for wave loads
CATCHER = dict(bore=30.6, length=20)   # Rev C4: plain lands in P07 beside each bearing; the spar touches them only above about 150 N
BEARING_OLD = dict(id=30, od=42, w=7, name="6806-2RS stainless")   # Rev C (was 6805, 25 x 37 x 7)
BOOM = dict(od=16.0, z=278, length=600)                # spar axis to tail pivot. Rev E1 (14 Nov 2026): 16 x 14 carbon tube, was 12 x 10 at z 276 (docs/Fatigue_Review.md); axis 2 mm higher in the bigger sockets
TAIL = dict(chord=120, span=200, pivot_from_le=24, bot_z=300, t=0.12, pivot_d=6)
# Rev B: counterweight pod on a 12 mm carbon arm, pod axis 300 forward of the spar axis, at boom height
CWARM = dict(reach=300, tube_len=244, od=12.0, z=276, pod_od=64, pod_h=74, pod_bot_z=264, lead_kg=0.8)   # unchanged in Rev C: the heavier spar sits on the pivot axis

# ---- deck & stern -------------------------------------------------------
HATCH = dict(x0=330, x1=530, w=220, lid_margin=30)
SOLAR = [dict(x0=650, x1=1070, w=280), dict(x0=1080, x1=1480, w=280)]
# Rev E3: stock 10 W ETFE panel (PV Logic STPVF010, 380 x 250 x 4) centred in each bay; 20 W in all
SOLAR_PANEL = dict(l=380, w=250, t=4, watts=10, model="PV Logic STPVF010 10 W Flexi")
STUB = dict(x=1530, od=20.0, bot_z=150, top_z=650)
# Rev C additions on the stub: YB3 backup tracker platform (P19) and all-round white light (P20)
YB3 = dict(x=180.0, plate_l=170, plate_w=100, box=(150, 86, 32), kg=0.33, well=(176, 106, 38))   # Rev C3: in a well in the foredeck, centred at x 180, top flush with the deck so the tail boom (underside z 270) swings clear. Was on the stern post at z 480
POST_TUBE = "20 x 2 pultruded fibreglass tube"   # Rev C3 (was 20 x 1.5 aluminium): bends instead of kinking
CW_ARM = "12 mm solid pultruded fibreglass rod"  # Rev C3 (was 12 x 10 carbon tube): takes about six times the shock energy   # YB3 size approximate: confirm on the unit
NAVLIGHT = dict(z=600, reach=45, puck_d=30)
VANE_Z = 650
ANT_Z = 560

# ---- interior -----------------------------------------------------------
BATTERY = dict(x0=780, x1=960, w=80, h=170)
# Rev C: battery in its own sealed box (laminated foam/glass, O-ring lid like the hatch)
BATTBOX = dict(x0=774, x1=966, w=96, z0=34, z1=213, wall=4)   # removable; comes out through the hatch
# Rev C: watertight subdivision and foam fill
BULKHEADS = (300.0, 1260.0)          # glassed-in 10 mm foam bulkheads (templates T17, T18)
FOAM_DENSITY = 28e-9                 # kg/mm^3, extruded polystyrene (XPS) blocks
FREE_FLOOD_L = 3.0                   # target: floodable volume left in the dry bay after the fitted blocks
EBOX = dict(x0=980, x1=1220, w=160, h=90, z0=118)   # Rev C1 (11 Nov 2026): box raised on a shelf, bottom at z 118 (was 60), above the flood level
SUMP = dict(x0=560, x1=770, top_z=45)                # Rev C1: the only open space in the dry bay, at its low point; leak probe here
# Rev D (12 Nov 2026): limp-home controller, servo switchover pod, RockBLOCK Plus in the hatch lid (docs/Limp_Home_Spec.md)
LHC = dict(x0=302, x1=332, w=96, z0=150, z1=216)      # P21 on the aft face of bulkhead x 300, beside the hatch opening (x 330-530)
MUXPOD = dict(x0=1236, x1=1258, y=-60, w=50, z0=150, z1=190)   # P22 on the forward face of bulkhead x 1260, starboard
RBPLUS = dict(x=430.0, dia=137, h=40, bowl_od=146, flange_od=166, depth=38)   # P23 in the hatch lid; puck top 2 proud of the flange
# Rev F (27 Nov 2026): RockBLOCK Plus 9704 (Iridium IMT, messages to 100 KB) replaces the RockBLOCK Plus (SBD) in the
# same bowl P23: the same 137 x 40 puck. Camera pod on the stern post: clamp P28 at z 472-522, housing P29 aft of the
# post, its axis horizontal at z 497, looking aft (corrected 22 Dec 2026: the source had it forward, facing the wing); the
# camera board sits on a 10 deg wedge so it looks 10 deg down. The printed parts are unchanged: P28 goes on turned 180 deg.
CAMERA = dict(z0=472.0, collar_h=50, plate_x=34, axis_dz=25, housing_od=46, housing_len=62, bore=38, window_d=40, window_t=3,
              hood=12, tilt_deg=10, board="Seeed XIAO ESP32S3 Sense (OV3660, microSD)", modem="RockBLOCK Plus 9704")
LIMP_RUDDER_Y = -100.0                               # the starboard rudder (y to port) is the one the limp-home controller can drive
# Rev E (13 Nov 2026): leaks, servos and weed (docs/Design_RevE.md, docs/Reliability_Review.md)
PUMP = dict(x=600, y=52, d=28, z0=30, z1=100, kg=0.1)    # diaphragm pump upright on spacer P24 against the port side of the mast tube, above the sump; self-priming
PUMP_PICKUP = (750.0, 40.0, 16.0)                    # strainer at the sump's low point, port side of the keel box (the centreline there is the keel box)
PUMP_OUTLET = dict(x=548.0, y=-75.0, loop_z=226)     # hose loops up under the deck, check valve, through-deck fitting aft of the hatch, starboard
VENTS = ((355.0, 85.0), (1100.0, 0.0))               # membrane vents: hatch lid (x, y; a lid corner, clear of the P23 flange) and electronics-box lid
TEST_VALVE = (505.0, -85.0)                          # Schrader valve in the hatch lid for the pressure-decay test (opposite corner)
BME = (360.0, 60.0, 200.0)                           # humidity/pressure sensor on the aft face of bulkhead x 300, port
SER = dict(l=66.0, w=34.0, h=72.0, kg=0.24)          # Blue Trail SER-2000 envelope: ESTIMATE, confirm on the unit before printing P12
SERVO_POCKET = dict(x0=1280, x1=1380, half_w=28)     # aft-foam pocket per rudder (was 1290-1370 x 44)
DETENT = dict(angle_deg=8.0, magnet_d=6.0, magnet_t=3.0)   # tail detent: magnets in P25 on P09, steel striker in the P10 root
FAIRING = dict(fin_le_z=-250.0, nose_x=595.0, nose_z=-418.0)   # W1: ramp from the fin leading edge at z -250 to the top of the bulb nose

def hull_z_at(x, y):
    """Height of the outside hull surface at station x, distance y off the centreline (bottom half)."""
    zk, zd = float(keel_z(x)), float(deck_z(x))
    zz = np.linspace(zk, zd, 400)
    yy = np.array([half_beam_at(x, z) for z in zz])
    return float(np.interp(abs(y), yy, zz))

def inner_volume(x0, x1, skin=11.0, nx=120, nz=80):
    """Volume (litres) inside the hull skin between stations x0 and x1, up to the underside of the deck."""
    xs = np.linspace(x0, x1, nx); A = []
    for x in xs:
        zk, zd = float(keel_z(x)) + skin, float(deck_z(x)) - skin
        if zd <= zk: A.append(0.0); continue
        zz = np.linspace(zk, zd, nz)
        yy = np.array([max(half_beam_at(x, z) - skin, 0.0) for z in zz])
        A.append(2 * np.trapezoid(yy, zz))
    return float(np.trapezoid(A, xs)) / 1e6

def bulb_radius(xl):
    """Radius along bulb from nose (xl in 0..length)."""
    Lb, R, m = BULB['length'], BULB['dia'] / 2, BULB['max_at']
    u = np.clip(np.asarray(xl, float) / Lb, 0, 1)
    fwd = R * np.sqrt(np.clip(1 - ((m - u) / m) ** 2, 0, 1))
    aft = R * np.clip(1 - ((u - m) / (1 - m)) ** 2, 0, 1) ** 0.75
    return np.where(u <= m, fwd, aft)

def bulb_mass():
    xl = np.linspace(0, BULB['length'], 2001)
    r = bulb_radius(xl)
    vol = np.trapezoid(np.pi * r**2, xl)
    return vol, vol * LEAD_DENSITY

def displacement_to(z_wl, nx=301, nz=200):
    xs = np.linspace(0, L, nx)
    area = []
    for x in xs:
        zk = float(keel_z(x))
        if z_wl <= zk:
            area.append(0.0); continue
        zz = np.linspace(zk, z_wl, nz)
        yy = np.array([half_beam_at(x, z) for z in zz])
        area.append(2 * np.trapezoid(yy, zz))
    return np.trapezoid(area, xs)  # mm^3

if __name__ == "__main__":
    v, m = bulb_mass()
    print(f"bulb volume {v/1e3:.0f} cm3, lead mass {m:.2f} kg")
    for zw in (70, 80, 90, 100):
        print(zw, f"{displacement_to(zw)/1e6:.1f} kg")
