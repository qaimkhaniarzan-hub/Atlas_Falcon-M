# Falcon-M

**Status:** deferred. Atlas is the hardware target for December 2026; Falcon-M design work resumes once Atlas
has flown.

Falcon-M (Falcon-Mini) is the payload Atlas carries: a bulbous hybrid of an air-propelled drone and an
autonomous lander. It is meant to separate from Atlas mid-air, reorient itself, steer towards a landing zone,
and use propulsive deceleration plus its landing gear and suspension to absorb the touchdown.

This README exists so the repository does not pretend the vehicle is further along than it is. Everything not
listed under *What exists* is not started.

## Status

| Area | State |
| :--- | :--- |
| Geometry (preliminary) | Partial — dimensions extracted from the Blender blockout, one value suspect |
| Mass estimate | **Not started** |
| BOM | **Not started** |
| CAD (detailed / manufacturing) | Not started — blockout only |
| Electronics, sensors, flight controller | **Not started** |
| Propulsion sizing | **Not started** |
| Separation mechanism / retention | **Not started** |
| Testing (bench, drop, hover) | **Not started** |
| Documentation | This file |

## Preliminary dimensions (`Calculations/Geometry/Geometry_Falcon_M.xlsx`)

| Measurement | Value (m) |
| :--- | ---: |
| Height | 0.243 |
| Width without engine | 0.156 |
| Width, total | 0.223 |
| Cross-section radius | 0.77 (suspect — a 0.243 m tall body cannot have a 0.77 m radius; likely 0.077) |
| Engine radius | 0.0284 |
| Landing leg length, horizontal | 0.042 |

These are measured off an early blockout, not a design. Do not quote them as final.

## Interface requirements with Atlas

These are the requirements Falcon-M puts on Atlas. They are the reason the two projects are one repo:

1. **Retention and release** — a mechanism that holds Falcon-M through takeoff and climb, and releases it
   cleanly on command. Its mass and position set Atlas's CG.
2. **CG shift on release** — Atlas must remain trimmable after the payload leaves. This is a hard constraint on
   where the bay sits (see `Atlas/Calculations/Mass/Mass-Budget.md`).
3. **Separation clearance** — Falcon-M must clear the wing, tail and propellers during the release.
4. **Telemetry** — altitude, relative velocity and release status shared between the two vehicles (or, for v1,
   at minimum a release command plus Atlas's altitude).
5. **Mass** — Falcon-M's mass is currently the missing input in Atlas's mass budget; 0.70 kg is the implied
   figure for a 2.00 kg MTOW and has not been justified.

## What exists

- `Calculations/Geometry/Geometry_Falcon_M.xlsx` — preliminary measurements
- `CAD/Source files/falcon-m.blend` — Blender blockout (moved here from `Atlas/CAD/Source files/`)
- `../Joint/References/Falcon-M_Scale.png` — scale render against a human figure

## Next steps (when work resumes)

1. Mass estimate — blocks Atlas's MTOW, so it comes first.
2. Mass and volume budget from the blockout, then a BOM.
3. Propulsion sizing: how much thrust is needed to decelerate to a survivable touchdown speed, and for how long.
4. Mass/volume-driven redesign of the 0.243 m geometry if it cannot carry the propulsion and avionics.
5. Separation and drop test plan (tethered first, then from a ladder / drone, then from Atlas).
