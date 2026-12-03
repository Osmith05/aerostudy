---
status: draft
sources: Anderson 6e ch. 2 (2.3–2.17, 2.18 summary)
---

# Governing equations of fluid motion

Three physical laws, applied to a fluid, give every equation in the rest of the course:

| Law | Equation | Unknowns it governs |
|---|---|---|
| Mass is conserved | continuity | $\rho$, $\mathbf V$ |
| $\mathbf F = m\mathbf a$ | momentum | $p$, $\mathbf V$ (and $\tau$) |
| Energy is conserved | energy | $e$ or $T$ |

Plus an equation of state ($p = \rho RT$) to close the system. Each can be written for a **finite control volume** (integral form, good for overall forces and duct flows) or an **infinitesimal element** (differential form, good for field solutions).

## Substantial derivative

$$
\frac{D}{Dt} \equiv \underbrace{\frac{\partial}{\partial t}}_{\text{local}} + \underbrace{(\mathbf V\cdot\nabla)}_{\text{convective}} \qquad (2.109)
$$

Means :: Rate of change seen by a fluid element moving with the flow. Local part: change at a fixed point (unsteadiness). Convective part: change because the element moves into a region with different properties.
Apply :: A steady flow can still accelerate fluid elements (flow speeding up over an airfoil): $\partial/\partial t = 0$ but $D\mathbf V/Dt \ne 0$.

## Continuity

$$
\frac{\partial}{\partial t}\iiint_V \rho\,dV + \oiint_S \rho\mathbf V\cdot d\mathbf S = 0 \qquad (2.48)
\qquad\Longleftrightarrow\qquad
\frac{\partial\rho}{\partial t} + \nabla\cdot(\rho\mathbf V) = 0 \qquad (2.52)
$$

Assumes :: Nothing; holds for any flow, viscous or not, steady or not.
Means :: Mass flowing out of a volume equals the rate of mass loss inside it.
Apply :: Steady flow in a duct or stream tube: $\rho_1 V_1 A_1 = \rho_2 V_2 A_2$. Incompressible: $\nabla\cdot\mathbf V = 0$, so $V_1 A_1 = V_2 A_2$.

$\nabla\cdot\mathbf V$ is physically the time rate of change of the volume of a fluid element per unit volume. Zero divergence = elements do not change volume = incompressible.

## Momentum

$$
\frac{\partial}{\partial t}\iiint_V \rho\mathbf V\,dV + \oiint_S(\rho\mathbf V\cdot d\mathbf S)\mathbf V = -\oiint_S p\,d\mathbf S + \iiint_V\rho\mathbf f\,dV + \mathbf F_{viscous} \qquad (2.64)
$$

$$
\rho\frac{Du}{Dt} = -\frac{\partial p}{\partial x} + \rho f_x + (\mathcal F_x)_{viscous} \qquad (2.113a)
$$

Assumes :: General. Dropping the viscous term gives the **Euler equations** (inviscid).
Means :: Momentum flux out of the control volume plus its rate of increase inside equals pressure force + body force + viscous force.
Apply :: Integral form gives forces without knowing the flow inside the CV. Example (2.6): drag of a 2D body from a wake survey:

$$
D' = \int_a^b \rho_2 u_2(u_1 - u_2)\,dy \qquad \text{(incompressible, uniform } p \text{ at inflow and outflow)}
$$

The momentum deficit in the wake equals drag. Used in wind tunnels with a wake rake behind an airfoil.

## Energy

$$
\rho\frac{D(e + V^2/2)}{Dt} = \rho\dot q - \nabla\cdot(p\mathbf V) + \rho(\mathbf f\cdot\mathbf V) + \dot Q'_{viscous} + \dot W'_{viscous} \qquad (2.114)
$$

Means :: Rate of change of internal + kinetic energy of an element = heat added + work done by pressure, body forces and viscous stresses.
Apply :: For steady, adiabatic, inviscid flow it collapses to $h + V^2/2 =$ const along a streamline (see [compressible basics](07-compressible-basics.md)). For incompressible flow the energy equation decouples and is not needed to find velocity and pressure.

## Kinematic tools

### Streamlines, pathlines, streaklines

Streamline :: curve tangent to the velocity vector everywhere: $d\mathbf s\times\mathbf V = 0$ (2.115).
Pathline :: path traced by one fluid element over time.
Streakline :: locus of all elements that passed through one point (smoke or dye filament).

For **steady** flow all three are the same curve.

### Vorticity and circulation

$$
\boldsymbol\xi = \nabla\times\mathbf V = 2\boldsymbol\omega \qquad (2.129)
$$

$$
\Gamma \equiv -\oint_C \mathbf V\cdot d\mathbf s = -\iint_S(\nabla\times\mathbf V)\cdot d\mathbf S \qquad (2.136),\ (2.137)
$$

Means :: Vorticity is twice the local angular velocity of a fluid element. Circulation is the line integral of velocity around a closed curve; Stokes' theorem ties it to the vorticity inside. Anderson's sign convention: **positive $\Gamma$ is clockwise**.
Apply :: $\nabla\times\mathbf V = 0$ → **irrotational** flow. Lift per unit span is $\rho V_\infty\Gamma$ ([Kutta-Joukowski](04-potential-flow.md)), so a lifting airfoil must have circulation even if the flow around it is irrotational everywhere except at a vortex sheet.

Uniform flow outside a boundary layer is irrotational; viscous effects (boundary layers, wakes) create vorticity.

### Stream function and velocity potential

| | Stream function $\psi$ | Velocity potential $\phi$ |
|---|---|---|
| Exists when | 2D flow (rotational or not); $\psi$ for incompressible, $\bar\psi$ for compressible | irrotational flow (2D or 3D) |
| Definition (cartesian) | $u = \partial\psi/\partial y$, $v = -\partial\psi/\partial x$ (2.150) | $u = \partial\phi/\partial x$, $v = \partial\phi/\partial y$, $\mathbf V = \nabla\phi$ (2.154) |
| Polar | $V_r = \frac1r\frac{\partial\psi}{\partial\theta}$, $V_\theta = -\frac{\partial\psi}{\partial r}$ (2.151) | $V_r = \frac{\partial\phi}{\partial r}$, $V_\theta = \frac1r\frac{\partial\phi}{\partial\theta}$ (2.157) |
| Constant value means | streamline | equipotential line |
| Difference between two lines | volume flow rate between streamlines | — |

For 2D irrotational flow both exist, and lines of constant $\psi$ and constant $\phi$ are perpendicular.

> [!KEY]
> "Potential flow" = irrotational flow, where $\mathbf V = \nabla\phi$. If it is also incompressible, $\nabla\cdot\mathbf V = 0$ gives Laplace's equation $\nabla^2\phi = 0$: linear, so solutions can be superposed. That is the basis of chapters 3–6.
