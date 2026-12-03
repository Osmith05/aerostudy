# Sources and chapter map

## Textbook

**Anderson, J. D., Jr.**, *Fundamentals of Aerodynamics*, 6th ed., McGraw-Hill Education, 2017. Chapters 1–20, from the local folder `Career/Textbooks/Aerodynamics Chapters`.

> [!WARN]
> The chapter PDFs stay local. They are copyrighted and must not be committed to this repository (`.gitignore` blocks PDFs).

Equation numbers on these pages are Anderson's, checked against each chapter's summary section and text. Where a result is standard but not written explicitly in the chapter, the page says so or carries a `[TODO: ...]`.

## Chapter map

| Ch. | Anderson title | Page here | Key equations |
|---|---|---|---|
| 1 | Aerodynamics: Some Introductory Thoughts | [01](notes/01-fundamentals.md) | (1.1)–(1.2), (1.15)–(1.21), (1.52)–(1.54) |
| 2 | Aerodynamics: Some Fundamental Principles and Equations | [02](notes/02-governing-equations.md) | (2.48), (2.52), (2.64), (2.109), (2.129), (2.136), (2.150), (2.154) |
| 3 | Fundamentals of Inviscid, Incompressible Flow | [03](notes/03-bernoulli.md), [04](notes/04-potential-flow.md) | (3.34), (3.36), (3.38), (3.40), (3.53)–(3.114), (3.101), (3.140) |
| 4 | Incompressible Flow over Airfoils | [05](notes/05-thin-airfoil.md) | (4.10), (4.18), (4.57)–(4.66), (4.68), (4.84)–(4.88) |
| 5 | Incompressible Flow over Finite Wings | [06](notes/06-finite-wings.md) | (5.1), (5.5), (5.23), (5.35)–(5.43), (5.61)–(5.70), (5.81)–(5.82) |
| 6 | Three-Dimensional Incompressible Flow | [04](notes/04-potential-flow.md), [06](notes/06-finite-wings.md) | (6.20) |
| 7 | Compressible Flow: Some Preliminary Aspects | [07](notes/07-compressible-basics.md) | (7.1)–(7.35) |
| 8 | Normal Shock Waves and Related Topics | [07](notes/07-compressible-basics.md), [08](notes/08-normal-shocks.md) | (8.18)–(8.25), (8.40)–(8.43), (8.59)–(8.73), (8.74), (8.80) |
| 9 | Oblique Shock and Expansion Waves | [09](notes/09-oblique-waves.md) | (9.1), (9.13), (9.23), (9.42)–(9.43) |
| 10 | Compressible Flow Through Nozzles, Diffusers, and Wind Tunnels | [10](notes/10-nozzles.md) | (10.1)–(10.9), (10.25), (10.32), (10.39) |
| 11 | Subsonic Compressible Flow over Airfoils: Linear Theory | [11](notes/11-subsonic-compressible.md) | (11.12)–(11.18), (11.51)–(11.55), (11.59) |
| 12 | Linearized Supersonic Flow | [12](notes/12-supersonic-hypersonic.md) | (12.15), (12.23)–(12.24) |
| 13 | Introduction to Numerical Techniques for Nonlinear Supersonic Flow | [12](notes/12-supersonic-hypersonic.md) | (13.17)–(13.18) |
| 14 | Elements of Hypersonic Flow | [12](notes/12-supersonic-hypersonic.md) | (14.4), (14.7), (14.11)–(14.12) |
| 15 | Introduction to the Fundamental Principles and Equations of Viscous Flow | [13](notes/13-viscous-basics.md) | (15.18), (15.26) |
| 16 | A Special Case: Couette Flow | [13](notes/13-viscous-basics.md) | (16.6), (16.9), (16.46a), (16.49), (16.59) |
| 17 | Introduction to Boundary Layers | [14](notes/14-boundary-layers.md) | (17.3), (17.10), (17.28)–(17.31) |
| 18 | Laminar Boundary Layers | [14](notes/14-boundary-layers.md) | (18.15)–(18.28), (18.47), (18.52)–(18.55), (18.83) |
| 19 | Turbulent Boundary Layers | [14](notes/14-boundary-layers.md) | (19.1)–(19.2) |
| 20 | Navier-Stokes Solutions: Some Examples | [14](notes/14-boundary-layers.md) | — |

## Not covered in detail

Historical notes, Integrated Work Challenges, panel-method derivations, the finite-difference details of ch. 13 and 16.4, and most "Applied Aerodynamics" case studies (delta wings, X-15 wedge tail, waverider design) are summarized only in a line or skipped.

## Generated content

- Plots in `content/aero/img/` come from `scripts/make_aero_plots.py`.
- Worked numbers use the relations in `scripts/gasdyn.py` (isentropic, normal and oblique shock, Prandtl-Meyer, area-Mach, compressibility corrections). Spot-checked against Anderson's Appendix A–C values: $p_0/p(M{=}2) = 7.824$, normal shock $M_1 = 2$: $M_2 = 0.5774$, $p_{0,2}/p_{0,1} = 0.7209$, $\nu(2) = 26.38^\circ$, $\theta_{max}(M{=}2) = 22.97^\circ$.
