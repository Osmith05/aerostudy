---
status: draft
sources: Hill & Peterson 2e, 11.1–11.3 (Eqs. 11.1–11.26, Table 11.1, Figs. 11.17–11.19)
---

# Rocket thrust chambers and nozzles


## Key terms

Thrust chamber :: the combustion chamber plus nozzle of a rocket engine.
Chamber (stagnation) conditions :: pressure $p_0$ and temperature $T_0$ in the combustion chamber, where gas velocity is negligible.
Throat :: the minimum-area section of the nozzle, where the flow is sonic ($M = 1$).
Area (expansion) ratio :: $\epsilon = A_e/A^*$, exit area over throat area.
Choked flow :: flow with $M = 1$ at the throat; mass flow then depends only on chamber conditions and throat area.
Characteristic velocity :: $c^*$, a measure of how well the chamber and propellant produce hot, light gas, independent of the nozzle.
Thrust coefficient :: $C_F$, thrust divided by $p_0A^*$; measures how much the nozzle adds.
Optimum expansion :: nozzle exit pressure equal to ambient pressure.
Divergence loss :: thrust lost because the exit flow of a conical nozzle is not all axial.
Bell (contoured) nozzle :: a curved divergent section shaped to turn the flow nearly axial at the exit.
Flow separation :: the boundary layer leaving the nozzle wall when the nozzle is strongly overexpanded.
Aerospike (plug) nozzle :: a nozzle with a central plug and free outer jet boundary that adapts to ambient pressure.

## Ideal rocket

Subscripts: 0 = chamber (stagnation), $^*$ = throat, $e$ = nozzle exit, $a$ = ambient.

Idealizations: perfect gas of fixed composition, adiabatic isentropic expansion, one-dimensional flow, negligible chamber velocity (stagnation conditions $p_0$, $T_0$ in the chamber), steady.

### Exhaust velocity

Energy equation from chamber to exit, then the isentropic relation:

$$
u_e = \sqrt{2c_pT_0\left[1 - \left(\frac{p_e}{p_0}\right)^{(\gamma-1)/\gamma}\right]} \;\;(11.2)
= \sqrt{\frac{2\gamma}{\gamma - 1}\frac{\mathcal RT_0}{\mathcal M}\left[1 - \left(\frac{p_e}{p_0}\right)^{(\gamma-1)/\gamma}\right]} \;\;(11.3)
$$

Where:
+ $u_e$: exhaust speed (m/s)
+ $c_p$: specific heat at constant pressure (J/(kg·K))
+ $T_0$: chamber temperature (K)
+ $p_0$: chamber pressure; $p_e$: exit pressure (Pa)
+ $\gamma$: ratio of specific heats
+ $\mathcal R$: universal gas constant, 8314 J/(kmol·K)
+ $\mathcal M$: molecular weight of the exhaust (kg/kmol)

Assumes :: Ideal rocket as above.
Means :: Exhaust speed grows with $\sqrt{T_0/\mathcal M}$: hot, light gases. That is why LOX/LH₂ (light H₂O and excess H₂) beats LOX/RP-1 despite a lower flame temperature (3250 vs 3700 K, Table 11.1). Expansion ratio matters through $(p_e/p_0)$; $u_e$ approaches its limit $\sqrt{2c_pT_0}$ only for infinite expansion.
Apply :: $T_0 = 3500$ K, $\mathcal M = 22$, $\gamma = 1.2$: $u_e = 3.29$ km/s at $p_e/p_0 = 0.001$; limit 3.98 km/s.

In terms of heating value $Q_R$ (chemical energy released per kg of propellant): $u_e \approx \sqrt{2Q_R[1 - (p_e/p_0)^{(\gamma-1)/\gamma}]}$ when the initial enthalpy is small (11.4).

### Mass flow through a choked throat

$$
\dot m = \frac{A^*p_0}{\sqrt{RT_0}}\sqrt{\gamma\left(\frac{2}{\gamma + 1}\right)^{(\gamma+1)/(\gamma-1)}} \qquad (11.6)
$$

Where:
+ $\dot m$: propellant mass flow (kg/s)
+ $A^*$: throat area (m²)
+ $R$: gas constant of the exhaust, $\mathcal R/\mathcal M$ (J/(kg·K))

