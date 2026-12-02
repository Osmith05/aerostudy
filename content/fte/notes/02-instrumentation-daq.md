---
status: draft
sources: Lectures 1.4 Instrumentation, 1.5 Data Acquisition deep dive, 3.01 Prep for Flight; Gregory & Liu ch. 3–4
---

# Instrumentation and data acquisition

Flight test is the process of obtaining data on a flight vehicle: plan → prepare (ranges/TSPI, instrumentation) → execute → acquire → process → analyze → report. The key to all of it is **accurate and useful data**.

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
| Accuracy | closeness to the true value | bias or scatter |
| Precision | repeatability | scatter |
| Dynamic response | ability to follow a changing input | lag, overshoot, attenuation, phase error |

### Static accuracy errors

- Reading (parallax)
- Hysteresis: output depends on whether input is increasing or decreasing
- Deadband: no output change over a band of input
- Zero shift: constant offset (bias)
- Calibration error: wrong slope

| | Precise, inaccurate | Accurate, imprecise | Valid |
|---|---|---|---|
| Fix | calibration | better transducer | — |

### Dynamic accuracy

**First-order sensor** (e.g. thermocouple), step response $x = 1 - e^{-t/\tau}$. Error is lag, described by the time constant $\tau$.

**Second-order sensor** (e.g. accelerometer):

$$
\ddot x + 2\zeta\omega_n\dot x + \omega_n^2 x = \omega_n^2 y(t)
$$

Step response shows rise time, overshoot, settling time, delay. Frequency response gives gain and phase versus input frequency.

> [!KEY]
> Rule from lecture: instrumentation sample rate and dynamic response must be **more than 2× the highest expected system response frequency**. Otherwise the measurement cannot reconstruct the signal.

## Sampling, Nyquist and aliasing

$$
f_{Nyq} = \frac{f_s}{2} = \frac{1}{2\Delta t}\ \text{Hz}, \qquad
\omega_{Nyq} = \frac{\pi}{\Delta t}\ \text{rad/s}
$$

Frequency resolution of a record of length $T$:

$$
f_{res} = \Delta f = \frac{1}{T}\ \text{Hz}, \qquad \omega_{res} = \frac{2\pi}{T}\ \text{rad/s}
$$

Content above $f_{Nyq}$ folds back and appears as a false low frequency (**aliasing**). It cannot be removed after sampling, so an analog anti-aliasing low-pass filter goes before the A/D converter.

Bit depth sets amplitude resolution: an $N$-bit converter over full-scale range $R$ resolves $R/2^N$.

[TODO: add the lecture 1.5 DAQ deep-dive specifics: PCM frame structure, time code (IRIG), bus parameters vs hardwired signals]

## Typical flight measurements

| Group | Parameters |
|---|---|
| Air data | airspeed, altitude, AOA, sideslip, temperature, radar height |
| Aircraft states | accelerations, angular rates, attitudes |
| Configuration | flap, spoiler, gear positions |
| Control system | surface positions, stick/wheel forces and positions, trim positions |
| Engines | RPM, fuel flow, turbine temperatures, pressure ratios |
| Mass properties | weight, c.g. (from fuel state) |

Place sensors close to the source and make sure they do not disturb what they measure.

Common transducers: accelerometer (force → volts), strain gage (deformation → mV) for loads and pressure, thermocouple (temperature → volts), impeller flowmeter (flow → volts), differential pressure (airspeed).

## Calibration

- Calibrate against a traceable standard ("truth") over the expected range and frequency, and document it.
- **End-to-end** (engineering units in → counts on the recorder) captures systematic errors, combines all nonlinearities and removes impedance-mismatch error. Preferred: calibrate the way you test.
- **Two-part** (transducer in the lab, rest of the chain separately) is often the practical choice.
- Checks: preflight (after warm-up: operation, zero shifts, health), during flight (data quality), postflight (keep aircraft power on, health check).

## Course data logger (YJFC Cessna)

Bolder Flight Systems OnFlight Hub: portable GPS-aided INS and data logger at 50 samples/s. Records attitude, true and magnetic heading, position and altitude, ground speed and track, flight path, rate of climb, load factor, 3-axis accelerations and rates, static pressure and pressure altitude. Exports MATLAB and CSV.

At 50 Hz, $f_{Nyq} = 25$ Hz, well above rigid-body modes (short period and Dutch roll are around 0.1–1 Hz).
