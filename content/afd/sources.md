# Sources and textbook map

## Textbooks

- **Etkin, B. and Reid, L. D.**, *Dynamics of Flight: Stability and Control*, 3rd ed., Wiley, 1996.
- **Schmidt, D. K.**, *Modern Flight Dynamics*, McGraw-Hill, 2012.

> [!WARN]
> The textbook PDFs stay in the local course folder. They are copyrighted and must not be committed to this repository.

### Where each topic lives

| Topic page | Etkin & Reid | Schmidt |
|---|---|---|
| [Frames and Euler angles](notes/01-frames-euler-angles.md) | 4.4 Orientation and position; 1.5 Axes and notation | 1.2–1.4 |
| [6-DOF EOM](notes/02-six-dof-eom.md) | 4.2–4.7 Rigid-body equations | 1.5, ch. 8.2 nonlinear model assembly |
| [Aero and performance review](notes/03-aero-performance-review.md) | ch. 2 (lift synthesis), Appendix aero data | ch. 5 airfoils, wings, downwash |
| [Static stability and trim](notes/04-static-stability-trim.md) | ch. 2 Static stability part 1; ch. 3 part 2 (lateral) | ch. 9 |
| [Linearization](notes/05-linearization.md) | 4.8–4.10 Small-disturbance theory; ch. 5 Stability derivatives | ch. 6, 8.1, 10.2–10.3 |
| [Eigenvalues](notes/06-linear-systems-eigen.md) | 6.1 Form of solution | ch. 10 |
| [Longitudinal modes](notes/07-longitudinal-modes.md) | 6.2–6.5 (747 longitudinal modes and approximations) | 10.7 |
| [Lateral modes](notes/08-lateral-modes.md) | 6.7–6.8 (747 lateral modes and approximations) | 10.7 |
| [Transfer functions](notes/09-transfer-functions.md) | ch. 7 Response to actuation of controls, open loop | 10.4 |
| [Stability augmentation](notes/10-stability-augmentation.md) | ch. 8 | ch. 11 |
| [AFCS design](notes/11-afcs-design.md) | ch. 8 | ch. 12 (incl. ILS couplers), ch. 13 pilot crossover model |

[TODO: Etkin chapter numbers above ch. 7 and Schmidt chapter 9 title were not visible in the extracted table of contents; confirm against the books]

## Lecture notes (course folder: Class Notes)

| File | Used on |
|---|---|
| Lesson_Aircraft_Linear_Dynamic_Models.pdf | linearization |
| Linear_Systems_Analysis_2.pdf | eigenvalues; decoupled $A_{long}$, $A_{lat}$; $M_{\dot\alpha}$ |
| Transfer Functions.pdf | transfer functions; phugoid approximation; lateral mode shapes |
| Lateral Modes.pdf | lateral modes |
| Lateral Mode Approximations.pdf | lateral approximations |
| Stability Augmentation II.pdf | yaw damper, washout, ARI |
| Intro to AFCS Design.pdf | cascaded control, altitude hold, DC-8 roll controller |
| MATLAB Tutorial.pdf | not summarized |

## Handouts (course folder: Handouts)

6DOF_EOM_Summary · Aerodynamic Stability Derivatives · Airfoil and Wing Aerodynamics · Back Side of the Power Curve · Elevator Control Power and Static Margin · Example Problem – Euler Angles (+ solution) · Example Problem – Mass Center and Moment of Inertia · Example_Problem_LoadFactor · Five Steps for Linearizing a Nonlinear ODE · Handout – Angular Velocity Addition · Handout – Rotations · Lesson_alpha_dot_perturbations · Longitudinal Modes Boeing 747 · Moment of Inertia Handout · Videos_for_flight_modes

## Assignments not yet folded into the notes

Homework 1–6 solutions, Exam 1 and Exam 2 solutions, HW6 flight-data files (phugoid and Dutch roll `.mat`/`.csv`), `hw5q2.m` (F-5A longitudinal eigenvalues), `HW6_solution.m`.

[TODO: pull worked exam problems into the problem sets]
