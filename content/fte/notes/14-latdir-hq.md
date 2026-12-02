---
status: stub
sources: Lecture 7.0 Overview of FQ Testing; FQ and HQ Simulator Lab Guides; Gregory & Liu ch. 15; Reference Library USNTPS FTM 103 and 108
---

# Lateral-directional and handling qualities

> [!TODO]
> The lat-dir FQ and HQ/Cooper-Harper lectures (syllabus weeks of 1 Apr – 13 Apr) are not in the Lectures folder. This page holds the structure and the parts covered elsewhere; fill in from Gregory & Liu ch. 15 and the simulator lab guides.

## Lateral-directional static stability

| Derivative | Want | Flight test indication |
|---|---|---|
| $C_{n_\beta}$ (directional) | > 0 | rudder needed to hold sideslip increases with $\beta$; nose returns into the wind on release |
| $C_{l_\beta}$ (dihedral effect) | < 0 | aileron needed to hold wings level opposite to the rudder; airplane rolls away from the sideslip on release |
| $C_{Y_\beta}$ | < 0 | bank angle needed to hold heading in a sideslip |

### Steady heading sideslip (SHSS)

1. Trim wings level at the test condition.
2. Apply rudder to build sideslip in steps; use aileron to hold heading (wings bank slightly into the low wing).
3. At each step record $\beta$, $\delta_r$, $\delta_a$, $\phi$, pedal and wheel forces.
4. Plot $\delta_r$ vs $\beta$ (directional), $\delta_a$ vs $\beta$ (dihedral effect), $\phi$ vs $\beta$ (side force).

Variants: stabilized points; slowly varying SHSS (continuous slow sweep); abrupt release from SHSS (excites Dutch roll and shows the return tendency).

## Lateral-directional dynamics

| Mode | FTT | Measure |
|---|---|---|
| Dutch roll | rudder doublet, or release from SHSS | period, damping (log decrement), roll-to-sideslip ratio $\vert{}\phi/\beta\vert{}$ |
| Roll mode | aileron step, bank-to-bank rolls | roll-mode time constant, time to bank, roll rate |
| Spiral | establish a small bank, release controls | time to double or half the bank angle |

The FQ simulator lab varied $C_{n_\beta}$ and $C_{l_\beta}$ and compared Dutch roll and roll responses. See [AFD lateral modes](#/c/afd/lateral-modes) for the theory.

[TODO: add the $C_{n_\beta}$ and $C_{l_\beta}$ sweep results from Assignment 6 (FQ report) once reviewed]

## Handling qualities

Handling qualities describe how easily and precisely a pilot performs a task. They are evaluated closed loop, with pilot comments and ratings.

### Cooper-Harper rating scale (structure)

```mermaid
flowchart TB
  Q1{"Is it controllable?"} -- "no" --> R10["10: improvement mandatory"]
  Q1 -- "yes" --> Q2{"Is adequate performance<br/>attainable with tolerable<br/>workload?"}
  Q2 -- "no" --> R79["7–9: deficiencies<br/>require improvement"]
  Q2 -- "yes" --> Q3{"Is it satisfactory<br/>without improvement?"}
  Q3 -- "no" --> R46["4–6: deficiencies<br/>warrant improvement"]
  Q3 -- "yes" --> R13["1–3: satisfactory"]
```

| Rating band | Level (MIL-STD-1797) |
|---|---|
| 1–3.5 | Level 1 |
| 3.5–6.5 | Level 2 |
| 6.5–9 | Level 3 |

[TODO: descriptions for each of the 10 Cooper-Harper ratings and the desired/adequate performance definitions from the HQ lecture]

Related scales: Bedford workload scale, PIO rating scale.

[TODO: HQ simulator lab (Assignment 7): tasks flown, desired/adequate criteria, ratings]
