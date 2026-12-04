---
status: draft
sources: Anderson 6e ch. 7 (7.2–7.6, 7.7 summary); ch. 8.4 (total conditions)
---

# Compressible flow: thermodynamics and total conditions

Once the Mach number $M$ (flow speed / speed of sound) passes about 0.3, density changes matter, temperature becomes a flow variable, and the energy equation is needed. All results here are for a **calorically perfect gas** (constant $c_p$, $c_v$); air with $\gamma = 1.4$ up to roughly 1000 K.


## Key terms

Compressible flow :: flow in which density changes enough to matter, roughly $M > 0.3$.
Mach number :: $M = V/a$, flow speed divided by the local speed of sound.
Perfect gas :: a gas whose molecules exert no forces on each other except in collisions; obeys $p = \rho RT$.
Calorically perfect gas :: a perfect gas with constant specific heats $c_p$ and $c_v$.
Specific heat :: energy needed to raise the temperature of 1 kg of gas by 1 K, at constant pressure ($c_p$) or constant volume ($c_v$).
Ratio of specific heats :: $\gamma = c_p/c_v$; 1.4 for air at moderate temperatures.
Internal energy :: $e$, energy stored in the random motion of molecules, per unit mass.
Enthalpy :: $h = e + p/\rho$, internal energy plus flow work, per unit mass. For a calorically perfect gas $h = c_pT$.
Entropy :: $s$, a state property that never decreases in an adiabatic process; it rises when friction, heat conduction or shocks are present.
Adiabatic :: no heat added to or removed from the gas.
Reversible :: no dissipation (no friction, conduction or shocks).
Isentropic :: adiabatic and reversible; entropy stays constant.
Shock wave :: a very thin region where supersonic flow abruptly slows, with jumps in pressure, temperature and density.
Expansion wave :: a region where supersonic flow turns away from itself and speeds up smoothly and isentropically.

## Equation of state and energies

$$
p = \rho RT \;\;(7.1),\qquad e = c_vT,\qquad h = c_pT \;\;(7.6),\qquad
c_p = \frac{\gamma R}{\gamma - 1},\quad c_v = \frac{R}{\gamma - 1} \;\;(7.9),\ (7.10)
$$

Where:
+ $p$: static pressure (Pa)
+ $\rho$: density (kg/m³)
+ $R$: specific gas constant (J/(kg·K))
+ $T$: absolute temperature (K)
+ $e$: internal energy per unit mass (J/kg)
+ $h$: enthalpy per unit mass (J/kg)
+ $c_p$, $c_v$: specific heats at constant pressure and constant volume (J/(kg·K))
+ $\gamma$: ratio of specific heats, $c_p/c_v$

Air: $R = 287$ J/(kg·K) $= 1716$ ft·lb/(slug·°R), $\gamma = 1.4$, $c_p = 1005$ J/(kg·K).

Assumes :: Perfect gas: intermolecular forces negligible (fine except at very high pressure or low temperature). Calorically perfect: no vibrational excitation or chemistry (fails in hypersonic stagnation regions).
Means :: Pressure, density and temperature are tied together; enthalpy is just $c_pT$.

## First and second laws

$$
\delta q + \delta w = de \;\;(7.11),\qquad
T\,ds = de + p\,dv \;\;(7.18),\qquad T\,ds = dh - v\,dp \;\;(7.20)
$$

Where:
+ $\delta q$: heat added per unit mass in a small step (J/kg)
+ $\delta w$: work done on the gas per unit mass (J/kg)
+ $s$: entropy per unit mass (J/(kg·K))
+ $v$: specific volume, $1/\rho$ (m³/kg)

$$
ds \ge \frac{\delta q}{T} \;\;(7.16);\qquad \text{adiabatic: } ds \ge 0 \;\;(7.17)
$$

$$
s_2 - s_1 = c_p\ln\frac{T_2}{T_1} - R\ln\frac{p_2}{p_1} \qquad (7.25)
$$

Where:
+ subscripts 1, 2: the two states being compared (e.g. before and after a shock)

Means :: Entropy measures irreversibility. Dissipation (viscosity, conduction, shocks) raises it; an adiabatic reversible process keeps it constant.
Apply :: (7.25) gives the entropy rise across a shock from the static ratios; combined with constant $T_0$, it gives the total-pressure loss: $p_{0,2}/p_{0,1} = e^{-(s_2 - s_1)/R}$, with $p_0$ the total pressure (defined below).

## Isentropic relations

