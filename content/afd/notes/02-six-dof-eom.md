---
status: draft
sources: 6DOF_EOM_Summary handout; Lesson_Aircraft_Linear_Dynamic_Models (class notes); Etkin & Reid ch. 4; Schmidt ch. 1–2
---

# Rigid-body 6-DOF equations of motion

Twelve coupled, nonlinear, first-order ODEs describe a rigid airplane over a flat, non-rotating earth. Every flight simulation and every linear model in this course starts from these.


## Key terms

Degree of freedom (DOF) :: an independent way the body can move. A rigid airplane has six: three translations and three rotations.
Rigid body :: a body that does not bend or flex; distances between its points never change.
State vector :: the list of variables that, with the inputs, fully determines the future motion.
Kinematics :: relations between positions, angles and their rates, with no forces involved.
Dynamics :: relations between forces/moments and accelerations (Newton's and Euler's laws).
Moment of inertia :: resistance to angular acceleration about an axis; $I_{xx}$, $I_{yy}$, $I_{zz}$.
Product of inertia :: $I_{xz}$ etc.; nonzero when mass is distributed unevenly with respect to two axes, which couples rotations.
Inertial coupling :: motion about one axis producing acceleration about another because of products of inertia or rotation.
Control surfaces :: aileron (roll), elevator (pitch), rudder (yaw); throttle sets thrust.

## Assumptions

- Rigid body (no aeroelastic or slosh degrees of freedom)
- Flat, non-rotating earth, so the ground frame is inertial
- Constant mass and inertia over the time scale of interest
- Gravity uniform; forces $X, Y, Z$ (along body $x$, $y$, $z$) and moments $L, M, N$ (rolling, pitching, yawing; about body $x$, $y$, $z$) are body-frame components of all aerodynamic and propulsive loads, taken about the mass center

## State vector

$$
\vec x = [\,x\;\; y\;\; z \;|\; \phi\;\; \theta\;\; \psi \;|\; u\;\; v\;\; w \;|\; p\;\; q\;\; r\,]^T
$$

Where:
+ $x$, $y$, $z$: position of the mass center in the inertial (north, east, down) frame
+ $\phi$, $\theta$, $\psi$: Euler angles (bank, pitch attitude, heading)
+ $u$, $v$, $w$: body-axis velocity components
+ $p$, $q$, $r$: body-axis angular rates

Position, orientation, body velocity, body angular velocity. Controls enter through $X, Y, Z, L, M, N$:

| Control | Symbol | Primary effect |
|---|---|---|
| Aileron | $\delta_a$ | rolling moment $L$ |
| Elevator | $\delta_e$ | pitching moment $M$ |
| Rudder | $\delta_r$ | yawing moment $N$ |
| Throttle | $\delta_T$ | $+X$ force |

## The four equation groups

**Translational kinematics** (body velocity to inertial position rate, uses $T_{B\to I} = T_{I\to B}^T$):

$$
\begin{Bmatrix}\dot x\\ \dot y\\ \dot z\end{Bmatrix} =
\begin{bmatrix}
c_\theta c_\psi & s_\phi s_\theta c_\psi - c_\phi s_\psi & c_\phi s_\theta c_\psi + s_\phi s_\psi\\
c_\theta s_\psi & s_\phi s_\theta s_\psi + c_\phi c_\psi & c_\phi s_\theta s_\psi - s_\phi c_\psi\\
-s_\theta & s_\phi c_\theta & c_\phi c_\theta
\end{bmatrix}
\begin{Bmatrix}u\\ v\\ w\end{Bmatrix}
$$

**Rotational kinematics** (see [Euler angles](01-frames-euler-angles.md)):

$$
\begin{Bmatrix}\dot\phi\\ \dot\theta\\ \dot\psi\end{Bmatrix} =
\begin{bmatrix}
1 & s_\phi t_\theta & c_\phi t_\theta\\
0 & c_\phi & -s_\phi\\
0 & s_\phi/c_\theta & c_\phi/c_\theta
\end{bmatrix}
\begin{Bmatrix}p\\ q\\ r\end{Bmatrix}
$$

