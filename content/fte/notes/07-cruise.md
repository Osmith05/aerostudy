---
status: draft
sources: Lecture 4.3 Cruise; Reference Library Cruise Performance Theory, Thrust and Power Curves, PerfEqsF3; Gregory & Liu ch. 7
---

# Cruise performance

Cruise testing measures how far and how long the airplane can fly: max endurance, max range, associated airspeeds, ceilings, and mission numbers (combat radius, transport range-payload). It is normally subsonic, and **fuel consumption** is the driving parameter.

| Flight phase | Driving parameter |
|---|---|
| Takeoff | max thrust, $C_{L,max}$ |
| Landing | idle thrust, $C_{L,max}$ |
| Climb, accel, turns | max thrust |
| Descent | idle thrust |
| Cruise | fuel consumption |

Variables that change performance: configuration, altitude, load factor ($n$ = lift/weight), power setting, weight and c.g. (center of gravity), temperature, flight condition. $C_{L,max}$ is the maximum lift coefficient. Weight is the biggest driver.


## Key terms

Endurance :: how long the airplane can stay airborne on a given fuel load.
Range :: how far the airplane can fly on a given fuel load.
Thrust required / power required :: the thrust (or power) needed to hold level, unaccelerated flight at a given speed; equal to drag (or drag × speed).
Thrust available / power available :: what the engine can deliver at that condition.
TSFC :: thrust specific fuel consumption: fuel weight flow per unit thrust (lb/hr per lb, i.e. 1/hr).
BSFC :: brake specific fuel consumption: fuel weight flow per unit shaft power (lb/hr per hp).
Propeller efficiency :: $\eta_p$, the fraction of shaft power the propeller converts into thrust power.
Drag polar :: the relation between $C_D$ and $C_L$ for a configuration, usually $C_D = C_{D_0} + kC_L^2$.
Parasite drag :: drag not due to lift (skin friction and form drag); its coefficient is $C_{D_0}$.
Induced drag :: drag that comes with making lift on a finite wing.
Back side of the power curve :: the slow-speed region where flying slower needs more thrust; speed is unstable there.
Specific range :: distance flown per unit weight of fuel (nm/lb).
Coordinated flight :: no sideslip; the airplane points along its flight path ($\beta = 0$).
Stabilized point :: a test point where speed and altitude are held constant long enough for good data.

## General performance equation

Assumptions: forces through the c.g., thrust along the flight path, coordinated ($\beta = 0$, $\beta$ = sideslip angle), slowly varying mass.

$$
F_n - D - W\sin\gamma = \frac{W}{g}\frac{dV}{dt}
\quad\Rightarrow\quad
\frac{(F_n - D)V}{W} = \frac{dh}{dt} + \frac{V}{g}\frac{dV}{dt} \equiv P_s
$$

Where:
+ $F_n$: net thrust (lb)
+ $D$: drag (lb)
+ $W$: weight (lb)
+ $\gamma$: flight path angle, climb positive (here not the ratio of specific heats)
+ $g$: gravitational acceleration, 32.174 ft/s²
+ $V$: true airspeed (ft/s)
+ $dh/dt$: rate of climb (ft/s)
+ $P_s$: specific excess power (ft/s)

Cruise is the special case $P_s = 0$ with $dh/dt = dV/dt = 0$, so $F_n = D$ and $L = W$. [Energy methods](08-energy-methods.md) use the general form.

## Drag

$$
L = C_L\bar qS,\quad D = C_D\bar qS,\quad C_D = C_{D_0} + kC_L^2,\quad k = \frac{1}{\pi AR\,e}
$$

Where:
+ $L$: lift (lb)
+ $C_L$, $C_D$: lift and drag coefficients
+ $\bar q$: dynamic pressure (lb/ft²)
+ $S$: wing reference area (ft²)
+ $C_{D_0}$: parasite (zero-lift) drag coefficient
+ $k$: induced drag factor
+ $AR$: wing aspect ratio, span²/area
+ $e$: Oswald efficiency factor

