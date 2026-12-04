---
status: draft
sources: Anderson 6e ch. 1 (1.4–1.11, 1.15 summary)
---

# Forces, coefficients and similarity

Every aerodynamic force and moment on a body comes from only two things acting on its surface: **pressure** $p$ (normal to the surface) and **shear stress** $\tau$ (tangent to it). Lift, drag and moment are just different ways of adding them up.


## Key terms

Freestream :: the undisturbed flow far upstream of the body, before the body has any effect on it. Freestream quantities carry the subscript $\infty$ ($V_\infty$, $p_\infty$, $\rho_\infty$).
Relative wind :: the freestream velocity as seen from the body. It points opposite to the body's flight direction.
Chord line :: the straight line from the leading edge (front) to the trailing edge (back) of an airfoil. Its length is the chord $c$.
Angle of attack :: the angle $\alpha$ between the chord line and the relative wind.
Airfoil :: the 2D cross-section shape of a wing. Airfoil results are "per unit span", marked with a prime ($L'$, $D'$, $M'$).
Span :: the tip-to-tip length of a wing, $b$.
Dynamic pressure :: $q_\infty = \frac12\rho_\infty V_\infty^2$, the kinetic energy per unit volume of the freestream. Used to make forces dimensionless.
Viscosity :: a fluid's resistance to shearing; it produces shear stress where the velocity changes across the flow. Symbol $\mu$.
Boundary layer :: the thin layer of air next to a surface where viscosity slows the flow from freestream speed down to zero at the wall.
Similarity parameter :: a dimensionless group (like Mach or Reynolds number) that must match between two flows for their force coefficients to match.

## Fundamental variables

| Quantity | Definition | Note |
|---|---|---|
| Pressure $p$ | normal force per unit area from molecular impacts | point property; acts equally in all directions at a point |
| Density $\rho$ | mass per unit volume | point property |
| Temperature $T$ | proportional to mean molecular kinetic energy | sets speed of sound |
| Flow velocity $\mathbf V$ | velocity of a fluid element passing a point | vector field |
| Shear stress $\tau$ | tangential force per unit area | from velocity gradients (viscosity) |

## Resolving forces

The resultant force $R$ can be split two ways:

| Frame | Components |
|---|---|
| Relative wind ($V_\infty$) | lift $L$ ⊥ $V_\infty$, drag $D$ ∥ $V_\infty$ |
| Body (chord) | normal $N$ ⊥ chord, axial $A$ ∥ chord |

$$
L = N\cos\alpha - A\sin\alpha, \qquad D = N\sin\alpha + A\cos\alpha \qquad \text{(1.1), (1.2)}
$$

Where:
+ $L$: lift, force component perpendicular to $V_\infty$ (N)
+ $D$: drag, force component parallel to $V_\infty$ (N)
+ $N$: normal force, perpendicular to the chord line (N)
+ $A$: axial force, parallel to the chord line (N)
+ $\alpha$: angle of attack (rad or deg)

Assumes :: Nothing beyond geometry; exact for any $\alpha$.
Means :: Lift and drag are the body-axis forces rotated by angle of attack.
Apply :: Wind-tunnel balances and pressure taps give $N$ and $A$ (body frame); rotate to get $L$, $D$. At small $\alpha$, $L \approx N$ but $D \ne A$: even a small $N\sin\alpha$ is a large part of drag.

### Integrating pressure and shear

For a 2D body, with $C_p$ and $c_f$ on the upper (u) and lower (l) surfaces:

$$
c_n = \frac1c\left[\int_0^c (C_{p,l} - C_{p,u})\,dx + \int_0^c\left(c_{f,u}\frac{dy_u}{dx} + c_{f,l}\frac{dy_l}{dx}\right)dx\right] \qquad (1.15)
$$

Where:
+ $c_n$: normal force coefficient, $N'/(q_\infty c)$ (dimensionless)
+ $c$: chord length (m)
+ $x$: distance along the chord from the leading edge (m)
+ $C_{p,u}$, $C_{p,l}$: pressure coefficient on the upper and lower surface
+ $c_{f,u}$, $c_{f,l}$: skin friction coefficient on the upper and lower surface
+ $y_u(x)$, $y_l(x)$: upper and lower surface shape (height above the chord line, m); $dy/dx$ is the local surface slope

$$
c_l = c_n\cos\alpha - c_a\sin\alpha, \qquad c_d = c_n\sin\alpha + c_a\cos\alpha \qquad (1.18),\ (1.19)
$$

Where:
+ $c_l$, $c_d$: section (2D) lift and drag coefficients
+ $c_a$: axial force coefficient, $A'/(q_\infty c)$

Means :: Normal force is mostly the pressure difference between the lower and upper surface; skin friction contributes only through surface slope.
Apply :: Measured $C_p$ distribution → integrate $C_{p,l} - C_{p,u}$ over $x/c$ → $c_n \approx c_l$. This is how lift is obtained from a row of pressure taps.

## Coefficients

$$
C_L = \frac{L}{q_\infty S},\qquad C_D = \frac{D}{q_\infty S},\qquad C_M = \frac{M}{q_\infty S l},\qquad q_\infty = \tfrac12\rho_\infty V_\infty^2
$$

Where:
+ $C_L$, $C_D$, $C_M$: lift, drag and moment coefficients (dimensionless)
+ $M$: pitching moment (N·m)
+ $q_\infty$: freestream dynamic pressure (Pa)
+ $S$: reference area, usually wing planform area (m²)
+ $l$: reference length, usually mean aerodynamic chord (m)
+ $\rho_\infty$: freestream density (kg/m³)
+ $V_\infty$: freestream speed (m/s)

2D (per unit span, chord $c$): $c_l = L'/(q_\infty c)$, $c_d = D'/(q_\infty c)$, $c_m = M'/(q_\infty c^2)$. Lowercase = section (airfoil), uppercase = whole body or wing.

$$
C_p = \frac{p - p_\infty}{q_\infty}, \qquad c_f = \frac{\tau}{q_\infty}
$$

Where:
+ $C_p$: pressure coefficient (dimensionless)
+ $p$: local static pressure on the surface (Pa)
+ $p_\infty$: freestream static pressure (Pa)
+ $c_f$: skin friction coefficient (dimensionless)
+ $\tau$: local wall shear stress (Pa)

Means :: Coefficients strip out the obvious scaling with density, speed squared and size, leaving what depends on shape and the similarity parameters.
Apply :: Reference area and length are a convention (planform area and MAC for wings, frontal area for blunt bodies). Always check which one a data source used.

## Center of pressure and aerodynamic center

$$
x_{cp} = -\frac{M'_{LE}}{N'} \approx -\frac{M'_{LE}}{L'} \qquad (1.20),\ (1.21)
$$

Where:
+ $x_{cp}$: center of pressure, distance from the leading edge (m)
+ $M'_{LE}$: pitching moment per unit span about the leading edge, nose-up positive (N·m/m)
+ $N'$, $L'$: normal force and lift per unit span (N/m)

Means :: The point where the resultant force acts with zero moment. It moves as $\alpha$ changes, and goes to infinity as lift goes to zero.
Apply :: Because $x_{cp}$ moves, stability work uses the **aerodynamic center** instead: the point about which moment does not change with $\alpha$ (quarter chord for thin airfoils, see [thin airfoil theory](05-thin-airfoil.md)).

Moment transfer between two points (nose-up positive), using $L$ at small $\alpha$:

$$
M'_{LE} = -\frac c4 L' + M'_{c/4} = -x_{cp}L'
$$

Where:
+ $M'_{c/4}$: pitching moment per unit span about the quarter-chord point (N·m/m)

## Dimensional analysis and similarity

Buckingham pi theorem: a problem with $N$ physical variables in $K$ fundamental dimensions has $N - K$ independent dimensionless groups. For a body in a flow:

$$
C_L,\ C_D,\ C_M = f(\alpha,\ M_\infty,\ Re_\infty), \qquad
M_\infty = \frac{V_\infty}{a_\infty},\qquad Re_\infty = \frac{\rho_\infty V_\infty c}{\mu_\infty}
$$

Where:
+ $M_\infty$: freestream Mach number, flow speed divided by the speed of sound
+ $a_\infty$: freestream speed of sound (m/s)
+ $Re_\infty$: freestream Reynolds number, ratio of inertial to viscous forces
+ $\mu_\infty$: freestream dynamic viscosity (kg/(m·s))
+ $c$: reference length; chord for an airfoil (m)

$Pr$ (Prandtl number) compares momentum diffusion to heat diffusion; $\gamma$ is the ratio of specific heats (1.4 for air). Both are defined on the [compressible basics](07-compressible-basics.md) and [viscous](13-viscous-basics.md) pages.

Two flows are **dynamically similar** if (1) the bodies are geometrically similar and (2) the similarity parameters ($M$, $Re$, and for heat transfer $Pr$, $\gamma$) match. Then all force coefficients match.

Apply :: Wind-tunnel testing: matching both $M$ and $Re$ on a small model is usually impossible at ambient conditions (small $c$ needs huge $V$ or $\rho$). Pressurized and cryogenic tunnels raise $\rho/\mu$ to recover $Re$.

> [!KEY]
> Coefficient data are only transferable between flows with the same $M$ and $Re$ (and shape and $\alpha$). Low-speed airfoil data at $Re = 10^6$ are not the same as at $Re = 10^7$, especially $c_{l,max}$ and $c_d$.

## Hydrostatics and buoyancy

$$
dp = -\rho g\,dy \qquad (1.52) \qquad\Rightarrow\qquad p + \rho g h = \text{const}\ \ (\rho\ \text{const}) \qquad (1.54)
$$

Where:
+ $dp$: change in pressure over a height change $dy$ (Pa)
+ $y$: height, positive up (m)
+ $g$: gravitational acceleration, 9.81 m/s²
+ $h$: depth below a reference level (m)

Means :: Pressure in a fluid at rest increases with depth. Buoyancy force equals the weight of the displaced fluid (Archimedes).
Apply :: Manometers: $\Delta p = \rho_{liquid}\,g\,\Delta h$. Also the basis of the standard atmosphere ([FTE](#/c/fte/atmosphere-airspeed)).

## Types of flow

| Distinction | Criterion | Consequence |
|---|---|---|
| Continuum vs free molecule | mean free path $\lambda$ (average distance a molecule travels between collisions) $\ll$ body length | continuum equations valid for essentially all aircraft flight |
| Inviscid vs viscous | high $Re$: viscosity confined to thin boundary layer and wake | inviscid theory gives pressure and lift well; drag needs viscosity |
| Incompressible vs compressible | $\rho$ nearly constant; rule of thumb $M < 0.3$ | below 0.3 density changes under ~5% |

Mach regimes (rules of thumb for slender bodies):

| Regime | Freestream | Local flow |
|---|---|---|
| Subsonic | $M_\infty < 0.8$ | subsonic everywhere |
| Transonic | $0.8 < M_\infty < 1.2$ | mixed sub/supersonic, shocks |
| Supersonic | $1.2 < M_\infty < 5$ | supersonic everywhere (except near blunt noses) |
| Hypersonic | $M_\infty > 5$ | thin shock layers, high temperature, viscous interaction |

## Drag components

| Name | Source |
|---|---|
| Skin friction drag | shear stress integrated over the surface |
| Pressure drag due to flow separation (form drag) | pressure deficit on the aft body when flow separates |
| Profile drag | skin friction + form drag (2D airfoil drag) |
| Induced drag | pressure drag from wingtip vortices / downwash on a finite wing |
| Wave drag | pressure drag from shock waves |

Streamlined bodies are dominated by skin friction; blunt bodies by separation pressure drag.
