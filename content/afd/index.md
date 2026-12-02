# AE 4531 Aircraft Flight Dynamics

Spring 2026 · Georgia Tech · lecture notes by Dr. Jonathan Rogers

The course builds one chain of models: nonlinear rigid-body equations → trim → linear state-space model → modes and transfer functions → feedback design.

```mermaid
flowchart LR
  A["Frames and<br/>Euler angles"] --> B["6-DOF EOM"]
  B --> C["Static stability<br/>and trim"]
  B --> D["Linearize:<br/>A, B matrices"]
  C --> D
  D --> E["Eigen-analysis:<br/>longitudinal and<br/>lateral modes"]
  D --> F["Transfer<br/>functions"]
  E --> G["Stability<br/>augmentation"]
  F --> G
  G --> H["Autopilots<br/>(AFCS)"]
```

## Topics

1. [Reference frames and Euler angles](notes/01-frames-euler-angles.md)
2. [Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md)
3. [Aerodynamics and performance review](notes/03-aero-performance-review.md)
4. [Static stability, trim and control power](notes/04-static-stability-trim.md)
5. [Linearization and stability derivatives](notes/05-linearization.md)
6. [Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md)
7. [Longitudinal modes](notes/07-longitudinal-modes.md)
8. [Lateral-directional modes](notes/08-lateral-modes.md)
9. [Transfer functions and time response](notes/09-transfer-functions.md)
10. [Stability augmentation](notes/10-stability-augmentation.md)
11. [Autopilot (AFCS) design](notes/11-afcs-design.md)

## Review

- [Formula sheet](formulas.md) · [Key concepts](concepts.md) · [Flashcards](flashcards.md)
- Practice: [Set 1](problems/ps1-kinematics-eom.md) · [Set 2](problems/ps2-modes-response.md)
- [Sources and textbook map](sources.md)

## Coverage gaps

The Class Notes folder has the lectures from linear dynamic models onward. Earlier lectures (kinematics, EOM derivation, static stability, stability derivative estimation) and Stability Augmentation I are written here from the handouts and Etkin & Reid, and are marked where the course version still needs checking.
