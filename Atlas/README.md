
# Atlas Cargo Airplane

Atlas is a custom scratch-built radio-controlled (RC) cargo airplane designed using foamboard, a twin-motor setup, and modular electronic systems. It is meant to house my custom aerial vehicle called Falcon-M
> Both are currently under developement
> This repository contains the complete Bill of Materials (BOM), 3D design models, 2D printable templates, electrical layouts, and step-by-step build documentation.

<img width="1365" height="768" alt="gaga" src="https://github.com/user-attachments/assets/c4483255-7ae2-4acf-ad6e-42f3077bd0d8" />

> **Project Goal:** Build a reliable, high-payload foamboard cargo plane under a strict budget ceiling of $600 USD (SAR 2,250). Current BOM: **$109.88** of $600 (see [`BOM.csv`](BOM.csv)).

---

## About The Project

Since I was young, I've always loved airplanes! Over the last couple of years, I really wanted to build my own RC plane, but I lacked the motivation and funding to bring it to life. Getting the opportunity to build Atlas makes this project an incredible journey, and it's going to be very fun to construct, test, and fly.

---

## Progress So Far

✅ **Project Scoping & Design:** Defined payload goals, twin-motor configuration, and channel requirements.  
✅ **Bill of Materials (BOM):** Re-sourced on AliExpress: 11 line items, **$109.88** all in, inside the $600 ceiling. Prices re-checked against live listings on 26 November 2026. The landing gear, control horns and pushrods are made from the STEP parts instead of bought.  
✅ **Repository & CAD Modeling:** Created GitHub project structure and completed full 3D airframe blockout in Blender.  
⬜ **Verification & Funding:** Finalizing verification approval to secure project grant funds.  
⬜ **Templates & Printing:** Generating 1:1 scale printable 2D foamboard templates.  
⬜ **Airframe Build:** Cutting foamboard and assembling the fuselage, wing spar, and control surfaces.  
⬜ **Electronics & Maiden Flight:** Installing power system, servos, camera, and completing first test flight.  

---

## Technical Specifications

| Feature | Specification |
| :--- | :--- |
| **Airframe Material** | 5mm Foamboard & Bamboo Reinforcements |
| **Control Channels** | 6 Channels (FlySky i6X + iA6B Receiver) |
| **Power System** | Twin Brushless Motors + ESCs |
| **Flight Battery** | 3S LiPo System |
| **Onboard Camera** | SQ11 1080p action cam — *deferred: removed from the BOM to stay in budget (still counted in the mass sheet at 16 g)* |
| **Special Features** | Fixed landing gear (DIY wire legs + 60 mm foam wheels) & Payload Parachute Drop |

---

## Bill of Materials (BOM)

The full component list and budget breakdown are tracked below.

| Item | Qty | Unit (USD) | Total (USD) | Notes |
| :--- | ---: | ---: | ---: | :--- |
| Foam Board (5 mm, 100 x 70 cm) | 2 | 6.67 | 13.34 | Local Jarir, SR 25 each. One sheet does both wing halves, one the fuselage panels |
| Bamboo Skewers (100 pcs) | 1 | 0.82 | 0.82 | Local. Wing spars, split for pushrod cores |
| A2212 1000KV + 30A ESC + 1045 prop (combo) | 2 | 8.50 | 17.00 | AliExpress, one combo per motor. Estimate $8-9, confirm at checkout |
| FlySky FS-i6X + iA6B (6 ch) | 1 | 41.99 | 41.99 | AliExpress. Measured: 278.64 CNY = $41.99 |
| SG90 Servos (5 pcs) | 1 | 5.90 | 5.90 | AliExpress. Measured around $5.90, and exactly the 5 the aircraft uses |
| LiPo 3S 2200 mAh 25C | 1 | 12.00 | 12.00 | AliExpress estimate. One pack only |
| B3 LiPo Charger (2S-3S) | 1 | 6.15 | 6.15 | AliExpress. Measured: readings ranged $4.99-$6.69 |
| Servo Extension Cable 30 cm (5 pcs) | 1 | 3.50 | 3.50 | AliExpress estimate. 2 aileron, elevator, rudder, release |
| Soldering Iron Kit (60 W) | 1 | 4.50 | 4.50 | AliExpress estimate |
| Masking Tape 50 mm x 25 yd | 1 | 1.68 | 1.68 | Local. Hinging and masking |
| Steel Wire 3 mm (1 m) | 1 | 3.00 | 3.00 | Local hardware store. Gear legs, axles, pushrod ends |
| **Items subtotal** | **11** | | **109.88** | |
| Shipping | | | 0.00 | Free on these AliExpress listings; local items collected in person |
| **TOTAL** | | | **109.88** | funding request |
| Budget ceiling | | | 600.00 | project limit |
| **Headroom** | | | **490.12** | |

