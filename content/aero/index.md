# Aerodynamics

Self-study review built on Anderson, *Fundamentals of Aerodynamics*, 6th ed. (McGraw-Hill, 2017), chapters 1–20.

The goal of these pages is not to rederive everything. For each core equation they record four things:

Equation :: the result, with Anderson's equation number where it was checked against the chapter.
Assumes :: the conditions under which it is valid. Most mistakes in aero come from using an equation outside these.
Means :: what it says physically, in one or two lines.
Apply :: how to use it: what you need to know, what you get, typical numbers, common traps.

## The structure of the subject

Aerodynamics splits along two questions: is viscosity important, and is density changing? Each branch has its own equations, and most of them are the general equations with terms dropped.

```mermaid
flowchart TB
  NS["Navier-Stokes + energy + state<br/>(ch. 2, 15)"] -->|"drop viscosity, conduction"| EU["Euler equations<br/>inviscid"]
  NS -->|"thin layer near wall,<br/>high Re"| BL["Boundary-layer equations<br/>(ch. 17–19)"]
  EU -->|"ρ = const"| INC["Inviscid incompressible"]
  EU -->|"ρ varies"| COMP["Inviscid compressible"]
  INC -->|"irrotational"| LAP["Laplace ∇²φ = 0<br/>potential flow (ch. 3)"]
  LAP --> AF["Thin airfoil theory (ch. 4)"]
  LAP --> FW["Lifting line (ch. 5)"]
  COMP --> ISO["Isentropic relations,<br/>total conditions (ch. 7–8)"]
  COMP --> SH["Shock and expansion<br/>waves (ch. 8–9)"]
  COMP --> Q1D["Quasi-1D ducts (ch. 10)"]
  COMP -->|"small perturbations"| LIN["Linearized potential:<br/>Prandtl-Glauert,<br/>supersonic thin airfoil (ch. 11–12)"]
  COMP -->|"M ≫ 1"| HYP["Newtonian (ch. 14)"]
```

## Topics

1. [Forces, coefficients and similarity](notes/01-fundamentals.md) (ch. 1)
2. [Governing equations of fluid motion](notes/02-governing-equations.md) (ch. 2)
3. [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) (ch. 3.1–3.6)
4. [Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md) (ch. 3.7–3.17, ch. 6)
5. [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) (ch. 4)
6. [Finite wings: lifting-line theory](notes/06-finite-wings.md) (ch. 5)
7. [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) (ch. 7)
8. [Speed of sound and normal shocks](notes/08-normal-shocks.md) (ch. 8)
9. [Oblique shocks and expansion waves](notes/09-oblique-waves.md) (ch. 9)
10. [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) (ch. 10)
11. [Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md) (ch. 11)
12. [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) (ch. 12–14)
13. [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) (ch. 15–16)
14. [Boundary layers and skin friction](notes/14-boundary-layers.md) (ch. 17–20)

## Review

- [Which equation applies?](equation-map.md): decision chart from flow conditions to the right equation
- [Formula sheet](formulas.md) · [Key concepts](concepts.md) · [Flashcards](flashcards.md)
- Practice: [Set 1: incompressible](problems/ps1-incompressible.md) · [Set 2: compressible](problems/ps2-compressible.md) · [Set 3: viscous](problems/ps3-viscous.md)
- [Sources and chapter map](sources.md)

## Links to the other courses

- Airspeed measurement and the standard atmosphere in flight test: [FTE: atmosphere and airspeeds](#/c/fte/atmosphere-airspeed), [FTE: pitot-static](#/c/fte/pitot-static).
- Drag polar, lift-curve slope and static stability: [AFD: aero review](#/c/afd/aero-performance-review), [AFD: static stability](#/c/afd/static-stability-trim).
