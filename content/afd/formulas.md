# Formula sheet: Aircraft Flight Dynamics

Notation: $s_x = \sin x$, $c_x = \cos x$, $t_x = \tan x$. Body axes $x$ forward, $y$ right, $z$ down. Perturbations $\delta(\cdot)$ about trim $(\cdot)_0$. Every symbol is defined under its section and in [Glossary and symbols](glossary.md).

## Kinematics

Symbols: $T_{I\to B}$ inertial-to-body transformation matrix; $\phi$, $\theta$, $\psi$ bank, pitch attitude, heading; $p$, $q$, $r$ body roll, pitch, yaw rates; $\vec\omega_{C/A}$ angular velocity of frame C relative to A; $u$, $v$, $w$ body velocity components; $V$ total speed; $\alpha$ angle of attack; $\beta$ sideslip.

| Quantity | Formula |
|---|---|
| 3-2-1 transform | $T_{I\to B} = T_1(\phi)\,T_2(\theta)\,T_3(\psi)$, $\;T_{B\to I} = T_{I\to B}^T$ |
| Euler rates | $\dot\phi = p + (q s_\phi + r c_\phi)t_\theta$ |
| | $\dot\theta = q c_\phi - r s_\phi$ |
| | $\dot\psi = (q s_\phi + r c_\phi)/c_\theta$ |
| Body rates from Euler rates | $p = \dot\phi - \dot\psi s_\theta,\;\; q = \dot\theta c_\phi + \dot\psi s_\phi c_\theta,\;\; r = -\dot\theta s_\phi + \dot\psi c_\phi c_\theta$ |
| Angular velocity addition | $\vec\omega_{C/A} = \vec\omega_{C/B} + \vec\omega_{B/A}$ |
| Angle of attack, sideslip | $\alpha = \tan^{-1}(w/u)$, $\;\beta = \sin^{-1}(v/V)$; small perturbation: $\delta\alpha = \delta w/u_0$, $\delta\beta = \delta v/u_0$ |

## Dynamics

Symbols: $X$, $Y$, $Z$ body-axis forces (aero + propulsive); $m$ mass; $g$ gravity; $\vec M$ = $(L, M, N)$ rolling, pitching, yawing moments; $[I]$ inertia matrix; $I_{xx}$, $I_{yy}$, $I_{zz}$ moments of inertia; $I_{xz}$ product of inertia; $\square$ any state or control variable; $L_\square$, $N_\square$ moment derivatives.

$$
\dot u = \tfrac{X}{m} + rv - qw - g s_\theta,\qquad
\dot v = \tfrac{Y}{m} + pw - ru + g c_\theta s_\phi,\qquad
\dot w = \tfrac{Z}{m} + qu - pv + g c_\theta c_\phi
$$

$$
\dot{\vec\omega} = [I]^{-1}\left(\vec M - \vec\omega\times[I]\vec\omega\right),\qquad
[I] = \begin{bmatrix} I_{xx} & 0 & -I_{xz}\\ 0 & I_{yy} & 0\\ -I_{xz} & 0 & I_{zz}\end{bmatrix},\quad I_c = I_{xx}I_{zz} - I_{xz}^2
$$

$$
\dot q = \frac{M + (I_{zz} - I_{xx})pr + I_{xz}(r^2 - p^2)}{I_{yy}}
$$

Lateral inertia-coupled derivatives: $\mathcal L_\square = \dfrac{I_{zz}L_\square + I_{xz}N_\square}{I_c}$, $\;\mathcal N_\square = \dfrac{I_{xz}L_\square + I_{xx}N_\square}{I_c}$

## Aero and static stability

Symbols: $C_D$, $C_L$ drag and lift coefficients; $C_{D_0}$ parasite drag coefficient; $k$ induced drag factor; $AR$ aspect ratio; $e$ Oswald factor; $n$ load factor; $W$ weight; $C_{m_\alpha}$ pitch stiffness; $C_{L_\alpha}$ lift-curve slope; $h$, $h_n$ c.g. and neutral point (fraction of MAC); $SM$ static margin; $\delta_e$ elevator deflection; $\bar q$ dynamic pressure; $S$ wing area; other $C_{\square_\square}$ are stability derivatives (coefficient, then the variable it is differentiated by).

| Quantity | Formula |
|---|---|
| Drag polar | $C_D = C_{D_0} + kC_L^2$, $\;k = 1/(\pi AR\, e)$ |
| Max $L/D$ | $C_L^* = \sqrt{C_{D_0}/k}$, $\;(L/D)_{max} = \tfrac{1}{2\sqrt{kC_{D_0}}}$ |
| Load factor | $n = L/W$; level turn $n = 1/\cos\phi$ |
| Pitch stiffness | $C_{m_\alpha} = C_{L_\alpha}(h - h_n) = -C_{L_\alpha}\,SM$ |
| Trim | $C_{m_0} + C_{m_\alpha}\alpha + C_{m_{\delta_e}}\delta_e = 0$, $\;C_L = W/(\bar q S)$ |
| Static stability signs | $C_{X_u}<0$, $C_{m_\alpha}<0$, $C_{m_q}<0$, $C_{n_\beta}>0$, $C_{l_\beta}<0$, $C_{l_p}<0$, $C_{n_r}<0$ |

