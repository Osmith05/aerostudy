---
status: draft
sources: Anderson 6e ch. 12 (12.2–12.5), ch. 13 (13.1–13.7), ch. 14 (14.2–14.10)
---

# Linearized supersonic, MOC and hypersonic flow


## Key terms

Wave equation :: a hyperbolic PDE whose solutions are disturbances travelling along fixed directions; in supersonic flow those directions are the Mach lines.
Mach line :: line inclined at the Mach angle $\mu = \sin^{-1}(1/M)$ along which small disturbances travel.
Wave drag :: drag from the pressure field of shocks and expansions; present in inviscid supersonic flow.
Characteristic :: a line in the flow along which the governing PDEs reduce to simpler ODEs; in supersonic flow, the Mach lines.
Compatibility relation :: the ODE that holds along a characteristic.
Hypersonic :: roughly $M > 5$, where thin shock layers, high temperatures and viscous interaction appear.
Shock layer :: the region between a shock and the body surface.
Entropy layer :: a layer of high-entropy, rotational flow near the surface downstream of a blunt nose.
Dissociation / ionization :: breaking of molecules into atoms / stripping of electrons at very high temperature.
Newtonian theory :: a model that treats the flow as particles striking the surface and losing their normal momentum.
Stagnation-point heating :: heat transfer rate to the surface at the nose, where the flow comes to rest.
Waverider :: a hypersonic shape whose leading edge rides on its own attached shock, trapping high pressure underneath.

## Linearized supersonic flow (ch. 12)

For $M_\infty > 1$, write $\lambda = \sqrt{M_\infty^2 - 1}$. Equation (11.18) ($\hat\phi$ = perturbation velocity potential) becomes a wave equation,

$$
\lambda^2\frac{\partial^2\hat\phi}{\partial x^2} - \frac{\partial^2\hat\phi}{\partial y^2} = 0
$$

with solutions $\hat\phi = f(x - \lambda y)$ ($f$ = any function): disturbances travel along straight, parallel Mach lines at $\mu = \sin^{-1}(1/M_\infty)$ and **cannot propagate upstream**.

### Surface pressure coefficient

$$
C_p = \frac{2\theta}{\sqrt{M_\infty^2 - 1}} \qquad (12.15)
$$

Where:
+ $C_p$: surface pressure coefficient
+ $\theta$: local surface inclination to the freestream (rad), positive into the flow
+ $M_\infty$: freestream Mach number

Assumes :: Thin body, small surface inclination $\theta$ (radians) to the freestream, $1.2 \lesssim M_\infty \lesssim 5$. Inviscid.
Means :: Local pressure depends only on the **local** surface slope, not on what happens elsewhere on the body. $\theta > 0$ (surface inclined into the flow) → compression, $C_p > 0$; inclined away → expansion, $C_p < 0$.
Apply :: Read off $C_p$ panel by panel, integrate for forces. It is the small-angle limit of both oblique-shock and Prandtl-Meyer results.

### Flat plate and thin airfoils

$$
c_l = \frac{4\alpha}{\sqrt{M_\infty^2 - 1}} \;\;(12.23),\qquad
c_d = \frac{4\alpha^2}{\sqrt{M_\infty^2 - 1}} \;\;(12.24)
$$

Where:
+ $c_l$, $c_d$: lift and wave-drag coefficients of the flat plate
+ $\alpha$: angle of attack (rad)

Means :: Lift slope **falls** with Mach number above $M = 1$ (opposite to subsonic). There is drag in inviscid flow: **wave drag**, $c_d = \alpha\,c_l$.
Apply :: Flat plate, $M_\infty = 2$, $\alpha = 5^\circ$: $c_l = 0.2015$, $c_d = 0.0176$ (exact shock-expansion: 0.2021, 0.0177). $c_l$ result holds for any thin airfoil; wave drag also grows with camber and thickness.

For a general thin airfoil Anderson gives

$$
c_d = \frac{4}{\sqrt{M_\infty^2 - 1}}\left(\alpha^2 + g_c^2 + g_t^2\right)
$$

Where:
+ $g_c$, $g_t$: camber and thickness drag factors (rad), defined below

where $g_c$ and $g_t$ depend on camber and thickness. In Ackeret theory they are chord averages of squared slopes: $g_c^2 = \overline{(dz/dx)^2}$ for the camber line and $g_t^2 = \overline{(dh/dx)^2}$ for the half-thickness $h(x)$. Camber and thickness add drag but no lift, which is why supersonic wings are thin, sharp and nearly uncambered (F-104: 3.4% thick).

> [!NOTE]
> With skin friction added ($C_f$ = skin friction coefficient per side), $(L/D)_{max}$ of a supersonic flat plate occurs where wave drag $4\alpha^2/\lambda$ equals friction drag $2C_f$ (Problems 12.6–12.8).

## Method of characteristics (ch. 13)

In steady 2D supersonic flow there are special lines along which the governing PDEs reduce to ODEs.

Here $\theta$ = local flow direction, $\mu$ = Mach angle, $\nu(M)$ = Prandtl-Meyer function ([oblique waves](09-oblique-waves.md)), $K_-$, $K_+$ = constants carried along each characteristic.

| Characteristic | Direction | Compatibility relation |
|---|---|---|
| $C_-$ (right-running) | $\theta - \mu$ | $\theta + \nu(M) = K_-$ (13.17) |
| $C_+$ (left-running) | $\theta + \mu$ | $\theta - \nu(M) = K_+$ (13.18) |