Total drag = parasite (form, skin friction) + induced (due to lift) + wave (local Mach > 1). Below $M_{crit}$ (critical Mach number, where local flow first reaches Mach 1) wave drag is zero. The thrust-required curve has a back side (speed unstable) and front side; see the [AFD drag curve](#/c/afd/aero-performance-review).

## Jets vs propellers

| | Jet (turbojet, low-bypass fan) | Recip / turboprop |
|---|---|---|
| Engine produces | thrust | power |
| Fuel model | $\dot W_f = TSFC\cdot T$ | $\dot W_f = BSFC\cdot BHP$; $THP = \eta_p\,BHP$ |
| Symbols | $\dot W_f$ fuel weight flow (lb/hr), $T$ thrust (lb) | $BHP$ brake (shaft) horsepower, $THP$ thrust horsepower, $\eta_p$ propeller efficiency |
| Key curve | thrust required | power required |
| Max endurance | min thrust required: $(L/D)_{max}$ | min power required ($P_R$): $(C_L^{3/2}/C_D)_{max}$ |
| Max range | min $D/V$ (tangent from origin to the thrust-required $T_R$ curve): $(C_L^{1/2}/C_D)_{max}$ | min $P_R/V$: $(L/D)_{max}$ |
| Altitude effect | max range at high altitude; endurance independent of altitude | range independent of altitude; endurance best at low altitude |

High-bypass turbofans fall between the two. Thrust has components: gross thrust (momentum of the exhaust), ram drag (momentum of the air taken into the inlet), spillage drag (air the inlet cannot swallow flowing around it); net propulsive force excludes throttle-dependent drag.

## Breguet equations

Assumptions: wings level, constant altitude, $L = W$, constant TSFC or BSFC, constant $C_L$ (cruise-climb for the jet range form: climbing slowly as fuel burns so that $C_L$ stays constant).

Symbols: $R$ range, $E$ endurance (time), $c_t$ TSFC, $c$ BSFC, $\rho$ air density, $S$ wing area, $W_0$ weight at the start of cruise, $W_1$ weight at the end, $\eta_p$ propeller efficiency.

| | Range | Endurance |
|---|---|---|
| Jet ($c_t$ = TSFC) | $R = \dfrac{2}{c_t}\sqrt{\dfrac{2}{\rho S}}\,\dfrac{C_L^{1/2}}{C_D}\left(W_0^{1/2} - W_1^{1/2}\right)$ | $E = \dfrac{1}{c_t}\dfrac{C_L}{C_D}\ln\dfrac{W_0}{W_1}$ |
| Prop ($c$ = BSFC) | $R = \dfrac{\eta_p}{c}\dfrac{C_L}{C_D}\ln\dfrac{W_0}{W_1}$ | $E = \dfrac{\eta_p}{c}\dfrac{C_L^{3/2}}{C_D}\sqrt{2\rho S}\left(W_1^{-1/2} - W_0^{-1/2}\right)$ |

Units: $c_t$ and $c$ in consistent weight-of-fuel-per-time-per-thrust (or per power) units. These worked well for slow pre-WWII aircraft; errors grow at higher speeds.

## Specific range and range factor

$$
SR = \frac{V}{\dot W_f} = \frac{a_{SL}\sqrt\theta\,M\,(L/D)}{TSFC\cdot W}\quad\text{(nm/lb)},\qquad
RF = SR\cdot W = \frac{a\,M\,(L/D)}{TSFC}
$$

Where:
+ $SR$: specific range (nm/lb)
+ $RF$: range factor (nm)
+ $a$, $a_{SL}$: local and sea-level speed of sound
+ $\theta$: temperature ratio $T/T_{SL}$
+ $M$: Mach number
+ $L/D$: lift-to-drag ratio

$$
C_L = \frac{W}{\bar qS} = \frac{W}{1481\,\delta M^2 S} \qquad (1481 = 0.7\,P_{SL}\ \text{lb/ft}^2)
$$

Where:
+ $\delta$: pressure ratio $P/P_{SL}$

- **Optimum cruise**: speed for max SR.
- **Long-range cruise**: faster speed giving 99% of max SR; trades 1% range for noticeably more speed.
- Wind: a tailwind shifts best-range speed down, a headwind shifts it up (draw the tangent from the wind speed on the speed axis).

## Accuracy

| Effort | Typical accuracy |
|---|---|
| Quick spot check | ±10% |
| Flight manual comparison | ±5% |
| Normal effort | ±2% |
| State of the art | ±1% (hard and expensive) |

Main error sources: **fuel flow** and **flight-path acceleration $N_x$** (acceleration along the flight path, in g). Hand-recorded fuel flow from production gauges: 5–10%; turbine flowmeters: ~1%; mass flowmeters: ~0.5%. INS $N_x$: better than 0.001 g.

Stabilization requirement: airspeed change ≤ 1 kt/min ≈ 0.001 g ≈ 1% drag ≈ 1% fuel flow.

Other uncertainties: gross weight (±2% fuel remaining), airspeed (±1–5 KCAS), pressure altitude, ambient temperature (±0.5–1 °C).

## FTT: speed-power, constant altitude

Goals: maximum level-flight speed $V_{max}$ at full throttle vs altitude, power (or thrust) required across the cruise speed range, drag polar, best-endurance and best-range speeds.

1. Test matrix covers weight, c.g., altitude, power settings across the cruise envelope (e.g. light/mid/heavy × several altitudes).
2. Stabilize at constant airspeed and altitude; give engines time to stabilize.
3. Record fuel flow (constant), $V_i$, $H_i$, $T_i$, configuration, weight, c.g.
4. Step to a new airspeed at the same altitude; repeat.

Instrumentation: accurate fuel flow is the most important parameter (2–3% of full scale, range ~15% above maximum).

### Standardizing speed-power data

**Prop: PIW–VIW method** collapses all altitudes and weights onto one curve (standard day):

$$
V_{IW} = V_e\sqrt{\frac{W_{std}}{W}},\qquad P_{IW} = P\sqrt\sigma\left(\frac{W_{std}}{W}\right)^{3/2}
$$

Where:
+ $V_{IW}$, $P_{IW}$: velocity and power corrected to a standard weight and sea-level density ("IW" = independent of weight)
+ $V_e$: equivalent airspeed
+ $W$: test weight; $W_{std}$: chosen standard weight
+ $P$: power required at the test point
+ $\sigma$: density ratio $\rho/\rho_{SL}$

Then $P_{IW}V_{IW}$ vs $V_{IW}^4$ is linear, giving $C_{D_0}$ (slope) and $e$ (intercept). [TODO: confirm the exact PIW, VIW definitions and linearized form from lecture slide CR-65 and Gregory & Liu 7.1.2]

**Jet: $W/\delta$ method.** For stabilized level flight, nondimensional parameters depend only on $M$ and $W/\delta$:

$$
C_L = f\!\left(M, \frac{W}{\delta}\right),\qquad \frac{F_n}{\delta} = \frac{D}{\delta} = f\!\left(M, \frac{W}{\delta}\right),\qquad
\frac{\dot W_f}{\delta\sqrt\theta} = f\!\left(M, \frac{W}{\delta}\right)
$$

Where:
+ $W/\delta$: weight divided by pressure ratio (lb); fixes $C_L$ at a given Mach
+ $F_n/\delta$: corrected net thrust
+ $\dot W_f/(\delta\sqrt\theta)$: corrected fuel flow

Flying at constant $W/\delta$ (climb as fuel burns) gives standardized results directly. Corrected engine parameters: $N/\sqrt\theta$ ($N$ = engine rotor speed, rpm), $F_n/\delta$, $\dot W_f/(\delta\sqrt\theta)$.

## P-51D example (lecture)

At 30,000 ft after dropping tanks: max endurance 212 KTAS at 51 gph; max range 302 KTAS at 62 gph; usable long-range cruise 368 KTAS at 97 gph.
