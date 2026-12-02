---
status: draft
sources: Longitudinal Modes Boeing 747 handout; Transfer Functions (class notes, phugoid approximation); Videos_for_flight_modes; Etkin & Reid ch. 6.2–6.5
---

# Longitudinal modes

The eigenvalues of $A_{long}$ for a conventional airplane split into two complex pairs that are far apart in frequency.

| | Phugoid | Short period |
|---|---|---|
| Frequency | low | high |
| Damping | light | heavy |
| States involved | $u$, $\theta$ (altitude), $\alpha \approx$ const | $\alpha$, $q$, $\theta$; $u \approx$ const |
| Physics | trade of kinetic and potential energy along the flight path | weathercock-like pitch oscillation about the c.g. |
| Pilot handling | easily corrected, slow | sets the "feel" of pitch response; matters for handling qualities |

## Boeing 747-100 example (handout)

Cruise, $M = 0.8$, $h \approx 40{,}000$ ft, $u_0 = 774$ ft/s, $W = 636{,}636$ lb.

$$
A_{long} = \begin{bmatrix}
-0.006868 & 0.01395 & 0 & -32.2\\
-0.09055 & -0.3151 & 773.98 & 0\\
0.0001187 & -0.001026 & -0.4285 & 0\\
0 & 0 & 1 & 0
\end{bmatrix}
$$

| Mode | Eigenvalues | $\omega_n$ (rad/s) | $\zeta$ | Period (s) | $t_{1/2}$ (s) | $N_{1/2}$ |
|---|---|---|---|---|---|---|
| Phugoid | $-0.003289 \pm 0.06723i$ | 0.0673 | 0.049 | 93.4 | 211 | 2.25 |
| Short period | $-0.3719 \pm 0.8875i$ | 0.962 | 0.387 | 7.08 | 1.86 | 0.26 |

$\omega_n$ and $\zeta$ computed from the eigenvalues in `scripts/make_plots.py` (handout gives the other columns).

![747 open-loop poles](../img/b747-poles.png "Open-loop poles of the 747 at the handout flight condition. Lateral poles are from the Lateral Modes lecture.")

![Phugoid free response](../img/b747-phugoid-response.png "Free response to a 2° pitch-attitude disturbance. The short period dies out in a few seconds; what remains is the phugoid.")

## Phugoid approximation

Assume $\delta q \approx 0$ in the force balance and $Z_q = Z_{\dot\alpha} = 0$, and keep only $\delta u$ and $\delta\theta$:

$$
\begin{Bmatrix}\delta\dot u\\ \delta\dot\theta\end{Bmatrix} =
\begin{bmatrix}\frac{X_u}{m} & -g\\[2pt] -\frac{Z_u}{m u_0} & 0\end{bmatrix}
\begin{Bmatrix}\delta u\\ \delta\theta\end{Bmatrix}
+ \begin{bmatrix}\frac{X_{\delta_e}}{m}\\[2pt] -\frac{Z_{\delta_e}}{m u_0}\end{bmatrix}\delta_e
$$

Characteristic equation $s^2 - \frac{X_u}{m}s - \frac{g Z_u}{m u_0} = 0$:

$$
\omega_{n,ph}^2 \approx -\frac{g Z_u}{m u_0}, \qquad 2\zeta_{ph}\omega_{n,ph} \approx -\frac{X_u}{m}
$$

With $Z_u \approx -2mg/u_0$ (lift varies with $u^2$, $C_{L_u}$ neglected) this becomes **Lanchester's** result:

$$
\omega_{n,ph} \approx \sqrt2\,\frac{g}{u_0}, \qquad \zeta_{ph} \approx \frac{1}{\sqrt2}\frac{C_D}{C_L}
$$

Check on the 747: $\sqrt2\,g/u_0 = 0.0588$ rad/s, and the 2×2 model with the handout's $Z_u$ gives 0.0614 rad/s, against 0.0673 from the full matrix. Period is predicted within roughly 10–15%; damping is less reliable.

[TODO: the class notes show this matrix with a (2,1) entry whose sign is hard to read; this page uses the sign that reproduces the class-notes denominator. Also the class notes put $+Z_{\delta_e}/(m u_0)$ in B, see the transfer functions page]

## Short-period approximation

Assume $\delta u \approx 0$ and keep $\delta\alpha$, $\delta q$ (the $\delta\theta$ row only integrates $q$):

$$
\begin{Bmatrix}\delta\dot\alpha\\ \delta\dot q\end{Bmatrix} \approx
\begin{bmatrix}\frac{Z_\alpha}{m u_0} & 1 + \frac{Z_q}{m u_0}\\[2pt]
\frac{M_\alpha}{I_{yy}} + \frac{M_{\dot\alpha}Z_\alpha}{m u_0 I_{yy}} & \frac{M_q}{I_{yy}} + \frac{M_{\dot\alpha}}{I_{yy}}\end{bmatrix}
\begin{Bmatrix}\delta\alpha\\ \delta q\end{Bmatrix}
$$

Neglecting $Z_q$:

$$
\omega_{n,sp}^2 \approx \frac{Z_\alpha M_q}{m u_0 I_{yy}} - \frac{M_\alpha}{I_{yy}}, \qquad
2\zeta_{sp}\omega_{n,sp} \approx -\left(\frac{Z_\alpha}{m u_0} + \frac{M_q + M_{\dot\alpha}}{I_{yy}}\right)
$$

- Short-period frequency is driven mostly by pitch stiffness $-M_\alpha$ (static margin).
- Damping is driven by $M_q + M_{\dot\alpha}$ (tail) and $Z_\alpha$ (lift-curve slope).

Check on the 747 using the middle 2×2 block of the handout matrix: $\omega_n = 0.964$ rad/s, $\zeta = 0.386$, versus 0.962 and 0.387 from the full model. The short-period approximation is usually much better than the phugoid one.

[TODO: short-period approximation is from Etkin ch. 6.3; confirm it matches the AE 4531 lecture version (that lecture is not in the Class Notes folder)]

## What changes the modes

- Moving the c.g. aft reduces $-M_\alpha$, lowering short-period frequency. At the neutral point the short-period roots split onto the real axis and one goes unstable.
- Higher altitude (lower density) reduces aerodynamic damping, so short-period damping drops.
- Phugoid period grows roughly in proportion to airspeed ($T \approx \pi\sqrt2\,u_0/g$).

## Videos (from the course handout)

- [Phugoid](http://www.youtube.com/watch?v=DEOGM_9NGTI)
- [Short period](http://www.youtube.com/watch?v=1O7ZqBS0_B8)
