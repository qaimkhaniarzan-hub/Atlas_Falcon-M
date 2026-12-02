"""Generate 1:1 A4 cutting templates for Atlas (wing, stabiliser, fin, ribs).

Run:  python generate_plans.py
Out:  Atlas-Plans-1to1.pdf

Dimensions in millimetres, from Calculations/Geometry (Atlas-Geometry_V1.4) or
measured from CAD/Source files/Atlas.glb. Print at 100% - never "fit to page".
"""
import math
import os

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

HERE = os.path.dirname(os.path.abspath(__file__))
AIRFOIL = os.path.join(HERE, "..", "CAD", "Airfoils", "Atlas-Airfoil-v1.0.dat")
OUT = os.path.join(HERE, "Atlas-Plans-1to1.pdf")

WING_SPAN, WING_ROOT, WING_TIP = 1430.0, 142.0, 59.6
STAB_SPAN, STAB_ROOT, STAB_TIP = 574.0, 142.9, 29.1
FIN_H, FIN_ROOT, FIN_TIP = 143.0, 264.0, 126.0
WING_HALF, STAB_HALF = WING_SPAN / 2.0, STAB_SPAN / 2.0

MARGIN = 12.0
HEAD, FOOT = 15.0, 20.0                       # title strip on top, scale bar at bottom
TILE_W, TILE_H = 186.0, 273.0
CW, CH = TILE_W, TILE_H - HEAD - FOOT         # 186 x 238 mm of usable drawing
MIN_OVERLAP = 8.0
PAD_X, PAD_Y = 0.0, 10.0

CUT, THIN = 0.9, 0.4
DASH = (2.0, 2.0)


