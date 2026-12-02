---
status: stub
sources: PerfEqsF3; Lecture 5.1 Data Standardization (wind correction); Gregory & Liu ch. 11
---

# Takeoff and landing

> [!TODO]
> No dedicated takeoff/landing lecture is in the course folder. This page has the formula-sheet equations and the Gregory & Liu chapter outline. Fill in from Gregory & Liu ch. 11 and the TOLD spot-check card in the test plan.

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

Air distance to 50 ft (energy balance):

$$
S_a = \frac{W}{(T - D)_{avg}}\left[\frac{V_{50}^2 - V_{TO}^2}{2g} + 50\right]
$$

$\mu$ = rolling friction coefficient; $V_{TO}$, $V_{50}$ = ground speeds at liftoff and at 50 ft.

## Wind correction (empirical, lecture 5.1)

$$
S_t = S_{tw}\left(\frac{V_{TO} \pm V_w}{V_{TO}}\right)^{1.85}
$$

[TODO: the extracted lecture text lost the exponent and sign in the wind-correction equation; 1.85 is the commonly quoted value, verify against the slide]

## Things to fill in

- [TODO: Part 23/25 takeoff and landing definitions, V1, VR, V2, VREF]
- [TODO: measurement methods (GPS, video theodolite, runway markers) from Gregory & Liu 11.2]
- [TODO: standardization to standard weight, density, runway slope]
- [TODO: TOLD card numbers from the C-172X test plan spot check]
