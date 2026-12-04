---
status: draft
sources: Anderson 6e ch. 3.1–3.6, 3.21 summary
---

# Bernoulli, pitot and pressure coefficient


## Key terms

Streamline :: a line that is everywhere tangent to the local flow velocity. In steady flow, fluid particles travel along streamlines.
Incompressible :: density treated as constant. Good for air below about Mach 0.3.
Static pressure :: the pressure $p$ felt by something moving along with the flow; the "ordinary" pressure of the air.
Dynamic pressure :: $q = \frac12\rho V^2$, the kinetic energy of the flow per unit volume (incompressible flow).
Total (stagnation) pressure :: $p_0$, the pressure the air would reach if brought to rest without losses. In incompressible flow $p_0 = p + q$.
Stagnation point :: a point on a body where the local velocity is zero, such as the nose of a pitot probe.
Pitot tube :: a forward-facing open tube that brings the flow to rest and reads total pressure.
Static port :: a flush hole in a surface parallel to the flow that reads static pressure.
Venturi :: a duct that narrows to a throat and widens again; the pressure drop at the throat measures the flow speed.
Manometer :: a U-tube of liquid whose height difference $\Delta h$ measures a pressure difference.

## Bernoulli's equation

$$
p + \tfrac12\rho V^2 = \text{const} \qquad\Longleftrightarrow\qquad p_1 + \tfrac12\rho V_1^2 = p_2 + \tfrac12\rho V_2^2
$$

Where:
+ $p$: static pressure (Pa)
+ $\rho$: air density, constant here (kg/m³)
+ $V$: local flow speed (m/s)
+ subscripts 1, 2: two points on the same streamline

Assumes :: Inviscid, **incompressible**, steady flow, no body forces (gravity neglected in this form).
Means :: Along a streamline, static pressure and dynamic pressure trade off; their sum (the total pressure $p_0$) stays constant. Faster flow = lower pressure.
Apply :: Holds **along a streamline** in rotational flow, and **between any two points** in irrotational flow (uniform freestream → irrotational everywhere outside boundary layers).

> [!WARN]
> Bernoulli is the integrated Euler momentum equation for $\rho$ = const. It is not valid across a shock, inside a boundary layer, or for compressible flow (use the isentropic relations instead). Rule of thumb: error is under ~2% in $p$ for $M < 0.3$.

Derivation in one line: Euler $x$-momentum along a streamline for steady flow gives $dp = -\rho V\,dV$ ($dp$, $dV$ = small changes in pressure and speed along the streamline) (the **Euler equation**, valid compressible or not). Integrating with $\rho$ constant gives Bernoulli.

## Venturi and low-speed wind tunnel

Quasi-1D continuity for incompressible flow:

$$
A_1V_1 = A_2V_2
$$

Where:
+ $A_1$, $A_2$: duct cross-sectional area at stations 1 and 2 (m²)
+ $V_1$, $V_2$: average flow speed at stations 1 and 2 (m/s)

Combined with Bernoulli, for a contraction from inlet 1 to throat or test section 2:

$$
V_2 = \sqrt{\frac{2(p_1 - p_2)}{\rho\left[1 - (A_2/A_1)^2\right]}}
$$

Where:
+ $V_2$: speed at the throat or test section (m/s)
+ $p_1$, $p_2$: static pressure at the inlet (settling chamber) and at the throat (Pa)
+ $A_2/A_1$: area ratio, throat over inlet

Means :: The area ratio and a measured pressure drop give the velocity. Low-speed tunnels set test-section speed this way (settling-chamber pressure minus test-section pressure).
Apply :: Need $\rho$ (from $p$, $T$), the contraction ratio $A_1/A_2$, and $p_1 - p_2$ from a manometer: $p_1 - p_2 = \rho_{liq}\,g\,\Delta h$, where $\rho_{liq}$ is the manometer liquid density, $g$ = 9.81 m/s² and $\Delta h$ the height difference between the two liquid columns.

## Pitot tube (incompressible)

At the nose of a pitot tube the flow stagnates, so the probe reads **total pressure** $p_0$. A static port reads $p_1$.

$$
p_0 = p_1 + \tfrac12\rho V_1^2 \qquad\Rightarrow\qquad V_1 = \sqrt{\frac{2(p_0 - p_1)}{\rho}} \qquad (3.34)
$$

Where:
+ $p_0$: total pressure read by the pitot tube (Pa)
+ $p_1$: freestream static pressure read by the static port (Pa)
+ $V_1$: freestream speed (m/s)

Assumes :: Incompressible (low speed); probe aligned with the flow; static pressure measured where it equals freestream.
Means :: The pressure rise from stopping the flow is the dynamic pressure $q = \tfrac12\rho V^2$.
Apply :: Low-speed airspeed indicator. Above $M \approx 0.3$ use the compressible pitot relation ([normal shocks page](08-normal-shocks.md)); flight test calibrated airspeed builds on the same idea ([FTE](#/c/fte/atmosphere-airspeed)).

| Pressure | Meaning |
|---|---|
| Static $p$ | pressure felt moving with the flow |
| Dynamic $q = \frac12\rho V^2$ | kinetic energy per unit volume (incompressible) |
| Total $p_0 = p + q$ | pressure if the flow were brought to rest isentropically |

## Pressure coefficient

$$
C_p \equiv \frac{p - p_\infty}{q_\infty} \qquad (3.36)
$$

Where:
+ $C_p$: pressure coefficient (dimensionless)
+ $p$: local static pressure at the point of interest (Pa)
+ $p_\infty$: freestream static pressure (Pa)
+ $q_\infty$: freestream dynamic pressure, $\frac12\rho_\infty V_\infty^2$ (Pa)

For incompressible flow without friction, Bernoulli gives:

$$
C_p = 1 - \left(\frac{V}{V_\infty}\right)^2 \qquad (3.38)
$$

Where:
+ $V$: local flow speed at the point (m/s)
+ $V_\infty$: freestream speed (m/s)

Assumes :: (3.36) is a definition, valid always. (3.38) needs inviscid, incompressible flow.
Means :: $C_p$ depends only on the local velocity ratio. Stagnation point: $V = 0$ → $C_p = 1$ (the maximum possible in incompressible flow). $C_p < 0$ wherever local flow is faster than freestream.
Apply :: A potential-flow solution gives $V/V_\infty$ on the surface → $C_p$ → integrate for lift ([fundamentals](01-fundamentals.md)). Minimum $C_p$ on an airfoil sets the critical Mach number ([subsonic compressible](11-subsonic-compressible.md)).

> [!KEY]
> In incompressible flow $C_p \le 1$ always. In compressible flow the stagnation $C_p$ exceeds 1 ($1 + M_\infty^2/4 + \dots$, with $M_\infty$ the freestream Mach number), reaching about 1.84 for $\gamma = 1.4$ (ratio of specific heats for air) as $M\to\infty$.
