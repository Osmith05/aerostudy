---
status: draft
sources: Anderson 6e ch. 17 (17.2–17.5), ch. 18 (18.2–18.7), ch. 19 (19.2–19.5), ch. 20 (20.2–20.5)
---

# Boundary layers and skin friction


## Key terms

Boundary layer :: the thin region next to a surface where viscosity slows the flow from the outer speed $u_e$ to zero at the wall.
Boundary-layer edge :: the outer limit of the boundary layer; quantities there carry subscript $e$.
Displacement thickness :: $\delta^*$, how far the boundary layer pushes the outer flow away from the wall.
Momentum thickness :: $\theta$, a measure of the momentum lost in the boundary layer; directly tied to friction drag.
Shape factor :: $H = \delta^*/\theta$; larger $H$ means a less full profile, closer to separation.
Similarity solution :: a solution where velocity profiles at all $x$ collapse onto one curve when plotted against a scaled coordinate.
Pressure gradient :: $dp/dx$. Favorable: pressure falling downstream. Adverse: pressure rising downstream (promotes separation).
Skin friction coefficient :: local $c_f = \tau_w/q_e$; total $C_f$ = friction drag over a plate divided by $q_e$ times area.
Transition Reynolds number :: $Re_{x,cr}$, the Reynolds number at which the layer turns turbulent.
Eddy viscosity :: $\mu_T$, an added "turbulent viscosity" that models the extra mixing of turbulence.
RANS :: Reynolds-averaged Navier-Stokes; the time-averaged equations used for turbulent CFD.

## Prandtl's boundary-layer idea

At high Reynolds number, viscous effects are confined to a thin layer next to the surface (and the wake). Outside it, the flow is inviscid and the earlier chapters apply. Inside it, the flow drops from $u_e$ (velocity at the boundary-layer edge, m/s) to zero at the wall. $x$ is distance along the surface from the leading edge and $y$ is distance normal to the surface.

## Boundary-layer thicknesses

In the table, $u(y)$ and $\rho(y)$ are local velocity and density inside the layer; $\rho_e$, $u_e$ are their edge values.

| Thickness | Definition | Meaning |
|---|---|---|
| $\delta$ | where $u = 0.99u_e$ | physical edge (somewhat arbitrary) |
| Displacement $\delta^*$ | $\displaystyle\int_0^{\infty}\left(1 - \frac{\rho u}{\rho_eu_e}\right)dy$ (17.3) | distance the outer inviscid flow is pushed away; proportional to the **mass-flow deficit** |
| Momentum $\theta$ | $\displaystyle\int_0^{\infty}\frac{\rho u}{\rho_eu_e}\left(1 - \frac{u}{u_e}\right)dy$ (17.10) | proportional to the **momentum-flow deficit**; tied to drag |

Ordering: $\theta < \delta^* < \delta$. Shape factor $H = \delta^*/\theta$: about 2.59 laminar (Blasius), about 1.3–1.4 turbulent; rises toward separation.

Apply :: Body plus $\delta^*$ is the effective shape the inviscid flow sees (used in viscous-inviscid interaction codes). Momentum thickness at the trailing edge gives the friction drag: for a flat plate (both sides) $D' = 2\rho_eu_e^2\theta_{TE}$, where $D'$ is drag per unit span and $\theta_{TE}$ the momentum thickness at the trailing edge.

## Boundary-layer equations

$$
\frac{\partial(\rho u)}{\partial x} + \frac{\partial(\rho v)}{\partial y} = 0 \;\;(17.28),\qquad
\rho u\frac{\partial u}{\partial x} + \rho v\frac{\partial u}{\partial y} = -\frac{dp_e}{dx} + \frac{\partial}{\partial y}\left(\mu\frac{\partial u}{\partial y}\right) \;\;(17.29)
$$

Where:
+ $u$, $v$: velocity components along and normal to the surface (m/s)
+ $\rho$: density (kg/m³)
+ $p_e(x)$: pressure at the boundary-layer edge, set by the outer inviscid flow (Pa)
+ $\mu$: viscosity (kg/(m·s))

$$
\frac{\partial p}{\partial y} = 0 \;\;(17.30)
$$

plus the energy equation (17.31). Boundary conditions: $u = v = 0$, $h = h_w$ at the wall; $u\to u_e$, $h\to h_e$ at the edge ($h$ = enthalpy, subscript $w$ = wall).

