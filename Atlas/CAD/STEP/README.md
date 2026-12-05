# Atlas STEP parts

Everything that makes up the airframe, exported as STEP (AP203) so it opens in Fusion 360,
Onshape, SolidWorks or FreeCAD. Millimetres. X runs nose to tail, Y to the right wing, Z up,
and the fuselage sits on z = 0.

## Structure

| File | Part | Size |
| :--- | :--- | :--- |
| `Atlas-Wing.step` | Wing, both halves | 1430 span, 142.0 root chord, 59.6 tip, NACA 25011 lofted root to tip, no sweep |
| `Atlas-Stab.step` | Horizontal stabiliser, both halves | 574 span, 142.9 root, 29.1 tip |
| `Atlas-Fin.step` | Fin | 143 tall, 264 root chord, 126 tip, straight leading edge, vertical trailing edge |
| `Atlas-Fuselage.step` | Fuselage box | 1080 long, 100 wide, 108 tall, tapered to 60 x 70 over the last 200 mm |
| `Atlas-Assembly.step` | The whole aircraft | 1211 x 1430 x 267, every part already at its station |

## Wing ribs, fittings

| File | Part | Size | Make it from | Replaces |
| :--- | :--- | :--- | :--- | :--- |
| `Wing-Rib-Root.step` | Rib, station 0 | 142.0 mm chord, 5 mm deep | 5 mm foamboard | cutting template |
| `Wing-Rib-Mid-121.step` | Rib, station 179 | 121.4 mm chord, 5 mm deep | 5 mm foamboard | cutting template |
| `Wing-Rib-Mid-101.step` | Rib, station 358 | 100.8 mm chord, 5 mm deep | 5 mm foamboard | cutting template |
| `Wing-Rib-Mid-80.step` | Rib, station 536 | 80.2 mm chord, 5 mm deep | 5 mm foamboard | cutting template |
| `Wing-Rib-Tip.step` | Rib, station 715 | 59.6 mm chord, 5 mm deep | 5 mm foamboard | cutting template |
| `Control-Horn.step` | Control horn | 24 x 12 x 2.5 mm, 2 x 2.2 mm + 1 x 1.6 mm holes | 2.5 mm ply or PETG | $15.65 horn set |
| `Motor-Mount.step` | Firewall motor mount | 40 x 40 x 3 mm, 4 x 3.2 mm on 16 x 19 mm, 12 mm bore | 3 mm ply or PETG | motor X-mount |
| `Landing-Gear-Bracket.step` | Gear leg bracket | 40 x 20 x 6 mm, 2 x 3.2 mm mount holes + 3.2 mm wire bore | ply or PETG | $49.74 retract set |

The wing, stabiliser and fin are real aerofoil solids, not plates: the rib outline is the NACA
25011 section from `../Airfoils/Atlas-Airfoil-v1.0.dat`, lofted from root chord to tip chord,
so the files carry the actual taper. The ribs are the same outline extruded one board
thickness. The horn and gear bracket are plain plates with clearance holes: a 3 mm wire leg
drops into the bracket bore and is held with a wheel collar.

## Two things this file assumes

The geometry sheet gives the wing, the tail and the fuselage length, but not the fuselage
section or the fin section. So the fuselage is drawn as a 100 x 108 mm box - 108 + 143 of fin
is the 251 mm overall height the sheet records - and the fin uses a symmetric NACA 0011
section with a vertical trailing edge, which is what the plans show. If you settle on a
different box section, change `FUSE_W` / `FUSE_H` in `generate_airframe.py` and rebuild.

**Regenerate:** `python generate_airframe.py` for the airframe, `python generate_parts.py`
for the ribs and fittings (both need `pip install gmsh`).
