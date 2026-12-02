---
status: draft
sources: Handout - Rotations; Handout - Angular Velocity Addition; Etkin & Reid ch. 4; Schmidt ch. 1
---

# Reference frames and Euler angles

Orientation of the body frame B relative to an inertial (flat-earth, ground-fixed) frame I is described by three successive single-axis rotations. The course uses the aerospace **3-2-1 sequence**.

## Frames

| Frame | Axes | Notes |
|---|---|---|
| Inertial I | $I_I, J_I, K_I$ | North-east-down on a flat, non-rotating earth |
| Body B | $I_B$ out the nose, $J_B$ out the right wing, $K_B$ down | Fixed to the airframe, origin at the mass center |
| Stability / wind | $x$ along trim velocity (stability) or along instantaneous velocity (wind) | Used for aero coefficients; see [static stability](04-static-stability-trim.md) |

Body-frame velocity and angular velocity components:

$$
\vec v_{B/I} = u\,I_B + v\,J_B + w\,K_B, \qquad
\vec\omega_{B/I} = p\,I_B + q\,J_B + r\,K_B
$$

## 3-2-1 rotation sequence

```mermaid
flowchart LR
  I["I frame"] -- "ψ about K_I" --> A["A frame"]
  A -- "θ about J_A" --> N["N frame"]
  N -- "φ about I_N" --> B["B frame"]
```

Single-axis transformation matrices ($s_\alpha = \sin\alpha$, $c_\alpha = \cos\alpha$):

$$
T_3(\psi)=\begin{bmatrix} c_\psi & s_\psi & 0\\ -s_\psi & c_\psi & 0\\ 0&0&1\end{bmatrix},\quad
T_2(\theta)=\begin{bmatrix} c_\theta & 0 & -s_\theta\\ 0&1&0\\ s_\theta & 0 & c_\theta\end{bmatrix},\quad
T_1(\phi)=\begin{bmatrix} 1&0&0\\ 0& c_\phi & s_\phi\\ 0& -s_\phi & c_\phi\end{bmatrix}
$$

Chaining them gives the inertial-to-body transformation:

$$
T_{I\to B} = T_1(\phi)\,T_2(\theta)\,T_3(\psi) =
\begin{bmatrix}
c_\theta c_\psi & c_\theta s_\psi & -s_\theta\\
s_\phi s_\theta c_\psi - c_\phi s_\psi & s_\phi s_\theta s_\psi + c_\phi c_\psi & s_\phi c_\theta\\
c_\phi s_\theta c_\psi + s_\phi s_\psi & c_\phi s_\theta s_\psi - s_\phi c_\psi & c_\phi c_\theta
\end{bmatrix}
$$

> [!KEY]
> $T_{I\to B}$ is orthonormal, so $T_{B\to I} = T_{I\to B}^{-1} = T_{I\to B}^{T}$. The body-to-inertial matrix used in the translational kinematics is the transpose.

Angle ranges used to avoid ambiguity: $-\pi \le \psi < \pi$, $-\pi/2 \le \theta \le \pi/2$, $-\pi \le \phi < \pi$.

Other industries use other sequences. A 3-1-3 sequence ($K$, then the new $I$, then the new $K$) is common for spacecraft.

## Angular velocity addition

For frames chained A → B → C:

$$
\vec\omega_{C/A} = \vec\omega_{C/B} + \vec\omega_{B/A}
$$

If two frames are related by successive single-axis rotations, the relative angular velocity is the sum of each rotation rate about its own axis. For the 3-2-1 sequence:

$$
\vec\omega_{B/I} = \dot\phi\, I_N + \dot\theta\, J_A + \dot\psi\, K_I
$$

Writing each unit vector in body components and matching to $p, q, r$ gives the **rotational kinematic equations**:

$$
\begin{Bmatrix}\dot\phi\\ \dot\theta\\ \dot\psi\end{Bmatrix} =
\begin{bmatrix}
1 & s_\phi t_\theta & c_\phi t_\theta\\
0 & c_\phi & -s_\phi\\
0 & s_\phi/c_\theta & c_\phi/c_\theta
\end{bmatrix}
\begin{Bmatrix}p\\ q\\ r\end{Bmatrix}
$$

> [!WARN]
> Euler angle rates are **not** the body rates. $\dot\phi = p$ only when $\theta = 0$ and $q = r = 0$. The matrix is singular at $\theta = \pm 90^\circ$ (gimbal lock), which is why simulations that pass through vertical flight use quaternions.

## Worked check: level turn

Steady level turn: $\theta = 0$, constant $\phi$, $\dot\psi = \Omega$. Inverting the kinematic equation gives $p = -\dot\psi s_\theta = 0$, $q = \dot\psi\, s_\phi c_\theta = \Omega \sin\phi$, $r = \dot\psi\, c_\phi c_\theta = \Omega\cos\phi$. A banked airplane in a level turn has both pitch rate and yaw rate.

The course handout "Example Problem – Euler Angles" (body vector to inertial components) is worked as Problem 1 in [Set 1](../problems/ps1-kinematics-eom.md).
