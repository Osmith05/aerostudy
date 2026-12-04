---
status: draft
sources: Lateral Modes (class notes); Lateral Mode Approximations handout; Videos_for_flight_modes; Etkin & Reid ch. 6.7–6.8
---

# Lateral-directional modes

$A_{lat}$ (states $\delta\beta, \delta p, \delta\phi, \delta r$) typically has two real eigenvalues and one complex pair:

$$
\lambda_R = -\sigma_R\;(\sigma_R > 0), \qquad
\lambda_S = -\sigma_S\;(\sigma_S \gtrless 0), \qquad
\lambda_{DR} = -\sigma_{DR} \pm i\,\omega_{DR}
$$

Where:
+ $\lambda_R$, $\lambda_S$, $\lambda_{DR}$: roll, spiral and Dutch roll eigenvalues (1/s)
+ $\sigma$: decay rate of each mode (positive = stable) (1/s)
+ $\omega_{DR}$: Dutch roll damped frequency (rad/s)

| Mode | Type | Typical behavior | Dominant states |
|---|---|---|---|
| Roll | real, fast | always stable; first-order roll-rate subsidence | $p$ (roll rate), $\phi$ |
| Spiral | real, very slow | stable or unstable; slow divergence in bank and heading | $\phi$ (bank), $\psi$ (heading; rate $r$), $\beta$ (sideslip) $\approx 0$ |
| Dutch roll | complex pair | lightly damped, period similar to short period; coupled yaw and roll | $\beta$, $r$, $\phi$ |


## Key terms

Roll mode (roll subsidence) :: fast, non-oscillating decay of roll rate after a disturbance.
Spiral mode :: very slow, non-oscillating change in bank and heading; may be slightly unstable.
Dutch roll :: oscillation combining yaw, sideslip and roll, with roll lagging yaw.
Subsidence :: a motion that dies out without oscillating (real negative eigenvalue).
Divergence :: a motion that grows without oscillating (real positive eigenvalue).
Yaw damper :: a stability augmentation system that moves the rudder to damp the Dutch roll.
Roll damping :: $L_p$ (or $C_{l_p}$), the rolling moment opposing roll rate.
Yaw damping :: $N_r$ (or $C_{n_r}$), the yawing moment opposing yaw rate.

## Boeing 747-100 values (class notes)

| Mode | Eigenvalue |
|---|---|
| Roll | $\lambda_R = -0.5628$ (time constant $\tau_R = 1.78$ s) |
| Spiral | $\lambda_S = -0.00730$ (stable, $t_{1/2} \approx 95$ s) |
| Dutch roll | $\lambda_{DR} = -0.033 \pm 0.946i$ ($\zeta \approx 0.035$, $T \approx 6.6$ s) |

Eigenvector magnitudes from the notes (heading $\delta\psi$ added using $\delta\dot\psi = \delta r$ at the reference condition):

| State | Roll | Spiral | Dutch roll (mag, phase) |
|---|---|---|---|
| $\delta\beta$ | 0.0197 | 0.0012 | 0.30, −28.1° |
| $\delta p$ | 0.0710 | 1.61e−4 | 0.12, 96.0° |
| $\delta r$ | 0.0040 | 9.06e−4 | 0.03, −112.3° |
| $\delta\phi$ | 0.996 | 0.174 | 0.90, 0° |
| $\delta\psi$ | 0.056 | 0.985 | 0.28, 155.7° |

## Roll mode

Nearly pure rotation about the $x$ axis. A sudden roll rate is damped out by $C_{l_p}$, which is large for long wingspans.

$$
\lambda_R \approx \mathcal L_p, \qquad \tau_R = \frac{1}{\sigma_R}
$$

Where:
+ $\tau_R$: roll-mode time constant (s)
+ $\mathcal L_p$: roll damping divided by inertia, defined just below (1/s)

where $\mathcal L_p = \frac{I_{zz}L_p + I_{xz}N_p}{I_c}$ (handout notation). Roll-mode eigenvector is real, so there is no phase information.

## Spiral mode

Mostly yaw (heading change) at nearly zero sideslip, with some bank. The time constant is long because the forces and moments involved are small.

- An **unstable** spiral mode makes the airplane slowly tighten into a descending turn if the pilot lets go in cruise (the "dead man's spiral").
- Because it is so slow, a pilot easily corrects it; a mildly unstable spiral is acceptable.
- Spiral stability improves with dihedral effect ($-C_{l_\beta}$) and yaw damping, and degrades with large directional stability $C_{n_\beta}$. The stability condition is $L_\beta N_r - L_r N_\beta > 0$ ($L$, $N$ = rolling and yawing moments; subscripts = derivative with respect to sideslip $\beta$ or yaw rate $r$) (see the approximation below).

