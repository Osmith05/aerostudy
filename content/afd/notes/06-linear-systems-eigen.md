---
status: draft
sources: Linear_Systems_Analysis_2 (class notes); Longitudinal Modes Boeing 747 handout; Etkin & Reid ch. 6
---

# Linear systems: eigenvalues and eigenvectors

For $\dot{\vec x} = A\vec x$, the free response is a sum of modes:

$$
\vec x(t) = \sum_{i=1}^{N} a_i\,\vec X_i\,e^{s_i t}, \qquad s_i\vec X_i = A\vec X_i
$$

Where:
+ $\vec x(t)$: state vector at time $t$
+ $N$: number of states (and modes)
+ $s_i$: $i$-th eigenvalue of $A$ (1/s)
+ $\vec X_i$: $i$-th eigenvector
+ $a_i$: scalar weights set by the initial condition

- $s_i$ (eigenvalue) sets the **time behavior** of mode $i$: decay or growth rate, and frequency.
- $\vec X_i$ (eigenvector) sets **which states participate** and their relative size and phase.
- $a_i$ are fixed by the initial condition $\vec x(0)$.


## Key terms

Eigenvalue :: a number $s$ for which $A\vec X = s\vec X$ has a nonzero solution; each one gives the time behavior of one mode.
Eigenvector :: the vector $\vec X$ belonging to an eigenvalue; gives the relative size and phase of each state in that mode.
Mode :: one of the independent patterns of free motion of a linear system.
Characteristic equation :: $\det(sI - A) = 0$; its roots are the eigenvalues.
Pole :: another name for an eigenvalue of $A$ (a root of the transfer-function denominator).
Natural frequency :: $\omega_n$, the distance of a complex pole from the origin; the oscillation frequency with no damping.
Damping ratio :: $\zeta$, measure of how fast oscillation dies out; 0 = no damping, 1 = critically damped.
Damped frequency :: $\omega_d$, the frequency actually seen in the oscillation.
Period :: $T$, time for one full cycle.
Time to half (double) :: time for the amplitude of a stable (unstable) mode to fall to half (grow to double).
Time constant :: $\tau$, for a real pole $s = -1/\tau$, the time to decay to 37% ($e^{-1}$) of the initial value.
Phasor :: a complex number whose magnitude is an amplitude and whose angle is a phase.
Mode shape :: the eigenvector, read as phasors: which states move, how much and with what phase.

## Eigenvalues → stability and response

| Eigenvalue | Response | Stable? |
|---|---|---|
| real, $s < 0$ | exponential decay | yes |
| real, $s > 0$ | exponential growth (divergence) | no |
| complex pair, $\mathrm{Re}(s) < 0$ | decaying oscillation | yes |
| complex pair, $\mathrm{Re}(s) > 0$ | growing oscillation | no |
| $s = 0$ | neutral (constant) | neutrally stable |

For a complex pair $s = n \pm i\omega$ (Etkin notation: $n$ = real part, $\omega$ = imaginary part, $i = \sqrt{-1}$) or $\lambda = -\zeta\omega_n \pm i\,\omega_n\sqrt{1-\zeta^2}$:

$$
\omega_n = \sqrt{n^2 + \omega^2} = |s|, \qquad
\zeta = -\frac{n}{\omega_n}, \qquad
\omega_d = \omega_n\sqrt{1-\zeta^2}
$$

Where:
+ $\omega_n$: undamped natural frequency (rad/s)
+ $\zeta$: damping ratio
+ $\omega_d$: damped natural frequency (rad/s)

$$
T = \frac{2\pi}{\omega_d}, \qquad
t_{1/2} = \frac{\ln 2}{|n|} = \frac{0.693}{|n|}, \qquad
N_{1/2} = \frac{t_{1/2}}{T}
$$

Where:
+ $T$: period of the oscillation (s)
+ $t_{1/2}$: time to half amplitude (s)
+ $N_{1/2}$: number of cycles to half amplitude

For an unstable mode use time to double, $t_2 = 0.693/n$. For a real root $s = -1/\tau$, the time constant is $\tau$.

## Eigenvectors

Only **relative** magnitudes are determined: $(A - sI)\vec X = 0$ ($I$ = identity matrix) has a one-parameter family of solutions. Normalize ($\|\vec X\| = 1$ is common) or reference everything to one state (the 747 handout uses $\delta\theta$ with 0° phase).

Each element carries the units of its state, so comparing magnitudes across states with different units needs care.

### Worked example from class

$$
\dot{\vec x} = \begin{bmatrix}0 & 1\\ 3 & 1\end{bmatrix}\vec x
$$

Characteristic equation $\det(sI - A) = s^2 - s - 3 = 0$ gives $s_1 = -1.303$, $s_2 = 2.303$.

For $s_1$: write $\vec X_1 = \{a, b\}^T$; the first row of $(A - s_1 I)\vec X = 0$ gives $b = -1.303\,a$. Normalizing, $\vec X_1 = \{-0.61,\; 0.79\}^T$. Likewise $\vec X_2 = \{-0.40,\; 0.92\}^T$ (sign of the whole vector is arbitrary).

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

Code variables: `wn` = $\omega_n$, `zeta` = $\zeta$, `T` = period, `thalf` = $t_{1/2}$.

```matlab
[V, D] = eig(A);          % columns of V are eigenvectors, diag(D) eigenvalues
lambda = diag(D);
wn   = abs(lambda);
zeta = -real(lambda)./wn;
T    = 2*pi./abs(imag(lambda));
thalf = log(2)./abs(real(lambda));
```

`damp(A)` prints $\omega_n$ and $\zeta$ directly (Control System Toolbox).
