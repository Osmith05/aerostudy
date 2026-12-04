# Which equation applies?

Most aerodynamics errors come from using an equation outside its assumptions. Work down this chart from the flow conditions to the right tool, then check the assumptions table. Symbols are defined on each topic page and collected in [Glossary and symbols](glossary.md).

## Decision chart

```mermaid
flowchart TB
  START(["What do you need?"]) --> Q1{"Inside a boundary layer<br/>or wake? Need drag<br/>from friction or heating?"}
  Q1 -- "yes" --> VIS{"Laminar or<br/>turbulent?"}
  VIS -- "laminar" --> BLAS["Blasius: cf = 0.664/√Re_x,<br/>δ = 5x/√Re_x"]
  VIS -- "turbulent" --> TURB["Cf = 0.074/Re^0.2,<br/>δ = 0.37x/Re^0.2"]
  BLAS --> HS{"M_e high or<br/>T_w ≠ T_e?"}
  TURB --> HS
  HS -- "yes" --> REFT["reference temperature T*"]
  Q1 -- "no: outer inviscid flow" --> Q2{"M < 0.3 ?"}
  Q2 -- "yes: incompressible" --> Q3{"Lift on a wing<br/>or airfoil?"}
  Q3 -- "airfoil (2D)" --> TAT["thin airfoil theory<br/>cl = 2π(α − α_L=0)"]
  Q3 -- "finite wing" --> LL["lifting line<br/>a = a0/(1 + a0/πAR),<br/>CDi = CL²/πeAR"]
  Q3 -- "pressure / speed<br/>at a point" --> BERN["Bernoulli,<br/>Cp = 1 − (V/V∞)²"]
  Q2 -- "no: compressible" --> Q4{"Shock between the<br/>two points?"}
  Q4 -- "yes, normal" --> NS["normal-shock relations<br/>(M1 only)"]
  Q4 -- "yes, oblique" --> OS["θ-β-M, then normal-shock<br/>relations with M1 sin β"]
  Q4 -- "no" --> Q5{"Geometry?"}
  Q5 -- "duct / nozzle" --> Q1D["A/A* relation +<br/>isentropic ratios"]
  Q5 -- "expansion corner" --> PM["Prandtl-Meyer<br/>θ = ν(M2) − ν(M1)"]
  Q5 -- "thin body, small α" --> Q6{"M∞ range?"}
  Q6 -- "0.3–0.7" --> PG["Prandtl-Glauert /<br/>Karman-Tsien"]
  Q6 -- "0.8–1.2" --> CFD["transonic: no linear theory;<br/>CFD, data"]
  Q6 -- "1.2–5" --> LSUP["linearized supersonic<br/>Cp = 2θ/√(M²−1)"]
  Q6 -- "> 5" --> NEWT["Newtonian<br/>Cp = Cp,max sin²θ"]
  Q5 -- "point property" --> ISEN["isentropic: p0/p, T0/T<br/>from local M"]
```

## Assumption checklist

| Equation | Inviscid | Incompressible | Irrotational | Isentropic | Steady | Other |
|---|---|---|---|---|---|---|
| Continuity, momentum, energy (integral) | — | — | — | — | — | none: always valid |
| Bernoulli $p + \frac12\rho V^2$ = const | ✓ | ✓ | along a streamline unless irrotational | — | ✓ | no body force |
| $C_p = 1 - (V/V_\infty)^2$ | ✓ | ✓ | ✓ | — | ✓ | |
| Laplace $\nabla^2\phi = 0$ | ✓ | ✓ | ✓ | — | — | |
| Kutta-Joukowski $L' = \rho V\Gamma$ | ✓ | ✓ | outside the body | — | ✓ | 2D closed body |
| Thin airfoil theory | ✓ | ✓ | ✓ | — | ✓ | thin, small $\alpha$, attached flow |
| Lifting line | ✓ | ✓ | ✓ | — | ✓ | $AR \gtrsim 4$, unswept |
| $T_0/T = 1 + \frac{\gamma-1}2M^2$ | — | — | — | adiabatic is enough | ✓ | calorically perfect gas |
| $p_0/p$, $\rho_0/\rho$ ratios | ✓ | — | — | ✓ | ✓ | calorically perfect gas |
| Normal / oblique shock relations | ✓ outside the shock | — | — | across the shock: **no** | ✓ | adiabatic, cal. perfect gas |
| Prandtl-Meyer | ✓ | — | ✓ | ✓ | ✓ | 2D, supersonic |
| $A/A^*$ relation | ✓ | — | — | ✓ | ✓ | quasi-1D |
| Prandtl-Glauert | ✓ | — | ✓ | ✓ | ✓ | thin, small $\alpha$, $M_\infty \lesssim 0.7$ |
| Linearized supersonic | ✓ | — | ✓ | ✓ (weak waves) | ✓ | thin, small $\theta$, $1.2 < M < 5$ |
| Newtonian | ✓ | — | — | — | ✓ | $M\to\infty$; best on blunt surfaces |
| Boundary-layer equations | **viscous** | — | — | — | ✓ | $\delta \ll c$, high $Re$, attached |
| Blasius results | viscous | ✓ | — | — | ✓ | laminar, flat plate, $dp/dx = 0$ |

## Common traps

| Trap | Correct approach |
|---|---|
| Bernoulli for a pitot tube at $M = 0.6$ | compressible subsonic pitot (8.74) |
| Isentropic $p_0/p$ with a pitot reading at $M = 2$ | Rayleigh pitot (8.80): the probe is behind a normal shock |
| Using $p_0$ upstream of a shock downstream of it | $p_0$ drops across shocks; only $T_0$ carries through |
| 2D $c_l = 2\pi\alpha$ for a finite wing | reduce the slope with lifting line or Helmbold |
| $\alpha$ in degrees in $2\pi\alpha$ or $4\alpha/\sqrt{M^2-1}$ | radians |
| Prandtl-Glauert at $M = 0.9$ | transonic: linear theory invalid |
| Laminar $C_f$ at $Re = 10^7$ | almost certainly turbulent; check $Re_{x,cr}$ |
| Inviscid theory for drag of a subsonic body | zero by d'Alembert; drag is viscous (plus induced for finite wings) |
| Lifting line on a delta or low-AR wing | lifting surface / vortex lattice, Helmbold for low AR |
