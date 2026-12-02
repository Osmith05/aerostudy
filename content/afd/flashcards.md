Cards are grouped into decks by the `#` headings. Each `##` line is the front of a card; the text below it is the back.

# Kinematics and EOM

## What is the order of rotations in the 3-2-1 Euler sequence?

Yaw $\psi$ about $K_I$, then pitch $\theta$ about the new $J$, then roll $\phi$ about the new $I$ (which is $I_B$).

## How do you get $T_{B\to I}$ from $T_{I\to B}$?

Transpose it. The rotation matrix is orthonormal, so its inverse equals its transpose.

## When does $\dot\phi = p$?

Only when $\theta = 0$ and $q = r = 0$ (more generally when $(q s_\phi + r c_\phi)\tan\theta = 0$). Euler rates are not body rates.

## Where are the Euler-rate equations singular?

At $\theta = \pm 90^\circ$ (gimbal lock), because of $\tan\theta$ and $1/\cos\theta$.

## How many equations make up the full rigid-body model, and how are they grouped?

12 first-order ODEs: translational kinematics (3), rotational kinematics (3), translational dynamics (3), rotational dynamics (3).

## Why can $x, y, z$ and $\psi$ be dropped before linearizing?

Atmosphere assumed independent of position and no wind, so position and heading do not affect the forces, moments or other states.

## What does $I_{xz} \ne 0$ do to the lateral equations?

Couples roll and yaw inertially: a rolling moment produces yaw acceleration and vice versa, giving the $\frac{I_{zz}L + I_{xz}N}{I_c}$ combinations.

# Static stability

## Sign of $C_{m_\alpha}$ for a statically stable airplane, and what sets it?

$C_{m_\alpha} < 0$. Set by the static margin: mass center must be ahead of the neutral point.

## What sets the aft c.g. limit? The forward c.g. limit?

Aft: static stability (static margin > 0, with margin). Forward: elevator control power, i.e. ability to trim at stall speed plus a maneuvering margin before the tail stalls.

## Required signs of $C_{n_\beta}$ and $C_{l_\beta}$?

$C_{n_\beta} > 0$ (weathercock: yaw into the wind). $C_{l_\beta} < 0$ (dihedral effect: roll away from the oncoming flow).

## What is the back side of the power curve?

Speeds below minimum-drag speed, where slowing down raises drag. Speed is statically unstable there and keeps decaying unless power is added.

## Load factor in a level coordinated turn at bank $\phi$?

$n = 1/\cos\phi$. 60° of bank gives 2 g.

# Linearization

## Five steps to linearize $\dot x_i = f_i(x)$?

Take each partial derivative, evaluate it at trim, multiply by the matching perturbation, sum them, repeat for every equation.

## Why is $M_{\dot\alpha}$ kept but $X_{\dot\alpha}$, $Z_{\dot\alpha}$ usually dropped?

Downwash lag at the tail gives a noticeable pitching moment proportional to $\dot\alpha$; the force effects are small.

## Condition for longitudinal and lateral linear models to decouple?

Wings level and zero sideslip at trim: $\phi_0 = 0$, $\beta_0 = v_0 = 0$ (rectilinear symmetric flight).

## States and controls of the longitudinal and lateral models?

Longitudinal: $[\delta u, \delta\alpha, \delta q, \delta\theta]$, controls $[\delta_e, \delta_T]$. Lateral: $[\delta\beta, \delta p, \delta\phi, \delta r]$, controls $[\delta_a, \delta_r]$.

# Modes

## Phugoid: what moves, what stays constant?

Speed $u$ and pitch attitude $\theta$ (altitude) oscillate slowly; $\alpha$ stays nearly constant. Light damping. $u$ leads $\theta$ by ~90°.

## Short period: what moves, what stays constant?

$\alpha$, $q$ and $\theta$ oscillate quickly and nearly in phase; $u$ stays nearly constant. Heavy damping.

## Lanchester's phugoid frequency?

$\omega_n \approx \sqrt2\,g/u_0$, so the period scales with airspeed: $T \approx \pi\sqrt2\,u_0/g$.

## 747 phugoid and short-period periods (M 0.8, 40 kft)?

Phugoid ≈ 93 s, $t_{1/2}$ ≈ 211 s. Short period ≈ 7.1 s, $t_{1/2}$ ≈ 1.9 s.

## What governs short-period frequency? Damping?

Frequency: pitch stiffness $-M_\alpha$ (static margin). Damping: $M_q + M_{\dot\alpha}$ and $Z_\alpha$.

## Lateral eigenvalue pattern for a conventional airplane?

Two real roots (roll: fast, stable; spiral: very slow, either sign) and one lightly damped complex pair (Dutch roll).

## What dominates roll-mode time constant?

Roll damping $C_{l_p}$ (large for long wingspans): $\tau_R \approx -1/\mathcal L_p$.

## Why is a mildly unstable spiral mode acceptable?

Its time constant is very long, so the pilot easily corrects the slow divergence. Hands-off it becomes a tightening descending turn.

## Flat Dutch roll approximation: damping and frequency?

$2\zeta\omega_n \approx -(\mathcal Y_\beta + \mathcal N_r)$, $\omega_n^2 \approx \mathcal Y_\beta\mathcal N_r + \mathcal N_\beta$. Tends to overestimate damping.

## How do you get $t_{1/2}$, period and $N_{1/2}$ from $\lambda = n \pm i\omega$?

$t_{1/2} = 0.693/|n|$, $T = 2\pi/\omega$, $N_{1/2} = t_{1/2}/T$.

# Control

## Formula for a transfer function from a state-space model?

$G(s) = C(sI - A)^{-1}B$ (+ $D$). Poles are eigenvalues of $A$.

## Step response from $G(s)$?

$y(t) = \mathcal L^{-1}\{G(s)/s\}$; impulse response is $\mathcal L^{-1}\{G(s)\}$.

## Why can't the pilot damp Dutch roll well?

It is mostly yaw, which pilots sense poorly, and roll-angle-based inputs do not add Dutch roll damping.

## Why put a washout filter on a yaw damper?

Without it the damper opposes the steady yaw rate needed to turn. The high-pass filter only feeds back changing yaw rate.

## Does an ARI move the lateral poles?

No. It is feedforward and changes $B_{lat}$ only. It reduces how much Dutch roll is excited by aileron inputs.

## In cascaded control, which loop must be faster?

The inner loop, so the outer loop sees it as a nearly ideal tracker of its command.

## Altitude hold: outer and inner loop variables and typical controllers?

Outer: altitude error → $\theta$ command (PD). Inner: pitch error → elevator (PID).