**Translational dynamics** (Newton's second law in a rotating frame, gravity written out):

$$
\begin{Bmatrix}\dot u\\ \dot v\\ \dot w\end{Bmatrix} =
\frac{1}{m}\begin{Bmatrix}X\\ Y\\ Z\end{Bmatrix}
+ \begin{Bmatrix} rv - qw\\ pw - ru\\ qu - pv\end{Bmatrix}
+ \begin{Bmatrix} -g s_\theta\\ g c_\theta s_\phi\\ g c_\theta c_\phi\end{Bmatrix}
$$

Where:
+ $m$: airplane mass (kg or slug)
+ $X$, $Y$, $Z$: aerodynamic plus propulsive force components in body axes (N or lb)
+ $g$: gravitational acceleration
+ $rv - qw$, etc.: terms from writing Newton's law in a rotating frame

The 6DOF summary handout writes the same thing as $\dot{\vec v} = \vec F/m - \tilde\omega\,\vec v$ with gravity folded into $X, Y, Z$; $\tilde\omega$ is the skew-symmetric (cross-product) matrix of $(p, q, r)$, so $\tilde\omega\vec v = \vec\omega\times\vec v$.

**Rotational dynamics** (Euler's equations about the mass center):

$$
\begin{Bmatrix}\dot p\\ \dot q\\ \dot r\end{Bmatrix} =
[I_B]^{-1}\left(
\begin{Bmatrix}L\\ M\\ N\end{Bmatrix} -
\begin{bmatrix}0 & -r & q\\ r & 0 & -p\\ -q & p & 0\end{bmatrix}
[I_B]\begin{Bmatrix}p\\ q\\ r\end{Bmatrix}\right)
$$

Where:
+ $[I_B]$: inertia matrix about the mass center in body axes (kg·m² or slug·ft²)
+ $L$, $M$, $N$: rolling, pitching and yawing moments about the mass center (N·m or ft·lb)

## Inertia matrix for a symmetric airplane

Left-right symmetry about the $x$-$z$ plane gives $I_{xy} = I_{yz} = 0$:

$$
[I_B] = \begin{bmatrix} I_{xx} & 0 & -I_{xz}\\ 0 & I_{yy} & 0\\ -I_{xz} & 0 & I_{zz}\end{bmatrix},
\qquad
[I_B]^{-1} = \frac{1}{I_c}\begin{bmatrix} I_{zz} & 0 & I_{xz}\\ 0 & I_c/I_{yy} & 0\\ I_{xz} & 0 & I_{xx}\end{bmatrix},
\qquad I_c = I_{xx}I_{zz} - I_{xz}^2
$$

Where:
+ $I_{xx}$, $I_{yy}$, $I_{zz}$: moments of inertia about body $x$, $y$, $z$
+ $I_{xz}$: product of inertia, $\int xz\,dm$
+ $I_c$: shorthand determinant term

Expanding the roll and yaw rows:

$$
\dot p = \frac{I_{zz}}{I_c}L + \frac{I_{xz}}{I_c}N + (\cdots)\,qr + (\cdots)\,pq,
\qquad
\dot r = \frac{I_{xz}}{I_c}L + \frac{I_{xx}}{I_c}N + (\cdots)
$$

> [!KEY]
> Because $I_{xz} \ne 0$, a pure rolling moment also produces yaw acceleration and vice versa. This inertial coupling is why the lateral linear model contains the combinations $\tfrac{I_{zz}L_\square + I_{xz}N_\square}{I_c}$ and $\tfrac{I_{xz}L_\square + I_{xx}N_\square}{I_c}$, where $\square$ stands for any state or control variable ($L_\square = \partial L/\partial\square$).

[TODO: copy the exact $I_A$, $I_B$ cross-coupling coefficients for $\dot p$ and $\dot r$ from the class notes page with "Define $I_A$, $I_B$"]

## Structure of the problem

```mermaid
flowchart LR
  U["controls δe δa δr δT"] --> F["aero + propulsive model<br/>X Y Z L M N"]
  F --> D["dynamics<br/>u v w p q r"]
  D --> K["kinematics<br/>x y z φ θ ψ"]
  K -- "φ θ enter gravity terms" --> D
  D -- "α β q̄ rates" --> F
```

- 12 equations, no closed-form solution; integrate numerically for simulation.
- With no wind and an atmosphere that does not vary with position, $x, y, z$ do not feed back into the dynamics, and $\psi$ has no effect either (the airplane flies the same on any heading). That drops the model to 8 states before linearizing: see [linearization](05-linearization.md).

## Mass properties

The mass center and inertia change whenever equipment is added. For a point mass $m_p$ at position $\vec r_p$ from a datum (fixed reference point), the new mass center is the mass-weighted average, and the inertia about the datum adds $m_p(\,|\vec r_p|^2 \mathbf 1 - \vec r_p \vec r_p^{\,T})$ (parallel-axis form for a point mass; $\mathbf 1$ = 3×3 identity matrix). The Cessna 172 modification example in the handouts applies this.

[TODO: work the "Mass Center and Moment of Inertia" handout example once the inertia matrix values are re-read from the docx (they did not extract cleanly)]
