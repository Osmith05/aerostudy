---
status: draft
sources: Hill & Peterson 2e, 5.4 (Eqs. 5.35–5.45, Table 5.1, Figs. 5.19–5.22)
---

# Turbojet cycle analysis

A compressor raises pressure before combustion, so the engine works at zero flight speed and has a much better thermal efficiency than a ramjet at low Mach. The turbine drives the compressor; what is left over expands in the nozzle.


## Key terms

Turbojet :: a gas turbine where all the air goes through the compressor, burner and turbine, and thrust comes from the hot exhaust jet.
Compressor :: rotating blades that raise the air's pressure, driven by the turbine.
Turbine :: rotating blades that extract work from the hot gas to drive the compressor.
Spool (shaft) :: the shaft connecting compressor and turbine.
Compressor pressure ratio :: $\pi_c = p_{03}/p_{02}$.
Turbine inlet temperature :: $T_{04}$, the hottest gas temperature the turbine blades see; limited by materials and cooling.
Adiabatic (isentropic) efficiency :: actual compared with ideal (isentropic) enthalpy change of a component for the same pressure ratio.
Afterburner :: a second burner between turbine and nozzle that adds thrust at high fuel cost.
Variable-area nozzle :: a nozzle whose throat area can change, needed with an afterburner.
Cooling-air bleed :: compressor air taken off to cool turbine parts.

## Station numbering

A leading 0 in a subscript means stagnation value ($T_{04}$ = stagnation temperature at station 4); a trailing $s$ means the value for an isentropic process.

| Station | Location |
|---|---|
| a | freestream |
| 2 | compressor inlet (diffuser exit) |
| 3 | compressor exit / burner inlet |
| 4 | burner exit / turbine inlet |
| 5 | turbine exit |
| 6 | nozzle inlet (afterburner exit, if fitted) |
| e (7) | nozzle exit |

```mermaid
flowchart LR
  a["a"] --> D["diffuser"] --> s2["2"] --> C["compressor"] --> s3["3"] --> B["burner"] --> s4["4"] --> T["turbine"] --> s5["5"] --> N["nozzle"] --> e["e"]
  T -. "shaft work" .-> C
```

## Component efficiencies

Adiabatic (isentropic) efficiencies compare actual and ideal stagnation-enthalpy changes for the same pressure ratio ($h$ = enthalpy per unit mass; $h_a$, $h_e$ static enthalpy at ambient and at exit; $h_{02s}$ etc. = value reached by an isentropic process to the same pressure):

| Component | Definition | Typical range (book) |
|---|---|---|
| Diffuser $\eta_d$ | $\dfrac{h_{02s} - h_a}{h_{0a} - h_a}$ | 0.7–0.9 (strongly Mach dependent) |
| Compressor $\eta_c$ | $\dfrac{h_{03s} - h_{02}}{h_{03} - h_{02}}$ | 0.85–0.90 |
| Burner $\eta_b$ | actual / ideal energy release | 0.97–0.99 |
| Turbine $\eta_t$ | $\dfrac{h_{04} - h_{05}}{h_{04} - h_{05s}}$ | 0.90–0.95 |
| Nozzle $\eta_n$ | $\dfrac{h_{06} - h_e}{h_{06} - h_{es}}$ | 0.95–0.98 |

Means :: Compressors need **more** work than ideal for a given pressure ratio; turbines give **less** work than ideal. The definitions are written so each $\eta \le 1$.

## Cycle procedure (book's steps 1–7)

Given flight Mach number $M$, ambient pressure $p_a$ and temperature $T_a$, compressor pressure ratio $\pi_c = p_{03}/p_{02}$, turbine inlet temperature $T_{04}$. Subscripts $d$, $c$, $b$, $t$, $n$ on $\gamma$, $c_p$ and $\eta$ mean diffuser, compressor, burner, turbine, nozzle.

**1. Diffuser**

$$
T_{02} = T_a\left(1 + \frac{\gamma_d - 1}{2}M^2\right) \;\;(5.37),\qquad
p_{02} = p_a\left[1 + \eta_d\left(\frac{T_{02}}{T_a} - 1\right)\right]^{\gamma_d/(\gamma_d-1)} \;\;(5.38)
$$

Where:
+ $T_{02}$, $p_{02}$: stagnation temperature (K) and pressure (Pa) at the compressor inlet
+ $\gamma_d$: ratio of specific heats in the diffuser
+ $\eta_d$: diffuser efficiency

**2. Compressor**

$$
p_{03} = \pi_cp_{02} \;\;(5.39),\qquad
T_{03} = T_{02}\left[1 + \frac{1}{\eta_c}\left(\pi_c^{(\gamma_c-1)/\gamma_c} - 1\right)\right] \;\;(5.40)
$$

Where:
+ $T_{03}$, $p_{03}$: compressor exit stagnation temperature and pressure
+ $\eta_c$: compressor efficiency

**3. Burner fuel-air ratio**

$$
f = \frac{T_{04}/T_{03} - 1}{Q_R/(c_pT_{03}) - T_{04}/T_{03}} \qquad (5.41)
$$

