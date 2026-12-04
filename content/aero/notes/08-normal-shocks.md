---
status: draft
sources: Anderson 6e ch. 8 (8.2–8.7, 8.8 summary)
---

# Speed of sound and normal shocks


## Key terms

Speed of sound :: $a$, the speed at which a small pressure disturbance travels through a gas.
Normal shock :: a shock wave perpendicular to the flow direction. Flow is supersonic ahead of it and subsonic behind it.
Upstream / downstream :: before / after the shock in the flow direction; marked with subscripts 1 and 2.
Total-pressure loss :: the drop in $p_0$ across a shock; a measure of the energy made unavailable by the shock.
Sonic :: $M = 1$. Supersonic: $M > 1$. Subsonic: $M < 1$.
Prandtl relation :: $a^{*2} = u_1u_2$, linking the speeds on the two sides of a normal shock.
Rayleigh pitot formula :: the equation for reading Mach number from a pitot probe in supersonic flow, where a shock sits in front of the probe.

## Speed of sound

$$
a = \sqrt{\left(\frac{\partial p}{\partial\rho}\right)_s} \;\;(8.18) = \sqrt{\frac{\gamma p}{\rho}} \;\;(8.23) = \sqrt{\gamma RT} \;\;(8.25)
$$

Where:
+ $a$: speed of sound (m/s)
+ $(\partial p/\partial\rho)_s$: change of pressure with density at constant entropy
+ $\gamma$: ratio of specific heats (1.4 for air)
+ $R$: gas constant, 287 J/(kg·K) for air
+ $T$: local static temperature (K)

Assumes :: A sound wave is a weak, isentropic disturbance. Calorically perfect gas for the last two forms.
Means :: Speed of sound depends **only on temperature** for a perfect gas. Equivalent to $a^2 = 1/(\rho\tau_s)$, with $\tau_s$ the isentropic compressibility: low compressibility → fast sound.
Apply :: Sea level standard: $a = \sqrt{1.4(287)(288.15)} = 340.3$ m/s. In the stratosphere (216.65 K) $a = 295$ m/s. $M = V/a$ uses the **local** temperature.

## Forms of the energy equation

For steady, adiabatic, inviscid flow along a streamline:

$$
\frac{a^2}{\gamma - 1} + \frac{u^2}{2} = \frac{a_0^2}{\gamma - 1} = \frac{\gamma + 1}{2(\gamma - 1)}a^{*2} \qquad (8.33),\ (8.35)
$$

Where:
+ $u$: flow speed along the streamline (m/s)
+ $a_0$: speed of sound at total (stagnation) conditions (m/s)
+ $a^*$: speed of sound at sonic conditions (m/s)

$a^*$ is the speed of sound where the flow is (or would be) sonic. $M^* = u/a^*$ is a useful alternative Mach number: it stays finite as $M\to\infty$ ($M^{*2} \to (\gamma+1)/(\gamma-1) = 6$).

## When is a flow compressible?

$$
\frac{\rho_0}{\rho} = \left(1 + \frac{\gamma-1}{2}M^2\right)^{1/(\gamma-1)}
$$

Here $\rho_0$ is the density the gas would have if slowed to rest isentropically and $\rho$ the actual (static) density.

| $M$ | Density change $1 - \rho/\rho_0$ |
|---|---|
| 0.1 | 0.5% |
| 0.3 | 4.4% |
| 0.5 | 11.5% |

Below $M \approx 0.3$ treat as incompressible.

## Normal shock

Governing equations across a thin, steady, adiabatic normal shock (no area change):

$$
\rho_1u_1 = \rho_2u_2 \;\;(8.2),\qquad
p_1 + \rho_1u_1^2 = p_2 + \rho_2u_2^2 \;\;(8.6),\qquad
h_1 + \frac{u_1^2}{2} = h_2 + \frac{u_2^2}{2} \;\;(8.10)
$$

Where:
+ subscript 1: just upstream of the shock; subscript 2: just downstream
+ $u$: flow speed normal to the shock (m/s)
+ $\rho$, $p$, $h$: density (kg/m³), static pressure (Pa), enthalpy per unit mass (J/kg)

Solving with $p = \rho RT$, $h = c_pT$ gives everything in terms of $M_1$ alone (Prandtl relation $a^{*2} = u_1u_2$ along the way):

$$
M_2^2 = \frac{1 + \frac{\gamma-1}{2}M_1^2}{\gamma M_1^2 - \frac{\gamma-1}{2}} \;\;(8.59),\qquad
\frac{\rho_2}{\rho_1} = \frac{u_1}{u_2} = \frac{(\gamma+1)M_1^2}{2 + (\gamma-1)M_1^2} \;\;(8.61)
$$

Where:
+ $M_1$, $M_2$: Mach number upstream and downstream of the shock

