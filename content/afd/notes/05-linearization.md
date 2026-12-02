---
status: draft
sources: Five Steps for Linearizing a Nonlinear ODE; Lesson_Aircraft_Linear_Dynamic_Models; Linear_Systems_Analysis_2; Lesson_alpha_dot_perturbations; Etkin & Reid ch. 4–5
---

# Linearization and stability derivatives

Goal: turn the nonlinear 6-DOF equations into $\delta\dot{\vec x} = A\,\delta\vec x + B\,\delta\vec u$ about a trim point, so eigenvalue analysis and transfer functions apply. Eigenvalue analysis has no general equivalent for nonlinear systems.

## Five steps for linearizing an ODE

Given $\dot x_i = f_i(x_1, \dots, x_n)$ and a reference point $\bar x$:

1. Compute $\partial f_1/\partial x_j$ for every state.
2. Evaluate each partial at the trim point $\bar x$.
3. Multiply each partial by its perturbation state $\delta x_j$.
4. Sum: $\delta\dot x_1 = \sum_j \left.\tfrac{\partial f_1}{\partial x_j}\right|_{\bar x}\delta x_j$.
5. Repeat for every equation.

This is the first-order Taylor expansion; the trim terms cancel because $\dot{\bar x} = f(\bar x, \bar u)$ holds at trim.

## Assumptions used for the aircraft model

1. Atmosphere independent of position → drop the translational kinematics ($x, y, z$).
2. Zero wind → heading $\psi$ has no effect → drop $\dot\psi$. That leaves 8 states.
3. Trim angular rates $p_0, q_0, r_0$ small enough that products with perturbations vanish ($p_0\,\delta v \approx 0$, etc.).
4. Symmetric airplane: $I_{xy} = I_{yz} = 0$.
5. Rigid body.

Trim and perturbation vectors:

$$
\bar x = [\phi_0\; \theta_0\; u_0\; v_0\; w_0\; p_0\; q_0\; r_0]^T,\quad
\bar u = [\delta_{e_0}\; \delta_{a_0}\; \delta_{r_0}\; \delta_{T_0}]^T
$$

## Example: linearizing $\dot\phi$

$$
\dot\phi = p + \tan\theta\,\sin\phi\; q + \tan\theta\cos\phi\; r
$$

Partial derivatives at trim, multiplied by perturbations, with products of small trim rates and perturbations dropped:

$$
\boxed{\delta\dot\phi = \delta p + \tan\theta_0\sin\phi_0\,\delta q + \tan\theta_0\cos\phi_0\,\delta r}
$$

Likewise $\delta\dot\theta = \cos\phi_0\,\delta q - \sin\phi_0\,\delta r$.

The $\dot u$ equation keeps the aerodynamic force perturbation:

$$
\delta\dot u = v_0\,\delta r - w_0\,\delta q - g\cos\theta_0\,\delta\theta
+ \frac{1}{m}\left.\frac{\partial X}{\partial \vec x}\right|_0\delta\vec x
+ \frac{1}{m}\left.\frac{\partial X}{\partial \vec u}\right|_0\delta\vec u
$$

## Stability and control derivatives

The force and moment partials are expanded state by state. Derivatives that are negligible for a conventional airplane (for example $\partial X/\partial\phi$, $\partial X/\partial\theta$) are dropped:

$$
\left.\frac{\partial X}{\partial\vec x}\right|_0\delta\vec x = X_u\delta u + X_v\delta v + X_w\delta w + X_p\delta p + X_q\delta q + X_r\delta r,
\qquad X_u \equiv \left.\frac{\partial X}{\partial u}\right|_0
$$

and similarly for $Y, Z, L, M, N$ and for controls ($X_{\delta_e}, L_{\delta_a}, N_{\delta_r}, \ldots$).

> [!KEY]
> A set of derivative values describes the airplane **only near the chosen operating point**. Values change a lot between flight regimes (Mach, altitude, configuration, c.g.).