def load_airfoil():
    pts = []
    with open(AIRFOIL, "r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            bits = line.split()
            if len(bits) < 2:
                continue
            try:
                x, y = float(bits[0]), float(bits[1])
            except ValueError:
                continue
            pts.append((x, y))
    xmax = max(p[0] for p in pts)
    return [(x / xmax, y / xmax) for x, y in pts]


class Sheet:
    def __init__(self, path):
        self.c = canvas.Canvas(path, pagesize=A4)
        self.page = 0
        self.ox = self.oy = 0.0
        self.dx = self.dy = 0.0

    def X(self, x):
        return (MARGIN + x + self.dx - self.ox) * mm

    def Y(self, y):
        return (MARGIN + FOOT + y + self.dy - self.oy) * mm

    def begin(self, ox, oy, dx=0.0, dy=0.0):
        self.ox, self.oy, self.dx, self.dy = ox, oy, dx, dy
        self.c.saveState()
        p = self.c.beginPath()
        p.rect(MARGIN * mm, (MARGIN + FOOT) * mm, CW * mm, CH * mm)
        self.c.clipPath(p, stroke=0, fill=0)

    def end(self):
        self.c.restoreState()

    def line(self, x1, y1, x2, y2, width=CUT, dash=None):
        c = self.c
        c.setLineWidth(width * mm)
        if dash:
            c.setDash(dash[0] * mm, dash[1] * mm)
        else:
            c.setDash()
        c.line(self.X(x1), self.Y(y1), self.X(x2), self.Y(y2))

    def poly(self, pts):
        c = self.c
        c.setLineWidth(CUT * mm)
        c.setDash()
        p = c.beginPath()
        p.moveTo(self.X(pts[0][0]), self.Y(pts[0][1]))
        for x, y in pts[1:]:
            p.lineTo(self.X(x), self.Y(y))
        p.close()
        c.drawPath(p, stroke=1, fill=0)

    def label(self, x, y, text, size=5.0):
        c = self.c
        c.setFont("Helvetica", size)
        c.drawString(self.X(x), self.Y(y), text)


def tiles_for(w, h):
    step_x, step_y = CW - MIN_OVERLAP, CH - MIN_OVERLAP
    cols = max(1, 1 + math.ceil(max(0.0, w + 2 * PAD_X - CW) / step_x))
    rows = max(1, 1 + math.ceil(max(0.0, h + 2 * PAD_Y - CH) / step_y))
    return cols, rows


def furniture(s, title, note, idx, n_tiles, n_pages):
    c = s.c
    c.setLineWidth(0.3 * mm)
    c.setStrokeGray(0.65)
    c.rect(MARGIN * mm, MARGIN * mm, TILE_W * mm, TILE_H * mm, stroke=1, fill=0)
    c.line(MARGIN * mm, (MARGIN + TILE_H - HEAD) * mm,
           (MARGIN + TILE_W) * mm, (MARGIN + TILE_H - HEAD) * mm)
    c.line(MARGIN * mm, (MARGIN + FOOT) * mm,
           (MARGIN + TILE_W) * mm, (MARGIN + FOOT) * mm)
    c.setStrokeGray(0)
    c.setFillGray(0)
    c.setFont("Helvetica-Bold", 9)
    c.drawString((MARGIN + 2) * mm, (MARGIN + TILE_H - 7) * mm, "ATLAS - " + title)
    c.setFont("Helvetica", 6)
    c.drawString((MARGIN + 2) * mm, (MARGIN + TILE_H - 11.5) * mm,
                 "tile %d/%d   window origin x=%.0f y=%.0f mm   page %d/%d   scale 1:1, A4, 100%%"
                 % (idx, n_tiles, s.ox, s.oy, s.page, n_pages))
    c.setFont("Helvetica", 6)
    c.drawString((MARGIN + 2) * mm, (MARGIN + FOOT - 5) * mm, note)
    # 100 mm calibration bar (page frame, outside the clipped drawing area)
    bx, by = MARGIN + 3, MARGIN + 5
    c.setLineWidth(0.5 * mm)
    c.line(bx * mm, by * mm, (bx + 100) * mm, by * mm)
    for i in range(11):
        h = 2.6 if i % 5 else 4.0
        c.line((bx + i * 10) * mm, by * mm, (bx + i * 10) * mm, (by + h) * mm)
    c.setFont("Helvetica", 5.5)
    c.drawString((bx + 104) * mm, by * mm, "100 mm - measure this first")


def grid(s):
    c = s.c
    step = 50.0
    x = math.ceil((s.ox - PAD_X - 5) / step) * step
    while x <= s.ox + CW:
        c.setLineWidth(0.1 * mm)
        c.setStrokeGray(0.82)
        c.line(s.X(x), (MARGIN + FOOT) * mm, s.X(x), (MARGIN + FOOT + CH) * mm)
        c.setFillGray(0.5)
        c.setFont("Helvetica", 4.2)
        c.drawString(s.X(x) + 0.7 * mm, (MARGIN + FOOT + 0.8) * mm, "%d" % x)
        x += step
    y = math.ceil((s.oy - PAD_Y - 5) / step) * step
    while y <= s.oy + CH:
        c.setLineWidth(0.1 * mm)
        c.setStrokeGray(0.82)
        c.line(MARGIN * mm, s.Y(y), (MARGIN + CW) * mm, s.Y(y))
        c.setFillGray(0.5)
        c.setFont("Helvetica", 4.2)
        c.drawString((MARGIN + 1.0) * mm, s.Y(y) + 0.6 * mm, "%d" % y)
        y += step
    c.setStrokeGray(0)
    c.setFillGray(0)


def planform(s, half, root, tip, stations, cert=""):
    """x = span from the root, y = chord from the leading edge."""
    def chord(x):
        return root + (tip - root) * (x / half)

    s.poly([(0, 0), (half, 0), (half, tip), (0, root)])

    # spar at 25% chord
    s.line(0, 0.25 * root, half, 0.25 * tip, THIN, DASH)
    s.label(6, 0.25 * root * 0.5, "spar 25%", 4.6)

    for x in stations:
        c = chord(x)
        s.line(x, 0, x, c, THIN, DASH)
        s.label(x + 1.2, c + 2.0, "%d" % round(x), 4.6)

    s.label(3, -5.0, "root chord %.1f" % root, 5.0)
    s.label(half - 4, tip + 3.0, "tip %.1f" % tip, 5.0)
    if cert:
        s.label(3, root + 5, cert, 5.0)


def emit(s, title, note, w, h, drawfn, n_pages):
    cols, rows = tiles_for(w, h)
    n_tiles = cols * rows
    span_x = (w + 2 * PAD_X) - CW
    span_y = (h + 2 * PAD_Y) - CH
    px = span_x / (cols - 1) if cols > 1 else 0.0
    py = span_y / (rows - 1) if rows > 1 else 0.0
    idx = 0
    for r in range(rows):
        for col in range(cols):
            idx += 1
            s.page += 1
            ox = max(0.0, min(col * px, span_x)) if cols > 1 else 0.0
            oy = max(0.0, min(r * py, span_y)) if rows > 1 else 0.0
            s.ox, s.oy = ox, oy
            furniture(s, title, note, idx, n_tiles, n_pages)
            s.begin(ox, oy, PAD_X, PAD_Y)
            grid(s)
            drawfn(s)
            s.end()
            s.c.showPage()


def instructions(s, n_pages):
    s.page += 1
    c = s.c
    y = 283.0
    lines = [
        ("Helvetica-Bold", 17, "ATLAS - 1:1 PLANS"),
        ("Helvetica", 9, "foamboard templates: wing, horizontal stabiliser, fin, wing ribs"),
        ("", 8, ""),
        ("Helvetica-Bold", 10.5, "1. Print"),
        ("Helvetica", 8.8, "A4 portrait, scale 100% ('actual size'). Turn 'fit to page' OFF."),
        ("Helvetica", 8.8, "Measure the 100 mm bar at the bottom of every page before you cut."),
        ("Helvetica", 8.8, "If it is not 100.0 mm, the printer scaled the page - fix that first."),
        ("", 8, ""),
        ("Helvetica-Bold", 10.5, "2. Assemble"),
        ("Helvetica", 8.8, "Tiles of one part overlap by about 10 mm and share a 50 mm grid in mm."),
        ("Helvetica", 8.8, "Match the grid lines and the small numbers, tape, then cut the solid line."),
        ("Helvetica", 8.8, "Solid = cut.  Dashed = spar line, rib station or fold - not a cut."),
        ("", 8, ""),
        ("Helvetica-Bold", 10.5, "3. Parts on the pages"),
        ("Helvetica", 8.8, "Wing half: 715 mm, root 142, tip 59.6, leading edge straight (no sweep)."),
        ("Helvetica", 8.8, "Print it twice and flip one set over for the other wing half."),
        ("Helvetica", 8.8, "Stab half: 287 mm, root 142.9, tip 29.1. Same trick for the second half."),
        ("Helvetica", 8.8, "Fin: 143 mm tall, root 264, tip 126."),
        ("Helvetica", 8.8, "Ribs: NACA 25011 at five stations, one of each, two sets for both wings."),
        ("Helvetica", 8.8, "Wheels: 60 mm foam discs, six of them, glued two per wheel on a 3 mm wire axle."),
        ("", 8, ""),
        ("Helvetica-Bold", 10.5, "4. Stations from the nose (mm)"),
        ("Helvetica", 8.8, "nose 0   |   wing LE 346   |   wing TE 488   |   main wheels 550-620"),
        ("Helvetica", 8.8, "tail LE 947   |   fuselage length 1076"),
        ("", 8, ""),
        ("Helvetica-Bold", 10.5, "5. Read before cutting the tail"),
        ("Helvetica", 8.8, "The stabiliser is a 40% scaled copy of the wing: 0.049 m2 on a 0.60 m arm."),
        ("Helvetica", 8.8, "Tail volume 1.92 against roughly 0.6-0.8 for a model this size, so Atlas"),
        ("Helvetica", 8.8, "would be very nose heavy. Either halve the stab chord (root 70, tip 35) in"),
        ("Helvetica", 8.8, "this script and rerun, or accept it and plan the battery behind the wing."),
        ("", 8, ""),
        ("Helvetica-Bold", 10.5, "6. Not on these pages"),
        ("Helvetica", 8.8, "Fuselage: the guide folds a foamboard box, but its width and height are not"),
        ("Helvetica", 8.8, "defined in the geometry sheet, so there is nothing honest to print yet."),
        ("", 8, ""),
        ("Helvetica-Bold", 10.5, "Regenerate"),
        ("Helvetica", 8.8, "python generate_plans.py      (pip install reportlab)"),
    ]
    for font, size, text in lines:
        y -= size * 0.52 + 0.9
        c.setFont(font or "Helvetica", size)
        c.drawString(18 * mm, y * mm, text)
    c.setLineWidth(0.3 * mm)
    c.rect(MARGIN * mm, MARGIN * mm, TILE_W * mm, TILE_H * mm, stroke=1, fill=0)
    c.setFont("Helvetica", 6)
    c.drawString((MARGIN + 2) * mm, (MARGIN + 5) * mm,
                 "Atlas 1:1 plans - %d pages - generated by generate_plans.py" % n_pages)
    s.c.showPage()


def main():
    af = load_airfoil()
    s = Sheet(OUT)
    ribs = [WING_HALF * f for f in (0.0, 0.25, 0.5, 0.75, 1.0)]

    parts = [
        ("WING HALF", "715 mm half span, root 142, tip 59.6 - print twice, mirror one",
         WING_HALF, WING_ROOT,
         lambda sh: planform(sh, WING_HALF, WING_ROOT, WING_TIP, ribs, "wing half - 715 mm")),
        ("HORIZONTAL STAB", "287 mm half span, root 142.9, tip 29.1 - print twice, mirror one",
         STAB_HALF, STAB_ROOT,
         lambda sh: planform(sh, STAB_HALF, STAB_ROOT, STAB_TIP, [0.0, STAB_HALF],
                             "stab half - 287 mm (oversized, see page 1)")),
    ]

    def draw_fin(sh):
        sh.poly([(0, 0), (FIN_ROOT, 0), (FIN_TIP, FIN_H), (0, FIN_H)])
        sh.line(0, 0.3 * FIN_ROOT, FIN_H, 0.3 * FIN_TIP, THIN, DASH)
        sh.label(FIN_TIP * 0.45, FIN_H + 4.0, "tip chord 126", 5.0)
        sh.label(3, -5.0, "root chord 264  -  fin 143 mm tall, trailing edge vertical", 5.0)

    parts.append(("FIN", "143 mm tall, root 264, tip 126 - one off",
                  FIN_ROOT, FIN_H, draw_fin))

    n_pages = 3   # instructions + wheels
    for _, _, w, h, _ in parts:
        cols, rows = tiles_for(w, h)
        n_pages += cols * rows

    for title, note, w, h, _ in parts:
        print("%-16s w=%.1f h=%.1f tiles=%s" % (title, w, h, tiles_for(w, h)))
    instructions(s, n_pages)

    for title, note, w, h, drawfn in parts:
        emit(s, title, note, w, h, drawfn, n_pages)

    # ribs
    s.page += 1
    s.ox = s.oy = 0.0
    furniture(s, "WING RIBS", "NACA 25011 - one of each, two sets for both wings", 1, 1, n_pages)
    s.begin(0, 0)
    heights = []
    for x in ribs:
        c_ = WING_ROOT + (WING_TIP - WING_ROOT) * (x / WING_HALF)
        ys_ = [py_ * c_ for _, py_ in af]
        heights.append(max(ys_) - min(ys_))
    y0 = max(4.0, (CH - (sum(heights) + 13.0 * len(heights))) / 2.0)
    for x in ribs:
        chord = WING_ROOT + (WING_TIP - WING_ROOT) * (x / WING_HALF)
        ys = [py * chord for _, py in af]
        lo, hi = min(ys), max(ys)
        s.label(3, y0 + hi - lo + 4.0, "rib @ %d from root - chord %.1f mm" % (round(x), chord), 5.0)
        s.poly([(px * chord, py * chord + y0 - lo) for px, py in af])
        y0 += (hi - lo) + 13.0
    s.end()
    s.c.showPage()

    # wheels
    s.page += 1
    s.ox = s.oy = 0.0
    furniture(s, "WHEELS", "60 mm foam discs - six, glued two per wheel", 1, 1, n_pages)
    s.begin(0, 0)
    for row, cy in enumerate((18.0, 108.0)):
        for col, cx in enumerate((30.0, 930.0, 1830.0)):
            cx = 30.0 + col * 62.0
            s.c.circle(s.X(cx), s.Y(cy + 30.0), 30.0 * mm, stroke=1, fill=0)
            s.c.circle(s.X(cx), s.Y(cy + 30.0), 1.6 * mm, stroke=1, fill=0)
            s.line(cx - 5, cy + 30.0, cx + 5, cy + 30.0, THIN)
            s.line(cx, cy + 25.0, cx, cy + 35.0, THIN)
            s.label(cx - 9, cy - 4.0, "layer %d  60 mm" % (row + 1), 5.0)
    s.end()
    s.c.showPage()

    s.c.save()
    print("wrote %s  pages=%d" % (OUT, s.page))


if __name__ == "__main__":
    main()
