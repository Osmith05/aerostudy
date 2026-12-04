# Set 1: kinematics, EOM, trim

Practice problems. Problem 1 is the course handout example; the rest are written for review with numbers chosen for easy checking. Solutions are hidden; click to expand. Symbols follow the topic notes; any symbol not named in a problem is defined in [Glossary and symbols](../glossary.md).

## 1. Body vector to inertial components (course handout)

The vector from the mass center C to a point P on the wing is $\vec r_{C\to P} = -2\,I_B - 4\,J_B$ m. The Euler angles are $\psi = 20^\circ$, $\theta = 6^\circ$, $\phi = 30^\circ$. Express $\vec r_{C\to P}$ in inertial components.

<details>
<summary>Solution</summary>

Build $T_{I\to B}$ with the 3-2-1 formula:

$$
T_{I\to B} = \begin{bmatrix}
0.9345 & 0.3401 & -0.1045\\
-0.2471 & 0.8317 & 0.4973\\
0.2561 & -0.4389 & 0.8613
\end{bmatrix}
$$

Body to inertial uses the transpose:

$$
\vec r_I = T_{I\to B}^T\begin{Bmatrix}-2\\-4\\0\end{Bmatrix}
= \begin{Bmatrix}-0.881\\ -4.007\\ -1.780\end{Bmatrix}\text{ m}
$$

So $\vec r_{C\to P} = -0.881\,I_I - 4.007\,J_I - 1.780\,K_I$ m. Check: magnitude is $\sqrt{20} = 4.472$ m in both frames.

[TODO: compare with the posted solution docx, whose equation images did not extract]

</details>

## 2. Level turn performance

An airplane flies a steady, level, coordinated turn at $\phi = 45^\circ$ and $V = 200$ ft/s. Find the load factor, turn rate and turn radius.

<details>
<summary>Solution</summary>

$$
n = \frac{1}{\cos 45^\circ} = 1.414
$$

$$
\omega = \frac{g\sqrt{n^2 - 1}}{V} = \frac{32.174(1)}{200} = 0.161\text{ rad/s} = 9.2^\circ/\text{s}
$$

$$
R = \frac{V^2}{g\sqrt{n^2-1}} = \frac{200^2}{32.174} = 1243\text{ ft}
$$

At 45° bank, $\sqrt{n^2-1} = \tan\phi = 1$, which is why the numbers come out clean. In general $\omega = g\tan\phi/V$.

</details>

## 3. Body rates in the same turn

For the turn in Problem 2 ($\theta = 0$), find $p$, $q$, $r$.

<details>
<summary>Solution</summary>

With $\dot\phi = \dot\theta = 0$, $\dot\psi = 0.161$ rad/s:

$$
p = \dot\phi - \dot\psi\sin\theta = 0,\qquad
q = \dot\psi\sin\phi\cos\theta = 0.1138\text{ rad/s},\qquad
r = \dot\psi\cos\phi\cos\theta = 0.1138\text{ rad/s}
$$

The turn rate vector points straight down (inertial $K$); in the banked body frame it splits equally into pitch and yaw rate at 45°.

</details>

## 4. Linearize the $\dot\theta$ equation

Linearize $\dot\theta = q\cos\phi - r\sin\phi$ about a trim point $(\phi_0, q_0, r_0)$.

<details>
<summary>Solution</summary>

Partial derivatives at trim:

$$
\frac{\partial f}{\partial\phi} = -q_0\sin\phi_0 - r_0\cos\phi_0,\qquad
\frac{\partial f}{\partial q} = \cos\phi_0,\qquad
\frac{\partial f}{\partial r} = -\sin\phi_0
$$

$$
\delta\dot\theta = (-q_0 s_{\phi_0} - r_0 c_{\phi_0})\,\delta\phi + c_{\phi_0}\,\delta q - s_{\phi_0}\,\delta r
$$

With the course assumption that products of small trim rates and perturbations vanish:

$$
\delta\dot\theta = \cos\phi_0\,\delta q - \sin\phi_0\,\delta r
$$

</details>

## 5. Trim and static margin

Light airplane at sea level ($\rho = 0.002377$ slug/ft³): $W = 2500$ lb, $S = 174$ ft², $V = 180$ ft/s. Per radian: $C_{L_0} = 0.25$, $C_{L_\alpha} = 4.6$, $C_{m_0} = 0.05$, $C_{m_\alpha} = -0.6$, $C_{m_{\delta_e}} = -1.2$. Neglect $C_{L_{\delta_e}}$. Find $C_L$, $\alpha_{trim}$, $\delta_{e,trim}$ and the static margin.

<details>
<summary>Solution</summary>

$$
\bar q = \tfrac12(0.002377)(180)^2 = 38.51\text{ lb/ft}^2,\qquad
C_L = \frac{2500}{38.51(174)} = 0.373
$$

$$
\alpha_{trim} = \frac{0.373 - 0.25}{4.6} = 0.0268\text{ rad} = 1.53^\circ
$$

$$
\delta_{e,trim} = -\frac{C_{m_0} + C_{m_\alpha}\alpha}{C_{m_{\delta_e}}} = -\frac{0.05 - 0.6(0.0268)}{-1.2} = 0.0283\text{ rad} = 1.62^\circ
$$

Positive means trailing edge down with the convention that TE up is negative.

$$
SM = -\frac{C_{m_\alpha}}{C_{L_\alpha}} = \frac{0.6}{4.6} = 0.13 = 13\%\ \bar c
$$

Statically stable. Flying slower raises $C_L$, raises $\alpha_{trim}$ and makes $\delta_{e,trim}$ less positive, i.e. more trailing-edge-up elevator.

</details>
