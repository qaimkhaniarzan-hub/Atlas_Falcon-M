# Atlas Aerodynamic Analysis — Results

**Document ID:** ATLAS-AERO-RES-001  
**Version:** 1.0  
**Date:** 26 November 2026  
**Analysis file:** `Atlas_Aerodynamic_Analysis.xfl`  
**Related:** `../CAD/Airfoils/Atlas-Airfoil-v1.0.md`, `../Calculations/Mass/Mass-Budget.md`

## 1. Scope

Records what has actually been run in XFLR5, what the results were, and what is still missing. Only results
that exist should be quoted elsewhere; anything below marked *not recorded* must not be treated as validated.

## 2. Software and conditions

| Item | Value |
| :--- | :--- |
| Tool | XFLR5 (open source), XFoil direct analysis + Type 7 VLM2 stability case |
| XFLR5 build number | **not recorded — add it** |
| Airfoil | NACA 25011 (see airfoil definition doc) |
| Reynolds number (headline 2D run) | 100,000 |
| Mach | 0.00 |
| Angle sweep | -5 deg to +15 deg, step 0.5 deg |
| Reference values | Wing span 1.430 m, wing area 0.1441 m2, MAC 0.1064 m |

## 3. 2D polar results (XFoil direct, run 2026-11-12)

| Metric | Result |
| :--- | :--- |
| Points requested | 41 |
| Converged | 40 |
| Convergence rate | 97.6% |
| Non-converged | 1 (at 12.5 deg) |

The single non-converged point sits in the high-angle region where the transition/separation model becomes
ill-conditioned at Re = 100,000. It is an analysis limitation, not a measured stall angle. **Quote performance
only from the converged range.**

Additional polar batches (12 foil/polar pairs) were run at other Reynolds numbers on 2026-11-05; those results
are not yet exported into this repository.

**Source of record:** project journal entries of 2026-11-05, 2026-11-06 and 2026-11-12. The polar screenshots
live in the journal only and must be copied into this folder for the repository to stand on its own.

## 4. 3D stability case — set up, results not recorded

A Type 7 / VLM2 stability case named `T7-VLM2` was configured. Parameters as recorded:

| Parameter | Value |
| :--- | :--- |
| Type | 7 (stability analysis) — VLM2 method |
| Mass used | **2.8 kg** (does not match the 2.0 kg design mass — see mass budget) |
| Wing span | 1.430 m |
| Wing area | 0.144 m2 |
| Aspect ratio | 14.158 |
| Wing loading | 19.387 kg/m2 |
| Tail volume | 2.012 |
| Root chord | 0.142 m |
| MAC | 0.107 m |
| Tip twist | 0 deg |

**However:** no neutral point, no static margin, no trim angle and no eigenvalue output have been recorded
anywhere in the repository. The project journal of 2026-11-06 explicitly says the analysis had not been run
yet. Later journals say "all the tests passed" without a recorded output — that claim is not currently
backed by anything in the repo.

Until this is run and recorded, **there is no evidence that Atlas is longitudinally stable.** That is the
single most important missing number in the project, and it costs one button press plus a screenshot.

## 5. Next actions

- [ ] Fix the analysis mass to 1.30 kg (Atlas alone) and 2.00 kg (with Falcon-M); run both cases.
- [ ] Record neutral point, CG, static margin and trim angle for each case.
- [ ] Record the longitudinal eigenvalues (short period / phugoid) and the lateral ones (dutch roll / spiral /
      roll).
- [ ] Export the polar plots and paste them in here (Cl-alpha, Cd-alpha, Cl/Cd, Cm-alpha).
- [ ] Add the XFLR5 build number and the exact analysis settings used.
- [ ] Check Reynolds coverage: at 15 m/s and MAC 0.1064 m, Re is about 108,000, so 100,000 is right for cruise
      but a lower-Re polar (~70,000, approach speed) is needed for the landing case.

## 6. Revision history

| Version | Date | Changes |
| :--- | :--- | :--- |
| 1.0 | 2026-11-26 | Created: recorded the 2D polar results and the unrecorded status of the 3D stability case |
