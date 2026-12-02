# Atlas Mass Budget

**Document ID:** ATLAS-MASS-001  
**Version:** 1.0  
**Date:** 26 November 2026  
**Source data:** `Atlas_Mass_sheet.xlsx` (component estimates, 2026-11-13)  
**Related:** `../Geometry/Atlas-Geometry_V1.4.xlsx`, `../../Testing/Aero-Analysis-Results.md`

## 1. Scope

Component-by-component **estimated** mass for Atlas, empty of Falcon-M. Nothing here has been weighed yet;
the numbers are estimates used to size the analysis. They must be replaced with real measurements as hardware
arrives.

## 2. Breakdown (from `Atlas_Mass_sheet.xlsx`)

| Component | Qty | Each (g) | Total (g) |
| :--- | ---: | ---: | ---: |
| Wing (skins, ribs, ailerons, glue) | 1 | 110 | 110 |
| Wing spar (double foam strip + 2 skewers) | 1 | 35 | 35 |
| Horizontal stabilizer + elevator | 1 | 25 | 25 |
| Vertical fin + rudder | 1 | 15 | 15 |
| Fuselage cargo box (sides, bulkheads, keel skewers) | 1 | 225 | 225 |
| Tail boom / rear fuselage | 1 | 95 | 95 |
| Mounting plates and doublers (gear, wing) | 1 | 25 | 25 |
| Motor pods / mounts | 2 | 15 | 30 |
| **Structure subtotal** | | | **560** |
| Brushless motors | 2 | 58 | 116 |
| ESCs | 2 | 32 | 64 |
| Props | 2 | 13 | 26 |
| Prop adapters / nuts | 2 | 5 | 10 |
| Power wiring, XT60, bullet connectors, solder | 1 | 30 | 30 |
| **Propulsion subtotal** | | | **246** |
| Servos (9 g class, with leads) | 10 | 10 | 100 |
| Receiver (iA10B) | 1 | 20 | 20 |
| Servo extension cables | ~8 | 4.5 | 35 |
| Steel pushrods (1.2 mm x 180 mm) | 6 | 1.6 | 10 |
| Control horns + clevises | 5 sets | 1.6 | 8 |
| SQ11 camera | 1 | 15 | 15 |
| MicroSD card | 1 | 0.5 | 1 |
| **Avionics subtotal** | | | **189** |
| Fixed gear legs, 3 mm wire | 3 | 14 | 42 |
| Gear brackets (printed/ply) | 3 | 6 | 18 |
| Wheels (60 mm foam discs) | 3 | 6 | 18 |
| **Landing gear subtotal** | | | **78** |
| 3S 2200 mAh LiPo (one in flight) | 1 | 165 | 165 |
| Velcro | - | - | 10 |
| Hobby tape | - | - | 12 |
| Extra glue, hinges, servo mounts | - | - | 25 |
| **Battery and misc subtotal** | | | **212** |
| **TOTAL (empty of Falcon-M)** | | | **1,285** |

Check: 560 + 246 + 189 + 78 + 212 = 1,285 g. The 3 × 22 g retract units were replaced by wire legs and brackets
in the DIY pass, so this is an estimate until the wire is cut and weighed.

**Note:** 16 g of that total is the SQ11 camera + MicroSD card, which were **removed from the BOM** to stay in
budget. The sheet still counts them. Either mark them as 'if fitted' or delete the rows when the estimate is
refreshed — don't let the mass budget and the BOM disagree.

## 3. Mass states — the inconsistency that has to be closed

Three different masses are currently in use across the project files:

| State | Mass | Wing loading | Where it appears |
| :--- | ---: | ---: | :--- |
| Empty airframe, one battery, no payload | **1.30 kg** | 88.7 N/m2 | this sheet (`about 1,300 g`) |
| Design MTOW with Falcon-M (implied payload 0.70 kg) | **2.00 kg** | 136 N/m2 | Geometry V1.4; Atlas design budget |
| Mass used in the XFLR5 stability case | **2.80 kg** | 190.6 N/m2 | `T7-VLM2` setup, project journal 2026-11-06 |

The 2.80 kg figure matches neither state: 0.8 kg above the design MTOW and 1.5 kg above the empty mass. Until it
is explained (ballast? payload guess? typing slip?), **every stability result from that run is for the wrong
aircraft**. Wing loading, trim angle and static margin all move with it.

## 4. Decision needed

Adopt these two analysis masses and keep them everywhere:

1. **1.30 kg** — Atlas alone, maiden-flight configuration (no payload bay contents).
2. **2.00 kg** — design MTOW with Falcon-M aboard, pending a real Falcon-M mass estimate.

Falcon-M has **no mass estimate anywhere in the repository**, so the 0.70 kg payload figure is currently
unjustified. Weigh the Falcon-M CAD volume against its intended density, or set a hard mass target and design
Falcon-M to it.

## 5. Centre of gravity — not done yet

The sheet lists masses only. It has **no x-positions, no moments and no CG location**, so the CG cannot be
computed from it. What does exist:

- Geometry V1.4 records a CG reference of **-0.0289 m from the rear of the root chord**, with an undefined sign
  convention (negative = forward of that point?).
- Geometry V1.4 records the **0.458 m** distance from the main wing root leading edge to the horizontal
  stabilizer root leading edge (tail arm).
- Tail volume is quoted as **2.012**; this should be recomputed from the locked tail area and tail arm rather than
  carried forward.

This matters more for Atlas than for a normal RC plane, because the mission drops a payload mid-flight. Two
cases are mandatory:

1. **CG with Falcon-M installed** — must sit ahead of the neutral point with a healthy static margin.
2. **CG after release** — the aircraft must still be trimmable, and the CG shift must be small enough to trim
   out with elevator alone (or the payload bay needs to be near the CG, or ballast must compensate).

Deliverable: a CG table with every component's x-position measured from one stated datum (nose tip), moments
with and without payload, resulting CG positions, and a ballast plan. Static margin = (neutral point - CG) / MAC.

## 6. Open items

- [ ] Reconcile the camera/MicroSD rows with the BOM (16 g).
- [ ] Weigh every component as it arrives and replace the estimates.
- [ ] Get a Falcon-M mass estimate — this is the missing input that fixes the 2.00 kg MTOW.
- [ ] Re-run the XFLR5 stability case at 1.30 kg and 2.00 kg; record neutral point and static margin.
- [ ] Build the CG table (datum, with/without payload, ballast plan).
- [ ] Confirm the quoted tail volume from locked tail area and tail arm.
- [ ] The BOM battery is now a 50C 2200 mAh pack (~190 g vs the 165 g budgeted); add the measured difference when the packs arrive.

## 7. Revision history

| Version | Date | Changes |
| :--- | :--- | :--- |
| 1.0 | 2026-11-26 | Created from `Atlas_Mass_sheet.xlsx`; documented the 1.30 / 2.00 / 2.80 kg discrepancy and the missing CG work |
