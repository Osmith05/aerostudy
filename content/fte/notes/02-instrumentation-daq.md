# Instrumentation and data acquisition

Flight test is the process of obtaining data on a flight vehicle: plan → prepare → execute → acquire → process → analyze → report. The key to all of it is **accurate and useful data**.


## Key terms

Transducer (sensor) :: a device that converts a physical quantity (pressure, acceleration, temperature) into an electrical signal.
Signal conditioning :: electronics between the transducer and the recorder that amplify, filter and offset the signal.
A/D conversion :: analog-to-digital conversion: sampling a continuous voltage at discrete times and storing each sample as a number ("counts").
Telemetry :: transmitting data from the aircraft to a ground station in real time.
Data channel :: one measured parameter from sensor to recorded value.
Sample rate :: $f_s$, how many samples per second are recorded (Hz).
Engineering units :: the physical units of a measurement (psi, g, °C) as opposed to raw counts or volts.
Time constant :: $\tau$, for a first-order sensor the time to reach 63% of a step change.
Natural frequency :: $\omega_n$, the frequency at which an undamped second-order system would oscillate.
Damping ratio :: $\zeta$, how quickly oscillations die out; $\zeta < 1$ oscillates, $\zeta \ge 1$ does not.
Nyquist frequency :: half the sample rate; the highest frequency that can be recorded without aliasing.
Aliasing :: high-frequency content showing up as a false low frequency because it was sampled too slowly.
Anti-aliasing filter :: an analog low-pass filter placed before the A/D converter to remove content above the Nyquist frequency.
Calibration :: comparing instrument output to a known standard over its range to find and correct its errors.

## Instrumentation system

Anything from a pilot with a kneeboard to a multi-channel recorder with signal conditioning and telemetry.

```mermaid
flowchart LR
  M["phenomenon"] --> T["transducer<br/>(analog out, usually)"]
  T --> SC["signal conditioning<br/>amplify, filter"]
  SC --> ADC["A/D conversion"]
  ADC --> R["recording / telemetry<br/>(digital)"]
```

The instrumentation only has to be **adequate to meet the test objectives**. Cost and schedule grow with: number of channels, sample rate, range, resolution, accuracy, recording method, redundancy.

## Characteristics of a data channel

| Property | Meaning | Failure if inadequate |
|---|---|---|
| Range | max amplitude the channel can record | clipping |
| Resolution | smallest detectable change | small variations missed |
| Accuracy | closeness to the true value | bias |
| Precision | repeatability | scatter |
| Dynamic response | ability to follow a changing input | lag, overshoot, attenuation, phase error |

### Static accuracy errors

- Reading (parallax)
- Hysteresis: output depends on whether input is increasing or decreasing
- Deadband: no output change over a band of input
- Zero shift: constant offset (bias)
- Calibration error: wrong slope

### Dynamic accuracy

**First-order sensor** (e.g. thermocouple), step response $x = 1 - e^{-t/\tau}$, where $x$ is the sensor output as a fraction of the final value, $t$ is time since the step (s) and $\tau$ is the time constant (s). Error is lag, described by the time constant $\tau$.

**Second-order sensor** (e.g. accelerometer):

$$
\ddot x + 2\zeta\omega_n\dot x + \omega_n^2 x = \omega_n^2 y(t)
$$

Where:
+ $x(t)$: sensor output (e.g. indicated acceleration); dots are time derivatives
+ $y(t)$: true input the sensor is trying to follow
+ $\zeta$: damping ratio (dimensionless)
+ $\omega_n$: natural frequency (rad/s)

Step response shows rise time (time to go from 10% to 90% of the final value), overshoot (how far it passes the final value), settling time (time to stay within a band, often 2–5%, of the final value) and delay. Frequency response gives gain and phase versus input frequency.

> [!KEY]
> Rule from lecture: instrumentation sample rate and dynamic response must be **more than 2× the highest expected system response frequency**. Otherwise the measurement cannot reconstruct the signal.

## Sampling, Nyquist and aliasing

$$
f_{Nyq} = \frac{f_s}{2} = \frac{1}{2\Delta t}\ \text{Hz}, \qquad
\omega_{Nyq} = \frac{\pi}{\Delta t}\ \text{rad/s}
$$

Where:
+ $f_{Nyq}$, $\omega_{Nyq}$: Nyquist frequency in Hz and rad/s
+ $f_s$: sample rate (samples/s = Hz)
+ $\Delta t$: time between samples, $1/f_s$ (s)

Frequency resolution of a record of length $T$:

$$
f_{res} = \Delta f = \frac{1}{T}\ \text{Hz}, \qquad \omega_{res} = \frac{2\pi}{T}\ \text{rad/s}
$$

Where:
+ $f_{res}$, $\omega_{res}$: frequency resolution, the spacing between frequencies a spectrum can separate (Hz, rad/s)
+ $T$: total length of the data record (s)

Content above $f_{Nyq}$ folds back and appears as a false low frequency (**aliasing**). It cannot be removed after sampling, so an analog anti-aliasing low-pass filter goes before the A/D converter.

Bit depth sets amplitude resolution: an $N$-bit converter (one that stores each sample as an $N$-bit integer) over full-scale range $R$ (e.g. ±10 V) resolves $R/2^N$.

## Typical flight measurements

| Group | Parameters |
|---|---|
| Air data | airspeed, altitude, AOA (angle of attack), sideslip, temperature, radar height |
| Aircraft states | accelerations, angular rates, attitudes |
| Configuration | flap, spoiler, gear positions |
| Control system | surface positions, stick/wheel forces and positions, trim positions |
| Engines | RPM, fuel flow, turbine temperatures, pressure ratios |
| Mass properties | weight, c.g. (center of gravity, from fuel state) |

Place sensors close to the source and make sure they do not disturb what they measure.

Common transducers: accelerometer (force → volts), strain gage (deformation → mV) for loads and pressure, thermocouple (temperature → volts), impeller flowmeter (flow → volts), differential pressure (airspeed).

## Calibration

- Calibrate against a traceable standard ("truth") over the expected range and frequency, and document it.
- **End-to-end** (apply a known input in engineering units at the sensor → read counts on the recorder) captures systematic errors, combines all nonlinearities and removes impedance-mismatch error (signal loss when one electronic stage loads the next). Preferred: calibrate the way you test.
- **Two-part** (transducer in the lab, rest of the chain separately) is often the practical choice.
- Checks: preflight (after warm-up: operation, zero shifts, health), during flight (data quality), postflight (keep aircraft power on, health check).

## Course data logger (YJFC Cessna)

Bolder Flight Systems OnFlight Hub: portable GPS-aided INS (inertial navigation system: accelerometers and rate gyros that integrate motion to give attitude, velocity and position) and data logger at 50 samples/s. Records attitude, true and magnetic heading, position and altitude, ground speed and track, flight path, rate of climb, load factor, 3-axis accelerations and rates, static pressure and pressure altitude. Exports MATLAB and CSV.

At 50 Hz, $f_{Nyq} = 25$ Hz, well above rigid-body modes (short period and Dutch roll are around 0.1–1 Hz).
