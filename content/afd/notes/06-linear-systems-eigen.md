---
status: draft
sources: Linear_Systems_Analysis_2 (class notes); Longitudinal Modes Boeing 747 handout; Etkin & Reid ch. 6
---

# Linear systems: eigenvalues and eigenvectors

For $\dot{\vec x} = A\vec x$, the free response is a sum of modes:

$$
\vec x(t) = \sum_{i=1}^{N} a_i\,\vec X_i\,e^{s_i t}, \qquad s_i\vec X_i = A\vec X_i
$$

- $s_i$ (eigenvalue) sets the **time behavior** of mode $i$: decay or growth rate, and frequency.
- $\vec X_i$ (eigenvector) sets **which states participate** and their relative size and phase.
- $a_i$ are fixed by the initial condition $\vec x(0)$.

## Eigenvalues → stability and response

| Eigenvalue | Response | Stable? |
|---|---|---|
| real, $s < 0$ | exponential decay | yes |
| real, $s > 0$ | exponential growth (divergence) | no |
| complex pair, $\mathrm{Re}(s) < 0$ | decaying oscillation | yes |
| complex pair, $\mathrm{Re}(s) > 0$ | growing oscillation | no |
| $s = 0$ | neutral (constant) | neutrally stable |

For a complex pair $s = n \pm i\omega$ (Etkin notation) or $\lambda = -\zeta\omega_n \pm i\,\omega_n\sqrt{1-\zeta^2}$:

$$
\omega_n = \sqrt{n^2 + \omega^2} = |s|, \qquad
\zeta = -\frac{n}{\omega_n}, \qquad
\omega_d = \omega_n\sqrt{1-\zeta^2}
$$

$$
T = \frac{2\pi}{\omega_d}, \qquad
t_{1/2} = \frac{\ln 2}{|n|} = \frac{0.693}{|n|}, \qquad
N_{1/2} = \frac{t_{1/2}}{T}
$$

For an unstable mode use time to double, $t_2 = 0.693/n$. For a real root $s = -1/\tau$, the time constant is $\tau$.

## Eigenvectors

Only **relative** magnitudes are determined: $(A - sI)\vec X = 0$ has a one-parameter family of solutions. Normalize ($\|\vec X\| = 1$ is common) or reference everything to one state (the 747 handout uses $\delta\theta$ with 0° phase).

Each element carries the units of its state, so comparing magnitudes across states with different units needs care.

### Worked example from class

$$
\dot{\vec x} = \begin{bmatrix}0 & 1\\ 3 & 1\end{bmatrix}\vec x
$$

Characteristic equation $s^2 - s - 3 = 0$ gives $s_1 = -1.303$, $s_2 = 2.303$.

For $s_1$: first row of $(A - s_1 I)\vec X = 0$ gives $b = -1.303\,a$. Normalizing, $\vec X_1 = \{-0.61,\; 0.79\}^T$. Likewise $\vec X_2 = \{-0.40,\; 0.92\}^T$ (sign of the whole vector is arbitrary).

$$
\vec x(t) = a_1\begin{Bmatrix}-0.61\\ 0.79\end{Bmatrix}e^{-1.303t} + a_2\begin{Bmatrix}-0.40\\ 0.92\end{Bmatrix}e^{2.303t}
$$

State 2 is affected more than state 1 by both modes; the second mode is unstable.

[TODO: class notes write $\vec X_2 = \{-0.40, 0.92\}$; normalizing $b = 2.303a$ gives $\{0.40, 0.92\}$ — check the sign convention used]

## Reading mode shapes (phasor view)

For a complex eigenvector, each element is a phasor: magnitude = relative amplitude, angle = phase relative to the reference state. From the 747 handout:

| State | Phugoid mag | Phugoid phase | Short period mag | Short period phase |
|---|---|---|---|---|
| $\delta u$ | 0.5269 | 92.4° | 0.0197 | 57.4° |
| $\delta\alpha$ * | 0.0031 | 82.8° | 0.7336 | 19.2° |
| $\delta q$ | 0.0010 | 92.8° | 0.0115 | 112.7° |
| $\delta\theta$ | 0.8499 | 0° | 0.6792 | 0° |

\* second state of the handout matrix; see the warning on the [linearization page](05-linearization.md).

- Phugoid: large $u$ and $\theta$, tiny $\alpha$; $u$ leads $\theta$ by about 90°.
- Short period: large $\alpha$ and $\theta$, nearly in phase; small $u$.

## MATLAB

```matlab
[V, D] = eig(A);          % columns of V are eigenvectors, diag(D) eigenvalues
lambda = diag(D);
wn   = abs(lambda);
zeta = -real(lambda)./wn;
T    = 2*pi./abs(imag(lambda));
thalf = log(2)./abs(real(lambda));
```

`damp(A)` prints $\omega_n$ and $\zeta$ directly (Control System Toolbox).
