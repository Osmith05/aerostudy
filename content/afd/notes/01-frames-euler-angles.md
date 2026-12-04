---
status: draft
sources: Handout - Rotations; Handout - Angular Velocity Addition; Etkin & Reid ch. 4; Schmidt ch. 1
---

# Reference frames and Euler angles

Orientation of the body frame B relative to an inertial (flat-earth, ground-fixed) frame I is described by three successive single-axis rotations. The course uses the aerospace **3-2-1 sequence**.


## Key terms

Reference frame :: a set of three perpendicular axes (unit vectors) attached to something, used to describe positions and directions.
Inertial frame :: a frame that does not accelerate or rotate, where Newton's laws hold as written. Here: axes fixed to a flat, non-rotating earth.
Body frame :: axes fixed to the airplane: $x$ out the nose, $y$ out the right wing, $z$ down through the belly.
NED :: north-east-down, the usual orientation of the inertial axes.
Mass center :: the point where the airplane's mass can be treated as concentrated (center of gravity in uniform gravity).
Euler angles :: three angles applied as successive rotations that describe the airplane's orientation: heading $\psi$, pitch attitude $\theta$, bank $\phi$.
3-2-1 sequence :: rotate about axis 3 ($z$) by $\psi$, then the new axis 2 ($y$) by $\theta$, then the new axis 1 ($x$) by $\phi$.
Transformation matrix :: a 3×3 matrix that converts a vector's components from one frame to another.
Orthonormal matrix :: a matrix whose columns are perpendicular unit vectors; its inverse equals its transpose.
Angular velocity :: $\vec\omega$, the rate and axis of rotation of one frame relative to another.
Body rates :: $p$, $q$, $r$, the components of the airplane's angular velocity along the body $x$, $y$, $z$ axes (roll, pitch, yaw rate).
Gimbal lock :: the singularity of Euler angles at $\theta = \pm90°$, where heading and bank can no longer be told apart.
Quaternion :: a four-parameter description of orientation with no singularity.

## Frames

| Frame | Axes | Notes |
|---|---|---|
| Inertial I | unit vectors $I_I, J_I, K_I$ | North-east-down on a flat, non-rotating earth |
| Body B | $I_B$ out the nose, $J_B$ out the right wing, $K_B$ down | Fixed to the airframe, origin at the mass center |
| Stability / wind | $x$ along trim velocity (stability) or along instantaneous velocity (wind) | Used for aero coefficients; see [static stability](04-static-stability-trim.md) |

Body-frame velocity and angular velocity components:

$$
\vec v_{B/I} = u\,I_B + v\,J_B + w\,K_B, \qquad
\vec\omega_{B/I} = p\,I_B + q\,J_B + r\,K_B
$$

Where:
+ $\vec v_{B/I}$: velocity of the airplane's mass center relative to the inertial frame (m/s or ft/s)
+ $u$, $v$, $w$: its components along body $x$ (forward), $y$ (right), $z$ (down)
+ $\vec\omega_{B/I}$: angular velocity of the body frame relative to the inertial frame (rad/s)
+ $p$, $q$, $r$: roll, pitch and yaw rates (components along body $x$, $y$, $z$)

## 3-2-1 rotation sequence

Angles: $\psi$ = heading (yaw) angle, $\theta$ = pitch attitude, $\phi$ = bank (roll) angle. A and N are the two intermediate frames after the first and second rotations.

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

Where:
+ $T_3$, $T_2$, $T_1$: transformation matrices for a rotation about axis 3 ($z$), 2 ($y$) and 1 ($x$)
+ $\psi$, $\theta$, $\phi$: the rotation angles

Chaining them gives the inertial-to-body transformation:

$$
T_{I\to B} = T_1(\phi)\,T_2(\theta)\,T_3(\psi) =
\begin{bmatrix}
c_\theta c_\psi & c_\theta s_\psi & -s_\theta\\
s_\phi s_\theta c_\psi - c_\phi s_\psi & s_\phi s_\theta s_\psi + c_\phi c_\psi & s_\phi c_\theta\\
c_\phi s_\theta c_\psi + s_\phi s_\psi & c_\phi s_\theta s_\psi - s_\phi c_\psi & c_\phi c_\theta
\end{bmatrix}
$$

Where:
+ $T_{I\to B}$: matrix that converts inertial components of a vector into body components

> [!KEY]
> $T_{I\to B}$ is orthonormal, so $T_{B\to I} = T_{I\to B}^{-1} = T_{I\to B}^{T}$. The body-to-inertial matrix used in the translational kinematics is the transpose.

Angle ranges used to avoid ambiguity: $-\pi \le \psi < \pi$, $-\pi/2 \le \theta \le \pi/2$, $-\pi \le \phi < \pi$.

Other industries use other sequences. A 3-1-3 sequence ($K$, then the new $I$, then the new $K$) is common for spacecraft.

## Angular velocity addition

For frames chained A → B → C:

$$
\vec\omega_{C/A} = \vec\omega_{C/B} + \vec\omega_{B/A}
$$

Where:
+ $\vec\omega_{C/A}$: angular velocity of frame C relative to frame A

If two frames are related by successive single-axis rotations, the relative angular velocity is the sum of each rotation rate about its own axis. For the 3-2-1 sequence:

$$
\vec\omega_{B/I} = \dot\phi\, I_N + \dot\theta\, J_A + \dot\psi\, K_I
$$

Where:
+ $\dot\phi$, $\dot\theta$, $\dot\psi$: Euler angle rates (rad/s)
+ $I_N$, $J_A$, $K_I$: the axes each rotation is about

Writing each unit vector in body components and matching to $p, q, r$ gives the **rotational kinematic equations** ($t_\theta = \tan\theta$):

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

Steady level turn: $\theta = 0$, constant $\phi$, $\dot\psi = \Omega$ ($\Omega$ = turn rate, rad/s). Inverting the kinematic equation gives $p = -\dot\psi s_\theta = 0$, $q = \dot\psi\, s_\phi c_\theta = \Omega \sin\phi$, $r = \dot\psi\, c_\phi c_\theta = \Omega\cos\phi$. A banked airplane in a level turn has both pitch rate and yaw rate.

The course handout "Example Problem – Euler Angles" (body vector to inertial components) is worked as Problem 1 in [Set 1](../problems/ps1-kinematics-eom.md).
