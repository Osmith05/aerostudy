---
status: draft
sources: Anderson 6e ch. 15 (15.2–15.7, 15.8 summary), ch. 16 (16.2–16.4, 16.5 summary)
---

# Viscous flow: Navier-Stokes and Couette flow

## What viscosity adds

Two effects with drag consequences:

| Effect | Drag it causes |
|---|---|
| Shear stress at the wall | skin friction drag $D_f$ |
| Flow separation (adverse pressure gradient + friction) | pressure drag $D_p$ (form drag) |

Transition from laminar to turbulent flow **raises** $D_f$ and usually **lowers** $D_p$ (turbulent boundary layers separate later). Viscosity also brings aerodynamic heating through conduction and dissipation.

No-slip condition: at a solid wall the fluid velocity equals the wall velocity; with temperature-jump neglected, fluid temperature at the wall equals wall temperature.

## Transport properties

$$
\tau_{yx} = \mu\frac{\partial u}{\partial y},\qquad \dot q_y = -k\frac{\partial T}{\partial y}
$$

Assumes :: Newtonian fluid (stress linear in strain rate); Fourier conduction.
Means :: Shear comes from velocity gradients, heat flux from temperature gradients. $\mu$ and $k$ are gas properties that depend on temperature (in gases they **rise** with $T$).
Apply :: Sutherland's law for air:

$$
\frac{\mu}{\mu_0} = \left(\frac{T}{T_0}\right)^{3/2}\frac{T_0 + 110}{T + 110},\qquad \mu_0 = 1.7894\times10^{-5}\ \text{kg/(m·s) at } T_0 = 288\ \text{K}
$$

Prandtl number $Pr = \mu c_p/k \approx 0.71$ for air, nearly constant up to about 800 K. It compares momentum diffusion to heat diffusion.

## Navier-Stokes equations

$$
\rho\frac{Du}{Dt} = -\frac{\partial p}{\partial x} + \frac{\partial\tau_{xx}}{\partial x} + \frac{\partial\tau_{yx}}{\partial y} + \frac{\partial\tau_{zx}}{\partial z} \qquad (15.18a)
$$

$$
\tau_{xy} = \mu\left(\frac{\partial v}{\partial x} + \frac{\partial u}{\partial y}\right),\qquad
\tau_{xx} = \lambda(\nabla\cdot\mathbf V) + 2\mu\frac{\partial u}{\partial x}
$$

plus the $y$, $z$ equations and the viscous energy equation (15.26), which adds conduction ($\nabla\cdot k\nabla T$) and work of the shear stresses. Stokes' hypothesis: $\lambda = -\tfrac23\mu$.

Assumes :: Continuum, Newtonian fluid. That is all: these are the complete equations for aerodynamics.
Means :: Momentum of a fluid element changes because of pressure gradients and gradients of viscous stress.
Apply :: Exact analytical solutions exist only for simple geometries (Couette, Poiseuille, Stokes problems). Practical flows: simplify (boundary-layer equations) or solve numerically (CFD, [ch. 20 notes](14-boundary-layers.md)).

### Similarity parameters

Nondimensionalizing the equations exposes the parameters a viscous compressible flow depends on:

$$
\gamma,\quad M_\infty,\quad Re_\infty = \frac{\rho_\infty V_\infty c}{\mu_\infty},\quad Pr_\infty = \frac{\mu_\infty c_p}{k_\infty}
$$

Two flows over geometrically similar bodies with the same four values are dynamically similar, including skin friction and heat transfer.

## Couette flow (ch. 16)

Flow between two infinite parallel plates a distance $D$ apart, lower plate fixed, upper plate moving at $u_e$; no pressure gradient. The simplest viscous flow with friction, heat transfer and dissipation all present.

### Velocity and shear

$$
u = u_e\frac{y}{D} \;\;(16.6),\qquad \tau = \mu\frac{u_e}{D} \;\;(16.9)
$$

Assumes :: Steady, fully developed, incompressible (constant properties), $dp/dx = 0$.
Means :: Linear profile; shear stress is the same everywhere across the gap (true also in the compressible case, where the profile is no longer linear).
Apply :: Lubricated bearings, viscometers. Air, $u_e = 10$ m/s, $D = 1$ mm: $\tau = 1.789\times10^{-5}(10)/0.001 = 0.179$ N/m².

### Temperature and heat transfer

With viscous dissipation, constant properties:

$$
T = T_w + (T_e - T_w)\frac yD + \frac{Pr\,u_e^2}{2c_p}\frac yD\left(1 - \frac yD\right)
$$

The dissipation term is a parabola: friction heats the fluid in the middle of the gap.

Heat flux to the lower wall:

$$
\dot q_w = \frac{k}{D}(T_e - T_w) + \frac{\mu u_e^2}{2D}
$$

### Adiabatic wall temperature and recovery factor

If the lower wall is insulated ($\dot q_w = 0$), it heats up to the **adiabatic wall temperature**:

$$
h_{aw} = h_e + r\frac{u_e^2}{2} \;\;(16.46a),\qquad r = \frac{T_{aw} - T_e}{T_0 - T_e} \;\;(16.49)
$$

For Couette flow $r = Pr$. (For a flat-plate laminar boundary layer $r = \sqrt{Pr} = 0.84$; turbulent $r \approx Pr^{1/3} = 0.89$.)

Means :: An insulated surface in a fast flow does not reach the full total temperature; it reaches $T_e$ plus the fraction $r$ of the kinetic temperature rise.
Apply :: A wall cooler than $T_{aw}$ receives heat; warmer than $T_{aw}$ loses it. The driving potential for heat transfer in high-speed flow is $T_{aw} - T_w$, not $T_e - T_w$. Also the reason total-temperature probes have a recovery factor ([FTE air data](#/c/fte/atmosphere-airspeed)).

### Reynolds analogy

$$
\frac{C_H}{c_f} = \frac{1}{2}Pr^{-1}\ \text{(Couette, (16.59))},\qquad
C_H = \frac{\dot q_w}{\rho_eu_e(h_{aw} - h_w)},\quad c_f = \frac{\tau_w}{\frac12\rho_eu_e^2}
$$

Means :: Heat transfer and skin friction come from the same diffusion processes, so knowing one gives the other. Flat-plate laminar boundary layer: $C_H/c_f = \tfrac12 Pr^{-2/3}$.
Apply :: Estimate aerodynamic heating from a skin-friction estimate (or vice versa). High skin friction (turbulent) means high heating.

## Compressible Couette flow

Properties vary with temperature, so the equations are nonlinear and solved numerically (shooting method or time-dependent finite differences, 16.4). Results: shear still constant across the gap; velocity profile no longer linear; strong dissipation heating at high $u_e$; $r = Pr$ and the Reynolds analogy still hold when $Pr$ is constant.
