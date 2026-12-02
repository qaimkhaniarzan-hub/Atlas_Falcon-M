# Atlas 1:1 plans

`Atlas-Plans-1to1.pdf` - eleven A4 pages of full-size cutting templates, generated from the
geometry sheet and the CAD model. Print at **100% / actual size**, never "fit to page".

| Pages | Part | Size |
| :--- | :--- | :--- |
| 1 | instructions, stations, calibration bar | - |
| 2-5 | wing half | 715 mm half span, root 142, tip 59.6 |
| 6-7 | horizontal stabiliser half | 287 mm half span, root 142.9, tip 29.1 |
| 8-9 | fin | 143 mm tall, root 264, tip 126 |
| 10 | wing ribs | NACA 25011 at five stations |
| 11 | wheels | six 60 mm discs, two per wheel |

Every page has a **100 mm calibration bar**. Measure it before cutting anything; if it is not
100.0 mm the printer scaled the page and the templates are useless.

Pages of one part overlap by 8-10 mm and share a 50 mm grid labelled in mm. Align the grid
lines and the edge numbers, tape, then cut. Solid line = cut, dashed = fold or reference.

Print each wing/stab/fin page twice and flip one set for the mirrored half, or mirror the PDF
in your printer settings.

## Not included

**Fuselage.** The build guide folds a foamboard box, but the box width and height are not
defined anywhere in the geometry sheet, so there is nothing honest to draw yet. Decide the
section (100 x 130 mm works with the 346 mm wing station) and it can be added in one pass.

## The tail on pages 6-7 is oversized

The horizontal stabiliser is a 40% scaled copy of the wing: 0.049 m^2 on a 0.60 m arm, tail
volume 1.92 against roughly 0.6-0.8 for a model this size. That would make Atlas very nose
heavy. Halve the stab chord (root 70, tip 35) in `generate_plans.py` and rerun if you decide
to fix it before cutting.

## Regenerate

```
pip install reportlab
python generate_plans.py
```

Dimensions live at the top of the script; change them there rather than editing the PDF.
