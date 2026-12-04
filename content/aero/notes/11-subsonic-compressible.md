---
status: draft
sources: Anderson 6e ch. 11 (11.2–11.9, 11.15 summary; Example 11.3)
---

# Subsonic compressible flow and transonic drag


## Key terms

Perturbation velocity :: the small change $\hat u$, $\hat v$ that a thin body adds to the uniform freestream.
Linearized theory :: dropping products of small perturbation terms so the governing equation becomes linear and solvable.
Transonic :: the speed range (roughly $0.8 < M_\infty < 1.2$) where subsonic and supersonic regions exist together around the body.
Compressibility correction :: a rule (Prandtl-Glauert, Karman-Tsien, Laitone) that converts low-speed $C_p$ or $c_l$ data to a higher subsonic Mach number.
Critical Mach number :: $M_{cr}$, the freestream Mach number at which the local flow first reaches $M = 1$ somewhere on the body.
Drag-divergence Mach number :: $M_{dd}$, the freestream Mach number at which drag starts to rise steeply.
Supersonic pocket :: the region of locally supersonic flow over the upper surface of an airfoil above $M_{cr}$, usually ended by a shock.
Supercritical airfoil :: an airfoil with a flat upper surface and aft camber designed to keep that shock weak.
Area rule :: shaping an aircraft so its total cross-sectional area changes smoothly from nose to tail, to cut transonic wave drag.
CFD :: computational fluid dynamics; solving the flow equations numerically on a grid.

## Velocity potential equation

For steady, irrotational, isentropic 2D flow, combining continuity, momentum and energy gives one equation for $\phi$:

$$
\left[1 - \frac{1}{a^2}\left(\frac{\partial\phi}{\partial x}\right)^2\right]\frac{\partial^2\phi}{\partial x^2}
+ \left[1 - \frac{1}{a^2}\left(\frac{\partial\phi}{\partial y}\right)^2\right]\frac{\partial^2\phi}{\partial y^2}
- \frac{2}{a^2}\frac{\partial\phi}{\partial x}\frac{\partial\phi}{\partial y}\frac{\partial^2\phi}{\partial x\,\partial y} = 0 \qquad (11.12)
$$

Where:
+ $\phi$: velocity potential, with $u = \partial\phi/\partial x$, $v = \partial\phi/\partial y$ (m²/s)
+ $a$: local speed of sound (m/s)

with $a^2 = a_0^2 - \frac{\gamma-1}{2}\left(\phi_x^2 + \phi_y^2\right)$ (11.13), where $a_0$ is the stagnation speed of sound and $\phi_x$, $\phi_y$ are shorthand for $\partial\phi/\partial x$, $\partial\phi/\partial y$.

Assumes :: Irrotational, isentropic (no strong shocks), steady, inviscid.
Means :: Exact but nonlinear; no general analytical solution. Solved numerically (full-potential codes) or simplified.

## Linearized (small-perturbation) equation

Write $\mathbf V = (V_\infty + \hat u, \hat v)$ with $\hat u, \hat v \ll V_\infty$ and $\phi = V_\infty x + \hat\phi$:

$$
(1 - M_\infty^2)\frac{\partial^2\hat\phi}{\partial x^2} + \frac{\partial^2\hat\phi}{\partial y^2} = 0 \qquad (11.18)
$$

Where:
+ $\hat\phi$: perturbation velocity potential, with $\hat u = \partial\hat\phi/\partial x$, $\hat v = \partial\hat\phi/\partial y$
+ $\hat u$, $\hat v$: perturbation velocities in $x$ (freestream direction) and $y$ (m/s)
+ $M_\infty$: freestream Mach number

Assumes :: Slender body at small angle of attack (small perturbations). Valid for $0 \le M_\infty \le 0.8$ and $1.2 \le M_\infty \le 5$. Fails in the **transonic** range (terms neglected become large near $M = 1$) and in the **hypersonic** range.
Means :: Linear, so it can be solved by transformation. Subsonic: **elliptic** (like Laplace with a stretched $x$; a disturbance is felt everywhere). Supersonic: **hyperbolic** (wave equation; a disturbance is felt only downstream, inside its Mach lines).

Linearized pressure coefficient (both regimes):

$$
C_p = -\frac{2\hat u}{V_\infty}
$$

Where:
+ $C_p$: pressure coefficient
+ $V_\infty$: freestream speed (m/s)

## Prandtl-Glauert rule

Stretching $y$ by $\beta = \sqrt{1 - M_\infty^2}$ turns (11.18) into Laplace's equation for an affinely related incompressible flow. Result:

$$
C_p = \frac{C_{p,0}}{\sqrt{1 - M_\infty^2}} \;\;(11.51),\qquad
c_l = \frac{c_{l,0}}{\sqrt{1 - M_\infty^2}} \;\;(11.52),\qquad
c_m = \frac{c_{m,0}}{\sqrt{1 - M_\infty^2}} \;\;(11.53)
$$

