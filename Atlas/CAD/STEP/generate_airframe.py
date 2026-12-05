"""
Full-airframe STEP export for Atlas. Millimetres.
X = nose to tail, Y = right wing, Z = up. The fuselage sits on z = 0.

  Wing   1430 span, root 142.0, tip 59.6, no sweep, NACA 25011 lofted root to tip
  Stab    574 span, root 142.9, tip 29.1, mounted on top of the fin (T-tail)
  Fin     143 tall, root 264, tip 126, straight leading edge, vertical trailing
          edge, NACA 0011 symmetric section
  Fuselage 1080 long, 100 wide x 108 tall, tail tapered to 60 x 70 from x = 880

108 + 143 = 251 mm, the overall height recorded in Atlas-Geometry.
Sections come from Atlas/Calculations/Geometry; the fuselage box and the fin
section are the two assumptions this file makes, and both are noted in the README.

Re-run:  python generate_airframe.py        (needs pip install gmsh)
"""
import os
import math
import gmsh

HERE = os.path.dirname(os.path.abspath(__file__))
AIRFOIL = os.path.join(HERE, "..", "Airfoils", "Atlas-Airfoil-v1.0.dat")

WING_SPAN, WING_ROOT, WING_TIP = 1430.0, 142.0, 59.6
STAB_SPAN, STAB_ROOT, STAB_TIP = 574.0, 142.9, 29.1
FIN_H, FIN_ROOT, FIN_TIP = 143.0, 264.0, 126.0
FUSE_L, FUSE_W, FUSE_H = 1080.0, 100.0, 108.0
WING_LE_X, TAIL_LE_X = 346.0, 947.0


def airfoil(path=AIRFOIL):
    pts = []
    with open(path) as f:
        f.readline()
        for line in f:
            v = line.split()
            if len(v) >= 2:
                try:
                    pts.append((float(v[0]), float(v[1])))
                except ValueError:
                    pass
    if pts[0] == pts[-1]:
        pts.pop()
    return pts


def naca00(t=0.11, n=60):
    """Symmetric NACA 00xx, cosine spaced, leading edge back to trailing edge."""
    out = []
    for i in range(n + 1):
        x = 0.5 * (1.0 - math.cos(math.pi * i / n))
        yt = 5 * t * (0.2969 * math.sqrt(x) - 0.126 * x - 0.3516 * x ** 2
                      + 0.2843 * x ** 3 - 0.1015 * x ** 4)
        out.append((x, yt))
    return out


AF = airfoil()
SYM = naca00()


def _wire(occ, coords):
    """Closed spline wire through coords (list of 3-tuples)."""
    tags = [occ.addPoint(*c) for c in coords]
    upper = occ.addSpline(tags[: len(tags) // 2 + 1])
    lower = occ.addSpline(tags[len(tags) // 2:] + [tags[0]])
    return occ.addWire([upper, lower])


def hsection(occ, chord, oy, oz, x_le=0.0):
    """Horizontal surface section: chord along X, thickness up Z, at span Y = oy."""
    coords = [(x_le + cx * chord, oy, oz + cy * chord) for cx, cy in AF]
    return _wire(occ, coords)


def vsection(occ, chord, oz, x_le=0.0):
    """Fin section: chord along X, symmetric thickness in Y, at height Z = oz."""
    coords = []
    for cx, yt in SYM:
        coords.append((x_le + cx * chord, yt * chord, oz))
    for cx, yt in reversed(SYM[1:-1]):
        coords.append((x_le + cx * chord, -yt * chord, oz))
    return _wire(occ, coords)


def loft(occ, w1, w2):
    out = occ.addThruSections([w1, w2], makeSolid=True, makeRuled=True)
    return [t for d, t in out if d == 3]


def rect_wire(occ, x, w, h, z0=0.0):
    pts = [(x, -w / 2, z0), (x, w / 2, z0), (x, w / 2, z0 + h), (x, -w / 2, z0 + h)]
    tags = [occ.addPoint(*p) for p in pts]
    edges = [occ.addLine(tags[i], tags[(i + 1) % 4]) for i in range(4)]
    return occ.addWire(edges)


def make_wing(occ):
    root = hsection(occ, WING_ROOT, 0.0, 0.0, 0.0)
    tip_r = hsection(occ, WING_TIP, WING_SPAN / 2.0, 0.0, 0.0)
    tip_l = hsection(occ, WING_TIP, -WING_SPAN / 2.0, 0.0, 0.0)
    return loft(occ, root, tip_r) + loft(occ, tip_l, root)


def make_stab(occ):
    root = hsection(occ, STAB_ROOT, 0.0, 0.0, 0.0)
    tip_r = hsection(occ, STAB_TIP, STAB_SPAN / 2.0, 0.0, 0.0)
    tip_l = hsection(occ, STAB_TIP, -STAB_SPAN / 2.0, 0.0, 0.0)
    return loft(occ, root, tip_r) + loft(occ, tip_l, root)


def make_fin(occ):
    root = vsection(occ, FIN_ROOT, 0.0, 0.0)
    tip = vsection(occ, FIN_TIP, FIN_H, FIN_ROOT - FIN_TIP)
    return loft(occ, root, tip)


def make_fuselage(occ):
    body = occ.addBox(0.0, -FUSE_W / 2.0, 0.0, 880.0, FUSE_W, FUSE_H)
    w1 = rect_wire(occ, 880.0, FUSE_W, FUSE_H)
    w2 = rect_wire(occ, FUSE_L, 60.0, 70.0)
    tail = loft(occ, w1, w2)[0]
    gmsh.model.occ.synchronize()
    occ.fuse([(3, body)], [(3, tail)], removeObject=True, removeTool=True)
    return [body]


def fresh(name):
    gmsh.model.add(name)
    return gmsh.model.occ


def save(name):
    gmsh.model.occ.synchronize()
    gmsh.write(os.path.join(HERE, name + ".step"))
    bb = gmsh.model.getBoundingBox(-1, -1)
    print("  %-20s %7.1f x %6.1f x %6.1f mm" % (name, bb[3] - bb[0], bb[4] - bb[1], bb[5] - bb[2]))


def part(name, fn):
    occ = fresh(name)
    fn(occ)
    save(name)


def assembly():
    occ = fresh("Atlas-Assembly")
    fus = make_fuselage(occ)
    wing = make_wing(occ)
    stab = make_stab(occ)
    fin = make_fin(occ)
    gmsh.model.occ.synchronize()
    occ.translate([(3, t) for t in wing], WING_LE_X, 0.0, FUSE_H)
    occ.translate([(3, t) for t in fin], TAIL_LE_X, 0.0, FUSE_H)
    occ.translate([(3, t) for t in stab], TAIL_LE_X, 0.0, FUSE_H + FIN_H)
    save("Atlas-Assembly")


if __name__ == "__main__":
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    print("airfoil points %d, fin section %d" % (len(AF), len(SYM) * 2 - 2))
    part("Atlas-Wing", make_wing)
    part("Atlas-Stab", make_stab)
    part("Atlas-Fin", make_fin)
    part("Atlas-Fuselage", make_fuselage)
    assembly()
    gmsh.finalize()