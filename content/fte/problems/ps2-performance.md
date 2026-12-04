# Set 2: performance and FQ

Practice problems with made-up numbers. Solutions are hidden. $g = 32.174$ ft/s². Symbols follow the topic notes; any symbol not named in a problem is defined in [Glossary and symbols](../glossary.md).

## 1. Energy height and $P_s$ from a level acceleration

A level acceleration at 25,000 ft passes $V = 905$ ft/s with $dV/dt = 11$ ft/s² (lecture example). Find $E_s$ and $P_s$ at that point.

<details>
<summary>Solution</summary>

$$
E_s = H + \frac{V^2}{2g} = 25{,}000 + \frac{905^2}{64.35} = 37{,}728\text{ ft}
$$

$$
P_s = \frac{V}{g}\frac{dV}{dt} = \frac{905(11)}{32.174} = 309\text{ ft/s}
$$

$P_s = 309$ ft/s means the airplane could instead climb at ~18,500 ft/min at that speed.

</details>

## 2. Timed turn

A pilot holds 300 ft/s TAS and altitude and completes a 360° turn in 30 s. Find turn rate, load factor and radius.

<details>
<summary>Solution</summary>

$$
\omega = \frac{2\pi}{30} = 0.2094\text{ rad/s} = 12^\circ/\text{s}
$$

$$
n = \sqrt{\left(\frac{\omega V}{g}\right)^2 + 1} = \sqrt{(1.953)^2 + 1} = 2.19,\qquad
R = \frac{V}{\omega} = 1432\text{ ft}
$$

Bank angle $\phi = \cos^{-1}(1/n) = 62.9^\circ$.

</details>

## 3. Increment vs ratio standardization

A sawtooth climb measured 1150 ft/min. The model predicts 1200 ft/min at test conditions and 1000 ft/min at standard conditions. Standardize with both methods. When would you prefer each?

<details>
<summary>Solution</summary>

Increment: $1150 + (1000 - 1200) = 950$ ft/min.

Ratio: $1150 \times 1000/1200 = 958$ ft/min.

Prefer the increment method if the model is expected to be off by a constant amount (correct slopes, wrong level); the ratio method if it is off by a constant percentage.

</details>

## 4. Breguet jet endurance

A jet loiters at $(L/D)_{max} = 15$ with TSFC = 0.8 lb/(lb·hr), burning from $W_0$ to $W_1 = W_0/1.25$. Find the endurance. Does it depend on altitude?

<details>
<summary>Solution</summary>

$$
E = \frac{1}{c_t}\frac{C_L}{C_D}\ln\frac{W_0}{W_1} = \frac{15}{0.8}\ln(1.25) = 4.18\text{ hr}
$$

In the ideal model it does not depend on altitude ($\rho$ does not appear). In practice TSFC improves with altitude up to the tropopause.

</details>

## 5. Stall speed weight correction

Stall measured at 58 KCAS at 2300 lb. Standard weight is 2550 lb. Find the standardized stall speed.

<details>
<summary>Solution</summary>

At fixed $C_{L,max}$, $V_S \propto \sqrt W$:

$$
V_{S,std} = 58\sqrt{\frac{2550}{2300}} = 61.1\text{ KCAS}
$$

</details>

## 6. Damping from a time history

After a rudder doublet, successive sideslip peaks one period apart are 4.0° and 2.6°, and the period is 3.2 s. Find $\zeta$, $\omega_d$ and $\omega_n$.

<details>
<summary>Solution</summary>

$$
\delta = \ln\frac{4.0}{2.6} = 0.431,\qquad \zeta = \frac{\delta}{\sqrt{4\pi^2 + \delta^2}} = 0.068
$$

$$
\omega_d = \frac{2\pi}{3.2} = 1.963\text{ rad/s},\qquad \omega_n = \frac{\omega_d}{\sqrt{1 - \zeta^2}} = 1.968\text{ rad/s}
$$

Lightly damped Dutch roll.

</details>

## 7. Neutral point from two c.g. positions

LongStat tests give a stick-fixed trim gradient $d\delta_e/dC_L = -8.0$ deg at 18% MAC and $-3.2$ deg at 26% MAC (Etkin sign convention). Estimate the stick-fixed neutral point and the static margin at 26%.

<details>
<summary>Solution</summary>

Gradient changes by $(-3.2 - (-8.0))/(26 - 18) = 0.6$ deg per % MAC. Extrapolate to zero:

$$
x_n = 26 + \frac{3.2}{0.6} = 31.3\%\text{ MAC}
$$

Static margin at 26%: $31.3 - 26 = 5.3\%$ MAC.

Two c.g. points is the minimum; a third checks linearity.

</details>
