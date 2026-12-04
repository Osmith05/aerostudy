---
status: draft
sources: Lectures 5.1 Data Standardization, 5.2 Flight Test Data Analysis, 5.3 Data Analysis Example; Gregory & Liu ch. 4–5
---

# Data standardization and analysis


## Key terms

Standardization :: correcting test-day data to agreed standard conditions (weight, atmosphere, configuration) so results can be compared.
Standard conditions :: the reference weight, c.g., atmosphere, configuration and schedules chosen by the customer for reporting results.
Procuring activity :: the organization buying the aircraft, which sets the specifications and standard conditions.
Extrapolation :: using a model outside the range of data it was built or checked on.
Bias (systematic error) :: an error that is the same on every repeat; averaging does not remove it.
Random (precision) error :: scatter that changes from one repeat to the next; averaging reduces it.
Uncertainty propagation :: estimating the uncertainty of a computed result from the uncertainties of its inputs.
Monte Carlo :: estimating output uncertainty by running many random samples of the inputs through the calculation.
Outlier :: a data point far from the rest, possibly a bad measurement.
Phase lag :: a time shift between a signal and its filtered or measured version, in degrees at a given frequency.

## Why standardize

Test-day conditions are never exactly the ones you want. Standardization converts data taken at non-standard conditions so it can be compared apples to apples: against a specification, against predictions, or between aircraft.

| Non-standard item | Examples |
|---|---|
| Test day | pressure altitude, ambient temperature, wind |
| Aircraft | weight, c.g., configuration, stores |
| Flight condition | Mach, load factor, flight profile or schedule |

"Standard conditions" are set by the procuring activity: often takeoff gross weight or a mission-profile weight, a c.g., Mach and pressure altitude, the US Standard Atmosphere temperature (MIL-STD-210 also defines hot, tropical, cold and polar days), configuration, schedules (climb, cruise, descent), trim, engines operating, load factor, fuel heating value (18,400 BTU/lb).

> [!WARN]
> Standardized data is not flight data. It is flight data adjusted by a model, and the adjustment adds its own error.

Weight affects AOA, induced drag and acceleration; c.g. affects trim drag; temperature affects thrust and fuel flow.

## Empirical methods

When no physics model is available, use one of two assumptions about model error.

| Method | Formula | Assumes the model is off by | Best when |
|---|---|---|---|
| Increment (difference) | $X_s = X_t + (\hat X_s - \hat X_t)$ | a constant **bias** (slopes right) | model error is constant magnitude |
| Ratio | $X_s = X_t\,\dfrac{\hat X_s}{\hat X_t}$ | a constant **percentage** | model error is constant percentage |

$X_t$ = measured test-day value, $\hat X_t$ = predicted test-day value, $\hat X_s$ = predicted standard-day value, $X_s$ = standardized result.

Example, excess thrust $F_{ex} = F_n - D$:

$$
\text{Increment: } F_{ex,s} = F_{ex,t} + \left[(\hat F_{n,s} - \hat D_s) - (\hat F_{n,t} - \hat D_t)\right]
$$

Where:
+ $F_{ex}$: excess thrust, $F_n - D$ (lb)
+ $F_n$: net thrust; $D$: drag
+ subscript $t$ = test day; subscript $s$ = standard day; hat ($\hat{\ }$) = model prediction

Simple example from lecture: $T = 21$ °C measured at 5,000 ft. Standard is 5.1 °C at 5,000 ft and −4.8 °C at 10,000 ft. Increment estimate at 10,000 ft: $21 + (-4.8 - 5.1) = 11.1$ °C. Actual was 13 °C, so the "slope" assumption was off.

Other empirical relations (wind on takeoff roll, etc.) come from handbooks such as Herrington's *Flight Test Engineering Handbook*. Always check whether they are valid for your aircraft.

### Avoid extrapolation

Standardize only within the range the model covers. Outside it you have no knowledge of how the system behaves.

### Extra error sources

- Standard-day conditions may be outside what the aircraft can do (e.g. at high altitude, cold test day gave more thrust than standard day; check standard drag < max standard thrust).
- Engine limits (turbine temperature, RPM) may be active on one day and not the other.

## Analysis basics

### Uncertainty (Gregory & Liu ch. 5)

| Error type | Character | Reduced by |
|---|---|---|
| Systematic (bias) | same every repeat | calibration |
| Random (precision) | scatter | averaging more samples |

Propagation for $y = f(x_1, \dots, x_n)$ with independent errors:

$$
u_y = \sqrt{\sum_i\left(\frac{\partial f}{\partial x_i}u_{x_i}\right)^2}
$$

Where:
+ $y$: computed result
+ $x_i$: the $i$-th measured input
+ $u_y$, $u_{x_i}$: uncertainties of $y$ and $x_i$ (same units as each)
+ $\partial f/\partial x_i$: sensitivity of $y$ to input $x_i$

Monte Carlo: sample each input from its error distribution, push through $f$, read the output spread. Chauvenet's criterion rejects outliers whose probability (from the normal distribution of the data) is below $1/(2N)$, where $N$ is the number of samples.

### Signal analysis

- Sample rate and Nyquist limit, aliasing, filtering: see [instrumentation](02-instrumentation-daq.md).
- Filtering adds phase lag; filter both signals in an input–output pair the same way, or use zero-phase (forward-backward) filtering in post-processing.
- Time synchronization across data sources is essential.

[TODO: summarize lecture 5.2 (data analysis presentation) and 5.3 (worked data analysis example)]
