---
status: draft
sources: Anderson 6e ch. 4 (4.2–4.12, 4.16 summary)
---

# Airfoils: thin airfoil theory


## Key terms

Leading edge / trailing edge :: the front-most and rear-most points of an airfoil.
Chord line :: straight line from leading edge to trailing edge; its length is the chord $c$.
Mean camber line :: the curve halfway between the upper and lower surfaces.
Camber :: the maximum distance between the mean camber line and the chord line; a measure of how curved the airfoil is.
Thickness :: the distance between upper and lower surfaces, usually quoted as a maximum in % of chord.
Lift curve :: plot of $c_l$ against $\alpha$. Its slope in the straight-line region is the lift slope $a_0$.
Zero-lift angle :: $\alpha_{L=0}$, the angle of attack at which the airfoil makes no lift. Negative for positively cambered airfoils.
Stall :: the loss of lift at high angle of attack when the flow separates from the upper surface.
Vortex sheet :: a continuous row of infinitely many small vortices, with strength $\gamma$ per unit length; used to model a lifting surface.
Aerodynamic center :: the point on the chord about which the pitching moment does not change with angle of attack.
Center of pressure :: the point on the chord where the resultant aerodynamic force acts with zero moment.
Flow separation :: the boundary layer lifting off the surface when the pressure rises too fast in the flow direction; the flow near the wall reverses.
Laminar / turbulent :: smooth, layered flow versus chaotic, mixing flow in the boundary layer. Transition is the change from one to the other.

## Airfoil nomenclature and characteristics

Mean camber line (halfway between upper and lower surface), chord line (leading edge to trailing edge), camber (max distance between them), thickness. NACA 4-digit "$mpxx$": max camber $m$% chord at $p$ tenths of chord, max thickness $xx$% chord (NACA 2412: 2% camber at 40% chord, 12% thick).

Typical $c_l$ (section lift coefficient) vs $\alpha$ (angle of attack): linear region with slope $a_0 \approx 0.1$ per degree, zero-lift angle $\alpha_{L=0} < 0$ for positive camber, and $c_{l,max}$ at stall where flow separates. $c_{m,ac}$ (moment coefficient about the aerodynamic center) is nearly constant.

## Kutta condition

For a given airfoil and $\alpha$, the flow picks the circulation that makes it leave the trailing edge smoothly.

| Trailing edge | Kutta condition |
|---|---|
| finite angle | TE is a stagnation point: $V_1 = V_2 = 0$ ($V_1$, $V_2$ = speeds leaving the upper and lower surfaces) |
| cusped | velocities leaving top and bottom are finite and equal |
| both, vortex sheet form | $\gamma(\text{TE}) = 0$ (4.10), where $\gamma$ is the vortex sheet strength (m/s) |

Assumes :: Inviscid model of a real (viscous) flow. Viscosity is what physically enforces it: flow cannot turn the sharp trailing edge.
Means :: Removes the non-uniqueness of potential flow (any $\Gamma$ satisfies Laplace + tangency); picks the one value that matches reality.
Apply :: Every lifting potential-flow method needs it. Kelvin's theorem ($D\Gamma/Dt = 0$ for an inviscid flow: the circulation around a closed curve that moves with the fluid stays constant) explains how circulation appears: as the airfoil starts, a **starting vortex** of equal and opposite circulation is shed at the trailing edge.

## Thin airfoil theory

Model: replace the airfoil by a vortex sheet $\gamma(\xi)$ along the chord; require the camber line to be a streamline and $\gamma(c) = 0$.

$$
\frac{1}{2\pi}\int_0^c\frac{\gamma(\xi)\,d\xi}{x - \xi} = V_\infty\left(\alpha - \frac{dz}{dx}\right) \qquad (4.18)
$$

Where:
+ $\gamma(\xi)$: vortex sheet strength at chord position $\xi$ (m/s)
+ $\xi$: dummy integration variable along the chord (m)
+ $x$: chord position where the flow-tangency condition is applied (m)
+ $c$: chord (m)
+ $V_\infty$: freestream speed (m/s)
+ $\alpha$: angle of attack (rad)
+ $z(x)$: height of the mean camber line above the chord line (m); $dz/dx$ its slope

Assumes :: Inviscid, incompressible; thin airfoil (thickness neglected; only camber matters); small $\alpha$ and small camber slope; flow attached.
Means :: The velocity induced by the vortex sheet at each chord point cancels the freestream component normal to the camber line.
Apply :: Change variable $x = \tfrac c2(1 - \cos\theta)$ ($\theta = 0$ at the leading edge, $\pi$ at the trailing edge) and expand $\gamma$ in a Fourier series; lift and moment depend only on the first three coefficients $A_0, A_1, A_2$ (dimensionless).

### Symmetric airfoil ($dz/dx = 0$)

$$
\gamma(\theta) = 2\alpha V_\infty\frac{1 + \cos\theta}{\sin\theta},\qquad
c_l = 2\pi\alpha,\qquad \frac{dc_l}{d\alpha} = 2\pi,\qquad c_{m,c/4} = 0
$$

Where:
+ $\theta$: transformed chord coordinate, $x = \tfrac c2(1 - \cos\theta)$
+ $c_l$: section lift coefficient
+ $dc_l/d\alpha$: lift slope (per rad)
+ $c_{m,c/4}$: section moment coefficient about the quarter chord

Center of pressure and aerodynamic center both at the quarter chord.

### Cambered airfoil

