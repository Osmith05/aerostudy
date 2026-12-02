---
status: draft
sources: Lecture 7.2 Trim & Stability; Reference Library FQ 606P Supplemental Material for Unaug Trim and Stab, Aircraft Sign Conventions; Gregory & Liu ch. 14
---

# Longitudinal stability testing

What FQ testing tries to understand: static stability, dynamic stability, and the control system that connects the pilot to both.

## Flight test sign convention

| Quantity | Positive |
|---|---|
| Turn | climbing right turn |
| Pitch, pitch attitude | nose up |
| Roll, bank | right wing down |
| Yaw | nose right |
| Sideslip | wind in the pilot's right ear |
| Control deflection | the one that produces a positive moment |

So for the flight-test convention, **elevator trailing edge up is positive**, left aileron TE down (right up) is positive, right rudder is positive.

> [!WARN]
> This differs from the AE 4531 / Etkin convention (elevator TE **down** positive). Other organizations differ too. Check the convention every time data changes hands.

[TODO: a later slide in lecture 7.2 says "elevator down is positive" on a trim plot; confirm which convention that plot uses]

Wind/stability axes: $\alpha = \tan^{-1}(w/u)$, $\beta = \sin^{-1}(v/V)$.

## Pitch dynamics as a spring-mass-damper

$$
I_{yy}\ddot\theta = \bar qS\bar c\left(C_{m_\alpha}\alpha + C_{m_q}\frac{q\bar c}{2V} + C_{m_{\delta_e}}\delta_e\right)
$$

| Term | Role |
|---|---|
| $C_{m_\alpha}$ | spring constant (static stability) |
| $C_{m_q}$ | damping |
| $C_{m_{\delta_e}}$ | forcing function (control power) |

## Static stability definitions

Statically stable: once disturbed and released, it **initially** moves back toward equilibrium. (Neutral: stays put. Unstable: moves away.)

- Wind tunnel view: $C_{m_\alpha} < 0$, and with a linear lift curve $C_{m_{C_L}} < 0$.
- Flight test view (**LongStat**, speed stability): pull force needed to fly slower than trim, push force to fly faster, at constant trim setting.

### Why c.g. matters

| c.g. | Moment balance at trim | After an AOA increase |
|---|---|---|
| Forward | $-L_w x_w + L_t x_t = 0$ (tail down-load) | wing lift up → nose down; stable |
| At wing AC | wing has no arm; tail alone | tail still pitches nose down; stable but less so |
| Aft | $L_w x_w - L_t x_t = 0$ | wing lift adds nose-up moment; stable, neutral or unstable depending on how far aft |

The **neutral point** $x_n$ is the c.g. position with neutral static stability. **Static margin** = distance from c.g. to NP as % MAC. The c.g. and the aerodynamic center move in flight; the MAC does not.

For level flight $C_{L,trim} = W/(\bar qS)$, so trim elevator changes with speed: the slope of $\delta_{e,trim}$ vs $C_L$ (or vs speed) measures static stability.

## LongStat requirements

| Civil | Military |
|---|---|
| Pull to go slower, push to go faster | No aperiodic divergence; both stick force $F_s$ and deflection $\delta_s$ stable |
| Part 25: average slope > 1 lb per 6 kt | Neutral stability allowed if an SAS is available |
| Part 23: clearly perceptible forces with substantial speed change | Transonic instability allowed if not objectionable |
| Local slopes must be stable; free-return speed band limited (CFR 23.2145 / ASTM F3173, 25.173) | Free-return speed not addressed; min/max limits on friction plus breakout |

## Neutral point FTT

1. Trim at a speed, power and configuration.
2. Without retrimming (power and trim fixed), stabilize at speeds above and below trim, letting altitude vary.
3. Record speed, stick force and elevator deflection at each point.
4. Repeat at **at least two c.g. positions**.
5. Plot $d\delta_e/dC_L$ (stick-fixed) and $dF_s/dC_L$ (stick-free) against c.g.; extrapolate each to zero. The zero crossings are the stick-fixed and stick-free neutral points.

```mermaid
flowchart LR
  A["trim, fixed power/trim tab"] --> B["stabilize ± speeds"]
  B --> C["record V, F_s, δe"]
  C --> D["repeat at 2+ c.g."]
  D --> E["plot gradient vs c.g.<br/>extrapolate to zero"]
  E --> F["x_n (stick fixed)<br/>x_n' (stick free)"]
```

[TODO: the AC 23-8C typical LongStat data plot (Fig. 70-1) and the exact certification test conditions]

## Maneuvering stability (ManStab)

LongStat: pitching moment change due to $C_L$ change from **speed** change at 1 g. ManStab: pitching moment change due to $C_L$ change from **load factor** at constant speed. Both relate to $C_L = nW/(\bar qS)$.

If disturbed from 2 g to 3 g, the airplane should pitch back toward 2 g on its own.

Measured at constant airspeed: elevator per g ($d\delta_e/dn$) and stick force per g ($dF_s/dn$).

- If LongStat is stable, ManStab is more stable because pitch damping (tail) adds a restoring moment in a pull-up.
- At constant c.g. and KEAS, higher altitude lowers aerodynamic damping, so the elevator-per-g gradient decreases with altitude.
- Stick force per g varies linearly with c.g.; where it reaches zero is the stick-free **maneuver point** $h_m'$, always aft of the neutral point.

Requirements:

| Civil | Military |
|---|---|
| Not less than 15–50 lb to reach limit load factor depending on weight and stick/wheel (ASTM F3173-17 §4.8) | Both upper and lower limits on $F_s/n$, varying by aircraft class (fighters lighter than bombers/cargo) |
| Part 25 (AC 25-7D): not less than 50 lb to limit load factor | Limits can constrain both forward and aft c.g. |
| Stable gradients (force always increasing with g); test at $V_{MO}$ and $M_{MO}$, aft c.g. | |

Too much force per g: cannot maneuver. Too little: easy to over-g.

FTTs: stabilized g (steady turns at constant speed) and wind-up turns.

## Dynamic longitudinal testing

Short period: doublet or pulse in elevator, measure $\alpha$, $q$, $n_z$ response; damping from overshoot ratio or log decrement, frequency from period.

Phugoid: trim, then a small speed change (pull or push), return to trim stick position, release and record airspeed and altitude for several cycles. Period and damping from the airspeed time history.

See [AFD longitudinal modes](#/c/afd/longitudinal-modes) for the theory.

[TODO: add results from the FQ simulator lab (Assignment 6): $C_{m_\alpha}$ sweep figures are in Sim Lab Assignments]
