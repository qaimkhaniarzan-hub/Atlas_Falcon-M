"""
Generate the STEP parts for Atlas that are cheaper to make than to buy.

Parts come out in millimetres, origin at the part's own reference corner/leading
edge.  Re-run with:  python generate_parts.py
Requires: gmsh (pip install gmsh)
"""
import os
import gmsh

HERE = os.path.dirname(os.path.abspath(__file__))
AIRFOIL = os.path.join(HERE, "..", "Airfoils", "Atlas-Airfoil-v1.0.dat")
FOAM = 5.0  # mm, Roco foamboard thickness


def airfoil_points(path):
    pts = []
    with open(path) as f:
        f.readline()  # "NACA 25011 ..." header
        for line in f:
            v = line.split()
            if len(v) >= 2:
                try:
                    pts.append((float(v[0]), float(v[1])))
                except ValueError:
                    pass
    if pts[0] != pts[-1]:
        pts.append(pts[0])
    return pts


def new_model(name):
    gmsh.model.add(name)
    return gmsh.model.occ


def rib(occ, chord, depth, name):
    """Rib: airfoil section in XY, extruded along Z by the board thickness."""
    pts = airfoil_points(AIRFOIL)[:-1]           # drop duplicate trailing-edge point
    tags = [occ.addPoint(x * chord, y * chord, 0.0) for x, y in pts]
    le = min(range(len(pts)), key=lambda i: pts[i][0])
    upper = occ.addSpline(tags[:le + 1])          # trailing edge -> leading edge
    lower = occ.addSpline(tags[le:] + [tags[0]])  # leading edge -> trailing edge
    loop = occ.addCurveLoop([upper, lower])
    face = occ.addPlaneSurface([loop])
    out = occ.extrude([(2, face)], 0.0, 0.0, depth)
    vol = [t for d, t in out if d == 3][0]
    print("  %s: chord %.1f mm, board %.1f mm" % (name, chord, depth))
    return vol


def plate_with_holes(occ, sx, sy, sz, holes, name):
    """Rectangular plate, origin at a corner, holes = (x, y, dia) cut through Z."""
    box = occ.addBox(0.0, 0.0, 0.0, sx, sy, sz)
    tools = []
    for (hx, hy, dia) in holes:
        tools.append(occ.addCylinder(hx, hy, -1.0, 0.0, 0.0, 1.0, dia / 2.0))
    if tools:
        occ.cut([(3, box)], [(3, t) for t in tools])
    print("  %s: %.0f x %.0f x %.1f mm, %d holes" % (name, sx, sy, sz, len(holes)))
    return box


def bracket(occ, sx, sy, sz, holes_z, wire, name):
    """Block with holes through Z plus one hole through Y for a 3 mm gear leg."""
    box = occ.addBox(0.0, 0.0, 0.0, sx, sy, sz)
    tools = [occ.addCylinder(hx, hy, -1.0, 0.0, 0.0, 1.0, d / 2.0) for (hx, hy, d) in holes_z]
    wx, wz, wy0, wy1, dia = wire
    tools.append(occ.addCylinder(wx, wy0, wz, 0.0, wy1 - wy0, 0.0, dia / 2.0))
    occ.cut([(3, box)], [(3, t) for t in tools])
    print("  %s: %.0f x %.0f x %.1f mm, %d holes + wire bore %.1f mm"
          % (name, sx, sy, sz, len(holes_z), dia))
    return box


def finish(path):
    gmsh.model.occ.synchronize()
    gmsh.write(path)
    vols = gmsh.model.getEntities(3)
    print("    -> %s (%d solid%s)" % (os.path.basename(path), len(vols), "" if len(vols) == 1 else "s"))
    gmsh.model.remove()


if __name__ == "__main__":
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)

    print("wing ribs")
    for label, chord in (("Root", 142.0), ("Mid-121", 121.4), ("Mid-101", 100.8),
                         ("Mid-80", 80.2), ("Tip", 59.6)):
        occ = new_model("rib_" + label)
        rib(occ, chord, FOAM, "Wing-Rib-" + label)
        finish(os.path.join(HERE, "Wing-Rib-%s.step" % label))

    print("fittings")
    occ = new_model("horn")
    plate_with_holes(occ, 24.0, 12.0, 2.5,
                     [(4.0, 6.0, 2.2), (20.0, 6.0, 2.2), (12.0, 10.0, 1.6)],
                     "Control-Horn")
    finish(os.path.join(HERE, "Control-Horn.step"))

    occ = new_model("mount")
    plate_with_holes(occ, 40.0, 40.0, 3.0,
                     [(12.0, 10.5, 3.2), (28.0, 10.5, 3.2),
                      (12.0, 29.5, 3.2), (28.0, 29.5, 3.2),
                      (20.0, 20.0, 12.0)],
                     "Motor-Mount")
    finish(os.path.join(HERE, "Motor-Mount.step"))

    occ = new_model("gear")
    bracket(occ, 40.0, 20.0, 6.0, [(8.0, 10.0, 3.2), (32.0, 10.0, 3.2)],
            (20.0, 3.0, -2.0, 22.0, 3.2), "Landing-Gear-Bracket")
    finish(os.path.join(HERE, "Landing-Gear-Bracket.step"))

    gmsh.finalize()
    print("done")