$$
\frac{p_2}{p_1} = 1 + \frac{2\gamma}{\gamma+1}(M_1^2 - 1) \;\;(8.65),\qquad
\frac{T_2}{T_1} = \frac{p_2}{p_1}\frac{\rho_1}{\rho_2} \;\;(8.67)
$$

Where:
+ $T_1$, $T_2$: static temperature upstream and downstream (K)

$$
\frac{p_{0,2}}{p_{0,1}} = e^{-(s_2 - s_1)/R} \;\;(8.73),\qquad T_{0,2} = T_{0,1}
$$

Where:
+ $p_{0,1}$, $p_{0,2}$: total pressure upstream and downstream (Pa)
+ $s_2 - s_1$: entropy rise across the shock (J/(kg·K))
+ $T_{0,1}$, $T_{0,2}$: total temperature upstream and downstream (K)

Assumes :: Steady, 1D, adiabatic, no body forces, calorically perfect gas, shock treated as a discontinuity. Upstream flow supersonic ($M_1 > 1$); the second law rules out expansion shocks.
Means :: A normal shock jumps supersonic flow to subsonic. Static $p$, $\rho$, $T$ rise; $M$, $u$ and total pressure fall; total temperature unchanged. Stronger shock (higher $M_1$) → bigger loss.
Apply :: Given $M_1$ (and upstream state), read or compute every downstream property. Inlets, pitot probes in supersonic flow, wind-tunnel diffusers, and the flow just in front of a blunt nose all involve a normal shock.

| $M_1$ | $M_2$ | $p_2/p_1$ | $\rho_2/\rho_1$ | $T_2/T_1$ | $p_{0,2}/p_{0,1}$ |
|---|---|---|---|---|---|
| 1.5 | 0.701 | 2.458 | 1.862 | 1.320 | 0.930 |
| 2.0 | 0.577 | 4.500 | 2.667 | 1.688 | 0.721 |
| 2.5 | 0.513 | 7.125 | 3.333 | 2.138 | 0.499 |
| 3.0 | 0.475 | 10.33 | 3.857 | 2.679 | 0.328 |
| $\to\infty$ | 0.378 | $\to\infty$ | 6 | $\to\infty$ | $\to 0$ |

![Normal shock relations](../img/normal-shock.png "Normal-shock property ratios vs upstream Mach number. Generated by scripts/make_aero_plots.py.")

> [!KEY]
> Total-pressure loss is the cost of a shock. Weak shocks ($M_1$ near 1) lose very little ($p_{0,2}/p_{0,1} \approx 1 - O((M_1 - 1)^3)$); that is why supersonic inlets use several weak oblique shocks instead of one normal shock.

Density ratio is bounded (6 for $\gamma = 1.4$) while pressure and temperature ratios are not: a strong shock heats the gas far more than it compresses it.

## Measuring velocity in compressible flow

**Subsonic** ($M_1 < 1$): no shock; the pitot probe brings the flow to rest isentropically.

$$
M_1^2 = \frac{2}{\gamma - 1}\left[\left(\frac{p_{0,1}}{p_1}\right)^{(\gamma-1)/\gamma} - 1\right] \qquad (8.74)
$$

Where:
+ $M_1$: freestream Mach number
+ $p_{0,1}$: total pressure read by the pitot probe (Pa)
+ $p_1$: freestream static pressure (Pa)

Apply :: Measure $p_0$ (pitot) and $p_1$ (static) → $M_1$. Need $T$ (or $T_0$ from a total-temperature probe and (8.40)) to get $V = Ma$. Using Bernoulli here overpredicts $V$; with static density the error is about 3% at $M = 0.5$ and grows with $M$.

**Supersonic** ($M_1 > 1$): a normal shock stands in front of the probe, so it reads $p_{0,2}$, not $p_{0,1}$. Rayleigh pitot formula:

$$
\frac{p_{0,2}}{p_1} = \left[\frac{(\gamma+1)^2M_1^2}{4\gamma M_1^2 - 2(\gamma-1)}\right]^{\gamma/(\gamma-1)}\frac{1 - \gamma + 2\gamma M_1^2}{\gamma + 1} \qquad (8.80)
$$

Where:
+ $p_{0,2}$: total pressure behind the normal shock, read by the pitot probe (Pa)
+ $p_1$: freestream static pressure ahead of the shock (Pa)
+ $M_1$: freestream Mach number

Apply :: Measure $p_{0,2}$ (pitot) and the freestream static $p_1$ (from a static port or the tunnel wall), solve (8.80) for $M_1$ (implicit; iterate or use Appendix B). Example: $p_{0,2}/p_1 = 5.64$ ↔ $M_1 = 2.0$.

> [!WARN]
> Using the isentropic relation (8.42) with a pitot reading in supersonic flow is wrong: the probe sits behind a shock.
