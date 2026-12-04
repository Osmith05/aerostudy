# Set 3: viscous flow

Practice problems in the style of Anderson ch. 15–19. Sea-level air: $\rho = 1.225$ kg/m³, $\mu = 1.789\times10^{-5}$ kg/(m·s), $Pr = 0.71$. Symbols follow the topic notes; any symbol not named in a problem is defined in [Glossary and symbols](../glossary.md).

## 1. Laminar boundary layer

Sea-level air at 20 m/s over a flat plate. At $x = 0.5$ m find $Re_x$, $\delta$, $\delta^*$, $\theta$, local $c_f$ and wall shear. Also the average $C_f$ over the first 0.5 m.

<details>
<summary>Solution</summary>

$$
Re_x = \frac{1.225(20)(0.5)}{1.789\times10^{-5}} = 6.85\times10^5
$$

| Quantity | Formula | Value |
|---|---|---|
| $\delta$ | $5.0x/\sqrt{Re_x}$ | 3.02 mm |
| $\delta^*$ | $1.72x/\sqrt{Re_x}$ | 1.04 mm |
| $\theta$ | $0.664x/\sqrt{Re_x}$ | 0.40 mm |
| $c_f$ | $0.664/\sqrt{Re_x}$ | 0.000802 |
| $\tau_w$ | $c_f\cdot\frac12\rho V^2$ | 0.197 N/m² |
| $C_f$ (0 to $x$) | $1.328/\sqrt{Re_x}$ | 0.00160 |

The layer is only 3 mm thick after half a meter: "thin" holds. $Re_x$ is near the typical transition value, so the layer may be turning turbulent here.

</details>

## 2. Turbulent skin friction

A 2 m chord plate in a 60 m/s sea-level flow, assumed turbulent from the leading edge. Find $Re_c$, trailing-edge $\delta$, $C_f$, and the friction drag per unit span on one side. Compare $C_f$ with the all-laminar value.

<details>
<summary>Solution</summary>

$$
Re_c = \frac{1.225(60)(2)}{1.789\times10^{-5}} = 8.22\times10^6
$$

$$
\delta = \frac{0.37(2)}{Re_c^{1/5}} = 30.6\ \text{mm},\qquad C_f = \frac{0.074}{Re_c^{1/5}} = 0.00306
$$

$$
D' = C_f\,q_\infty c = 0.00306(2205)(2) = 13.5\ \text{N/m}\ \text{(one side)}
$$

All-laminar: $C_f = 1.328/\sqrt{Re_c} = 0.000463$, about 6.6 times lower, and $\delta$ would be ~3.5 mm instead of 31 mm. Laminar flow at $Re = 8\times10^6$ is not realistic without special design.

</details>

## 3. Couette flow

Two parallel plates 1 mm apart; the top plate moves at 10 m/s in sea-level air. Find the shear stress and the force on a 0.1 m × 0.1 m patch of the plate.

<details>
<summary>Solution</summary>

$$
\tau = \mu\frac{u_e}{D} = \frac{1.789\times10^{-5}(10)}{0.001} = 0.179\ \text{N/m}^2,\qquad F = \tau A = 0.00179\ \text{N}
$$

Same shear at every $y$ in the gap.

</details>

## 4. Adiabatic wall temperature

A flat plate in a Mach 2 stream with $T_e = 220$ K has a laminar boundary layer and an insulated surface. Find the total temperature and the adiabatic wall temperature.

<details>
<summary>Solution</summary>

$$
T_0 = T_e\left(1 + 0.2M_e^2\right) = 220(1.8) = 396\ \text{K}
$$

Laminar flat plate: $r = \sqrt{Pr} = \sqrt{0.71} = 0.843$.

$$
T_{aw} = T_e + r(T_0 - T_e) = 220 + 0.843(176) = 368\ \text{K}
$$

The wall reaches 368 K, not 396 K. A wall held at 300 K would receive heat (driving potential $T_{aw} - T_w = 68$ K).

</details>

## 5. Reference temperature

Continue Problem 4 with the wall at $T_{aw} = 368$ K. Compute $T^*$ and explain how you would get $c_f$.

<details>
<summary>Solution</summary>

$$
\frac{T^*}{T_e} = 1 + 0.032(4) + 0.58\left(\frac{368}{220} - 1\right) = 1 + 0.128 + 0.390 = 1.518 \Rightarrow T^* = 334\ \text{K}
$$

Then $\rho^* = p_e/(RT^*)$, $\mu^*$ from Sutherland's law at 334 K, $Re_x^* = \rho^*u_ex/\mu^*$, and $c_f^* = 0.664/\sqrt{Re_x^*}$ with $\tau_w = c_f^*\cdot\frac12\rho^*u_e^2$.

Because $\rho^*$ is lower and $\mu^*$ higher than freestream values, $Re_x^*$ is smaller and the wall shear is lower than an incompressible estimate at freestream properties: compressibility reduces skin friction.

</details>

## 6. Concept check

(a) Why is $\partial p/\partial y \approx 0$ across a boundary layer? (b) What does $\delta^*$ physically represent? (c) Which has the higher heating rate at the same conditions, a laminar or a turbulent boundary layer, and why?

<details>
<summary>Solution</summary>

(a) Order-of-magnitude analysis of the $y$-momentum equation for a thin layer ($\delta \ll c$, high $Re$): all terms are $O(\delta/c)$ or smaller, so pressure is impressed by the outer flow. (b) How far the outer inviscid flow is pushed away by the boundary layer's mass-flow deficit. (c) Turbulent: higher skin friction, and by Reynolds analogy higher heat transfer.

</details>
