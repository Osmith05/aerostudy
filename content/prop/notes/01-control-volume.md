---
status: draft
sources: Hill & Peterson 2e, 2.1–2.2 (Eqs. 2.1–2.11)
---

# Control-volume laws for fluid streams

Propulsion analysis is almost always done with a **control volume** (fixed region of space that fluid crosses), not a **system** (fixed mass of fluid). The four laws below are the tools for every engine and rocket in the course.

System :: fixed collection of matter; boundary can move and deform; no mass crosses it.
Control volume :: fixed region in space; mass crosses its surface (the control surface) freely; location chosen for convenience.


## Key terms

Control surface :: the closed boundary of a control volume; flow crosses it.
Steady flow :: nothing inside the control volume changes with time, so storage terms are zero.
Mass flow rate :: $\dot m$, mass crossing a surface per unit time (kg/s).
Thrust :: the propulsive force an engine or rocket produces, a reaction to the momentum it gives the exhaust.
Enthalpy :: $h = e + pv$, internal energy plus flow work, per unit mass.
Stagnation enthalpy :: $h_0 = h + u^2/2$, enthalpy including kinetic energy.
Shaft work :: work delivered by or to a rotating shaft (compressor, turbine, pump).
Flow work :: the work $pv$ needed to push fluid into or out of the control volume.
Adiabatic :: no heat transfer.
Reversible :: no friction, mixing, shocks or heat transfer across finite temperature differences; entropy is not generated.
Entropy :: $s$, a property that stays constant in reversible adiabatic flow and rises with losses.
Fuel-air ratio :: $f = \dot m_f/\dot m_a$, mass of fuel burned per mass of air.
Heating value :: $Q_R$, energy released per kg of fuel burned (J/kg).

## Mass

$$
\frac{d}{dt}\int_{CV}\rho\,dV + \int_{CS}\rho\,\mathbf u\cdot\mathbf n\,dA = 0 \qquad (2.2)
$$

Where:
+ $CV$, $CS$: control volume and control surface
+ $\rho$: density (kg/m³)
+ $dV$: volume element (m³); $dA$: area element of the control surface (m²)
+ $\mathbf u$: flow velocity (m/s)
+ $\mathbf n$: outward unit normal of the surface, so $\mathbf u\cdot\mathbf n > 0$ is outflow

Assumes :: Nothing beyond conservation of mass.
Means :: Mass stored inside changes only by net flow across the surface.
Apply :: Steady flow: $\sum\dot m_{out} = \sum\dot m_{in}$. Jet engine: $\dot m_e = \dot m_a + \dot m_f = \dot m_a(1 + f)$, where $\dot m_e$ = exhaust mass flow, $\dot m_a$ = air mass flow, $\dot m_f$ = fuel mass flow and $f$ = fuel-air ratio.

## Momentum

$$
\sum\mathbf F = \frac{d}{dt}\int_{CV}\rho\mathbf u\,dV + \int_{CS}\rho\mathbf u(\mathbf u\cdot\mathbf n)\,dA \qquad (2.4)
$$

Where:
+ $\sum\mathbf F$: net external force on the control-volume contents: pressure and shear on the surface plus body forces and strut reactions (N)

Assumes :: Inertial (non-accelerating) control volume, velocities measured relative to it.
Means :: Net force on the contents = rate of momentum storage + net momentum outflow.
Apply :: This is where every thrust equation comes from ([thrust page](04-thrust-efficiency.md), [rockets](09-rocket-vehicles.md)). Choose the control surface so that pressure on it is known (ambient everywhere except the jet exit plane) and so that it cuts through the engine mounts, where the thrust force acts.

> [!KEY]
> Thrust is a reaction force. Draw the CV around the engine, cut the mounting strut, and the momentum equation gives the force the strut must carry.

## Energy (first law)

For a system: $Q = \Delta E_0 + W$ (2.5), with $E_0 = E + \tfrac12mu^2 + mgz$ (2.6). Here $Q$ = heat added, $W$ = work done by the system, $E$ = internal energy, $m$ = mass, $u$ = speed, $g$ = gravity, $z$ = height.

