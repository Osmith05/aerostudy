---
status: draft
sources: Hill & Peterson 2e, 11.4–11.5 (Eqs. 11.27–11.43, Table 11.4)
---

# Rocket heat transfer and cooling

Combustion gas at 3000–3700 K and high pressure flows past the chamber and nozzle walls. Heat flux peaks at the **throat** (highest mass flux $\rho u$, thinnest boundary layer), reaching tens of MW/m² (Table 11.4: 128 MW/m² max for the SSME). No material survives uncooled.


## Key terms

Heat flux :: heat transfer rate per unit area (W/m²).
Regenerative cooling :: running propellant through channels in the chamber wall to carry heat away before it is burned.
Film / transpiration cooling :: injecting propellant along or through the wall to make a cool layer between hot gas and wall.
Ablative cooling :: a wall material that chars and erodes, absorbing heat as it does.
Film (heat transfer) coefficient :: $h$, heat flux divided by the temperature difference driving it (W/(m²·K)).
Thermal resistance :: temperature difference per unit heat flow; resistances in series add.
Recovery (adiabatic wall) temperature :: the temperature an insulated wall would reach in the hot gas flow.
Thermal conductivity :: $k$, how readily a material conducts heat (W/(m·K)).
Thermal diffusivity :: $a = k/(\rho c_p)$, how fast temperature changes spread through a solid (m²/s).
Mixture ratio (O/F) :: oxidizer mass flow divided by fuel mass flow.
Characteristic length :: $L^*$, chamber volume over throat area.

## Cooling methods

| Method | How it works | Used for |
|---|---|---|
| Regenerative | fuel (or oxidizer) flows through channels in the wall before injection; heat returns to the propellant | large liquid engines (RL-10, SSME, HM60) |
| Film / transpiration | propellant injected along or through the wall forms a cooler layer | supplement to regenerative cooling |
| Ablative | wall material chars and erodes, absorbing heat | solid motors, small or throttled engines |
| Radiation | thin refractory wall reaches equilibrium by radiating | small thrusters, nozzle extensions |
| Heat sink | thick wall absorbs heat; limited burn time | short tests, early rockets |

## Regenerative cooling: series thermal resistances

Gas side (convection to the hot wall):

$$
\frac{\dot Q}{A_g} = h_g(T_{wa} - T_{wh}) \qquad (11.27)
$$

Where:
+ $\dot Q$: heat transfer rate (W)
+ $A_g$: gas-side wall area (m²)
+ $h_g$: gas-side film coefficient (W/(m²·K))
+ $T_{wa}$: adiabatic wall (recovery) temperature of the gas (K)
+ $T_{wh}$: hot-side wall surface temperature (K)

Recovery (adiabatic wall) temperature:

$$
r = \frac{T_{wa} - T_g}{T_{0g} - T_g} \qquad (11.28)
$$

Where:
+ $r$: recovery factor
+ $T_g$: local static gas temperature (K)
+ $T_{0g}$: gas stagnation temperature (K)

Wall conduction and coolant-side convection:

$$
\dot Q = \frac{k_wA_w}{L}(T_{wh} - T_{wc}) \;\;(11.29),\qquad \dot Q = h_LA_L(T_{wc} - T_L) \;\;(11.30)
$$

Where:
+ $k_w$: wall thermal conductivity (W/(m·K))
+ $A_w$: wall area for conduction (m²)
+ $L$: wall thickness (m)
+ $T_{wc}$: coolant-side wall temperature (K)
+ $h_L$: coolant-side film coefficient; $A_L$: coolant-side area
+ $T_L$: bulk coolant (liquid) temperature (K)

Steady state, all in series (plus a radiant contribution $\dot Q_r$):

$$
\dot Q = \frac{T_{wa} - T_L + \dot Q_r/(h_gA_g)}{\dfrac{1}{h_gA_g} + \dfrac{L}{k_wA_w} + \dfrac{1}{h_LA_L}} \qquad (11.33)
$$

Where:
+ $\dot Q_r$: radiant heat transfer from the gas (W)

