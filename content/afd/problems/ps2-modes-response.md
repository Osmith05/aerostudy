# Set 2: modes and response

Practice problems built on the course handouts and class-note examples. Solutions are hidden. Symbols follow the topic notes; any symbol not named in a problem is defined in [Glossary and symbols](../glossary.md).

## 1. 747 mode characteristics

The 747 handout gives longitudinal eigenvalues $\lambda_{1,2} = -0.003289 \pm 0.06723i$ and $\lambda_{3,4} = -0.3719 \pm 0.8875i$. Identify each mode and find $\omega_n$, $\zeta$, period, $t_{1/2}$ and $N_{1/2}$.

<details>
<summary>Solution</summary>

| | Phugoid ($\lambda_{1,2}$) | Short period ($\lambda_{3,4}$) |
|---|---|---|
| $\omega_n = \vert{}\lambda\vert{}$ | 0.0673 rad/s | 0.962 rad/s |
| $\zeta = -n/\omega_n$ | 0.049 | 0.386 |
| $T = 2\pi/\omega$ | 93.5 s | 7.08 s |
| $t_{1/2} = 0.693/\vert{}n\vert{}$ | 211 s | 1.86 s |
| $N_{1/2}$ | 2.25 | 0.26 |

Low frequency and light damping identify the phugoid; high frequency and heavy damping identify the short period.

</details>

## 2. Phugoid approximation accuracy

From the 747 handout matrix, $X_u/m = -0.006868$ s⁻¹ and $Z_u/m = -0.09055$ s⁻¹ (the $\dot w$ row), $u_0 = 774$ ft/s. Estimate phugoid $\omega_n$ and $\zeta$ with the two-state approximation, then with Lanchester's formula. Compare with Problem 1.

<details>
<summary>Solution</summary>

$$
\omega_n^2 = -\frac{g Z_u}{m u_0} = -\frac{32.2(-0.09055)}{774} = 0.003767 \Rightarrow \omega_n = 0.0614\text{ rad/s}
$$

$$
\zeta = \frac{-X_u/m}{2\omega_n} = \frac{0.006868}{2(0.0614)} = 0.056
$$

Lanchester: $\omega_n = \sqrt2\,(32.2)/774 = 0.0588$ rad/s.

Errors against the full model (0.0673 rad/s, $\zeta = 0.049$): two-state frequency 9% low, Lanchester 13% low, damping 14% high. Good enough to estimate the period, not to design to.

</details>

## 3. Eigenvectors (class example)

For $\dot{\vec x} = \begin{bmatrix}0 & 1\\ 3 & 1\end{bmatrix}\vec x$, find eigenvalues and normalized eigenvectors, and write the general solution. Which state responds more?

<details>
<summary>Solution</summary>

$\det(sI - A) = s^2 - s - 3 = 0 \Rightarrow s_1 = -1.303$, $s_2 = 2.303$.

First row of $(A - sI)\vec X = 0$: $-s\,a + b = 0 \Rightarrow b = s\,a$.

- $s_1$: $b = -1.303a$, normalized $\vec X_1 = \{0.609,\; -0.793\}$ (or its negative).
- $s_2$: $b = 2.303a$, normalized $\vec X_2 = \{0.398,\; 0.917\}$.

$$
\vec x(t) = a_1\vec X_1 e^{-1.303t} + a_2\vec X_2 e^{2.303t}
$$

State 2 has the larger share in both modes. The second mode grows, so the system is unstable for almost every initial condition.

</details>

## 4. Transfer function and step response

$\dot x = \begin{bmatrix}0 & 1\\ -3 & -2\end{bmatrix}x + \begin{bmatrix}1\\ 2\end{bmatrix}u$, $y = [1\;\;0]x$. Find $G(s)$, its poles, $\omega_n$, $\zeta$ and the steady-state step response.

<details>
<summary>Solution</summary>

$$
G(s) = [1\;\;0]\frac{1}{s^2 + 2s + 3}\begin{bmatrix}s+2 & 1\\ -3 & s\end{bmatrix}\begin{bmatrix}1\\2\end{bmatrix} = \frac{s + 4}{s^2 + 2s + 3}
$$

Poles $s = -1 \pm 1.414i$; $\omega_n = \sqrt3 = 1.732$ rad/s, $\zeta = 1/\sqrt3 = 0.577$.

Final value of a unit step: $\lim_{s\to0}G(s) = 4/3$.

</details>

## 5. Yaw damper effect on Dutch roll

An airplane has $\mathcal Y_\beta = -0.1$ s⁻¹, $\mathcal N_r = -0.3$ s⁻¹, $\mathcal N_\beta = 1.2$ s⁻². Use the flat Dutch roll approximation to find $\omega_n$ and $\zeta$. A yaw damper changes the effective $\mathcal N_r$ to $-0.8$ s⁻¹. What are the new values?

<details>
<summary>Solution</summary>

Open loop: $\omega_n^2 = (-0.1)(-0.3) + 1.2 = 1.23 \Rightarrow \omega_n = 1.109$ rad/s; $2\zeta\omega_n = 0.4 \Rightarrow \zeta = 0.180$.

With the damper: $\omega_n^2 = 0.08 + 1.2 = 1.28 \Rightarrow \omega_n = 1.131$ rad/s; $2\zeta\omega_n = 0.9 \Rightarrow \zeta = 0.398$.

Damping more than doubles while frequency barely moves, because $\mathcal N_r$ enters the frequency only through the small product $\mathcal Y_\beta\mathcal N_r$. Remember the flat approximation overestimates damping.

</details>

## 6. Washout filter

A yaw damper uses $w_o(s) = \frac{4s}{4s + 1}$. Find the filter gain and phase at the 747 Dutch roll frequency (0.946 rad/s) and in a steady turn.

<details>
<summary>Solution</summary>

At $\omega = 0.946$: $|w_o(i\omega)| = \frac{3.784}{\sqrt{1 + 3.784^2}} = 0.967$, phase $= 90^\circ - \tan^{-1}(3.784) = 14.8^\circ$ lead. Dutch roll yaw rate passes almost unchanged.

Steady turn ($\omega \to 0$): gain $\to 0$, so the damper does not fight the turn.

</details>

## 7. Reading stability from a characteristic polynomial

The DC-8 roll-controller example has open-loop lateral denominator $\Delta(s) = s^4 + 28.3s^3 + 33.3s^2 + 51.7s - 3.5$. Without solving, which mode is unstable and why?

<details>
<summary>Solution</summary>

All coefficients of a stable polynomial must be positive. The constant term is negative, which forces an odd number of positive real roots. The constant term equals the product of the roots; the slow real root is the spiral, so the spiral mode is unstable (computed root ≈ +0.056 s⁻¹, doubling time ≈ 12 s). The large real root near −27 is the roll mode.

[TODO: confirm the roll root once the DC-8 matrix entry flagged on the AFCS page is checked]

</details>
