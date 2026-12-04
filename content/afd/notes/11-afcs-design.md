---
status: draft
sources: Intro to AFCS Design (class notes); Schmidt ch. 12; Etkin & Reid ch. 8
---

# Autopilot (AFCS) design

Automatic flight control systems reduce pilot workload and improve safety. They range from simple to very complex:

| System | Typical sensors / actuators | Where used |
|---|---|---|
| Wing leveler | 1 gyro ($\phi$), 1 aileron servo | basic general aviation |
| Altitude hold | altitude + attitude, elevator servo | basic general aviation |
| Climb / cruise / descent autopilot | full air data, attitude, rates | advanced aircraft |
| Auto-land, auto-takeoff | full 6-DOF state, servos on every control, FADEC | transports |

More capability means more sensors and servos, more weight and cost, and a longer, more expensive certification.


## Key terms

AFCS :: automatic flight control system (autopilot and related functions).
Command (reference) :: the desired value $r$ of a controlled variable, e.g. a target altitude.
Tracking error :: command minus measured value.
Cascaded (inner/outer) loops :: nested feedback loops where the outer loop's output is the inner loop's command.
PID controller :: a controller whose output is a weighted sum of the error (P, proportional), its integral (I) and its derivative (D).
Plant :: the system being controlled (here, the airplane dynamics).
FADEC :: full authority digital engine control.
Wing leveler :: the simplest autopilot; holds the wings level using a roll gyro and aileron servo.
Flight path angle :: $\gamma$, angle of the velocity vector above the horizon; $\theta \approx \gamma$ when $\alpha$ is small and constant.

## Cascaded (inner/outer loop) control

The states we want to control (altitude, heading) are not commanded directly by any control surface. Cascaded loops handle that: an outer loop turns the tracking error into a command for an inner-loop state that the control surface *can* drive.

```mermaid
flowchart LR
  R["r (command)"] --> S1(("Σ"))
  S1 -- "e_o" --> HO["H_o(s)<br/>outer"]
  HO -- "y_i command" --> S2(("Σ"))
  S2 -- "e_i" --> HI["H_i(s)<br/>inner"]
  HI -- "u" --> G["G(s)<br/>aircraft"]
  G -- "y_i" --> S2
  G -- "y_o" --> S1
```

- $r$ = outer command; $e_o$, $e_i$ = outer and inner errors; $u$ = control-surface command; $G(s)$ = airplane transfer function.
- $H_i(s)$ drives the inner variable $y_i$ to its command.
- $H_o(s)$ drives the outer variable $y_o$ to $r$ by choosing the inner command.
- The inner loop must be faster than the outer loop.

## Altitude hold

Goal: hold desired altitude $h_d$ with the elevator. Stability axes assumed (body $x$ axis aligned with the trim velocity), so $\theta_0 = 0$.

- Outer loop $H_h(s)$ (typically PD): altitude error → pitch-attitude command $\theta_d$.
- Inner loop $H_\theta(s)$ (typically PID): pitch error → elevator command.
- Plant: $\theta(s)/\delta_e(s)$ and $h(s)/\delta_e(s)$ from $A_{long}$, $B_{long}$.

If $h < h_d$, the outer loop sets $\theta_d > \theta$; the resulting positive pitch error drives elevator to pitch up. With small $\alpha$ changes, $\theta \approx \gamma$, so this adjusts the flight path angle and the airplane climbs toward $h_d$.

Gains are tuned with transfer-function analysis and simulated closed-loop step/impulse responses so the tracking response is smooth and reasonably fast, close to first or second order.

## Roll controller (bank-angle hold)

Part of any basic AFCS (wing levelers and up). Goal: roll to commanded bank $\phi_d$ and hold. $p_d$ = commanded roll rate; $K_p$, $K_i$, $K_D$ = proportional, integral and derivative gains.

| Block | Role | Typical form |
|---|---|---|
| $H_\phi(s)$ | outer loop: bank error → roll-rate command $p_d$ | PID |
| $H_p(s)$ | inner loop: roll-rate error → aileron | P or PI |
| $H_r(s)$ | yaw damper: yaw rate → rudder | P |
| $w_o(s)$ | washout on the yaw damper | $\frac{\tau_w s}{1 + \tau_w s}$ |

The yaw damper suppresses the high-frequency (Dutch roll) yaw while the washout lets the airplane build the steady yaw rate a turn requires.

### DC-8 example (class notes)

Sea level, trim speed $u_0 = 243.5$ ft/s (Mach $M \approx 0.218$). States $[\delta\beta, \delta p, \delta\phi, \delta r]$, controls $[\delta_a, \delta_r]$.

$$
A_{lat} = \begin{bmatrix}
-27.1 & 0 & 32.2 & 0\\
-1.38 & -0.95 & 0 & 0.609\\
0 & 1 & 0 & 0\\
0.757 & -0.124 & 0 & -0.265
\end{bmatrix}, \qquad
B_{lat} = \begin{bmatrix}
0 & 5.795\\
0.726 & 0.1813\\
0 & 0\\
-0.053 & -0.389
\end{bmatrix}
$$

[TODO: handwritten matrix. Its characteristic polynomial computes to $s^4 + 28.3s^3 + 33.3s^2 + 53.3s - 3.07$ while the notes give $\ldots + 51.7s - 3.5$, so one entry is probably misread. The first row also looks scaled (no $-1$ in the $r$ column, 32.2 instead of $g/u_0$); check the source]

Transfer functions as given in the notes (common denominator, the characteristic polynomial $\Delta(s) = s^4 + 28.3s^3 + 33.3s^2 + 51.7s - 3.5$):

| Transfer function | Numerator |
|---|---|
| $p/\delta_a$ | $0.726s^3 + 19.83s^2 + 4.336s$ |
| $\phi/\delta_a$ | $0.726s^2 + 19.83s + 4.336$ |
| $r/\delta_a$ | $-0.0532s^3 - 1.582s^2 - 3.811s + 15.42$ |
| $p/\delta_r$ | $0.1813s^3 - 2.983s^2 - 4.489s$ |
| $\phi/\delta_r$ | $0.1813s^2 - 2.983s - 4.489$ |
| $r/\delta_r$ | $-0.389s^3 - 6.548s^2 - 5.507s - 12.24$ |

The constant term of $\Delta(s)$ is negative, so one real root is positive: the **spiral mode is unstable** at this condition (computed $\lambda \approx +0.056$). The closed-loop bank-angle loop takes care of it.

Gains used in the Simulink model:

| Outer loop ($\phi$) | Inner loop ($p$) | Yaw damper | Washout |
|---|---|---|---|
| $K_p = 5$, $K_D = 2$, $K_i = 3$ | $K_p = 2$, $K_i = 0.5$ | $K = -1$ | $\tau_w = 4$ s |

Result for a 0.262 rad (15°) bank command: bank angle reaches ~15° in about 1.5 s with a small overshoot to ~16°, settling by ~10 s; roll rate peaks near 40 deg/s and decays within 2 s.

[TODO: the $K_D = 2$ value is hard to read in the notes — confirm]