Ways to obtain them: analytical (a few, e.g. $\partial N/\partial\phi = 0$), nonlinear simulation, wind tunnel, flight test parameter estimation (see [FTE: parameter estimation](#/c/fte/fq-overview)).

## The $\dot\alpha$ derivatives

The pressure field on the tail lags changes in wing downwash, so moments depend on $\dot\alpha$ as well as $\alpha$. $X_{\dot\alpha}$ and $Z_{\dot\alpha}$ are usually negligible; $M_{\dot\alpha}$ is not. Using

$$
\delta\dot\alpha = \frac{\delta\dot w}{u_0}
$$

and substituting the $\delta\dot w$ equation into $\delta\dot q = \frac{1}{I_{yy}}(M_u\delta u + M_\alpha\delta\alpha + M_q\delta q + M_{\dot\alpha}\delta\dot\alpha + \dots)$ gives modified pitch-row entries:

$$
\delta\dot q = \frac{1}{I_{yy}}\Big[\Big(M_u + \tfrac{M_{\dot\alpha}Z_u}{m u_0}\Big)\delta u
+ \Big(M_\alpha + \tfrac{M_{\dot\alpha}Z_\alpha}{m u_0}\Big)\delta\alpha
+ \Big(M_q + \tfrac{M_{\dot\alpha}(Z_q + m u_0)}{m u_0}\Big)\delta q
+ \Big(M_{\delta_e} + \tfrac{M_{\dot\alpha}Z_{\delta_e}}{m u_0}\Big)\delta_e + \dots\Big]
$$

## Decoupling into longitudinal and lateral models

With wings level and zero sideslip at trim ($\phi_0 = 0$, $v_0 = 0$), the longitudinal states and controls decouple from the lateral ones. Replace $\delta w$, $\delta v$ by $\delta\alpha = \delta w/u_0$ and $\delta\beta = \delta v/u_0$.

**Longitudinal**, $\delta\vec x = [\delta u\;\delta\alpha\;\delta q\;\delta\theta]^T$, $\delta\vec u = [\delta_e\;\delta_T]^T$:

$$
A_{long} = \begin{bmatrix}
\frac{X_u}{m} & \frac{X_\alpha}{m} & \frac{X_q}{m} - w_0 & -g c_{\theta_0}\\[2pt]
\frac{Z_u}{u_0 m} & \frac{Z_\alpha}{u_0 m} & \frac{Z_q}{u_0 m} + 1 & -\frac{g s_{\theta_0}}{u_0}\\[2pt]
\frac{M_u}{I_{yy}} + \frac{M_{\dot\alpha}Z_u}{m u_0 I_{yy}} & \frac{M_\alpha}{I_{yy}} + \frac{M_{\dot\alpha}Z_\alpha}{m u_0 I_{yy}} & \frac{M_q}{I_{yy}} + \frac{M_{\dot\alpha}(Z_q + m u_0)}{m u_0 I_{yy}} & 0\\[2pt]
0 & 0 & 1 & 0
\end{bmatrix}
$$

**Lateral**, $\delta\vec x = [\delta\beta\;\delta p\;\delta\phi\;\delta r]^T$, $\delta\vec u = [\delta_a\;\delta_r]^T$:

$$
A_{lat} = \begin{bmatrix}
\frac{Y_\beta}{u_0 m} & \frac{Y_p}{u_0 m} + \frac{w_0}{u_0} & \frac{g c_{\theta_0}}{u_0} & \frac{Y_r}{u_0 m} - 1\\[2pt]
\frac{I_{zz}L_\beta + I_{xz}N_\beta}{I_c} & \frac{I_{zz}L_p + I_{xz}N_p}{I_c} & 0 & \frac{I_{zz}L_r + I_{xz}N_r}{I_c}\\[2pt]
0 & 1 & 0 & \tan\theta_0\\[2pt]
\frac{I_{xz}L_\beta + I_{xx}N_\beta}{I_c} & \frac{I_{xz}L_p + I_{xx}N_p}{I_c} & 0 & \frac{I_{xz}L_r + I_{xx}N_r}{I_c}
\end{bmatrix}
$$

$B_{lat}$ has the same structure with $\delta_a, \delta_r$ derivatives.

[TODO: re-check the (1,2) entry $Y_p/(u_0 m) + w_0/u_0$ against the handwritten Linear Systems Analysis II page — handwriting is ambiguous]

> [!WARN]
> The Boeing 747 handout prints its state as $[\delta u\;\delta\alpha\;\delta q\;\delta\theta]$, but the 773.98 entry (= $u_0$) shows its second row is the dimensional $\dot w$ equation. Eigenvalues are unaffected; mode shapes in that row are in ft/s, not radians.

## Pipeline

```mermaid
flowchart LR
  N["nonlinear 6-DOF<br/>12 states"] --> T["pick trim x̄, ū"]
  T --> L["linearize<br/>8 states"]
  L --> D["decouple<br/>φ0 = β0 = 0"]
  D --> LO["A_long, B_long"]
  D --> LA["A_lat, B_lat"]
  LO --> E["eigenvalues → modes"]
  LA --> E
  LO --> G["G(s) = C(sI−A)⁻¹B"]
  LA --> G
```
