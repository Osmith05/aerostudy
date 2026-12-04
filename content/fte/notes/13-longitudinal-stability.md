---
status: draft
sources: Lecture 7.2 Trim & Stability; Reference Library FQ 606P Supplemental Material for Unaug Trim and Stab, Aircraft Sign Conventions; Gregory & Liu ch. 14
---

# Longitudinal stability testing

What FQ testing tries to understand: static stability, dynamic stability, and the control system that connects the pilot to both.


## Key terms

Sign convention :: the agreed definition of which direction of each angle, rate and control deflection is positive.
Equilibrium (trim) :: a steady flight condition where all forces and moments balance; trimmed means no pilot force is needed to hold it.
Trim tab :: a small adjustable surface that sets the elevator hinge moment to zero at the trim speed.
Static margin :: distance from the c.g. to the neutral point, as a fraction (%) of the mean aerodynamic chord; positive = stable.
Neutral point :: the c.g. position at which the airplane is neutrally stable in pitch.
Maneuver point :: the c.g. position at which stick force (or elevator) per g goes to zero.
Mean aerodynamic chord (MAC) :: $\bar c$, an average chord length used as the reference length for pitching moments and c.g. position.
Aerodynamic center (AC) :: the point about which the pitching moment does not change with angle of attack.
Speed stability (LongStat) :: the requirement that a pull is needed to fly slower than trim and a push to fly faster.
Maneuvering stability (ManStab) :: the requirement that more pull is needed for more load factor at a constant speed.
Stick force per g :: $dF_s/dn$, how much stick force is needed for each extra g of load factor.
Breakout force :: the force needed to start the stick moving from center.
Free-return speed band :: range of speeds around trim to which the airplane returns by itself when the stick is released.
SAS :: stability augmentation system: a flight-control function that adds damping or stability through the control surfaces.
$V_{MO}$, $M_{MO}$ :: maximum operating airspeed and Mach number.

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

Wind/stability axes: $\alpha = \tan^{-1}(w/u)$, $\beta = \sin^{-1}(v/V)$, where $u$, $v$, $w$ are the body-axis velocity components (forward, right, down), $V$ is total airspeed, $\alpha$ the angle of attack and $\beta$ the sideslip angle.

## Pitch dynamics as a spring-mass-damper

$$
I_{yy}\ddot\theta = \bar qS\bar c\left(C_{m_\alpha}\alpha + C_{m_q}\frac{q\bar c}{2V} + C_{m_{\delta_e}}\delta_e\right)
$$

Where:
+ $I_{yy}$: pitch moment of inertia (slug·ft²)
+ $\ddot\theta$: pitch angular acceleration (rad/s²)
+ $\bar q$: dynamic pressure (lb/ft²); $S$: wing area (ft²); $\bar c$: mean aerodynamic chord (ft)
+ $C_{m_\alpha}$: pitching moment slope with angle of attack (per rad)
+ $C_{m_q}$: pitch damping derivative
+ $q$: pitch rate (rad/s); $V$: true airspeed (ft/s)
+ $C_{m_{\delta_e}}$: elevator control power (per rad); $\delta_e$: elevator deflection

| Term | Role |
|---|---|
| $C_{m_\alpha}$ | spring constant (static stability) |
| $C_{m_q}$ | damping |
| $C_{m_{\delta_e}}$ | forcing function (control power) |

## Static stability definitions

Statically stable: once disturbed and released, it **initially** moves back toward equilibrium. (Neutral: stays put. Unstable: moves away.)

- Wind tunnel view: $C_{m_\alpha} < 0$, and with a linear lift curve $C_{m_{C_L}} = dC_m/dC_L < 0$.
- Flight test view (**LongStat**, speed stability): pull force needed to fly slower than trim, push force to fly faster, at constant trim setting.

### Why c.g. matters

Symbols: $L_w$, $L_t$ = wing and tail lift; $x_w$, $x_t$ = their distances from the c.g. (moment arms).

| c.g. | Moment balance at trim | After an AOA increase |
|---|---|---|
| Forward | $-L_w x_w + L_t x_t = 0$ (tail down-load) | wing lift up → nose down; stable |
| At wing AC | wing has no arm; tail alone | tail still pitches nose down; stable but less so |
| Aft | $L_w x_w - L_t x_t = 0$ | wing lift adds nose-up moment; stable, neutral or unstable depending on how far aft |

The **neutral point** $x_n$ is the c.g. position with neutral static stability. **Static margin** = distance from c.g. to NP (neutral point) as % MAC (mean aerodynamic chord). The c.g. and the aerodynamic center move in flight; the MAC does not.

For level flight $C_{L,trim} = W/(\bar qS)$ ($W$ = weight), so trim elevator changes with speed: the slope of $\delta_{e,trim}$ vs $C_L$ (or vs speed) measures static stability.

## LongStat requirements

| Civil | Military |
|---|---|
| Pull to go slower, push to go faster | No aperiodic divergence (steady non-oscillating growth away from trim); both stick force $F_s$ and deflection $\delta_s$ stable |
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

Measured at constant airspeed: elevator per g ($d\delta_e/dn$) and stick force per g ($dF_s/dn$), with $n$ = load factor.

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

Short period: doublet or pulse in elevator, measure $\alpha$, $q$ (pitch rate), $n_z$ (normal load factor) response; damping from overshoot ratio or log decrement, frequency from period.

Phugoid: trim, then a small speed change (pull or push), return to trim stick position, release and record airspeed and altitude for several cycles. Period and damping from the airspeed time history.

See [AFD longitudinal modes](#/c/afd/longitudinal-modes) for the theory.

[TODO: add results from the FQ simulator lab (Assignment 6): $C_{m_\alpha}$ sweep figures are in Sim Lab Assignments]