## Dutch roll

Combined yawing and rolling about the flight path; the velocity vector itself barely changes, unlike the spiral mode. Rolling lags yawing by roughly 160° in the 747 example. Feels like the swaying in turbulence. Lightly damped in most transports, which is why yaw dampers are standard (see [stability augmentation](10-stability-augmentation.md)).

Eigenvector: $\delta\beta$, $\delta\phi$, $\delta\psi$ responses are the same order of magnitude; $\delta r$ is an order smaller.

## Approximations (handout)

Assumptions: $\theta_0 = 0$, $Y_p = Y_r = 0$ (no side force from roll or yaw rate). Reduced lateral model:

$$
\begin{Bmatrix}\delta\dot\beta\\ \delta\dot p\\ \delta\dot\phi\\ \delta\dot r\end{Bmatrix} =
\begin{bmatrix}
\mathcal Y_\beta & 0 & g/u_0 & -1\\
\mathcal L_\beta & \mathcal L_p & 0 & \mathcal L_r\\
0 & 1 & 0 & 0\\
\mathcal N_\beta & \mathcal N_p & 0 & \mathcal N_r
\end{bmatrix}
\begin{Bmatrix}\delta\beta\\ \delta p\\ \delta\phi\\ \delta r\end{Bmatrix}
$$

with

$$
\mathcal Y_\beta = \frac{Y_\beta}{u_0 m},\quad
\mathcal L_\square = \frac{I_{zz}L_\square + I_{xz}N_\square}{I_{xx}I_{zz} - I_{xz}^2},\quad
\mathcal N_\square = \frac{I_{xz}L_\square + I_{xx}N_\square}{I_{xx}I_{zz} - I_{xz}^2}
$$

Where:
+ $\mathcal Y_\beta$: side-force derivative divided by $m u_0$ (1/s)
+ $\mathcal L_\square$, $\mathcal N_\square$: inertia-weighted rolling and yawing moment derivatives; $\square$ is $\beta$, $p$ or $r$
+ $Y_\beta$: side force per radian of sideslip
+ $I_{xx}$, $I_{zz}$, $I_{xz}$: roll and yaw inertias and product of inertia

[TODO: the handout's printed matrix shows "g" in the (1,3) slot; it should be $g/u_0$ if the state is $\beta$ — confirm]

### Roll and spiral

Set $\delta\beta = 0$ for all time (sideslip stays near zero in both modes). The roots of

$$
C\lambda^2 + D\lambda + E = 0
$$

Where:
+ $\lambda$: eigenvalue (roll or spiral)
+ $C$, $D$, $E$: coefficients defined below (not the drag coefficient)

$$
C = \mathcal N_\beta, \qquad
D = \mathcal L_\beta\mathcal N_p - \mathcal L_p\mathcal N_\beta - \frac{g\,\mathcal L_\beta}{u_0}, \qquad
E = \frac{g}{u_0}\left(\mathcal L_\beta\mathcal N_r - \mathcal L_r\mathcal N_\beta\right)
$$

approximate the roll and spiral eigenvalues.

### "Flat" Dutch roll

Assume $\delta p = \delta\phi = 0$, leaving a 2-DOF $\beta$–$r$ system:

$$
2\zeta_{DR}\,\omega_{n,DR} \approx -(\mathcal Y_\beta + \mathcal N_r), \qquad
\omega_{n,DR}^2 \approx \mathcal Y_\beta\,\mathcal N_r + \mathcal N_\beta
$$

Where:
+ $\zeta_{DR}$, $\omega_{n,DR}$: Dutch roll damping ratio and natural frequency

[TODO: the handout text shows $\omega_{n,DR}^2 \approx \mathcal Y_\beta\mathcal N_r/u_0 + \mathcal N_\beta$; with $\mathcal Y_\beta$ already divided by $u_0$ the extra $1/u_0$ looks like a units mismatch — check the handout PDF]

> [!WARN]
> The flat approximation usually **overestimates** Dutch roll damping because it ignores the roll coupling through $\mathcal L_\beta$.

Frequency is set mainly by weathercock stability $\mathcal N_\beta$; damping by yaw damping $\mathcal N_r$ and side force $\mathcal Y_\beta$.

## Videos (from the course handout)

- [Dutch roll](http://www.youtube.com/watch?v=oLe8ajpGNTs)
- [Roll mode](http://www.youtube.com/watch?v=zZQWI2QVwOg)
- [Spiral mode](http://www.youtube.com/watch?v=3PFpHDD7rWY)
