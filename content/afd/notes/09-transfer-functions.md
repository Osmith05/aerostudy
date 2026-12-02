---
status: draft
sources: Transfer Functions (class notes, lessons 1 and 2); Etkin & Reid ch. 7; Schmidt ch. 10.4
---

# Transfer functions and time response

Classical control design works in the Laplace domain. A transfer function is the ratio of the Laplace transform of an output to the Laplace transform of an input, with zero initial conditions.

$$
U(s) \;\longrightarrow\; \boxed{G(s)} \;\longrightarrow\; Y(s), \qquad Y(s) = G(s)\,U(s)
$$

## From state space

For $\dot x = Ax + Bu$, $y = Cx$, take Laplace transforms with $x(0) = 0$ (recall $\mathcal L\{\dot x\} = sX(s) - x(0)$):

$$
sX(s) = AX(s) + BU(s) \;\Rightarrow\; X(s) = (sI - A)^{-1}BU(s)
$$

$$
\boxed{G(s) = C\,(sI - A)^{-1}B}
$$

- One input, one output (SISO): $G(s)$ is a scalar ratio of polynomials.
- Multiple inputs or outputs: $G(s)$ is a matrix of scalar transfer functions, one per input-output pair.
- Poles of $G(s)$ are the eigenvalues of $A$ (roots of $\det(sI - A)$). Zeros depend on $B$ and $C$, so they differ between input-output pairs.

### Class example

$$
\dot x = \begin{bmatrix}0 & 1\\ -3 & -2\end{bmatrix}x + \begin{bmatrix}1\\ 2\end{bmatrix}u, \qquad y = [1\;\;0]\,x
$$

$$
G(s) = [1\;\;0]\,\frac{1}{s^2 + 2s + 3}\begin{bmatrix}s + 2 & 1\\ -3 & s\end{bmatrix}\begin{bmatrix}1\\ 2\end{bmatrix} = \frac{s+4}{s^2 + 2s + 3}
$$

## Aircraft example: speed response to elevator (phugoid approximation)

Using the [phugoid model](07-longitudinal-modes.md) with $C = [1\;\;0]$:

$$
\frac{\delta u(s)}{\Delta\delta_e(s)} =
\frac{s\,\frac{X_{\delta_e}}{m} + \frac{g Z_{\delta_e}}{m u_0}}{s^2 - \frac{X_u}{m}s - \frac{g Z_u}{m u_0}}
$$

With $C = [0\;\;1]$:

$$
\frac{\delta\theta(s)}{\Delta\delta_e(s)} =
\frac{-s\,\frac{Z_{\delta_e}}{m u_0} - \left(\frac{Z_u X_{\delta_e}}{m^2 u_0} - \frac{X_u Z_{\delta_e}}{m^2 u_0}\right)}{s^2 - \frac{X_u}{m}s - \frac{g Z_u}{m u_0}}
$$

[TODO: these numerators use a second $B$ entry of $-Z_{\delta_e}/(m u_0)$, from $0 = Z_u\delta u + m u_0\delta q + Z_{\delta_e}\delta_e$. The boxed class-notes results have the opposite sign on every $Z_{\delta_e}$ term, i.e. they used $+Z_{\delta_e}/(m u_0)$; find out which the course intends]

These are approximations; exact aircraft transfer functions need the full $A_{long}$ or $A_{lat}$.

## Time response from $G(s)$

Time domain: output is the **convolution** of input and impulse response $g(t) = \mathcal L^{-1}\{G(s)\}$:

$$
y(t) = u(t) * g(t) = \int_{-\infty}^{\infty} u(\tau)\,g(t - \tau)\,d\tau
$$

Laplace domain turns convolution into multiplication, so:

| Input | $u(t)$ | $U(s)$ | Response |
|---|---|---|---|
| Impulse | $\delta(t)$, $\int\delta\,dt = 1$ | $1$ | $y(t) = \mathcal L^{-1}\{G(s)\}$ |
| Step | $\mathbb 1(t)$ | $1/s$ | $y(t) = \mathcal L^{-1}\{G(s)/s\}$ |
| Harmonic | $\sin\omega t$ | $\omega/(s^2+\omega^2)$ | steady state: gain $\vert G(i\omega)\vert{}$, phase $\angle G(i\omega)$ |

Final value theorem for a step (stable system): $y(\infty) = \lim_{s\to 0} G(s)$.

## Second-order standard form

$$
G(s) = \frac{K\,\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}
$$

Underdamped step response: $y(t) = K\left[1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \cos^{-1}\zeta)\right]$.

| Metric | Expression |
|---|---|
| Peak overshoot | $M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}}$ |
| Peak time | $t_p = \pi/\omega_d$ |
| 2% settling time | $t_s \approx 4/(\zeta\omega_n)$ |

## MATLAB

```matlab
sys = ss(A, B, C, D);
G   = tf(sys);          % all input-output transfer functions
step(G(1,1)); impulse(G(1,1));
bode(G(1,1));           % frequency response
```

The course handout hw5q2.m and HW6_solution.m in the course folder use `eig` and response plots for the F-5A longitudinal model.