Assumes :: Steady, 2D (or axisymmetric with an extra term), irrotational, isentropic, supersonic flow.
Means :: Characteristics are Mach lines. At any point the two invariants give $\theta = \tfrac12(K_- + K_+)$ and $\nu = \tfrac12(K_- - K_+)$.
Apply :: Exact (to grid resolution) design of supersonic nozzle contours: march a network of characteristics from the throat so the wall cancels every expansion wave and the exit flow is uniform and parallel. **Minimum-length nozzle**: all expansion at a sharp throat corner, with $\theta_{w,max} = \nu(M_e)/2$ ($\theta_{w,max}$ = maximum wall angle at the throat, $M_e$ = design exit Mach number).

Other numerical tools in ch. 13:

- **MacCormack predictor-corrector** finite differences, second-order accurate.
- **Time-dependent technique**: march the unsteady equations in time to a steady state; the standard way to solve the mixed subsonic/supersonic blunt-body problem.
- **Cone flow** (Taylor-Maccoll): conical flow, properties constant along rays; for the same half-angle a cone's shock is weaker than a wedge's, and flow keeps compressing between shock and surface.

## Hypersonic flow (ch. 14)

Rule of thumb $M > 5$. Characteristic physical features:

| Feature | Why |
|---|---|
| Thin shock layer | shock lies close to the body (small $\beta$, high density ratio) |
| Entropy layer | strong curved shock at a blunt nose gives a layer of high-entropy, rotational flow |
| Viscous interaction | thick boundary layers displace the outer flow and change surface pressure |
| High-temperature effects | dissociation, ionization; $\gamma$ no longer constant |
| Low-density effects | at high altitude, continuum assumption weakens |

### Newtonian theory

$$
C_p = 2\sin^2\theta \qquad (14.4)
$$

Where:
+ $\theta$: angle between the local surface and the freestream direction

Assumes :: Flow particles hit the surface and lose their normal momentum, keep tangential momentum (Newton's 1687 model). Exact in the double limit $M_\infty\to\infty$, $\gamma\to1$. Shadowed surfaces (facing away) get $C_p = 0$.
Means :: Surface pressure depends only on local inclination $\theta$ to the freestream.
Apply :: **Modified Newtonian** (Lees) for blunt bodies:

$$
C_p = C_{p,max}\sin^2\theta \qquad (14.7)
$$

Where:
+ $C_{p,max}$: pressure coefficient at the stagnation point behind a normal shock

with $C_{p,max}$ = stagnation-point value behind a normal shock at $M_\infty$ ($\to 1.839$ for $\gamma = 1.4$ as $M\to\infty$). Very accurate around blunt noses.

Hypersonic flat plate (Newtonian, upper surface shadowed):

$$
c_n = 2\sin^2\alpha,\qquad c_l = 2\sin^2\alpha\cos\alpha,\qquad c_d = 2\sin^3\alpha,\qquad \frac LD = \cot\alpha \qquad (14.11)\text{–}(14.12)
$$

Where:
+ $c_n$: normal force coefficient
+ $\alpha$: angle of attack
+ $L/D$: lift-to-drag ratio

Maximum $c_l$ (0.77) at $\alpha = 54.7^\circ$. $L/D$ rises without limit as $\alpha\to0$ in this inviscid model; skin friction caps it in reality.

### Hypersonic shock relations and Mach number independence

As $M_1\to\infty$ (with $M_1\sin\beta\gg1$):

$$
\frac{p_2}{p_1}\to\frac{2\gamma}{\gamma+1}M_1^2\sin^2\beta,\qquad
\frac{\rho_2}{\rho_1}\to\frac{\gamma+1}{\gamma-1},\qquad
\frac{T_2}{T_1}\to\frac{2\gamma(\gamma-1)}{(\gamma+1)^2}M_1^2\sin^2\beta
$$

Where:
+ subscripts 1, 2: ahead of and behind the oblique shock
+ $M_1$: upstream Mach number
+ $\beta$: shock wave angle

Means :: Pressure **coefficient** behind the shock tends to a value independent of $M_\infty$: $C_p \to \frac{4}{\gamma+1}\sin^2\beta$. At high enough Mach number, $C_L$, $C_D$ and the shock shape stop changing with $M_\infty$ (**Mach number independence principle**), as seen in sphere and cone drag data above about $M = 5$.

### Aerodynamic heating

Stagnation-point heating on a blunt body scales as

$$
\dot q_w \propto \frac{1}{\sqrt{R}}\,\rho_\infty^{1/2}V_\infty^3
$$

Where:
+ $\dot q_w$: heat transfer rate per unit area into the wall at the stagnation point (W/m²)
+ $R$: nose radius (m)
+ $\rho_\infty$, $V_\infty$: freestream density (kg/m³) and speed (m/s)

Means :: Heating grows with the cube of velocity, and a **larger nose radius reduces heating**. That is why entry vehicles are blunt: also the blunt body puts most of the energy into the shock-heated air rather than the vehicle.
Apply :: Slender bodies minimize drag (good for hypersonic cruise, waveriders); blunt bodies minimize heating (good for entry). Anderson gives $\dot q_w \propto 1/\sqrt R$ (18.83) and $\dot q_w \propto \sqrt{\rho_\infty}$ (14.62). [TODO: confirm the $V_\infty^3$ dependence as written in Anderson 14.8]

Waveriders: shapes designed so the shock attaches along the leading edge and the high-pressure shock layer stays under the vehicle, giving high $L/D$ at hypersonic speed (X-51).