Assumes :: Steady, one-dimensional conduction through the wall; film coefficients known.
Means :: Like an electrical circuit: temperature difference over the sum of resistances. The gas-side film is usually the dominant resistance; the coolant must keep the hot-wall temperature $T_{wh}$ below the material limit (Table 11.4 lists maximum wall temperatures of 600–740 K) while not boiling or decomposing.
Apply :: Design check: compute $h_g$ at the throat, pick wall thickness and conductivity (copper alloys for high $k_w$), then size coolant velocity to give enough $h_L$. Coolant temperature rise over the whole engine is modest (61–254 K in Table 11.4).

## Film coefficients

Coolant side, turbulent pipe-flow correlation:

$$
\frac{h_LD}{k} = 0.023\,Re_D^{0.8}Pr^{0.4} \quad\text{(Dittus-Boelter form; the book writes it as (11.35))}
$$

Where:
+ $D$: coolant channel hydraulic diameter (m)
+ $k$: coolant thermal conductivity (W/(m·K))
+ $Re_D$: Reynolds number based on $D$
+ $Pr$: Prandtl number of the coolant

Gas side, Bartz-type correlation (11.38):

$$
h_g = \left[\frac{0.026}{D^{*0.2}}\left(\frac{\mu^{0.2}c_p}{Pr^{0.6}}\right)_0\left(\frac{p_0}{c^*}\right)^{0.8}\left(\frac{D^*}{r_c}\right)^{0.1}\right]\left(\frac{A^*}{A}\right)^{0.9}\sigma
$$

Where:
+ $D^*$: throat diameter (m)
+ $\mu$, $c_p$, $Pr$: gas viscosity, specific heat, Prandtl number; subscript 0 = at chamber conditions
+ $p_0$: chamber pressure; $c^*$: characteristic velocity
+ $r_c$: throat radius of curvature (m)
+ $A^*/A$: throat area over local area
+ $\sigma$: correction factor for property variation across the boundary layer

Means :: $h_g \propto p_0^{0.8}$ and $\propto (A^*/A)^{0.9}$: higher chamber pressure and the throat region both raise heat flux. $\sigma$ corrects for property variation across the boundary layer.
Apply :: Raising chamber pressure improves $I_{sp}$ and engine size but drives up throat heat flux, the main reason high-pressure engines need very aggressive regenerative cooling.

[TODO: verify the Bartz equation terms against (11.38); extracted text is incomplete. The coolant-side correlation in the book (11.35) is written in Stanton-number form]

## Transient (uncooled) wall heating

For a heat-sink or ablative wall, 1D transient conduction:

$$
\frac{1}{a}\frac{\partial T}{\partial t} = \frac{\partial^2T}{\partial x^2},\qquad a = \frac{k}{\rho c_p} \qquad (11.40)
$$

Where:
+ $T(x, t)$: wall temperature at depth $x$ and time $t$
+ $a$: thermal diffusivity (m²/s)
+ $\rho$, $c_p$: wall density and specific heat

with convective heating at the hot face, $\dot q = h_g(T_{0g} - T) = -k\,\partial T/\partial x$ (11.41), $\dot q$ = heat flux (W/m²). The solution (11.42) gives surface temperature vs time; the time scale is $t \sim k^2/(h_g^2a)$ (11.43).

Means :: Uncooled walls only buy time; burn duration is limited by the surface reaching its melting or decomposition temperature.

## Liquid-propellant engine data (11.5)

| Engine | Thrust (vac) | $p_0$ | Mixture ratio O/F | Area ratio |
|---|---|---|---|---|
| RL-10 | 67 kN | 2.7 MPa | 5.0 | 57 |
| SSME | 2090 kN | 20.5 MPa | 6.0 | 77.5 |
| HM60 (Vulcain) | 900 kN | 10 MPa | 5.1 | 110.5 |

Thrust spans 30:1 and chamber pressure 8:1, yet vacuum $I_{sp}$ values are within a few seconds of each other. Doubling area ratio from 50 to 100 raises $I_{sp}$ by only about 2%.

Characteristic length:

$$
L^* = \frac{V_c}{A^*}
$$

Where:
+ $L^*$: characteristic length (m)
+ $V_c$: chamber volume up to the throat (m³)
+ $A^*$: throat area (m²)

Means :: Chamber volume per unit throat area; a measure of residence time for complete combustion. Typical 0.8–1.0 m for LOX/LH₂ (Table 11.4).