Assumes :: $\delta \ll c$ (thin layer), high $Re$, Mach number not extreme, attached flow. Obtained from Navier-Stokes by an order-of-magnitude analysis.
Means :: (17.30) is the key simplification: pressure is **impressed** on the boundary layer by the outer inviscid flow and is constant through its thickness. The $y$-momentum equation disappears and the equations become parabolic (march downstream).
Apply :: Solve inviscid flow first for $p_e(x)$, $u_e(x)$ → feed into the boundary-layer equations → get wall shear stress $\tau_w$, wall heat flux $\dot q_w$ and $\delta^*$. Breaks down at separation, where the layer is no longer thin.

## Laminar flat plate (Blasius, ch. 18)

With $dp_e/dx = 0$ and constant properties, a similarity variable $\eta = y\sqrt{u_e/(\nu x)}$ ($\nu = \mu/\rho$ = kinematic viscosity, m²/s) reduces the equations to an ODE:

$$
2f''' + ff'' = 0,\qquad f' = \frac{u}{u_e} \qquad (18.15)
$$

Where:
+ $f(\eta)$: nondimensional stream function; primes are derivatives with respect to $\eta$
+ $f'$: velocity profile $u/u_e$

Numerical solution gives:

Here $Re_x = \rho_e u_e x/\mu_e$ and $Re_c$ is the same with $x$ replaced by plate length $c$. Local $c_f$ is at position $x$; total $C_f$ averages the whole plate.

| Quantity | Result | Eq. |
|---|---|---|
| Local skin friction | $c_f = \dfrac{0.664}{\sqrt{Re_x}}$ | (18.20) |
| Total (one side) | $C_f = \dfrac{1.328}{\sqrt{Re_c}}$ | (18.22) |
| Thickness | $\delta = \dfrac{5.0x}{\sqrt{Re_x}}$ | (18.23) |
| Displacement thickness | $\delta^* = \dfrac{1.72x}{\sqrt{Re_x}}$ | (18.26) |
| Momentum thickness | $\theta = \dfrac{0.664x}{\sqrt{Re_x}}$ | (18.28) |

Assumes :: Incompressible, laminar, zero pressure gradient, flat plate, constant properties.
Means :: Laminar layers grow as $\sqrt x$; local shear falls as $1/\sqrt x$ (largest near the leading edge). Average $C_f$ over the plate is twice the local $c_f$ at the trailing edge.
Apply :: $Re_x = \rho_\infty V_\infty x/\mu_\infty$; check it is below transition. Example (Set 3): air at 20 m/s, $x = 0.5$ m: $Re_x = 6.8\times10^5$, $\delta = 3.0$ mm, $\delta^* = 1.04$ mm, $\theta = 0.40$ mm.

## Compressible laminar boundary layer

Compressibility makes the solution depend on edge Mach number $M_e$, Prandtl number $Pr$ and wall-to-edge temperature ratio $T_w/T_e$. Generally compressibility **reduces** $C_f$ and **thickens** $\delta$ (hot, low-density gas near the wall).

### Reference temperature method

Use the incompressible formulas with properties evaluated at a reference temperature $T^*$:

$$
\frac{T^*}{T_e} = 1 + 0.032M_e^2 + 0.58\left(\frac{T_w}{T_e} - 1\right) \qquad (18.53)
$$

Where:
+ $T^*$: reference temperature at which to evaluate properties (K)
+ $T_e$: temperature at the boundary-layer edge (K)
+ $T_w$: wall temperature (K)
+ $M_e$: Mach number at the edge

$$
c_f^* = \frac{0.664}{\sqrt{Re_x^*}},\quad c_f^* = \frac{\tau_w}{\frac12\rho^*u_e^2},\quad Re_x^* = \frac{\rho^*u_ex}{\mu^*} \qquad (18.52)
$$

Where:
+ $\rho^*$, $\mu^*$: density and viscosity evaluated at $T^*$
+ $\tau_w$: wall shear stress (Pa)

$$
C_H^* = \frac{0.332}{\sqrt{Re_x^*}}(Pr^*)^{-2/3},\qquad C_H^* = \frac{\dot q_w}{\rho^*u_e(h_{aw} - h_w)} \qquad (18.55)
$$

Where:
+ $C_H^*$: Stanton number (heat transfer coefficient) based on reference properties
+ $Pr^*$: Prandtl number at $T^*$
+ $\dot q_w$: wall heat flux (W/m²)
+ $h_{aw}$, $h_w$: enthalpy at the adiabatic wall temperature and at the actual wall temperature (J/kg)

[TODO: the extracted chapter summary prints 0.644 in Eq. (18.52); 0.664 matches the Blasius result, so 0.644 is likely a typo in the summary — confirm in Section 18.4]

Assumes :: Flat plate, laminar (turbulent version in ch. 19), perfect gas.
Means :: An engineering shortcut that gets compressible skin friction and heating within a few percent of exact solutions.
Apply :: $\rho^* = p_e/(RT^*)$ (pressure constant across the layer), $\mu^*$ from Sutherland's law at $T^*$. For an adiabatic wall, first find $T_{aw}$ with $r = \sqrt{Pr}$. Meador-Smart is a more recent, more accurate reference-temperature correlation (18.4.1).

### Stagnation-point heating

$\dot q_w \propto 1/\sqrt R$ (18.83), with $R$ the nose radius: a blunt nose has lower heating ([hypersonic notes](12-supersonic-hypersonic.md)).

## Turbulent boundary layers (ch. 19)

No exact theory; results are empirical or from turbulence models.

$$
\delta = \frac{0.37x}{Re_x^{1/5}} \;\;(19.1),\qquad C_f = \frac{0.074}{Re_c^{1/5}} \;\;(19.2)
$$

Where:
+ $\delta$: turbulent boundary-layer thickness at $x$ (m)
+ $C_f$: total skin friction coefficient, one side of a plate of length $c$

Assumes :: Incompressible, fully turbulent from the leading edge, flat plate, roughly $5\times10^5 < Re < 10^7$.
Means :: Turbulent layers grow faster ($x^{4/5}$ vs $x^{1/2}$) and have much higher skin friction. Turbulent mixing carries high-momentum fluid toward the wall: fuller profile, larger wall shear, better resistance to separation.
Apply :: Example (Set 3): 60 m/s, $c = 2$ m: $Re_c = 8.2\times10^6$, turbulent $C_f = 0.0031$ vs laminar 0.00046, almost 7× more.

![Skin friction vs Reynolds number](../img/skin-friction.png "Laminar and turbulent flat-plate skin friction. Generated by scripts/make_aero_plots.py.")

### Transition and mixed flow

Transition Reynolds number $Re_{x,cr}$ is not a property of the fluid: it depends on freestream turbulence, surface roughness, pressure gradient (favorable delays it), wall temperature, and Mach number. Typical engineering value $5\times10^5$ on a flat plate; can range from about $10^5$ to above $3\times10^6$.

For a plate with a laminar run up to $x_{cr}$ and turbulent flow after, a common estimate (each term weighted by its length):

$$
C_f\,c = C_{f,turb}(Re_c)\,c - C_{f,turb}(Re_{x_{cr}})\,x_{cr} + C_{f,lam}(Re_{x_{cr}})\,x_{cr}
$$

Where:
+ $x_{cr}$: transition location (m)
+ $C_{f,turb}(Re)$, $C_{f,lam}(Re)$: turbulent and laminar total skin friction formulas evaluated at that Reynolds number

[TODO: compare with the procedure in Anderson 19.2.3 (prediction of airfoil drag)]

### Turbulence modeling

RANS equations need a model for turbulent stresses. Eddy-viscosity concept: replace $\mu$ by $\mu + \mu_T$ and thermal conductivity $k$ by $k + k_T$ (subscript $T$ = turbulent) in the equations. Baldwin-Lomax (19.3.1) is an algebraic, two-layer (inner/outer) eddy-viscosity model: cheap, works for attached flows, poor for separation.

## Navier-Stokes solutions (ch. 20)

Full NS (or RANS) CFD solutions now handle separated flows, shock/boundary-layer interaction and complete aircraft. Examples in the chapter: rearward-facing step, airfoil at high $\alpha$, complete airplane, shock/boundary-layer interaction.

> [!WARN]
> Accuracy is the open question: results depend on grid resolution and on the turbulence model, and are less reliable for skin friction and heat transfer than for pressure. Validation against experiment is still required (Section 20.4).