*Prices checked 30 November 2026. Three come straight off AliExpress: the radio at 278.64 CNY ($41.99), the B3 charger ($6.15, readings ranged $4.99-$6.69) and the SG90 5-pack ($5.90). The rest of the AliExpress lines are estimates from current listings, so check the cart before paying. Foam, tape, skewers and wire stay local - they are cheaper at Jarir and the hardware store than shipped from China. No customs or duties are in this number. One battery, as asked: the B3 charges it in about three hours. The horn set, pushrods and retracts are still replaced by the parts in the CAD/STEP folder.*

---

## Step-by-Step Construction Guide

### Phase 1: Preparation & Workspace Setup
1. **Prepare Workspace:** Clear a flat workbench, plug in your hot glue, and gather your craft knife, cutting mat, steel ruler, and soldering iron kit.
2. **Print & Assemble Plans:** Print [`Plans/Atlas-Plans-1to1.pdf`](Plans/Atlas-Plans-1to1.pdf) at **100% scale** on A4 (THIS IS IMPORTANT). Check the 100 mm bar on page 1 with a ruler before anything else, then align the overlapping grid marks, tape the tiles together, and cut out the paper shapes.

### Phase 2: Cutting & Prepping Foamboard
1. **Trace Patterns:** Lay the paper templates onto your foamboard sheets and pin them on with a toothpick. Lightly trace the outlines with a pencil.
2. **Mark Cut Types:** 
   * **Solid Lines:** Full cuts through foam and paper.
   * **Score Cuts:** Partial cuts through top paper layer only for folding.
   * **Bevel Lines:** 45° angle scrapes for control surface hinges and wing edges.
3. **Cut Components:** Use a fresh craft knife blade held at a low angle along a steel ruler to make crisp cuts without tearing the foam. :)

### Phase 3: Airframe Assembly
1. **Build Fuselage Box:** Score-cut fuselage fold lines, run hot glue down the internal joints, fold the sides upward to form the box cargo fuselage, and then reinforce the inner bottom keel with a bamboo skewer.
2. **Construct Wing & Spar:** Glue a double-layered foamboard spar that's reinforced with a bamboo skewer at the spot where the wings will be. Fold the top foam skin over, and the glue down the trailing edge. Slide the wing through the fuselage center cutout and glue it on there securely.
3. **Attach Tail Assembly:** Glue the horizontal and vertical stabilizers onto the rear tail boom. MAKE SURE they're perfectly square (90°) to the wing plane!!!@@


### Phase 4: Electronics & Propulsion Installation
1. **Solder Harnesses:** Solder bullet connectors between motors and flight computers, and solder both power leads in parallel to a single battery connector.
2. **Mount Hardware:** Secure the twin motor mounts onto the wings, and bolt the three wire gear legs into the printed Landing-Gear-Brackets under the wings and nose.
3. **Control Linkages:** Install baby servos into their pre-cut pockets, mount control horns onto the control surfaces, and then connect pushrods with clevises set to neutral positions.


### Phase 5: Final Setup & Pre-Flight Check
1. **Receiver & Camera Setup:** Connect the receiver (aileron, elevator, rudder, throttle Y-lead, payload release, spare) and mount the action camera in the nose section. MAKE SURE ITS CONNECTED TO A STORAGE DEVICE.
2. **Center of Gravity (CG) Balancing:** Place the battery in the nose bay, support the aircraft on your fingers at where the wings are, and adjust the placement of all the components until the plane balances perfectly level.
3. **Pre-Flight Test:** Power on the transmitter first, connect the flight battery, and verify that all control surfaces move in the correct directions relative to stick inputs.

then fly weee

---

## Repository Structure

```text
Atlas/
├── README.md
├── BOM.csv                      # Bill of Materials with purchase links
├── Plans/            # 1:1 A4 cutting templates (11 pages) + generator
├── CAD/
│   ├── Airfoils/                # NACA 25011 coordinates + airfoil definition
│   ├── Source files/            # Blender source + .glb export
│   └── STEP/                    # STEP parts: ribs, horn, motor mount, gear bracket
├── Calculations/
│   ├── Geometry/                # Atlas-Geometry V1.0 → V1.4 (measured dimensions)
│   └── Mass/                    # Mass sheet + Mass-Budget.md
└── Testing/                     # XFLR5 project + Aero-Analysis-Results.md
```

Build photos, wiring diagrams and flight footage will be added under `media/` once the physical build starts.
