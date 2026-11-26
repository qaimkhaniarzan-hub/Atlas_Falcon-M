# Atlas Airfoil Definition — Version 1.1



**Project:** Atlas RC Cargo Aircraft

**Subsystem:** Main Wing

**Document ID:** ATLAS-AERO-AIRFOIL-001

**Version:** 1.1

**Date recorded:** 3 November 2026

**Last updated:** 26 November 2026

**Status:** Geometry defined; 2D polars complete — 3D stability (neutral point / static margin) pending



## 1. Purpose



This document records the airfoil geometry selected for the Atlas main wing. It preserves the Blender generator settings so that the profile can be reproduced, analysed, and compared against future design revisions.



## 2. Airfoil identification



| Property                      | Value        |

| ----------------------------- | ------------ |

| Airfoil family                | NACA 5-digit |

| Generated profile designation | NACA 25011   |

| Design lift coefficient       | 0.30         |

| Maximum camber location       | 25% of chord |

| Maximum thickness             | 11% of chord |

| Reflexed profile              | No           |



## 3. Blender generation settings



| Setting                    | Value                          |

| -------------------------- | ------------------------------ |

| Generator                  | Blender Airfoil Selection tool |

| Mode                       | NACA 5 digits                  |

| Points                     | 101                            |

| Cosine points distribution | 0.50                           |

| Fill surface               | Enabled                        |

| Generator chord            | 1.00                           |

| Construction plane         | Y-Z plane                      |



## 4. Relationship to Atlas wing geometry



The previously recorded Atlas wing dimensions are:



| Dimension     |    Value |

| ------------- | -------: |

| Full wingspan |  1.430 m |

| Root chord    |  0.142 m |

| Tip chord     | 0.0596 m |



The generator chord setting of 1.00 is not being treated as the physical wing chord. The airfoil profile must be scaled to the appropriate local chord when incorporated into the wing.



## 5. Design rationale



The NACA 25011 profile is the current selected airfoil geometry for the Atlas wing.



Its aerodynamic suitability has not yet been established. The profile must be analysed at representative Reynolds numbers and angles of attack before we make claims about lift, drag, stall behaviour, or flight performance.



## 6. Verification still required



- [x] Export the generated airfoil coordinates. → `Atlas-Airfoil-v1.0.dat` (101 points)

- [ ] Confirm the exported profile matches the NACA 25011 designation.

- [ ] Verify leading-edge and trailing-edge geometry.

- [ ] Confirm the airfoil is correctly oriented on the wing.

- [ ] Confirm the root and tip sections use the intended profile.

- [x] Analyse the profile using XFLR5 or another suitable aerodynamic tool. → XFoil direct analysis, see §6.1

- [x] Record lift and drag polars. → held in the XFLR5 project; screenshots still to be copied out

- [x] Record the analysis conditions and software version. → conditions in §6.1; the XFLR5 build number still needs adding



### 6.1 2D polar analysis results (recorded 2026-11-12)

Recorded from the XFLR5 direct (XFoil) analysis documented in the project journal. The analysis project is
committed as [`Atlas/Testing/Atlas_Aerodynamic_Analysis.xfl`](../../Testing/Atlas_Aerodynamic_Analysis.xfl).

| Parameter | Value |
| :--- | :--- |
| Tool | XFLR5 — XFoil direct analysis (2D) |
| Airfoil | NACA 25011 |
| Reynolds number | 100,000 |
| Mach | 0.00 |
| Angle range | −5° to +15° |
| Step | 0.5° |
| Points requested | 41 |
| Converged | 40 (97.6%) |
| Non-converged | 1 (at 12.5°) |

**Reading the non-converged point.** 12.5° sits in the high-angle region where the transition/separation
model becomes ill-conditioned at this Reynolds number. It is a limitation of the analysis, not a measured
stall at exactly 12.5°. Performance claims must be taken from the converged range only.

**Still open.** Full polar screenshots (Cl–α, Cd–α, Cl/Cd, Cm) are not yet in the repository — they exist in
the project journal and should be copied into `Atlas/Testing/`. The Re sweep (12 polar sets were run at other
Reynolds numbers) should be listed here once exported.

## 7. Evidence



**Original evidence:** Blender Airfoil Selection screenshot, captured 3 November 2026.



The screenshot shows the generator parameters and the generated profile designation. SS to be preserved.

**Polar evidence:** the 2D polar screenshots from the 2026-11-12 run are currently only in the project journal and
must be copied into this folder (or `Testing/`) for the repository to stand on its own.



## 8. Revision history



| Version | Date       | Changes                                                   |

| ------- | ---------- | --------------------------------------------------------- |

| 1.0     | 2026-11-03 | Initial airfoil definition recorded from Blender settings |
| 1.1     | 2026-11-26 | Corrected designation to NACA 25011 (the doc previously read 25111, contradicting the `.dat` header); recorded 2D polar results; verification checklist updated |



---



**Engineering note:** This document records the geometry-generation settings, not experimentally verified aerodynamic performance. All performance conclusions must be supported by calculations, simulation, or physical testing.

