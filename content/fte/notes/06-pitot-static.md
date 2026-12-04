---
status: draft
sources: Lectures 4.0, 4.11 Why Pitot-Static Testing, 4.12 How to do PS Testing; Pitot Statics Summary Cluebag; Gregory & Liu ch. 8
---

# Pitot-static calibration


## Key terms

Pitot-static system :: the pitot tube (total pressure), static ports (static pressure) and tubing that feed the airspeed indicator, altimeter and air data computer.
Air data computer (ADC) :: the box that converts pitot and static pressures (and temperature) into altitude, airspeed and Mach.
Position error :: the difference between the pressure at the static port and true ambient pressure, caused by the airplane's own flow field around the port.
Instrument error :: error in the gauge or transducer itself, found by bench calibration.
Lag :: delay in the indicated value because pressure takes time to travel through the tubing.
Correction ($\Delta$) :: the amount added to a reading to get the better value.
RVSM :: reduced vertical separation minimum: 1000 ft vertical spacing between FL290 and FL410, allowed only for aircraft with small altimetry errors.
FL (flight level) :: pressure altitude in hundreds of feet (FL290 = 29,000 ft).
ASE :: altimetry system error, the total altitude error of the system.
Ground effect :: the change in aerodynamics close to the ground (less downwash) that would corrupt the calibration.
Pacer aircraft :: a calibrated aircraft flown in formation to provide reference air data.

## Why it comes first

- Performance, flying qualities, systems and operational tests all depend on altitude, airspeed, temperature or Mach.
- The same flow disturbances that make the airplane fly also corrupt the static and total pressure the pitot-static system senses.
- Airspace compliance: RVSM cut vertical separation from 2000 ft to 1000 ft between FL290 and FL410 (domestic since 20 Jan 2005), which requires showing small altimetry errors.
- Any modification that touches the airflow near the ports (new antenna, pod, mold-line change) or the air data computer/software needs recalibration.

## Error sources

| Error | Cause | How handled |
|---|---|---|
| Instrument error | gauge or transducer imperfection | lab calibration → $\Delta H_{ic}$, $\Delta V_{ic}$ |
| Lag | pneumatic tubing delays pressure changes | stabilized points, or lag correction |
| Position error | static port sees local pressure $P_s \ne P_a$ | flight test → $\Delta H_{pc}$, $\Delta V_{pc}$, $\Delta M_{pc}$ |
| Total pressure error | probe misaligned or in a shock/wake | usually assumed zero subsonic at small AOA |

Static position error usually dominates. It depends on Mach, angle of attack (so weight and load factor, $n$ = lift/weight) and configuration. In the table, $H$ = altitude, $V$ = airspeed, $M$ = Mach number; $P_s$ = pressure sensed at the static port and $P_a$ = true ambient pressure.

## Terminology ("subscript cluebag")

Corrections ($\Delta$) are always **added** to what you have.

| Symbol | Meaning |
|---|---|
| $P_a$ | actual free-stream ambient pressure |
| $P_T$ | total pressure sensed by the pitot tube |
| $P_s$ | pressure sensed at the static source |
| $\Delta P_p = P_s - P_a$ | static position error |
| $q_c = P_T - P_a$ | true impact pressure |
| $q_{c_{ic}} = P_T - P_s$ | measured (instrument-corrected) impact pressure |
| subscript $i$ | indicated (gauge reading) |
| subscript $ic$ | instrument corrected |
| subscript $pc$ | position (and instrument) corrected |

$$
H_{ic} = H_i + \Delta H_{ic},\qquad H_c = H_{ic} + \Delta H_{pc}
$$

Where:
+ $H_i$, $H_{ic}$, $H_c$: indicated, instrument-corrected and calibrated (pressure) altitude
+ $\Delta H_{ic}$: instrument correction from lab calibration
+ $\Delta H_{pc}$: position correction from flight test

$$
V_{ic} = V_i + \Delta V_{ic},\qquad V_c = V_{ic} + \Delta V_{pc}
$$

Where:
+ $V_i$, $V_{ic}$, $V_c$: indicated, instrument-corrected and calibrated airspeed
+ $\Delta V_{ic}$, $\Delta V_{pc}$: instrument and position corrections to airspeed

$$
M_c = M_{ic} + \Delta M_{pc}
$$

Where:
+ $M_{ic}$, $M_c$: instrument-corrected and calibrated Mach number
+ $\Delta M_{pc}$: position correction to Mach

(Strictly $H_c = H_{pc}$ + residual errors.)

Small-error link between static pressure error and altitude error:

