
# Atlas Cargo Airplane

Atlas is a custom scratch-built radio-controlled (RC) cargo airplane designed using foamboard, a twin-motor setup, and modular electronic systems. It is meant to house my custom aerial vehicle called Falcon-M
> Both are currently under developement
> This repository contains the complete Bill of Materials (BOM), 3D design models, 2D printable templates, electrical layouts, and step-by-step build documentation.

<img width="1365" height="768" alt="gaga" src="https://github.com/user-attachments/assets/c4483255-7ae2-4acf-ad6e-42f3077bd0d8" />

> **Project Goal:** Build a reliable, high-payload foamboard cargo plane under a strict budget ceiling of $600 USD (SAR 2,250). Current BOM: **$288.02** of $600 (see [`BOM.csv`](BOM.csv)).

---

## About The Project

Since I was young, I've always loved airplanes! Over the last couple of years, I really wanted to build my own RC plane, but I lacked the motivation and funding to bring it to life. Getting the opportunity to build Atlas makes this project an incredible journey, and it's going to be very fun to construct, test, and fly.

---

## Progress So Far

✅ **Project Scoping & Design:** Defined payload goals, twin-motor configuration, and channel requirements.  
✅ **Bill of Materials (BOM):** Trimmed to 11 line items (tools + electronics + airframe) inside the $600 USD budget ceiling: **$267.18** in parts + **$20.84** shipping = **$288.02**. Prices re-checked against live listings on 26 November 2026. The landing gear, control horns and pushrods are made from the STEP parts instead of bought.  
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
| Foam Board | 3 | 6.67 | 20.01 | 5 mm Roco, 100 × 70 cm — both wings off one sheet, fuselage off the second, one spare |
| Bamboo Skewers (100 pcs) | 1 | 0.82 | 0.82 | Wing spars; split a few for pushrod cores |
| Motor Pack: 1000KV + 40A ESC + 10×6 prop + SG90 | 2 | 28.27 | 56.54 | One set per motor — confirm 1000KV still matches the thrust numbers |
| Transmitter + Receiver (FS-i6X + iA6B, 6 ch) | 1 | 75.45 | 75.45 | Select the i6X + iA6B option; the iA10B variant is $103.03 |
| SG90 Servos (10 pcs) | 1 | 15.97 | 15.97 | 5 fly (2 ail, elev, rud, release); the 2 packed with the motors are the first spares, the other 5 are the crash kit |
| LiPo 3S 2200 mAh 50C XT60 (3-pack) | 1 | 54.72 | 54.72 | 3 packs = 3 flights; ~190 g each vs 165 g budgeted |
| B3 LiPo Charger (2S–3S) | 1 | 19.58 | 19.58 | 10 W — about 3 h per pack |
| Servo Extension Cables (10 × 30 cm) | 1 | 13.68 | 13.68 | 30 cm reaches the wing roots and the tail |
| Soldering Iron Kit (60 W) | 1 | 5.73 | 5.73 | Includes solder, 5 tips, sucker, stand |
| Masking Tape 50 mm × 25 yd | 1 | 1.68 | 1.68 | Hinge taping and masking — one roll covers a full airframe |
| Steel Wire 3 mm (1 m, local) | 1 | 3.00 | 3.00 | Estimated local hardware price — gear legs and 1 mm pushrod ends |
| **Items subtotal** | **11** | | **267.18** | |
| Shipping (checkout allowance) | | | 20.84 | most lines ship free above SAR 250 |
| **TOTAL** | | | **288.02** | funding request |
| Budget ceiling | | | 600.00 | project limit |
| **Headroom** | | | **311.98** | |

*Prices from live amazon.sa / Jarir listings on **26 November 2026**, converted at the pegged rate SAR 3.75 = USD 1.00. [`BOM.csv`](BOM.csv) carries the purchase links. The hot glue gun is assumed already owned. The $503.64 request was submitted before this price check — the corrected figure is $288.02. The 5-pair wheel pack is gone: the wheels are six 60 mm foam discs cut from the spare sheet (page 11 of the plans) on 3 mm wire axles. No line buys a spare: 3 sheets become both wings, the fuselage and one spare; 5 servos fly (2 of them come free inside the motor packs); the only leftovers are the pack sizes KSA sellers list in — 5 spare SG90s, 5 spare 30 cm leads and 2 spare flight packs. The retract set, control horns and steel pushrods were dropped from the order: they are replaced by the parts in [`CAD/STEP/`](CAD/STEP/) plus 3 mm wire from a local hardware store. Everything except the wire is a KSA listing with 2–4 day delivery; AliExpress runs 40–50% cheaper on the radio, motors and servos but ships in 3–5 weeks, which does not fit the 7 December target.*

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
│   ├── Plans/                   # 1:1 A4 cutting templates (10 pages) + generator
│   ├── Source files/            # Blender source + .glb export
│   └── STEP/                    # STEP parts: ribs, horn, motor mount, gear bracket
├── Calculations/
│   ├── Geometry/                # Atlas-Geometry V1.0 → V1.4 (measured dimensions)
│   └── Mass/                    # Mass sheet + Mass-Budget.md
└── Testing/                     # XFLR5 project + Aero-Analysis-Results.md
```

Build photos, wiring diagrams and flight footage will be added under `media/` once the physical build starts.