$$
A_0 = \alpha - \frac1\pi\int_0^\pi\frac{dz}{dx}\,d\theta_0,\qquad A_n = \frac2\pi\int_0^\pi\frac{dz}{dx}\cos n\theta_0\,d\theta_0
$$

Where:
+ $A_0$, $A_n$: Fourier coefficients of the vortex sheet strength (dimensionless)
+ $n$: coefficient index, 1, 2, 3, …
+ $\theta_0$: integration variable in the transformed coordinate, $x = \tfrac c2(1 - \cos\theta_0)$

$$
c_l = 2\pi\left[\alpha + \frac1\pi\int_0^\pi\frac{dz}{dx}(\cos\theta_0 - 1)\,d\theta_0\right] = 2\pi(\alpha - \alpha_{L=0}) \qquad (4.57),\ (4.60)
$$

$$
\alpha_{L=0} = -\frac1\pi\int_0^\pi\frac{dz}{dx}(\cos\theta_0 - 1)\,d\theta_0 \qquad (4.61)
$$

Where:
+ $\alpha_{L=0}$: zero-lift angle of attack (rad)

$$
c_{m,c/4} = \frac\pi4(A_2 - A_1) \qquad (4.64),\qquad
x_{cp} = \frac c4\left[1 + \frac{\pi}{c_l}(A_1 - A_2)\right] \qquad (4.66)
$$

Where:
+ $x_{cp}$: center of pressure, distance from the leading edge (m)

Means :: Camber shifts the lift curve left (negative zero-lift angle) without changing its slope. It adds a nose-down moment about the quarter chord that does not change with $\alpha$.
Apply :: To get $\alpha_{L=0}$ and $c_{m,c/4}$ for a NACA 4-digit section, write $dz/dx$ piecewise (front and back of max camber), substitute $x = \tfrac c2(1-\cos\theta_0)$, integrate each piece. NACA 2412 worked in [Set 1](../problems/ps1-incompressible.md): $\alpha_{L=0} = -2.08^\circ$, $c_{m,c/4} = -0.053$; measured section data give about $-2.0^\circ$ and $-0.047$ ([AFD airfoil table](#/c/afd/aero-performance-review)).

> [!KEY]
> Thin airfoil theory: lift slope $2\pi$ per radian (0.110 per degree) for **every** thin airfoil; aerodynamic center at the quarter chord; camber sets $\alpha_{L=0}$ and $c_{m,ac}$. Measured slopes are about 5–10% lower because of boundary-layer effects.

## Aerodynamic center

$$
c_{m,ac} = c_l(\bar x_{ac} - 0.25) + c_{m,c/4} \qquad (4.68)
\qquad\Rightarrow\qquad
\bar x_{ac} = -\frac{m_0}{a_0} + 0.25
$$

Where:
+ $c_{m,ac}$: moment coefficient about the aerodynamic center
+ $\bar x_{ac}$: aerodynamic center location as a fraction of chord, $x_{ac}/c$

where $a_0 = dc_l/d\alpha$ and $m_0 = dc_{m,c/4}/d\alpha$ from data.

Means :: The point where pitching moment does not depend on $\alpha$. For thin airfoils $m_0 = 0$ → $\bar x_{ac} = 0.25$.
Apply :: Given measured $c_{m,c/4}$ at two angles of attack, find $m_0$, then $\bar x_{ac}$. Center of pressure moves with $c_l$; aerodynamic center does not, which is why stability analysis uses it ([AFD](#/c/afd/static-stability-trim)).

## Airfoil drag (viscous estimate, 4.12)

Flat-plate skin friction as a first estimate of profile drag at zero lift (both surfaces wetted, so double $C_f$):

Symbols: $\delta$ = boundary-layer thickness at distance $x$ from the leading edge (m); $Re_x = \rho_\infty V_\infty x/\mu_\infty$ = Reynolds number based on $x$; $Re_c$ = Reynolds number based on chord; $C_f$ = skin friction drag coefficient for one side of a plate of length $c$; $\mu_\infty$ = viscosity.

| | Thickness | Skin-friction coefficient |
|---|---|---|
| Laminar | $\delta = \dfrac{5.0x}{\sqrt{Re_x}}$ (4.84) | $C_f = \dfrac{1.328}{\sqrt{Re_c}}$ (4.86) |
| Turbulent | $\delta = \dfrac{0.37x}{Re_x^{1/5}}$ (4.87) | $C_f = \dfrac{0.074}{Re_c^{1/5}}$ (4.88) |

Transition: typical critical Reynolds number $Re_{x,cr} \approx 5\times10^5$ for a flat plate; depends strongly on surface roughness, freestream turbulence and pressure gradient.

Apply :: Airfoil $c_d \approx 2C_f$ (plus form drag). Turbulent $C_f$ is several times laminar at the same $Re$, which is why laminar-flow airfoils (NACA 6-series) have a low-drag bucket. Details in [boundary layers](14-boundary-layers.md).

Flow separation: an **adverse pressure gradient** (pressure rising in the flow direction, $dp/dx > 0$) slows the near-wall flow until it reverses. Separation causes stall and form drag. Turbulent boundary layers resist separation better than laminar ones (more momentum near the wall), the reason for dimples on golf balls and vortex generators on wings.

## Modern airfoils

NASA LS(1)-0417 type low-speed sections: larger leading-edge radius and aft camber give higher $c_{l,max}$ than NACA 4-digit sections. Supercritical sections are on the [subsonic compressible page](11-subsonic-compressible.md).