Where:
+ $f$: fuel-air ratio
+ $Q_R$: fuel heating value (J/kg)
+ $c_p$: burner gas specific heat (J/(kg·K))

**4. Turbine inlet pressure**: $p_{04} = p_{03}\,(p_{04}/p_{03})$ (5.42), burner pressure ratio given (often ~0.95; 1 if ideal).

**5. Turbine work = compressor work**

$$
\dot m_t(h_{04} - h_{05}) = \dot m_c(h_{03} - h_{02}) \;\;(5.43)
\quad\Rightarrow\quad T_{05} = T_{04} - (T_{03} - T_{02}) \;\;(5.44)
$$

Where:
+ $\dot m_t$, $\dot m_c$: mass flow through turbine and compressor (kg/s)
+ $T_{05}$, $p_{05}$: turbine exit stagnation temperature and pressure

$$
p_{05} = p_{04}\left[1 - \frac{1}{\eta_t}\left(1 - \frac{T_{05}}{T_{04}}\right)\right]^{\gamma_t/(\gamma_t-1)}
$$

Where:
+ $\eta_t$: turbine efficiency; $\gamma_t$: ratio of specific heats in the turbine

**6. Nozzle inlet**: $T_{06} = T_{05}$, $p_{06} = p_{05}$ (no afterburner).

**7. Nozzle exit velocity** (unchoked, $p_e = p_a$)

$$
u_e = \sqrt{2\eta_nc_{p_n}T_{06}\left[1 - \left(\frac{p_a}{p_{06}}\right)^{(\gamma_n-1)/\gamma_n}\right]} \qquad (5.45)
$$

Where:
+ $u_e$: exhaust speed (m/s)
+ $\eta_n$: nozzle efficiency; $c_{p_n}$, $\gamma_n$: nozzle gas properties
+ $T_{06}$, $p_{06}$: nozzle inlet stagnation temperature and pressure

**Result**

$$
\frac{\mathcal F}{\dot m_a} = (1 + f)u_e - u \;\;(5.35),\qquad \text{TSFC} = \frac{f}{(1 + f)u_e - u} \;\;(5.36)
$$

Where:
+ $\mathcal F/\dot m_a$: specific thrust (N·s/kg)
+ $u$: flight speed (m/s)
+ TSFC: fuel mass flow per unit thrust (kg/(N·s))

Assumes :: Steady, adiabatic components; constant $\gamma$ within each component; $\dot m_tc_{p_t} \approx \dot m_cc_{p_c}$ (fuel addition roughly offsets cooling-air bleed); nozzle expands to ambient.
Means :: Pressure ratio and turbine inlet temperature are the two design levers. The turbine only has to supply the compressor, so the energy left in the gas after the turbine sets the jet velocity.
Apply :: Worked static example ($\pi_c = 10$, $T_{04} = 1500$ K, Table 5.1 efficiencies) in [Set 1](../problems/ps1-airbreathing.md): $T_{03} = 581$ K, $f = 0.0235$, $T_{05} = 1208$ K, $u_e = 870$ m/s, $\mathcal F/\dot m_a = 0.89$ kN·s/kg, TSFC $= 0.026$ kg/(kN·s).

## Parametric trends

![Turbojet trends](../img/turbojet-cycle.png "Specific thrust and TSFC vs compressor pressure ratio for three turbine inlet temperatures, using the book's Table 5.1 efficiencies and burner pressure ratio 1. Generated by scripts/make_prop_plots.py.")

| Change | Specific thrust | TSFC |
|---|---|---|
| Raise $\pi_c$ (from low values) | rises to a maximum at moderate $\pi_c$, then falls | falls, flattening at high $\pi_c$ |
| Raise $T_{04}$ | rises strongly | rises a little at fixed $\pi_c$, but allows a higher optimum $\pi_c$ |
| Raise flight Mach | falls (ram drag) | rises |

Means :: Best specific thrust and best TSFC occur at different pressure ratios. A higher turbine inlet temperature moves both optima to higher pressure ratio: the historical driver for turbine cooling and materials work.

Table 5.1 values used by the book (and the plot): $\eta_d = 0.97$, $\eta_c = 0.85$, $\eta_b = 1.00$, $\eta_t = 0.90$, $\eta_n = 0.98$; $\gamma$ = 1.40, 1.37, 1.35, 1.33, 1.36 for diffuser, compressor, burner, turbine, nozzle; $Q_R = 45$ MJ/kg. Conditions: sea level static; $M = 0.85$ at 12.2 km (18.75 kPa, 216.7 K); $M = 2$ at 18.3 km; $M = 3$ at 24.4 km.

[TODO: Table 5.1 does not state a burner stagnation-pressure ratio; the plot assumes $p_{04} = p_{03}$. Check against the book's Figs. 5.19–5.22]

## Afterburning

Burning extra fuel between turbine and nozzle raises the nozzle inlet temperature $T_{06}$ (to ~2000 K or more, not limited by turbine blades) and so $u_e$. Large thrust increase for takeoff and supersonic dash, at a much higher TSFC because the heat is added at low pressure. Needs a variable-area nozzle to pass the larger volume flow without changing the turbine operating point (General Electric F404 example in the book).