$$
\Delta H_{pc} \approx \frac{\Delta P_p}{\rho g}
$$

Where:
+ $\Delta P_p$: static position error, $P_s - P_a$
+ $\rho$: ambient density
+ $g$: gravitational acceleration

with sign such that $P_s > P_a$ (port reads high pressure) makes the altimeter read **low**, so $\Delta H_{pc} > 0$.

## Flight test methods

| Method | Measures | Pros | Cons |
|---|---|---|---|
| Tower fly-by | true $H_c$ by triangulation from a tower with a grid | simple; most accurate of the classic methods; popular for military | needs tower and clear area; fast, low flight (safety); subsonic, low altitude only; $\Delta V_{pc}$ error grows at low speed |
| Pacer aircraft | compare to a calibrated pacer's $H$ and $V$ | few speed limits; efficient; speed data in dives above $V_H$ | resolution limited by both pilots reading gauges |
| Trailing cone | $P_a$ measured ~1 aircraft length (2 spans) behind, out of the pressure field | measures the source of error ($\Delta P_p$) directly; no speed limit; efficient | needs deploy/recovery; no temperature reference; large lag, stabilized points only |
| Trailing bomb | calibrated static source hung below the aircraft | undisturbed static; good for helicopters | ~200 kt limit (bomb instability); needs recovery system |
| GPS methods | ground speed on multiple headings → TAS (and wind) | no tower or pacer | needs steady wind, careful heading control |

### Tower fly-by

```mermaid
flowchart LR
  A["fly past tower at<br/>constant Vi, Hi"] --> B["tower reads grid line<br/>and tower H_c, T"]
  B --> C["true aircraft H_c =<br/>H_c,tower + grid height × (T_std/T_test)"]
  C --> D["ΔH_pc = H_c − H_ic"]
  D --> E["ΔP_p → ΔV_pc, ΔM_pc"]
```

$$
H_c = H_{c,tower} + d\,\frac{T_{std}}{T_{test}}, \qquad d = (\text{grid reading}) \times (\text{ft/div})
$$

Where:
+ $H_{c,tower}$: pressure altitude of the tower's reference point (ft)
+ $d$: geometric height of the aircraft above that point, read from the grid (ft)
+ $T_{std}$: standard-day temperature at that pressure altitude (absolute)
+ $T_{test}$: measured ambient temperature (absolute)

The temperature ratio converts a geometric height into a pressure-altitude increment. Edwards grid constant: 31.4 ft/div.

Procedure considerations:

- Many passes at different speeds, from about $1.3V_S$ up to below sonic.
- Repeat for each configuration (cruise, approach, landing) and for weight at low speed (transports, because AOA changes).
- Fly above about one wingspan to stay out of ground effect.
- Record: aircraft $H_i$, $V_i$, weight $W$, configuration, indicated temperature $T_i$; tower $H_c$, grid reading, ambient temperature $T$.

$V_S$ is the stall speed; $1.3V_S$ is a common minimum test speed.

### GPS (ground-speed) method

Fly constant indicated airspeed and altitude on three (or four) headings; the ground-speed vectors lie on a circle whose radius is the true airspeed and whose center offset is the wind. Convert $V_t$ back to $V_c$ and compare with $V_{ic}$ to get $\Delta V_{pc}$.

[TODO: add the three-leg GPS solution equations from lecture 4.12 / Gregory & Liu 8.4]

## Regulatory limits

| Rule | Limit |
|---|---|
| Part 23 (ASTM F3229 §4.3.1), Part 25.1325(e) ($V_{S0}$ = stall speed in landing configuration, $V_{S1}$ = stall speed in a specified configuration, $V_{SR}$ = reference stall speed) | altitude error ≤ ±30 ft per 100 kt at sea level, over $1.3V_{S0}$–$1.8V_{S1}$ (or $1.23V_{SR0}$–$1.7V_{SR1}$) |
| RVSM, 14 CFR 91.180 and Part 91 App. G | FL290–FL410: largest absolute ASE < 80 ft; mean ASE + 3σ < 200 ft, where σ is the standard deviation of ASE across the fleet (group approval) |

Check the current regulation text before using these; the lecture marks them as illustrative.

## Data products

Position-error curves: $\Delta V_{pc}$ and $\Delta H_{pc}$ versus $V_{ic}$, one line per altitude, for each configuration (example in lecture: T-38A cruise configuration, flight-test data basis). Static-source error is often reduced to the **static position error coefficient** $\Delta P_p/q_{c_{ic}}$ versus $M_{ic}$, which collapses altitudes onto one curve.