Where:
+ $C_p$, $c_l$, $c_m$: compressible pressure, lift and moment coefficients at $M_\infty$
+ $C_{p,0}$, $c_{l,0}$, $c_{m,0}$: incompressible values for the same airfoil and $\alpha$
+ $\beta = \sqrt{1 - M_\infty^2}$: Prandtl-Glauert factor (not the shock angle)

Assumes :: Thin airfoil, small $\alpha$, linearized subsonic flow ($M_\infty \lesssim 0.7$ for good accuracy); subscript 0 = incompressible value for the same airfoil and $\alpha$.
Means :: Compressibility amplifies pressure coefficients, lift and moment by $1/\beta$. Lift slope grows with $M_\infty$.
Apply :: Correct low-speed data to higher subsonic Mach. An airfoil with $c_{l,0} = 0.5$ at $M_\infty = 0.7$: $c_l = 0.5/0.714 = 0.70$. Underpredicts the effect near $M = 0.7$–$0.8$; blows up at $M = 1$.

### Improved corrections

$$
\text{Karman-Tsien: } C_p = \frac{C_{p,0}}{\sqrt{1 - M_\infty^2} + \left[\dfrac{M_\infty^2}{1 + \sqrt{1 - M_\infty^2}}\right]\dfrac{C_{p,0}}{2}} \qquad (11.54)
$$

Where:
+ $C_{p,0}$: incompressible pressure coefficient at the same point

$$
\text{Laitone: } C_p = \frac{C_{p,0}}{\sqrt{1 - M_\infty^2} + \left[\dfrac{M_\infty^2\left(1 + \frac{\gamma-1}{2}M_\infty^2\right)}{2\sqrt{1 - M_\infty^2}}\right]C_{p,0}} \qquad (11.55)
$$

Where:
+ $\gamma$: ratio of specific heats

Means :: Include some nonlinear effect; they agree better with data than Prandtl-Glauert at higher subsonic $M$. Karman-Tsien is widely used.
Apply :: Correct each point of a $C_p$ distribution, not just the integrated $c_l$.

## Critical Mach number

$M_{cr}$: freestream Mach number at which the flow first reaches $M = 1$ somewhere on the body (at the point of minimum $C_p$).

Sonic-point pressure coefficient (isentropic flow from freestream to a sonic point):

$$
C_{p,cr} = \frac{2}{\gamma M_\infty^2}\left[\left(\frac{2 + (\gamma-1)M_\infty^2}{\gamma+1}\right)^{\gamma/(\gamma-1)} - 1\right] \qquad (11.59)
$$

Where:
+ $C_{p,cr}$: critical pressure coefficient, the $C_p$ at a point where local $M = 1$
+ $M_\infty$: freestream Mach number

Assumes :: Isentropic flow (no shocks yet), calorically perfect gas.
Means :: For any $M_\infty$, the value $C_p$ must reach for the local flow to be sonic. Depends only on $M_\infty$, not the body.
Apply :: (Anderson Example 11.3) Find the minimum pressure coefficient $C_{p,min}$ at low speed ($C_{p,0}$), scale it with a compressibility correction as $M_\infty$ rises, and find where it meets the $C_{p,cr}$ curve.

![Critical Mach number construction](../img/critical-mach.png "NACA 0012 at zero lift, C_p,0,min = -0.43: Prandtl-Glauert meets the sonic line near M = 0.74. Generated by scripts/make_aero_plots.py.")

NACA 0012 at $\alpha = 0$, $C_{p,0,min} = -0.43$: $M_{cr} \approx 0.74$ (Prandtl-Glauert), 0.72 (Karman-Tsien).

Thinner airfoils have less negative $C_{p,0,min}$ and so higher $M_{cr}$. More lift (higher $\alpha$) lowers it.

## Drag divergence

Above $M_{cr}$ a supersonic pocket forms on the upper surface, terminated by a shock. Drag stays nearly flat until the **drag-divergence Mach number** $M_{dd}$, slightly above $M_{cr}$, where shocks strengthen and cause boundary-layer separation; $c_d$ then rises sharply (wave drag plus shock-induced separation). The drag peak near $M = 1$ is the old "sound barrier".

Ways to raise $M_{dd}$:

| Method | Mechanism |
|---|---|
| Thinner section | less flow acceleration, higher $M_{cr}$ |
| Wing sweep | flow sees the normal component $M_\infty\cos\Lambda$, $\Lambda$ = sweep angle (simple sweep theory) |
| Supercritical airfoil | flatter upper surface → weaker shock in the supersonic pocket; aft camber (cusp) on the lower surface restores lift |
| Area rule | smooth longitudinal distribution of cross-sectional area of the whole aircraft (fuselage "waisted" at the wing) reduces transonic wave drag |

> [!KEY]
> Supercritical airfoils do not raise $M_{cr}$; they raise the gap between $M_{cr}$ and $M_{dd}$ by keeping the shock weak. That buys either higher cruise Mach or a thicker wing (lighter structure, more fuel) at the same Mach.

## CFD for transonic flow

Linear theory cannot handle mixed subsonic/supersonic regions. Transonic airfoils are analyzed with full-potential, Euler, or Navier-Stokes solvers; Anderson shows supercritical airfoil Euler/NS solutions in 11.10.
