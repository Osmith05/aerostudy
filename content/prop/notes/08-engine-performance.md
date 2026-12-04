---
status: draft
sources: Hill & Peterson 2e, 5.7 (Eqs. 5.55–5.65)
---

# Engine performance and corrected parameters

Cycle analysis gives design-point numbers. Real engines run off-design across altitude, Mach number and throttle setting. Dimensional analysis collapses all that into a few curves.

## Dimensional analysis of engine performance

For a given engine geometry, thrust depends on

$$
\mathcal F = f(u,\ N,\ \dot m_fQ_R,\ p_a,\ T_a,\ \mu,\ R,\ \gamma,\ D,\ \text{design}) \qquad (5.56)
$$

($N$ = shaft speed, $D$ = a size.) Grouping into dimensionless parameters and treating $\gamma$, $R$, $D$, $Q_R$ as fixed and Reynolds-number effects as small:

$$
\frac{\mathcal F}{p_aD^2},\ \ \frac{\dot m_fQ_R}{p_aD^2\sqrt{RT_a}} = f\!\left(M,\ \frac{ND}{\sqrt{RT_a}},\ Re\right) \qquad (5.58)
$$

With standard sea-level reference values, define

$$
\delta = \frac{p_a}{p_{SL}},\qquad \theta = \frac{T_a}{T_{SL}}
$$

and the corrected parameters (often using inlet stagnation values $\delta_2$, $\theta_2$):

| Corrected parameter | Form |
|---|---|
| Corrected thrust | $\mathcal F/\delta$ |
| Corrected fuel flow | $\dot m_f/(\delta\sqrt\theta)$ |
| Corrected shaft speed | $N/\sqrt\theta$ |
| Corrected airflow | $\dot m_a\sqrt\theta/\delta$ |

$$
\frac{\mathcal F}{\delta},\ \frac{\dot m_f}{\delta\sqrt\theta} = f\!\left(M,\ \frac{N}{\sqrt\theta}\right) \qquad (5.60)
$$

Assumes :: Same engine, constant $\gamma$ and $Q_R$, combustion efficiency unchanged, Reynolds number effects negligible (fails at high altitude/low Re).
Means :: Data taken at any altitude and temperature fall on one map when plotted in corrected form. Engine behavior at altitude follows from sea-level tests.
Apply :: Same logic as the $W/\delta$ cruise method in flight test ([FTE cruise](#/c/fte/cruise)) and turbine-engine corrected parameters in data standardization. Corrected speed $N/\sqrt\theta$ fixes compressor operating point (blade Mach numbers).

## Matching engine to airframe

Aircraft side, also nondimensional:

$$
C_L = \frac{2L}{\gamma M^2p_aS},\qquad C_D = \frac{2D}{\gamma M^2p_aS} \qquad (5.62),\ (5.63)
$$

so required thrust in level flight scales as

$$
\frac{D}{p_aS} = f\!\left(M,\ \frac{L}{p_aS}\right) \qquad (5.65)
$$

Apply :: Plot engine available $\mathcal F/\delta$ and airframe required $D/\delta$ against $M$ for a given $W/\delta$: their intersection is the maximum level-flight Mach number; the gap is excess thrust for climb and acceleration (specific excess power, [FTE energy methods](#/c/fte/energy-methods)).

## Typical behavior

- Thrust falls with altitude roughly in proportion to $\delta$ (ambient density and pressure).
- TSFC falls slightly with altitude in the troposphere (colder inlet air raises cycle efficiency), then is flat in the isothermal stratosphere.
- At fixed corrected speed, thrust falls and TSFC rises with flight Mach number for turbofans (ram drag grows).

[TODO: summarize the book's measured performance curves (Fig. 5.43) once read]
