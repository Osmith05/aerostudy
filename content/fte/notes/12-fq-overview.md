---
status: draft
sources: Lectures 7.0 Overview of FQ Testing, 7.1 Parameter Estimation; FQEqsF3; Flying Qualities Simulator Lab Guide
---

# Flying qualities overview and parameter estimation


## Key terms

Flying qualities (FQ) :: the airplane's own (open-loop) stability and control characteristics.
Handling qualities (HQ) :: how easily and precisely a pilot can do a task with the airplane (closed loop), including workload.
Open loop / closed loop :: open loop: a fixed input is applied and the response observed. Closed loop: the pilot (or autopilot) continuously corrects based on the response.
Static stability :: the initial tendency to return toward equilibrium after a disturbance.
Dynamic stability :: whether the motion after a disturbance dies out over time.
Stick-fixed / stick-free :: controls held in place versus released to float with the airflow.
Lat-dir :: lateral-directional: roll and yaw motion together.
Short period, phugoid, Dutch roll, roll, spiral :: the classic aircraft dynamic modes; see [AFD longitudinal](#/c/afd/longitudinal-modes) and [lateral](#/c/afd/lateral-modes) modes.
CAP :: control anticipation parameter, initial pitch acceleration per unit steady-state load factor.
PIO :: pilot-induced oscillation: an oscillation caused by the pilot's own corrections being out of phase with the aircraft response.
Cooper-Harper rating :: a 1–10 pilot rating of handling qualities for a defined task (1 best).
Doublet :: a control input up then down (or left then right) of equal size, used to excite a mode.
Frequency sweep :: a sinusoidal input whose frequency rises steadily, used to measure frequency response.
Stability derivative :: the rate of change of a force or moment coefficient with a motion variable, e.g. $C_{m_\alpha} = \partial C_m/\partial\alpha$.
Control derivative :: the rate of change of a force or moment coefficient with a control deflection, e.g. $C_{m_{\delta_e}}$.
Parameter estimation :: finding the stability and control derivatives that make a model match measured flight data.
Aero-servo-elasticity (ASE) :: interaction between aerodynamics, the flexible structure and the flight control system.

## Four themes

1. **Flying qualities vs handling qualities.** Flying qualities (FQ): the airplane's open-loop stability and control characteristics (static and dynamic stability, control power, trim). Handling qualities (HQ): how well a pilot can perform a task with it, closed loop, including workload.
2. **Handling qualities matter** because they decide whether the airplane can do its mission safely.
3. **Model validation**: confirm or update the aero and control-law models used for design, simulation and envelope expansion.
4. **Build-up approach**: step through risk in small increments.

## What FQ testing covers

| Area | Examples |
|---|---|
| Static stability | stick-fixed and stick-free, longitudinal and lat-dir |
| Dynamic stability | short period, phugoid, Dutch roll, roll, spiral |
| Control response / power | rate, CAP, control harmony, time delay |
| Trim | can the vehicle hold steady flight without excessive force or deflection? |
| Pilot workload and HQ | Bedford workload scale, PIO ratings, Cooper-Harper ratings |

Test types in a program: ground test → first flight → envelope expansion → FQ → HQ → high AOA (angle of attack) → failure states ($V_{MCG}$, $V_{MCA}$, $V_{MU}$, defined below) → structures and ASE → stores carriage and separation.

**Ground test**: pilot-in-the-loop sim, iron bird (a ground rig with the real flight-control hardware and hydraulics) / HITL (hardware in the loop), ground vibration test, rigid-body limit cycle, structural coupling, redundancy management.

**First flight priority: land safely.** Takeoff itself violates the build-up principle, so first flights focus on HQ, aero-servo-elasticity and basic model validation.

## Flying qualities FTTs

| FTT | Purpose |
|---|---|
| Singlets, doublets, impulses, steps, frequency sweeps | dynamic modes, parameter estimation, frequency response |
| Stabilized points and level accel/decel | longitudinal static stability |
| Trim shot in descent | flight-path stability |
| Stabilized g, wind-up turn | maneuvering stability (stick force per g) |
| Bank-to-bank rolls | roll performance, roll mode |
| Steady heading sideslip (SHSS) and wings-level sideslip | lat-dir static stability |
| Abrupt release from SHSS | Dutch roll |

## Instrumentation considerations

- Sample rate and aliasing (Nyquist frequency).
- Bus parameters vs hardwired signals (bus data may be filtered, delayed or skewed).
- Real time (safety monitoring) vs post flight (analysis).
- Programmable test inputs (repeatable doublets and sweeps), dial-a-gain (in-flight selectable control-law gains), flight test HUD (head-up display) cues (watch time skews), TM (telemetry) audio and video.

### Second-order relations (FQ formula sheet)

$$
\omega_d = \omega_n\sqrt{1-\zeta^2},\qquad
\omega_n = \frac{\omega_d}{\sqrt{1-\zeta^2}},\qquad
\theta = \tan^{-1}\frac{\mathrm{Im}}{\mathrm{Re}},\qquad \zeta = \cos\theta
$$

Where:
+ $\omega_d$: damped natural frequency, the frequency of the observed oscillation (rad/s)
+ $\omega_n$: undamped natural frequency (rad/s)
+ $\zeta$: damping ratio
+ $\mathrm{Re}$, $\mathrm{Im}$: real and imaginary parts of the mode's eigenvalue (pole)

where $\theta$ is the angle of the pole measured from the negative real axis.

Log decrement (logarithmic decrement) from successive peak amplitudes $x_1, x_2$ one period apart: $\delta = \ln(x_1/x_2)$, $\zeta = \delta/\sqrt{4\pi^2 + \delta^2}$.

## Handling qualities build-up

```mermaid
flowchart LR
  A["open loop<br/>raps, doublets, steps,<br/>WUTs, sideslips"] --> B["semi-closed loop<br/>attitude captures,<br/>gentle tracking"]
  B --> C["closed loop, high gain<br/>aggressive tracking"]
  C --> D["ops-representative tasks<br/>target tracking, AAR,<br/>formation"]
```

Data at each stage: aero model validation data and pilot comments → analog scales, PIO ratings → Cooper-Harper ratings. HQ "cliffs" (sudden drops in handling) appear as pilot gain (how aggressively the pilot corrects; bandwidth) rises. AAR = air-to-air refueling.

## High AOA and failure states

- High AOA: kinematic and inertial coupling (rolling about one axis drives motion about another); with thrust vectoring, pitch pointing and directional control.
- Failure states: flight control system, hydraulics, electrical, engine out. $V_{MCG}$ (min control speed on the ground), $V_{MCA}$ (in the air), crosswind landings, $V_{MU}$ (min unstick, tail strike).

## Parameter estimation

The 6-DOF (six degrees of freedom: three translations, three rotations) equations contain many derivatives that cannot be measured directly. Wind-tunnel predictions can be off substantially (walls, model support, measurement system, Reynolds number, model fidelity); within 25–40% is considered doing well.

**Output-error method**:

```mermaid
flowchart LR
  WT["start-up values<br/>(wind tunnel)"] --> SIM["compute time histories<br/>from model"]
  SIM --> COST["cost = mismatch vs<br/>measured histories"]
  COST -->|"not small enough"| UPD["update derivative<br/>estimates"]
  UPD --> SIM
  COST -->|"small enough"| DONE["estimated derivatives"]
```

Lecture example: cost dropped 3812 → 216 → 16.3 over three iterations.

**Recommended inputs**: triangle doublets.

Symbols: $q$, $r$, $p$ = pitch, yaw and roll rate; $\alpha$ = angle of attack; $\beta$ = sideslip angle.

| Axis | Target response |
|---|---|
| Pitch | $q$ ±10–20 deg/s, $\alpha$ ±2° |
| Yaw | $r$ ±5–10 deg/s, $\beta$ ±2° |
| Roll | $p$ ±10–20 deg/s |

Start by checking trim. With $C_N = C_{N_0} + C_{N_\alpha}\alpha + C_{N_{\delta_e}}\delta_e$ and $C_m = C_{m_0} + C_{m_\alpha}\alpha + C_{m_{\delta_e}}\delta_e = 0$, where $C_N$ = normal force coefficient, $C_m$ = pitching moment coefficient, $\delta_e$ = elevator deflection, subscript 0 = value at $\alpha = \delta_e = 0$, and subscripts $\alpha$, $\delta_e$ mark derivatives with respect to those variables:

$$
\alpha_{trim} = \frac{C_{N_{\delta_e}}C_{m_0} - C_{m_{\delta_e}}(C_{N_0} - C_N)}{C_{N_\alpha}C_{m_{\delta_e}} - C_{m_\alpha}C_{N_{\delta_e}}},\qquad
\delta_{e,trim} = \frac{-C_{m_0} - C_{m_\alpha}\alpha_{trim}}{C_{m_{\delta_e}}}
$$

Where:
+ $\alpha_{trim}$: angle of attack for trimmed (zero pitching moment) flight
+ $\delta_{e,trim}$: elevator deflection for trim
+ $C_N$: normal force coefficient required, $W/(\bar qS)$ in level flight

[TODO: the extracted $\alpha_{trim}$ expression was garbled; the form above is re-derived from the two trim equations]

**Frequency-domain estimation**: frequency sweep input; compare measured Bode plots (gain and phase vs frequency) with predictions.

Aero derivatives depend on dynamic pressure, Mach and angle of attack, so estimates are made across a test matrix of those.

### Rotational EOM on the FQ formula sheet

$$
\dot P = \frac{I_{yy} - I_{zz}}{I_{xx}}QR + \frac{I_{xz}}{I_{xx}}(\dot R + PQ) + \frac{L_t}{I_{xx}} + \frac{\bar qSb}{I_{xx}}\left(C_{l_0} + C_{l_\beta}\beta + C_{l_p}\frac{Pb}{2V_t} + C_{l_r}\frac{Rb}{2V_t} + C_{l_{\delta_a}}\delta_a + C_{l_{\delta_r}}\delta_r\right)
$$

Where:
+ $P$, $Q$, $R$: roll, pitch and yaw rates in body axes (rad/s); dots are time derivatives
+ $I_{xx}$, $I_{yy}$, $I_{zz}$: moments of inertia about the body axes (slug·ft²)
+ $I_{xz}$: product of inertia (slug·ft²)
+ $\bar q$: dynamic pressure; $S$: wing area; $b$: wingspan; $\bar c$: mean aerodynamic chord
+ $V_t$: true airspeed; $U$: trim forward speed; $u$: change in forward speed from trim
+ $\beta$: sideslip angle; $\alpha$: angle of attack
+ $\delta_a$, $\delta_e$, $\delta_r$: aileron, elevator and rudder deflections
+ $C_l$, $C_m$, $C_n$: rolling, pitching and yawing moment coefficients; subscripted versions are their derivatives (e.g. $C_{l_p} = \partial C_l/\partial(Pb/2V_t)$)

$$
\dot Q = \frac{I_{zz} - I_{xx}}{I_{yy}}PR + \frac{I_{xz}}{I_{yy}}(R^2 - P^2) + \frac{M_t}{I_{yy}} + \frac{\bar qS\bar c}{I_{yy}}\left(C_{m_0} + C_{m_u}\frac{u}{U} + C_{m_\alpha}\alpha + C_{m_q}\frac{Q\bar c}{2V_t} + C_{m_{\delta_e}}\delta_e\right)
$$

$$
\dot R = \frac{I_{xx} - I_{yy}}{I_{zz}}PQ + \frac{I_{xz}}{I_{zz}}(\dot P - QR) + \frac{N_t}{I_{zz}} + \frac{\bar qSb}{I_{zz}}\left(C_{n_0} + C_{n_\beta}\beta + C_{n_p}\frac{Pb}{2V_t} + C_{n_r}\frac{Rb}{2V_t} + C_{n_{\delta_a}}\delta_a + C_{n_{\delta_r}}\delta_r\right)
$$

$L_t, M_t, N_t$ are thrust moments. [TODO: confirm the $I_{xz}$ coupling terms against the FQEqsF3 sheet; extraction lost the dots and signs]