## Modes and eigenvalues

Symbols: $\lambda$ eigenvalue with real part $n$ and imaginary part $\omega$; $\omega_n$ natural frequency; $\zeta$ damping ratio; $\omega_d$ damped frequency; $T$ period; $t_{1/2}$ time to half amplitude; $N_{1/2}$ cycles to half; $u_0$ trim speed; $X_u$, $Z_u$, $Z_\alpha$, $M_\alpha$, $M_q$, $M_{\dot\alpha}$ dimensional derivatives; $\lambda_R$, $\tau_R$ roll-mode eigenvalue and time constant; $\mathcal Y_\beta$, $\mathcal L_\square$, $\mathcal N_\square$ inertia-weighted lateral derivatives.

For $\lambda = n \pm i\omega$:

$$
\omega_n = |\lambda|,\quad \zeta = -\frac{n}{\omega_n},\quad \omega_d = \omega_n\sqrt{1-\zeta^2},\quad T = \frac{2\pi}{\omega_d},\quad t_{1/2} = \frac{\ln 2}{|n|},\quad N_{1/2} = \frac{t_{1/2}}{T}
$$

| Approximation | Result |
|---|---|
| Phugoid | $\omega_n^2 \approx -\dfrac{gZ_u}{mu_0}$, $\;2\zeta\omega_n \approx -\dfrac{X_u}{m}$ |
| Lanchester | $\omega_n \approx \sqrt2\,g/u_0$, $\;\zeta \approx \dfrac{1}{\sqrt2}\dfrac{C_D}{C_L}$, $\;T \approx \pi\sqrt2\,u_0/g$ |
| Short period | $\omega_n^2 \approx \dfrac{Z_\alpha M_q}{mu_0 I_{yy}} - \dfrac{M_\alpha}{I_{yy}}$, $\;2\zeta\omega_n \approx -\Big(\dfrac{Z_\alpha}{mu_0} + \dfrac{M_q + M_{\dot\alpha}}{I_{yy}}\Big)$ |
| Roll | $\lambda_R \approx \mathcal L_p$, $\;\tau_R = -1/\mathcal L_p$ |
| Roll + spiral | $\mathcal N_\beta\lambda^2 + (\mathcal L_\beta\mathcal N_p - \mathcal L_p\mathcal N_\beta - g\mathcal L_\beta/u_0)\lambda + \tfrac{g}{u_0}(\mathcal L_\beta\mathcal N_r - \mathcal L_r\mathcal N_\beta) = 0$ |
| Spiral stable if | $\mathcal L_\beta\mathcal N_r - \mathcal L_r\mathcal N_\beta > 0$ |
| Flat Dutch roll | $2\zeta\omega_n \approx -(\mathcal Y_\beta + \mathcal N_r)$, $\;\omega_n^2 \approx \mathcal Y_\beta\mathcal N_r + \mathcal N_\beta$ |

## Transfer functions and response

Symbols: $G(s)$ transfer function; $s$ Laplace variable; $A$, $B$, $C$, $D$ state-space matrices; $I$ identity; $\mathcal L^{-1}$ inverse Laplace transform; $K$ steady-state gain; $M_p$ peak overshoot; $t_s$ settling time; $\tau_w$ washout time constant; $K_r$ yaw damper gain; $K_{ARI}$ interconnect gain; $\delta_a$, $\delta_r$ aileron and rudder; $K_p$, $K_i$, $K_d$ PID gains.

| Quantity | Formula |
|---|---|
| State space → TF | $G(s) = C(sI - A)^{-1}B + D$ |
| Impulse response | $y(t) = \mathcal L^{-1}\{G(s)\}$ |
| Step response | $y(t) = \mathcal L^{-1}\{G(s)/s\}$; final value $\lim_{s\to0}G(s)$ |
| Second-order | $\dfrac{K\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$; $\;M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}}$, $\;t_s \approx 4/(\zeta\omega_n)$ |
| Washout filter | $w_o(s) = \dfrac{\tau_w s}{\tau_w s + 1}$ |
| Yaw damper | $\delta_r = \delta_r^{pilot} - K_r\,w_o(s)\,r$ |
| ARI | $\delta_r = \delta_r^{pilot} + K_{ARI}\delta_a$ (changes $B$, not $A$) |
| PID | $H(s) = K_p + K_i/s + K_d s$ |

## Boeing 747-100 reference numbers (M 0.8, 40 kft)

| Mode | $\lambda$ | Period | $t_{1/2}$ |
|---|---|---|---|
| Short period | $-0.372 \pm 0.888i$ | 7.08 s | 1.86 s |
| Phugoid | $-0.00329 \pm 0.0672i$ | 93.4 s | 211 s |
| Roll | $-0.563$ | — | $\tau = 1.78$ s |
| Spiral | $-0.0073$ | — | 95 s |
| Dutch roll | $-0.033 \pm 0.946i$ | 6.6 s | 21 s |
