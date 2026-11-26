
# Atlas Cargo Airplane

Atlas is a custom scratch-built radio-controlled (RC) cargo airplane designed using foamboard, a twin-motor setup, and modular electronic systems. It is meant to house my custom aerial vehicle called Falcon-M
> Both are currently under developement
> This repository contains the complete Bill of Materials (BOM), 3D design models, 2D printable templates, electrical layouts, and step-by-step build documentation.

<img width="1365" height="768" alt="gaga" src="https://github.com/user-attachments/assets/c4483255-7ae2-4acf-ad6e-42f3077bd0d8" />

> **Project Goal:** Build a reliable, high-payload foamboard cargo plane under a strict budget ceiling of $600 USD (SAR 2,250). Current BOM: **$503.64** of $600 (see [`BOM.csv`](BOM.csv)).

---

## About The Project

Since I was young, I've always loved airplanes! Over the last couple of years, I really wanted to build my own RC plane, but I lacked the motivation and funding to bring it to life. Getting the opportunity to build Atlas makes this project an incredible journey, and it's going to be very fun to construct, test, and fly.

---

## Progress So Far

✅ **Project Scoping & Design:** Defined payload goals, twin-motor configuration, and channel requirements.  
✅ **Bill of Materials (BOM):** Selected all 16 line items (tools + electronics + airframe) within the $600 USD budget ceiling: **$482.81** in parts + **$20.83** shipping = **$503.64**.  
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
| **Control Channels** | 10 Channels (FlySky i6X + iA10B Receiver) |
| **Power System** | Twin Brushless Motors + ESCs |
| **Flight Battery** | 3S LiPo System |
| **Onboard Camera** | SQ11 1080p action cam — *deferred: removed from the BOM to stay in budget (still counted in the mass sheet at 16 g)* |
| **Special Features** | Retractable Landing Gear & Payload Parachute Drop |

---

## Bill of Materials (BOM)

The full component list and budget breakdown are tracked below.

| Item | Qty | Unit (USD) | Total (USD) | Notes |
| :--- | ---: | ---: | ---: | :--- |
| Foam Board | 5 | 6.63 | 33.15 | Building the plane itself |
| Skewer | 100 | 0.01 | 1.22 | Wing spars |
| Steel Pushrods | 10 | 2.65 | 26.46 | Connecting servos to surfaces |
| Control Horns/Clevises | 20 | 0.77 | 15.39 | connecting the surfaces to the pushrods |
| Motor Pack with ESCs | 2 | 28.20 | 56.40 | motors and ESCs |
| Controller/Receiver Pack | 1 | 72.64 | 72.64 | MAKE SURE TO SELECT THE i6X+iA10B OPTION OR ELSE I WONT HAVE ENOUGH CHANNELS!! Controller and receiver for controlling |
| Servos | 10 | 1.94 | 19.35 | moving elevators, ailerons, etc |
| Battery | 2 | 36.31 | 72.63 | for power |
| Battery Charger | 1 | 33.14 | 33.14 | powering the power |
| Landing gear Base | 3 | 19.35 | 58.05 | for the landing gear to go onto |
| Wheels Pack | 1 | 21.21 | 21.21 | for landing |
| Servo extension cable | 1 | 15.11 | 15.11 | to make the servos accessible from the main electronics bay |
| Knife | 1 | 11.40 | 11.40 | cutting foamboard |
| Soldering Iron kit | 1 | 20.68 | 20.68 | soldering components |
| Velcro | 1 | 10.34 | 10.34 | securing temporary hatches for access to the electronics bay |
| Tape | 1 | 15.64 | 15.64 | Taping stuff |
| **Items subtotal** | **16** | | **482.81** | |
| Shipping (checkout) | | | 20.83 | reconcile against receipt |
| **TOTAL SUBMITTED** | | | **503.64** | funding request |
| Budget ceiling | | | 600.00 | project limit |
| **Headroom** | | | **96.36** | |

*Note: the table above is generated from [`BOM.csv`](BOM.csv), which carries the live purchase links and quantities. The hot glue gun is assumed already owned and is therefore not in the BOM — add it if it needs buying.*

---

## Step-by-Step Construction Guide

### Phase 1: Preparation & Workspace Setup
1. **Prepare Workspace:** Clear a flat workbench, plug in your hot glue, and gather your craft knife, cutting mat, steel ruler, and soldering iron kit.
2. **Print & Assemble Plans:** Open the 2D template files, and print them with a Tile Scale of 100% (THIS IS IMPORTANT), across A4 sheets. Then align the grid marks, tape them together, and cut out the paper shapes.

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
2. **Mount Hardware:** Secure the twin motor mounts onto the wings, and install the 3 retractable landing gear bases onto reinforced mounting plates under the wings and nose.
3. **Control Linkages:** Install baby servos into their pre-cut pockets, mount control horns onto the control surfaces, and then connect pushrods with clevises set to neutral positions.


### Phase 5: Final Setup & Pre-Flight Check
1. **Receiver & Camera Setup:** Connect all 10 channels to the receiver and mount the action camera in the nose section. MAKE SURE ITS CONNECTED TO A STORAGE DEVICE.
2. **Center of Gravity (CG) Balancing:** Place the battery in the nose bay, support the aircraft on your fingers at where the wings are, and adjust the placement of all the components until the plane balances perfectly level.
3. **Pre-Flight Test:** Power on the transmitter first, connect the flight battery, and verify that all control surfaces move in the correct directions relative to stick inputs.

then fly weee

---

## Repository Structure

```text
Atlas/
├── README.md
├── BOM.csv                      # Bill of Materials with purchase links
├── CAD/
│   ├── Airfoils/                # NACA 25011 coordinates + airfoil definition
│   └── Source files/            # Blender source + .glb export
├── Calculations/
│   ├── Geometry/                # Atlas-Geometry V1.0 → V1.4 (measured dimensions)
│   └── Mass/                    # Mass sheet + Mass-Budget.md
└── Testing/                     # XFLR5 project + Aero-Analysis-Results.md
```

Build photos, wiring diagrams and flight footage will be added under `media/` once the physical build starts.