Same choked-flow relation as in [Aero nozzles](#/c/aero/nozzles). Mass flow is set by chamber pressure, temperature, gas properties and throat area only.

## Characteristic velocity $c^*$

$$
c^* = \frac{p_0A^*}{\dot m} \;\;(11.8),\qquad
c^*_{ideal} = \frac{1}{\gamma}\left(\frac{\gamma + 1}{2}\right)^{(\gamma+1)/[2(\gamma-1)]}\sqrt{\frac{\gamma\mathcal RT_0}{\mathcal M}} \;\;(11.9)
$$

Where:
+ $c^*$: characteristic velocity (m/s)

Assumes :: (11.8) is a definition (works for measured data); (11.9) the ideal rocket.
Means :: Figure of merit for the **combustion chamber and propellant**, independent of the nozzle. Measured $c^*$ divided by ideal $c^*$ = combustion efficiency (typically 0.95–0.99).
Apply :: Table 11.1 (LOX, $p_0 = 6.89$ MPa): $c^*$ = 2386 m/s (LH₂), 1838 m/s (RP-1), 1783 m/s (CH₄).

## Thrust coefficient $C_F$

$$
C_F = \frac{\mathcal F}{p_0A^*} \;\;(11.10)
$$

Where:
+ $C_F$: thrust coefficient (dimensionless)
+ $\mathcal F$: thrust (N)

$$
C_F = \sqrt{\frac{2\gamma^2}{\gamma - 1}\left(\frac{2}{\gamma + 1}\right)^{(\gamma+1)/(\gamma-1)}\left[1 - \left(\frac{p_e}{p_0}\right)^{(\gamma-1)/\gamma}\right]} + \left(\frac{p_e}{p_0} - \frac{p_a}{p_0}\right)\frac{A_e}{A^*} \qquad (11.11)
$$

Where:
+ $p_a$: ambient pressure (Pa)
+ $A_e/A^*$: area ratio

$$
\mathcal F = \dot mc^*C_F = p_0A^*C_F,\qquad u_{eq} = c^*C_F,\qquad I_{sp} = \frac{c^*C_F}{g_0}
$$

Where:
+ $u_{eq}$: equivalent exhaust velocity (m/s)
+ $I_{sp}$: specific impulse (s); $g_0 = 9.807$ m/s²

Assumes :: Ideal nozzle flow (11.11); $p_e/p_0$ is fixed by area ratio $A_e/A^*$ through the isentropic area-Mach relation.
Means :: $C_F$ is the figure of merit for the **nozzle**: how much the expansion amplifies thrust beyond $p_0A^*$. Splitting $\mathcal F = \dot mc^*C_F$ separates chamber and nozzle performance.
Apply :: $\gamma = 1.2$, $A_e/A^* = 40$: $p_e/p_0 = 0.0021$, exit Mach number $M_e = 4.24$, $C_F = 1.884$ in vacuum, 1.305 at sea level with $p_0 = 7$ MPa (overexpanded). With $p_0 = 7$ MPa, $A^* = 0.05$ m², $c^* = 1800$ m/s: $\dot m = 194$ kg/s, vacuum thrust 660 kN, $I_{sp} = 346$ s.

![Thrust coefficient](../img/thrust-coefficient.png "C_F vs area ratio at several ambient pressure ratios; the dotted line marks optimum expansion. Generated by scripts/make_prop_plots.py.")

> [!KEY]
> For a given ambient pressure, $C_F$ is maximum when $p_e = p_a$ (optimum expansion). Extra area beyond that adds momentum thrust but loses more in the pressure term. In vacuum, $C_F$ keeps rising slowly with area ratio, so upper-stage nozzles are as large as mass and packaging allow.

Converging-only nozzle (sonic exit):

$$
C_{F,conv} = (\gamma + 1)\left(\frac{2}{\gamma + 1}\right)^{\gamma/(\gamma-1)} - \frac{p_a}{p_0} \qquad (11.12)
$$

Where:
+ $C_{F,conv}$: thrust coefficient of a converging-only nozzle

## Nozzle losses and shapes

### Divergence loss (conical nozzle)

Exit flow from a cone of half-angle $\alpha$ is radial, so only part of the momentum is axial:

$$
\lambda = \frac{1 + \cos\alpha}{2} \qquad (11.14)
$$

Where:
+ $\lambda$: divergence factor, axial thrust over ideal thrust
+ $\alpha$: cone half-angle (not angle of attack)

Apply :: $\alpha = 15^\circ$: $\lambda = 0.983$ (1.7% thrust loss). Larger angles are shorter and lighter but lose more; bell (contoured) nozzles turn the flow back toward axial to get the length of a 15° cone with less loss. Nozzle contours are designed by the method of characteristics (11.15)–(11.25), with Prandtl-Meyer expansion along Mach lines ([Aero MOC](#/c/aero/supersonic-hypersonic)).

### Off-design operation

| Condition | Exit pressure | Flow |
|---|---|---|
| Underexpanded | $p_e > p_a$ | expansion waves outside the nozzle; lost potential thrust (nozzle too short for the altitude) |
| Optimum | $p_e = p_a$ | parallel jet |
| Slightly overexpanded | $p_e < p_a$ | oblique shocks at the lip, jet contracts |
| Strongly overexpanded | $p_e \ll p_a$ | shock enters the nozzle, boundary layer **separates** from the wall; actual thrust higher than the ideal attached-flow value but side loads possible |

Fixed-geometry first-stage nozzles are overexpanded at liftoff and underexpanded at altitude; their area ratio is a compromise over the trajectory.

### Altitude-compensating nozzles

Plug (aerospike) and expansion-deflection nozzles: the jet's outer boundary is free, so effective expansion adjusts to ambient pressure. At high back pressure they beat conventional nozzles; at design point they match (Fig. 11.19).

[TODO: record the book's separation pressure criterion (Fig. 11.18 discussion) if it gives one]

Viscous loss: boundary-layer friction in the divergent section, roughly 1% of thrust for large nozzles; the book gives a correlation for the discharge coefficient of small throats (11.26).
