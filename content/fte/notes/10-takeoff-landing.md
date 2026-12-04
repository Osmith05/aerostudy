---
status: stub
sources: PerfEqsF3; Lecture 5.1 Data Standardization (wind correction); Gregory & Liu ch. 11
---

# Takeoff and landing

> [!TODO]
> No dedicated takeoff/landing lecture is in the course folder. This page has the formula-sheet equations and the Gregory & Liu chapter outline. Fill in from Gregory & Liu ch. 11 and the TOLD spot-check card in the test plan.


## Key terms

Ground roll :: distance from brake release to liftoff.
Rotation :: raising the nose to takeoff attitude.
Air distance :: horizontal distance from liftoff to clearing a 50 ft obstacle.
Rolling friction coefficient :: $\mu$, ratio of wheel rolling resistance to the load on the wheels.
TOLD :: takeoff and landing data: speeds and distances for the day's weight and conditions.

## Phases

```mermaid
flowchart LR
  G["ground roll S_g<br/>0 → V_TO"] --> RT["rotation"] --> TR["transition"] --> CL["climb to 50 ft<br/>S_a"]
```

Total takeoff distance = ground roll + air distance to clear a 50 ft obstacle.

## Equations (course formula sheet)

Ground roll, with average forces over the roll:

$$
S_g = \frac{W\,V_{TO}^2}{2g\,\left[T - D - \mu(W - L)\right]_{avg}}
$$

Where:
+ $S_g$: ground roll distance (ft)
+ $W$: weight (lb)
+ $V_{TO}$: liftoff speed (ft/s)
+ $g$: gravitational acceleration (ft/s²)
+ $T$, $D$, $L$: thrust, drag and lift (lb), averaged over the roll
+ $\mu$: rolling friction coefficient

Air distance to 50 ft (energy balance):

$$
S_a = \frac{W}{(T - D)_{avg}}\left[\frac{V_{50}^2 - V_{TO}^2}{2g} + 50\right]
$$

Where:
+ $S_a$: air distance from liftoff to 50 ft (ft)
+ $V_{50}$: speed at the 50 ft point (ft/s)
+ 50: obstacle height (ft)


## Wind correction (empirical, lecture 5.1)

$$
S_t = S_{tw}\left(\frac{V_{TO} \pm V_w}{V_{TO}}\right)^{1.85}
$$

Where:
+ $S_t$: takeoff distance corrected to zero wind (ft)
+ $S_{tw}$: takeoff distance measured with wind (ft)
+ $V_w$: wind speed along the runway; sign depends on headwind or tailwind

[TODO: the extracted lecture text lost the exponent and sign in the wind-correction equation; 1.85 is the commonly quoted value, verify against the slide]

## Things to fill in

- [TODO: Part 23/25 takeoff and landing definitions, V1, VR, V2, VREF]
- [TODO: measurement methods (GPS, video theodolite, runway markers) from Gregory & Liu 11.2]
- [TODO: standardization to standard weight, density, runway slope]
- [TODO: TOLD card numbers from the C-172X test plan spot check]
