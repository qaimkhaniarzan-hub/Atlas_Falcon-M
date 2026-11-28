# Atlas STEP parts

Parametric parts for Atlas, exported as STEP (AP203) so they open in Fusion 360, Onshape,
SolidWorks or FreeCAD. Millimetres, origin at each part's own corner / leading edge.

| File | Part | Size | Make it from | Replaces |
| :--- | :--- | :--- | :--- | :--- |
| `Wing-Rib-Root.step` | Wing rib, root station | 142 mm chord, 5 mm deep | 5 mm foamboard | cutting template |
| `Wing-Rib-Tip.step` | Wing rib, tip station | 59.6 mm chord, 5 mm deep | 5 mm foamboard | cutting template |
| `Control-Horn.step` | Control horn | 24 x 12 x 2.5 mm, 2 x 2.2 mm + 1 x 1.6 mm holes | 2.5 mm ply or PETG | $15.65 horn set |
| `Motor-Mount.step` | Firewall motor mount | 40 x 40 x 3 mm, 4 x 3.2 mm on 16 x 19 mm, 12 mm bore | 3 mm ply or PETG | motor X-mount |
| `Landing-Gear-Bracket.step` | Gear leg bracket | 40 x 20 x 6 mm, 2 x 3.2 mm mount holes + 3.2 mm wire bore | ply or PETG | $49.74 retract set |

The ribs are the airfoil section (NACA 25011, from `../Airfoils/Atlas-Airfoil-v1.0.dat`)
extruded by one board thickness, so the outline is what gets cut and the extrusion is just
the board. The horn and gear bracket are plain plates with clearance holes: a 3 mm wire leg
drops into the bracket bore and is held with a wheel collar.

**Regenerate:** `python generate_parts.py` (needs `pip install gmsh`).

**Not in here yet:** the lofted wing, fuselage and nacelle solids. The Blender blockout in
`../Source files/` is a visual reference only - the airframe will be rebuilt in Fusion 360
and exported from there, because Blender has no real constraints or dimensions.