$$
\frac{p_2}{p_1} = \left(\frac{\rho_2}{\rho_1}\right)^{\gamma} = \left(\frac{T_2}{T_1}\right)^{\gamma/(\gamma-1)} \qquad (7.32)
$$

Where:
+ subscripts 1, 2: two points in the same isentropic flow

Assumes :: Adiabatic and reversible (no friction, no heat transfer, no shocks). Calorically perfect gas.
Means :: In isentropic flow, one property ratio fixes the other two.
Apply :: Valid outside boundary layers and away from shocks: most of the flow over a subsonic airfoil, nozzle flow upstream of any shock, flow through expansion waves. Not across shocks.

## Compressibility

$$
\tau = -\frac1v\frac{dv}{dp} \;\;(7.33) \qquad\Rightarrow\qquad d\rho = \rho\,\tau\,dp
$$

Where:
+ $\tau$: compressibility, fractional volume change per unit pressure change (1/Pa)
+ $v$: specific volume (m³/kg)

Liquids have tiny $\tau$; gases large. Whether a gas *flow* is compressible depends on how big $dp$ is, i.e. on the velocity: $dp \sim \rho V\,dV$. Hence the Mach number criterion. From the isentropic relation, $\rho_0/\rho - 1 \approx M^2/2$ ($\rho_0$ = total density, defined below): at $M = 0.3$ density changes by about 4.5%.

## Total (stagnation) conditions

Total temperature/enthalpy :: Value if the flow at a point were slowed to rest **adiabatically**.
Total pressure/density :: Value if it were slowed to rest **isentropically**.

Energy equation for steady, adiabatic, inviscid flow:

$$
h_0 = h + \frac{V^2}{2} = \text{const} \qquad\Rightarrow\qquad c_pT + \frac{V^2}{2} = c_pT_0 \qquad (8.38)
$$

Where:
+ $h_0$: total enthalpy (J/kg)
+ $V$: flow speed (m/s)
+ $T_0$: total (stagnation) temperature (K)

$$
\frac{T_0}{T} = 1 + \frac{\gamma-1}{2}M^2 \;\;(8.40),\qquad
\frac{p_0}{p} = \left(1 + \frac{\gamma-1}{2}M^2\right)^{\gamma/(\gamma-1)} \;\;(8.42),\qquad
\frac{\rho_0}{\rho} = \left(1 + \frac{\gamma-1}{2}M^2\right)^{1/(\gamma-1)} \;\;(8.43)
$$

Where:
+ $T$, $p$, $\rho$: static temperature, pressure and density at the point
+ $T_0$, $p_0$, $\rho_0$: total temperature, pressure and density at the point
+ $M$: local Mach number

Assumes :: $T_0$ relation needs only adiabatic flow; $p_0$, $\rho_0$ relations need isentropic flow. Calorically perfect gas.
Means :: Total-to-static ratios depend only on local Mach number (tabulated in Anderson Appendix A).
Apply :: These are the workhorse equations of compressible flow:

- If the flow field is **adiabatic**, $T_0$ is the same everywhere (including across shocks).
- If it is **isentropic**, $p_0$ is also the same everywhere, so local $M$ gives local $p$ directly.
- Across a shock $T_0$ stays, $p_0$ drops.

| $M$ | $T_0/T$ | $p_0/p$ | $\rho_0/\rho$ |
|---|---|---|---|
| 0.3 | 1.018 | 1.064 | 1.046 |
| 0.8 | 1.128 | 1.524 | 1.351 |
| 1.0 | 1.200 | 1.893 | 1.577 |
| 2.0 | 1.800 | 7.824 | 4.347 |
| 3.0 | 2.800 | 36.73 | 13.12 |

![Isentropic ratios](../img/isentropic-ratios.png "Isentropic total-to-static ratios and area ratio. Generated by scripts/make_aero_plots.py.")

Sonic (starred) conditions, $M = 1$ (a superscript $^*$ marks a property at the point where $M = 1$): $T^*/T_0 = 0.833$, $p^*/p_0 = 0.528$, $\rho^*/\rho_0 = 0.634$.

## Supersonic flow preview

Shocks are very thin regions (a few mean free paths) across which $p$, $\rho$, $T$, $s$ rise and $M$, $V$, $p_0$ fall, while $h_0$ stays the same. Expansion waves are the opposite and are isentropic. Supersonic flow cannot "see" downstream disturbances in advance, which is why it adjusts through waves rather than gradual streamline curvature.