Control-volume form, steady flow, one inlet and one outlet:

$$
\dot Q - \dot W_s = \dot m\left[\left(h + \frac{u^2}{2} + gz\right)_{out} - \left(h + \frac{u^2}{2} + gz\right)_{in}\right]
$$

Where:
+ $\dot Q$: heat transfer rate into the stream (W)
+ $\dot W_s$: shaft power out of the stream (W)
+ $\dot m$: mass flow rate (kg/s)
+ $h$: enthalpy per unit mass (J/kg)
+ $u$: flow speed (m/s)
+ $z$: height (m)

Assumes :: Steady flow; $\dot W_s$ is shaft work only (flow work $pv$ is folded into enthalpy $h = e + pv$). Gravity is usually negligible for gas streams.
Means :: Heat in minus shaft work out equals the rise in stagnation enthalpy of the stream.
Apply :: Define stagnation enthalpy $h_0 = h + u^2/2$. Then each component is one line:

Station numbers (2 = compressor inlet, 3 = compressor exit, 4 = turbine inlet, 5 = turbine exit) follow the [turbojet page](06-turbojet.md); a leading 0 means stagnation value ($h_{03}$ = stagnation enthalpy at station 3). $\dot W_c$, $\dot W_t$ = compressor and turbine power; $\dot m_t$ = mass flow through the turbine.

| Component | Steady-flow energy equation |
|---|---|
| Diffuser, nozzle (adiabatic, no work) | $h_{0,out} = h_{0,in}$ |
| Compressor (adiabatic) | $\dot W_c = \dot m(h_{03} - h_{02})$ |
| Turbine (adiabatic) | $\dot W_t = \dot m_t(h_{04} - h_{05})$ |
| Combustor (heat from fuel) | $(\dot m_a + \dot m_f)h_{04} = \dot m_ah_{03} + \dot m_fQ_R$ (approx.) |

## Entropy (second law)

$$
dS \ge \frac{dQ}{T} \;\;(2.10),\qquad
\frac{d}{dt}\int_{CV}\rho s\,dV + \int_{CS}\rho s\,\mathbf u\cdot\mathbf n\,dA \ge \int_{CS}\frac{\dot q}{T}\,dA \;\;(2.11)
$$

Where:
+ $S$: entropy of the system (J/K); $s$: entropy per unit mass (J/(kg·K))
+ $dQ$: heat added (J)
+ $T$: absolute temperature where the heat crosses the boundary (K)
+ $\dot q$: heat flux through the control surface (W/m²)

Assumes :: General; equality only for reversible processes.
Means :: Real processes (friction, shocks, mixing, heat transfer across finite $\Delta T$) generate entropy.
Apply :: For adiabatic flow, $s_{out} \ge s_{in}$. Entropy rise = loss of stagnation pressure for a perfect gas at constant $h_0$:

$$
s_2 - s_1 = -R\ln\frac{p_{02}}{p_{01}}\quad\text{(adiabatic, perfect gas)}
$$

Where:
+ $R$: gas constant (J/(kg·K))
+ $p_{01}$, $p_{02}$: stagnation pressure at states 1 and 2 (Pa)

which is why component losses are expressed as stagnation-pressure ratios ($r_d = p_{02}/p_{0a}$, the diffuser stagnation-pressure ratio from ambient $a$ to compressor inlet 2, etc.) or adiabatic efficiencies ([turbojet](06-turbojet.md)).

## Gibbs equation

$$
T\,ds = de + p\,dv \;\;(2.12) \qquad\Leftrightarrow\qquad T\,ds = dh - v\,dp
$$

Where:
+ $e$: internal energy per unit mass (J/kg)
+ $v$: specific volume, $1/\rho$ (m³/kg)
+ $p$: pressure (Pa)

Relates property changes only; holds for any process between equilibrium states, reversible or not.
