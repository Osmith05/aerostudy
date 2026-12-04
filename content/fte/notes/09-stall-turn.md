---
status: draft
sources: Lecture 4.X Stall Testing; Gregory & Liu ch. 12 (stall), ch. 13 (turning flight)
---

# Stall and turning flight


## Key terms

Stall :: loss of lift and change in handling when angle of attack exceeds the critical value and flow separates from the wing.
Critical angle of attack :: the angle of attack at $C_{L,max}$, beyond which lift falls.
Maximum lift coefficient :: $C_{L,max}$, the highest lift coefficient the wing can reach in a given configuration.
Downwash :: downward deflection of the air behind the wing, which changes the angle the tail sees.
Buffet :: shaking of the airframe from separated, turbulent flow hitting the structure.
Stick pusher :: a device that pushes the control column forward to prevent or break a stall.
Stall warning :: a natural (buffet) or artificial (horn, stick shaker) cue that the stall is near.
Departure :: an uncommanded, large motion in pitch, roll or yaw at or beyond the stall.
Accelerated stall :: a stall at load factor above 1, e.g. in a turn or pull-up; happens at a higher speed than the 1-g stall.
Bank angle :: $\phi$, the roll angle of the wings from level.
Corner speed :: the lowest speed at which the airplane can reach its maximum structural load factor; gives the best instantaneous turn.

## What a stall is

Aerodynamically: flow over the wing separates and lift drops sharply once angle of attack passes the critical value. It is a **nonlinear** event, which is why predictions (wind tunnel, CFD) carry more uncertainty here and the test strategy needs a build-up approach into the nonlinear region.

Pitch behavior: before stall, the tail sits in the wing's downwash. Separation removes downwash, changing tail lift. If the wing root stalls first, the nose tends to drop, which is the desired characteristic.

Stall speed, weight and load factor:

$$
V_S = \sqrt{\frac{2nW}{\rho S C_{L,max}}}, \qquad V_{S,n} = V_{S,1g}\sqrt n
$$

Where:
+ $V_S$: stall speed (true airspeed, ft/s)
+ $n$: load factor, lift/weight
+ $W$: weight (lb)
+ $\rho$: air density (slug/ft³)
+ $S$: wing area (ft²)
+ $C_{L,max}$: maximum lift coefficient
+ $V_{S,n}$, $V_{S,1g}$: stall speed at load factor $n$ and at 1 g

## Two reasons to test stalls

| Purpose | Configuration | Focus |
|---|---|---|
| Stall **speed** determination | worst case for speed (usually high stall speed: forward c.g., heavy) | $V_S$, $V_{SR}$ for scheduling operating speeds |
| Stall **characteristics** | worst case for handling (usually aft c.g., lower speed) | warning, departure tendencies, recovery |

Stall warning is assessed in both.

## Certification definitions

**Part 23 / CS-23** (now in ASTM F3180 §4.1.1.2): stall is the first of

- uncontrollable downward pitching motion
- downward pitching motion caused by a device (stick pusher)
- pitch control on the aft stop for 2 s

**Part 25 / CS-25**: stall is the first of

- uncommanded, distinctive nose-down pitch that cannot be readily arrested (or activation of a stall identification device giving that characteristic, AC 25-7D)
- control at the aft stop for a short time (2 s or until pitch attitude stops increasing, AC 25-7D)
- buffet strong enough to be an effective deterrent

**Military**: at 1 g normal to the flight path, the highest of: speed at $C_{L,max}$ in steady straight flight; speed where uncommanded pitch, roll or yaw occurs; speed of intolerable buffet or structural vibration.

## 1-g stall reference speed $V_{SR}$ (Part 25, Amdt 25-108, 2002)

$$
V_{SR} = \frac{V_{CL_{max}}}{\sqrt{n_{zw}}}
$$

Where:
+ $V_{SR}$: 1-g reference stall speed (KCAS)
+ $V_{CL_{max}}$: calibrated airspeed at the moment $C_L$ is maximum during the stall run
+ $n_{zw}$: load factor normal to the flight path at that moment

$V_{CL_{max}}$ comes from a post-flight time history of calibrated airspeed against computed $C_L$; dividing by the root of the load factor normal to the flight path at $C_{L,max}$ corrects to 1 g. Purpose: consistency between manufacturer and certification pilots, less scatter.

Typical stall-speed runs reached about 0.88 g, so $V_{SR}$ comes out about 6% above the old minimum-indicated stall speed $V_S$. Multipliers were reduced so operating speeds did not change: approach speed $1.3V_S$ became $1.23V_{SR}$.

## Objectives and test types

Objectives: identify stall behavior across conditions, show certification compliance, evaluate stall warning and recovery, set operational margins, collect data to refine aero models.

Types: low-speed (takeoff/landing configurations), high-speed (compressibility), power on vs power off, accelerated (turning) stalls, forward vs aft c.g.

Methods: flight test with build-up in AOA, c.g. and entry rate, simulator practice first; wind tunnel; CFD; hybrid predict–test–validate.

## FTT: stall approach

1. Trim in level flight at about $1.2$–$1.5V_S$.
2. Data on around $1.1V_S$.
3. Aft stick to slow at **1 kt/s**, holding altitude and wings level (or the specified bank for turning stalls).
4. Continue to the stall definition: nose drop, pusher, or aft stop for 2 s.
5. Recover: lower the nose, full power, wings level with rudder, accelerate to recovery speed.

Record: indicated airspeed, AOA (angle of attack) if available, normal load factor $n_z$, configuration, weight and c.g., warning onset speed and type, pilot comments.

Correct indicated stall speed to standard weight: $V_{S,std} = V_S\sqrt{W_{std}/W_{test}}$, where $W_{test}$ is the weight during the run and $W_{std}$ the chosen standard weight.

[TODO: Gregory & Liu ch. 12 data-reduction steps (C_L,max from V_S, entry-rate effects)]

## Turning flight

Level coordinated turn:

$$
n = \frac{1}{\cos\phi},\qquad \omega = \frac{g\tan\phi}{V} = \frac{g\sqrt{n^2-1}}{V},\qquad R = \frac{V^2}{g\tan\phi}
$$

Where:
+ $\phi$: bank angle
+ $\omega$: turn rate (rad/s)
+ $R$: turn radius (ft)
+ $V$: true airspeed (ft/s)
+ $g$: gravitational acceleration (ft/s²)

- **Sustained** turn: thrust equals drag at that load factor ($P_s = 0$).
- **Instantaneous** turn: limited by $C_{L,max}$ (stall) or structural $n_{max}$. The two limits cross at the corner speed, $V^* = \sqrt{2n_{max}W/(\rho SC_{L,max})}$ ($n_{max}$ = structural load factor limit), which gives the highest turn rate and smallest radius.

Turn FTTs (stabilized g, timed turn, wind-up turn) are on the [energy methods page](08-energy-methods.md).
