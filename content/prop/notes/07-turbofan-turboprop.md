---
status: draft
sources: Hill & Peterson 2e, 5.5–5.6 (Eqs. 5.46–5.54)
---

# Turbofan, turboprop and turboshaft

All three apply the lesson from [propulsive efficiency](04-thrust-efficiency.md): spread the jet energy over more mass flow at lower velocity.


## Key terms

Turbofan :: a gas turbine with a large fan; part of the air (bypass) goes through the fan only, the rest (core) through the full gas generator.
Bypass ratio :: $B$, bypass air mass flow divided by core air mass flow.
Fan pressure ratio :: $\pi_f$, stagnation pressure rise across the fan.
Core (gas generator) :: compressor, burner and the turbine that drives them.
Turboprop :: a gas turbine whose power turbine drives a propeller through a gearbox.
Turboshaft :: a gas turbine that delivers shaft power to a rotor or generator rather than thrust.
Free (power) turbine :: a turbine on a separate shaft that drives only the output load.
Mixed exhaust :: core and bypass streams combined before a single nozzle.
Equivalent shaft power :: shaft power plus the jet thrust converted to an equivalent power.

## Turbofan

Part of the air passes through a fan only (bypass stream), and the turbine drives the fan as well as the compressor.

Bypass ratio :: $B = \dot m_{a,fan}/\dot m_{a,core}$. Military low-bypass: 0.3–1. Civil high-bypass: 5–12.

```mermaid
flowchart LR
  A["inlet"] --> F["fan<br/>π_f"]
  F -- "bypass, B ṁ" --> FN["fan nozzle<br/>u_ef"]
  F -- "core, ṁ" --> C["compressor"] --> BU["burner"] --> T["turbine"] --> N["core nozzle<br/>u_e"]
  T -. "drives fan + compressor" .-> F
```

### Thrust and fuel consumption

$$
\frac{\mathcal F}{\dot m_a} = (1 + f)u_e - u + B(u_{ef} - u),\qquad
\text{TSFC} = \frac{f}{(1 + f)u_e - u + B(u_{ef} - u)} \qquad (5.47)
$$

Where:
+ $\mathcal F$: total thrust (N)
+ $\dot m_a$: core air mass flow (kg/s)
+ $f$: fuel-air ratio of the core
+ $u_e$: core exhaust speed; $u_{ef}$: fan (bypass) exhaust speed (m/s)
+ $u$: flight speed (m/s)
+ $B$: bypass ratio

($\dot m_a$ = core airflow, $f$ = fuel per unit core airflow.)

### Extra cycle steps (fan)

$$
p_{08} = \pi_fp_{02} \;\;(5.48),\qquad
T_{08} = T_{02}\left[1 + \frac{1}{\eta_f}\left(\pi_f^{(\gamma_f-1)/\gamma_f} - 1\right)\right] \;\;(5.49)
$$

Where:
+ station 8: fan exit (bypass stream); station 2: fan inlet
+ $\pi_f$: fan pressure ratio
+ $\eta_f$: fan efficiency; $\gamma_f$: ratio of specific heats in the fan
+ $T_{08}$, $p_{08}$: fan exit stagnation temperature and pressure

$$
u_{ef} = \sqrt{2\eta_{fn}\frac{\gamma_f}{\gamma_f - 1}RT_{08}\left[1 - \left(\frac{p_a}{p_{08}}\right)^{(\gamma_f-1)/\gamma_f}\right]} \qquad (5.50)
$$

Where:
+ $\eta_{fn}$: fan nozzle efficiency
+ $R$: gas constant (J/(kg·K))
+ $p_a$: ambient pressure

Turbine work now supplies compressor **and** fan:

$$
T_{05} = T_{04} - (T_{03} - T_{02}) - B(T_{08} - T_{02}) \qquad (5.51)
$$

Where:
+ $T_{03}$, $T_{04}$, $T_{05}$: compressor exit, turbine inlet and turbine exit stagnation temperatures (K)

Assumes :: Same as turbojet analysis; separate exhaust streams; $\dot mc_p$ equal across turbine and compressors.
Means :: The core gives up more of its energy in the turbine, lowering core $u_e$; the bypass stream gets a modest $u_{ef}$. Total thrust for the same fuel goes up because $\eta_p$ goes up.
Apply :: Example (Set 1): core flow 100 kg/s, $f = 0.025$, $u_e = 500$, $B = 5$, $u_{ef} = 300$, $u = 250$ m/s → $\mathcal F = 26.3 + 25.0 = 51.3$ kN; half the thrust comes from the fan stream. TSFC = 0.049 kg/(kN·s).

> [!KEY]
> For a given core, higher bypass ratio and lower fan pressure ratio raise propulsive efficiency and cut TSFC, but lower thrust per unit total airflow (bigger, heavier fan and nacelle drag). Optimum $B$ falls as flight Mach number rises.

Optimum fan pressure ratio for fixed $B$: the one that gives equal-ish jet velocities, roughly $u_{ef} \approx u_e$ (more precisely $u_{ef}$ slightly less than $u_e$ once component efficiencies are included). [TODO: confirm the optimum-fan-pressure-ratio statement in 5.5]

Mixed-exhaust turbofans combine the two streams before one nozzle; mixing losses vs a small gain from equalizing velocities.

## Turboprop and turboshaft

A free (power) turbine extracts most of the available enthalpy drop and drives a propeller through a gearbox (turboprop) or a rotor or generator (turboshaft). Some energy is left for jet thrust.

Let $\Delta h$ = available enthalpy drop after the gas-generator turbine and $\alpha$ = fraction taken by the power turbine. Then

$$
\mathcal F = \frac{\eta_{pr}\eta_g\eta_{pt}\,\alpha\,\Delta h\,\dot m}{u} + \dot m\left(\sqrt{2(1 - \alpha)\eta_n\Delta h} - u\right) \qquad (5.53)
$$

Where:
+ $\Delta h$: enthalpy drop available after the gas-generator turbine (J/kg)
+ $\alpha$: fraction of $\Delta h$ taken by the power turbine (here not an angle)
+ $\eta_{pr}$, $\eta_g$, $\eta_{pt}$, $\eta_n$: propeller, gearbox, power-turbine and nozzle efficiencies
+ $\dot m$: gas mass flow (kg/s)

Maximizing over $\alpha$ (my derivation of the book's (5.54)):

$$
\alpha_{opt} = 1 - \frac{u^2}{2\Delta h}\,\frac{\eta_n}{(\eta_{pr}\eta_g\eta_{pt})^2}
$$

Where:
+ $\alpha_{opt}$: split that maximizes thrust at flight speed $u$

Assumes :: Fixed component efficiencies (propeller $\eta_{pr}$, gearbox $\eta_g$, power turbine $\eta_{pt}$, nozzle $\eta_n$), flight speed and $\Delta h$.
Means :: At low speed almost all the energy should go to the propeller ($\alpha \to 1$); as speed rises, more is left for the jet.
Apply :: Turboprops dominate below about $M = 0.6$: very high propulsive efficiency, but propeller efficiency drops off at high tip Mach numbers.

Equivalent shaft power $\mathcal P_{es}$ (W) lumps the jet thrust into a shaft-power figure so that $\eta_{pr}\mathcal P_{es}$ = total thrust power (5.12b); BSFC (brake specific fuel consumption, fuel flow per unit shaft power) is quoted per equivalent shaft power.

[TODO: check sign and placement of efficiencies in (5.54) against the book; the extracted equation was garbled]
