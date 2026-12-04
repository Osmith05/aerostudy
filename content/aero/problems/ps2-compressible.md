# Set 2: compressible flow

Practice problems in the style of Anderson ch. 7–14. Air, $\gamma = 1.4$, $R = 287$ J/(kg·K). Every number was computed from the closed-form relations in `scripts/gasdyn.py` and agrees with Anderson's Appendix A–C tables to the precision shown. Symbols follow the topic notes; any symbol not named in a problem is defined in [Glossary and symbols](../glossary.md).

## 1. Total conditions

Air flows at $M = 2$ with $T = 220$ K and $p = 2.0\times10^4$ Pa. Find $T_0$, $p_0$ and the velocity.

<details>
<summary>Solution</summary>

$$
\frac{T_0}{T} = 1 + 0.2(4) = 1.8 \Rightarrow T_0 = 396\ \text{K}
$$

$$
\frac{p_0}{p} = 1.8^{3.5} = 7.824 \Rightarrow p_0 = 1.565\times10^5\ \text{Pa}
$$

$$
V = M\sqrt{\gamma RT} = 2\sqrt{1.4(287)(220)} = 2(297.3) = 594.6\ \text{m/s}
$$

$T_0$ needs only an adiabatic deceleration; $p_0$ assumes an isentropic one, which a real probe at $M = 2$ does not achieve (see Problem 3).

</details>

## 2. Normal shock

A normal shock stands in a flow with $M_1 = 2.5$. Find $M_2$, $p_2/p_1$, $T_2/T_1$, $p_{0,2}/p_{0,1}$ and the entropy rise.

<details>
<summary>Solution</summary>

| Quantity | Value |
|---|---|
| $M_2$ | 0.513 |
| $p_2/p_1$ | 7.125 |
| $\rho_2/\rho_1$ | 3.333 |
| $T_2/T_1$ | 2.138 |
| $p_{0,2}/p_{0,1}$ | 0.499 |

$$
s_2 - s_1 = -R\ln\frac{p_{0,2}}{p_{0,1}} = -287\ln(0.499) = 199.5\ \text{J/(kg·K)}
$$

Half the total pressure is lost. That is why a single normal-shock inlet is poor above about $M = 1.5$.

</details>

## 3. Supersonic pitot

In a supersonic tunnel a pitot probe reads $p_{0,2} = 8.0\,p_1$, where $p_1$ is the test-section static pressure. Find $M_1$.

<details>
<summary>Solution</summary>

Solve the Rayleigh pitot formula (8.80) for $M_1$ with $p_{0,2}/p_1 = 8.0$ (iterate, or interpolate the $p_{0,2}/p_1$ column of Appendix B):

$$
M_1 = 2.42
$$

Using the isentropic relation $p_0/p = 8.0$ instead would give $M = 2.01$, badly wrong, because the probe sits behind a normal shock.

</details>

## 4. Oblique shock on a wedge

$M_1 = 3$ flow meets a $15^\circ$ wedge. Find the weak-shock wave angle, $M_{n,1}$, $p_2/p_1$, $M_2$, and the total-pressure ratio. What is the largest wedge angle that keeps the shock attached?

<details>
<summary>Solution</summary>

From $\theta$-$\beta$-$M$ (9.23), weak solution: $\beta = 32.2^\circ$.

$$
M_{n,1} = 3\sin32.2^\circ = 1.60
$$

Normal-shock relations at 1.60: $p_2/p_1 = 2.82$, $M_{n,2} = 0.668$, $p_{0,2}/p_{0,1} = 0.895$.

$$
M_2 = \frac{M_{n,2}}{\sin(\beta - \theta)} = \frac{0.668}{\sin17.2^\circ} = 2.25
$$

$\theta_{max}$ at $M = 3$ is $34.1^\circ$. Compare the loss with Problem 2: turning through an oblique shock keeps 90% of $p_0$; a normal shock at $M = 3$ keeps only 33%.

</details>

## 5. Prandtl-Meyer expansion

$M_1 = 2$ flow turns $15^\circ$ away from itself around a convex corner. Find $M_2$ and $p_2/p_1$.

<details>
<summary>Solution</summary>

$\nu(2) = 26.38^\circ$, so $\nu(M_2) = 41.38^\circ$ → $M_2 = 2.60$.

Isentropic, $p_0$ constant:

$$
\frac{p_2}{p_1} = \frac{(p_0/p)_{M_1}}{(p_0/p)_{M_2}} = \frac{7.824}{19.91} = 0.393
$$

</details>

## 6. Nozzle area ratio

A convergent-divergent nozzle has $A_e/A_t = 2$ and is choked. What exit Mach numbers are possible for isentropic flow? For the supersonic case with $p_0 = 10$ atm, what is $p_e$?

<details>
<summary>Solution</summary>

$A/A^* = 2$ has two roots: $M_e = 0.306$ (subsonic, venturi-type flow) and $M_e = 2.197$ (supersonic, design condition).

Supersonic: $p_0/p_e = 10.65$ → $p_e = 0.939$ atm. Back pressure of 1 atm is slightly higher, so the nozzle is mildly **overexpanded**: oblique shocks form at the exit.

</details>

## 7. Prandtl-Glauert and critical Mach number

(a) An airfoil has $c_l = 0.5$ at low speed. Estimate $c_l$ at $M_\infty = 0.7$ (same $\alpha$). (b) A NACA 0012 at zero lift has minimum $C_{p,0} = -0.43$ at low speed. Estimate $M_{cr}$.

<details>
<summary>Solution</summary>

(a) $c_l = 0.5/\sqrt{1 - 0.49} = 0.700$.

(b) Set $C_{p,0}/\sqrt{1 - M_\infty^2}$ equal to $C_{p,cr}(M_\infty)$ from (11.59) and solve: $M_{cr} \approx 0.74$ with Prandtl-Glauert (0.72 with Karman-Tsien). This is Anderson Example 11.3. See the [critical Mach plot](../notes/11-subsonic-compressible.md).

</details>

## 8. Supersonic flat plate: linear vs exact

A flat plate at $\alpha = 5^\circ$ in $M_\infty = 2$. Compare linearized $c_l$, $c_d$ with shock-expansion theory.

<details>
<summary>Solution</summary>

Linearized: $\sqrt{M^2 - 1} = 1.732$, $\alpha = 0.0873$ rad.

$$
c_l = \frac{4(0.0873)}{1.732} = 0.2015,\qquad c_d = \frac{4(0.0873)^2}{1.732} = 0.0176
$$

Exact: lower surface oblique shock ($\theta = 5^\circ$, $\beta = 34.3^\circ$), upper surface Prandtl-Meyer expansion through $5^\circ$. Integrating the two pressures gives $c_l = 0.2021$, $c_d = 0.0177$.

Linear theory is within 0.5% at this small angle. $L/D = \cot\alpha = 11.4$ (inviscid).

</details>

## 9. Newtonian flat plate

A flat plate at $\alpha = 10^\circ$ in hypersonic flow. Estimate $c_l$, $c_d$ and $L/D$ with Newtonian theory. At what $\alpha$ is $c_l$ maximum?

<details>
<summary>Solution</summary>

$$
c_l = 2\sin^2\alpha\cos\alpha = 0.0594,\qquad c_d = 2\sin^3\alpha = 0.0105,\qquad L/D = \cot\alpha = 5.67
$$

Max $c_l = 0.770$ at $\alpha = 54.7^\circ$. Compared with the Mach-2 plate in Problem 8, lift per degree is much lower at small $\alpha$: hypersonic lift comes mostly from $\sin^2\alpha$, so vehicles fly at high angles of attack.

</details>
