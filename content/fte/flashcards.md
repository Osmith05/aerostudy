Cards are grouped into decks by the `#` headings. Each `##` line is the front of a card; the text below it is the back.

# Program and safety

## Verification vs validation?

Verification: does it meet the specification ("does it work?"). Validation: does it meet the user's need and concept of employment ("does it do what we need?").

## DT vs OT?

DT: developmental test (performance, FQ, envelope expansion, systems). OT: operational test (effectiveness, suitability, survivability).

## Order of precedence for controlling a hazard?

1) Redesign the test to remove it, 2) safety devices, 3) caution and warning devices, 4) procedures and training.

## Minimizing procedure vs corrective action?

Minimizing procedure breaks cause → hazard (reduces probability). Corrective action breaks hazard → mishap (reduces severity) after the hazard occurs.

## What makes a hazard test-unique?

It is not part of normal operations, or the test raises its probability or severity above normal operations.

## Severity categories I–IV?

I catastrophic (death, system loss), II critical (severe injury, major damage), III marginal (minor injury, lost work days), IV negligible.

## Rule for in-flight changes to the test cards?

If it is not on the card, do not do it. Only pre-approved branches.

## Standard sequence of calls for a test point?

Brief card → cleared to initial conditions → "on conditions" → data on, cleared to maneuver → recover, data off, maneuver complete → next card.

# Instrumentation

## Sample-rate rule from lecture?

Sample rate and sensor dynamic response must exceed twice the highest expected system frequency.

## Nyquist frequency for 50 Hz sampling?

25 Hz. Content above it aliases to a false lower frequency and cannot be removed after sampling.

## Why calibrate end-to-end?

Captures systematic errors and nonlinearities of the whole chain and removes impedance-mismatch error. Calibrate the way you test.

## Precise but inaccurate data is fixed by…?

Calibration (it is a bias). Imprecise data needs a better transducer or averaging.

# Air data

## Order of airspeed corrections from indicated to true?

$V_i$ → +instrument → $V_{ic}$ → +position → $V_c$ → compressibility → $V_e$ → ÷√σ → $V_t$.

## Which airspeed stays constant for stall and structural limits?

Equivalent airspeed, because it represents dynamic pressure.

## Why is KCAS easy to measure?

It needs only impact pressure $P_T - P_s$ (one bellows); sea-level constants replace local density.

## Static port reads higher than ambient. Altimeter reads high or low? Sign of $\Delta H_{pc}$?

Low, so $\Delta H_{pc} > 0$ (correction is added).

## Main pros and cons of the trailing cone?

Measures free-stream static pressure directly, no speed limit, efficient. Needs deploy/recovery, no temperature reference, large lag (stabilized points only).

## Why fly a tower fly-by above one wingspan?

To stay out of ground effect, which changes the pressure field around the static ports.

## RVSM altimetry limits?

Largest absolute ASE < 80 ft; mean ASE + 3σ < 200 ft (group approval), FL290–FL410.

## Relation between impact and dynamic pressure at low Mach?

$q_c \approx \bar q(1 + M^2/4)$; the difference is negligible below about $M = 0.3$.

# Performance

## Define $P_s$ two ways.

$P_s = (T - D)V/W$ and $P_s = dh/dt + (V/g)\,dV/dt$.

## Sawtooth climb vs level acceleration: when to use which?

Sawtooth: low-performance aircraft, simple hand-held data, direct ROC. Level accel: high-performance aircraft, one run covers all speeds, needs recorded data.

## Corrections applied to sawtooth climb data?

Tapeline (temperature), non-standard power, acceleration (constant IAS means rising TAS), wind gradient, inertia (weight), induced drag (weight).

## Jet: speed for max endurance? Max range?

Endurance at $(L/D)_{max}$ (min thrust required). Range at $(C_L^{1/2}/C_D)_{max}$ (tangent from origin to thrust-required curve).

## Prop: speed for max range? Max endurance?

Range at $(L/D)_{max}$. Endurance at $(C_L^{3/2}/C_D)_{max}$ (min power required).

## Biggest error sources in cruise testing?

Fuel flow measurement and flight-path acceleration $N_x$.

## Cruise stabilization criterion?

Airspeed change ≤ 1 kt/min ≈ 0.001 g ≈ 1% drag ≈ 1% fuel flow.

## What is long-range cruise?

Faster speed giving 99% of max specific range.

## Part 25 stall definition (first of)?

Uncommanded nose-down pitch that cannot be readily arrested; control on aft stop ~2 s; buffet strong enough to deter.

## Why was $V_{SR}$ introduced?

To correct stall speed to 1 g normal to the flight path for consistency. It is about 6% above old $V_S$, so approach speed went from $1.3V_S$ to $1.23V_{SR}$.

## Stall FTT entry rate?

Slow at 1 kt/s from trim at ~1.2–1.5 $V_S$, data on near 1.1 $V_S$.

# Data analysis

## Increment vs ratio method?

Increment: $X_s = X_t + (\hat X_s - \hat X_t)$, best for constant-magnitude model error. Ratio: $X_s = X_t\hat X_s/\hat X_t$, best for constant-percentage error.

## Why avoid extrapolating when standardizing?

The model gives no knowledge of behavior outside the tested range.

## Uncertainty propagation for independent errors?

$u_y = \sqrt{\sum(\partial f/\partial x_i\; u_{x_i})^2}$.

# Flying and handling qualities

## Flying qualities vs handling qualities?

FQ: open-loop stability and control of the airplane. HQ: closed-loop pilot + airplane performance on a task, including workload.

## Spring, damper and forcing terms in pitch?

Spring $C_{m_\alpha}$, damper $C_{m_q}$, forcing $C_{m_{\delta_e}}$.

## How do you find the neutral point in flight?

Measure trim elevator (and force) gradients vs $C_L$ or speed at two or more c.g. positions; extrapolate the gradient to zero.

## LongStat vs ManStab?

LongStat: pitching moment vs $C_L$ changes from speed at 1 g. ManStab: vs $C_L$ changes from load factor at constant speed. ManStab is more stable because of pitch damping.

## Why both upper and lower limits on stick force per g (military)?

Too high and the pilot cannot maneuver; too low and it is easy to over-g.

## Best input for parameter estimation?

Triangle doublets sized for about ±2° in α or β and ±10–20 deg/s in rate.

## Flight test sign convention for elevator?

Trailing edge up is positive (positive deflection gives a positive, nose-up moment). Opposite to the Etkin convention.

## Cooper-Harper decision questions in order?

Controllable? → Adequate performance with tolerable workload? → Satisfactory without improvement?
